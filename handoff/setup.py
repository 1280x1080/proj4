#!/usr/bin/env python3
"""New session setup. Usage: python3 handoff/setup.py [private_pack.zip] [sfx_private.zip] [--no-download]
Rebuilds the scratch folder the renderers and specs expect (path is hardcoded in camp.py / byb.py / every spec),
unpacks the private pack (links, fonts, small assets) and downloads res/ from the user's Drive folder."""
import os, re, sys, shutil, subprocess, zipfile
from concurrent.futures import ThreadPoolExecutor
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(H)
S = os.environ.get('HROOT', '/tmp/claude-0/s/873993270388/scratchpad')
args = [a for a in sys.argv[1:] if not a.startswith('--')]
for d in ('bin', 'nico/clips', 'nico/mr', 'nico/specs', 'tr', 'res', 'fw', 'campaigns'): os.makedirs(f'{S}/{d}', exist_ok=True)
os.makedirs('/dev/shm/k', exist_ok=True); os.makedirs('/dev/shm/ns', exist_ok=True)
cp = lambda a, b: shutil.copytree(a, b, dirs_exist_ok=True) if os.path.isdir(a) else shutil.copy2(a, b)
cp(f'{H}/bin', f'{S}/bin'); cp(f'{H}/scripts', S); cp(f'{H}/nico', f'{S}/nico'); cp(f'{H}/tr', f'{S}/tr')
cp(f'{R}/campaigns/dec20/camp.py', f'{S}/bin/camp.py'); cp(f'{R}/byb/tools/byb.py', f'{S}/bin/byb.py')
cp(f'{R}/campaigns/dec21_nico/wm.png', f'{S}/nico/wm.png')
for a in args:
    z = zipfile.ZipFile(a); root = os.path.realpath(S)
    for n in z.namelist():
        if n.startswith('res/') or n == 'LINKS.md':
            assert os.path.realpath(f'{S}/{n}').startswith(root); z.extract(n, S)
        elif n.startswith('ref-texts/'): z.extract(n, f'{S}/private_pack')
        elif n.startswith('missing-sfx/') and '..' not in n and not n.endswith('/'):   # sfx_private.zip: clips of sounds we don't have yet (not in git: public repo)
            z.extract(n, f'{R}/.claude/skills/sfx-mastery/references')
print('files in place:', S)
if '--no-download' in sys.argv: sys.exit()
TOP = '1RaG8_bxkILaASbDVF-XFgfRJdxJQIYbC'   # whop ai v2 (shared folder)
out = subprocess.run([sys.executable, f'{S}/bin/lsdrive.py', TOP, '5'], capture_output=True, text=True).stdout
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
ids = {}
for l in out.split('\n'):
    m = re.match(r' *F (\S+) (.*)', l)
    if m: ids.setdefault(norm(m[2]), m[1])
jobs = []; miss = []
for rel in open(f'{H}/res_manifest.txt').read().split('\n'):
    if not rel or os.path.exists(f'{S}/res/{rel}'): continue
    i = ids.get(norm(os.path.basename(rel)))
    (jobs.append((i, rel)) if i else miss.append(rel))
def dl(j):
    p = f'{S}/res/{j[1]}'; os.makedirs(os.path.dirname(p), exist_ok=True)
    return subprocess.run(['bash', f'{S}/bin/gdl.sh', j[0], p], capture_output=True, text=True).stdout.strip()
print(len(jobs), 'to download')
with ThreadPoolExecutor(6) as ex: bad = [r for r in ex.map(dl, jobs) if not r.startswith('ok')]
print('failed:', bad or 'none'); print('not in the Drive folder (see LINKS.md / private pack):', miss or 'none')
