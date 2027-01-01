#!/usr/bin/env python3
"""Comment form for a batch of videos (user 2027-01-01: "can you do that every time you send a batch").

  python3 handoff/review_form/build.py deliver/<batch> OUT_DIR "Name of the batch" [notes.json]
Reads the finished videos + CAPTIONS.md of the batch ("## 01 - on screen: <title>"), makes small preview videos + pictures + batch.json + index.html in OUT_DIR.
notes.json (optional) = {"01": "one line: what this video is / what changed"}.
Then publish OUT_DIR with publish_files (README.md here). The page stays private to the user. OUT_DIR is never committed."""
import sys, os, re, json, glob, shutil, subprocess
from concurrent.futures import ThreadPoolExecutor
src, out, name = sys.argv[1:4]; notes = json.load(open(sys.argv[4])) if len(sys.argv) > 4 else {}
os.makedirs(out, exist_ok=True); cap = open(f'{src}/CAPTIONS.md').read() if os.path.exists(f'{src}/CAPTIONS.md') else ''
titles = dict(re.findall(r'^## (\w+) - on screen: (.+)$', cap, re.M)); ident = re.sub(r'[^a-z0-9]+', '-', os.path.basename(src.rstrip('/')).lower()).strip('-')
def one(f):
    n, rest = re.match(r'(\d+\w?) - (.+)\.mp4$', os.path.basename(f)).groups(); v, j = f'{n}.mp4', f'{n}.jpg'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f, '-vf', 'scale=540:-2', '-c:v', 'libx264', '-preset', 'fast', '-crf', '28', '-g', '15', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '112k', '-movflags', '+faststart', f'{out}/{v}'], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '1.2', '-i', f, '-frames:v', '1', '-vf', 'scale=540:-2', '-q:v', '5', f'{out}/{j}'], check=True)
    return dict(n=n, title=(titles.get(n) or titles.get(re.sub(r'\D', '', n)) or rest).strip(), file=v, poster=j, note=notes.get(n, ''))
with ThreadPoolExecutor(2) as p: V = list(p.map(one, sorted(glob.glob(f'{src}/*.mp4'))))
json.dump(dict(id=ident, name=name, videos=V), open(f'{out}/batch.json', 'w'), ensure_ascii=False, indent=1); shutil.copy(os.path.dirname(os.path.abspath(__file__)) + '/index.html', out)
print(ident, len(V), 'videos', round(sum(os.path.getsize(f) for f in glob.glob(out + '/*')) / 1e6, 1), 'MB (limit 64)')
