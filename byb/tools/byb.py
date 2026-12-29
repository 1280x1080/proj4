# BYB Trevor renderer (blueprint v2). usage: python3 byb.py SPEC.py OUT.mp4
# Draws at 30 fps straight on the sped-up (1.05x) timeline, 4 worker processes, keyframe sources in /dev/shm.
import sys, os, json, math, random, subprocess, time, re
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = '/tmp/claude-0/s/873993270388/scratchpad'
FD = S + '/fonts/np/fontsource-montserrat-5.3.1/files/'
W, H = 1080, 1920
WT, WB = 420, 1495
WH = WB - WT
FPS, SPD = 30, 1.05
YEL, LIM, CYA = (248, 253, 41), (78, 250, 30), (14, 252, 247)
GREEN_FL = np.array([0, 247, 170], np.float32)   # BGR of green.png (#AAF700)
RED_FL = np.array([58, 42, 255], np.float32)     # BGR #FF2A3A
CF_GREEN = np.array([0, 247, 170], np.float32); CF_RED = np.array([0, 0, 255], np.float32)   # BGR of green.png / red.png

CAPCUT = S + '/res/fonts/CapcutMontserrat.ttf'
def cc(size): return ImageFont.truetype(CAPCUT, size)
def shear(im, k=0.21):
    w, h = im.size; e = int(h * k) + 2
    return im.transform((w + e, h), Image.AFFINE, (1, k, -e + h * 0 , 0, 1, 0), resample=Image.BICUBIC)
def font(w, it, size):
    return ImageFont.truetype(FD + f'montserrat-latin-{w}-{"italic" if it else "normal"}.woff', size)

# ---------------------------------------------------------------- spec
spec = {}
exec(open(sys.argv[1]).read(), spec)
OUT = sys.argv[2]
# ANTI VIEWJAIL (client guideline): speed up + pitch up (voices pitched more than the speed-up, length kept >= 15.5 s)
SPD = spec.get('SPD', SPD); PITCH = spec.get('PITCH', SPD)
SRC = spec['SRC']; WORDS = json.load(open(spec['WORDS']))['words']
SEGS = spec['SEGS']        # list of dict(s0, s1, cams=[(src_t, (cx,cy,h), ease_s)])
E = []; acc = 0.0
for sg in SEGS:
    E.append(acc); acc += sg['s1'] - sg['s0']
EDIT_LEN = acc
NF = int(EDIT_LEN / SPD * FPS)

def et(src_t, seg=None):
    """source time -> edit time (first segment containing it, or the given segment index)"""
    idx = range(len(SEGS)) if seg is None else [seg]
    for i in idx:
        sg = SEGS[i]
        if 'hook' in sg and seg is None: continue
        if sg['s0'] - 1e-6 <= src_t <= sg['s1'] + 1e-6: return E[i] + src_t - sg['s0']
    raise ValueError(f'src {src_t} not in edit')
spec['et'] = et
EV = spec['events'](et) if callable(spec.get('events')) else []
# CapCut Camera Flash transition (whop ai v2 > CapCut Animations Replicated > camera_flash.py): ev t = the cut (edit time)
# 0.3 s OUTPUT time centred on the cut + its sfx from the transition start (file in-point 0.10 s, 0.3 s long)
sys.path.insert(0, '/home/user/proj4/anims/capcut_color_flash'); import color_flash as _cf
_FL = {}
def _first_loud(f):
    if f not in _FL: _FL[f] = _cf.first_loud(S + '/res/sfx/' + f)
    return _FL[f]
def _sync(f):
    """point of the file that lands on the 80% flash frame = its first loudest moment (user rule: loudest part of the sfx on the strongest flash frame).
    Files that peak late (money, kaching, tuco, wow...) would start long before the flash: use their first strong hit, else the first audible moment."""
    fl = _first_loud(f); p = S + '/res/sfx/' + f; hit = _cf.first_loud(p, 0.6); st = _cf.first_loud(p, 0.06)
    return fl if fl - st <= 0.067 else hit if hit - st <= 0.15 else st
# Swoosh IN sound (user 2026-12-23: +7 dB, ding came too late). Awkward / ding at 0.0 are heard 0.03 s after the first frame (silence at the
# start of the file is skipped), both at the same loudness, a bit over the voice and never ducked.
SW_REL = {'akward sfx.mp3': -5.0, 'ding sfx.mp3': -1.0}
for _e in EV:
    if spec.get('SWOOSH') and _e['k'] == 'sfx' and _e.get('start') and _e['t'] == 0 and _e['f'] in SW_REL:
        _e.update(t=0.03 - _cf.first_loud(S + '/res/sfx/' + _e['f'], 0.06), rel=SW_REL[_e['f']] + _e.get('swrel', 0.0), noduck=True)
for _e in list(EV):
    if _e['k'] == 'flash':   # CapCut colour flash (whop ai v2 > CapCut Animations Replicated > color_flash.py); t = the 80% frame
        _e.setdefault('d', 0.5 if _e['c'] == 'green' else 25 / 60)
        _sf = _e.get('sfx', 'ding sfx.mp3' if _e['c'] == 'green' else 'fahhh sfx.mp3')
        if _sf: EV.append(dict(k='sfx', f=_sf, t=_e['t'] - _sync(_sf), rel=_e.get('rel', -4.0), noduck=_e.get('noduck', False), start=True, **({'dur': _e['sdur']} if 'sdur' in _e else {})))
for _e in list(EV):
    if _e['k'] == 'hit':   # sfx without a flash: its first audible moment lands on t (same as camp.py)
        EV.append(dict(k='sfx', f=_e['f'], t=_e['t'] - _cf.first_loud(S + '/res/sfx/' + _e['f'], 0.06), rel=_e.get('rel', -4.0), noduck=_e.get('noduck', False), start=True, **({'dur': _e['dur']} if 'dur' in _e else {})))
def _riser(sec):
    """'riser sfx.mp3' cut at its peak (sound stops there) and stretched to exactly sec seconds of edit time (same as camp.py)"""
    src = S + '/res/sfx/riser sfx.mp3'; out = f'_riser_{sec:.3f}.wav'
    x = np.abs(np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', src, '-ac', '1', '-ar', '48000', '-f', 's16le', '-']), np.int16).astype(np.float32)) / 32768
    end = (np.where(x > 0.05)[0][-1] + 1) / 48000
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-af', f'atrim=0:{end:.4f},asetpts=PTS-STARTPTS,aresample=48000,atempo={end / sec:.5f},apad,atrim=0:{sec:.4f},afade=t=out:st={sec - 0.01:.4f}:d=0.01', S + '/res/sfx/' + out], check=True)
    return out
for _e in list(EV):
    if _e['k'] == 'riser':   # t = the hook cut (same t as the cflash), riser ends on the first frame of the camera flash. end='flash': t = a colour flash, it ends on that flash's first frame. t0 = start
        _t1 = _e['t'] - (_cf.KF if _e.get('end') == 'flash' else 0.15) * spec.get('SPD', 1.0); _t0 = max(_e.get('t0', 0.0), _t1 - 3.5)
        EV.append(dict(k='sfx', f=_riser(_t1 - _t0), t=_t0, rel=_e.get('rel', 0.0), start=True))
for _e in list(EV):
    if _e['k'] == 'cflash':
        EV.append(dict(k='sfx', f='camera flash sfx.mp3', t=_e['t'] - 0.15 * spec.get('SPD', 1.0), rel=-2.0 + 7.0 + _e.get('rel', 0.0), noduck=True, start=True, ss=0.10, dur=0.30, nofade=True))   # user 2026-12-23: camera flash sfx +7 dB, never ducked

sys.path.insert(0, '/home/user/proj4/anims/capcut_popup_punch'); import popup_punch as _pp
for _e in list(EV):
    if _e['k'] == 'ipop' and _e.get('sfx', 'shock sfx.mp3'):   # aggressive image pop-up: the sfx is heard on its first frame
        EV.append(dict(k='sfx', f=_e.get('sfx', 'shock sfx.mp3'), t=_e['t'] - _cf.first_loud(S + '/res/sfx/' + _e.get('sfx', 'shock sfx.mp3'), 0.06), rel=_e.get('rel', -4.0), start=True, **({'dur': _e['sdur']} if 'sdur' in _e else {})))
for _e in EV:   # k='tw' = CapCut typewriter copy (anims/capcut_typewriter): dict(k='tw', text='*Release Day*', t=<start>, type=1.066, hold=.173, fade=.272). Word captions stay away while it is on screen
    if _e['k'] == 'tw':
        sys.path.insert(0, '/home/user/proj4/anims/capcut_typewriter'); import typewriter as _tw
        _sp = spec.get('SPD', 1.0); _e['_tw'] = _tw.Typewriter(_e['text'], 1080, 1920, _e.get('type', _tw.TYPE), _e.get('hold', _tw.HOLD), _e.get('fade', _tw.FADE), y=_e.get('y', .5)); _e['t1'] = _e['t'] + _e['_tw'].total * _sp
for _e in list(EV):
    if _e['k'] == 'tw': EV.append(dict(k='sfx', f=_tw.SFX, t=_e['t'], rel=_e.get('rel', -6.0), noduck=True, start=True, ss=_tw.SFX_SKIP, dur=_e['_tw'].sfx_len))
def seg_at(t):
    for i in range(len(SEGS) - 1, -1, -1):
        if t >= E[i] - 1e-9: return i
    return 0

def ease(x): x = min(max(x, 0.0), 1.0); return 1 - (1 - x) ** 2.2
def smooth(x): x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)

def cam_at(i, src_t):
    keys = SEGS[i]['cams']; cur = keys[0][1]
    for (kt, c, ed) in keys[1:]:
        if src_t < kt: break
        if ed > 0 and src_t < kt + ed:
            f = smooth((src_t - kt) / ed)
            return tuple(a + (b - a) * f for a, b in zip(cur, c))
        cur = c
    return cur

# ---------------------------------------------------------------- captions (one word, random colour)
FIX = spec.get('WORDFIX', {})
def cap_clean(w):
    """caption text (user 2026-12-23): all lowercase, no apostrophes, commas or any other punctuation. $ % and the point inside a number stay, a dash becomes a space."""
    w = re.sub(r'(?<=\d)\.(?=\d)', '\x00', re.sub(r'[-\u2013\u2014/]', ' ', str(w)))
    return re.sub(r'\s+', ' ', re.sub(r'[^\w\s$%\x00]|_', '', w)).strip().replace('\x00', '.').lower()
def one_word(caps, cols, seed=7):
    """user 2026-12-29: never two words at once. A caption with several words is split (time shared by word length), and every caption ends when the next one starts"""
    r = random.Random(seed); caps = sorted(caps, key=lambda c: c[0]); o = []; last = []
    for i, c in enumerate(caps):
        t0, t1, ws = c[0], c[1], c[2].split(); nx = caps[i + 1][0] if i + 1 < len(caps) else 1e9
        if nx > t0: t1 = min(max(t1, t0 + .14 * len(ws)) if len(ws) > 1 else t1, nx)
        n = [len(w) + 2 for w in ws]; t = t0
        for k, w in enumerate(ws):
            e = t0 + (t1 - t0) * sum(n[:k + 1]) / sum(n); col = c[3] if k == 0 else r.choice([x for x in cols if x != last[-1]]); last.append(col); o.append((t, e, w, col, *c[4:])); t = e
    for i in range(1, len(o)):                                                  # very fast talk: every word stays at least 0.1 s, the next one comes a moment later
        a, b = o[i - 1], o[i]
        if b[0] - a[0] < .1: o[i] = (a[0] + .1, max(b[1], a[0] + .2), *b[2:])
    return [(c[0], min(max(c[1], c[0] + .1), o[i + 1][0]) if i + 1 < len(o) else c[1], *c[2:]) for i, c in enumerate(o)]
caps = []
rng = random.Random(spec.get('SEED', 7)); last = []; caps_prev = []
CB_COLS = [(253, 254, 27), (7, 253, 253), (130, 255, 20)]   # Color Bounce (user 2026-12-24): ONLY yellow, cyan, green, random per word. No white, never red
words = []
for (a, b, w) in WORDS:
    k = round(a, 2)
    if k in FIX:
        if FIX[k] is None:
            if words: words[-1][1] = b
            continue
        w = FIX[k]
    words.append([a, b, w])
for i, sg in enumerate(SEGS):
    if 'hook' in sg: continue
    ws = [w for w in words if w[0] >= sg['s0'] - 0.02 and w[1] <= sg['s1'] + 0.08 and w[0] < (sg.get('vend') or sg['s1']) - 0.05]
    for j, (a, b, w) in enumerate(ws):
        t0 = E[i] + max(a, sg['s0']) - sg['s0']
        nxt = (E[i] + ws[j + 1][0] - sg['s0']) if j + 1 < len(ws) else E[i] + sg['s1'] - sg['s0']
        t1 = min(E[i] + min(b, sg['s1']) - sg['s0'] + 0.15, nxt)
        if nxt - t0 > 0.9: t1 = min(t1, t0 + 0.7)
        t1 = max(t1, t0 + 0.12)
        txt = cap_clean(w)
        caps_prev[:] = [w]
        if sg.get('censor') and a >= sg['censor'][0] - 0.05 and b <= sg['censor'][1] + 0.08: txt = '???'
        if not txt: continue
        choices = CB_COLS
        if len(last) >= 2 and last[-1] == last[-2]: choices = [c for c in choices if c != last[-1]]
        col = rng.choice(choices); last.append(col)
        caps.append((t0, t1, txt, col))
for ex in spec.get('EXTRA_CAPS', []):     # e.g. ("hahaha", t0, t1)
    col = rng.choice(CB_COLS); caps.append((ex[1], ex[2], cap_clean(ex[0]), col))
caps = [c for c in caps if not any(e['k'] == 'tw' and c[0] < e['t1'] and c[1] > e['t'] for e in EV)]; caps = one_word(caps, CB_COLS, spec.get('SEED', 7))
for _e in EV:   # typed captions follow the same rule
    if _e['k'] == 'typed': _e['green'] = [cap_clean(g) for g in _e.get('green', [])]; _e['text'] = cap_clean(_e['text'])

def text_img(txt, fnt, fill, stroke=0, stroke_fill=(0, 0, 0), shadow=None, extra=None):
    """RGBA PIL image of one line; extra = list of (substr, colour) recolouring"""
    pad = 30 + stroke
    bb = fnt.getbbox(txt, stroke_width=stroke)
    w, h = bb[2] - bb[0] + 2 * pad, bb[3] - bb[1] + 2 * pad
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x, y = pad - bb[0], pad - bb[1]
    if shadow:
        sh = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
        ds.text((x + shadow[0], y + shadow[1]), txt, font=fnt, fill=(0, 0, 0, shadow[3]), stroke_width=stroke, stroke_fill=(0, 0, 0, shadow[3]))
        sh = sh.filter(ImageFilter.GaussianBlur(shadow[2])); im = Image.alpha_composite(im, sh); d = ImageDraw.Draw(im)
    d.text((x, y), txt, font=fnt, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)
    if extra:
        for sub, col in extra:
            p = txt.find(sub)
            if p < 0: continue
            ox = fnt.getlength(txt[:p])
            d.text((x + ox, y), sub, font=fnt, fill=col, stroke_width=stroke, stroke_fill=stroke_fill)
    return im

CAP_SIZE = 64                      # same size as before (user 2026-12-19: change style only, not size)
CAPF = cc(CAP_SIZE)
cap_cache = {}
def cap_img(txt, col):
    """CapCut Color Bounce look (src/captions/StretchPopCaption.tsx scaled to 64 px): round black outline,
    two soft drop shadows (3,5 px blur 22 a.62 + 0,2 px blur 10 a.30 at 167 px)"""
    k = (txt, col)
    if k not in cap_cache:
        r = CAP_SIZE / 167.0
        st = max(2, round(13 * r))
        pad = 40
        bb = CAPF.getbbox(txt, stroke_width=st)
        w, h = bb[2] - bb[0] + 2 * pad, bb[3] - bb[1] + 2 * pad
        x, y = pad - bb[0], pad - bb[1]
        txt_l = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        ImageDraw.Draw(txt_l).text((x, y), txt, font=CAPF, fill=col + (255,), stroke_width=st, stroke_fill=(0, 0, 0, 255))
        a = txt_l.split()[3]
        out = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        for (dx, dy, blur, alpha) in [(3 * r, 5 * r, 22 * r, 0.62), (0, 2 * r, 22 * r * 0.45, 0.30)]:
            sh = Image.new('L', (w, h), 0); sh.paste(a, (round(dx), round(dy)))
            sh = sh.filter(ImageFilter.GaussianBlur(blur / 2)).point(lambda v: int(v * alpha))
            out = Image.alpha_composite(out, Image.merge('RGBA', (Image.new('L', (w, h), 0),) * 3 + (sh,)))
        cap_cache[k] = Image.alpha_composite(out, txt_l)
    return cap_cache[k]
CB_ST = [0, 17, 33, 50, 67, 83, 100, 117, 133, 150, 167, 183]
CB_SV = [0.865, 0.88, 0.93, 1.0, 1.06, 1.088, 1.08, 1.06, 1.04, 1.02, 1.005, 1.0]
CB_BT = [0, 33, 67, 100, 117]; CB_BV = [22, 16, 8, 2, 0]
def cap_frame(txt, col, ms):
    """Color Bounce motion: horizontal stretch 0.865 -> 1.088 -> 1.0 in 183 ms + horizontal motion blur 22 -> 0 px in 117 ms"""
    im = cap_img(txt, col)
    sx = float(np.interp(ms, CB_ST, CB_SV)); bl = float(np.interp(ms, CB_BT, CB_BV))
    if abs(sx - 1) > 1e-3: im = im.resize((max(1, round(im.width * sx)), im.height), Image.BICUBIC)
    if bl > 0.2:
        arr = np.asarray(im).astype(np.float32)
        pm = arr.copy(); pm[..., :3] *= arr[..., 3:4] / 255.0
        pm = cv2.GaussianBlur(pm, (0, 0), sigmaX=bl, sigmaY=0.01)
        al = np.maximum(pm[..., 3:4], 1e-3); pm[..., :3] = np.clip(pm[..., :3] * 255.0 / al, 0, 255)
        im = Image.fromarray(pm.clip(0, 255).astype(np.uint8), 'RGBA')
    return im

# ---------------------------------------------------------------- title
RED_T = (240, 30, 40, 255); GREEN_T = (60, 235, 60, 255); YEL_T = (255, 222, 0, 255)
def make_title(lines):
    # OLD BYB title: CapCut Montserrat 58 px, line pitch 58, white; the ALL CAPS word
    # (or a word wrapped in *stars*) is RED; skull emoji 60 px right after the text.
    f = cc(58); pitch = 58
    sk = Image.open(S + '/res/img/skull.png').convert('RGBA').crop((101, 73, 399, 430)).resize((50, 60), Image.LANCZOS)
    im = Image.new('RGBA', (W, pitch * len(lines) + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, ln in enumerate(lines):
        skull = ln.endswith('💀'); t = ln.replace('💀', '').rstrip()
        words = t.split(' '); plain = ' '.join(w.strip('*^~') for w in words)
        gap = f.getlength(' ') + 4; tw = f.getlength(plain) + (50 + gap if skull else 0)
        x = (W - tw) / 2; y = i * pitch
        for j, w in enumerate(words):
            core = w.strip('*^~')
            if w.startswith('^'): col = GREEN_T
            elif w.startswith('~'): col = YEL_T
            elif w.startswith('*') or (len(core.strip('$,.!?')) > 1 and core.strip('$,.!?').isupper() and core.strip('$,.!?').isalpha()): col = RED_T
            else: col = (255, 255, 255, 255)
            ww = core + (' ' if j < len(words) - 1 else '')
            d.text((x, y), ww, font=f, fill=col); x += f.getlength(ww)
        if skull: im.alpha_composite(sk, (int(x + gap), y + 6))
    return im
TITLE = make_title(spec['TITLE'])

# ---------------------------------------------------------------- overlays
def load_rgba(p):
    return Image.open(S + '/res/img/' + p).convert('RGBA')

_lf = cc(100); _ls = 100 * 817 / _lf.getlength('*TREVOR LAWRENCE*')
LABEL = text_img('*TREVOR LAWRENCE*', cc(int(round(_ls))), (232, 25, 60, 255), stroke=7, stroke_fill=(255, 255, 255, 255))
LABEL_C = (548, 1325)   # measured in ref b1_1 (red text 140-957 x 1296-1353)
ARROW = load_rgba('curved red arrow with white outline v2.png')
# ref b1_1: arrow red body spans x 224-449, y 938-1265 (canvas). resource red body x 148-317, y 56-345
_sx = (449 - 224) / (317 - 148); _sy = (1265 - 938) / (345 - 56)
ARROW = ARROW.resize((int(ARROW.width * _sx), int(ARROW.height * _sy)), Image.LANCZOS)
ARROW_XY = (int(224 - 148 * _sx), int(938 - 56 * _sy))

def sharpen_pil(im, amt=1.0):
    a = np.array(im).astype(np.float32); rgb = a[..., :3]
    bl = cv2.GaussianBlur(rgb, (0, 0), 1.2); rgb = np.clip(rgb + amt * (rgb - bl), 0, 255)
    a[..., :3] = rgb; return Image.fromarray(a.astype(np.uint8))

pops = {}
for ev in EV:
    if ev['k'] == 'pop' and ev.get('pix'): ev['key'] = ev['img'] + '#pix%d' % ev['pix']
    if ev['k'] == 'pop': ev.setdefault('key', ev['img'] + ('#boom' if ev.get('boom') else ''))
    if ev['k'] == 'pop' and ev['key'] not in pops:
        im = load_rgba(ev['img'])
        if ev.get('pix'):
            pw = int(ev['pix']); ph = max(4, im.height * pw // im.width)
            im = im.resize((pw, ph), Image.BILINEAR).resize((im.width, im.height), Image.NEAREST).filter(ImageFilter.GaussianBlur(ev.get('pblur', 3)))
        th = int(WH * ev.get('h', 0.7)); tw = int(im.width * th / im.height)
        if tw > W * ev.get('maxw', 0.98): tw = int(W * ev.get('maxw', 0.98)); th = int(im.height * tw / im.width)
        pim = sharpen_pil(im.resize((tw, th), Image.LANCZOS), 0.0 if ev.get('pix') else 1.0)
        if ev.get('boom'):
            bw = 10; fr = Image.new('RGBA', (tw + 2 * bw + 40, th + 2 * bw + 40), (0, 0, 0, 0))
            sh = Image.new('RGBA', fr.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((26, 30, 26 + tw + 2 * bw, 30 + th + 2 * bw), fill=(0, 0, 0, 170))
            fr.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
            ImageDraw.Draw(fr).rectangle((20, 20, 20 + tw + 2 * bw - 1, 20 + th + 2 * bw - 1), fill=(255, 255, 255, 255))
            fr.alpha_composite(pim, (20 + bw, 20 + bw)); pim = fr
        pops[ev['key']] = pim

TYF = cc(46)
typ_cache = {}
def typed_img(text, n, green):
    shown = text[:n]
    lines = []; cur = ''
    for wd in shown.split(' '):
        tst = (cur + ' ' + wd).strip()
        if TYF.getlength(tst) > 900 and cur: lines.append(cur); cur = wd
        else: cur = tst
    lines.append(cur)
    ims = [shear(text_img(l, TYF, (255, 255, 255, 255), stroke=2, stroke_fill=(0, 0, 0, 200), shadow=(0, 4, 5, 160),
                    extra=[(g, LIM + (255,)) for g in green if g in l])) for l in lines]
    return ims

# ---------------------------------------------------------------- compositing helpers
def blit(dst, im, cx, cy, alpha=1.0, scale=1.0):
    """alpha-composite a PIL RGBA image onto BGR uint8 numpy dst, centred at (cx,cy)"""
    if scale != 1.0:
        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.BILINEAR)
    a = np.asarray(im)
    x0 = int(round(cx - a.shape[1] / 2)); y0 = int(round(cy - a.shape[0] / 2))
    blit_at(dst, a, x0, y0, alpha)

def blit_at(dst, a, x0, y0, alpha=1.0):
    h, w = a.shape[:2]
    X0, Y0 = max(0, x0), max(0, y0); X1, Y1 = min(dst.shape[1], x0 + w), min(dst.shape[0], y0 + h)
    if X1 <= X0 or Y1 <= Y0: return
    sub = a[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]
    al = sub[..., 3:4].astype(np.float32) / 255 * alpha
    rgb = sub[..., 2::-1].astype(np.float32)
    d = dst[Y0:Y1, X0:X1].astype(np.float32)
    dst[Y0:Y1, X0:X1] = (d * (1 - al) + rgb * al).astype(np.uint8)

G = spec.get('GRADE', dict(c=1.10, s=1.16, warm=0.02))
NV = spec.get('FILTER', 'nightview') == 'nightview'   # CapCut Night-view Color + Sharpen Edges, ON for every video (user 2026-12-24). It replaces 4K + Rich Color: use a source WITHOUT that filter
if NV: sys.path.insert(0, '/home/user/proj4/anims/capcut_nightview_sharpen'); import capcut_nightview_sharpen as _nv
nv = lambda im: _nv.apply(im, W, line=spec.get('NV_LINE', True)) if NV else im
if NV and spec.get('KSRC', '').endswith(('_f.mp4', '_f.mkv')): sys.exit('KSRC already has the 4K + Rich Color filter baked in: use the plain keyed source for Night View')
SHARP = 0.0 if NV or spec.get('KSRC', '').endswith(('_f.mp4', '_f.mkv')) else 0.6
def grade(img):
    f = img.astype(np.float32)
    if 'g' in G: f = 255 * (f / 255) ** (1 / G['g'])   # g > 1 lifts the light (dark footage under the Night-view filter)
    f = (f - 128) * G['c'] + 128 + G.get('b', 0)
    gray = f.mean(axis=2, keepdims=True)
    f = gray + (f - gray) * G['s']
    f[..., 2] *= 1 + G['warm']; f[..., 0] *= 1 - G['warm']
    if SHARP:   # filtered sources (*_f.mp4 = CapCut 4K + Rich Color baked in) are already sharpened
        bl = cv2.GaussianBlur(f, (0, 0), 1.3)
        f = f + SHARP * (f - bl)
    return np.clip(f, 0, 255).astype(np.uint8)

def flash_alpha(ev, t):
    d = t - ev['t']; tot = ev.get('d', 0.23); pk = ev.get('a', 0.65)
    if d < -0.07 or d > tot - 0.07: return 0.0
    if d < 0: return pk * (1 + d / 0.07)
    if d < 0.05: return pk
    return pk * max(0.0, 1 - (d - 0.05) / (tot - 0.12))

# ---------------------------------------------------------------- frame renderer
class Src:
    def __init__(self, path):
        self.cap = cv2.VideoCapture(path); self.fps = self.cap.get(cv2.CAP_PROP_FPS); self.pos = -1; self.fr = None
        self.n = int(self.cap.get(cv2.CAP_PROP_FRAME_COUNT))
    def get(self, t):
        i = min(int(t * self.fps + 1e-6), self.n - 1)
        if i == self.pos: return self.fr
        if i < self.pos or i > self.pos + 30:
            self.cap.set(cv2.CAP_PROP_POS_FRAMES, i); self.pos = i - 1
        while self.pos < i:
            ok, f = self.cap.read()
            if not ok: break
            self.fr = f; self.pos += 1
        return self.fr

HOOKSRC = {}
SWOOSH = spec.get('SWOOSH', False)
sys.path.insert(0, '/home/user/proj4/anims/capcut_swoosh_in'); from swoosh_in import apply as swoosh_apply
sys.path.insert(0, '/home/user/proj4/anims/capcut_camera_flash'); from camera_flash import apply as cflash_apply
sys.path.insert(0, '/home/user/proj4/.claude/skills/clean-cuts/scripts'); import cuts as _cu   # clean-cuts skill (user 2026-12-24): full last word + 0.25 s, camera flash when the context changes
def render(k, src):
    tout = k / FPS; t = tout * SPD
    i = seg_at(t); sg = SEGS[i]; st = sg['s0'] + (t - E[i])
    cx, cy, ch = cam_at(i, st)
    _ov = next((o for o in sg.get('over', ()) if o[0] <= st < o[1]), None)   # over = [(t0, t1, other time in the source, (cx, cy, h)), ...]: other footage while the voice goes on
    if _ov: cx, cy, ch = _ov[3]
    # opening punch-in blur
    zo = 1.0; blur = 0.0
    if tout < 0.43 and not SWOOSH: f = tout / 0.43; zo = 1.10 - 0.10 * f; blur = 24 * (1 - f) ** 1.3
    ch = ch / zo
    cw = ch * W / WH
    cx = min(max(cx, cw / 2), 1920 - cw / 2); cy = min(max(cy, ch / 2), 1080 - ch / 2)
    sc = WH / ch
    M = np.float32([[sc, 0, W / 2 - cx * sc], [0, sc, WH / 2 - cy * sc]])
    if 'hook' in sg:   # b-roll hook from EDITING RESOURCES V2: cover-fit into the window
        hs = HOOKSRC.setdefault(sg['hook'], None) or HOOKSRC.__setitem__(sg['hook'], Src(S + '/res/hooks/' + sg['hook'])) or HOOKSRC[sg['hook']]
        fr = hs.get(st); fh, fw = fr.shape[:2]
        z = sg.get('zoom', 1.0) / zo
        hsc = max(W / fw, WH / fh) * z
        M = np.float32([[hsc, 0, W / 2 - fw / 2 * hsc], [0, hsc, WH / 2 - fh * sg.get('fy', 0.5) * hsc]])
        sc = hsc; cx, cy = fw / 2, fh * sg.get('fy', 0.5)
    else:
        fr = src.get(_ov[2] + st - _ov[0] if _ov else _cu.held(sg, st))
    win = cv2.warpAffine(fr, M, (W, WH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    win = grade(win)
    if blur > 0.3: win = cv2.GaussianBlur(win, (0, 0), blur)
    if sg.get('mirror'): win = np.ascontiguousarray(win[:, ::-1])   # ANTI VIEWJAIL: mirrored segment, always starts on a cut
    if SWOOSH and tout < 0.5:   # CapCut Swoosh IN (whop ai v2 > custom animations > swoosh_in.py) on the clip window
        win = cv2.cvtColor(swoosh_apply(cv2.cvtColor(win, cv2.COLOR_BGR2RGB), tout), cv2.COLOR_RGB2BGR)
    for ev in EV:
        if ev['k'] == 'cflash':
            tr = (t - ev['t']) / SPD + 0.15
            if 0 <= tr < 0.3: win = cflash_apply(win, tr)
    win = nv(win)
    if 0.70 <= tout < 0.87 and not SWOOSH:   # OLD open: white overexposure hit
        e = 0.55 * (1 - (tout - 0.70) / 0.17)
        win = (255 - (255 - win.astype(np.float32)) * (1 - e)).astype(np.uint8)
    # white double-exposure cut
    for ev in EV:
        if ev['k'] == 'white':
            d = t - ev['t']
            if -0.2 <= d < 0.17:
                e = 0.82 * (1 - abs(d) / 0.25) if d >= 0 else 0.82 * (1 - abs(d + 0.0) / 0.3)
                e = max(0.45, e)
                win = (255 - (255 - win.astype(np.float32)) * (1 - e)).astype(np.uint8)
    # flashes (V3)
    for ev in EV:
        if ev['k'] == 'flash':
            a = _cf.alpha((t - ev['t']) / SPD + _cf.KF, ev['d'])
            if a > 0:
                col = CF_GREEN if ev['c'] == 'green' else np.array([222, 20, 161], np.float32) if ev['c'] == 'purple' else CF_RED   # frames are BGR; purple rgb(161, 20, 222) = funny / close moment
                win = np.clip(win.astype(np.float32) * (1 - a) + col * a + 0.5, 0, 255).astype(np.uint8)
    # CapCut aggressive image pop-up (anims/capcut_popup_punch): swoosh in 0.3 s + linear fade out 0.6 s
    for ev in EV:
        if ev['k'] == 'ipop':
            tr = (t - ev['t']) / SPD
            if 0 <= tr < ev.get('dur', 1.0):
                if '_pop' not in ev: ev['_pop'] = _pp.prepare(cv2.imread(S + '/ipop/' + ev['img']), W, WH, ev.get('ax', 0.5), ev.get('ay', 0.5), ev.get('fit', 'auto'))
                win = _pp.frame_at(win, ev['_pop'], tr, ev.get('dur', 1.0))
    # pop-ups (V2)
    for ev in EV:
        if ev['k'] == 'pop' and ev['t0'] - 0.001 <= t < ev['t1']:
            im = pops[ev['key']]; d = t - ev['t0']; out = ev['t1'] - t
            if ev.get('boom'):
                # aggressive slap-in synced to the boom sfx: 1.45x -> 0.94 -> 1.0 in 0.12 s, shake, hold, 0.5 s fade
                if d < 0.06: sc2 = 1.45 - 0.51 * (d / 0.06)
                elif d < 0.12: sc2 = 0.94 + 0.06 * smooth((d - 0.06) / 0.06)
                else: sc2 = 1.0 + 0.03 * (d - 0.12)
                al = 1.0 if out > 0.5 else max(0.0, out / 0.5)
                sh = max(0.0, 1 - d / 0.25); rng = np.random.default_rng(int(t * 1000))
                jx, jy = (rng.uniform(-14, 14, 2) * sh) if sh > 0 else (0, 0)
                yc = WH / 2 + ev.get('dy', 0)
                blit(win, im, W / 2 + ev.get('dx', 0) + jx, yc + jy, al, sc2)
                continue
            sc2 = 0.6 + 0.4 * ease(d / 0.2) if d < 0.2 else 1.0
            al = 1.0 if out > 0.25 else max(0.0, out / 0.25)
            pim = im
            if d < 0.2: pim = im.filter(ImageFilter.GaussianBlur(6 * (1 - d / 0.2)))
            yc = WH / 2 + ev.get('dy', 0)
            if ev.get('anchor') == 'bottom': yc = WH - im.height * sc2 / 2 + ev.get('dy', 0)
            if ev.get('slide') and out < 0.25: yc += (0.25 - out) / 0.25 * 300
            blit(win, pim, W / 2 + ev.get('dx', 0), yc, al, sc2)
    # Trevor label + arrow (V4)
    for ev in EV:
        if ev['k'] == 'label' and ev['t'] <= t < ev['t'] + ev.get('d', 1.15):
            hx, hy = ev['head']
            px = (hx - cx) * sc + W / 2; py = (hy - cy) * sc + WH / 2
            blit_at(win, np.asarray(ARROW), ARROW_XY[0], ARROW_XY[1] - WT)
            blit(win, LABEL, LABEL_C[0], LABEL_C[1] - WT)
    # typed action / quote captions (V5)
    for ev in EV:
        if ev['k'] == 'typed' and ev['t0'] <= t < ev['t1']:
            n = min(len(ev['text']), int((t - ev['t0']) * ev.get('cps', 18)) + 1)
            al = 1.0 if ev['t1'] - t > 0.3 else (ev['t1'] - t) / 0.3
            key = (ev['text'], n)
            if key not in typ_cache:
                typ_cache[key] = [np.asarray(im) for im in typed_img(ev['text'], n, ev.get('green', []))]
            fk = (ev['text'], -1)
            if fk not in typ_cache:
                typ_cache[fk] = [np.asarray(im) for im in typed_img(ev['text'], len(ev['text']), [])]
            ims, full = typ_cache[key], typ_cache[fk]
            y = ev.get('y', 1215 - WT) - (len(full) - 1) * 26
            for j, a in enumerate(ims):
                x0 = int(W / 2 - full[min(j, len(full) - 1)].shape[1] / 2)   # typed left-to-right inside the centred final line
                blit_at(win, a, x0, int(y + j * 52 - a.shape[0] / 2), al)
    # word caption (V6)
    for (t0, t1, txt, col) in caps:
        if t0 <= t < t1:
            d = t - t0
            # CapCut Color Bounce (user 2026-12-19), same 64 px size and position as before
            fi = int(d * FPS + 1e-6)
            blit(win, cap_frame(txt, col, fi * 1000.0 / FPS), W / 2, (WB - WT) / 2, 1.0, 1.0)   # exactly the centre of the square (user 2026-12-23)
            break
    # canvas + borders + title (V7, V8)
    can = np.zeros((H, W, 3), np.uint8)
    can[WT:WB] = win
    f = 1.0 if SWOOSH else ease(tout / 0.77)
    top = int(609 + (WT - 609) * f); bot = int(1310 + (WB - 1310) * f)
    can[:top] = 0; can[bot:] = 0
    ta = np.asarray(TITLE)
    tb = top - 17 - (ta.shape[0] - 20)
    blit_at(can, ta, 0, tb - 0)
    for ev in EV:
        if ev['k'] == 'tw' and ev['t'] <= t < ev['t1']: can = ev['_tw'].draw(can, (t - ev['t']) / spec.get('SPD', 1.0))
    return can

def worker(a, b, path):
    src = Src(spec['KSRC'])
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '10', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE)
    for k in range(a, b): p.stdin.write(render(k, src).tobytes())
    p.stdin.close(); p.wait()

# ---------------------------------------------------------------- audio
def peak_off(p):
    a = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-t', '2', '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout
    x = np.abs(np.frombuffer(a, np.int16).astype(np.float32))
    if len(x) == 0: return 0.0
    env = np.convolve(x, np.ones(160) / 160, 'same')
    return float(np.argmax(env) / 16000)

def vol(p, ss=None, dur=None):
    cmd = ['ffmpeg', '-v', 'info'] + (['-ss', str(ss)] if ss is not None else []) + ['-i', p] + (['-t', str(dur)] if dur else []) + ['-af', 'volumedetect', '-f', 'null', '-']
    r = subprocess.run(cmd, capture_output=True, text=True).stderr
    mv = float(re.search(r'mean_volume: (-?[\d.]+)', r).group(1)); mx = float(re.search(r'max_volume: (-?[\d.]+)', r).group(1))
    return mv, mx

def speaking(t_edit, win=0.5):
    """True if someone is talking in the edit between t_edit and t_edit+win (source-time words mapped through SEGS)."""
    for i, sg in enumerate(SEGS):
        if 'hook' in sg: continue
        a = sg['s0'] + max(0.0, t_edit - E[i]); b = sg['s0'] + (t_edit + win - E[i])
        if b <= sg['s0'] or a >= sg['s1']: continue
        b = min(b, sg['s1'])
        if any(w0 < b and w1 > a for (w0, w1, _w) in WORDS): return True
    return False

def act_rms(path, ss=0, dur=None, pct=70):
    """loudness of the active part of a file (dB RMS of 0.1 s frames above -45 dB, given percentile)."""
    cmd = ['ffmpeg', '-v', 'error', '-ss', str(ss or 0)] + (['-t', str(dur)] if dur else []) + ['-i', path, '-ac', '1', '-ar', '16000', '-f', 's16le', '-']
    a = np.frombuffer(subprocess.check_output(cmd), np.int16).astype(np.float32) / 32768
    fr = a[:len(a) // 1600 * 1600].reshape(-1, 1600)
    db = 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-9); db = db[db > -45]
    return float(np.percentile(db, pct)) if len(db) else -30.0

def build_audio(wav):
    SPEECH_REF = float(np.median([act_rms(SRC, sg['s0'], sg['s1'] - sg['s0'], 70) for sg in SEGS if 'hook' not in sg]))
    ins = ['-i', SRC]; fl = []; n = 1; BLEEPS = []
    parts = []
    dmean0, _ = vol(SRC)
    for j, sg in enumerate(SEGS):
        if 'hook' in sg:
            hp = S + '/res/hooks/' + sg['hook']; hm, _ = vol(hp, sg['s0'], sg['s1'] - sg['s0'])
            ins += ['-i', hp]
            fl.append(f"[{n}:a]atrim={sg['s0']}:{sg['s1']},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,volume={dmean0 + sg.get('db', 0) - hm:.1f}dB,afade=t=in:d=0.012,afade=t=out:st={sg['s1'] - sg['s0'] - 0.015:.3f}:d=0.015[d{j}]")
            parts.append(f'[d{j}]'); n += 1
            continue
        ins += ['-ss', f"{max(0, sg['s0'] - 1):.3f}", '-i', SRC]   # own input per segment: re-using [0:a] stalls on backward jumps (red_d came out 4 s)
        cz = ''
        if sg.get('censor'):
            ca, cb = sg['censor'][0] - sg['s0'], sg['censor'][1] - sg['s0']
            cz = f",volume=enable='between(t,{ca:.3f},{cb:.3f})':volume=0"
            BLEEPS.append((E[j] + ca, cb - ca))
        fl.append(f"[{n}:a]atrim={min(1, sg['s0']):.3f}:{min(1, sg['s0']) + sg['s1'] - sg['s0']:.3f},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo{cz},afade=t=in:d=0.012,afade=t=out:st={(sg.get('vend') or sg['s1'] - 0.015) - sg['s0']:.3f}:d={0.03 if sg.get('vend') else 0.015}[d{j}]")   # vend = voice off after the last word, the picture stays for the 0.25 s break
        parts.append(f'[d{j}]'); n += 1
    fl.append(''.join(parts) + f'concat=n={len(SEGS)}:v=0:a=1,highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=5:release=80:makeup=2,asetrate=48000*{PITCH},aresample=48000,atempo={SPD / PITCH:.5f}[dlg]')
    dmean, dmax = vol(SRC)
    mix = []
    for ev in EV:
        if ev['k'] != 'sfx': continue
        p = S + '/res/sfx/' + ev['f']; po = peak_off(p); _, smax = vol(p)
        start = ev['t'] - po if not ev.get('start') else ev['t']
        # user 2026-12-21: sfx audible but QUIETER than the voice, extra low over speech
        g = SPEECH_REF + ev.get('rel', -4.0) - (4.0 if speaking(start) and not ev.get('noduck') else 0.0) - act_rms(p, ev.get('ss', 0), ev.get('dur'), 90)
        trim = f"atrim=start={ev.get('ss', 0) + max(0, -start):.3f}," if (start < 0 or ev.get('ss')) else ''
        dl = int(max(0, start) * 1000)
        dur = f",atrim=0:{ev['dur']}" if ev.get('dur') else ''
        fo = f",afade=t=out:st={max(0, ev['dur'] - 0.2)}:d=0.2" if ev.get('dur') and not ev.get('nofade') else ''
        ins += ['-i', p]
        fl.append(f"[{n}:a]{trim}asetpts=PTS-STARTPTS{dur}{fo},aformat=sample_rates=48000:channel_layouts=stereo,volume={g:.1f}dB,adelay={dl}|{dl}[s{n}]")
        mix.append(f'[s{n}]'); n += 1
    for (bt, bd) in BLEEPS:
        dl = int(bt * 1000)
        ins += ['-f', 'lavfi', '-i', f'sine=frequency=1000:sample_rate=48000:duration={bd:.3f}']
        fl.append(f"[{n}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={dmax - 9:.1f}dB,afade=t=in:d=0.01,afade=t=out:st={bd - 0.02:.3f}:d=0.02,adelay={dl}|{dl}[s{n}]")
        mix.append(f'[s{n}]'); n += 1
    mf, mst, mrel = spec['MUSIC']
    mp = S + '/res/songs/' + mf; mmean, _ = vol(mp, mst, EDIT_LEN)
    g = (dmean + mrel) - mmean
    ins += ['-stream_loop', '-1', '-i', mp]   # loop: music must cover the whole video
    fl.append(f"[{n}:a]atrim=start={mst}:duration={EDIT_LEN:.3f},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,volume={g:.1f}dB,afade=t=out:st={EDIT_LEN - 0.4:.3f}:d=0.4[mus]")
    mix.insert(0, '[mus]')
    # user 2026-12-19: never pitch the background (music + sfx) -> speed only; voice = pitch + speed
    fl.append(''.join(mix) + f'amix=inputs={len(mix)}:normalize=0:duration=first,atempo={SPD:.5f}[bgm]')
    fl.append('[dlg][bgm]amix=inputs=2:normalize=0:duration=longest,loudnorm=I=-14:TP=-1.5:LRA=11[out]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y'] + ins + ['-filter_complex', ';'.join(fl), '-map', '[out]', '-ar', '48000', wav], check=True)

if __name__ == '__main__':
    T0 = time.time()
    tmp = OUT + '.parts'; os.makedirs(tmp, exist_ok=True)
    _cu.hold(SRC, SEGS)   # wrong scene for a few frames at a cut -> hold the right one
    _cu.snap(SRC, SEGS)   # crop changes on the exact frame where the recording jumps
    if len(sys.argv) > 3 and sys.argv[3] == 'still':
        src = Src(spec['KSRC'])
        for tt in sys.argv[4].split(','):
            cv2.imwrite(f'{tmp}/still_{tt}.jpg', render(int(float(tt) * FPS), src))
        print(f'length {NF / FPS:.1f} s'); sys.exit()
    if not (len(sys.argv) > 3 and sys.argv[3] == 'cuts') and not 15 <= NF / FPS <= 25 and not spec.get('LEN_OK'): sys.exit(f'STOP: {NF / FPS:.1f} s. Videos must be 15 to 25 s (user 2026-12-23): keep only the most entertaining segments. Campaign asks for another length? LEN_OK = "why" in the spec')
    _bad = _cu.check(SRC, [g for g in SEGS], WORDS, SPD, flashes={i for i in range(1, len(SEGS)) for e in EV if e['k'] == 'cflash' and abs(e['t'] - E[i]) < .06}, jumps=spec.get('JUMPS', ()), ok=spec.get('CUT_OK', {}))
    if _bad: sys.exit('STOP, bad cuts:\n' + '\n'.join(_bad))
    if len(sys.argv) > 3 and sys.argv[3] == 'cuts': print(f'cuts ok, length {NF / FPS:.1f} s'); sys.exit()
    from multiprocessing import Process
    wav = tmp + '/a.wav'
    pa = Process(target=build_audio, args=(wav,)); pa.start()
    nw = 4; bounds = [NF * j // nw for j in range(nw + 1)]
    ps = [Process(target=worker, args=(bounds[j], bounds[j + 1], f'{tmp}/p{j}.mp4')) for j in range(nw)]
    for p in ps: p.start()
    for p in ps: p.join()
    pa.join()
    open(tmp + '/l.txt', 'w').write(''.join(f"file 'p{j}.mp4'\n" for j in range(nw)))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', tmp + '/l.txt', '-i', wav,
                    '-vf', 'hqdn3d=1.2:1.2:3:3', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-maxrate', '14M', '-bufsize', '28M',
                    '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', OUT], check=True)
    print(f'RENDER {os.path.basename(OUT)} frames {NF} dur {NF / FPS:.2f}s edit {EDIT_LEN:.2f}s time {time.time() - T0:.1f}s')
