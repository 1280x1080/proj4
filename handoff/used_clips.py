"""Writes USED_CLIPS.md: the words each campaign spec already used. Rerun after every batch."""
import os, re, json, glob
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); H = R + '/handoff'
o = ['# Clips already used (do NOT repeat these moments)', 'Made by `python3 handoff/used_clips.py` from the specs. Rerun after every batch.', '']
for d in ('dec20', 'dec21_nico', 'dec21_mix', 'dec22_mix', 'tfue', 'dec22_mix2', 'dec23_sydeon', 'dec23_clix', 'dec23_set2', 'dec23_set3', 'dec24_clix', 'dec24_set4', 'dec25_set5', 'dec26_set6', 'dec27_set7', 'dec28_set8', 'dec29_set9', 'dec30_set10', 'dec31_set11', 'dec32_coco', 'dec33_qj', 'dec34_set12', 'dec35_set13'):
    o.append(f'## {d}')
    for p in sorted(glob.glob(f'{R}/campaigns/{d}/specs/*.py')):
        s = open(p).read(); n = os.path.basename(p)[:-3]
        t = re.search(r'^TITLE = (\[.*?\]|.*?)(?:;|$)', s, re.M)
        if not t or 'SEGS' not in s: continue
        try: ti = ' '.join(eval(t[1]))
        except Exception: ti = t[1]
        ti = re.sub(r'\{[0-9a-f]+\}', '', re.sub(r'[%*^]', '', ti)).strip()
        w = re.search(r"WORDS = (?:[SD] \+ )?'([^']+)'", s); W = []
        if w:
            b = os.path.basename(w[1])
            for c in (f'{os.path.dirname(p)}/{b}', f'{H}/nico/clips/{b}', f'{H}/tr/{b}'):
                if os.path.exists(c): W = json.load(open(c)); W = W['words'] if isinstance(W, dict) else W; break
        seg = [(float(a), float(b)) for a, b in re.findall(r's0=(?:r\()?([\d.]+)\)?, *s1=(?:r\()?([\d.]+)', s)]
        said = ' / '.join(' '.join(x[2] for x in W if a - .05 <= x[0] < b) for a, b in seg) or ' '.join(x[2] for x in W if 'PIECES' in s)
        o.append(f'- **{n}**: {ti}' + (f'\n  - said: {said[:420]}' if said.strip(' /') else ''))
    for p in sorted(glob.glob(f'{R}/campaigns/{d}/specs/*/spec.json')):   # Streamer Half specs
        t = json.load(open(p)); W = json.load(open(os.path.dirname(p) + '/' + t['words'])); W = W['words'] if isinstance(W, dict) else W
        o.append(f"- **{os.path.basename(os.path.dirname(p))}** (Streamer Half): " + re.sub(r'\{[0-9a-f]+\}|[%*^]', '', ' '.join(t['title'])).strip() + '\n  - said: ' + ' '.join(x[2] for x in W)[:420])
    o.append('')
o.append('## BYB (byb/BYB90 and up)')
import subprocess   # names from git, not from disk: a light clone has no old mp4 files
_v = subprocess.run(['git', '-C', R, '-c', 'core.quotepath=off', 'ls-files', 'byb'], capture_output=True, text=True).stdout.split('\n')
for d in sorted(glob.glob(f'{R}/byb/BYB9*')) + sorted(glob.glob(f'{R}/byb/BYB1[0-9][0-9]')):
    b = os.path.basename(d); o.append(f'- {b}: ' + '; '.join(sorted(os.path.basename(f)[:-4] for f in _v if f.startswith(f'byb/{b}/') and f.endswith('.mp4') and f.count('/') == 2)))
open(f'{H}/USED_CLIPS.md', 'w').write('\n'.join(o) + '\n')
