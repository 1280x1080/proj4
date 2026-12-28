#!/usr/bin/env python3
"""Clean cuts: the last word is heard completely, then 0.25 s of break, then the cut (user 2026-12-24).

python (used by flow.py, camp.py, byb.py, the Streamer Half script):
  voice_end(file, word_start, limit=None)          -> (time the last word really stops, sure?)       limit = start of the next word we do NOT want
  voice_start(file, word_start)                    -> time the first word really starts
  fit(file, first_word, last_word, limit, spd)     -> dict(s0, s1, vend, sure)                       ready to use as a segment
  check(file, segs, words, spd, flashes, jumps)    -> list of problems (empty = the edit may be rendered)
  leaks(file, segs) / hold(file, segs)             -> frames of a wrong scene at the start / end of a segment, and their repair
  snap(file, segs)                                 -> hard camera changes sit on the exact frame where the recording jumps (no one-frame flicker)
command line:
  cuts.py FILE WORD_START [LIMIT]                  one word: where does it end
  cuts.py final DIALOG.wav SPEC_WORDS.json ...     see final_check()
"""
import subprocess, sys, json, functools, numpy as np
BREAK = 0.25      # seconds of break in the FINISHED video between the end of the last word and the cut
HEAD = 0.06       # the clip starts this long before the first word
SR = 16000; HOP = 160

@functools.lru_cache(64)
def _env(f, a, b):   # loudness every 10 ms (30 ms window), speech band
    a = max(0, a); x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'quiet', '-ss', f'{a:.3f}', '-i', f, '-t', f'{b - a:.3f}', '-vn', '-af', 'aresample=async=1:first_pts=0,highpass=130,lowpass=7000', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
    n = len(x) // HOP; p = (x[:n * HOP].reshape(n, HOP) ** 2).mean(1); p = np.convolve(p, np.ones(3) / 3, 'same'); return 10 * np.log10(p + 1e-10)

def voice_end(f, w, limit=None, hold=.14, longest=1.3):
    """the word that starts at w: first moment after it that stays quiet for `hold` s (a closed 'k', 'p', 't' inside a word is shorter than that)"""
    f = str(f); w = float(w); a = round(max(0, w - 3), 2); e = _env(f, a, round(w + longest + 1.2, 2)); i0 = int((w - a) * 100); i1 = min(len(e), i0 + int(longest * 100))
    if limit is not None: i1 = min(i1, int((limit - a) * 100))
    if i1 - i0 < 6: return round(w + max(.06, (limit or w + .3) - w), 3), False
    peak = e[i0:min(i1, i0 + 60)].max(); floor = np.percentile(e, 8); thr = max(floor + 5, peak - 26); h = int(hold * 100)
    for i in range(i0 + 7, i1):
        q = e[i:i + h]
        if len(q) and q.max() < thr: return round(a + i / 100 + .015, 3), True
    if limit is not None: return round(limit - .01, 3), True   # no pause before the next word: the word ends where the next one starts
    j = i0 + 10 + int(np.argmin(e[i0 + 10:i1])); return round(a + j / 100, 3), False

def voice_start(f, w, back=.25):
    f = str(f); a = round(max(0, w - 3), 2); e = _env(f, a, round(w + 1.0, 2)); i0 = int((w - a) * 100); peak = e[i0:i0 + 40].max(); thr = max(np.percentile(e, 8) + 5, peak - 26); i = min(len(e) - 1, i0 + 6)
    while i > 0 and i > i0 - back * 100 and e[i] > thr: i -= 1
    return round(a + i / 100, 3) if e[i] <= thr else round(w, 3)   # no pause before it: trust the transcript

def fit(f, first, last, limit=None, spd=1.05, head=HEAD, brk=BREAK, prev_end=None):
    """segment that starts just before the word at `first` and ends BREAK s after the word at `last` is over. vend = the voice is muted from here when somebody goes on talking (the picture stays on)"""
    v, sure = voice_end(f, last, limit); s0 = max(0, min(first, voice_start(f, first)) - head)
    if prev_end is not None: s0 = max(s0, min(prev_end, first - .02))
    s1 = v + brk * spd; return dict(s0=round(s0, 3), s1=round(s1, 3), vend=round(v + .02, 3) if limit is not None and limit < s1 + .05 else None, sure=sure)

def talk_after(f, w, end):
    """the last word (starts at w) is over, it gets quiet, then a voice comes back before `end` (the cut, or the moment the voice is muted): half of a sentence nobody planned would be heard. -> (quiet from, voice again from) or None"""
    a = round(max(0, w - 3), 2); e = _env(str(f), a, round(end + .3, 2)); i0 = int((w - a) * 100); i1 = min(len(e), int((end - a) * 100))
    if i1 - i0 < 20: return None
    peak = e[i0:min(i1, i0 + 60)].max(); i = i0 + int(np.argmax(e[i0:min(i1, i0 + 60)]))   # from the loudest part of the word on
    while i < i1:
        if e[i] >= peak - 12: i += 1; continue
        j = i
        while j < i1 and e[j] < peak - 12: j += 1
        if j < i1 and (j - i >= 20 or (j - i >= 7 and i - i0 >= 70 and e[i:j].min() < peak - 28)) and (e[j:i1] > peak - 14).sum() >= 5: return round(a + i / 100, 2), round(a + j / 100, 2)   # shorter or flatter dips are inside a word (k, p, t)
        i = j
    return None

def check(f, segs, words, spd=1.05, flashes=(), jumps=(), brk=BREAK, quiet=False, ok=()):
    """segs: dicts s0, s1 (, vend); words: [[start, end, text], ...] in the same time base; flashes: numbers of the segments that start with a camera flash;
    jumps: numbers of the segments that go on in the SAME conversation (plain jump cut allowed); ok: {segment: why} for a cut that breaks the rule on purpose"""
    P = []; out = []
    for i, s in enumerate(segs):
        ws = [w for w in words if s['s0'] - .02 <= w[0] < (s.get('vend') or s['s1']) - .02]; line = ' '.join(w[2] for w in ws); tag = 'start' if i == 0 else 'camera flash' if i in flashes else 'jump cut, same talk' if i in jumps else '???'
        if i and tag == '???': P.append(f'cut {i}: new context / scene without a camera flash (add dict(k="cflash", t=...) or, when it is the same conversation, put {i} into JUMPS)')
        if ws and i not in ok:
            nxt = min((w[0] for w in words if w[0] > ws[-1][0] + .02 and w[0] < s['s1'] + 1.5 and w not in ws), default=None)
            v, sure = voice_end(f, ws[-1][0], s['vend'] if s.get('vend') else nxt); rest = (s['s1'] - v) / spd
            if s.get('vend') and s['vend'] < v - .03: P.append(f'segment {i}: the voice is muted before "{ws[-1][2]}" is over')
            if rest < brk - .03: P.append(f'segment {i}: only {rest:.2f} s after "{ws[-1][2]}" (needs {brk} s): end it at {v + brk * spd:.2f}')
            if sure and not s.get('vend'):   # somebody starts talking inside the break: half a word would be heard
                t0 = round(max(0, v - 1.5), 2); e = _env(str(f), t0, round(s['s1'] + .3, 2)); k = int((v + .06 - t0) * 100); z = e[k:int((s['s1'] - t0) * 100)]; pk = e[:int((v - t0) * 100)].max()
                if len(z) > 4 and np.sort(z)[-4] > pk - 14: P.append(f'segment {i}: somebody talks in the break after "{ws[-1][2]}": put vend={v + .02:.2f} into the segment (voice off, picture stays)')
            q = talk_after(f, ws[-1][0], min(s.get('vend') or 9e9, s['s1']))   # also with vend: a limit that sits too late lets the start of the next sentence through (found 2026-12-27)
            if q and not any('somebody talks in the break' in x and x.startswith(f'segment {i}:') for x in P): P.append(f'segment {i}: after "{ws[-1][2]}" it is quiet from {q[0]:.2f}, then a voice is heard again from {q[1]:.2f}: put limit={q[1] - .03:.2f} (voice off, s1= keeps the picture), caption it, or write into CUT_OK what it is')
            a = voice_start(f, ws[0][0])
            if s['s0'] > a + .03: P.append(f'segment {i}: starts {s["s0"] - a:.2f} s too late, "{ws[0][2]}" is cut off')
            out.append(f'{i:2d} [{tag:20s}] {rest:5.2f} s break{"" if sure else " (not sure, look at it)"} | {line}')
        else:
            out.append(f'{i:2d} [{tag:20s}]    no words | {line}' if not ws else f'{i:2d} [{tag:20s}] exception: {ok[i] if isinstance(ok, dict) else "yes"} | {line}')
            q = talk_after(f, ws[-1][0], min(s.get('vend') or 9e9, s['s1'])) if ws else None
            if q: out.append(f'   LOOK: after "{ws[-1][2]}" it is quiet from {q[0]:.2f}, then a voice is heard again from {q[1]:.2f}. Is that the start of the next sentence? Then limit={q[1] - .03:.2f}')
    if not quiet: print('CUTS (read it like somebody who has never seen this stream: who, where, what, why?)\n' + '\n'.join(out))
    return P

def exact(f, t):
    """the jump on the very frame, counted like the renderers do (cv2 frame number / fps). The coarse time can be one frame late, then one wrong frame stays in the video"""
    import cv2
    v = cv2.VideoCapture(str(f)); fps = v.get(cv2.CAP_PROP_FPS) or 30; n = max(0, int((t - .1) * fps)); v.set(cv2.CAP_PROP_POS_FRAMES, n); p = None; best = (14, t)
    while n / fps < t + .08:
        ok, m = v.read()
        if not ok: break
        m = cv2.resize(m, (64, 36)).astype(int)
        if p is not None: best = max(best, (np.abs(m - p).mean(), n / fps))
        p = m; n += 1
    return best[1]

def leaks(f, segs, first=.4, last=.45, fps=30):
    """the RECORDING itself jumps to another scene inside the break or right after the start, so a few frames of the wrong picture would flash up. -> [(segment, 'start' | 'end', time of the jump), ...]
    Not a leak when the camera of the segment (cams) or `over` changes there on purpose, or with leak_ok=True in the segment"""
    L = []
    for i, s in enumerate(segs):
        if 'hook' in s or s.get('leak_ok') or s['s1'] - s['s0'] < 1: continue
        for a, b, side in ((s['s0'], s['s0'] + first, 'start'), (s['s1'] - last, s['s1'], 'end')):
            a0 = max(0, a - .2)
            q = subprocess.run(['ffmpeg', '-v', 'quiet', '-ss', f'{a0:.3f}', '-i', str(f), '-t', f'{b - a0 + .04:.3f}', '-an', '-vf', f'fps={fps},scale=96:54,format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
            x = np.frombuffer(q, np.uint8).reshape(-1, 54 * 96).astype(float)
            if len(x) < 4: continue
            d = np.abs(np.diff(x, axis=0)).mean(1); base = np.median(d)
            for k in range(len(d)):
                t = a0 + (k + 1) / fps; nb = max(d[k - 1] if k else 0, d[k + 1] if k + 1 < len(d) else 0)
                if d[k] < 14 or d[k] < 5 * base + 4 or nb > .4 * d[k] or not a + .001 < t < b - .001: continue   # one single big step = a cut, several = a fast camera
                if any(abs(c[0] - t) < .1 for c in s.get('cams', ()) if c[0] > s['s0'] + .001) or any(o[0] - .07 <= t <= o[1] + .07 for o in s.get('over', ())): continue
                L.append((i, side, round(exact(f, t), 4)))
    return L

def hold(f, segs):
    """puts the leaks into the segments: hold0 / hold1. The renderers then play the right scene backwards for these few frames (nobody sees it, it is under the camera flash) instead of the wrong one"""
    for i, side, t in leaks(f, segs):
        segs[i]['hold0' if side == 'start' else 'hold1'] = t
        print(f'  segment {i}: the recording jumps to another scene {t - segs[i]["s0"]:.2f} s after the start' if side == 'start' else f'  segment {i}: the recording jumps to another scene {segs[i]["s1"] - t:.2f} s before the end', '-> right picture held')

def snap(f, segs, win=.16):
    """a hard camera change (ease 0) belongs on the exact frame where the recording itself jumps (Zoom layout, stream scene). The keyed copy can be a frame late, and ONE frame with
    the wrong crop is a visible flicker (found 2026-12-27: 13 of them in one Zoom video). Moves cams and `over` borders to the measured jump, leaves crop changes without a jump alone"""
    import cv2
    v = cv2.VideoCapture(str(f)); fps = v.get(5) or 30; n = 0
    def jump(t):
        a = max(0, int((t - win) * fps)); v.set(1, a); p = None; D = []
        for q in range(int(2 * win * fps) + 2):
            ok, fr = v.read()
            if not ok: break
            g = cv2.resize(fr, (96, 54), interpolation=cv2.INTER_AREA).astype(np.float32)
            if p is not None: D.append((float(np.abs(g - p).mean()), a + q))
            p = g
        if len(D) < 4: return None
        (m, i), (m2, i2), (m3, _) = sorted(D, reverse=True)[:3]
        if m > 10 and m > 3 * m2 + 2: return i / fps - 1e-6, None
        if m2 > 10 and m2 > 3 * m3 + 2 and abs(i - i2) <= 4: return min(i, i2) / fps - 1e-6, max(i, i2) / fps - 1e-6   # two jumps right after each other = a one-frame scrap of another picture inside the recording
    for s in segs:
        if 'hook' in s or s.get('voff'): continue
        X = []
        for k in range(1, len(s['cams'])):
            c = s['cams'][k]
            if c[2] == 0 and (t := jump(c[0])):
                n += abs(t[0] - c[0]) > .002; s['cams'][k] = (t[0], *c[1:])
                if t[1]: X.append((t[0], t[1], t[1] + 1e-4, c[1]))   # show the next picture instead of the scrap
        if s.get('over'): s['over'] = [tuple((jump(o[j]) or o[j:])[0] if j < 2 and s['s0'] + .05 < o[j] < s['s1'] - .05 else o[j] for j in range(len(o))) for o in s['over']]
        if X: s['over'] = X + list(s.get('over', ())); print(f'  {len(X)} one-frame scrap of another picture in the recording covered')
    if n: print(f'  {n} camera changes moved to the exact frame where the recording jumps')

def held(s, t, fr=1 / 30):   # picture time for the sound time t
    if s.get('hold1') and t >= s['hold1'] - .4 * fr: return max(s['s0'], 2 * s['hold1'] - t - 2 * fr)
    if s.get('hold0') and t < s['hold0'] + .4 * fr: return 2 * s['hold0'] - t + 2 * fr
    return t

def final_check(wav, plan, spd):
    """plan = [[start in the finished video, word], ...] = last word of every segment. Listens to the finished voice track and says which last words are not understood"""
    from faster_whisper import WhisperModel
    import re
    m = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=4); x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'quiet', '-i', str(wav), '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32); q, _ = m.transcribe(x, word_timestamps=True, condition_on_previous_text=False)
    H = [(w.start, re.sub(r'\W', '', w.word.lower())) for s in q for w in s.words]; bad = []
    for t, w in plan:
        near = [h for h in H if abs(h[0] - t) < .7]; c = re.sub(r'\W', '', w.lower())
        if not any(h[1] == c or (len(c) > 3 and h[1][:3] == c[:3]) for h in near): bad.append((round(t, 2), w, [h[1] for h in near]))
    return bad

if __name__ == '__main__':
    if sys.argv[1] == 'final':
        for b in final_check(sys.argv[2], json.load(open(sys.argv[3])), 1.0): print('not understood at %.2f: "%s", heard %s' % b)
    else: print(voice_end(sys.argv[1], float(sys.argv[2]), float(sys.argv[3]) if len(sys.argv) > 3 else None))
