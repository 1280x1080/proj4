# TJR renderer: 1080x1920 black canvas, 1:1 video at y420-1500, part1 -> drop -> part2 with
# normal->slowed clips and small-square inset transitions timed to the song's laser zaps.
import sys, os, subprocess, numpy as np, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter
T = '/tmp/claude-0/s/873993270388/scratchpad/tjr'
FPS = 30; W, H = 1080, 1920; VY = 420; SQ = 1080
spec = {}; exec(open(sys.argv[1]).read(), spec)
out = sys.argv[2]; mode = sys.argv[3] if len(sys.argv) > 3 else 'full'
DUR = spec['DUR']; DROP = spec['DROP']

_fps = {}
def srcfps(path):
    if path not in _fps:
        r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=r_frame_rate',
                            '-of', 'csv=p=0', path], capture_output=True, text=True).stdout.strip().split('/')
        _fps[path] = float(r[0]) / float(r[1])
    return _fps[path]

_cache = {}; _record = []
def grab(src, t0, nframes, speed, crop, grade):
    key = (src, round(t0, 3), nframes, speed, tuple(crop), grade)
    if key in _cache: return _cache[key]
    if RECORD: _record.append(key); return [None] * nframes
    return _grab(*key)

def _grab(src, t0, nframes, speed, crop, grade):
    """nframes output frames (1080x1080 RGB) starting at source t0 played at speed.
    Slowed parts and non-30fps sources get real in-between frames (no duplicated frames = no judder);
    slowed parts also get motion blur. 0.3 s pre-roll so the interpolator never starts cold."""
    path = (T + '/p1s/' if src.startswith('a') else T + '/p2s/') + src + '.mp4'
    pre = min(0.3, t0)
    cx, cy, cs = crop
    vf = ("crop='min(iw,ih)*%.3f':'min(iw,ih)*%.3f':'(iw-min(iw,ih)*%.3f)*%.3f':'(ih-min(iw,ih)*%.3f)*%.3f',"
          "scale=1080:1080:flags=lanczos,setpts=PTS*%.4f" % (cs, cs, cs, cx, cs, cy, 1.0 / speed))
    if speed < 1:
        vf += (",minterpolate=fps=%d:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,tmix=frames=3:weights='1 2 1',fps=%d" % (FPS * 2, FPS))
    elif abs(srcfps(path) - FPS) > 0.1:
        vf += ",minterpolate=fps=%d:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1" % FPS
    else:
        vf += ",fps=%d" % FPS
    if grade == 'warm':
        vf += ",eq=contrast=1.06:saturation=1.15"
    elif grade == 'bw':
        vf += ",hue=s=0,eq=contrast=1.15:gamma=0.95"
    elif grade == 'p1':
        vf += ",eq=contrast=1.04:saturation=1.05"
    skip = int(round(pre / speed * FPS))
    srcdur = pre + nframes / FPS * speed + 1.0
    p = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '%.3f' % (t0 - pre), '-t', '%.3f' % srcdur, '-i', path, '-an', '-vf', vf,
                        '-frames:v', str(nframes + skip), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True)
    a = np.frombuffer(p.stdout, np.uint8).reshape(-1, SQ, SQ, 3)
    fr = [a[i] for i in range(skip, len(a))]
    if len(fr) < nframes: print('WARN short grab', src, t0, len(fr), nframes, file=sys.stderr)
    while len(fr) < nframes: fr.append(fr[-1])
    return fr

# ---- build the square-video timeline ----
# pass 1 records every clip grab, the grabs (single-threaded motion interpolation) then run 4 at a time, pass 2 assembles
clips = spec['CLIPS']
N = int(round(DUR * FPS))
HOLD = int(round(spec.get('INSET_HOLD', 0.33) * FPS))
def build():
    global frames, inset_frames
    # ---- build the square-video timeline ----
    clips = spec['CLIPS']
    N = int(round(DUR * FPS))
    HOLD = int(round(spec.get('INSET_HOLD', 0.33) * FPS))
    frames = [None] * N
    inset_frames = {}
    for ci, c in enumerate(clips):
        s = int(round(c['start'] * FPS))
        e = int(round(clips[ci + 1]['start'] * FPS)) if ci + 1 < len(clips) else N
        SELFSQ = spec.get('SQUARE_MODE') == 'self'  # the square IS this clip shrunk on black, then it snaps to full on the next laser zap
        GROW = 4  # frames the small square takes to expand to the full 1:1 frame (starts on the next laser zap)
        nx = clips[ci + 1] if ci + 1 < len(clips) else None
        ext = ((int(round((nx['full'] - nx['start']) * FPS)) + (GROW if SELFSQ else 0)) if 'full' in nx else HOLD) if (nx and nx.get('inset')) else 0  # keeps playing under the next square
        grow_at = s + ((int(round((c['full'] - c['start']) * FPS)) if 'full' in c else HOLD) if c.get('inset') else 0)
        full_at = grow_at + (GROW if (SELFSQ and c.get('inset')) else 0)
        seq = []; t = c['t0']; parts = c['parts']
        for pi, (d, sp, g) in enumerate(parts):
            n = int(round(d * FPS)) if d else (e - s) - len(seq)
            if pi == len(parts) - 1: n += ext
            if n <= 0: continue
            seq += grab(c['src'], t, n, sp, c.get('crop', (0.5, 0.5, 1.0)), g)
            t += n / FPS * sp
        c['_seq'] = seq; c['_s'] = s
        for i in range(s, min(e + ext, N)):
            f = seq[i - s]
            if i >= e:  # under the next clip's inset
                frames[i] = f; continue
            if i < full_at:
                k = i - s; slide = 1.0 if SELFSQ else min(1.0, (k + 1) / 3.0); ease = 1 - (1 - slide) ** 3
                size = int(SQ * spec.get('INSET_SIZE', 0.54))
                if SELFSQ and i >= grow_at:  # expand the square to full, ease-out
                    g = (i - grow_at + 1) / (GROW + 1); g = 1 - (1 - g) ** 3
                    size = int(size + (SQ - size) * g)
                x = int((SQ - size) / 2 + (1 - ease) * SQ * 0.30); y = int((SQ - size) / 2)
                inset_frames[i] = (f, x, y, size)
            else:
                frames[i] = f

BLACK = np.zeros((SQ, SQ, 3), np.uint8)
RECORD = True; build()
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(int(os.environ.get('TJR_JOBS', '4'))) as ex:
    for k, r in zip(_record, ex.map(lambda k: _grab(*k), _record)): _cache[k] = r
RECORD = False; build()

# black flashing = the Speed Edits CC1 "Rectangle 5" flicker (black layer, flicker2 freq 4.37 Hz, mag 0.75):
# low-opacity black dips spammed over the whole video so it glows / glitters. ~0.24 peak before the drop, ~0.40 after.
def se_flicker(t, freq=4.37, mag=0.75, seed=0.0):
    w = 2 * np.pi * freq * t + seed * 3.17
    raw = 0.58 * np.sin(w) + 0.27 * np.sin(w * 1.63 + 1.1 + seed) + 0.15 * np.cos(w * 2.41 + 2.3)
    norm = min(1.0, max(0.0, 0.5 - 0.5 * raw))
    return min(1.0, max(0.0, norm ** 1.75 * mag))
def black_k(i):
    t = i / FPS
    peak = spec.get('BF_PRE', 0.24) if t < DROP else spec.get('BF_POST', 0.40)
    k = min(0.62, se_flicker(t) * peak / 0.75)
    j = i - int(round(DROP * FPS))
    if 0 <= j < 4: k = max(k, 1.0 - j / 4)  # main black flash on the drop
    return k

# ---- fonts / text ----
F = T + '/fonts/'
def font(name, size): return ImageFont.truetype(F + name, size)
def text_layer(items):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for it in items:
        fnt = font(it['font'], it['size']); y = it['y']
        segs = it['segs']  # list of (text, color)
        total = sum(d.textlength(t, font=fnt) for t, c in segs) + it.get('track', 0) * 0
        x = (W - total) / 2
        for t, col in segs:
            if it.get('shadow'): d.text((x + 2, y + 3), t, font=fnt, fill=(0, 0, 0, 160))
            d.text((x, y), t, font=fnt, fill=col); x += d.textlength(t, font=fnt)
    return im
pre_txt = text_layer(spec['TEXT_PRE']); post_txt = text_layer(spec['TEXT_POST'])

def glitch(a, amt):
    b = a.copy(); b[:, :, 0] = np.roll(a[:, :, 0], amt, 1); b[:, :, 2] = np.roll(a[:, :, 2], -amt, 1); return b

stills = [float(x) for x in spec.get('STILLS', [])]
pipe = None
if mode == 'full':
    tmp = out + '.v.mp4'
    pipe = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS),
                             '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
want = set(int(round(s * FPS)) for s in stills) if mode == 'still' else None
for i in range(N):
    if want is not None and i not in want: continue
    t = i / FPS
    sq = frames[i].astype(np.float32)
    if i in inset_frames:
        f, x, y, size = inset_frames[i]
        small = np.asarray(Image.fromarray(f).resize((size, size), Image.BILINEAR)).astype(np.float32)
        sq = sq.copy(); sq[y:y + size, x:x + size] = small
    fl = spec.get('GREEN_FLASH')
    if fl and t < fl:
        k = 1 - t / fl; sq = sq * (1 - 0.75 * k) + np.array([40, 255, 60], np.float32) * 0.75 * k
    wf = spec.get('WHITE_FADE')
    if wf and wf[0] <= t < DROP:
        k = (t - wf[0]) / (DROP - wf[0]); sq = sq * (1 - k) + 255 * k
    bk = black_k(i)
    if bk: sq = sq * (1 - bk)
    sq = np.clip(sq, 0, 255).astype(np.uint8)
    if spec.get('GLITCH') and DROP <= t < DROP + 2.0 / FPS:
        sq = glitch(sq, 18 if t < DROP + 1.0 / FPS else 9)
    can = Image.new('RGB', (W, H), (0, 0, 0)); can.paste(Image.fromarray(sq), (0, VY))
    can.paste(pre_txt if t < DROP else post_txt, (0, 0), pre_txt if t < DROP else post_txt)
    if mode == 'still':
        can.save(out + '.still_%.2f.jpg' % t, quality=88)
    else:
        pipe.stdin.write(can.tobytes())
if pipe:
    pipe.stdin.close(); pipe.wait()
    # audio: song slice + mogged bp sfx (peak at 0.14 s) on the drop
    A = T + '/res/'
    fc = ("[0:a]atrim=0:%.3f,asetpts=PTS-STARTPTS,afade=t=out:st=%.3f:d=0.35[s];"
          "[1:a]adelay=%d|%d,volume=%.2f[m];[s][m]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11[a]"
          % (DUR, DUR - 0.35, int((DROP - 0.12) * 1000), int((DROP - 0.12) * 1000), spec.get('MOG_VOL', 2.4)))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '%.3f' % spec['SONG_START'], '-i', A + 'legacy_slowed.mp3', '-i', A + 'mogged.mp3',
                    '-i', tmp, '-filter_complex', fc, '-map', '2:v', '-map', '[a]', '-c:v', 'libx264', '-preset', 'fast', '-crf', '17',
                    '-r', '30', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', out], check=True)
    os.remove(tmp)
