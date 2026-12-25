"""Watch and listen to every source file of a campaign.

  python3 scripts/analyze.py <files or folders ...> --out work [--lang en|eu|tl|auto|xx] [--no-speakers] [--music auto|on|off]

Writes, per source:  work/<slug>/story.md   who said what, when, how loud, what else is heard, what the silences contain
                     work/<slug>/sheet*.jpg pictures across the whole file, with times
                     work/<slug>/words.json / meta.json / pulse.json
and for the campaign: work/index.md        one table of all files + the strongest reactions found anywhere
Files that were already analysed are skipped, and exact duplicate files are analysed once."""
import argparse, os, re, sys, time
os.environ.setdefault('OPENCV_LOG_LEVEL', 'ERROR')
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cce, shots

VID = ('.mp4', '.mov', '.mkv', '.webm', '.m4v', '.avi', '.ts', '.flv', '.mpg', '.mpeg')
AUD = ('.mp3', '.wav', '.m4a', '.aac', '.ogg', '.flac', '.opus')
IMG = ('.png', '.jpg', '.jpeg', '.webp', '.gif')


def collect(args):
    v, other = [], []
    for a in args:
        if os.path.isdir(a):
            for d, _, fs in os.walk(a):
                if '/.git' in d or '/node_modules' in d: continue
                for f in sorted(fs): (v if f.lower().endswith(VID) else other).append(os.path.join(d, f))
        elif os.path.isfile(a): (v if a.lower().endswith(VID + AUD) else other).append(a)
        else: print('! not found:', a)
    return v, other


def label(img, text, x=4, y=4, s=.5):
    (w, h), b = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, s, 1)
    cv2.rectangle(img, (x - 3, y - 2), (x + w + 3, y + h + b + 1), (0, 0, 0), -1)
    cv2.putText(img, text, (x, y + h), cv2.FONT_HERSHEY_SIMPLEX, s, (80, 255, 255), 1, cv2.LINE_AA)


def grab(path, times, width):
    """frames at the given (rising) times: one sequential pass when they are close together, seeking when far apart"""
    step = (times[-1] - times[0]) / max(1, len(times) - 1) if len(times) > 1 else 99
    if len(times) > 6 and step <= 4:
        vf = f"select='gte(t,{times[0]:.3f}-0.02)*(isnan(prev_selected_t)+gte(t-prev_selected_t,{step:.4f}-0.012))',scale={width}:-2"
        r = cce.subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', path, '-an', '-vf', vf, '-fps_mode', 'vfr', '-frames:v', str(len(times)), '-f', 'image2pipe', '-c:v', 'mjpeg', '-q:v', '3', '-'], capture_output=True).stdout
        out = []
        for k in r.split(b'\xff\xd8\xff')[1:]: out.append(cv2.imdecode(np.frombuffer(b'\xff\xd8\xff' + k, np.uint8), cv2.IMREAD_COLOR))
        if len(out) >= .8 * len(times): return (out + [None] * len(times))[:len(times)]
    out = []
    for t in times:
        r = cce.subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-ss', f'{max(0, t):.3f}', '-i', path, '-frames:v', '1', '-vf', f'scale={width}:-2', '-f', 'image2pipe', '-c:v', 'bmp', '-'], capture_output=True)
        out.append(cv2.imdecode(np.frombuffer(r.stdout, np.uint8), cv2.IMREAD_COLOR) if r.stdout else None)
    return out


def sheets(path, m, d):
    """contact sheets: the whole file in at most 3 pictures (denser look: look.py)"""
    dur = m['duration']; land = m['w'] > m['h']; width, cols, per = (300, 6, 48) if land else (170, 10, 50)
    n = int(min(per * 3, max(6, dur / max(1.0, dur / (per * 3)))))
    times = [min(dur - .05, (k + .5) * dur / n) for k in range(n)]; big = grab(path, times, 960 if land else 450); files = []
    fr = [None if f is None else cv2.resize(f, (width, int(round(f.shape[0] * width / f.shape[1]))), interpolation=cv2.INTER_AREA) for f in big]
    h = next((f.shape[0] for f in fr if f is not None), 100)
    for s in range(0, n, per):
        g = fr[s:s + per]; rows = (len(g) + cols - 1) // cols; W = np.zeros((rows * (h + 4), cols * (width + 4), 3), np.uint8)
        for k, f in enumerate(g):
            if f is None: continue
            f = f[:h, :width].copy(); label(f, cce.tc(times[s + k])); y, x = divmod(k, cols); W[y * (h + 4):y * (h + 4) + f.shape[0], x * (width + 4):x * (width + 4) + f.shape[1]] = f
        p = os.path.join(d, f'sheet{s // per + 1}.jpg'); cv2.imwrite(p, W, [cv2.IMWRITE_JPEG_QUALITY, 82]); files.append(p)
    return files, times, big


def face_layout(m, times, pics):
    """where faces sit, to tell a streamer facecam from a talking head from an action shot"""
    det = cv2.FaceDetectorYN.create(os.path.join(cce.ASSETS, 'yunet.onnx'), '', (320, 320), 0.65, 0.3, 200); hits = []
    k = max(1, len(times) // 30); pick = times[::k]
    for t, f in zip(pick, pics[::k]):
        if f is None: continue
        det.setInputSize((f.shape[1], f.shape[0])); _, r = det.detect(f)
        for b in (r if r is not None else []): hits.append((t, (b[0] + b[2] / 2) / f.shape[1], (b[1] + b[3] / 2) / f.shape[0], b[2] / f.shape[1], b[3] / f.shape[0]))
    if not hits: return dict(kind='no clear faces', faces=0)
    a = np.array(hits); seen = len(set(a[:, 0])) / max(1, len(pick)); big = np.median(a[:, 4])
    out = dict(faces=round(seen, 2), face_h=round(float(big), 3))
    if m['w'] > m['h'] * 1.2 and seen > .4:
        # fixed small face = facecam: look for the densest spot
        best = max(range(len(a)), key=lambda i: int((np.hypot(a[:, 1] - a[i, 1], a[:, 2] - a[i, 2]) < .05).sum()))
        near = np.hypot(a[:, 1] - a[best, 1], a[:, 2] - a[best, 2]) < .05; q = a[near]
        if len(set(q[:, 0])) / len(pick) > .45 and np.median(q[:, 4]) < .26:
            cx, cy, fw, fh = [float(np.median(q[:, k])) for k in (1, 2, 3, 4)]; bw, bh = fw * 3.4, fh * 2.5
            x0, y0 = max(0, cx - bw / 2), max(0, cy - bh * .45); x1, y1 = min(1, x0 + bw), min(1, y0 + bh)
            out.update(kind='streamer (small fixed facecam)', cam_guess=[round(v, 3) for v in (x0, y0, x1, y1)]); return out
    out['kind'] = 'landscape talking head / show' if m['w'] > m['h'] * 1.2 else 'vertical or square'
    return out


def pulse(x, ev, words):
    """reaction strength per second (0-1): laughs, yells, crowd, impacts and sudden loudness. Finds candidates, never decides."""
    n = int(np.ceil(len(x) / cce.SR)); e = cce.env_db(x, win=1600, hop=800); per = np.array([e[k * 20:(k + 1) * 20].max() if len(e[k * 20:(k + 1) * 20]) else -90 for k in range(n)])
    med, hi = np.percentile(per, 50), np.percentile(per, 98); loud = np.clip((per - med) / max(6, hi - med), 0, 1); p = .30 * loud
    for t, g in ev:
        for k in range(int(t), min(n, int(t + 1.6) + 1)):
            v = .75 * g.get('laugh', 0) + .45 * g.get('yell', 0) + .35 * g.get('crowd', 0) + .3 * g.get('impact', 0) + .2 * g.get('gasp', 0)
            p[k] = max(p[k], .30 * loud[k] + min(.7, v))
    return np.round(np.clip(p, 0, 1), 3), float(med)


def heard(ev, a, b, lo=.18):
    g = {}
    for t, q in ev:
        if t + 1.3 > a and t + .3 < b:
            for k, v in q.items():
                if k not in ('speech', 'music') and v >= lo: g[k] = max(g.get(k, 0), v)
    return sorted(g.items(), key=lambda kv: -kv[1])


def who_said(words, dia):
    for w in words:
        o = [(min(w['e'], b) - max(w['s'], a), s) for a, b, s in dia if a < w['e'] + .1 and b > w['s'] - .1]; w['spk'] = max(o)[1] if o else None
    for i in range(1, len(words)):   # the last word of a sentence often lands on the next speaker by a hair
        a, b = words[i - 1], words[i]
        if a['spk'] is not None and b['spk'] not in (None, a['spk']) and a['w'][-1:] not in '.?!,' and b['w'][-1:] in '.?!' and b['s'] - a['e'] < .15: b['spk'] = a['spk']


def lines_of(words, dia):
    who_said(words, dia); L = []
    for i, w in enumerate(words):
        if L:
            pw = words[i - 1]; cur = L[-1]; n = i - cur[0]
            sp = w['spk'] is not None and pw.get('spk') is not None and w['spk'] != pw['spk']
            if not (pw['gap'] > .7 or sp or (pw['w'][-1:] in '.?!' and (n >= 5 or pw['gap'] > .25)) or n >= 22): cur[1] = i; continue
        L.append([i, i])
    return L


def story(d, name, m, words, dia, ev, pu, cuts, motion, fps, med, x, part=900.0):
    L = lines_of(words, dia); out = []; e = cce.env_db(x, win=1600, hop=800); f20 = 0.05
    def ldb(a, b): q = e[int(a / f20):max(int(a / f20) + 1, int(b / f20))]; return float(np.percentile(q, 90)) if len(q) else -90
    base = np.median([ldb(words[a]['s'], words[b]['e']) for a, b in L]) if L else med
    def mot(a, b): q = motion[int(a * fps):max(int(a * fps) + 1, int(b * fps))]; return float(np.mean(q)) if len(q) else 0.0
    def quiet(a, b):
        h = heard(ev, a, b); bits = [f'{k} {v:.0%}' for k, v in h[:3]]; mv = mot(a, b)
        if m.get('coarse'): return f'        ... {b - a:.1f}s no talking ({cce.tc(a)}-{cce.tc(b)})' + (': ' + ', '.join(bits) if bits else '')
        if mv > 6: bits.append('lots of movement' if mv > 14 else 'movement')
        nc = sum(a < c < b for c in cuts)
        if nc: bits.append(f'{nc} picture cut{"s" * (nc > 1)}')
        return f'        ... {b - a:.1f}s no talking ({cce.tc(a)}-{cce.tc(b)}): ' + (', '.join(bits) if bits else 'nothing heard, little movement: dead air, or a quiet reveal or stare. Check the sheet')
    head = [f'# {name}', f'{cce.tc(m["duration"])} long, ' + (f'{m["w"]}x{m["h"]} {m["fps"]:g} fps. {m.get("layout", {}).get("kind", "")}'.strip() if m['video'] else 'sound only: good for finding moments, get the picture of those minutes before editing'),
            'Lines: [time] speaker  w<first>-w<last>  (loudness vs this file; sounds heard)  text.   word(?) = not sure, listen/look before captioning.',
            '|w12 = a natural gap before word 12: start or end a beat there and the cut is clean. (w20) = just a counter, words touch there. ~ = no gap to the line before.',
            '"second listener" = another recogniser heard this instead: often better on shouting, sometimes invented.', '']
    prev = 0.0; opinions = 0
    for k, (a, b) in enumerate(L):
        s, t = words[a]['s'], words[b]['e']
        if s - prev > 1.2: out.append((prev, quiet(prev, s)))
        db = ldb(s, t) - base; note = []
        if db > 4: note.append(f'LOUD +{db:.0f}dB')
        elif db < -8: note.append(f'quiet {db:.0f}dB')
        note += [f'{g} {v:.0%}' for g, v in heard(ev, s, t)[:3]]
        mz = [q for u, q in ev if u + 1.3 > s and u + .3 < t]
        if mz and np.mean([q.get('music', 0) for q in mz]) > .35 and np.mean([q.get('speech', 0) for q in mz]) < .45: note.append('maybe a song, not talking')
        rate = (b - a + 1) / max(.3, t - s)
        if rate > 5.2: note.append('fast talk')
        txt = ['~'] if a and words[a - 1].get('glue') else []; last = a
        for i in range(a, b + 1):
            w = words[i]; txt.append(w['w'] + ('(?)' if w['lp'] < -.9 else ''))
            if i == b: break
            if w['gap'] > .45: txt.append(f'<{w["gap"]:.1f}s>')
            if not w.get('glue') and w['gap'] >= .05 and b - a > 3: txt.append(f'|w{i + 1}'); last = i + 1       # a natural gap: cutting here is free
            elif i + 1 - last >= 8: txt.append(f'(w{i + 1})'); last = i + 1
        txt = ' '.join(txt)
        sp = f'S{words[a]["spk"]}' if words[a].get('spk') is not None else '--'
        alt = ''
        if m['duration'] < 1200 and m.get('lang', 'en') in cce.TIMED and opinions < 40 and (min(w['lp'] for w in words[a:b + 1]) < -.9 or note and 'song' in note[-1]):      # not sure: ask the other recogniser
            alt = cce.second_opinion(x[int(max(0, s - .15) * cce.SR):int((t + .25) * cce.SR)], m.get('lang', 'en')); opinions += 1; alt = '' if cce.plain(alt) == cce.plain(''.join(w['w'] for w in words[a:b + 1])) else f'\n        second listener: {alt}' if alt else ''
        out.append((s, f'[{cce.tc(s)}-{cce.tc(t)}] {sp}  w{a}-w{b}' + (f'  ({"; ".join(note)})' if note else '') + f'\n        {txt}{alt}')); prev = t
    if m['duration'] - prev > 1.2: out.append((prev, quiet(prev, m['duration'])))
    parts = []
    np_ = max(1, int(np.ceil(m['duration'] / part)))
    for p in range(np_):
        body = [q for t, q in out if p * part <= t < (p + 1) * part or (p == np_ - 1 and t >= (p + 1) * part)]
        f = os.path.join(d, 'story.md' if np_ == 1 else f'story_{p + 1:02d}.md'); open(f, 'w', encoding='utf8').write('\n'.join(head + body) + '\n'); parts.append(f)
    return parts, L


def repeats(words):
    """an opening line that comes back later means the file already has a teaser at the front"""
    t = [cce.plain(w['w']) for w in words]
    for n in (6, 5, 4):
        if len(t) < 3 * n: continue
        k = t[:n]
        for j in range(n + 3, len(t) - n + 1):
            if sum(x == y for x, y in zip(k, t[j:j + n])) >= n - 1: return ' '.join(w['w'] for w in words[:n]), words[j]['s']
    return None


def one(path, out, a, seen):
    m = cce.probe(path)
    if not m or not (m['video'] or m['audio']): print('! unreadable, skipped:', path); return None
    h = cce.fhash(path)
    if h in seen: return dict(dup=seen[h], path=path)
    base = cce.slug(path); name = base; k = 2
    while os.path.exists(os.path.join(out, name, 'meta.json')) and cce.jload(os.path.join(out, name, 'meta.json'))['hash'] != h: name = f'{base}_{k}'; k += 1
    seen[h] = name; d = os.path.join(out, name); mf = os.path.join(d, 'meta.json')
    if os.path.exists(mf) and not a.force: return cce.jload(mf)
    os.makedirs(d, exist_ok=True); t0 = time.time(); print(f'- {os.path.basename(path)}  ({cce.tc(m["duration"])})', flush=True)
    m.update(slug=name, hash=h, file=os.path.basename(path), lang=a.lang)
    x = cce.pcm(path) if m['audio'] else np.zeros(int(m['duration'] * cce.SR), np.float32)
    ev = cce.sound_events(x) if m['audio'] else []
    mus = float(np.mean([g.get('music', 0) for _, g in ev])) if ev else 0.0; m['music'] = round(mus, 2)
    use_sep = a.music == 'on' or (a.music == 'auto' and mus > .45 and m['duration'] < 1200); m['sep'] = bool(use_sep)
    words = []
    if m['audio']:
        last = [0]
        def prog(p):
            if m['duration'] > 600 and p - last[0] > .1: last[0] = p; print(f'    listening {p:.0%}', flush=True)
        words = cce.transcribe(x, a.lang, progress=prog)
        # long recordings get a quick pass here; cut.py measures the exact edges again around every cut
        v = cce.voice_track(path, 0, m['duration'], music=True) if use_sep else cce.denoise(x) if m['duration'] < 900 else x
        ed = cce.Edges(v); cce.refine(words, ed, len(x) / cce.SR); g = cce.second_listen(words, x, ed, a.lang)
        if g:
            for w in words: w['s'] = w.get('n', w['s'])
            cce.refine(words, ed, len(x) / cce.SR); print(f'    second listen: {g} missed words added', flush=True)
        if a.lang not in cce.TIMED: cce.phrase_only(words)
    dia = cce.speakers(x) if (m['audio'] and not a.no_speakers and words and m['duration'] < 1800) else []
    if dia:   # rename speakers in order of how much they talk
        tot = {}
        for s, e, q in dia: tot[q] = tot.get(q, 0) + e - s
        rk = {q: i + 1 for i, (q, _) in enumerate(sorted(tot.items(), key=lambda kv: -kv[1]))}; dia = [(s, e, rk[q]) for s, e, q in dia]; m['speakers'] = {f'S{rk[q]}': round(t, 1) for q, t in tot.items()}
    cuts, motion, fps = [], np.zeros(1), 5
    if m['video']:
        m['coarse'] = m['duration'] >= 1200      # long recordings: picture cuts are measured later, only around the chosen moments
        fps = min(30, round(m['fps']))
        if not m['coarse']: cuts, motion, fps = shots.analyse(path, fps)
        sh, times, pics = sheets(path, m, d); m['sheets'] = [os.path.basename(s) for s in sh]; m['layout'] = face_layout(m, times, pics)
    pu, med = pulse(x, ev, words); parts, L = story(d, m['file'], m, words, dia, ev, pu, cuts, motion, fps, med, x)
    rp = repeats(words); m['teaser'] = dict(text=rp[0], again=rp[1]) if rp else None
    m.update(cuts=len(cuts), words=len(words), story=[os.path.basename(p) for p in parts], talk=round(sum(w['e'] - w['s'] for w in words) / max(1, m['duration']), 2))
    q = [w for w in words if w['lp'] < -.9]; m['unsure'] = len(q)
    cce.jdump(words, os.path.join(d, 'words.json'), None); mv = [round(float(motion[int(k * fps / 5):max(int(k * fps / 5) + 1, int((k + 1) * fps / 5))].mean()), 1) for k in range(int(len(motion) / fps * 5))] if len(motion) > 1 else []
    cce.jdump(dict(pulse=pu.tolist(), events=ev, shots=cuts, speakers=dia, motion5=mv), os.path.join(d, 'pulse.json'), None); cce.jdump(m, mf)
    print(f'    {len(words)} words, {len(cuts)} picture cuts, music {mus:.0%}, {time.time() - t0:.0f}s', flush=True)
    return m


def index(out, metas, dups, other):
    T = ['# Campaign footage', '', '| source | length | talk | speakers | picture | notes |', '|---|---|---|---|---|---|']
    for m in metas:
        nt = []
        if m.get('music', 0) > .4: nt.append(f'music under the talking ({m["music"]:.0%})')
        if m.get('teaser'): nt.append(f'already opens with a teaser that returns at {cce.tc(m["teaser"]["again"])}')
        if m.get('cuts', 0) / max(1, m['duration']) > .12: nt.append('already edited (many cuts)')
        if m.get('unsure', 0) > .08 * max(1, m.get('words', 1)): nt.append('hard to hear: check names and key words')
        T.append(f'| {m["slug"]} | {cce.tc(m["duration"])} | {m.get("talk", 0):.0%} | {len(m.get("speakers", {})) or "-"} | {m.get("w", 0)}x{m.get("h", 0)} {m.get("layout", {}).get("kind", "audio only")} | {"; ".join(nt)} |')
    T += ['', '## Loudest reactions found (a map of where to look, not a ranking of what is good)', 'Quiet punchlines, deadpan lines and visual jokes never show up here. Read the stories and look at the sheets for those.', '']
    pk = []
    for m in metas:
        P = cce.jload(os.path.join(out, m['slug'], 'pulse.json')); p = np.array(P['pulse'])
        if not len(p): continue
        s = np.convolve(p, np.ones(3) / 3, 'same').copy()
        for _ in range(max(2, min(12, int(m['duration'] / 60) + 2))):
            k = int(np.argmax(s))
            if s[k] < .22: break
            pk.append((float(s[k]), m['slug'], k, heard(P['events'], k - .5, k + 1.5)[:2])); s[max(0, k - 8):k + 9] = 0
    for v, n, k, h in sorted(pk, key=lambda q: -q[0])[:40]:
        T.append(f'- {v:.2f}  {n} @ {cce.tc(k)}  ' + ', '.join(f'{g} {z:.0%}' for g, z in h))
    if dups: T += ['', '## Exact duplicates skipped'] + [f'- {os.path.basename(p)} = {n}' for p, n in dups]
    if other:
        g = {}
        for o in other: g.setdefault('sound files' if o.lower().endswith(AUD) else 'pictures' if o.lower().endswith(IMG) else 'documents / other', []).append(o)
        T += ['', '## Other files in the folder'] + [f'- {k} ({len(v)}): ' + ', '.join(os.path.basename(q) for q in v[:60]) for k, v in g.items()]
    open(os.path.join(out, 'index.md'), 'w', encoding='utf8').write('\n'.join(T) + '\n'); cce.jdump([m['slug'] for m in metas], os.path.join(out, 'index.json'))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('src', nargs='+'); ap.add_argument('--out', default='work'); ap.add_argument('--lang', default='en')
    ap.add_argument('--no-speakers', action='store_true'); ap.add_argument('--music', default='auto', choices=['auto', 'on', 'off']); ap.add_argument('--force', action='store_true')
    a = ap.parse_args(); os.makedirs(a.out, exist_ok=True); v, other = collect(a.src)
    if not v: cce.die('no video or audio files found')
    seen, metas, dups = {}, [], []
    for f in v:
        m = one(f, a.out, a, seen)
        if not m: continue
        if 'dup' in m: dups.append((f, m['dup']))
        else: metas.append(m)
    index(a.out, metas, dups, other); print(f'\nRead {a.out}/index.md, then every story.md and sheet.')


if __name__ == '__main__': main()
