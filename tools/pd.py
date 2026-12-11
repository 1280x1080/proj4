# Pop-Darts renderer (blueprint v2). usage: python3 pd.py SPEC.py OUT.mp4 [still t1,t2]
# 30 fps, 4 worker processes, layouts A (full frame) / B (white borders, 4:3 window).
import sys, os, re, math, time, subprocess, json
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = '/tmp/claude-0/s/873993270388/scratchpad'
NP = S + '/fonts/np/'
W, H, FPS = 1080, 1920, 30
FONTS = {
    'mont_xbi': NP + 'fontsource-montserrat-5.3.1/files/montserrat-latin-800-italic.woff',
    'mont_blk': NP + 'fontsource-montserrat-5.3.1/files/montserrat-latin-900-normal.woff',
    'mont_bi': NP + 'fontsource-montserrat-5.3.1/files/montserrat-latin-700-italic.woff',
    'lemon': S + '/res/fonts/LEMONMILK-Bold.otf',
    'anton': NP + 'fontsource-anton-5.3.1/files/anton-latin-400-normal.woff',
    'bebas': NP + 'fontsource-bebas-neue-5.3.1/files/bebas-neue-latin-400-normal.woff',
}
def F(k, s): return ImageFont.truetype(FONTS[k], s)
COL = dict(white=(255, 255, 255), black=(17, 17, 17), lime=(59, 255, 43), dlime=(47, 209, 26), red=(255, 42, 42),
           yellow=(255, 212, 0), blue=(56, 167, 253), green=(35, 176, 44), cyan=(63, 246, 255), ty=(255, 225, 74))

spec = {}; exec(open(sys.argv[1]).read(), spec)
OUT = sys.argv[2]
SEGS = spec['SEGS']   # dict(s0,s1,speed=1,cams=[(src_t,(cx,cy,h),ease)], tin='whip'|'white'|None)
E = []; acc = 0.0
for sg in SEGS:
    E.append(acc); acc += (sg['s1'] - sg['s0']) / sg.get('speed', 1.0)
LEN = acc
# ANTI VIEWJAIL: whole edit sped up + pitched up
SPD = spec.get('SPD', 1.0); PITCH = spec.get('PITCH', SPD)
NF = int(LEN / SPD * FPS)
LAY = spec['LAYOUT']
if LAY == 'B': WX, WY, WW, WHh = 0, 555, 1080, 810
elif LAY == 'C': WX, WY, WW, WHh = 0, 240, 1080, 1440   # 3:4 portrait window (user 2026-12-11)
else: WX, WY, WW, WHh = 0, 0, 1080, 1920

def et(src_t, seg=None):
    for i in (range(len(SEGS)) if seg is None else [seg]):
        sg = SEGS[i]
        if sg['s0'] - 1e-6 <= src_t <= sg['s1'] + 1e-6: return E[i] + (src_t - sg['s0']) / sg.get('speed', 1.0)
    raise ValueError(src_t)
EV = spec['events'](et)

def seg_at(t):
    for i in range(len(SEGS) - 1, -1, -1):
        if t >= E[i] - 1e-9: return i
    return 0
def smooth(x): x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)
def ease(x): x = min(max(x, 0.0), 1.0); return 1 - (1 - x) ** 3
def back(x):
    x = min(max(x, 0.0), 1.0); c = 1.7; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def cam_at(i, st):
    keys = SEGS[i]['cams']; cur = keys[0][1]
    for (kt, c, ed) in keys[1:]:
        if st < kt: break
        if ed > 0 and st < kt + ed:
            f = smooth((st - kt) / ed); return tuple(a + (b - a) * f for a, b in zip(cur, c))
        cur = c
    return cur

# ------------------------------------------------------------- text
def text_lines(lines, fk, size, stroke=0, stroke_fill=(0, 0, 0), shadow=True, pitch=1.12, rot=0):
    """lines: [[(word, colour), ...], ...] -> RGBA image, centred lines"""
    f = F(fk, size)
    sp = f.getlength(' ')
    ws = [sum(f.getlength(w) for w, _ in ln) + sp * (len(ln) - 1) for ln in lines]
    asc, desc = f.getmetrics(); lh = int((asc + desc) * pitch)
    pad = 40
    im = Image.new('RGBA', (int(max(ws)) + 2 * pad, lh * len(lines) + 2 * pad), (0, 0, 0, 0))
    def draw(d, dx, dy, shadow_pass=False):
        for li, ln in enumerate(lines):
            x = pad + (max(ws) - ws[li]) / 2 + dx; y = pad + li * lh + dy
            for w, c in ln:
                cc = COL.get(c, c) if isinstance(c, str) else c
                if shadow_pass: d.text((x, y), w, font=f, fill=(0, 0, 0, 150), stroke_width=stroke, stroke_fill=(0, 0, 0, 150))
                else: d.text((x, y), w, font=f, fill=tuple(cc) + (255,), stroke_width=stroke, stroke_fill=tuple(stroke_fill) + (255,))
                x += f.getlength(w) + sp
    if shadow:
        sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); draw(ImageDraw.Draw(sh), 0, 5, True)
        im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(5)))
    draw(ImageDraw.Draw(im), 0, 0)
    if rot: im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    return im

def emoji(name, size):
    return Image.open(S + '/res/img/' + name).convert('RGBA').resize((size, size), Image.LANCZOS)

# ------------------------------------------------------------- prebuilt overlays
TXT = {}
for ev in EV:
    if ev['k'] == 'text':
        im = text_lines(ev['lines'], ev['font'], ev['size'], ev.get('stroke', 0), COL.get(ev.get('sf', 'black'), (0, 0, 0)) if isinstance(ev.get('sf', 'black'), str) else ev['sf'], ev.get('shadow', True), rot=ev.get('rot', 0))
        if ev.get('emoji'):
            e = emoji(ev['emoji'], int(ev['size'] * 1.05)); im2 = Image.new('RGBA', (im.width + e.width - 20, max(im.height, e.height)), (0, 0, 0, 0))
            im2.alpha_composite(im, (0, 0)); im2.alpha_composite(e, (im.width - 40, im.height - e.height - 40 - ev.get('emoji_dy', 0))); im = im2
        TXT[id(ev)] = np.asarray(im)
CIRCLE = Image.open(S + '/res/img/circle.png').convert('RGBA')

def arrow_img(L=150, rot=0):
    im = Image.new('RGBA', (120, L + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    pts = [(45, 10), (75, 10), (75, L - 55), (105, L - 55), (60, L + 5), (15, L - 55), (45, L - 55)]
    d.polygon(pts, fill=(255, 255, 255, 255)); d.line(pts + [pts[0]], fill=(255, 255, 255, 255), width=14)
    pts2 = [(51, 16), (69, 16), (69, L - 61), (92, L - 61), (60, L - 10), (28, L - 61), (51, L - 61)]
    d.polygon(pts2, fill=(225, 16, 16, 255))
    return im.rotate(rot, resample=Image.BICUBIC, expand=True)
X_IMG = None
def x_img(s=90):
    im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.line((12, 12, s - 12, s - 12), fill=(255, 255, 255, 255), width=22); d.line((12, s - 12, s - 12, 12), fill=(255, 255, 255, 255), width=22)
    d.line((14, 14, s - 14, s - 14), fill=(230, 20, 20, 255), width=13); d.line((14, s - 14, s - 14, 14), fill=(230, 20, 20, 255), width=13)
    return im

def blit_at(dst, a, x0, y0, alpha=1.0):
    h, w = a.shape[:2]
    X0, Y0 = max(0, x0), max(0, y0); X1, Y1 = min(dst.shape[1], x0 + w), min(dst.shape[0], y0 + h)
    if X1 <= X0 or Y1 <= Y0: return
    sub = a[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]
    al = sub[..., 3:4].astype(np.float32) / 255 * alpha
    d = dst[Y0:Y1, X0:X1].astype(np.float32)
    dst[Y0:Y1, X0:X1] = (d * (1 - al) + sub[..., 2::-1].astype(np.float32) * al).astype(np.uint8)
def blit_c(dst, a, cx, cy, alpha=1.0, scale=1.0):
    if scale != 1.0: a = cv2.resize(a, (max(1, int(a.shape[1] * scale)), max(1, int(a.shape[0] * scale))), interpolation=cv2.INTER_LINEAR)
    blit_at(dst, a, int(cx - a.shape[1] / 2), int(cy - a.shape[0] / 2), alpha)

G = spec.get('GRADE', dict(c=1.07, s=1.15, hue=0))
def grade(img):
    f = img.astype(np.float32)
    f = (f - 128) * G['c'] + 128
    gray = f.mean(axis=2, keepdims=True); f = gray + (f - gray) * G['s']
    if G.get('hue'): f[..., 0] *= 1 + G['hue'] * 0.01; f[..., 2] *= 1 - G['hue'] * 0.01
    bl = cv2.GaussianBlur(f, (0, 0), 1.2); f = f + 0.45 * (f - bl)
    return np.clip(f, 0, 255).astype(np.uint8)

class Src:
    def __init__(self, p):
        self.cap = cv2.VideoCapture(p); self.fps = self.cap.get(5); self.pos = -1; self.fr = None; self.n = int(self.cap.get(7))
    def get(self, t):
        i = min(int(t * self.fps + 1e-6), self.n - 1)
        if i == self.pos: return self.fr
        if i < self.pos or i > self.pos + 30: self.cap.set(1, i); self.pos = i - 1
        while self.pos < i:
            ok, f = self.cap.read()
            if not ok: break
            self.fr = f; self.pos += 1
        return self.fr

def mblur(img, n, vertical):
    if n < 3: return img
    k = np.zeros((n, n), np.float32)
    if vertical: k[:, n // 2] = 1.0 / n
    else: k[n // 2, :] = 1.0 / n
    return cv2.filter2D(img, -1, k)

def render(k, srcs):
    t = k / FPS * SPD
    i = seg_at(t); sg = SEGS[i]; st = sg['s0'] + (t - E[i]) * sg.get('speed', 1.0)
    cx, cy, ch = cam_at(i, st)
    zo = 1.0; vb = 0; hb = 0; dy = 0
    # aggressive swoosh open
    # old prompt A3: footage slides UP ~620 px into place while zooming 1.38 -> 1.0, ease-out, 0.43 s,
    # heavy vertical motion blur strongest on frame 0 (text does not move)
    if t < 0.43: f = ease(t / 0.43); zo = 1.38 - 0.38 * f; vb = int(130 * (1 - f)); dy = spec.get('INTRO_DY', 620) * (1 - f)
    # whip / white transitions between segments
    wf = 0.0
    for j in range(1, len(SEGS)):
        d = t - E[j]
        if SEGS[j].get('tin') == 'whip' and -0.133 <= d < 0.133:
            f = 1 - abs(d) / 0.133; zo *= 1 + 0.2 * f; hb = int(110 * f)
        if SEGS[j].get('tin') == 'white' and -0.07 <= d < 0.1: wf = max(wf, 1 - abs(d) / 0.1)
    for ev in EV:   # landing punch-in
        if ev['k'] == 'punch' and ev['t'] <= t < ev['t'] + ev.get('d', 1.4):
            d = t - ev['t']; amt = ev.get('z', 1.3)
            f = ease(d / 0.2) if d < 0.2 else (1 - smooth((d - 1.0) / 0.4) if d > 1.0 else 1)
            zo *= 1 + (amt - 1) * f
            px, py = ev['at']; cx += (px - cx) * f * 0.6; cy += (py - cy) * f * 0.6
    ch = ch / zo; cw = ch * WW / WHh
    src = srcs[sg.get('src', spec['SRC'])]
    sw, shh = src.cap.get(3), src.cap.get(4)
    cx = min(max(cx, cw / 2), sw - cw / 2); cy = min(max(cy, ch / 2), shh - ch / 2)
    sc = WHh / ch
    M = np.float32([[sc, 0, WW / 2 - cx * sc], [0, sc, WHh / 2 - cy * sc + dy]])
    if sg.get('mirror'): M = np.float32([[-sc, 0, WW / 2 + cx * sc], [0, sc, WHh / 2 - cy * sc + dy]])
    win = cv2.warpAffine(src.get(st), M, (WW, WHh), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    win = grade(win)
    if vb: win = mblur(win, vb, True)
    if hb: win = mblur(win, hb, False)
    if wf > 0: win = (255 - (255 - win.astype(np.float32)) * (1 - 0.85 * wf)).astype(np.uint8)
    def S2W(p): return ((p[0] - cx) * sc * (-1 if sg.get('mirror') else 1) + WW / 2, (p[1] - cy) * sc + WHh / 2 + dy)
    # flashes
    for ev in EV:
        if ev['k'] == 'flash':
            d = t - ev['t']; pk = ev.get('a', 0.55)
            if -0.067 <= d < ev.get('d', 0.4):
                a = pk * (1 + d / 0.067) if d < 0 else pk * (1 - d / ev.get('d', 0.4))
                col = np.array((70, 255, 40) if ev['c'] == 'green' else (30, 30, 255), np.float32)
                win = (win.astype(np.float32) * (1 - a) + col * a).astype(np.uint8)
    # markers in window coords (source-point tracked)
    for ev in EV:
        k_ = ev['k']
        if k_ in ('circle', 'arrow', 'x', 'pop', 'hud', 'traj', 'dash') and ev['t0'] <= t < ev['t1']:
            d = t - ev['t0']; out = ev['t1'] - t; al = min(1.0, out / 0.15)
            p = S2W(ev['at']) if 'at' in ev else None
            if k_ == 'circle':
                r = ev.get('r', 90) * min(1, sc * ev.get('rs', 1)) if ev.get('track_scale') else ev.get('r', 90)
                ci = np.asarray(CIRCLE.resize((int(2 * r), int(2 * r * ev.get('ry', 1.0))), Image.LANCZOS))
                blit_c(win, ci, p[0], p[1], al, 0.6 + 0.4 * back(d / 0.2))
            elif k_ == 'arrow':
                a = np.asarray(arrow_img(ev.get('len', 150)))
                blit_c(win, a, p[0], p[1] - ev.get('gap', 60) - a.shape[0] / 2 - 12 * math.sin(d * 9), al, 0.5 + 0.5 * back(d / 0.2))
            elif k_ == 'x':
                blit_c(win, np.asarray(x_img()), p[0], p[1], al, 0.4 + 0.6 * back(d / 0.15))
            elif k_ == 'pop':
                a = TXT_POP.setdefault(ev['text'], np.asarray(text_lines([[(ev['text'], ev.get('c', 'lime'))]], 'mont_blk', ev.get('size', 70), 6, (0, 0, 0))))
                blit_c(win, a, p[0] + ev.get('dx', 0), p[1] - ev.get('dy', 110) - 40 * ease(d / 0.5), al, 0.5 + 0.5 * back(d / 0.2))
            elif k_ == 'hud':
                a = TXT_POP.setdefault('HUD' + ev['text'], np.asarray(hud_img(ev['text'])))
                blit_c(win, a, p[0] + ev.get('dx', 0), p[1] + ev.get('dy', -150), al * (0.75 + 0.25 * math.sin(d * 20)) if d < 0.4 else al)
            elif k_ == 'dash':
                r = ev.get('r', 70); ang = d * 120
                for a0 in range(0, 360, 30):
                    cv2.ellipse(win, (int(p[0]), int(p[1])), (r, int(r * 0.55)), 0, a0 + ang, a0 + ang + 18, (30, 30, 235), 7, cv2.LINE_AA)
            elif k_ == 'traj':
                pts = ev['pts']; f = min(1.0, d / ev.get('draw', 0.3))
                n = max(2, int(len(pts) * f))
                pp = np.array([S2W(q) for q in pts[:n]], np.int32)
                ov = win.copy(); cv2.polylines(ov, [pp], False, (255, 255, 255), 14, cv2.LINE_AA)
                ov = cv2.GaussianBlur(ov, (0, 0), 4); win = cv2.addWeighted(win, 0.6, ov, 0.4, 0)
                cv2.polylines(win, [pp], False, (255, 255, 255), 5, cv2.LINE_AA)
    # canvas
    if LAY in ('B', 'C'):
        can = np.full((H, W, 3), 255, np.uint8); can[WY:WY + WHh, WX:WX + WW] = win
    else: can = win
    for ev in EV:
        if ev['k'] == 'replay' and ev['t0'] <= t < ev['t1']:
            blit_c(can, TXT_POP.setdefault('REPLAY', np.asarray(replay_img())), 230, WY + 120 if LAY in ('B', 'C') else 520)
    # text layers (hook, labels, typed, CTA)
    for ev in EV:
        if ev['k'] == 'text' and ev.get('t0', 0) <= t < ev.get('t1', 1e9):
            a = TXT[id(ev)]; d = t - ev.get('t0', 0); out = ev.get('t1', 1e9) - t
            al = 1.0 if out > 0.2 else out / 0.2
            scl = 1.0
            if ev.get('anim') == 'pop' and d < 0.25: scl = 0.6 + 0.4 * back(d / 0.25)
            if ev.get('anim') == 'type':
                n = sum(len(w) for ln in ev['lines'] for w, _ in ln); cut = int(a.shape[1] * min(1, 0.08 + d * ev.get('cps', 14) / max(1, n)))
                a = a.copy(); a[:, cut:, 3] = 0
            blit_c(can, a, ev.get('x', 540), ev['y'], al, scl)
    return can

TXT_POP = {}
def hud_img(text):
    f = F('mont_blk', 40); w = int(f.getlength(text)) + 50
    im = Image.new('RGBA', (w + 40, 110), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((20, 20, w + 20, 90), 12, fill=(5, 20, 30, 200), outline=(63, 246, 255, 255), width=4)
    g = im.filter(ImageFilter.GaussianBlur(8)); im = Image.alpha_composite(g, im); d = ImageDraw.Draw(im)
    d.text((45, 30), text, font=f, fill=(63, 246, 255, 255))
    return im
def replay_img():
    f = F('bebas', 74); im = Image.new('RGBA', (300, 130), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((20, 20, 280, 110), fill=(225, 20, 20, 255)); d.text((48, 28), 'REPLAY', font=f, fill=(255, 255, 255, 255))
    return im.rotate(6, resample=Image.BICUBIC, expand=True)

def worker(a, b, path):
    srcs = {p: Src(p) for p in set([spec['SRC']] + [sg.get('src', spec['SRC']) for sg in SEGS])}
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '10', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE)
    for k in range(a, b): p.stdin.write(render(k, srcs).tobytes())
    p.stdin.close(); p.wait()

def peak_off(p):
    a = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-t', '2', '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout
    x = np.abs(np.frombuffer(a, np.int16).astype(np.float32)); env = np.convolve(x, np.ones(160) / 160, 'same')
    return float(np.argmax(env) / 16000)
def vol(p, ss=None, dur=None):
    cmd = ['ffmpeg', '-v', 'info'] + (['-ss', str(ss)] if ss is not None else []) + ['-i', p] + (['-t', str(dur)] if dur else []) + ['-af', 'volumedetect', '-f', 'null', '-']
    r = subprocess.run(cmd, capture_output=True, text=True).stderr
    return float(re.search(r'mean_volume: (-?[\d.]+)', r).group(1)), float(re.search(r'max_volume: (-?[\d.]+)', r).group(1))

def build_audio(wav):
    srcl = sorted(set([spec['SRC']] + [sg.get('src', spec['SRC']) for sg in SEGS])); ins = []; fl = []; parts = []
    for p in srcl: ins += ['-i', p]
    for j, sg in enumerate(SEGS):
        si = srcl.index(sg.get('src', spec['SRC'])); sp = sg.get('speed', 1.0); dur = (sg['s1'] - sg['s0']) / sp
        tempo = f',atempo={sp}' if sp != 1.0 else ''
        mute = ',volume=0.35' if sp != 1.0 else ''
        fl.append(f"[{si}:a]atrim={sg['s0']}:{sg['s1']},asetpts=PTS-STARTPTS{tempo}{mute},aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:d=0.015,afade=t=out:st={dur - 0.02:.3f}:d=0.02[g{j}]")
        parts.append(f'[g{j}]')
    fl.append(''.join(parts) + f'concat=n={len(SEGS)}:v=0:a=1[game]')
    # game audio rendered on its own first: amix cuts the mix short when segments jump back in the source
    gw = wav + '.game.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y'] + ins + ['-filter_complex', ';'.join(fl), '-map', '[game]', '-ar', '48000', gw], check=True)
    ins = ['-i', gw]; fl = ['[0:a]anull[game]']
    gmean, gmax = vol(spec['SRC'])
    mix = ['[game]']; n = 1
    for ev in EV:
        if ev['k'] != 'sfx': continue
        p = S + '/res/sfx/' + ev['f']; po = ev.get('po', peak_off(p)) if not ev.get('end') else 0; _, smax = vol(p)
        if ev.get('end'):     # file must END on t (e.g. gunreload ends on release)
            dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
            start = ev['t'] - dur
        else: start = ev['t'] - po
        g = (gmax + ev.get('db', -4)) - smax
        trim = f"atrim=start={-start:.3f}," if start < 0 else ''
        dl = int(max(0, start) * 1000); ins += ['-i', p]
        cut = f",atrim=0:{ev['dur']},afade=t=out:st={max(0, ev['dur'] - 0.15)}:d=0.15" if ev.get('dur') else ''
        fl.append(f"[{n}:a]{trim}asetpts=PTS-STARTPTS{cut},aformat=sample_rates=48000:channel_layouts=stereo,volume={g:.1f}dB,adelay={dl}|{dl}[s{n}]")
        mix.append(f'[s{n}]'); n += 1
    mf, mst, mrel = spec['MUSIC']; mp = S + '/res/songs/' + mf; mmean, _ = vol(mp, mst, LEN)
    g = (gmean + mrel) - mmean; ins += ['-i', mp]
    fl.append(f"[{n}:a]atrim=start={mst}:duration={LEN:.3f},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,volume={g:.1f}dB,afade=t=out:st={LEN - 0.3:.3f}:d=0.3[mus]")
    mix.append('[mus]')
    fl.append(''.join(mix) + f'amix=inputs={len(mix)}:normalize=0:duration=first,asetrate=48000*{PITCH},aresample=48000,atempo={SPD / PITCH:.5f},loudnorm=I=-14:TP=-1:LRA=11[out]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y'] + ins + ['-filter_complex', ';'.join(fl), '-map', '[out]', '-ar', '48000', wav], check=True)

if __name__ == '__main__':
    T0 = time.time(); tmp = OUT + '.parts'; os.makedirs(tmp, exist_ok=True)
    if len(sys.argv) > 3 and sys.argv[3] == 'still':
        srcs = {p: Src(p) for p in set([spec['SRC']] + [sg.get('src', spec['SRC']) for sg in SEGS])}
        for tt in sys.argv[4].split(','): cv2.imwrite(f'{tmp}/still_{tt}.jpg', render(int(float(tt) * FPS), srcs))
        sys.exit()
    from multiprocessing import Process
    wav = tmp + '/a.wav'; pa = Process(target=build_audio, args=(wav,)); pa.start()
    nw = 4; bd = [NF * j // nw for j in range(nw + 1)]
    ps = [Process(target=worker, args=(bd[j], bd[j + 1], f'{tmp}/p{j}.mp4')) for j in range(nw)]
    for p in ps: p.start()
    for p in ps: p.join()
    pa.join()
    open(tmp + '/l.txt', 'w').write(''.join(f"file 'p{j}.mp4'\n" for j in range(nw)))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', tmp + '/l.txt', '-i', wav,
                    '-c:v', 'libx264', '-preset', 'medium', '-b:v', '8M', '-maxrate', '10M', '-bufsize', '16M', '-pix_fmt', 'yuv420p', '-r', '30',
                    '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', OUT], check=True)
    print(f'RENDER {os.path.basename(OUT)} frames {NF} dur {NF / FPS:.2f}s time {time.time() - T0:.1f}s')
