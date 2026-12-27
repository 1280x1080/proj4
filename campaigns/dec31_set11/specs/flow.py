"""Flow helper with clean cuts (user 2026-12-24). A spec gives only WORDS and cameras, the cut points are measured in the sound:
PIECES = [piece('file', words, cams, limit=None, gamma=1.0, lead=0, tail=0), ...]   words = [(t, 'word'), ...] (t = start of the word inside the file), cams = [(t, (cx, cy, h), ease), ...]
  limit = start of the next word we do NOT want (the voice is switched off there, the picture stays for the 0.25 s break)
  lead / tail = extra seconds of picture before the first / after the break behind the last word (a reaction, a reveal)
T, SEGS = setup('name', PIECES)   then: python3 build.py name.py   and render with camp.py or byb.py"""
import sys, os, json, hashlib
sys.path.insert(0, '/home/user/proj4/.claude/skills/clean-cuts/scripts'); import cuts
MARGIN = cuts.BREAK + .04   # a hair more than the rule, so the finished file never lands under it
HQ = '/tmp/claude-0/s/601448848441/scratchpad/dec31/links/'; PAD = 0.6; SPD = 1.05; CACHE = '/tmp/claude-0/s/601448848441/scratchpad/dec31/cutcache.json'
def _cache(new=None):   # safe when several builds run at once: a broken file is only an empty cache, a write is swapped in whole
    try: C = json.load(open(CACHE))
    except (OSError, ValueError): C = {}
    if new: C.update(new); t = f'{CACHE}.{os.getpid()}'; json.dump(C, open(t, 'w')); os.replace(t, CACHE)
    return C
def piece(f, words, cams, limit=None, gamma=1.0, lead=0.0, tail=0.0, s0=None, s1=None, spd=None, mute=False):
    """s0 / s1 only for pieces without words, or to hold a picture longer (never shorter than the rule)"""
    if words:
        k = hashlib.md5(json.dumps([f, words[0][0], words[-1][0], limit, spd or SPD, MARGIN]).encode()).hexdigest(); C = _cache()
        if k not in C: C[k] = cuts.fit(HQ + f + '.mkv', words[0][0], words[-1][0], limit, spd or SPD, brk=MARGIN); _cache({k: C[k]})
        r = C[k]; a, b, v = r['s0'] - lead, r['s1'] + tail, r['vend'] or (round(r['s1'] - MARGIN * (spd or SPD) + .02, 3) if mute else None)   # mute=True: somebody else is heard in the break, voice off
        if not r['sure']: print(f'  not sure where "{words[-1][1]}" ({f} {words[-1][0]}) ends: {b:.2f}', file=sys.stderr)
        a = s0 if s0 is not None else a; b = max(b, s1) if s1 is not None else b
    else: a, b, v = s0, s1, None
    return (f, round(a, 3), round(b, 3), gamma, [(round(a, 3), *cams[0][1:])] + list(cams[1:]), words, v)
WORK = '/tmp/claude-0/s/601448848441/scratchpad/dec31/'
def from_cuts(name, cams, fix={}, gamma={}, work='wsrc', **kw):
    """bridge: campaign-clip-editor cut.py -> our renderers. name = folder in dec26/edit with plan.json + cuts.json (word numbers chosen there, edges listened to there).
    cams = {beat: [(t or 'w12' or 0, (cx, cy, h), ease), ...]}, fix = {word number: 'text' ('' = no caption)}, gamma = {beat or source: 1.2}, kw = {beat: dict(tail=, s0=, s1=, limit=, mute=)}
    -> pieces for setup(). The end of every piece = real end of the last word + 0.25 s (cuts.fit), or later when the plan holds the picture"""
    C = json.load(open(f'{WORK}edit/{name}/cuts.json')); G = []; P = []; N = []
    for q in C['segs']:   # pieces of one beat that simply go on are joined
        if G and G[-1][0]['beat'] == q['beat'] and (q['in'] - G[-1][-1]['out'] < .02 or kw.get(q['beat'], {}).get('whole')): G[-1].append(q)   # whole=True: the pause the tool took out stays in (a wheel that slows down)
        else: G.append([q])
    for g in G:
        b, f = g[0]['beat'], g[0]['src']; ab = lambda q, t: round(q['in'] + t - q['t0'], 3); WW = json.load(open(f'{WORK}{work}/{f}/words.json')); k = dict(kw.get(b, {})); k.pop('whole', None); ids = [w['i'] for q in g for w in q['words']]
        words = [(ab(q, w['s']), fix.get(w['i'], w['w'])) for q in g for w in q['words']]; words = [w for w in words if w[1]]
        cs = [(WW[int(c[0][1:])]['s'] if isinstance(c[0], str) else c[0], *c[1:]) for c in cams[b]]; gm = gamma.get(b, gamma.get(f, 1.0))
        if words:
            nx = WW[ids[-1] + 1]['s'] if ids[-1] + 1 < len(WW) else None
            if 'limit' not in k and nx is not None and nx < g[-1]['out'] + .45: k['limit'] = nx
            if g[-1]['out'] > ab(g[-1], g[-1]['words'][-1]['e']) + .6: k.setdefault('s1', g[-1]['out'])   # "hold" / "until" in the plan
            P.append(piece(f, words, cs, gamma=gm, **k))
        else: P.append(piece(f, [], cs, gamma=gm, s0=k.get('s0', g[0]['in']), s1=k.get('s1', g[-1]['out'])))
        N.append(b)
    return P, N
def setup(name, PIECES, mirror=()):   # mirror = pieces shown left-right flipped (whop ai v2 > AVOID DUPE VIEWJAIL): only on a cut, never with text, logos or a direction in the picture
    off = 0.0; O = []
    for p in PIECES: O.append(off - (p[1] - PAD)); off += round((p[2] - p[1] + 2 * PAD) * 30 + .499) / 30
    T = lambda i, t: round(t + O[i], 4)
    segs = [dict(s0=T(i, p[1]), s1=T(i, p[2]), cams=[(T(i, c[0]), c[1], c[2]) for c in p[4]], **({'vend': T(i, p[6])} if len(p) > 6 and p[6] else {})) for i, p in enumerate(PIECES)]
    for i in mirror: segs[i]['mirror'] = True
    return T, segs
