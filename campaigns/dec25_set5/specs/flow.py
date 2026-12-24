"""Flow helper with clean cuts (user 2026-12-24). A spec gives only WORDS and cameras, the cut points are measured in the sound:
PIECES = [piece('file', words, cams, limit=None, gamma=1.0, lead=0, tail=0), ...]   words = [(t, 'word'), ...] (t = start of the word inside the file), cams = [(t, (cx, cy, h), ease), ...]
  limit = start of the next word we do NOT want (the voice is switched off there, the picture stays for the 0.25 s break)
  lead / tail = extra seconds of picture before the first / after the break behind the last word (a reaction, a reveal)
T, SEGS = setup('name', PIECES)   then: python3 build.py name.py   and render with camp.py or byb.py"""
import sys, os, json, hashlib
sys.path.insert(0, '/home/user/proj4/.claude/skills/clean-cuts/scripts'); import cuts
MARGIN = cuts.BREAK + .04   # a hair more than the rule, so the finished file never lands under it
HQ = '/tmp/claude-0/s/601448848441/scratchpad/dec25/src/'; PAD = 0.6; SPD = 1.05; CACHE = '/tmp/claude-0/s/601448848441/scratchpad/dec25/cuts.json'
def piece(f, words, cams, limit=None, gamma=1.0, lead=0.0, tail=0.0, s0=None, s1=None, spd=None, mute=False):
    """s0 / s1 only for pieces without words, or to hold a picture longer (never shorter than the rule)"""
    if words:
        k = hashlib.md5(json.dumps([f, words[0][0], words[-1][0], limit, spd or SPD, MARGIN]).encode()).hexdigest(); C = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
        if k not in C: C[k] = cuts.fit(HQ + f + '.mkv', words[0][0], words[-1][0], limit, spd or SPD, brk=MARGIN); json.dump(C, open(CACHE, 'w'))
        r = C[k]; a, b, v = r['s0'] - lead, r['s1'] + tail, r['vend'] or (round(r['s1'] - MARGIN * (spd or SPD) + .02, 3) if mute else None)   # mute=True: somebody else is heard in the break, voice off
        if not r['sure']: print(f'  not sure where "{words[-1][1]}" ({f} {words[-1][0]}) ends: {b:.2f}', file=sys.stderr)
        a = s0 if s0 is not None else a; b = max(b, s1) if s1 is not None else b
    else: a, b, v = s0, s1, None
    return (f, round(a, 3), round(b, 3), gamma, [(round(a, 3), *cams[0][1:])] + list(cams[1:]), words, v)
def setup(name, PIECES):
    off = 0.0; O = []
    for p in PIECES: O.append(off - (p[1] - PAD)); off += round((p[2] - p[1] + 2 * PAD) * 30 + .499) / 30
    T = lambda i, t: round(t + O[i], 4)
    segs = [dict(s0=T(i, p[1]), s1=T(i, p[2]), cams=[(T(i, c[0]), c[1], c[2]) for c in p[4]], **({'vend': T(i, p[6])} if len(p) > 6 and p[6] else {})) for i, p in enumerate(PIECES)]
    return T, segs
