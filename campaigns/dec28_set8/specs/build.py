"""python3 build.py c1.py -> /dev/shm/k/c1.mkv (keyed source, every piece at the same voice level) + words json"""
import sys, os, json, subprocess, numpy as np
from concurrent.futures import ThreadPoolExecutor
d = os.path.dirname(os.path.abspath(sys.argv[1])); sys.path.insert(0, d); ns = {'BUILD': True}; exec(open(sys.argv[1]).read(), ns); H = ns['HQ']; P = ns['PIECES']; T = ns['T']; n = os.path.basename(sys.argv[1])[:-3]; os.makedirs('/dev/shm/k/tmp', exist_ok=True); PAD = .6
def level(p):
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'quiet', '-ss', str(p[1]), '-i', H + p[0] + '.mkv', '-t', str(p[2] - p[1]), '-vn', '-af', 'highpass=120', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
    r = 20 * np.log10(np.sqrt((x[:len(x) // 1600 * 1600].reshape(-1, 1600) ** 2).mean(1)) + 1e-6); return float(np.percentile(r, 75))
def one(i):
    p = P[i]; L = round((p[2] - p[1] + 2 * PAD) * 30 + .499) / 30; g = min(16, max(-6, -17 - level(p))) + ns.get('GAIN', {}).get(i, 0); o = f'/dev/shm/k/tmp/{n}_{i}.mkv'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{p[1] - PAD:.4f}', '-i', H + p[0] + '.mkv', '-t', f'{L:.4f}', '-vf', f'fps=60,{ns.get("PRE", "")}eq=gamma={p[3]}:saturation=1.1:contrast=1.03,format=yuv420p', '-af', f'aresample=async=1:first_pts=0,{ns.get("AF", {}).get(i, "")}volume={g:.1f}dB,alimiter=limit=0.7:level=0,apad=whole_dur={L:.4f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', '-g', '30', '-keyint_min', '30', '-sc_threshold', '0', '-c:a', 'pcm_s16le', '-ar', '48000', '-ac', '2', '-t', f'{L:.4f}', o], check=True); return f'{i} {p[0]} {p[1]} gain {g:+.1f}'
with ThreadPoolExecutor(2) as e: print('\n'.join(e.map(one, [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else range(len(P)))))   # python3 build.py rg.py 1,4 = only pieces 1 and 4 again
open(f'/dev/shm/k/tmp/{n}.txt', 'w').write(''.join(f"file '{n}_{i}.mkv'\n" for i in range(len(P))))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'/dev/shm/k/tmp/{n}.txt', '-c', 'copy', f'/dev/shm/k/{n}.mkv'], check=True)
W = []   # the last caption of a piece goes away with the voice (guide in MEME BGSONGS: no caption while nobody talks)
for i, p in enumerate(P):
    for j, w in enumerate(p[5]): e = p[5][j + 1][0] if j + 1 < len(p[5]) else max(w[0] + .15, (p[6] if len(p) > 6 and p[6] else p[2] - .3) - .08); W.append([T(i, w[0]), T(i, min(e, w[0] + .6)), w[1]])
json.dump(dict(words=W), open(f'{d}/{n}.json', 'w')); print('dur', subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'/dev/shm/k/{n}.mkv'], text=True).strip(), 'edit', round(sum(p[2] - p[1] for p in P) / ns.get('SPD', 1.05), 2))
