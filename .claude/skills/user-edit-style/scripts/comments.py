#!/usr/bin/env python3
"""comments.py count                       how often every rule was commented, in how many batches, last time (most often first)
comments.py add DATE BATCH VIDEO WHERE "words of the user" "what the user does" RULE     log one comment
comments.py show RULE|word                 all comments of a rule or with a word in it
A rule that comes back in a NEWER batch than the one where it was learned = we made the same mistake again: it is printed with AGAIN."""
import csv, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)) + '/..'; F = H + '/references/comment-log.csv'; rows = list(csv.DictReader(open(F)))
names = dict(re.findall(r'^\| (\w\d) \| \*\*(.+?)\*\*', open(H + '/SKILL.md').read(), re.M)); c = sys.argv[1] if len(sys.argv) > 1 else 'count'
if c == 'add':
    if len(sys.argv) != 9 or sys.argv[8] not in names: sys.exit(f'{__doc__}\nrules: {", ".join(names)} (new rule: first a row in SKILL.md)')
    csv.writer(open(F, 'a')).writerow(sys.argv[2:9]); print('logged', sys.argv[8], names[sys.argv[8]])
elif c == 'show': [print(r['date'], r['batch'], r['video'], '|', r['where'], '|', r['words_of_the_user'], '->', r['what_the_user_does']) for r in rows if sys.argv[2] == r['rule'] or sys.argv[2].lower() in ' '.join(r.values()).lower() and sys.argv[2] not in names]
else:
    bad = {r['rule'] for r in rows} - set(names)
    if bad: sys.exit(f'rules without a row in SKILL.md: {bad}')
    for k in sorted(names, key=lambda k: -sum(r['rule'] == k for r in rows)):
        x = [r for r in rows if r['rule'] == k]; b = list(dict.fromkeys(r['batch'] for r in x)); print(f'{len(x):3} x {k} {names[k]} | {len(b)} batches, last {x[-1]["date"] if x else "-"}' + ('  AGAIN' if len(b) > 1 else ''))
    print(len(rows), 'comments')
