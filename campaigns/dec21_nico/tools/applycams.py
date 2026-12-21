import sys, json, re, os
for name in sys.argv[1:]:
    cr = json.load(open(f'{name}_crops.json')); ov = json.load(open(f'{name}_ov.json')) if os.path.exists(f'{name}_ov.json') else {}
    p = f'specs/{name}.py'; s = open(p).read(); lines = s.split('\n'); si = -1; out = []
    for ln in lines:
        if ln.strip().startswith('dict(s0=r('):
            si += 1
            cams = []
            for ci, c in enumerate(cr[si]):
                cx, cy, sz = ov.get(f'{si}.{ci}', (c['cx'], c['cy'], c['s']))
                cams.append(f"({c['t0']:.3f}, ({cx}, {cy}, {sz}), 0)")
            ln = re.sub(r"cams=\[.*\]\)", "cams=[" + ', '.join(cams) + "])", ln)
        out.append(ln)
    open(p, 'w').write('\n'.join(out)); print(name, si + 1, 'segs')
