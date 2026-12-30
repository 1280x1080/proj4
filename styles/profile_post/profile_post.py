#!/usr/bin/env python3
"""Profile Post style: white 9:16 post with profile picture, display name, @username, title and a 1:1 video. Everything it needs is in this folder (STYLE.md first).

  python3 profile_post.py render spec.json        the video          python3 profile_post.py still spec.json 0.5,2      single frames to check first
  python3 profile_post.py template "Title text 😭" out.png            only the white template with a see-through hole for the video (to drop into CapCut)
spec.json: see example_spec.json. "caption" has no default on purpose: ASK THE USER which caption animation first."""
import sys, os, json, glob, re, subprocess, urllib.request
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); L = json.load(open(HERE + '/layout.json')); W, H = L['canvas']; V = L['video']; FPS = 30
CAPTIONS = {'color bounce shadow': 'shadow', 'color bounce stroke': 'stroke', 'color bounce shadow + stroke': 'shadow_stroke', 'typewriter': 'typewriter', 'none': None}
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
def wrap(t, f):
    if '\n' in t: return t.split('\n')
    o = ['']
    for w in re.sub(r'\s+(?=' + EMO.pattern + ')', '\u00A0', t).split(' '):      # an emoji sticks to the word before it, it never stands alone on a line
        if not w: continue
        n = (o[-1] + ' ' + w).strip()
        if width(n, f) <= L['right'] - L['left'] or not o[-1]: o[-1] = n
        else: o.append(w)
    return o
def ink_left(t, f): return f.getmask(t[0]).getbbox()[0] + f.getbbox(t[0], anchor='ls')[0] if t and not EMO.match(t) else 0       # white space in front of the first letter: the INK starts on the line, not the box
def template(title, name=None, username=None, pfp=None):
    """RGBA picture 1080 x 1920, see-through where the video goes"""
    D = L['default']; name, username, pfp = name or D['name'], username or D['username'], pfp or D['pfp']; Q = 4
    im = Image.new('RGBA', (W, H), (*L['background'], 255)); d = ImageDraw.Draw(im); ink = tuple(L['text_color']); T = L['title']; f = font(T['size']); lines = wrap(title, f)
    if len(lines) > T['max_lines']: sys.exit(f'title has {len(lines)} lines, at most {T["max_lines"]}: make it shorter')
    up = (len(lines) - 2) * T['line_pitch']                                      # the last line stays 33 px above the video, the header moves with the first line
    P = L['pfp']; r = P['diameter']; cy = P['center_y'] - up; a = Image.open(need(pfp)).convert('RGBA'); s = min(a.size); a = a.crop(((a.width - s) // 2, (a.height - s) // 2, (a.width + s) // 2, (a.height + s) // 2)).resize((r, r), Image.LANCZOS)
    m = Image.new('L', (r * Q, r * Q)); ImageDraw.Draw(m).ellipse((0, 0, r * Q - 1, r * Q - 1), fill=255); b = Image.new('RGBA', (r, r), (255, 255, 255, 255)); b.alpha_composite(a); im.paste(b, (L['left'], cy - r // 2), m.resize((r, r), Image.LANCZOS))
    x = L['left'] + r + P['gap_to_text']
    for k, t in (('name', name), ('username', username)): g = font(L[k]['size']); d.text((x - ink_left(t, g), L[k]['baseline_y'] - up), t, font=g, fill=ink, anchor='ls')
    for i, l in enumerate(lines):
        y = T['last_baseline_y'] - (len(lines) - 1 - i) * T['line_pitch']; x = L['left'] - ink_left(l, f)
        for k, t in tokens(l):
            if k == 'text': d.text((x, y), t, font=f, fill=ink, anchor='ls'); x += f.getlength(t)
            else: e = L['emoji']['size']; im.alpha_composite(emoji(t).resize((e, e), Image.LANCZOS), (round(x), round(y - L['emoji']['center_above_baseline'] - e / 2))); x += e
    n = np.asarray(im).copy(); n[V['y']:V['y'] + V['size'], V['x']:V['x'] + V['size'], 3] = 0; return n
# ---- video
ff = lambda *a: subprocess.run(['ffmpeg', '-v', 'error', '-y', *map(str, a)], check=True)
class Post:
    def __init__(s, spec):
        s.p = p = json.load(open(spec)); s.dir = os.path.dirname(os.path.abspath(spec)); c = str(p.get('caption', '')).lower()
        if c not in CAPTIONS: sys.exit('"caption" is not set: ASK THE USER which caption animation: ' + ', '.join(CAPTIONS))
        s.cap = CAPTIONS[c]; s.sp = p.get('speed', 1.05); s.T = template(p['title'], p.get('name'), p.get('username'), p.get('pfp')); s.C = p['clips']; s.N = [round((q['out'] - q['in']) / s.sp * FPS) for q in s.C]; s.E = np.cumsum([0] + s.N); s.n = int(s.E[-1])
        s.src = lambda q: q['file'] if os.path.isabs(q['file']) else os.path.join(s.dir, q['file'])
        w = [[s.at(i, a), s.at(i, b), t] for i, q in enumerate(s.C) for a, b, t in q.get('words', [])]
        if s.cap == 'typewriter': sys.path.insert(0, os.path.dirname(need('typewriter.py'))); from typewriter import Typewriter; s.tw = [(q[0], Typewriter(q[1], W, H, y=L['caption_center'][1] / H, font=find('CapcutMontserrat.ttf'), type=q[2] if len(q) > 2 else 1.066)) for q in p['typed']]      # "typed": [[second in the finished video, "text", typing seconds], ...]
        elif s.cap: sys.path.insert(0, os.path.dirname(need('color_bounce.py'))); from color_bounce import ColorBounce; s.cb = ColorBounce(s.cap, need('CapcutMontserrat.ttf'), L['caption_size'], tuple(L['caption_center']), seed=p.get('seed', 7)); s.cb.words(w)
        s.nv = None
        if p.get('nightview', True): sys.path.insert(0, os.path.dirname(need('capcut_nightview_sharpen.py'))); from capcut_nightview_sharpen import apply; s.nv = apply
    def at(s, i, t): return (s.E[i] / FPS) + (t - s.C[i]['in']) / s.sp
    def frames(s, i, only=None):
        q = s.C[i]; w, h = map(int, subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', s.src(q)], text=True).strip().split(',')[:2]); sc = min(1, 1440 / h); w2, h2 = round(w * sc / 2) * 2, round(h * sc / 2) * 2
        k0 = only or 0; r = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{q["in"] + k0 * s.sp / FPS:.4f}', '-i', s.src(q), '-vf', f'setpts=(PTS-STARTPTS)/{s.sp},fps={FPS},scale={w2}:{h2}', '-frames:v', str(1 if only is not None else s.N[i]), '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE); last = None
        c0 = q.get('crop', [w / 2, h / 2, min(w, h)]); c1 = q.get('crop_end', c0); m = s.N[i]                 # crop = [centre x, centre y, size] of the square in the source
        for k in range(k0, k0 + 1 if only is not None else m):
            b = r.stdout.read(w2 * h2 * 3); last = np.frombuffer(b, np.uint8).reshape(h2, w2, 3) if len(b) == w2 * h2 * 3 else last
            e = k / max(1, m - 1); e = e * e * (3 - 2 * e); cx, cy, z = [(a + (b_ - a) * e) * sc for a, b_ in zip(c0, c1)]
            if q.get('crop_keys'): K = q['crop_keys']; now = q['in'] + k * s.sp / FPS; cx, cy, z = [float(np.interp(now, [w[0] for w in K], [w[j] for w in K])) * sc for j in (1, 2, 3)]      # [[second in the source, centre x, centre y, size], ...] follows a face
            g = V['size'] / z
            sq = cv2.warpAffine(last, np.float32([[g, 0, V['size'] / 2 - g * cx], [0, g, V['size'] / 2 - g * cy]]), (V['size'],) * 2, flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
            if q.get('gamma'): sq = cv2.LUT(sq, (255 * (np.arange(256) / 255) ** (1 / q['gamma'])).astype(np.uint8))
            yield k, (s.nv(sq, V['size']) if s.nv else sq)
        r.stdout.close(); r.wait()
    def compose(s, sq, t):
        o = np.empty((H, W, 3), np.uint8); a = s.T[..., 3:].astype(np.float32) / 255; o[:] = s.T[..., 2::-1]; y, x, z = V['y'], V['x'], V['size']; o[y:y + z, x:x + z] = sq
        if s.cap == 'typewriter':
            for t0, w in s.tw: o = w.draw(o[..., ::-1], t - t0)[..., ::-1].copy()
        elif s.cap: s.cb.draw(o, t, bgr=True)
        return o
    def audio(s, out):
        i = []; f = ''; p = s.p; SR = 48000
        for k, q in enumerate(s.C):
            d = s.N[k] / FPS; mute = f",volume=0:enable='gte(t,{q['voice_off'] - q['in']:.3f})'" if q.get('voice_off') else ''      # voice_off: the next word starts here, only the picture goes on
            i += ['-ss', f'{q["in"]:.4f}', '-t', f'{q["out"] - q["in"]:.4f}', '-i', s.src(q)]; f += f'[{k}:a]aresample={SR},aformat=channel_layouts=stereo{mute},atempo={s.sp},afade=t=in:d=0.01,afade=t=out:st={d - .02:.3f}:d=0.02,apad=whole_dur={d:.4f},atrim=0:{d:.4f}[v{k}];'
        f += ''.join(f'[v{k}]' for k in range(len(s.C))) + f'concat=n={len(s.C)}:v=0:a=1,highpass=f=80,loudnorm=I=-15:TP=-2:LRA=7,aresample={SR}[voice];'; mix = '[voice]'; n = len(s.C); T = s.n / FPS
        if p.get('music'): u = p['music']; i += ['-ss', u.get('start', 0), '-stream_loop', '-1', '-i', need(u['file'])]; f += f'[{n}:a]aresample={SR},aformat=channel_layouts=stereo,atrim=0:{T:.3f},loudnorm=I={-15 + u.get("level", -11)}:TP=-3,aresample={SR},afade=t=out:st={T - .4:.3f}:d=0.4[m];'; mix += '[m]'; n += 1
        for e in p.get('sfx', []): i += ['-i', need(e['file'])]; f += f'[{n}:a]aresample={SR},aformat=channel_layouts=stereo,volume={e.get("db", -8)}dB,adelay={int(e["t"] * 1000)}:all=1[s{n}];'; mix += f'[s{n}]'; n += 1
        ff(*i, '-filter_complex', f + f'{mix}amix=inputs={mix.count("[")}:duration=first:normalize=0,alimiter=limit=0.89:level=0[a]', '-map', '[a]', '-ar', SR, out)
    def render(s):
        out = os.path.join(s.dir, s.p['out']); s.audio(out + '.wav'); q = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', out + '.wav', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:v', 'libx264', '-preset', 'fast', '-crf', '17', '-maxrate', '14M', '-bufsize', '28M', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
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
    else: Post(sys.argv[2]).render()
