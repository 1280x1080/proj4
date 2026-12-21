# mkmulti.py SRC WORDS NAME a0:a1 b0:b1 ... -> /dev/shm/k/NAME.mkv of the windows back to back + clips/NAME.json + clips/NAME_map.json
import sys, json, subprocess
src, wj, name = sys.argv[1], sys.argv[2], sys.argv[3]
win = [tuple(map(float, w.split(':'))) for w in sys.argv[4:]]
parts = []; mp = []; off = 0.0
for i, (a, b) in enumerate(win):
    p = f'/dev/shm/k/{name}_{i}.mkv'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-i', src, '-t', str(b - a), '-r', '30', '-c:v', 'libx264', '-preset', 'fast', '-crf', '12',
                    '-g', '30', '-keyint_min', '30', '-sc_threshold', '0', '-pix_fmt', 'yuv420p', '-c:a', 'pcm_s16le', '-ar', '48000', p], check=True)
    parts.append(p); mp.append([a, b, off]); off += b - a
open('/dev/shm/k/l.txt', 'w').write(''.join(f"file '{p}'\n" for p in parts))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', '/dev/shm/k/l.txt', '-c', 'copy', f'/dev/shm/k/{name}.mkv'], check=True)
for p in parts: subprocess.run(['rm', p])
ws = []
for s in json.load(open(wj)):
    for a, b, w in s['w']:
        for a0, b0, o in mp:
            if a0 <= a and b <= b0: ws.append([round(a - a0 + o, 3), round(b - a0 + o, 3), w])
json.dump({'words': ws}, open(f'clips/{name}.json', 'w')); json.dump(mp, open(f'clips/{name}_map.json', 'w'))
print('ok', name, off)
