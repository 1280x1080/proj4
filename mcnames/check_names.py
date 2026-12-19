"""Minecraft name checker (official Mojang bulk lookup API, 10 names per request, rate-limited).
NameMC blocks automated access (Cloudflare 403), so this uses the same source NameMC reads: Mojang's profile API.
A name the API does NOT return has no account right now -> "free". It can still be blocked by Mojang,
or be in the 37-day hold after a name change, so confirm on namemc.com before trying to claim it.
Order: 1) all 3-char names (a-z 0-9 _)  2) 4-char only digits  3) 4-char only letters  4) common English words (short first).
Resumes from progress file. Usage: python3 check_names.py"""
import itertools, json, os, string, sys, time, urllib.request
sys.path.insert(0, '/dev/shm/py')
OUT = os.path.dirname(os.path.abspath(__file__))
API = 'https://api.minecraftservices.com/minecraft/profile/lookup/bulk/byname'
PROG = os.path.join(OUT, 'progress.json')
GAP = 0.25   # seconds between requests; backs off on 429

def stages():
    a3 = string.ascii_lowercase + string.digits + '_'
    yield 'three_char', [''.join(p) for p in itertools.product(a3, repeat=3)]
    yield 'four_digits', [''.join(p) for p in itertools.product(string.digits, repeat=4)]
    yield 'four_letters', [''.join(p) for p in itertools.product(string.ascii_lowercase, repeat=4)]
    from wordfreq import top_n_list
    seen, words = set(), []
    for w in top_n_list('en', 100000):   # most common first
        if w.isascii() and w.isalpha() and 3 <= len(w) <= 8 and w not in seen: seen.add(w); words.append(w)
    words.sort(key=lambda w: (len(w), words.index(w) if False else 0))   # shorter first, keeps frequency order inside a length
    yield 'og_words', words

def lookup(batch):
    wait = 5
    while True:
        req = urllib.request.Request(API, data=json.dumps(batch).encode(), headers={'Content-Type': 'application/json', 'User-Agent': 'name-checker'})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return {p['name'].lower() for p in json.load(r)}
        except urllib.error.HTTPError as e:
            if e.code == 429: time.sleep(wait); wait = min(wait * 2, 300); continue
            if e.code in (400, 404): return None
            time.sleep(wait); wait = min(wait * 2, 300)
        except Exception:
            time.sleep(wait); wait = min(wait * 2, 300)

prog = json.load(open(PROG)) if os.path.exists(PROG) else {}
for stage, names in stages():
    done = prog.get(stage, 0)
    if done >= len(names): continue
    out = open(os.path.join(OUT, f'free_{stage}.txt'), 'a')
    for i in range(done, len(names), 10):
        batch = names[i:i + 10]
        taken = lookup(batch)
        if taken is None:   # a bad name in the batch: check one by one
            taken = set()
            for n in batch:
                t = lookup([n]); taken |= (t if t is not None else {n})
        for n in batch:
            if n.lower() not in taken: out.write(n + '\n'); out.flush()
        prog[stage] = i + len(batch); json.dump(prog, open(PROG, 'w'))
        time.sleep(GAP)
    out.close()
    print('stage done', stage, flush=True)
print('ALL DONE', flush=True)
