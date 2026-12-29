"""ce.py - helper for editing in CapCut. The scripts do the exact and boring part, CapCut does look, animation, captions, export.

  python ce.py setup "D:/whop ai v2"          once: checks tools, indexes the resources, makes the KIT files
  python ce.py find "awkward silence"         best song / sound / picture for a feeling, with the full path
  python ce.py path "ding sfx"                full path of one resource
  python ce.py hear VIDEO [--a 60 --b 200]    words with times -> VIDEO.words.json + VIDEO.txt (read the .txt)
  python ce.py words VIDEO --a 50 --b 80      every word with its start second (for from / to / limit in the plan)
  python ce.py sheet VIDEO [--a 0 --b 60 --step 2]   contact sheet with times -> one picture to look at
  python ce.py zoom VIDEO --a 30.5 [--crop 960,435,860]   one frame, with the crop drawn in
  python ce.py sync A.mp4 B.mp4 --a 60 --b 120       two recordings of the same call: offset of B for the plan
  python ce.py check PLAN.json                cuts, length, spacing of effects, missing files. Must say OK
  python ce.py build PLAN.json                clips/, title.png, labels, captions.srt, sfx.wav, music.wav, STEPS.md
  python ce.py preview PLAN.json              rough video in 20 s, without CapCut look: watch the story BEFORE clicking
  python ce.py finish EXPORT.mp4 PLAN.json    -14 LUFS, renames, checks words, length, picture -> final/
  python ce.py used "words that are said"     was this moment used before?   --add "title | words"  writes it down
  python ce.py time 01 render start|end       timer, python ce.py time report"""
import sys, os, json, subprocess, re, argparse, difflib, time, glob, math
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(H); CFG = os.path.join(ROOT, 'config.json'); sys.path.insert(0, H)
SR = 48000; FPS = 30
MED = ('.mp3', '.wav', '.m4a', '.png', '.jpg', '.jpeg', '.webp', '.mp4', '.mov', '.mkv', '.ttf', '.otf', '.cube')
COL = {'^': (113, 246, 30), '*': (237, 28, 36), '%': (92, 225, 255)}; WHITE = (255, 255, 255); YELLOW = (251, 255, 0)      # ^lime *red %cyan


def run(c, **k): return subprocess.run([str(x) for x in c], capture_output=True, env={**os.environ, 'PYTHONUTF8': '1'}, **k)
def ff(*a):
    r = run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *a])
    if r.returncode: sys.exit('ffmpeg: ' + r.stderr.decode('utf8', 'replace')[-600:])
def probe(f):
    r = run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,width,height,r_frame_rate:format=duration', '-of', 'json', f]); j = json.loads(r.stdout or b'{}')
    if not j.get('format'): sys.exit(f'cannot read {f}')
    v = next((s for s in j['streams'] if s['codec_type'] == 'video'), {}); a, b = map(float, v.get('r_frame_rate', '30/1').split('/')); return dict(dur=float(j['format']['duration']), w=v.get('width'), h=v.get('height'), fps=a / b if b else 30)
def cfg():
    if not os.path.exists(CFG): sys.exit('run first: python ce.py setup "path of the whop ai v2 folder"')
    return json.load(open(CFG, encoding='utf8'))
def res(name):
    """a file by path or by (part of) its name in the resource folder"""
    if os.path.exists(name): return os.path.abspath(name)
    I = cfg()['files']; n = os.path.basename(name).lower(); E = [p for p in I if os.path.basename(p).lower() == n] or [p for p in I if os.path.splitext(os.path.basename(p).lower())[0] == n] or [p for p in I if n in os.path.basename(p).lower()]
    return min(E, key=lambda p: len(os.path.basename(p))) if E else None
def pcm(f, ch=2, sr=SR, a=None, d=None):
    import numpy as np
    r = run(['ffmpeg', '-nostdin', '-v', 'error', *(['-ss', a] if a else []), '-i', f, *(['-t', d] if d else []), '-vn', '-ac', ch, '-ar', sr, '-f', 'f32le', '-']); return np.frombuffer(r.stdout, np.float32).reshape(-1, ch).copy()
def active(x):
    """loudness of the part where something is heard (dB)"""
    import numpy as np
    m = x.mean(1); n = SR // 20; q = np.array([np.sqrt((m[i:i + n] ** 2).mean()) for i in range(0, max(1, len(m) - n), n)]) + 1e-7; return float(20 * np.log10(np.percentile(q[q > q.max() * .06], 60)))
def wav(f, x):
    import numpy as np
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', f], input=np.clip(x, -1, 1).astype(np.float32).tobytes(), check=True)


# ------------------------------------------------------------------ setup, search
def setup(a):
    ok = True
    for t in ('ffmpeg', 'ffprobe'):
        try: run([t, '-version'])
        except FileNotFoundError: ok = False; print(f'MISSING {t}: winget install Gyan.FFmpeg, then open a new terminal')
    for m, p in (('numpy', 'numpy'), ('PIL', 'pillow'), ('cv2', 'opencv-python'), ('faster_whisper', 'faster-whisper')):
        try: __import__(m)
        except Exception: ok = False; print(f'MISSING python package: pip install {p}')
    if not os.path.isdir(a.x[0]): sys.exit(f'folder not found: {a.x[0]}')
    F = [os.path.join(d, f).replace('\\', '/') for d, _, fs in os.walk(a.x[0]) for f in fs if f.lower().endswith(MED)]
    json.dump(dict(resources=os.path.abspath(a.x[0]), files=F), open(CFG, 'w', encoding='utf8'), ensure_ascii=False, indent=0); print(len(F), 'resource files indexed')
    for n in ('ding sfx.mp3', 'fahhh sfx.mp3', 'akward sfx.mp3', 'camera flash sfx.mp3', 'riser sfx.mp3', 'Capcut Montserrat.ttf', 'BebasNeue-Regular.otf'):
        if not res(n): print('NOT FOUND in the resource folder:', n)
    if ok: kit()
    print('READY' if ok else 'fix the lines above, then run setup again')
def kit():
    """flash clips with transparency, same opacity curve as the owner's CapCut keyframes (frame 1 = 0 %, frame 2 = 80 %, end = 0 %)"""
    K = os.path.join(ROOT, 'KIT'); os.makedirs(K, exist_ok=True)
    for n, c, d in (('green', '0xAAF700', .5), ('red', '0xFF0000', .417), ('purple', '0xA114DE', .5), ('white', '0xFFFFFF', .3)):
        for s, z in (('square', '1080x1080'), ('full', '1080x1920')):
            ff('-f', 'lavfi', '-i', f'color=c={c}:s={z}:r=60:d={d}', '-vf', f'format=rgba,colorchannelmixer=aa=0.8,fade=t=out:st=0.0167:d={d - .0167:.4f}:alpha=1', '-c:v', 'prores_ks', '-profile:v', '4444', '-pix_fmt', 'yuva444p10le', f'{K}/flash_{n}_{s}.mov')
            ff('-f', 'lavfi', '-i', f'color=c={c}:s={z}', '-frames:v', '1', f'{K}/{n}_{s}.png')
    print('KIT made:', K)
def find(a):
    r = run([sys.executable, os.path.join(H, 'catalog.py'), ' '.join(a.x), *(['--kind', a.kind] if a.kind else [])]).stdout.decode('utf8', 'replace')
    for l in r.split('\n'):
        print(l[:330]); m = re.match(r'- `?(?:.*/)?([^`/:]+?\.\w{3,4})`?', l)
        if m and res(m[1]): print('     ->', res(m[1]))
def path_(a): print(res(' '.join(a.x)) or 'not found')


# ------------------------------------------------------------------ look and listen
def hear_words(f, a=0, b=None, model=None):
    from faster_whisper import WhisperModel
    M = WhisperModel(model or 'small.en', device='auto', compute_type='int8'); x = pcm(f, 1, 16000, a or None, (b - a) if b else None)[:, 0]
    S, _ = M.transcribe(x, word_timestamps=True, vad_filter=False, condition_on_previous_text=False, beam_size=5); return [dict(w=w.word.strip(), s=round(w.start + a, 2), e=round(w.end + a, 2), p=round(w.probability, 2)) for s in S for w in s.words]
def hear(a):
    f = a.x[0]; W = hear_words(f, a.a or 0, a.b, a.model); out = f + '.words.json'
    if os.path.exists(out) and (a.a or a.b): W = sorted([w for w in json.load(open(out, encoding='utf8')) if not (a.a or 0) <= w['s'] < (a.b or 1e9)] + W, key=lambda w: w['s'])
    json.dump(W, open(out, 'w', encoding='utf8'), ensure_ascii=False); L = []; o = ''; t0 = 0
    for i, w in enumerate(W):
        if not o: t0 = w['s']
        gap = W[i + 1]['s'] - w['e'] if i + 1 < len(W) else 9; o += w['w'] + ('(?)' if w['p'] < .4 else '') + ' '
        if gap > .6 or (w['w'][-1:] in '.?!' and len(o) > 50) or len(o) > 150: L.append(f'[{t0:7.2f}] {o.strip()}' + (f'   <{gap:.1f}s quiet>' if 1.2 < gap < 9 else '')); o = ''
    open(f + '.txt', 'w', encoding='utf8').write('\n'.join(L)); print(len(W), 'words ->', f + '.txt')
def words_(a):
    W = json.load(open(a.x[0] + '.words.json', encoding='utf8')); print(' '.join(f'{w["w"]}@{w["s"]:.2f}' for w in W if (a.a or 0) <= w['s'] <= (a.b or 1e9)))
def grab(v, t):
    import cv2
    v.set(cv2.CAP_PROP_POS_MSEC, max(0, t) * 1000); ok, m = v.read(); return m if ok else None
def sheet(a, f=None, out=None):
    import cv2, numpy as np
    f = f or a.x[0]; p = probe(f); s, e = a.a or 0, min(a.b or p['dur'], p['dur']); n = min(90, int((e - s) / a.step) + 1); W = 200 if p['w'] < p['h'] else 300; C = 9 if p['w'] < p['h'] else 6; v = cv2.VideoCapture(f); R = []
    for i in range(n):
        m = grab(v, s + i * a.step)
        if m is None: continue
        m = cv2.resize(m, (W, int(m.shape[0] * W / m.shape[1])), interpolation=cv2.INTER_AREA); cv2.rectangle(m, (0, 0), (62, 17), (0, 0, 0), -1); cv2.putText(m, '%.1f' % (s + i * a.step), (3, 13), 0, .45, (0, 255, 255), 1); R.append(m)
    while len(R) % C: R.append(R[0] * 0)
    out = out or f + '.sheet.jpg'; ok, b = cv2.imencode('.jpg', np.vstack([np.hstack(R[i:i + C]) for i in range(0, len(R), C)]), [1, 82]); open(out, 'wb').write(b.tobytes()); print('look at', out)
    if (e - s) / a.step + 1 > 90: print('only the first 90 pictures, use --a --b or a bigger --step')
def zoom(a):
    import cv2
    m = grab(cv2.VideoCapture(a.x[0]), a.a or 0)
    if a.crop:
        x, y, h = map(float, a.crop.split(',')); w = h * a.ratio; cv2.rectangle(m, (int(x - w / 2), int(y - h / 2)), (int(x + w / 2), int(y + h / 2)), (0, 255, 0), 4)
    for g in range(0, m.shape[1], 200): cv2.putText(m, str(g), (g, 22), 0, .6, (0, 255, 255), 2)
    for g in range(200, m.shape[0], 200): cv2.putText(m, str(g), (2, g), 0, .6, (0, 255, 255), 2)
    o = a.x[0] + '.frame.jpg'; ok, b = cv2.imencode('.jpg', m); open(o, 'wb').write(b.tobytes()); print('look at', o)


def sync(a):
    """same sound in two recordings: B second = A second + offset. Reads the same 'offset' as bottom in the plan"""
    import numpy as np
    s, e = a.a or 0, a.b or 60; big = a.search; A = pcm(a.x[0], 1, 8000, s, e - s)[:, 0]; t0 = max(0, s + a.guess - big); B = pcm(a.x[1], 1, 8000, t0, e - s + 2 * big)[:, 0]; w = min(len(A), int(8000 * 12)); O = []
    for i in range(0, len(A) - w + 1, w // 2):
        x = A[i:i + w]
        if active(np.repeat(x[:, None], 2, 1)) < -60: continue
        n = 1 << (len(B) + w).bit_length(); F = np.fft.rfft(B, n) * np.conj(np.fft.rfft(x, n)); c = np.fft.irfft(F / (np.abs(F) + 1e-9), n)[:len(B)]; k = int(np.argmax(c)); O.append((round(t0 + k / 8000 - s - i / 8000, 2), float(c[k] / (c.std() + 1e-9)), s + i / 8000))
    [print(f'A {t:7.1f} s: offset {o:+.2f} s, {"sure" if q > 14 else "weak"} ({q:.0f})') for o, q, t in O]; print('Same number in most "sure" lines = right. Two different numbers = each one hears the other late: take the one from a moment where B talks, then check the lips on a b, p or m')


# ------------------------------------------------------------------ the plan
def clean(w): return re.sub(r"[^\w$%\s]", '', w.replace('-', ' '), flags=re.U).lower().strip()
def load(f):
    import cuts
    P = json.load(open(f, encoding='utf8')); P['dir'] = os.path.dirname(os.path.abspath(f)); sp = P.setdefault('speed', 1.05); P.setdefault('style', 'square'); t = 0; bad = []; look = []
    for i, p in enumerate(P['pieces']):
        q = p['file'] if os.path.isabs(p['file']) else os.path.join(P['dir'], p['file'])
        if not os.path.exists(q): sys.exit(f'piece {i}: file not found {q}')
        p['path'] = q; wf = q + '.words.json'; W = json.load(open(wf, encoding='utf8')) if os.path.exists(wf) else []
        if p.get('silent'): p['a'], p['b'], p['v'], p['w'] = p['from'], p['to'], (p['from'] if p.get('mute') else None), []
        else:
            c = cuts.fit(q, p['from'], p['to'], p.get('limit'), sp, brk=cuts.BREAK + .04); p['a'] = round(c['s0'] - p.get('lead', 0), 3); p['b'] = round(c['s1'] + p.get('hold', 0), 3); p['v'] = c['vend'] or (round(c['s1'] - (cuts.BREAK + .04) * sp + .02, 3) if p.get('mute') else None); fix = {float(k): v for k, v in p.get('fix', {}).items()}
            p['w'] = [[w['s'], w['e'], next((v for k, v in fix.items() if abs(k - w['s']) < .03), w['w'])] for w in W if p['from'] - .03 <= w['s'] <= p['to'] + .03] or [[p['from'], p['to'], '?']]
            if not W: look.append(f'piece {i}: no words file, run: python ce.py hear "{q}"')
            if not c['sure']: look.append(f'piece {i}: not sure where the last word "{p["w"][-1][2]}" ends, look and listen there')
            k = cuts.talk_after(q, p['to'], min(p['v'] or 9e9, p['b']))
            if k and not p.get('ok'): bad.append(f'piece {i}: quiet from {k[0]}, then a voice again from {k[1]}: that is the start of the next sentence. Put "limit": {k[1] - .03:.2f} (or "ok": "why" when it is a laugh)')
        p['t0'] = t; p['len'] = (p['b'] - p['a']) / sp; t += p['len']; p['t1'] = t
    P['len'] = t; P['bad'] = bad; P['look'] = look; return P
def at(P, e, k='at'):
    p = P['pieces'][e['piece']]; x = e.get(k)
    return p['t0'] if x is None or x == 'start' else p['t1'] if x == 'end' else p['t0'] + (float(x) - p['a']) / P['speed']
def words(P):
    O = []
    for p in P['pieces']:
        for j, (s, e, w) in enumerate(p['w']):
            c = clean(w)
            if not c: continue
            c = c.split()
            n = p['w'][j + 1][0] if j + 1 < len(p['w']) else (p['v'] or p['b'] - .3); g = lambda z: p['t0'] + (z - p['a']) / P['speed']; a, b = g(s), min(g(min(n, max(e, s + .15))), g(s) + .6); L = [len(x) + 2 for x in c]
            for k, x in enumerate(c): O.append([round(a + (b - a) * sum(L[:k]) / sum(L), 3), round(a + (b - a) * sum(L[:k + 1]) / sum(L), 3), x])   # one word per caption, always
    for i in range(1, len(O)):   # fast talk: at least 0.1 s per word
        if O[i][0] - O[i - 1][0] < .1: O[i][0] = round(O[i - 1][0] + .1, 3); O[i][1] = max(O[i][1], round(O[i][0] + .1, 3))
    for x, y in zip(O, O[1:]): x[1] = min(x[1], y[0])
    return O
def events(P):
    E = [dict(t=0, what='opening', file=P.get('opening', 'akward sfx.mp3'), db=7)]
    for i, p in enumerate(P['pieces']):
        if i and p.get('join') == 'flash': E.append(dict(t=p['t0'], what='camera flash', file='camera flash sfx.mp3', db=7, cut=True))
    for r in P.get('risers', []): E.append(dict(t=at(P, r) - (.15 if r.get('at') in (None, 'start') and P['pieces'][r['piece']].get('join') == 'flash' else 0), what='riser', file=r.get('file', 'riser sfx.mp3'), db=r.get('db', -6), end=True, len=r.get('len')))
    for e in P.get('effects', []): E.append(dict(t=at(P, e), what=(e['flash'] + ' flash') if e.get('flash') else 'sound', file=e.get('file'), db=e.get('db', -6), flash=e.get('flash'), max=e.get('max'), why=e.get('why', '')))
    for e in P.get('popups', []): E.append(dict(t=at(P, e), what='pop-up ' + e['img'], file=e.get('file', 'shock sfx.mp3'), db=e.get('db', -6), start=True, img=e['img'], len=e.get('len', 1.0), why=e.get('why', '')))
    return sorted(E, key=lambda e: e['t'])
def check(a, P=None, quiet=False):
    P = P or load(a.x[0]); B, L = P['bad'], P['look']; lo, hi = P.get('limits', [15, 25]); E = events(P)
    if not lo <= P['len'] <= hi and not P.get('len_ok'): B.append(f'{P["len"]:.1f} s long, must be {lo} to {hi} s. Take a whole piece out or in, never speed up')
    for i, p in enumerate(P['pieces']):
        if i and p.get('join') not in ('flash', 'cut'): B.append(f'piece {i}: "join" missing. flash = other topic, time, place. cut = same talk goes on')
        boxes = [(p.get('crop'), probe(p['path']))]
        if P['style'] == 'half':
            q = p.get('bottom')
            if not q or not p.get('crop'): B.append(f'piece {i}: Streamer Half needs "crop" and "bottom" with file and crop'); continue
            q['path'] = q['file'] if os.path.isabs(q['file']) else os.path.join(P['dir'], q['file']); boxes.append((q.get('crop'), probe(q['path'])))
        for c, m in boxes:
            if c and P['style'] != 'full' and (c[0] - c[2] * R(P) / 2 < -1 or c[0] + c[2] * R(P) / 2 > m['w'] + 1 or c[1] - c[2] / 2 < -1 or c[1] + c[2] / 2 > m['h'] + 1): B.append(f'piece {i}: crop {c} goes over the edge of the picture {m["w"]}x{m["h"]}')
    for e in E:
        if e.get('file') and not res(e['file']): B.append(f'sound not found: {e["file"]}')
        if e.get('img') and not res(e['img']): B.append(f'picture not found: {e["img"]}')
        if e['what'] not in ('opening', 'camera flash', 'riser') and not e.get('why'): L.append(f'{e["t"]:.2f} s {e["what"]}: no "why". No reason = no effect')
    V = [e for e in E if e['what'] not in ('riser',)]
    for x, y in zip(V, V[1:]):
        if y['t'] - x['t'] < .95 and x['what'] != 'opening': L.append(f'{x["what"]} {x["t"]:.2f} and {y["what"]} {y["t"]:.2f}: less than 1 s apart')
        if x['what'] == y['what'] and 'flash' in x['what'] and x['what'] != 'camera flash': L.append(f'two times {x["what"]} in a row ({x["t"]:.2f}, {y["t"]:.2f})')
    if not P.get('music') or not res(P['music']['file']): B.append('music missing or not found')
    if not quiet or B:
        print('READ THIS LIKE A STRANGER:'); [print(f' {i} {p["t0"]:5.2f}-{p["t1"]:5.2f} [{p.get("join", "start")}] ' + (' '.join(w[2] for w in p['w']) or '(no words)')) for i, p in enumerate(P['pieces'])]
        [print('LOOK ', x) for x in L]; [print('FIX  ', x) for x in B]; print(f'{"OK" if not B else "NOT OK"}, {P["len"]:.1f} s')
    if B: sys.exit(1)
    return P
def R(P): return dict(square=1.0, half=1080 / 960, full=1080 / 1920)[P['style']]


# ------------------------------------------------------------------ build
def vf(box, ratio, w, h, gamma=1.0):
    c = '' if not box else 'crop={}:{}:{}:{},'.format(int(box[2] * ratio) // 2 * 2, int(box[2]) // 2 * 2, max(0, int(box[0] - box[2] * ratio / 2)), max(0, int(box[1] - box[2] / 2)))
    return c + f'scale={w}:{h}:flags=lanczos,setsar=1' + (f',eq=gamma={gamma}' if gamma != 1 else '')
def clip(P, i, out):
    p = P['pieces'][i]; sp = P['speed']; d = p['b'] - p['a']; g = max(-8, min(18, -17 - p['lev'])) if p['lev'] > -60 else 0; st = P['style']; W, HH = {'square': (1080, 1080), 'half': (1080, 960), 'full': (1080, 1920)}[st]
    af = f'[0:a]volume={g:.1f}dB,alimiter=limit=0.8:level=0' + (f',afade=t=out:st={p["v"] - p["a"]:.3f}:d=0.03' if p['v'] and p['v'] > p['a'] else ',volume=0' if p['v'] else '') + f',afade=t=in:d=0.012,rubberband=tempo={sp}:pitch={P.get("pitch", sp)},apad[a]'
    inp = ['-ss', f'{p["a"]:.3f}', '-t', f'{d:.3f}', '-i', p['path']]
    if st == 'half':
        q = p['bottom']; bf = q['path']; inp += ['-ss', f'{p["a"] + q.get("offset", 0):.3f}', '-t', f'{d:.3f}', '-i', bf]
        v = f'[0:v]{vf(p["crop"], R(P), W, HH, p.get("gamma", 1))}[x];[1:v]{vf(q["crop"], R(P), W, HH, q.get("gamma", 1))}[y];[x][y]vstack'
    else: v = f'[0:v]{vf(p.get("crop"), R(P), W, HH, p.get("gamma", 1))}'
    n = round(p['t1'] * FPS) - round(p['t0'] * FPS)   # whole frames, so sounds and captions stay in sync over the whole timeline
    ff(*inp, '-filter_complex', f'{v},setpts=PTS/{sp},fps={FPS},tpad=stop_mode=clone:stop_duration=1,format=yuv420p[v];{af}', '-map', '[v]', '-map', '[a]', '-frames:v', n, '-t', f'{n / FPS:.4f}', '-c:v', 'libx264', '-preset', 'fast', '-crf', '14', '-g', '30', '-c:a', 'aac', '-b:a', '256k', '-ar', SR, out)
def font(n, s):
    from PIL import ImageFont
    return ImageFont.truetype(res(n) or sys.exit(f'font not found: {n}'), s)
def emoji(n):
    from PIL import Image
    n = n.replace('_', ' '); f = res(n if '.' in n else n + '.png'); e = Image.open(f).convert('RGBA') if f else None; return e.crop(e.getchannel('A').getbbox()) if e else None
def text(lines, fnt, size, y, wmax, second=WHITE, stroke=.07, gap=1.18, caps=False, base=None):
    """title or label on a clear 1080x1920 picture. Marks: ^lime *red %cyan before a word, {skull} = picture from the resource folder, a space in the name is written _ : {crying_sob}"""
    from PIL import Image, ImageDraw
    im = Image.new('RGBA', (1080, 1920)); d = ImageDraw.Draw(im); L = [[w for w in l.split()] for l in lines]
    def width(l, f): return sum((f.size * .95 if w[0] == '{' else f.getlength((w[1:] if w[0] in COL else w).upper() if caps else (w[1:] if w[0] in COL else w))) for w in l) + f.getlength(' ') * (len(l) - 1) * 1.0
    f = font(fnt, size)
    while max(width(l, f) for l in L) > wmax: size -= 1; f = font(fnt, size)
    for i, l in enumerate(L):
        x = 540 - width(l, f) / 2; cap = f.getbbox('H')[3] - f.getbbox('H')[1]; yy = y + i * size * gap if base is None else base + (-size * .125 - cap if i == 0 else size * .125); top = f.getbbox('H')[1]
        for w in l:
            if w[0] == '{':
                e = emoji(w[1:-1])
                if e is None: print('emoji picture not found:', w, '- add it in CapCut'); continue
                s = int(size * .9); e.thumbnail((s, s)); e = e if max(e.size) == s else e.resize((s, max(1, round(s * e.height / e.width)))); im.alpha_composite(e, (int(x - size * .04), int(yy + cap / 2 - e.height / 2))); x += size * .95 + f.getlength(' '); continue
            c = COL[w[0]] if w[0] in COL else (WHITE if i == 0 else second); t = w[1:] if w[0] in COL else w; t = t.upper() if caps else t
            d.text((x, yy - top), t, font=f, fill=c, stroke_width=max(2, round(size * stroke)), stroke_fill=(0, 0, 0)); x += f.getlength(t) + f.getlength(' ')
    return im
def titles(P, D):
    L = P['title']
    if P['style'] == 'half': im = text(L, 'BebasNeue-Regular.otf', 92, 0, 980, YELLOW, .085, caps=True, base=960)
    else: s = P.get('title_size', 72); im = text(L, P.get('title_font', 'Capcut Montserrat.ttf'), s, 400 - len(L) * s * 1.18, 1000, WHITE, .05)
    im.save(f'{D}/title.png')
    for i, l in enumerate(P.get('labels', [])):
        im = text([' '.join('^' + w for w in l['text'].split())], 'Capcut Montserrat.ttf', l.get('size', 58), l.get('y', 470), 960); im.save(f'{D}/label_{i + 1:02d}.png')   # labels are lime, the text is shown exactly as written
def hit(x):
    """first loud point (90 % of the peak) in seconds"""
    import numpy as np
    m = np.abs(x).max(1); return float(np.argmax(m >= m.max() * .9)) / SR
def sound(P, D):
    import numpy as np
    N = int(P['len'] * SR) + SR; mix = np.zeros((N, 2), np.float32); W = words(P); V = -17.0
    for e in events(P):
        if not e.get('file'): continue
        x = pcm(res(e['file'])); m = np.abs(x).max(1); x = x[int(np.argmax(m > m.max() * .02)):]; h = hit(x)
        if e.get('max'): x = x[:int(e['max'] * SR)]
        x = x * 10 ** ((V + e['db'] - active(x)) / 20); pk = np.abs(x).max(); x = x * min(1, .8 / pk)
        if e.get('end'):   # riser: its loudest end sits on the flash
            z = int(np.argmax(np.abs(x).max(1) >= np.abs(x).max() * .9) + .02 * SR); x = x[:z]; x = x[-int(e['len'] * SR):] if e.get('len') else x; s = e['t'] - len(x) / SR
        elif e.get('cut'): s = e['t'] - .15; x = x[:int(.45 * SR)]
        elif e['what'] == 'opening' or e.get('start'): s = e['t']
        else: s = e['t'] - min(h, .25) + (1 / 60 if e.get('flash') else 0)
        n = min(len(x), int(.03 * SR)); x[-n:] *= np.linspace(1, 0, n)[:, None]; i = int(s * SR)
        if i < 0: x = x[-i:]; i = 0
        x = x[:N - i]; mix[i:i + len(x)] += x
        e['spoken'] = any(a <= e['t'] < b for a, b, _ in W)
    wav(f'{D}/sfx.wav', mix[:int(P['len'] * SR)]); m = P['music']; f = res(m['file']); x = pcm(f, a=m.get('start') or None); n = int(P['len'] * SR); end = int(m['end'] * SR) if m.get('end') else len(x); x = x[:end]
    while len(x) < n: x = np.concatenate([x, x])
    x = x[:n] * 10 ** ((V - m.get('under', 11) - active(x[:n])) / 20); x[-int(.25 * SR):] *= np.linspace(1, 0, int(.25 * SR))[:, None]; wav(f'{D}/music.wav', x)
def srt(P, D):
    f = lambda t: (lambda m: '%02d:%02d:%02d,%03d' % (m // 3600000, m // 60000 % 60, m // 1000 % 60, m % 1000))(round(t * 1000)); open(f'{D}/captions.srt', 'w', encoding='utf8').write('\n'.join(f'{i + 1}\n{f(a)} --> {f(b)}\n{w}\n' for i, (a, b, w) in enumerate(words(P))))
def build(a):
    from concurrent.futures import ThreadPoolExecutor
    P = check(a, quiet=True); D = os.path.join(P['dir'], 'capcut_' + P['name']).replace('\\', '/'); C = D + '/clips'; os.makedirs(C, exist_ok=True)
    for f in glob.glob(C + '/*.mp4'): os.remove(f)
    for p in P['pieces']: p['lev'] = active(pcm(p['path'], a=p['a'], d=p['b'] - p['a'])) if p['v'] != p['a'] else -99
    names = [f'{C}/{i + 1:02d}_{(clean(p["w"][0][2]) if p["w"] else "picture").replace(" ", "")[:12]}.mp4' for i, p in enumerate(P['pieces'])]
    with ThreadPoolExecutor(3) as ex: list(ex.map(lambda i: clip(P, i, names[i]), range(len(names))))
    titles(P, D); srt(P, D); sound(P, D); steps(P, D, names); print('OK. Read', D + '/STEPS.md')
def steps(P, D, names):
    sq = P['style'] == 'square'; T = lambda t: '%d:%02d.%02d' % (t // 60, t % 60, round(t % 1 * 100) % 100); E = events(P); pos = {'square': '(centre of the canvas, scale so that it is 1080 wide)', 'half': '(full frame)', 'full': '(full frame)'}[P['style']]
    L = [f'# {P["name"]}: {P["len"]:.2f} s, 1080x1920, 30 fps, style {P["style"]}', '', '1. Import the whole folder `' + D + '` into the project media (Import > From device, File name box: paste the path).', '2. Main track, in this order, touching each other, ' + pos + ':']
    L += [f'   - {T(p["t0"])} `{os.path.basename(n)}` {p["len"]:.2f} s' + (' **Camera Flash transition 0.3 s in front of it**' if p.get('join') == 'flash' and i else '') for i, (p, n) in enumerate(zip(P['pieces'], names))]
    L += ['3. First clip: Animation > In > Swoosh, 0.5 s.', '4. Filter track over all clips: Night-view Color 100. Effect: Sharpen Edges (Blur 0, Sharpen 25, Size 5, Range 100, Filters 0). Both UNDER title, captions, flashes and pop-ups.']
    Z = [(i, z) for i, p in enumerate(P['pieces']) for z in p.get('zooms', [])]
    if Z: L += ['5. Zooms (scale keyframes on the clip):'] + [f'   - clip {i + 1}: {T(at(P, dict(piece=i, at=z["at"])))} scale {z.get("from", 100)} -> {T(at(P, dict(piece=i, at=z["at"])) + z.get("dur", .3))} scale {z["to"]}, face stays in the centre' for i, z in Z]
    F = [e for e in E if e.get('flash')]
    if F: L += ['6. Colour flashes from KIT (track above the picture, below title and captions). First visible frame = the time:'] + [f'   - {T(e["t"])} `flash_{e["flash"]}_{"square" if sq else "full"}.mov`' for e in F]
    U = [e for e in E if e.get('img')]
    if U: L += ['7. Pop-ups (same size as the picture window, whole image visible): Animation In Swoosh 0.3 s, Out Fade out 0.6 s:'] + [f'   - {T(e["t"])} `{res(e["img"])}` {e["len"]:.1f} s' for e in U]
    if P.get('labels'): L += ['8. Labels (full canvas png, no scaling):'] + [f'   - {T(at(P, l, "from"))} to {T(at(P, l, "to"))} `label_{i + 1:02d}.png`  {l["text"]}' for i, l in enumerate(P['labels'])]
    L += [f'9. `title.png` on the top track, 0:00.00 to {T(P["len"])}, full canvas, no scaling.', '10. Audio: `sfx.wav` at 0:00.00 (0 dB) and `music.wav` at 0:00.00 (0 dB). All sounds are already inside, in sync. Do not add them again. Camera Flash transition: its own CapCut sound stays off.',
          '11. Captions: import `captions.srt` (Captions > Import / Add captions > file). If this version cannot: Auto captions with sfx and music muted, then correct the words with captions.srt. Style: Montserrat, first preset, Shadow on, Position Y ' + ('0' if P['style'] != 'half' else 'about 250 (just above the title, not on a mouth)') + ', caption animation Color Bounce, apply to all.',
          '12. Look at one frame of every point above, then export 1080x1920, 30 fps, H.264, higher bitrate.', f'13. `python ce.py finish EXPORT.mp4 plan.json`', '', 'Sound list (inside sfx.wav, only to check):'] + [f'- {T(e["t"])} {e["what"]}: {e.get("file")} {e["db"]:+} dB against the voice' + (', on a spoken word' if e.get('spoken') and e['what'] not in ('opening', 'camera flash') else '') for e in E]
    open(D + '/STEPS.md', 'w', encoding='utf8').write('\n'.join(L))


def preview(a):
    """rough version of a built plan: cut, title, labels, flashes, pop-ups, sound. No filter, no captions, no animations"""
    P = load(a.x[0]); D = os.path.join(P['dir'], 'capcut_' + P['name']).replace('\\', '/'); C = sorted(glob.glob(D + '/clips/*.mp4')); sq = P['style'] == 'square'
    if len(C) != len(P['pieces']): sys.exit('build first')
    I = []; [I.extend(['-i', c]) for c in C]; n = len(C); k = n; g = ''.join(f'[{i}:v][{i}:a]' for i in range(n)) + f'concat=n={n}:v=1:a=1[c][va];[c]' + ('pad=1080:1920:0:420,' if sq else '') + 'null[v0]'; o = 0
    def add(img, t0, t1, flt='null', xy='0:0', loop=True):
        nonlocal g, k, o
        I.extend((['-loop', '1', '-framerate', '30', '-t', f'{t1 - t0:.3f}'] if loop else []) + ['-i', img]); g += f";[{k}:v]format=rgba,{flt},setpts=PTS-STARTPTS+{t0:.3f}/TB[i{k}];[v{o}][i{k}]overlay={xy}:enable='between(t,{t0:.3f},{t1:.3f})':eof_action=pass[v{o + 1}]"; k += 1; o += 1
    for e in events(P):
        if e.get('img'): add(res(e['img']), e['t'], e['t'] + e['len'], 'scale=1080:1080:force_original_aspect_ratio=decrease', '(W-w)/2:(H-h)/2')
        if e.get('flash'): add(f'{ROOT}/KIT/flash_{e["flash"]}_{"square" if sq else "full"}.mov', e['t'], e['t'] + .5, xy='0:420' if sq else '0:0', loop=False)
    for i, l in enumerate(P.get('labels', [])): add(f'{D}/label_{i + 1:02d}.png', at(P, l, 'from'), at(P, l, 'to'))
    add(f'{D}/title.png', 0, P['len']); I.extend(['-i', D + '/sfx.wav', '-i', D + '/music.wav'])
    ff(*I, '-filter_complex', g + f';[v{o}]scale=540:960,format=yuv420p[v];[va][{k}:a][{k + 1}:a]amix=3:normalize=0,alimiter=limit=0.9:level=0[a]', '-map', '[v]', '-map', '[a]', '-r', 30, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '23', '-c:a', 'aac', '-t', f'{P["len"]:.3f}', f'{D}/preview.mp4')
    a.a, a.b, a.step = 0, None, .5; sheet(a, f'{D}/preview.mp4', f'{D}/preview.jpg')


# ------------------------------------------------------------------ after the export
def loud(f):
    e = run(['ffmpeg', '-nostdin', '-hide_banner', '-i', f, '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-']).stderr.decode('utf8', 'replace'); return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', e)[-1])
def finish(a):
    import cv2, numpy as np
    f = a.x[0]; P = load(a.x[1]); O = os.path.join(P['dir'], 'final'); os.makedirs(O, exist_ok=True); out = f'{O}/{P["name"]}.mp4'; i, _ = loud(f); bad = []
    for lim in (.78, .72, .66):
        ff('-i', f, '-map', '0:v', '-map', '0:a', '-c:v', 'copy', '-af', f'volume={max(-6, min(9, -14 - i)):.2f}dB,aresample=192000,alimiter=limit={lim}:level=0:attack=2:release=60,aresample=48000', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out); I, pk = loud(out)
        if pk < -1: break
    m = probe(out); ok = lambda c, t: print(('ok    ' if c else 'FIX   ') + t) or (c or bad.append(t))
    ok((m['w'], m['h']) == (1080, 1920), f'size {m["w"]}x{m["h"]}'); ok(abs(m['fps'] - 30) < .1, f'{m["fps"]:.0f} fps'); ok(abs(m['dur'] - P['len']) < .35, f'{m["dur"]:.2f} s, plan {P["len"]:.2f} s'); ok(abs(I + 14) < 1.2, f'{I:.1f} LUFS, peak {pk:.1f} dB')
    a.a, a.b, a.step = 0, None, .5; sheet(a, out, out + '.sheet.jpg')
    try: H_ = [clean(w['w']) for w in hear_words(out)]
    except Exception as x: H_ = None; print('LOOK  could not listen:', str(x)[:120])
    if H_ is not None:
        W = [w for _, _, c in words(P) for w in c.split()]; near = lambda w: any(difflib.SequenceMatcher(None, w, h).ratio() > .74 for h in H_); miss = [w for w in W if len(w) > 2 and not near(w)]; print(f'{"ok   " if len(miss) <= len(W) * .15 else "FIX  "} {len(W) - len(miss)} of {len(W)} words heard', ('| not heard: ' + ', '.join(miss)) if miss else '')
        for n, p in enumerate(P['pieces']):
            l = clean(p['w'][-1][2]).split() if p['w'] else []
            if l and not near(l[-1]): print(f'LOOK  last word of piece {n} "{l[-1]}" ({p["t1"]:.1f} s) not understood: chopped, or only misheard? Listen to that spot')
    print('PASSED' if not bad else 'NOT READY', out, '\nNow look at the sheet: framing, captions off the face, flash on the right frame, title on every picture, last picture')


# ------------------------------------------------------------------ logs
def used(a):
    f = os.path.join(ROOT, 'used_moments.txt'); T = open(f, encoding='utf8').read().split('\n') if os.path.exists(f) else []
    if a.add: open(f, 'a', encoding='utf8').write(time.strftime('%Y-%m-%d') + ' | ' + a.add + '\n'); print('written'); return
    q = clean(' '.join(a.x)).split(); G = {tuple(q[i:i + 3]) for i in range(len(q) - 2)} or {tuple(q)}; R_ = []
    for l in T:
        w = clean(l).split(); s = G & {tuple(w[i:i + len(next(iter(G)))]) for i in range(len(w))}
        if s: R_.append((len(s), l))
    print('\n'.join(f'USED ({n}) {l[:200]}' for n, l in sorted(R_, reverse=True)[:4]) or 'free')
def timer(a):
    f = os.path.join(ROOT, 'times.csv')
    if a.x[0] != 'report': open(f, 'a').write(f'{time.time():.0f},{",".join(a.x)}\n'); return
    S, o = {}, {}
    for l in open(f):
        t, *k, e = l.strip().split(','); k = tuple(k)
        if e == 'start': o[k] = float(t)
        elif k in o: S[k] = S.get(k, 0) + float(t) - o.pop(k)
    for k, v in S.items(): print(' '.join(k), '%d:%02d' % (v // 60, v % 60))


if __name__ == '__main__':
    for s in (sys.stdout, sys.stderr): s.reconfigure(encoding='utf8', errors='replace')
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument('cmd'); p.add_argument('x', nargs='*'); p.add_argument('--a', type=float); p.add_argument('--b', type=float); p.add_argument('--step', type=float, default=2); p.add_argument('--crop'); p.add_argument('--ratio', type=float, default=1.0); p.add_argument('--kind'); p.add_argument('--model'); p.add_argument('--add'); p.add_argument('--guess', type=float, default=0); p.add_argument('--search', type=float, default=30); a = p.parse_args()
    F = dict(setup=setup, find=find, path=path_, hear=hear, words=words_, sheet=sheet, sync=sync, zoom=zoom, check=check, build=build, preview=preview, finish=finish, used=used, time=timer)
    if a.cmd not in F: sys.exit(__doc__)
    F[a.cmd](a)
