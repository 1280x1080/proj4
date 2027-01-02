#!/usr/bin/env python3
"""Black Bars MEME Style: black 9:16 canvas, short title with coloured words, 1:1 video in the middle. Everything it needs is in this folder (STYLE.md first).

  python3 black_bars_meme.py render spec.json      the video          python3 black_bars_meme.py still spec.json 0.5,2      single frames to check first
  python3 black_bars_meme.py cuts spec.json        only the cut check: is every last word complete? (render and sound run it too and refuse a bad cut)
  python3 black_bars_meme.py sound spec.json       only the sound new, picture stays (after changing music, sfx, levels, not times)
  python3 black_bars_meme.py template "This ^movie is %peak 😭" out.png      only the black template with a see-through hole for the video (to drop into CapCut)
spec.json: see example_spec.json. Title marks in front of a word: ^lime %cyan *red ~yellow. Captions: Color Bounce Shadow, do not ask the user."""
import sys, os, json, glob, re, subprocess, urllib.request
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); L = json.load(open(HERE + '/layout.json')); W, H = L['canvas']; V = L['video']; FPS = 30
CAPTIONS = {'color bounce shadow': 'shadow', 'color bounce stroke': 'stroke', 'color bounce shadow + stroke': 'shadow_stroke', 'none': None}
def find(n, extra=()):
    for d in (HERE, HERE + '/emoji', HERE + '/sfx', HERE + '/songs', *extra, *glob.glob(HERE + '/../../anims/*'), *glob.glob('/tmp/claude-0/*/*/scratchpad/res/*'), *glob.glob('/tmp/claude-0/*/*/scratchpad/camp10/emoji')):
        if os.path.exists(f'{d}/{n}'): return f'{d}/{n}'
    return n if os.path.isabs(n) and os.path.exists(n) else None
def need(n, *a): return find(n, *a) or sys.exit(f'missing file: {n} (put it into this folder)')
font = lambda s: ImageFont.truetype(need(L['font']), s)
# ---- emoji: always iOS (Apple) pictures, never the font of the computer
EMO = re.compile('[\U0001F1E6-\U0001F1FF\U0001F300-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF][\uFE0F\U0001F3FB-\U0001F3FF]*(?:\u200D[\U0001F300-\U0001FAFF\u2600-\u27BF][\uFE0F\U0001F3FB-\U0001F3FF]*)*')
def emoji(e):
    names = ['-'.join(f'{ord(c):x}' for c in e), '-'.join(f'{ord(c):x}' for c in e if c != '\uFE0F')]
    for n in names:
        if find(n + '.png'): return Image.open(find(n + '.png')).convert('RGBA')
    for n in names:                                                             # not in the folder yet: Apple set of the open emoji-data project
        try:
            os.makedirs(HERE + '/emoji', exist_ok=True); b = urllib.request.urlopen(f'https://cdn.jsdelivr.net/gh/iamcal/emoji-data@master/img-apple-160/{n}.png', timeout=20).read(); open(f'{HERE}/emoji/{n}.png', 'wb').write(b); return Image.open(f'{HERE}/emoji/{n}.png').convert('RGBA')
        except Exception: pass
    sys.exit(f'iOS emoji {e} ({names[0]}.png) is missing: put the picture into the folder "emoji"')
def tokens(t):
    """[('text', 'hello '), ('emoji', '😭'), ...]"""
    o = []; p = 0
    for m in EMO.finditer(t): o += [('text', t[p:m.start()])] * (m.start() > p) + [('emoji', m.group())]; p = m.end()
    return o + [('text', t[p:])] * (p < len(t))
def width(t, f): return sum(f.getlength(x) if k == 'text' else L['emoji']['size'] for k, x in tokens(t))
def words(t):
    """[[(kind, text, colour), ...] per word]: an emoji sticks to the word before it"""
    o = []
    for w in t.split():
        c = {'^': 'lime', '%': 'cyan', '*': 'red', '~': 'yellow'}.get(w[0]); q = [(k, x, tuple(L['highlight'][c]) if c else (255, 255, 255)) for k, x in tokens(w[1:] if c else w)]
        if o and q[0][0] == 'emoji': o[-1] += q
        else: o.append(q)
    return o
def wlen(w, f, z): return sum(f.getlength(x) if k == 'text' else z * (L['emoji']['size'] + L['emoji']['gap']) for k, x, _ in w)
def layout(t):
    """one line whenever it fits (letters may shrink from 78 to 62), else 2 lines"""
    T = L['title']; rows = [words(x) for x in t.split('\n')]; mx = T['max_width']
    for size in range(T['size'], T['min_size'] - 1, -1):
        f = font(size); z = size / T['size']; sp = f.getlength(' '); tot = lambda r: sum(wlen(w, f, z) for w in r) + sp * (len(r) - 1)
        if all(tot(r) <= mx for r in rows): return rows, f, z, sp, tot
    if len(rows) > 1: sys.exit('title is too long: make it shorter')
    w = rows[0]; n = min(range(1, len(w)), key=lambda n: max(tot(w[:n]), tot(w[n:]))); rows = [w[:n], w[n:]]           # 2 even lines
    for size in range(T['two_line_size'], 47, -1):
        f = font(size); z = size / T['size']; sp = f.getlength(' '); tot = lambda r: sum(wlen(w, f, z) for w in r) + sp * (len(r) - 1)
        if all(tot(r) <= mx for r in rows): return rows, f, z, sp, tot
    sys.exit('title is too long for 2 lines: make it shorter')
def template(title):
    """RGBA picture 1080 x 1920, see-through where the video goes"""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 255)); d = ImageDraw.Draw(im); rows, f, z, sp, tot = layout(title); print(len(rows), 'title line(s), size', round(f.size))
    for i, r in enumerate(rows):
        y = L['title']['last_baseline_y'] - round((len(rows) - 1 - i) * f.size * L['title']['pitch']); x = W / 2 - tot(r) / 2
        for w in r:
            for k, t, c in w:
                if k == 'text': d.text((x, y), t, font=f, fill=c + (255,), anchor='ls'); x += f.getlength(t)
                else: e = round(z * L['emoji']['size']); x += z * L['emoji']['gap']; im.alpha_composite(emoji(t).resize((e, e), Image.LANCZOS), (round(x), round(y - z * L['emoji']['center_above_baseline'] - e / 2))); x += e
            x += sp
    n = np.asarray(im).copy(); n[V['y']:V['y'] + V['size'], V['x']:V['x'] + V['size'], 3] = 0; return n
# ---- look: more colour + sharpen (NO Night View in this style)
def look(bgr, sat=None, sharp=None):
    """sat 40 = every colour 40 % stronger, brightness stays. sharp 100 = every edge 100 % stronger (unsharp mask on the brightness, soft radius 1.6 px)"""
    sat = L['look']['saturation'] if sat is None else sat; sharp = L['look']['sharpen'] if sharp is None else sharp
    f = bgr.astype(np.float32); y = f @ np.array([.0722, .7152, .2126], np.float32); g = y + (y - cv2.GaussianBlur(y, (0, 0), L['look']['sharpen_radius'])) * sharp / 100
    return np.clip((f - y[..., None]) * (1 + sat / 100) + g[..., None] + .5, 0, 255).astype(np.uint8)
def loud(file):
    """(seconds until it is heard, loudest 0.1 s in dB, counted from 180 Hz up: a phone plays nothing below, a boom is 10 dB quieter there)"""
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', file, '-af', 'highpass=f=180:p=2', '-ac', '1', '-ar', '48000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32); p = np.abs(x); q = np.sqrt(np.convolve(x[:480000] ** 2, np.ones(4800) / 4800, 'same')).max()
    return float(np.argmax(p > p.max() * .5)) / 48000, 20 * np.log10(q + 1e-6)
def line(d, x, y, t, size, base=(255, 255, 255), a=255):
    """one line of text with ^ % * ~ marks, soft dark edge, left at x, baseline y. Returns the end x"""
    f = font(size); sp = f.getlength(' ')
    for w in words(t):
        for k, v, c in w:
            if k != 'text': continue
            d.text((x, y), v, font=f, fill=(*(base if c == (255, 255, 255) else c), a), anchor='ls', stroke_width=5, stroke_fill=(0, 0, 0, a)); x += f.getlength(v)
        x += sp
    return x - sp
def ranking(p, now):
    """RGBA 1080 x 1080 over the video: list on the left, centred in height (user 2027-01-01). now = current rank (100 %), the others 30 %. A title appears when its rank is reached, so number 1 stays a surprise"""
    R = L['ranking']; N = sorted(map(int, p['titles'])); im = Image.new('RGBA', (V['size'],) * 2, (0, 0, 0, 0)); y0 = V['size'] / 2 - R['row'] * (len(N) - 1) / 2 + R['number_size'] * .36
    for j, n in enumerate(N):
        t = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(t); y = round(y0 + R['row'] * j); x = line(d, R['x'], y, f'{n}.', R['number_size'], tuple(R['colors'][j % len(R['colors'])])) + 14
        if now == 99 or (n <= now if p.get('up') else n >= now):                # "up": true = a list that counts 1, 2, 3 ... (lesson, steps). clip rank 99 = everything at 100 %
            e = line(d, x, y, p['titles'][str(n)], R['size'])
            if abs(y - R['number_size'] * .36 - V['size'] / 2) < 60 and e > R['middle_end']: sys.exit(f'ranking title "{p["titles"][str(n)]}" runs into the captions ({e:.0f} px, the middle row may end at {R["middle_end"]}): use a shorter one')
        if n != now and now != 99: t.putalpha(t.getchannel('A').point(lambda v: int(v * R['dim'])))
        im = Image.alpha_composite(im, t)
    return np.asarray(im).astype(np.float32)
# ---- cut check: the last word of every clip must be over before the cut (user 2027-01-01: "the pronunciation needs to be clear. I've said this many times")
def energy(file, a, b):
    """loudness every 10 ms of the voice band, from second a to b"""
    a = max(0, a); x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'quiet', '-ss', f'{a:.3f}', '-i', file, '-t', f'{b - a:.3f}', '-vn', '-af', 'aresample=async=1:first_pts=0,highpass=130,lowpass=7000', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32); n = len(x) // 160
    return a, (10 * np.log10(np.convolve((x[:n * 160].reshape(n, 160) ** 2).mean(1), np.ones(3) / 3, 'same') + 1e-10) if n > 3 else np.full(1, -100.))
def quiet_from(file, w, quiet=.08):
    """second where the word that starts at w is really over: 20 dB under its loudest part (or as quiet as the room) for 0.08 s"""
    a, e = energy(file, w - 2, w + 3); i = int((w - a) * 100); pk = e[i:i + 60].max(); thr = max(np.percentile(e, 5) + 6, pk - 20); q = int(quiet * 100); k = i + int(np.argmax(e[i:i + 40]))
    while k + q < len(e):
        if e[k:k + q].max() < thr: return a + k / 100, pk
        k += 1
    return None, pk
def riser(sec):
    """the user's riser, cut at its peak and stretched to sec seconds: the sound stops exactly at its end"""
    import tempfile; src = need('riser sfx.mp3'); x = np.abs(np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-ac', '1', '-ar', '48000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)); end = (np.where(x > .05)[0][-1] + 1) / 48000
    o = os.path.join(tempfile.gettempdir(), f'riser_{sec:.3f}.wav'); ff('-i', src, '-af', f'atrim=0:{end:.4f},asetpts=PTS-STARTPTS,aresample=48000,atempo={end / sec:.5f},apad,atrim=0:{sec:.4f},afade=t=out:st={sec - .01:.4f}:d=0.01', o); return o
# ---- moving bars (only when layout.json has "moving_bars"): both bars start closer together and slide open. The title is part of the upper bar
def bar_shift(t):
    """px the bars still stand inside the square at second t (t = 0: the full start value, t >= seconds: 0). Curve = cubic bezier ease out"""
    m = L.get('moving_bars')
    if not m or t >= m['seconds']: return 0
    x1, y1, x2, y2 = m['curve']; u = np.linspace(0, 1, 2001); x = 3 * u * (1 - u) ** 2 * x1 + 3 * u * u * (1 - u) * x2 + u ** 3; y = 3 * u * (1 - u) ** 2 * y1 + 3 * u * u * (1 - u) * y2 + u ** 3
    return int(round(m['start_shift'] * (1 - np.interp(max(t, 0) / m['seconds'], x, y))))
# ---- video
ff = lambda *a: subprocess.run(['ffmpeg', '-v', 'error', '-y', *map(str, a)], check=True)
class Post:
    def __init__(s, spec):
        s.p = p = json.load(open(spec)); s.dir = os.path.dirname(os.path.abspath(spec)); c = str(p.get('caption', 'color bounce shadow')).lower()
        if c not in CAPTIONS: sys.exit('caption? there are: ' + ', '.join(CAPTIONS))
        s.cap = CAPTIONS[c]; s.sp = p.get('speed', 1.05); s.T = template(p['title']); s.C = p['clips']; s.N = [round((q['out'] - q['in']) / s.sp * FPS) for q in s.C]; s.E = np.cumsum([0] + s.N); s.n = int(s.E[-1])
        s.src = lambda q: q['file'] if os.path.isabs(q['file']) else os.path.join(s.dir, q['file'])
        w = [[s.at(i, a), s.at(i, min(b, q.get('voice_off', 1e9) + .05)), t] for i, q in enumerate(s.C) for a, b, t in q.get('words', [])]      # no caption stays when the voice is off
        said = ' '.join(re.sub(r'[\^%*~]', '', x) for x in [p['title'], p.get('tag', ''), *p.get('ranking', {}).get('titles', {}).values(), *(t for _, _, t in w)]); bad = [x for x in p.get('banned', []) if re.search(r'(?<!\w)' + re.escape(x) + r'(?!\w)', said, re.I)]      # words the campaign forbids / demands on screen
        if bad: sys.exit('the campaign forbids on screen: ' + ', '.join(bad))
        song = os.path.basename((p.get('music') or {}).get('file', ''))
        if song and not p.get('song_ok') and not any(x in song.lower() for x in L['songs']): sys.exit(f'song "{song}" is not in the folder MEME BGSONGS. Allowed (user 2027-01-01): ' + ', '.join(L['songs']) + '. Only if the user names another song: "song_ok": "why"')
        gone = [x for x in p.get('must', []) if x not in said]
        if gone: sys.exit('the campaign wants this on screen: ' + ', '.join(gone))
        if s.cap: sys.path.insert(0, os.path.dirname(need('color_bounce.py'))); from color_bounce import ColorBounce, keep; keep(p.get('caption_keep', [])); s.cb = ColorBounce(s.cap, need('CapcutMontserrat.ttf'), L['caption_size'], tuple(L['caption_center']), seed=p.get('seed', 7)); s.cb.words(w)
        bad = {e['flash'] for e in p.get('events', []) if e.get('flash')} - set(L['flash'])
        if bad: sys.exit(f'flash {bad}? only: ' + ', '.join(L['flash']) + '. Purple is dead (user 2027-01-01): a hit = red + vine-boom + fah')
        if p.get('tag'): im = Image.fromarray(s.T); f = font(L['tag']['size']); w = sum(f.getlength(v) for q in words(p['tag']) for k, v, _ in q) + f.getlength(' ') * (len(p['tag'].split()) - 1); line(ImageDraw.Draw(im), (W - w) / 2, L['tag']['y'], p['tag'], L['tag']['size']); s.T = np.asarray(im)      # campaign name that must be on screen, below the square
        s.rank = {n: ranking(p['ranking'], n) for n in {*map(int, p['ranking']['titles']), *p['ranking']['clips']}} if p.get('ranking') else {}      # a clip with rank 6 (or any number that is not in the list) = hook: only the dim numbers
        s.look = dict(sat=p.get('saturation'), sharp=p.get('sharpen')); s.ev = [dict(e, t=s.at(e.get('clip', 0), e['at'])) for e in p.get('events', [])]      # events: "clip" number + "at" second in the source
        for a in ('swoosh_in', 'color_flash', 'camera_flash', 'popup_punch'): sys.path.insert(0, os.path.dirname(need(a + '.py')))
        import swoosh_in, color_flash, camera_flash, popup_punch; s.a = (swoosh_in, color_flash, camera_flash, popup_punch); s.cf = [s.E[i] / FPS for i in p.get('camera_flash', [])]; s.pop = {}
    def at(s, i, t): return (s.E[i] / FPS) + (t - s.C[i]['in']) / s.sp
    def cuts(s):
        """list of cuts that slice a word. A clip that goes on in the next clip without a hole (same file, next "in" = this "out") can not slice anything. Exception with a reason: "cut_ok": "why" in the clip. "listen" = clean voice file of the source, only for measuring"""
        P = []
        for i, q in enumerate(s.C):
            end = min(q.get('voice_off', 1e9), q['out']); ws = [x for x in q.get('words', []) if x[0] < end - .02]; f = q.get('listen') or s.src(q)
            if not ws or q.get('cut_ok'): continue
            go = lambda a, b: a['file'] == b['file'] and abs(a['out'] - b['in']) < .034 and not a.get('voice_off')
            if not (i + 1 < len(s.C) and go(q, s.C[i + 1])):
                v, pk = quiet_from(f, ws[-1][0]); a, e = energy(f, end - .05, end + .25); here = e[:8].max()
                if e[2:9].min() < pk - 13: continue                               # the cut sits in the gap between two words
                if v is None or v > end - .03:
                    if here > pk - 13: P.append(f'clip {i}: "{ws[-1][2]}" still sounds at the cut ({here - pk:.0f} dB against the word). ' + (f'It is over at {v:.2f}: out {v + .08:.2f}' if v else 'No quiet moment after it: cut before the next word and write "cut_ok"'))
                    elif v is not None and v - end < .25 and here > pk - 17: P.append(f'clip {i}: the end of "{ws[-1][2]}" is clipped: out {v + .08:.2f}')
            if not (i and go(s.C[i - 1], q)):
                a, e = energy(f, ws[0][0] - .3, ws[0][0] + .5); pk = e.max(); k = int((q['in'] - a) * 100)
                if 0 <= k < len(e) - 3 and e[max(0, k - 3):k + 4].min() > pk - 11 and ws[0][0] - q['in'] < .25: P.append(f'clip {i}: starts inside "{ws[0][2]}" ({e[k] - pk:.0f} dB): start earlier')
        return P
    def check(s):
        P = s.cuts()
        if P: sys.exit('STOP, a word is cut off:\n  ' + '\n  '.join(P))
        print('cuts ok: every first and last word is complete')
        for i in s.p.get('camera_flash', []):       # its sound is louder than the voice: it hides a word that starts right on it
            w = s.C[i].get('words', []) if i < len(s.C) else []
            if w and w[0][0] - s.C[i]['in'] < .22: print(f'WARNING: camera flash on clip {i} hides the word "{w[0][2]}": put it on a clip where nobody talks in the first 0.25 s')
    def pics(s, q, m, k0=0, n=None):
        """square pictures number k0.. of a piece that is m frames long. q = clip or b-roll shot: file, in, crop / crop_end / crop_keys, gamma, speed"""
        sp = q.get('speed', s.sp); w, h = map(int, subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', s.src(q)], text=True).strip().split(',')[:2]); sc = min(1, 1440 / h) if w > h else 1; w2, h2 = round(w * sc / 2) * 2, round(h * sc / 2) * 2
        n = m - k0 if n is None else n; r = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{q["in"] + k0 * sp / FPS:.4f}', '-i', s.src(q), '-vf', f'setpts=(PTS-STARTPTS)/{sp},fps={FPS},scale={w2}:{h2}', '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE); last = None
        c0 = q.get('crop', [w / 2, h / 2, min(w, h)]); c1 = q.get('crop_end', c0)                 # crop = [centre x, centre y, size] of the square in the source
        for k in range(k0, k0 + n):
            b = r.stdout.read(w2 * h2 * 3); last = np.frombuffer(b, np.uint8).reshape(h2, w2, 3) if len(b) == w2 * h2 * 3 else last
            e = k / max(1, m - 1); e = e * e * (3 - 2 * e); cx, cy, z = [(a + (b_ - a) * e) * sc for a, b_ in zip(c0, c1)]
            if q.get('crop_keys'): K = q['crop_keys']; now = q['in'] + k * sp / FPS; cx, cy, z = [float(np.interp(now, [w[0] for w in K], [w[j] for w in K])) * sc for j in (1, 2, 3)]      # [[second in the source, centre x, centre y, size], ...] follows a face
            z = min(z, w2, h2); cx = min(max(cx, z / 2), w2 - z / 2); cy = min(max(cy, z / 2), h2 - z / 2)      # never over the edge of the picture: the edge would smear into lines
            g = V['size'] / z
            sq = cv2.warpAffine(last, np.float32([[g, 0, V['size'] / 2 - g * cx], [0, g, V['size'] / 2 - g * cy]]), (V['size'],) * 2, flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
            if q.get('gamma'): sq = cv2.LUT(sq, (255 * (np.arange(256) / 255) ** (1 / q['gamma'])).astype(np.uint8))
            yield look(sq, **s.look)
        r.stdout.close(); r.kill(); r.wait()
    def frames(s, i, only=None):
        """pictures of clip i. "broll" = [{at, to: seconds of THIS clip's source, file, in, crop...}]: the picture goes away, the sound of the clip runs on"""
        q = s.C[i]; m = s.N[i]; B = [(round((b['at'] - q['in']) / s.sp * FPS), min(m, round((b['to'] - q['in']) / s.sp * FPS)), b) for b in q.get('broll', [])]
        if only is not None:
            for a, z, b in B:
                if a <= only < z: yield only, next(s.pics(b, z - a, only - a, 1)); return
            yield only, next(s.pics(q, m, only, 1)); return
        k = 0
        while k < m:
            on = next(((a, z, b) for a, z, b in B if a <= k < z), None); end = on[1] if on else min([a for a, z, b in B if a > k] + [m])
            for sq in (s.pics(on[2], on[1] - on[0]) if on else s.pics(q, m, k, end - k)): yield k, sq; k += 1
    def compose(s, sq, t):
        """everything that moves stays inside the square: swoosh in, camera flash, colour flash, pop-up. Captions on top"""
        z = V['size']; sw, cf, kf, pp = s.a; q = sq[..., ::-1]
        if s.p.get('swoosh', True) and t < .5: q = sw.apply(np.ascontiguousarray(q), t)
        for c in s.cf: q = kf.apply(q, t - c + .15)
        for e in s.ev:
            if e.get('flash'): c = L['flash'][e['flash']]; q = cf.apply(q, t - e['t'] + cf.KF, tuple(c[:3]), c[3])
            if e.get('popup') and 0 <= t - e['t'] < 1:
                if e['popup'] not in s.pop: s.pop[e['popup']] = pp.prepare(np.asarray(Image.open(need(e['popup'])).convert('RGB')), z, z)
                q = pp.frame_at(np.ascontiguousarray(q), s.pop[e['popup']], t - e['t'])
        if s.rank: i = int(np.searchsorted(s.E, round(t * FPS), 'right')) - 1; m = s.rank[s.p['ranking']['clips'][min(i, len(s.C) - 1)]]; a = m[..., 3:] / 255; q = (q * (1 - a) + m[..., :3] * a).astype(np.uint8)
        o = s.T[..., 2::-1].copy(); o[V['y']:V['y'] + z, V['x']:V['x'] + z] = q[..., ::-1]
        d = bar_shift(t)
        if d: y = V['y']; o[d:y + d] = s.T[:y, :, 2::-1]; o[:d] = 0; o[y + z - d:H - d] = s.T[y + z:, :, 2::-1]; o[H - d:] = 0      # title + upper bar are one picture, so they can never drift apart
        if s.cap: s.cb.draw(o, t, bgr=True)
        return o
    def level(s, q):
        """how loud people talk in this clip (dB, loudest fifth)"""
        x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{q["in"]:.3f}', '-t', f'{q.get("voice_off", q["out"]) - q["in"]:.3f}', '-i', s.src(q), '-vn', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32); x = x[:len(x) // 800 * 800].reshape(-1, 800); return float(np.percentile(20 * np.log10(np.sqrt((x ** 2).mean(1)) + 1e-5), 80)) if len(x) else -30
    def audio(s, out):
        i = []; f = ''; p = s.p; SR = 48000; lv = [s.level(q) for q in s.C]; G = np.clip((np.median(lv) - lv) * .8, -10, 14)      # every clip equally loud: a quiet clip is lifted, a screaming one comes down a bit. Own value: "gain" in the clip
        for k, q in enumerate(s.C):
            d = s.N[k] / FPS; mute = f",volume=0:enable='gte(t,{q['voice_off'] - q['in']:.3f})'" if q.get('voice_off') else ''      # voice_off: the next word starts here, only the picture goes on
            i += ['-ss', f'{q["in"]:.4f}', '-t', f'{q["out"] - q["in"]:.4f}', '-i', s.src(q)]; f += f'[{k}:a]aresample={SR},aformat=channel_layouts=stereo{mute},volume={q.get("gain", G[k]):.1f}dB,atempo={s.sp},afade=t=in:d=0.01,afade=t=out:st={d - .02:.3f}:d=0.02,apad=whole_dur={d:.4f},atrim=0:{d:.4f}[v{k}];'
        f += ''.join(f'[v{k}]' for k in range(len(s.C))) + f'concat=n={len(s.C)}:v=0:a=1,highpass=f=80,loudnorm=I=-15:TP=-2:LRA=7,aresample={SR}[voice];'; mix = '[voice]'; n = len(s.C); T = s.n / FPS
        if p.get('music'): u = p['music']; i += ['-ss', u.get('start', 0), '-stream_loop', '-1', '-i', need(u['file'])]; f += f'[{n}:a]aresample={SR},aformat=channel_layouts=stereo,atrim=0:{T:.3f},loudnorm=I={-15 + u.get("level", -11)}:TP=-3,aresample={SR},afade=t=out:st={T - .4:.3f}:d=0.4[m];'; mix += '[m]'; n += 1
        P = [(p.get('opening_sfx', 'akward sfx.mp3'), .03, 2, None)] * p.get('swoosh', True) + [('camera flash sfx.mp3', c - .15, 8, None) for c in s.cf] + [(e['sfx'], e['t'], e.get('level', -6), e.get('length')) for e in s.ev if e.get('sfx')]
        for e in s.ev:                                                            # riser = seconds: ends on the first frame of the colour flash at the same time
            if e.get('riser'): t1 = max(.1, e['t'] - s.a[1].KF); ln = min(e['riser'], t1); g = riser(ln); _, db = loud(g); i += ['-i', g]; f += f'[{n}:a]aresample={SR},aformat=channel_layouts=stereo,volume={-15 + e.get("riser_level", -3) - db:.1f}dB,adelay={int((t1 - ln) * 1000)}:all=1[s{n}];'; mix += f'[s{n}]'; n += 1
        for file, t, level, ln in P:                                             # level = loudness against the voice in dB. The sound is HEARD at t, silence at its start is cut
            g = need(file); a0, db = loud(g); st = max(0, a0 - .02); cut = f',atrim=0:{ln},afade=t=out:st={ln - .1}:d=0.1' if ln else ''; i += ['-ss', f'{st:.3f}', '-i', g]; f += f'[{n}:a]aresample={SR},aformat=channel_layouts=stereo,highpass=f=110:p=2{cut},volume={-15 + level - db:.1f}dB,adelay={int(max(0, t - a0 + st) * 1000)}:all=1[s{n}];'; mix += f'[s{n}]'; n += 1
        ff(*i, '-filter_complex', f + f'{mix}amix=inputs={mix.count("[")}:duration=first:normalize=0,alimiter=limit=0.89:level=0[a]', '-map', '[a]', '-ar', SR, out)
        I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', subprocess.run(['ffmpeg', '-hide_banner', '-i', out, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr)[-1]); ff('-i', out, '-af', f'volume={-14 - I:.2f}dB,alimiter=limit=0.82:level=0:release=60', '-ar', SR, out + '.m.wav'); os.replace(out + '.m.wav', out)      # whole mix to -14 LUFS, peaks under -1 dB
    def sound(s):
        """only the sound of a finished video is made again, the picture stays (fast)"""
        s.check(); out = os.path.join(s.dir, s.p['out']); s.audio(out + '.wav'); ff('-i', out, '-i', out + '.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out + '.n.mp4'); os.replace(out + '.n.mp4', out); os.remove(out + '.wav'); print('sound done', out)
    def render(s):
        s.check(); out = os.path.join(s.dir, s.p['out']); s.audio(out + '.wav'); q = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', out + '.wav', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:v', 'libx264', '-preset', 'fast', '-crf', '17', '-maxrate', '14M', '-bufsize', '28M', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
        for i in range(len(s.C)):
            for k, sq in s.frames(i): q.stdin.write(s.compose(sq, (s.E[i] + k) / FPS).tobytes())
        q.stdin.close(); q.wait(); os.remove(out + '.wav'); print('done', out, f'{s.n / FPS:.1f} s')
    def still(s, T):
        for t in T:
            n = min(int(t * FPS), s.n - 1); i = int(np.searchsorted(s.E, n, 'right')) - 1
            for k, sq in s.frames(i, n - int(s.E[i])): cv2.imwrite(os.path.join(s.dir, f'still_{t}.png'), s.compose(sq, n / FPS))
if __name__ == '__main__':
    if len(sys.argv) < 3: sys.exit(__doc__)
    if sys.argv[1] == 'template': Image.fromarray(template(sys.argv[2])).save(sys.argv[3])
    elif sys.argv[1] == 'still': Post(sys.argv[2]).still([float(x) for x in sys.argv[3].split(',')])
    elif sys.argv[1] == 'sound': Post(sys.argv[2]).sound()
    elif sys.argv[1] == 'cuts': Post(sys.argv[2]).check()
    else: Post(sys.argv[2]).render()
