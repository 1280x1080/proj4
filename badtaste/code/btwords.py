"""Caption words for a Bad Taste clip: episode transcript words mapped into clip time, then snapped to the clip audio.
usage: btwords.py name ep:a-b ..."""
import sys, json, numpy as np
sys.path.insert(0, '/home/user/ref-texts/tools/captions')
from align_words import load, env_db, snap, HOLD_END, GAP_BLANK
name = sys.argv[1]; W = []; off = 0.0
for p in sys.argv[2:]:
    ep, r = p.split(':'); r = r.split('@')[0]; a, b = map(float, r.split('-'))
    for s in json.load(open(f'/dev/shm/bt/{ep}.words.json')):
        for ws, we, w in s['w']:
            if ws >= a - 0.05 and we <= b + 0.1:
                w = w.strip()
                if W and (w[:1] in ',-' ) and abs(W[-1][1] - (ws - a + off)) < 0.15:
                    W[-1] = (W[-1][0], we - a + off, W[-1][2] + w); continue
                W.append((max(0, ws - a + off), min(we, b) - a + off, w))
    off += round((b - a) * 30) / 30
x = load(f'/dev/shm/btpub/clips/{name}.mp4'); db = env_db(x); floor = np.percentile(db, 5)
out, pe, pt = [], None, None
for s, e, w in W:
    try: t = snap(db, s, pe, pt, floor)
    except ValueError: t = s
    out.append({'w': w.strip(' ,.?!'), 'raw': w, 's': max(0.0, t), 'end': max(e, t + 0.05)}); pe, pt = max(e, t + 0.05), t
for i, o in enumerate(out):
    nxt = out[i + 1]['s'] if i + 1 < len(out) else o['end'] + HOLD_END
    o['e'] = nxt if nxt - o['end'] < GAP_BLANK else o['end'] + HOLD_END
    o['s'] = round(o['s'], 3); o['e'] = round(o['e'], 3); del o['end']
json.dump(out, open(f'/dev/shm/bt/{name}.cap.json', 'w'), indent=1)
print(name, ' '.join('%s@%.2f' % (o['w'], o['s']) for o in out))
