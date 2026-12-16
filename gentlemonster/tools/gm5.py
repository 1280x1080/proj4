"""Gentle Monster x Coreboys renderer v2: refs layout + effects + music bed.
9:16 1080x1920 black canvas; approved line (white, black outline) in the top band; stream clip 4:5 below it.
Per segment: own source (multi-angle), crop x / zoom z, slow push-in 'push', 'shake', white 'flash' in,
*ACTION* labels (pop sfx), red ring + arrow highlight on the eyewear ('ring': (t0, dur, x, y, r) in box coords).
Audio: stream audio + ducked music bed + whoosh on cuts, -14 LUFS.  30 fps.
usage: gm2.py spec.py out.mp4"""
import json, subprocess, sys, os, re, math
from PIL import Image, ImageDraw
S = '/tmp/claude-0/s/873993270388/scratchpad'
TF = S + '/c5/fonts'; SFX = S + '/res/sfx/'; SONGS = S + '/res/songs/'
spec = {}; exec(open(sys.argv[1]).read(), spec)
OUT = sys.argv[2]
SEGS = spec['SEGS']; FIX = spec.get('FIX', {})
VY = 370; VW, VH = 1080, 1350
srcs = []; wmap = {}
for sg in SEGS:
    s = sg.get('src', spec.get('SRC'))
    if s not in srcs: srcs.append(s)
    w = sg.get('words', spec.get('WORDS'))
    if s not in wmap: wmap[s] = [x for seg in json.load(open(w)) for x in seg['w']] if w else []

def ts(t): return '%d:%02d:%05.2f' % (int(t // 3600), int(t % 3600 // 60), t % 60)

def snap(s, a, b):
    ws = wmap[s]
    if not ws: return a, b
    inside = [w for w in ws if w[0] >= a - 0.12 and w[0] < b]
    if inside:
        f0 = inside[0]; prev = [w for w in ws if w[1] <= f0[0] - 0.01]
        lo = prev[-1][1] + 0.03 if prev else 0
        a = max(lo, min(a, f0[0] - 0.10))
        last = inside[-1]; nxt = [w for w in ws if w[0] > last[0]]
        hi = nxt[0][0] - 0.04 if nxt else last[1] + 0.6
        b = min(max(b, last[1] + 0.32), max(hi, last[1] + 0.05))
    return a, b

events = []; t = 0.0; fparts = []; aparts = []; cuts = []; pops = []; rings = []; shocks = []; pops2 = []; segsfx = []; flashes = []; arrows = []; loads = []; brolls = []
for i, sg in enumerate(SEGS):
    s = sg.get('src', spec.get('SRC')); si = srcs.index(s)
    a, b = sg['a'], sg['b']
    if sg.get('snap', True): a, b = snap(s, a, b)
    sg['a'], sg['b'] = a, b; d = b - a
    x0 = sg.get('x', spec.get('X', 500)); z = sg.get('z', 1.0)
    cw = 864 / z; ch = 1080 / z; cx = x0 + (864 - cw) / 2; cy = sg.get('y', (1080 - ch) / 2)
    f = f"[{si}:v]trim={a}:{b},setpts=PTS-STARTPTS,fps=30,crop={cw:.0f}:{ch:.0f}:{cx:.0f}:{cy:.0f},scale={VW}:{VH}:flags=lanczos"
    if sg.get('push') or sg.get('punch'):
        k = sg.get('push', 0); pz = ''.join(f'+{pa}*gte(t,{pt})' for pt, pa in sg.get('punch', []))
        f += f",scale=w='trunc({VW}*(1+{k}*t{pz})/2)*2':h='trunc({VH}*(1+{k}*t{pz})/2)*2':eval=frame,crop={VW}:{VH}"
    if sg.get('shake'):
        f += f",scale={VW + 60}:{VH + 75},crop={VW}:{VH}:'30+18*sin(t*71)':'37+18*cos(t*59)'"
        shocks.append(t)
    if sg.get('flip'): f += ",hflip"
    if sg.get('flash'):
        f += ",fade=in:st=0:d=0.18:color=white"
    h = sg.get('hold', 0)
    if h: f += f",tpad=stop_mode=clone:stop_duration={h}"
    f += f",setsar=1[v{i}]"
    fparts.append(f)
    if sg.get('mute'): aparts.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{d}[a{i}]")
    else: aparts.append(f"[{si}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo" + (f",apad=pad_dur={sg.get('hold', 0)}" if sg.get('hold') else '') + f"[a{i}]")
    if i: cuts.append(t)
    if not sg.get('nocaps'):
        ws = [w for w in wmap[s] if w[0] >= a - 0.05 and w[0] < b - 0.05]
        for k, w in enumerate(ws):
            st = t + max(0, w[0] - a); en = t + min(d, (ws[k + 1][0] - a) if k + 1 < len(ws) else d)
            events.append((st, en, w[2].upper().strip(',.?!')))
    for (at, du, txt) in sg.get('act', []):
        events.append((t + at, t + at + du, '#' + txt)); pops.append(t + at)
    for pp in sg.get('pop', []):
        pops2.append((t + pp[0],) + tuple(pp[1:]))
    for sx in sg.get('sfx', []):
        segsfx.append((t + sx[0],) + tuple(sx[1:]))
    for fl in sg.get('fl', []):
        flashes.append((t + fl[0], fl[1]))
        for sx in fl[2:]: segsfx.append((t + fl[0], sx[0], sx[1]))
    for ar in sg.get('arrow', []):
        arrows.append((t + ar[0],) + tuple(ar[1:]))
    for ld in sg.get('load', []):
        loads.append((t + ld[0],) + tuple(ld[1:]))
        segsfx.append((t + ld[0], 'loading-meme.mp3', 0.45, ld[1]))
    for br in sg.get('broll', []):
        brolls.append((t + br[0],) + tuple(br[1:]))
    for r in sg.get('ring', []):
        rings.append((t + r[0], r[1], r[2], r[3], r[4]))
    t += d + sg.get('hold', 0)
TOTAL = t
# video start: purple flash + awkward sfx (flash peak = sfx peak)
flashes.append((0.12, 'purple')); segsfx.append((0.12 - 0.037, 'akward sfx.mp3', 0.5, None, 'start'))
for k, v in FIX.items():
    ks = k.split(); n = len(ks); i = 0
    while i <= len(events) - n:
        if [e[2] for e in events[i:i + n]] == ks:
            vs = v.split(); s0, s1 = events[i][0], events[i + n - 1][1]; step = (s1 - s0) / len(vs)
            events[i:i + n] = [(s0 + j * step, s0 + (j + 1) * step, vv) for j, vv in enumerate(vs)]; i += len(vs)
        else: i += 1

def tcol(x):
    for k, v in {'{R}': '&H003030FF', '{G}': '&H0000FF9A', '{Y}': '&H0000E6FF', '{B}': '&H00FFB040', '{W}': '&H00FFFFFF'}.items():
        x = x.replace(k, '{\\1c' + v + '}')
    return x
# BYB-style title: big, lines fill the width, block sits right above the video
from PIL import ImageFont as _IF
TSZ = spec.get('TSZ', 108)
_tf = _IF.truetype(TF + '/capcut_montserrat.ttf', 100)
_K = 0.611   # measured: libass width / PIL(100px) width, per 1.04 size unit
def _tw(t): return _tf.getlength(t) * _K * TSZ / 100 + 10
def wrap_title(raw, maxw=990):
    toks = [t for t in raw.replace('|', ' ').replace('Gentle Monster', 'Gentle\u00a0Monster').split(' ') if t]; lines = [[]]; col = '{W}'
    for tk in toks:
        plain = __import__('re').sub(r'\{[RGYBW]\}', '', tk)
        cand = ' '.join(__import__('re').sub(r'\{[RGYBW]\}', '', x) for x in lines[-1] + [tk])
        if lines[-1] and _tw(cand) > maxw:
            lines.append([col + tk if not tk.startswith('{') else tk])
        else:
            lines[-1].append(tk)
        for c in __import__('re').findall(r'\{[RGYBW]\}', tk): col = c
    return [' '.join(l).replace('\u00a0', ' ') for l in lines]
TLINES = wrap_title(spec['TITLE'])
# balance: if last line is much shorter, rewrap narrower
_pl = lambda l: __import__('re').sub(r'\{[RGYBW]\}', '', l)
if len(TLINES) > 1 and _tw(_pl(TLINES[-1])) < 0.45 * max(_tw(_pl(l)) for l in TLINES):
    for _mw in range(990, 640, -10):
        _L = wrap_title(spec['TITLE'], _mw)
        if len(_L) != len(TLINES): break
        TLINES = _L
        if _tw(_pl(_L[-1])) >= 0.6 * max(_tw(_pl(l)) for l in _L): break
TLH = int(TSZ * 0.74); TY0 = VY - 22 - int(TSZ * 0.85) - (len(TLINES) - 1) * TLH
COLS = ['&H00FFFFFF', '&H0000F0FF', '&H0050FF5A', '&H00FFE000']
ass = ['[Script Info]', 'ScriptType: v4.00+', 'PlayResX: 1080', 'PlayResY: 1920', 'WrapStyle: 2', '', '[V4+ Styles]',
       'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding',
       'Style: W,Luckiest Guy,108,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,2,0,1,8,5,5,40,40,0,1',
       'Style: A,Luckiest Guy,80,&H0050FF5A,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,2,0,1,6,4,5,40,40,0,1',
       'Style: T,Capcut Montserrat,' + str(TSZ) + ',&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,5,0,8,30,30,50,1',
       '', '[Events]', 'Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
for li, line in enumerate(TLINES):
    ass.append(f"Dialogue: 2,{ts(0)},{ts(TOTAL)},T,,0,0,0,,{{\\an8\\pos(540,{TY0 + li * TLH})}}{tcol(line.strip())}")
CAPY = VY + int(VH * 0.70); ACTY = VY + int(VH * 0.84); ci = 0
for st, en, txt in events:
    if en - st < 0.03: continue
    if txt.startswith('#'):
        ass.append(f'Dialogue: 1,{ts(st)},{ts(en)},A,,0,0,0,,{{\\pos(540,{ACTY})\\fscx60\\fscy60\\t(0,90,\\fscx105\\fscy105)\\t(90,160,\\fscx100\\fscy100)}}{txt[1:]}')
    else:
        col = COLS[ci % len(COLS)]; ci += 1
        ass.append(f'Dialogue: 1,{ts(st)},{ts(en)},W,,0,0,0,,{{\\pos(540,{CAPY})\\1c{col}\\fscx70\\fscy70\\t(0,80,\\fscx100\\fscy100)}}{txt}')
open(OUT + '.ass', 'w').write('\n'.join(ass) + '\n')

# ring + arrow PNGs
ringin = []
for j, (t0, du, x, y, r) in enumerate(rings):
    im = Image.new('RGBA', (VW, VH), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    for k in range(9): dr.ellipse((x - r - k, y - r * 0.8 - k, x + r + k, y + r * 0.8 + k), outline=(235, 20, 20, 255))
    ax, ay = x + r + 30, y + r * 0.5 + 20
    dr.polygon([(ax - 20, ay - 20), (ax + 70, ay + 10), (ax + 40, ay + 30), (ax + 95, ay + 85), (ax + 75, ay + 105), (ax + 20, ay + 50), (ax, ay + 80)], fill=(235, 20, 20, 255))
    p = f'/dev/shm/gm_ring{j}.png'; im.save(p); ringin.append((p, t0, du))

# floating pop-up layer (float in / out, sine float), rendered as an RGBA video for the clip box
popvid = None
if pops2 or flashes or arrows or loads:
    def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
    cache = {}
    for pp in pops2:
        t0, du, png, size, px, py = pp[:6]
        if png not in cache:
            im = Image.open(png).convert('RGBA'); im.thumbnail((size, size), Image.LANCZOS)
            if len(pp) > 6 and pp[6] == 'slam':
                bg = Image.new('RGBA', im.size, (0, 0, 0, 0)); cache[png] = im; continue
            if len(pp) > 6 and pp[6] == 'round':
                mk = Image.new('L', im.size, 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0, im.size[0] - 1, im.size[1] - 1), radius=int(min(im.size) * 0.08), fill=255)
                a = im.getchannel('A'); from PIL import ImageChops; im.putalpha(ImageChops.multiply(a, mk))
            sh = Image.new('RGBA', (im.size[0] + 40, im.size[1] + 40), (0, 0, 0, 0)); blk = Image.new('RGBA', im.size, (0, 0, 0, 150)); blk.putalpha(im.getchannel('A').point(lambda v: v * 150 // 255))
            from PIL import ImageFilter; sh.alpha_composite(blk, (26, 30)); sh = sh.filter(ImageFilter.GaussianBlur(9)); sh.alpha_composite(im, (20, 20))
            cache[png] = sh
    ARW = Image.open(S + '/wv2/img/curved red arrow with white outline v2.png').convert('RGBA')
    ARW = ARW.resize((int(ARW.size[0] * 0.88), int(ARW.size[1] * 0.88)), Image.LANCZOS)
    TIP0 = (322 * 0.88, 52 * 0.88); DIR0 = 36.0
    _ac = {}
    def arrow_img(ang):
        if ang in _ac: return _ac[ang]
        mk = Image.new('L', ARW.size, 0); ImageDraw.Draw(mk).ellipse((TIP0[0] - 3, TIP0[1] - 3, TIP0[0] + 3, TIP0[1] + 3), fill=255)
        r = ang - DIR0; im = ARW.rotate(r, resample=Image.BICUBIC, expand=True); mm = mk.rotate(r, expand=True)
        bb = mm.getbbox(); tip = ((bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2)
        _ac[ang] = (im, tip); return _ac[ang]
    GEM_SMALL = Image.open(S + '/c5/pop/gsparkle.png').convert('RGBA'); GEM_SMALL.thumbnail((64, 64), Image.LANCZOS)
    popvid = '/dev/shm/gm_pops.mov'
    NF = int(TOTAL * 30) + 2
    pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{VW}x{VH}', '-r', '30', '-i', '-',
                           '-c:v', 'qtrle', popvid], stdin=subprocess.PIPE)
    empty = bytes(VW * VH * 4)
    for fi in range(NF):
        tt = fi / 30; act = [pp for pp in pops2 if pp[0] <= tt < pp[0] + pp[1]]
        fls = [(tp, c) for tp, c in flashes if tp - 0.11 <= tt <= tp + 0.16]
        ars = [a for a in arrows if a[0] <= tt < a[0] + a[1]]; lds = [l for l in loads if l[0] <= tt < l[0] + l[1]]
        if not act and not fls and not ars and not lds: pr.stdin.write(empty); continue
        fr = Image.new('RGBA', (VW, VH), (0, 0, 0, 0))
        for pp in act:
            t0, du, png, size, px, py = pp[:6]; base = cache[png]; lt = tt - t0
            if len(pp) > 6 and pp[6] == 'slam':
                sc = 1.18 - 0.18 * ease(lt / 0.09); fd = min(0.5, du * 0.45); al = 1.0 if lt < du - fd else max(0.0, (du - lt) / fd)
                im = base.resize((max(1, int(base.size[0] * sc)), max(1, int(base.size[1] * sc))), Image.BILINEAR)
                if al < 1: im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v, al=al: int(v * al)))
                fr.alpha_composite(im, (int(px - im.size[0] / 2), int(py - im.size[1] / 2))); continue
            # rises out of the caption: starts hidden behind the caption text, fades in while going up
            capy = int(VH * 0.70); px = 540; py = capy - base.size[1] / 2 - 75; rise = base.size[1] / 2 + 75
            if lt < 0.38: e = ease(lt / 0.38); dy = rise * (1 - e); al = e; sc = 0.85 + 0.15 * e
            elif lt > du - 0.25: e = ease((lt - (du - 0.25)) / 0.25); dy = -40 * e; al = 1 - e; sc = 1.0
            else: dy = 0; al = 1; sc = 1.0
            dy += 6 * math.sin(max(0, lt - 0.38) * 2 * math.pi / 1.6)
            im = base if sc == 1.0 else base.resize((max(1, int(base.size[0] * sc)), max(1, int(base.size[1] * sc))), Image.BILINEAR)
            if al < 1: im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v, al=al: int(v * al)))
            fr.alpha_composite(im, (int(px - im.size[0] / 2), int(py - im.size[1] / 2 + dy)))
        for a in ars:
            t0, du, tx, ty, ang = a[:5]; lt = tt - t0
            img, (tipx, tipy) = arrow_img(ang)
            e = ease(lt / 0.28); back = 70 * (1 - e) + 6 * math.sin(max(0, lt - 0.28) * 2 * math.pi / 0.7)
            al = min(1.0, lt / 0.15, max(0.0, (du - lt) / 0.2))
            dx, dy = math.cos(math.radians(ang)), -math.sin(math.radians(ang))
            ox, oy = tx - tipx - dx * (14 + back), ty - tipy - dy * (14 + back)
            im = img if al >= 1 else img.copy()
            if al < 1: im.putalpha(img.getchannel('A').point(lambda v, al=al: int(v * al)))
            fr.alpha_composite(im, (int(ox), int(oy)))
        for l in lds:
            t0, du, lx, ly = l[:4]; lt = tt - t0
            al = min(1.0, lt / 0.15, max(0.0, (du - lt) / 0.15))
            sp = Image.new('RGBA', (180, 180), (0, 0, 0, 0)); sd = ImageDraw.Draw(sp)
            sd.ellipse((10, 10, 170, 170), fill=(0, 0, 0, 150))
            for k in range(12):
                aa = 2 * math.pi * k / 12 - lt * 2 * math.pi * 1.1
                ph = (k / 12.0); bright = int(70 + 185 * ph)
                cx, cy = 90 + 58 * math.cos(aa), 90 + 58 * math.sin(aa); rr = 6 + 5 * ph
                sd.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=(255, 255, 255, bright))
            sp.alpha_composite(GEM_SMALL, (90 - GEM_SMALL.size[0] // 2, 90 - GEM_SMALL.size[1] // 2))
            if al < 1: sp.putalpha(sp.getchannel('A').point(lambda v, al=al: int(v * al)))
            fr.alpha_composite(sp, (int(lx - 90), int(ly - 90)))
        for tp, c in fls:
            x = (tt - (tp - 0.11)) / 0.11 if tt < tp else 1 - (tt - tp) / 0.16
            al = int(255 * 0.65 * max(0.0, min(1.0, x)))
            col = {'green': (90, 255, 60), 'red': (255, 30, 30), 'purple': (160, 50, 255)}[c]
            fr = Image.alpha_composite(fr, Image.new('RGBA', (VW, VH), col + (al,))) if al else fr
        pr.stdin.write(fr.tobytes())
    pr.stdin.close(); pr.wait()

n = len(SEGS); inputs = []
for s in srcs: inputs += ['-i', s]
k = len(srcs)
fc = ';'.join(fparts + aparts)
fc += ';' + ''.join(f'[v{i}][a{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=1[vc][ac]'
vlast = 'vc'
for j, br in enumerate(brolls):
    t0, du, bsrc, ss = br[:4]; cr = br[4] if len(br) > 4 else None
    inputs += ['-ss', str(ss), '-t', f'{du + 0.1:.3f}', '-i', bsrc]
    crf = f'crop={cr[2]}:{cr[3]}:{cr[0]}:{cr[1]},' if cr else ''
    fc += (f";[{k}:v]fps=30,{crf}split[bb{j}][bf{j}];[bb{j}]scale={VW}:{VH}:force_original_aspect_ratio=increase,crop={VW}:{VH},boxblur=24:2,eq=brightness=-0.12[bg{j}]"
           f";[bf{j}]scale={VW}:-2:flags=lanczos[fg{j}];[bg{j}][fg{j}]overlay=0:'{int(VH * 0.42)}-h/2'[bc{j}]"
           f";[bc{j}]setpts=PTS-STARTPTS+{t0:.3f}/TB[bt{j}];[{vlast}][bt{j}]overlay=0:0:eof_action=pass:enable='between(t,{t0:.3f},{t0 + du:.3f})'[vb{j}]")
    vlast = f'vb{j}'; k += 1
    segsfx_b = True
if popvid:
    inputs += ['-i', popvid]; fc += f";[{vlast}][{k}:v]overlay=0:0:format=auto[vp]"; vlast = 'vp'; k += 1
for j, (p, t0, du) in enumerate(ringin):
    inputs += ['-loop', '1', '-t', f'{TOTAL:.3f}', '-i', p]
    fc += f";[{vlast}][{k}:v]overlay=0:0:enable='between(t,{t0:.3f},{t0 + du:.3f})'[vr{j}]"; vlast = f'vr{j}'; k += 1
fc += f';color=c=black:s=1080x1920:r=30:d={TOTAL:.3f}[bg];[bg][{vlast}]overlay=0:{VY}:shortest=1,ass={OUT}.ass:fontsdir={TF}[vo]'
# audio: speech + ducked music + sfx
song, off, mvol = spec.get('MUSIC', ('Ogryzek - AURA (PHONK).mp3', 0.0, 0.22))
inputs += ['-ss', str(off), '-t', f'{TOTAL + 0.5:.3f}', '-i', SONGS + song]; mi = k; k += 1
fc += f';[ac]asplit=2[sp][sc];[{mi}:a]aresample=48000,aformat=channel_layouts=stereo,volume={mvol},afade=t=out:st={TOTAL - 0.8:.3f}:d=0.8[mu];[mu][sc]sidechaincompress=threshold=0.08:ratio=2.5:attack=20:release=300[md]'
sfx = [(c, 'swoosh-sound-effects.mp3', 0.35) for c in cuts] + [(b[0], 'swoosh-sound-effects (1).mp3', 0.3) for b in brolls] + [(p, 'pop_7e9Is8L.mp3', 0.45) for p in pops] + \
      [(s0, 'shock sfx.mp3', 0.30) for s0 in shocks] + [(r[1], 'shock sfx.mp3', 0.32) for r in ringin] + \
      [(a0, f, v) for (a0, f, v) in spec.get('SFX', [])] + segsfx + \
      [(pp[0] + 0.12, 'pop_7e9Is8L.mp3', 0.5) for pp in pops2 if not (len(pp) > 6 and pp[6] == 'slam')]
import numpy as _np
_pk = {}
def peak(f):
    if f not in _pk:
        a = _np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', SFX + f, '-ac', '1', '-ar', '8000', '-f', 'f32le', '-'], capture_output=True).stdout, _np.float32)
        _pk[f] = float(_np.argmax(_np.convolve(_np.abs(a), _np.ones(80) / 80, 'same')) / 8000) if len(a) else 0.0
    return _pk[f]
START_ALIGN = {'akward sfx.mp3', 'riser sfx.mp3', 'typing 2 sfx.mp3', 'sudden-suspense-sound-effect.mp3', 'loading-meme.mp3'}
sfx2 = []
for x in sfx:
    at, f, v = x[:3]; du = x[3] if len(x) > 3 else None; st = len(x) > 4 and x[4] == 'start'
    sfx2.append((at if (st or f in START_ALIGN) else at - peak(f), f, v, du))
sfx = sfx2
mix = ['[sp]', '[md]']
for j, (at, f, v, du) in enumerate(sfx):
    inputs += ['-i', SFX + f]
    ms = max(0, int(at * 1000))
    tr = f',atrim=0:{du},afade=t=out:st={max(0, du - 0.2)}:d=0.2' if du else ''
    fc += f';[{k}:a]aresample=48000,aformat=channel_layouts=stereo{tr},volume={v},adelay={ms}|{ms}[s{j}]'; mix.append(f'[s{j}]'); k += 1
fc += f";{''.join(mix)}amix=inputs={len(mix)}:normalize=0:duration=first[ao]"
cmd = ['ffmpeg', '-v', 'error', '-y'] + inputs + ['-filter_complex', fc, '-map', '[vo]', '-map', '[ao]', '-r', '30', '-t', f'{TOTAL:.3f}',
       '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-g', '30', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', OUT]
subprocess.run(cmd, check=True)
for _ in range(3):
    o = subprocess.run(['ffmpeg', '-i', OUT, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1])
    if abs(I + 14) < 0.3: break
    tmp = OUT + '.tmp.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', OUT, '-c:v', 'copy', '-af', f'volume={-14 - I:.2f}dB,alimiter=limit=0.95:level=false',
                    '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', tmp], check=True)
    os.replace(tmp, OUT)
print('%s %.2fs' % (OUT, TOTAL))
