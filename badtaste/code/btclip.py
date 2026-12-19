"""Build a 1:1 30fps clip from episode pieces, with per-shot face-centred crop.
usage: btclip.py name ep:a-b[@x] ep:a-b ...   (x = forced crop centre 0..1920)"""
import sys, subprocess, numpy as np, cv2, json
name = sys.argv[1]; pieces = []
for p in sys.argv[2:]:
    ep, r = p.split(':'); fx = None
    if '@' in r: r, fx = r.split('@'); fx = float(fx)
    a, b = map(float, r.split('-')); pieces.append((ep, a, b, fx))
fc = cv2.FaceDetectorYN.create('/dev/shm/models/face_detection_yunet_2023mar.onnx', '', (480, 270), 0.7)
def frames(ep, a, b, fps=6):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-ss', str(a), '-t', str(b - a), '-i', f'/dev/shm/bt/{ep}.mp4',
        '-vf', f'fps={fps},scale=480:270', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'])
    return np.frombuffer(raw, np.uint8).reshape(-1, 270, 480, 3)
sub = []  # (ep, a, b, cx)
for ep, a, b, fx in pieces:
    F = frames(ep, a, b)
    d = np.abs(np.diff(F.astype(np.int16), axis=0)).mean((1, 2, 3))
    cuts = [0] + [i + 1 for i, x in enumerate(d) if x > 25] + [len(F)]
    for i0, i1 in zip(cuts[:-1], cuts[1:]):
        if i1 <= i0: continue
        sa = a + i0 / 6; sb = min(b, a + i1 / 6) if i1 < len(F) else b
        if fx is not None: cx = fx
        else:
            xs = []
            for f in F[i0:i1:2]:
                _, R = fc.detect(np.ascontiguousarray(f))
                for r in (R if R is not None else []):
                    if r[2] > 18: xs.append((r[0] + r[2] / 2) * 4)
            if xs:
                xs = np.array(xs); lo, hi = np.percentile(xs, 10), np.percentile(xs, 90)
                cx = (lo + hi) / 2 if hi - lo < 900 else np.median(xs)
            else: cx = 960
        cx = float(np.clip(cx, 540, 1380))
        if sb - sa < 0.45 and sub and sub[-1][0] == ep and abs(sub[-1][2] - sa) < 1e-3: cx = sub[-1][3]
        if sub and sub[-1][0] == ep and abs(sub[-1][2] - sa) < 1e-3 and abs(sub[-1][3] - cx) < 1: sub[-1] = (ep, sub[-1][1], sb, cx)
        else: sub.append((ep, sa, sb, cx))
print(json.dumps([(e, round(a, 2), round(b, 2), int(c)) for e, a, b, c in sub]))
ins, fl = [], []
for i, (ep, a, b, cx) in enumerate(sub):
    ins += ['-ss', '%.3f' % a, '-t', '%.3f' % (b - a), '-i', f'/dev/shm/bt/{ep}.mp4']
    fl.append(f'[{i}:v]fps=30,crop=1080:1080:{int(cx-540)}:0,setsar=1,setpts=PTS-STARTPTS[v{i}];'
              f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.012,afade=t=out:st={b-a-0.012:.3f}:d=0.012,asetpts=PTS-STARTPTS[a{i}];')
n = len(sub)
fl.append(''.join(f'[v{i}][a{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=1[v][a]')
out = f'/dev/shm/btpub/clips/{name}.mp4'
subprocess.run(['ffmpeg', '-v', 'error', '-y'] + ins + ['-filter_complex', ''.join(fl), '-map', '[v]', '-map', '[a]',
    '-c:v', 'libx264', '-preset', 'fast', '-crf', '12', '-g', '30', '-keyint_min', '30', '-sc_threshold', '0', '-pix_fmt', 'yuv420p',
    '-c:a', 'aac', '-b:a', '192k', out], check=True)
print(out, subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out]).decode().strip())
