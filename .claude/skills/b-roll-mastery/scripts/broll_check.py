#!/usr/bin/env python3
"""Checks the b-roll plan of a style spec before the render.   python3 broll_check.py SPEC.json... (several = one set: also no picture twice in the set)
clip: file, in, out, words [[start, end, word]], broll [{at, to, file, in, word, job, crop...}]   ERROR = fix it, note = think about it"""
import json, sys, os
JOBS = {'show the word', 'flashback', 'answer before the answer', 'irony', 'show what is meant', 'count it out', 'who is watching', 'other faces', 'teaser', 'result', 'hide the jump'}
used, bad = [], 0
for path in sys.argv[1:]:
    p = json.load(open(path)); sp = p.get('speed', 1.05); t0 = 0; rows = []; E = []; N = []; end = sum((c['out'] - c['in']) / sp for c in p['clips'])
    for ci, c in enumerate(p['clips']):
        last = None
        for b in sorted(c.get('broll', []), key=lambda b: b['at']):
            s, e = t0 + (b['at'] - c['in']) / sp, t0 + (b['to'] - c['in']) / sp; tag = f'{s:.2f} "{b.get("word", "")}"'; L = e - s; W = c.get('words', [])
            if b['at'] < c['in'] - .02 or b['to'] > c['out'] + .02: E.append(f'{tag}: outside its clip')
            if b.get('job') not in JOBS: E.append(f'{tag}: no job. One of: {", ".join(sorted(JOBS))}')
            if L < .4: E.append(f'{tag}: only {L:.2f} s, nobody sees it')
            if L > 1.9: E.append(f'{tag}: one picture for {L:.1f} s, split it into 2')
            elif L > 1.5: N.append(f'{tag}: {L:.1f} s, fine only if something moves the whole time')
            if W and not b.get('free'):
                d = min((b['at'] - w[0] for w in W), key=abs); chain = last is not None and abs(last - b['at']) < .05
                if abs(d) > .2 and not chain: E.append(f'{tag}: starts {d:+.2f} s away from the nearest word ("free": true if nobody talks there)')
            if last is not None and b['at'] < last - .02: E.append(f'{tag}: runs into the b-roll before it')
            for f, a, z, w in used:
                if f == b['file'] and b['in'] < z - .1 and b['in'] + L * sp > a + .1: E.append(f'{tag}: same picture as {w}')
            if b['file'] == c['file'] and abs(b['in'] - b['at']) < 1.5: N.append(f'{tag}: nearly the same second as the voice, that is not b-roll')
            used.append((b['file'], b['in'], b['in'] + L * sp, f'{os.path.basename(path)} {tag}')); rows.append((s, e, b)); last = b['to']
        t0 += (c['out'] - c['in']) / sp
    share = sum(e - s for s, e, _ in rows) / end * 100; print(f'== {path}: {end:.1f} s, {len(rows)} b-roll pictures, {share:.0f} % of the time')
    for s, e, b in rows: print(f'  {s:5.2f} to {e:5.2f}  {b.get("job", "?"):26s} "{b.get("word", "")}"  <- {os.path.basename(b["file"])} @ {b["in"]}')
    if rows and rows[0][0] < .4: N.append('b-roll before 0.4 s: the viewer has not seen who talks')
    if rows and rows[0][0] > 3: N.append(f'first b-roll at {rows[0][0]:.1f} s, the user starts before 3 s')
    if share > 72: N.append(f'{share:.0f} % b-roll: does the viewer still know who talks?')
    for x in E: print('  ERROR', x)
    for x in N: print('  note ', x)
    bad += len(E)
sys.exit(bad > 0)
