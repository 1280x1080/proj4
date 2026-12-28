"""Choose the moment: reject, score, then compare the best five in pairs. The pair winner beats the score.

  python3 pick.py new candidates.json           empty form with 10 candidates
  python3 pick.py table candidates.json         rejects, scores, order, what is missing
  python3 pick.py duels candidates.json         writes the pairs of the top 5 into the file, both orders
  python3 pick.py result candidates.json        winner, flips (= ties), and if the pairs beat the score

Points 0 / 1 / 2. The weights come from counting 46 hits against 34 flops (references/evidence.md)."""
import itertools, json, sys

KEYS = {   # key: (weight, question)
    'turn':     (2, 'does it go clearly different than somebody expected or wanted? (hits 76 %, flops 50 %)'),
    'person':   (2, 'does a second person react, answer or fight back? (65 % / 38 %)'),
    'judge':    (2, 'can viewers take a side, check it or compare it with their own life? (41 % / 18 %)'),
    'stranger': (2, 'does somebody who knows nobody here get it, with at most one line of help? (61 % / 38 %)'),
    'payoff':   (2, 'is there one clear end you can point at with a second? (87 % / 56 %)'),
    'stake':    (1, 'can somebody win, lose or get into trouble? (46 % / 32 %)'),
    'line':     (1, 'is there a line or picture people will repeat? (80 % / 47 %)'),
    'face':     (1, 'is a face seen when it lands?'),
    'start':    (1, 'can the video open on something strange, tense or clear on mute? (blind test: helps in 6 of 10 pairs)'),
    'secret':   (1, 'does the viewer know something a person on screen does not? (13 % / 3 %)'),
    'fresh':    (1, 'not posted by other clippers yet, or we tell it in a new way?'),
}
REJECT = ['loud but empty', 'needs a long explanation', 'only fun for fans', 'already posted everywhere', 'cruel to a real person', 'list or montage without a climb', 'breaks a campaign rule', 'already used by us', 'would twist what they meant']
MAX = 2 * sum(w for w, _ in KEYS.values())


def total(c): return sum(KEYS[k][0] * float(c.get('score', {}).get(k) or 0) for k in KEYS)


def load(p):
    d = json.load(open(p, encoding='utf8')); ids = [c['id'] for c in d['candidates']]
    if len(set(ids)) != len(ids): sys.exit('two candidates have the same id')
    return d


def table(d):
    C = d['candidates']; ok = sorted([c for c in C if not c.get('reject')], key=lambda c: -total(c)); no = [c for c in C if c.get('reject')]; W = []
    if len(C) < 10 and not d.get('short_footage'): W.append(f'only {len(C)} candidates. Find at least 10, or set "short_footage": "why" when the footage has no more')
    for c in C:
        if not c.get('retell') or (' then ' not in c['retell'].lower() and ' but ' not in c['retell'].lower()): W.append(f'{c["id"]}: retell sentence is missing or nothing happens in it')
        m = [k for k in KEYS if k not in c.get('score', {})]
        if m and not c.get('reject'): W.append(f'{c["id"]}: no points for {", ".join(m)}')
        if c.get('reject') and c['reject'] not in REJECT: W.append(f'{c["id"]}: unknown reject reason "{c["reject"]}". Use one of: ' + ', '.join(REJECT))
        if not c.get('reject') and c.get('score', {}).get('payoff') == 0: W.append(f'{c["id"]}: no payoff. Reject it')
    print(f'{"id":5s}{"points":>8s}  {"source and time":32s} retell')
    for c in ok: print(f'{c["id"]:5s}{total(c):5.0f}/{MAX}  {str(c.get("src", ""))[:18]:18s} {str(c.get("t", ""))[:13]:13s} {c.get("retell", "")[:110]}')
    for c in no: print(f'{c["id"]:5s}   out    {str(c.get("src", ""))[:18]:18s} {str(c.get("t", ""))[:13]:13s} {c["reject"]}: {c.get("retell", "")[:80]}')
    [print('!', w) for w in W]; return ok, W


def duels(d):
    ok, _ = table(d); top = ok[:5]; D = d.setdefault('duels', []); have = {frozenset((q['a'], q['b'])) for q in D}; n = 0
    for a, b in itertools.combinations(top, 2):
        if frozenset((a['id'], b['id'])) in have: continue
        D.append(dict(a=a['id'], b=b['id'], first_read_a='', first_read_b='', why='')); n += 1
    print(f'\n{n} new pairs. For each pair answer twice and write the winning id:\n  first_read_a = you read A first, then B. Which one would you send to ONE certain friend?\n  first_read_b = you read B first, then A. Same question.\n  The better ENDING decides when you are unsure. "why" = to whom, with which words.')


def result(d):
    ok, _ = table(d); by = {c['id']: c for c in ok}; pts = {c['id']: 0.0 for c in ok[:5]}; flips = []; miss = 0
    for q in d.get('duels', []):
        x, y = q.get('first_read_a'), q.get('first_read_b')
        if not x or not y: miss += 1; continue
        if q['a'] not in pts or q['b'] not in pts: continue
        if x != y: flips.append(f'{q["a"]}/{q["b"]}'); pts[q['a']] += .5; pts[q['b']] += .5
        else: pts[x] += 1
    if miss or not d.get('duels'): sys.exit(f'{miss or "all"} pairs are not answered yet (pick.py duels, then fill them in)')
    R = sorted(pts, key=lambda k: (-pts[k], -float(by[k].get('ending', 0) or 0), -total(by[k]))); print('\npairs won: ' + ', '.join(f'{k} {pts[k]:g}' for k in R))
    if flips: print('answer changed with the order (= tie): ' + ', '.join(flips))
    if len(R) > 1 and pts[R[0]] == pts[R[1]]: print(f'{R[0]} and {R[1]} won the same number of pairs: {R[0]} is in front because of the better "ending" (0 to 10) or more points')
    print(f'\nWINNER {R[0]}: {by[R[0]].get("retell", "")}'); s = ok[0]['id']
    if s != R[0]: print(f'The score would have taken {s}. The pairs beat the score.')
    print('next best: ' + ', '.join(R[1:4])); return R


def main():
    if len(sys.argv) < 3 or sys.argv[1] not in ('new', 'table', 'duels', 'result'): sys.exit(__doc__ + '\n' + '\n'.join(f'  {k:9s} x{w}  {q}' for k, (w, q) in KEYS.items()))
    cmd, p = sys.argv[1:3]
    if cmd == 'new':
        json.dump(dict(source='', short_footage='', candidates=[dict(id=f'C{n + 1}', src='', t=[0, 0], retell='There is this video where ... and then ...', reject='', ending=5, score={k: 0 for k in KEYS}) for n in range(10)], duels=[]), open(p, 'x', encoding='utf8'), indent=1); print(p); return
    d = load(p)
    if cmd == 'table': _, W = table(d); sys.exit(1 if W else 0)
    if cmd == 'duels': duels(d); json.dump(d, open(p, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    if cmd == 'result': result(d)


if __name__ == '__main__': main()
