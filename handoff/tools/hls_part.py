"""seg.py URLFILE T0 T1 OUT  -> download the HLS parts of a Twitch VOD that cover T0..T1 (fast, parallel curl), joined into OUT. prints the start time of the file"""
import sys, subprocess, os, re, tempfile
from concurrent.futures import ThreadPoolExecutor
u = open(sys.argv[1]).read().split('\n')[0].strip(); t0, t1, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]; base = u.rsplit('/', 1)[0] + '/'
m = subprocess.run(['curl', '-sL', u], capture_output=True, text=True).stdout.split('\n'); t = 0; init = None; S = []; d = 0
for l in m:
    if l.startswith('#EXT-X-MAP'): init = re.search(r'URI="([^"]+)"', l)[1]
    elif l.startswith('#EXTINF'): d = float(re.search(r'[\d.]+', l)[0])
    elif l and not l.startswith('#'):
        if t + d > t0 and t < t1: S.append((t, l))
        t += d
D = tempfile.mkdtemp(dir=os.path.dirname(os.path.abspath(out))); L = ([init] if init else []) + [s for _, s in S]
def g(i):
    for _ in range(4):
        if subprocess.run(['curl', '-sfL', '-m', '60', '-o', f'{D}/{i:05d}', base + L[i]]).returncode == 0: return
    print('FAILED', L[i])
with ThreadPoolExecutor(16) as e: list(e.map(g, range(len(L))))
raw = D + '/all'; 
with open(raw, 'wb') as f:
    for i in range(len(L)): f.write(open(f'{D}/{i:05d}', 'rb').read())
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-c', 'copy', out]); subprocess.run(['rm', '-rf', D]); open(out + '.t0', 'w').write(str(S[0][0])); print(out, 'starts at', S[0][0], 'segments', len(S), 'total', t)
