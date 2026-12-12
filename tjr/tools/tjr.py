# TJR renderer: 1080x1920 black canvas, 1:1 video at y420-1500, part1 -> drop -> part2 with
# normal->slowed clips and small-square inset transitions timed to the song's laser zaps.
import sys, os, subprocess, numpy as np, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter
T = '/tmp/claude-0/s/873993270388/scratchpad/tjr'
FPS = 30; W, H = 1080, 1920; VY = 420; SQ = 1080
spec = {}; exec(open(sys.argv[1]).read(), spec)
out = sys.argv[2]; mode = sys.argv[3] if len(sys.argv) > 3 else 'full'
DUR = spec['DUR']; DROP = spec['DROP']

def grab(src, t0, nframes, speed, crop, grade):
    """return list of 1080x1080 RGB arrays: nframes output frames starting at source t0 played at speed"""
    path = (T + '/p1s/' if src.startswith('a') else T + '/p2s/') + src + '.mp4'
    srcdur = nframes / FPS * speed + 0.2
    cx, cy, cs = crop  # crop center x,y fraction and size fraction of min(w,h)
    vf = ("fps=%d,setpts=PTS/%.4f," % (FPS, 1.0)) if False else ""
    vf = ("crop='min(iw,ih)*%.3f':'min(iw,ih)*%.3f':'(iw-min(iw,ih)*%.3f)*%.3f':'(ih-min(iw,ih)*%.3f)*%.3f',"
          "scale=1080:1080:flags=lanczos,setpts=PTS*%.4f,fps=%d" % (cs, cs, cs, cx, cs, cy, 1.0 / speed, FPS))
    if speed < 1:  # slowed: real in-between frames + motion blur instead of duplicated frames
        vf = vf.rsplit(',fps=', 1)[0] + (",minterpolate=fps=%d:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,"
              "tmix=frames=3:weights='1 2 1'" % (FPS * 2)) + ",fps=%d" % FPS
    if grade == 'warm':
        vf += ",eq=contrast=1.10:saturation=1.12:gamma=0.97,colorbalance=rs=0.04:gs=0.01:bs=-0.05:rm=0.03:bm=-0.03"
    elif grade == 'bw':
        vf += ",hue=s=0,eq=contrast=1.15:gamma=0.95"
    elif grade == 'p1':
        vf += ",eq=contrast=1.04:saturation=1.05"
    p = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '%.3f' % t0, '-i', path, '-t', '%.3f' % srcdur, '-an', '-vf', vf,
                        '-frames:v', str(nframes), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True)
    a = np.frombuffer(p.stdout, np.uint8).reshape(-1, SQ, SQ, 3)
    fr = [a[i] for i in range(len(a))]
    while len(fr) < nframes: fr.append(fr[-1])
    return fr

# ---- build the square-video timeline ----
# CLIPS: list of dict(start=video time the clip appears, src, t0, crop, parts=[(dur_out, speed, grade), ...], inset=bool)
clips = spec['CLIPS']
N = int(round(DUR * FPS))
frames = [None] * N
inset_frames = {}  # frame index -> (array, x, y, size)
for ci, c in enumerate(clips):
    s = int(round(c['start'] * FPS))
    e = int(round(clips[ci + 1]['start'] * FPS)) if ci + 1 < len(clips) else N
    full_at = s + (int(round(spec.get('INSET_HOLD', 0.33) * FPS)) if c.get('inset') else 0)
    seq = []; t = c['t0']
    for (d, sp, g) in c['parts']:
        n = int(round(d * FPS)) if d else None
        if n is None: n = (e - s) - len(seq)
        if n <= 0: continue
        seq += grab(c['src'], t, n, sp, c.get('crop', (0.5, 0.5, 1.0)), g)
        t += n / FPS * sp
    while len(seq) < e - s: seq.append(seq[-1])
    for i in range(s, e):
        f = seq[i - s]
        if i < full_at:
            # small square inset over the previous clip's frames, sliding in from right of center
            k = i - s; slide = min(1.0, (k + 1) / 3.0); ease = 1 - (1 - slide) ** 3
            size = int(SQ * spec.get('INSET_SIZE', 0.54))
            x = int((SQ - size) / 2 + (1 - ease) * SQ * 0.30); y = int((SQ - size) / 2)
            inset_frames[i] = (f, x, y, size)
            # background continues previous clip
            frames[i] = None
        else:
            frames[i] = f
    # fill background for inset frames with the previous clip continuing
    if c.get('inset') and ci > 0:
        pc = clips[ci - 1]
        tpr = pc['t0'] + sum((d or 0) * sp for d, sp, g in pc['parts'][:-1])
        lastsp = pc['parts'][-1][1]; lastg = pc['parts'][-1][2]
        # time into prev clip's last part at frame s
        used = sum(int(round(d * FPS)) for d, sp, g in pc['parts'][:-1] if d)
        ps = int(round(pc['start'] * FPS))
        cont_t = tpr + (s - ps - used) / FPS * lastsp
        bg = grab(pc['src'], cont_t, full_at - s, lastsp, pc.get('crop', (0.5, 0.5, 1.0)), lastg)
        for j, i in enumerate(range(s, full_at)): frames[i] = bg[j]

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
