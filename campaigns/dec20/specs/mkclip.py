# usage: mkclip.py SRC WORDSJSON T0 T1 NAME [scale]  -> /dev/shm/k/NAME.mp4 (30fps, key every 1s) + clips/NAME.json (byb words fmt, times relative)
import sys, json, subprocess, os
src, wj, t0, t1, name = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
vf = sys.argv[6] if len(sys.argv) > 6 else 'null'
os.makedirs('clips', exist_ok=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t0), '-i', src, '-t', str(t1 - t0), '-vf', vf, '-r', '30',
                '-c:v', 'libx264', '-preset', 'fast', '-crf', '12', '-g', '30', '-keyint_min', '30', '-sc_threshold', '0', '-pix_fmt', 'yuv420p',
                '-c:a', 'pcm_s16le', '-ar', '48000', f'/dev/shm/k/{name}.mkv'], check=True)
ws = []
if wj != '-':
    for s in json.load(open(wj)):
        for a, b, w in s['w']:
            if t0 <= a and b <= t1: ws.append([round(a - t0, 3), round(b - t0, 3), w])
json.dump({'words': ws}, open(f'clips/{name}.json', 'w'))
print('ok', name, len(ws))
