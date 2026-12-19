import json
def load(n): return json.load(open(f'/dev/shm/bt/{n}.cap.json'))
def save(n, W):
    W.sort(key=lambda o: o['s'])
    for i, o in enumerate(W):
        nxt = W[i + 1]['s'] if i + 1 < len(W) else o['s'] + 0.6
        o['e'] = round(min(nxt, o['s'] + 0.9), 3)
    json.dump(W, open(f'/dev/shm/bt/{n}.cap.json', 'w'), indent=1)
def ren(W, old, new, k=1):
    c = 0
    for o in W:
        if o['w'] == old:
            c += 1
            if c == k: o['w'] = o['raw'] = new; return o
    raise KeyError(old)
W = load('worms'); ren(W, "they're", 'they'); ren(W, 'well', 'were'); save('worms', W)
W = load('gag'); ren(W, 'Sorry', 'Fake'); ren(W, 'Ooh', 'Oh'); save('gag', W)
W = [{'w': x.split('@')[0], 'raw': x.split('@')[0], 's': float(x.split('@')[1])} for x in "Wow@0.00 Oh@0.85 my@1.16 god@1.53 How@2.09 are@2.72 you@2.80 eating@2.88 that@3.12 I'm@3.57 not@3.65 I'm@4.20 struggling@4.48 My@5.0 bowels@5.16 are@5.4 about@5.55 to@5.75 evaporate@5.85 Oh@6.15 my@6.3 gosh@6.45 Oh@6.83 it's@7.34 really@7.6 hot@7.84 Oh@8.35 my@8.51 god@8.59 That@8.95 is@9.46 awful@9.89 That@10.73 is@10.85 awful@10.96 Yeah@11.88 it's@11.96 on@12.04 my@12.18 lips@12.33 and@12.60 they@12.71 are@12.79 burning@12.87 Oh@13.66 my@13.74 god@13.82 Someone@14.25 can@14.54 die@14.78 of@15.01 that@15.25".split()]; save('bowels', W)
W = load('reaper'); ren(W, 'to', 'a'); W = [o for o in W if o['s'] < 12.7]
for w, s in [('7am', 13.14), ('5k', 13.75), ('It', 14.24), ('might', 14.32), ('propel', 14.40), ('you', 14.97), ('faster', 15.25)]: W.append({'w': w, 'raw': w, 's': s})
save('reaper', W)
W = [o for o in load('garlic') if o['w'] != 'At']; save('garlic', W)
for n in ['worms', 'gag', 'bowels', 'reaper', 'garlic', 'bowl']:
    print(n, ' '.join('%s@%.2f' % (o['w'], o['s']) for o in load(n))[-260:])
