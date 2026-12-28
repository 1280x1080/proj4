"""Find the right sound, song, picture or effect by feeling or moment, not by file name.

  python3 catalog.py "awkward silence after a dumb line"      best lines of every kind
  python3 catalog.py "money reveal" --kind sounds             only one kind: songs, sounds, images, popups
  python3 catalog.py --check FOLDER                           files in FOLDER that have no line in the catalog yet"""
import argparse, glob, os, re, sys
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'references')
SAME = [('awkward', 'silence', 'silent', 'cringe', 'oh no', 'stare'), ('win', 'money', 'price', 'kaching', 'cash', 'reveal', 'value'), ('fail', 'lose', 'loser', 'loses', 'lost', 'dumb', 'wrong', 'mistake'), ('shock', 'shocked', 'surprise', 'twist', 'crazy', 'insane'), ('smart', 'plan', 'genius', 'confident', 'ego', 'cocky'), ('sad', 'cry', 'crying', 'heartbreak', 'tears'), ('tension', 'suspense', 'wait', 'before'), ('hit', 'slap', 'smack', 'fall', 'dunk', 'impact'), ('hype', 'win', 'celebrate', 'celebration'), ('cute', 'wholesome', 'kind', 'hug'), ('lie', 'suspicious', 'sus', 'caught'), ('question', 'thinking', 'confused', 'huh')]


def rows():
    for f in sorted(glob.glob(f'{HERE}/catalog-*.md')):
        kind, head = os.path.basename(f)[8:-3], None
        for l in open(f, encoding='utf8'):
            if not l.startswith('|'): head = None; continue
            c = [x.strip() for x in l.strip().strip('|').split('|')]
            if head is None: head = [h.lower() for h in c]; continue
            if set(''.join(c)) <= set('-: '): continue
            yield kind, dict(zip(head, c)), c


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument('words', nargs='?'); ap.add_argument('--kind'); ap.add_argument('--n', type=int, default=5); ap.add_argument('--check'); a = ap.parse_args(); R = list(rows())
    if not R: sys.exit('no catalog-*.md files found in references/')
    if a.check:
        seen = ' '.join(c[0] for _, _, c in R).lower(); F = [os.path.basename(p) for p in glob.glob(f'{a.check}/**/*.*', recursive=True) if not p.endswith(('.json', '.md', '.txt'))]; new = sorted({f for f in F if f.lower() not in seen}); print(f'{len(F)} files, {len(new)} without a line'); [print(' ', f) for f in new]; sys.exit(1 if new else 0)
    if not a.words: sys.exit(__doc__)
    q = set(re.findall(r'[a-z]+', a.words.lower())); wide = {w for g in SAME if q & set(g) for w in g} - q; out = {}
    for kind, d, c in R:
        if a.kind and a.kind not in kind: continue
        good = ' '.join(v for k, v in d.items() if 'not' not in k).lower(); bad = ' '.join(v for k, v in d.items() if 'not' in k or 'avoid' in k).lower(); hit = lambda w, t: bool(re.search(rf'\b{re.escape(w)}', t))
        s = sum(3 * hit(w, good) for w in q if len(w) > 2) + sum(hit(w, good) for w in wide) - sum(2 * hit(w, bad) for w in q if len(w) > 3)
        if s > 1: out.setdefault(kind, []).append((s, c))
    for k, v in out.items():
        print(f'\n## {k}')
        for s, c in sorted(v, key=lambda z: -z[0])[:a.n]: print(f'- {c[0]}: ' + ' | '.join(re.sub(r'\]\(http[^)]*\)', ']', x) for x in c[1:] if x)[:420])
    if not out: print('nothing fits. Say it with a feeling (awkward, proud, sad, tense) or a moment (price, fail, reveal, slap). If still nothing: use no sound or picture')


if __name__ == '__main__': main()
