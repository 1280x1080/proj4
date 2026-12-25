"""Check a finished video like a picky viewer: every word intact, no dead air, a hook that starts at once, brief followed.

  python3 scripts/check.py final.mp4 [--brief brief.json]
  python3 scripts/check.py other.mp4 --cuts cuts.json        (a video another tool made from these cuts: words, flashes, loudness, dead air)

Needs final.timeline.json and final.voice.wav next to the video (render.py writes them).
Writes final.sheet.jpg (the whole video, two pictures a second), final.joins.jpg (picture + sound at every cut) and
final.script.txt (what a stranger sees and hears). LOOK at them.
FIX lines must be solved. LOOK lines need your eyes or judgement: say why they are fine, or fix them."""
import argparse, difflib, json, os, re, subprocess, sys
os.environ.setdefault('OPENCV_LOG_LEVEL', 'ERROR')
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cce, shots
from analyze import grab, label

NUM = re.compile(r'\d|^(one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|twenty|thirty|forty|fifty|sixty|hundred|thousand|of|oh|a|the|an)$')


def norm(w): return re.sub(r"[^a-z0-9]", '', w.lower())


def same(a, b): return a == b or difflib.SequenceMatcher(None, a, b).ratio() >= .62 or (len(a) > 3 and len(b) > 3 and (a.startswith(b[:4]) or b.startswith(a[:4])))


def compare(want, got):
    """expected words that were not heard, by order-aware matching"""
    a, b = [norm(w['w']) for w in want], [norm(w['w']) for w in got]; miss = []
    for op, i0, i1, j0, j1 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == 'equal' or op == 'insert': continue
        heard = b[j0:j1]; joined = ''.join(heard)
        for i in range(i0, i1):
            if NUM.search(a[i]) or any(same(a[i], h) for h in heard) or (len(a[i]) > 2 and a[i] in joined): continue
            miss.append((i, ' '.join(g['w'] for g in got[j0:j1])))
    return miss


def s_any(C): return any(cce.probe(s['path'])['audio'] for s in C['segs'])


def loudness(p):
    r = subprocess.run(['ffmpeg', '-nostdin', '-hide_banner', '-i', p, '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True).stderr.decode(); i, t = re.findall(r'I:\s+(-?[\d.]+) LUFS', r), re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r); return float(i[-1]) if i else -70, float(t[-1]) if t else 0


def joins_sheet(video, C, voice, path):
    J = C['joins']; f = ImageFont.truetype(os.path.join(cce.ASSETS, 'Montserrat-SemiBold.ttf'), 14); pw = 132; m = cce.probe(video); ph = int(pw * m['h'] / m['w']); CW = pw * 2 + 14; cols = 6; CH = ph + 96; rows = (len(J) + cols - 1) // cols or 1
    im = Image.new('RGB', (cols * CW, rows * CH), (18, 18, 20)); d = ImageDraw.Draw(im); e = cce.env_db(voice, win=160); fps = C['fps']
    for k, j in enumerate(J):
        x0, y0 = (k % cols) * CW, (k // cols) * CH; a, b = grab(video, [max(0, j['t'] - 1.4 / fps)], pw)[0], grab(video, [j['t'] + 1.4 / fps], pw)[0]
        for q, im_ in ((0, a), (1, b)):
            if im_ is not None: im.paste(Image.fromarray(cv2.cvtColor(im_[:ph, :pw], cv2.COLOR_BGR2RGB)), (x0 + q * (pw + 2), y0))
        W = 2 * pw; yb = y0 + ph + 52
        for px in range(W):
            t = j['t'] - .5 + px / W; i = int(t / cce.HOP_S)
            if 0 <= i < len(e): d.line((x0 + px, yb, x0 + px, yb - int(np.clip((e[i] + 62) / 50, 0, 1) * 48)), fill=(70, 200, 110) if t < j['t'] else (90, 160, 255))
        d.line((x0 + W // 2, y0 + ph, x0 + W // 2, yb), fill=(255, 70, 70)); col = {'clean': (190, 255, 190), 'tight': (255, 225, 120), 'risky': (255, 120, 120)}[j['grade']]
        d.text((x0 + 2, yb + 3), f'{j["t"]:.1f}s {j["kind"]} {j["grade"]}', font=f, fill=col); d.text((x0 + 2, yb + 21), f'{(j["left"] or "[action]")[:13]} | {(j["right"] or "[action]")[:13]}', font=f, fill=(255, 255, 255))
    im.save(path, quality=88)


def overview(video, path):
    """the whole video at two pictures a second"""
    m = cce.probe(video); w = 150 if m['h'] > m['w'] else 260; cols = 12 if m['h'] > m['w'] else 7; T = list(np.arange(.1, max(.2, m['duration'] - .02), .5)); P = grab(video, T, w); h = next((p.shape[0] for p in P if p is not None), 10); rows = (len(T) + cols - 1) // cols; A = np.zeros((rows * (h + 3), cols * (w + 3), 3), np.uint8)
    for k, p in enumerate(P):
        if p is None: continue
        p = p[:h, :w].copy(); label(p, f'{T[k]:.1f}', s=.42); y, x = divmod(k, cols); A[y * (h + 3):y * (h + 3) + p.shape[0], x * (w + 3):x * (w + 3) + p.shape[1]] = p
    cv2.imwrite(path, A, [cv2.IMWRITE_JPEG_QUALITY, 86])


def outside(a):
    """check a video that another renderer built from our cuts"""
    C = cce.jload(a.cuts); words = [w for s in C['segs'] for w in s['words']]; m = cce.probe(a.video); x = cce.pcm(a.video); FIX, LOOK, OK = [], [], []; got = cce.transcribe(x); miss = compare(words, got)
    k = m['duration'] / max(.1, C['duration']); hit = {i for i, _ in miss}; runs = []
    for i in sorted(hit): (runs[-1].append(i) if runs and i == runs[-1][-1] + 1 else runs.append([i]))
    edge = {q for s in C['segs'] if s['words'] for q in (s['words'][0]['i'], s['words'][-1]['i'])}
    for r in runs:
        t = words[r[0]]['s'] * k; line = f'"{" ".join(words[i]["w"] for i in r)}" around {t:.1f}s is not heard'; (FIX if len(r) >= 2 and any(words[i]['i'] in edge for i in r) else LOOK).append(line + ('. Did the other tool re-time or pad the ranges?' if len(r) >= 2 else ' (music, effect or a cut may cover it)'))
    ff = min(60, round(m['fps']))
    for p, q in shots.flashes(*shots.measure(a.video, ff), ff): LOOK.append(f'a picture flashes by at {p:.2f}s ({(q - p) * 1000:.0f} ms): a style effect, or a stray angle?')
    I, TP = loudness(a.video); (OK if -16 <= I <= -11.5 else LOOK).append(f'loudness {I:.1f} LUFS, peak {TP:.1f} dB'); OK.append(f'{len(words) - len(miss)} of {len(words)} words heard; {m["duration"]:.1f}s, {m["w"]}x{m["h"]}')
    print(f'{"NOT READY" if FIX else "PASSED THE MACHINE CHECKS"}: {a.video}\n')
    for n, L in (('FIX', FIX), ('LOOK', LOOK), ('ok', OK)):
        for y in L: print(f'{n:<5} {y}')
    print('\nHeard: ' + ' '.join(g['w'] for g in got)); sys.exit(1 if FIX else 0)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('video'); ap.add_argument('--brief'); ap.add_argument('--cuts'); a = ap.parse_args(); stem = os.path.splitext(a.video)[0]
    if a.cuts: return outside(a)
    TL = cce.jload(stem + '.timeline.json'); C = cce.jload(TL['cuts']); plan = cce.jload(TL['plan']); m = cce.probe(a.video)
    FIX, LOOK, OK = [], [], []; dur = m['duration']; words = [dict(w, beat=s['beat'], src=s['src'], timed=s.get('timed')) for s in C['segs'] for w in s['words']]; jt = [j['t'] for j in C['joins']]
    # --- words
    said = []
    voice = cce.pcm(stem + '.voice.wav'); full = cce.pcm(a.video); srcs = {s['src'] for s in C['segs']}; work = plan.get('work', 'work'); work = work if os.path.isabs(work) else os.path.join(os.path.dirname(TL['plan']), work)
    lang = next((cce.jload(os.path.join(work, s, 'meta.json')).get('lang', 'en') for s in srcs), 'en'); heard_all = cce.transcribe(voice, lang) if s_any(C) else []; miss = compare(words, heard_all) if words else []; real = []
    shown = [dict(w=w) for c in TL['captions'] for w in c[2].split()]
    if TL['captions'] and heard_all:      # speech that nobody captioned
        A, Bw = [norm(w['w']) for w in shown], [norm(w['w']) for w in heard_all]
        for op, i0, i1, j0, j1 in difflib.SequenceMatcher(None, A, Bw, autojunk=False).get_opcodes():
            g = heard_all[j0:j1]
            if op == 'equal' or not g: continue
            near = [norm(q) for c in TL['captions'] if c[0] - 1.5 < g[-1]['s'] and c[1] + 1.5 > g[0]['s'] for q in c[2].split()]; new = [q for q in g if not any(same(norm(q['w']), k) for k in near)]
            if len(new) >= 2 and min(q['lp'] for q in g) > -1.4: said.append((g[0]['s'], ' '.join(q['w'] for q in g)))
        for t, x in said: LOOK.append(f'spoken at {t:.1f}s but not in the captions: "{x}". If it is really there, add {{"at": {t:.1f}, "text": "{x}"}} to captions.add')
    for i, heard in miss:
        w = words[i]; near = min([abs(w['s'] - t) for t in jt] + [abs(w['e'] - t) for t in jt] + [9]); s = next(q for q in C['segs'] if q['t0'] - .01 <= w['s'] < q['t1'] + .01)
        lo, hi = max(0, i - 3), min(len(words), i + 4); again = compare(words[lo:hi], cce._decode(voice[int(max(0, words[lo]['s'] - .15) * cce.SR):int((words[hi - 1]['e'] + .2) * cce.SR)], lang))
        if not any(q == i - lo for q, _ in again): continue        # heard fine on a second listen
        t = s['in'] + (w['s'] - s['t0']); W = cce.jload(os.path.join(work, w['src'], 'words.json')); k = w['i']; c0, c1 = max(0, k - 3), min(len(W), k + 4); sx = cce.pcm(s['path'], cce.SR, 1, max(0, W[c0]['s'] - .15), W[c1 - 1]['e'] - W[c0]['s'] + .35); hard = any(q == k - c0 for q, _ in compare(W[c0:c1], cce._decode(sx, lang)))
        if not hard and near < .4 and any(same(norm(w['w']), norm(q)) for q in cce.second_opinion(voice[int(max(0, words[lo]['s'] - .15) * cce.SR):int((words[hi - 1]['e'] + .2) * cce.SR)], lang).split()): hard = True      # the second listener hears it: a doubt, not a fault
        real.append((w, near, hard, heard))
    bad = [r for r in real if r[1] < .4 and not r[2] and not r[0]['timed']]; soft = [r for r in real if r not in bad and not (r[0]['timed'] and r[0]['lp'] < -.9)]
    for w, near, hard, heard in bad: FIX.append(f'"{w["w"]}" (w{w["i"]}, {w["s"]:.1f}s, beat {w["beat"]}) is not heard clearly next to a cut, but it is clear in the source. Heard: "{heard or "nothing"}". Move that edge one word out, or add "lead"/"hold" 0.1')
    if soft: LOOK.append(f'{len(soft)} word(s) hard to hear, also in the source or away from cuts: ' + ', '.join(f'"{w["w"]}" {w["s"]:.1f}s' for w, *_ in soft[:10]) + '. Make sure the captions are right there')
    for s in C['segs']:      # arithmetic, no guessing: does a cut land inside the sound of a chosen word?
        if not s['words']: continue
        f, l = s['words'][0], s['words'][-1]; tol = [9 if any(j['kind'] == 'through' and abs(j['t'] - t) < .002 for j in C['joins']) else .035 if g == 'clean' else .10 for g, t in zip(s['grade'], (s['t0'], s['t1']))]      # "through" = the sound just goes on
        if 'ss' in f and s['in'] > f['ss'] + tol[0]: FIX.append(f'beat {s["beat"]} starts {(s["in"] - f["ss"]) * 1000:.0f} ms into "{f["w"]}" ({f["s"]:.1f}s). Somebody changed the time by hand? Let cut.py choose it'); bad.append((f, 0, False, ''))
        if 'se' in l and s['out'] < l['se'] - tol[1]: FIX.append(f'beat {s["beat"]} ends {(l["se"] - s["out"]) * 1000:.0f} ms before "{l["w"]}" is over ({l["e"]:.1f}s). Somebody changed the time by hand? Let cut.py choose it'); bad.append((l, 0, False, ''))
    risky = [j for j in C['joins'] if j['grade'] == 'risky']
    if risky: FIX.append('cuts through connected speech at ' + ', '.join(f'{j["t"]:.1f}s ({j["left"]} | {j["right"]})' for j in risky))
    if words and not bad and not risky: OK.append(f'all {len(words)} words survive the cuts ({len(soft)} mumbled ones aside), {len(jt)} joins checked')
    # with music and effects on top
    if words and (plan.get('music') or plan.get('sfx')):
        cov = [i for i, _ in compare(words, cce.transcribe(full, lang))]; base = {id(r[0]) for r in real}; cov = [words[i] for i in cov if id(words[i]) not in base]
        cov = [w for w in cov if any(q[0] == 'sfx' and q[1] - .1 < w['e'] and q[1] + .8 > w['s'] for q in TL['sound'])] if len(cov) < .25 * len(words) else cov
        if len(cov) >= .25 * len(words): FIX.append(f'music is burying the voices ({len(cov)} of {len(words)} words lost under it). Lower music "gain" by 4-6')
        elif cov: LOOK.append('sound effects may cover words: ' + ', '.join(f'"{w["w"]}" {w["s"]:.1f}s' for w in cov[:8]) + '. Move the effect into the gap or lower it')
        else: OK.append('voices stay clear under the music and effects')
    # --- pace
    cuts, mv, fps = shots.analyse(a.video, 15); ev = cce.sound_events(full); e = cce.env_db(voice, win=1600, hop=800); inside = [v for w in words for v in e[int(w['s'] * 20):int(w['e'] * 20) + 1]]; med = float(np.percentile(inside, 50)) if inside else float(np.percentile(e, 70)); held = {b.get('id') for b in plan['beats'] if b.get('hold') or b.get('until') or b.get('keep_pause') or b.get('pace') in ('loose', 'keep')}
    pts = [0.0] + [q for w in words for q in (w['s'], w['e'])] + [dur]; quiet = [(p, q) for p, q in zip(pts[0::2], pts[1::2]) if q - p > .75]
    for p, q in quiet:
        g = {}
        for t, z in ev:
            if t + 1.2 > p + .1 and t + .4 < q - .1:
                for k, v in z.items():
                    if k not in ('speech', 'music') and v >= .22: g[k] = max(g.get(k, 0), v)
        mo = float(mv[int(p * fps):max(int(p * fps) + 1, int(q * fps))].mean()); nc = sum(p < c < q for c in cuts); lv = e[int(p * 20) + 2:int(q * 20) - 1]; loud = len(lv) and lv.max() > med - 6; beat = next((s['beat'] for s in C['segs'] if s['t0'] <= (p + q) / 2 < s['t1']), '')
        alive = mo > 4 or nc or g or loud; d = q - p; what = ', '.join([f'{k}' for k in g] + (['movement'] if mo > 4 else []) + ([f'{nc} cuts'] if nc else [])) or 'nothing'
        if not alive and beat not in held: FIX.append(f'dead air {p:.1f}-{q:.1f}s ({d:.1f}s, beat {beat}): no talking, no sound, still picture. Cut it, or mark it on purpose with "keep_pause"/"hold"')
        elif d > 2.5: LOOK.append(f'{d:.1f}s without talking at {p:.1f}s (beat {beat}; {what}). Is it the good part? If not, trim')
    chg = sorted(set([0.0, dur] + [c for c in cuts] + [p['t'] for p in TL.get('punch', [])] + [c[0] for c in TL['captions']])); gap = max(zip(chg[:-1], chg[1:]), key=lambda z: z[1] - z[0])
    if gap[1] - gap[0] > 3.2 and float(mv[int(gap[0] * fps):int(gap[1] * fps)].mean()) < 6: LOOK.append(f'nothing new on screen from {gap[0]:.1f}s to {gap[1]:.1f}s. Add a closer framing, a cutaway or a trim')
    rate = len([w for w in words]) / max(1, dur); OK.append(f'{len(cuts)} visible picture cuts, one every {dur / (len(cuts) + 1):.1f}s; {rate:.1f} words per second')
    ff = min(60, round(m['fps'])); own = TL.get('effects', [])
    for p, q in shots.flashes(*shots.measure(a.video, ff), ff):
        if any(abs(p - t) < .35 for t in own): continue
        FIX.append(f'a picture flashes by at {p:.2f}s for only {(q - p) * 1000:.0f} ms. Usually a stray angle at the edge of a beat: move that edge past it (or, if it is in the source, cut around it)')
    # --- hook and ending
    fw = words[0]['s'] if words else 99; ons = next((k * .05 for k, v in enumerate(e[:80]) if v > med - 10), 99); mo1 = float(mv[1:int(1.0 * fps)].mean()) if len(mv) > 3 else 0; t0 = any(t['t0'] <= .05 for t in TL['title']); go = min(fw, ons) <= .5 or mo1 > 8; (OK if go else FIX).append(f'opening: first word at {fw:.1f}s, first loud sound at {ons:.1f}s, movement in second one {mo1:.0f}/100' + ('' if go else '. Nothing happens at once: start later in the take, or open on a stronger moment'))
    if not t0: LOOK.append('no on-screen hook text on the first frame')
    for t in TL['title']:
        need = .9 + .27 * len(t['text'].split())
        if t['t1'] - t['t0'] < min(need, dur - .1): LOOK.append(f'the title is up for {t["t1"] - t["t0"]:.1f}s, a phone viewer needs about {need:.1f}s to read it')
    tail = dur - (words[-1]['e'] if words else dur); lastev = [t for t, z in ev if t > dur - 2 and any(z.get(k, 0) > .2 for k in ('laugh', 'yell', 'crowd', 'impact'))]
    if tail > 1.6 and not lastev and float(mv[-int(1.2 * fps):].mean()) < 6: FIX.append(f'the video hangs for {tail:.1f}s after the last word with nothing happening. End it sooner')
    else: OK.append(f'ends {tail:.1f}s after the last word' + (', on a reaction' if lastev else ''))
    # --- story clock: where viewers usually leave
    news = [s['t0'] for s in C['segs']] + cuts + [p['t'] for p in TL.get('punch', [])] + [t + .8 for t, z in ev if any(z.get(k, 0) > .3 for k in ('laugh', 'yell', 'crowd', 'impact'))] + [q['s'] for p, q in zip(words, words[1:]) if p.get('spk') and q.get('spk') and p['spk'] != q['spk']]
    if dur > 11 and not any(4.5 <= t <= 8.5 for t in news): LOOK.append('nothing new between 4.5 and 8.5s: no cut, no new voice, no reaction. This is where viewers decide to stay. Bring something forward (the second hook in flow.md)')
    pay = [s for s in C['segs'] if s['role'] == 'payoff']
    if not pay: LOOK.append('no beat has the role "payoff". Which moment does the video pay off with?')
    elif dur > 10 and pay[0]['t0'] < .45 * dur: LOOK.append(f'the payoff starts at {pay[0]["t0"]:.1f}s of {dur:.1f}s. What keeps people watching after it? Usually: cut the part after it, or save the best bit for the end')
    elif dur - pay[-1]['t1'] > 7: LOOK.append(f'{dur - pay[-1]["t1"]:.1f}s follow after the payoff. One reaction and a button is enough')
    # --- file
    I, TP = loudness(a.video); (OK if -16 <= I <= -11.5 else FIX).append(f'loudness {I:.1f} LUFS, peak {TP:.1f} dB'); blk = [t for t, f in zip(np.arange(.1, dur, .5), grab(a.video, list(np.arange(.1, dur, .5)), 90)) if f is not None and f.mean() < 9]
    if blk: FIX.append('black picture at ' + ', '.join(f'{t:.1f}s' for t in blk[:6]))
    if abs(m['duration'] - C['duration']) > .12: FIX.append(f'video is {m["duration"]:.2f}s, the edit is {C["duration"]:.2f}s')
    OK.append(f'{dur:.1f}s, {m["w"]}x{m["h"]}, {m["fps"]:g} fps')
    # --- brief
    bp = a.brief or os.path.join(os.path.dirname(TL['plan']), 'brief.json')
    if os.path.exists(bp):
        b = cce.jload(bp); txt = ' '.join([c[2] for c in TL['captions']] + [t['text'] for t in TL['title']] + [t['text'] for t in plan.get('text', [])]).lower(); n0 = len(FIX)
        if b.get('min_seconds') and dur < b['min_seconds'] - .05: FIX.append(f'brief: {dur:.1f}s is shorter than the {b["min_seconds"]}s minimum')
        if b.get('max_seconds') and dur > b['max_seconds'] + .05: FIX.append(f'brief: {dur:.1f}s is longer than the {b["max_seconds"]}s maximum')
        if b.get('aspect'): x, y = [float(v) for v in str(b['aspect']).split(':')]; (FIX.append(f'brief: must be {b["aspect"]}, this is {m["w"]}x{m["h"]}') if abs(m['w'] / m['h'] - x / y) > .01 else None)
        if b.get('min_height') and not TL.get('draft') and min(m['w'], m['h']) < b['min_height']: FIX.append(f'brief: needs at least {b["min_height"]}p')
        for w in b.get('must_show_text', []):
            if w.lower() not in txt: FIX.append(f'brief: "{w}" must be on screen')
        for w in b.get('banned_words', []):
            if re.search(r'\b' + re.escape(w.lower()) + r'\b', txt): FIX.append(f'brief: banned word "{w}" is on screen')
            hit = [q for q in words if norm(q['w']) == norm(w)]
            if hit: FIX.append(f'brief: banned word "{w}" is spoken at {hit[0]["s"]:.1f}s')
        if b.get('no_crop') and any(s['layout'] not in ('fit',) or s['z'] != 1 for s in TL['shots']) : FIX.append('brief: the whole original picture must stay visible. Use "layout": "fit" and "zooms": "off"')
        if b.get('no_music') and plan.get('music'): FIX.append('brief: no added music allowed')
        if b.get('no_sfx') and plan.get('sfx'): FIX.append('brief: no added sound effects allowed')
        if b.get('only_sources'): bad_ = [s for s in srcs if s not in b['only_sources']]; (FIX.append('brief: footage not on the approved list: ' + ', '.join(bad_)) if bad_ else None)
        if b.get('disclosure') and b['disclosure'].lower() not in ' '.join([t['text'] for t in TL['title'] if t['t0'] < 1] + [t['text'] for t in plan.get('text', []) if isinstance(t.get('at'), (int, float)) and t['at'] < 1]).lower(): LOOK.append(f'brief: the disclosure "{b["disclosure"]}" is not on screen at the start. Add it, or confirm the platform label is used')
        if len(FIX) == n0: OK.append('measurable brief rules pass')
        for r in b.get('judge_yourself', []): LOOK.append(f'brief, your call: {r}')
    else: LOOK.append('no brief.json found, so campaign rules were not checked')
    joins_sheet(a.video, C, voice, stem + '.joins.jpg'); overview(a.video, stem + '.sheet.jpg')
    S = [f'{t["t0"]:5.1f}s  TEXT ON SCREEN: {t["text"]}' for t in TL['title']]; rows = [(t['t0'], S[k]) for k, t in enumerate(TL['title'])]
    for s in C['segs']:
        g = {}
        for t, z in ev:
            if s['t0'] - .3 < t + .8 < s['t1']: g.update({k: max(g.get(k, 0), v) for k, v in z.items() if k in ('laugh', 'yell', 'crowd', 'impact') and v > .22})
        rows.append((s['t0'], f'{s["t0"]:5.1f}s  ' + (' '.join(w['w'] for w in s['words']) if s['words'] else '[picture only]') + (f'   [{", ".join(g)}]' if g else '')))
    open(stem + '.script.txt', 'w', encoding='utf8').write('\n'.join(r for _, r in sorted(rows)) + '\n')
    print(f'{"NOT READY" if FIX else "PASSED THE MACHINE CHECKS"}: {a.video}\n')
    for n, L in (('FIX', FIX), ('LOOK', LOOK), ('ok', OK)):
        for x in L: print(f'{n:<5} {x}')
    print(f'\nNow look at {stem}.sheet.jpg (whole video) and {stem}.joins.jpg (every cut), and read {stem}.script.txt as someone who has never seen this footage.'); cce.jdump(dict(fix=FIX, look=LOOK, ok=OK), stem + '.check.json'); sys.exit(1 if FIX else 0)


if __name__ == '__main__': main()
