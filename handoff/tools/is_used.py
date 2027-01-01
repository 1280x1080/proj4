"""python3 handoff/tools/is_used.py "words of the planned clip" ... | FILE.txt     -> which delivered videos already use this moment
Compares word groups (3 words in a row, only letters) with the words of EVERY spec json in the repo. More than 2 groups in common = same moment, choose another one.
Reason: set 5 'Visa New Zealand' was the same moment as dec22_mix2 'vz'; reading USED_CLIPS.md by eye missed it."""
import sys, os, re, json, glob
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
N = lambda s: re.sub(r"[^a-z0-9 ]", '', re.sub(r"[-/]", ' ', s.lower().replace("'", ''))).split()
G = lambda w: {' '.join(w[i:i + 3]) for i in range(len(w) - 2)}
STOP = {'i dont know', 'you know what', 'what do you', 'a lot of', 'oh my god', 'are you going', 'you going to', 'im not gonna', 'not gonna lie', 'do you want', 'you want to', 'going to be', 'what are you', 'thank you for', 'whoa whoa whoa', 'no no no', 'wait wait wait', 'yo yo yo', 'come on come', 'on come on', 'yeah yeah yeah'}
def words(d):
    W = d['words'] if isinstance(d, dict) and 'words' in d else d
    if isinstance(W, dict): W = [x for v in W.values() if isinstance(v, list) for x in v]
    return [str(x[2] if isinstance(x, list) and len(x) > 2 else x.get('w', x.get('word', '')) if isinstance(x, dict) else '') for x in W] if isinstance(W, list) else []
DB = {}
for f in glob.glob(R + '/campaigns/*/specs/**/*.json', recursive=True) + glob.glob(R + '/byb/*/specs/*.json') + glob.glob(R + '/handoff/nico/clips/*.json'):
    try: w = N(' '.join(words(json.load(open(f)))))
    except Exception: continue
    if len(w) > 5: DB[os.path.relpath(f, R)] = G(w) - STOP
for p in glob.glob(R + '/campaigns/*/specs/*.py') + glob.glob(R + '/byb/*/specs/*.py'):   # words typed into the spec itself
    w = N(' '.join(b or c for b, c in re.findall(r"\([\d.]+, (?:[\d.]+, )?(?:'([^']*)'|\"([^\"]*)\")\)", open(p).read())))
    if len(w) > 5: DB[os.path.relpath(p, R)] = G(w) - STOP
for p in glob.glob(R + '/campaigns/*/specs/build.py'):                            # sets since 2026-12-31: one file per set, V['name'] = ..., words as "word@second"
    for name, t in re.findall(r"^V\['(\w+)'\] = (.*?)(?=^V\[|^if __name__|\Z)", open(p).read(), re.M | re.S):
        w = N(' '.join(re.sub(r'@[\d.]+', '', x) for x in re.findall(r'[^\s"\[(]+@[\d.]+', t)))
        if len(w) > 5: DB[os.path.relpath(p, R) + ' ' + name] = G(w) - STOP
def check(t):
    g = G(N(t)) - STOP; return sorted(((len(g & d), f, sorted(g & d)[:4]) for f, d in DB.items() if len(g & d) > 0), reverse=True)
if __name__ == '__main__':
    for a in sys.argv[1:]:
        t = open(a).read() if os.path.exists(a) else a; r = [x for x in check(t) if x[0] > 2]
        print(f'{"USED" if r else "free"}  {t[:70]!r}'); [print(f'        {n:3d} same  {f}  {e}') for n, f, e in r[:4]]
