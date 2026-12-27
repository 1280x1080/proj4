"""Context cards: understand a moment before you touch it. The program fills in what can be measured, you fill in what must be understood.

  python3 card.py new work/<slug> 72.0 101.5 --id C3 [--out cards]     -> cards/C3.md
  python3 card.py check cards/C3.md [more.md]                          exit 1 while a line is empty or says nothing
"""
import argparse, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ASK = [('WHO', 'who are these people to each other (couple, rivals, host and guest, strangers)? names only when sure'),
       ('WANTS', 'what does the main person want or believe right before?'),
       ('CAUSE', 'what started this moment? where in the source is it seen or said?'),
       ('REACTING TO', 'what exactly do they react to? is it visible in the clip?'),
       ('TONE', 'joking, angry, sarcastic, scared, proud, sad ... and how you can tell (face, laugh, voice)'),
       ('BACKGROUND', 'what is seen or heard behind them: people, screens, signs, music, chat'),
       ('REFERENCES', 'every meme, song, game, brand or person that is mentioned = what it is (looked up: link). "none" is allowed'),
       ('AFTER', 'what happens in the minute after it? does it change the meaning?'),
       ('STRANGER', 'what does somebody who has never seen these people not know? how will we tell them (picture, title, one line)?'),
       ('RETELL', 'There is this video where ... and then ...'),
       ('WHY FUN', 'one sentence: why is it entertaining? (not "it is funny" or "it is loud")'),
       ('WOULD THEY SIGN IT', 'would the person say "yes, that is what I meant"? what must stay in so that it is fair?')]
EMPTY = re.compile(r"^(\?+|tbd|todo|unknown|n/?a|it'?s? (is )?(just )?(very )?(funny|loud|crazy|insane|hype|good)( moment)?|funny moment|funny|loud|see above|-+)?\.?$", re.I)


def new(a):
    import cce
    d = a.dir.rstrip('/'); m, W, P = cce.jload(f'{d}/meta.json'), cce.jload(f'{d}/words.json'), cce.jload(f'{d}/pulse.json')
    def text(s, t):
        o, last = '', None
        for w in W:
            if s <= w['s'] < t:
                if last is not None and (w.get('spk') != last.get('spk') and w.get('spk') is not None or w['s'] - last['e'] > 1.2): o += f'\n  [{cce.tc(w["s"])}] '
                o += w['w'] + ' '; last = w
        return o.strip() or '(nobody talks)'
    s, t = a.start, a.end; g = {}
    for q, z in P['events']:
        if s - 1 < q + .8 < t + 1:
            for k, v in z.items():
                if k not in ('speech',) and v >= .3: g[k] = max(g.get(k, 0), v)
    cuts = [c for c in P.get('shots', []) if s <= c <= t]; os.makedirs(a.out, exist_ok=True); p = f'{a.out}/{a.id}.md'
    if os.path.exists(p) and not a.force: sys.exit(f'{p} exists already (--force to start again)')
    L = [f'# {a.id}  {m["slug"]}  {cce.tc(s)}-{cce.tc(t)}  ({t - s:.1f} s)', '', '## Measured (by the program)', f'- **45 s before:** {text(max(0, s - 45), s)}', f'- **inside:** {text(s, t)}', f'- **45 s after:** {text(t, t + 45)}',
         '- **heard:** ' + (', '.join(f'{k} {v:.0%}' for k, v in sorted(g.items(), key=lambda z: -z[1])) or 'only talking'), f'- **picture cuts inside:** {len(cuts)}' + (' at ' + ', '.join(cce.tc(c) for c in cuts[:12]) if cuts else ''),
         f'- **look at it:** `python3 look.py {d} {max(0, s - 2):.1f} {t + 2:.1f}`', '', '## Understood (by you, after looking and looking things up)']
    L += [f'**{k}:** \n<!-- {h} -->' for k, h in ASK]; open(p, 'w', encoding='utf8').write('\n'.join(L) + '\n'); print(p)


def check(files):
    bad = 0
    for f in files:
        x = open(f, encoding='utf8').read(); P = []
        for k, h in ASK:
            q = re.search(rf'\*\*{re.escape(k)}:\*\*(.*?)(?=\n<!--|\n\*\*[A-Z]|\Z)', x, re.S); v = (q.group(1) if q else '').strip()
            if EMPTY.match(v) and not (k == 'REFERENCES' and v.lower() == 'none'): P.append(f'{k}: empty or says nothing. {h}')
            elif k == 'WHY FUN' and len(v.split()) < 6: P.append('WHY FUN: say it in one real sentence. If you can not, look closer or drop the clip')
            elif k == 'RETELL' and 'then' not in v.lower() and 'but' not in v.lower(): P.append('RETELL: there is no "and then" or "but" in it. Does anything happen?')
        print(f'{"NOT READY" if P else "ok"}  {f}'); [print('   -', y) for y in P]; bad += bool(P)
    return bad


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); s = ap.add_subparsers(dest='cmd', required=True)
    n = s.add_parser('new'); n.add_argument('dir'); n.add_argument('start', type=float); n.add_argument('end', type=float); n.add_argument('--id', default='C1'); n.add_argument('--out', default='cards'); n.add_argument('--force', action='store_true')
    c = s.add_parser('check'); c.add_argument('files', nargs='+'); a = ap.parse_args()
    if a.cmd == 'new': new(a)
    else: sys.exit(1 if check(a.files) else 0)


if __name__ == '__main__': main()
