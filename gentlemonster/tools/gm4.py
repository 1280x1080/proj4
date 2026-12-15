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

events = []; t = 0.0; fparts = []; aparts = []; cuts = []; pops = []; rings = []; shocks = []; pops2 = []; segsfx = []; flashes = []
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
    if sg.get('flash') or i == 0:
        f += ",fade=in:st=0:d=0.18:color=white"
    h = sg.get('hold', 0)
    if h: f += f",tpad=stop_mode=clone:stop_duration={h}"
    f += f",setsar=1[v{i}]"
    fparts.append(f)
    aparts.append(f"[{si}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo" + (f",apad=pad_dur={sg.get('hold', 0)}" if sg.get('hold') else '') + f"[a{i}]")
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
    for (at, f2, v2) in sg.get('sfx', []):
        segsfx.append((t + at, f2, v2))
    for fl in sg.get('fl', []):
        flashes.append((t + fl[0], fl[1]))
        for sx in fl[2:]: segsfx.append((t + fl[0], sx[0], sx[1]))
    for r in sg.get('ring', []):
        rings.append((t + r[0], r[1], r[2], r[3], r[4]))
    t += d + sg.get('hold', 0)
TOTAL = t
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
COLS = ['&H00FFFFFF', '&H0000F0FF', '&H0050FF5A', '&H00FFE000']
ass = ['[Script Info]', 'ScriptType: v4.00+', 'PlayResX: 1080', 'PlayResY: 1920', 'WrapStyle: 0', '', '[V4+ Styles]',
       'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding',
       'Style: W,Luckiest Guy,108,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,2,0,1,8,5,5,40,40,0,1',
       'Style: A,Luckiest Guy,80,&H0050FF5A,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,2,0,1,6,4,5,40,40,0,1',
       'Style: T,Capcut Montserrat,88,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,5,0,8,30,30,50,1',
       '', '[Events]', 'Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
ass.append(f"Dialogue: 2,{ts(0)},{ts(TOTAL)},T,,0,0,0,,{{\\fad(0,0)}}{tcol(spec['TITLE'])}")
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
if pops2 or flashes:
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
    popvid = '/dev/shm/gm_pops.mov'
    NF = int(TOTAL * 30) + 2
    pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{VW}x{VH}', '-r', '30', '-i', '-',
                           '-c:v', 'qtrle', popvid], stdin=subprocess.PIPE)
    empty = bytes(VW * VH * 4)
    for fi in range(NF):
        tt = fi / 30; act = [pp for pp in pops2 if pp[0] <= tt < pp[0] + pp[1]]
        fls = [(tp, c) for tp, c in flashes if tp - 0.11 <= tt <= tp + 0.16]
        if not act and not fls: pr.stdin.write(empty); continue
        fr = Image.new('RGBA', (VW, VH), (0, 0, 0, 0))
        for pp in act:
            t0, du, png, size, px, py = pp[:6]; base = cache[png]; lt = tt - t0
            if len(pp) > 6 and pp[6] == 'slam':
                sc = 1.18 - 0.18 * ease(lt / 0.09); al = 1.0 if lt < du - 0.5 else max(0.0, (du - lt) / 0.5)
                im = base.resize((max(1, int(base.size[0] * sc)), max(1, int(base.size[1] * sc))), Image.BILINEAR)
                if al < 1: im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v, al=al: int(v * al)))
                fr.alpha_composite(im, (int(px - im.size[0] / 2), int(py - im.size[1] / 2))); continue
            if lt < 0.38: e = ease(lt / 0.38); dy = 110 * (1 - e); al = e; sc = 0.9 + 0.1 * e
            elif lt > du - 0.32: e = ease((lt - (du - 0.32)) / 0.32); dy = -80 * e; al = 1 - e; sc = 1.0
            else: dy = 0; al = 1; sc = 1.0
            dy += 9 * math.sin((lt) * 2 * math.pi / 1.6)
            im = base if sc == 1.0 else base.resize((max(1, int(base.size[0] * sc)), max(1, int(base.size[1] * sc))), Image.BILINEAR)
            if al < 1: im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v, al=al: int(v * al)))
            fr.alpha_composite(im, (int(px - im.size[0] / 2), int(py - im.size[1] / 2 + dy)))
        for tp, c in fls:
            x = (tt - (tp - 0.11)) / 0.11 if tt < tp else 1 - (tt - tp) / 0.16
            al = int(255 * 0.65 * max(0.0, min(1.0, x)))
            col = (90, 255, 60) if c == 'green' else (255, 30, 30)
            fr = Image.alpha_composite(fr, Image.new('RGBA', (VW, VH), col + (al,))) if al else fr
        pr.stdin.write(fr.tobytes())
    pr.stdin.close(); pr.wait()

n = len(SEGS); inputs = []
for s in srcs: inputs += ['-i', s]
k = len(srcs)
fc = ';'.join(fparts + aparts)
fc += ';' + ''.join(f'[v{i}][a{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=1[vc][ac]'
vlast = 'vc'
if popvid:
    inputs += ['-i', popvid]; fc += f";[{vlast}][{k}:v]overlay=0:0:format=auto[vp]"; vlast = 'vp'; k += 1
for j, (p, t0, du) in enumerate(ringin):
    inputs += ['-loop', '1', '-t', f'{TOTAL:.3f}', '-i', p]
    fc += f";[{vlast}][{k}:v]overlay=0:0:enable='between(t,{t0:.3f},{t0 + du:.3f})'[vr{j}]"; vlast = f'vr{j}'; k += 1
fc += f';color=c=black:s=1080x1920:r=30:d={TOTAL:.3f}[bg];[bg][{vlast}]overlay=0:{VY}:shortest=1,ass={OUT}.ass:fontsdir={TF}[vo]'
# audio: speech + ducked music + sfx
song, off, mvol = spec.get('MUSIC', ('Ogryzek - AURA (PHONK).mp3', 0.0, 0.22))
inputs += ['-ss', str(off), '-t', f'{TOTAL + 0.5:.3f}', '-i', SONGS + song]; mi = k; k += 1
fc += f';[ac]asplit=2[sp][sc];[{mi}:a]aresample=48000,aformat=channel_layouts=stereo,volume={mvol},afade=t=out:st={TOTAL - 0.8:.3f}:d=0.8[mu];[mu][sc]sidechaincompress=threshold=0.04:ratio=5:attack=15:release=350[md]'
sfx = [(c, 'swoosh-sound-effects.mp3', 0.35) for c in cuts] + [(p, 'pop_7e9Is8L.mp3', 0.45) for p in pops] + \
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
sfx = [(at if f in START_ALIGN else at - peak(f), f, v) for (at, f, v) in sfx]
mix = ['[sp]', '[md]']
for j, (at, f, v) in enumerate(sfx):
    inputs += ['-i', SFX + f]
    ms = max(0, int(at * 1000))
    fc += f';[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume={v},adelay={ms}|{ms}[s{j}]'; mix.append(f'[s{j}]'); k += 1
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
