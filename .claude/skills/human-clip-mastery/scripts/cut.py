"""Turn a plan (which words, in which order) into exact cuts that never chop a word.

  python3 scripts/cut.py plan.json            -> cuts.json next to the plan + a cut sheet on screen
  python3 scripts/cut.py plan.json --no-listen   (skip re-listening to every cut edge)

You choose WORDS (w12-w30). This file chooses the TIMES: it measures the real sound around each edge, leaves the
end of the word ringing out, trims dead pauses, keeps pauses that have a laugh or an impact in them, then listens to
each edge again and reports anything it could not make clean. Plan format: references/plan-format.md"""
import argparse, difflib, hashlib, os, re, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cce, shots

# longest pause left between words: inside a phrase, after a comma, after a sentence, when the speaker changes
PACE = {'tight': (.10, .14, .20, .16), 'quick': (.14, .18, .28, .22), 'natural': (.20, .28, .42, .34), 'loose': (.35, .5, .9, .7), 'keep': (9, 9, 9, 9)}
TAIL = {'tight': .09, 'quick': .11, 'natural': .16, 'loose': .25, 'keep': .25}     # sound kept after the last word of a beat
HEAD = {'tight': .05, 'quick': .06, 'natural': .08, 'loose': .12, 'keep': .12}     # and before its first word
FILLER = {'um', 'uh', 'uhm', 'erm', 'mm', 'hmm', 'er'}


def wr(s):
    q = [int(v) for v in re.findall(r'\d+', str(s))]
    if not q: cce.die(f'cannot read word range "{s}"')
    return (q[0], q[-1])


class Source:
    def __init__(self, work, name):
        self.name = name; self.dir = os.path.join(work, name)
        if not os.path.exists(os.path.join(self.dir, 'meta.json')): cce.die(f'no analysis for "{name}" in {work}. Known: {", ".join(sorted(os.listdir(work))) if os.path.isdir(work) else "-"}')
        self.m = cce.jload(os.path.join(self.dir, 'meta.json')); self.words = cce.jload(os.path.join(self.dir, 'words.json')); self.wid = f'{len(self.words)}-' + hashlib.sha1(' '.join(w['w'] for w in self.words).encode()).hexdigest()[:8]; self.P = cce.jload(os.path.join(self.dir, 'pulse.json')); self.win = []; self.who = False; self.ears = True
        f = os.path.join(self.dir, 'edges.json'); c = cce.jload(f) if os.path.exists(f) else {}; self.memo = {tuple(k): v for k, v in c['memo']} if c.get('words') == self.wid else {}      # what was already listened to

    def move_gap(self, i, side):
        """put the silence that was confirmed by ear between words i and i+1"""
        g = self.memo.get(('gap', i, side))
        if not g: return
        w, n = self.words[i], self.words[i + 1]; w['e'], n['s'] = g; w['gap'] = round(g[1] - g[0], 3); w['glue'] = False; w['depth'] = 60.0
        if w['s'] > w['e'] - .05: w['s'] = round(w['e'] - .05 - .03 * len(cce.plain(w['w'])), 3)
        if n['e'] < n['s'] + .05: n['e'] = round(n['s'] + .05 + .03 * len(cce.plain(n['w'])), 3)
        if i and self.words[i - 1]['e'] > w['s']: self.words[i - 1]['e'] = w['s']; self.words[i - 1]['glue'] = True
        if i + 2 < len(self.words) and n['e'] > self.words[i + 2]['s']: self.words[i + 2]['s'] = n['e']; n['glue'] = True

    def save(self): cce.jdump(dict(words=self.wid, memo=[[list(k), v] for k, v in self.memo.items()]), os.path.join(self.dir, 'edges.json'), None)

    def measure(self, a, b):
        """exact edges for the words in [a, b]; cached per window"""
        for (x, y, ed, raw) in self.win:
            if x <= a and b <= y: return ed, raw
        x, y = max(0, a - 4), min(self.m['duration'], b + 4); t = y - x
        raw = cce.pcm(self.m['path'], cce.SR, 1, x, t) if self.m['audio'] else np.zeros(int(t * cce.SR), np.float32)
        v = cce.voice_track(self.m['path'], x, t, music=True) if self.m.get('sep') else cce.denoise(raw)
        ed = cce.Edges(v, x); r = cce.Edges(raw, x)
        idx = [i for i, w in enumerate(self.words) if x + .3 <= w.get('n', w['s']) <= y - .1]
        if idx:
            sub = [dict(self.words[i], s=self.words[i].get('n', self.words[i]['s'])) for i in idx]; cce.refine(sub, ed, y)
            if self.m.get('lang', 'en') not in cce.TIMED: cce.phrase_only(sub)
            for i, w in zip(idx, sub):
                if a - .5 <= w['s'] <= b + .5: self.words[i].update(w)
            for i in idx:
                for side in ('out', 'in'): self.move_gap(i, side)
            if self.who and all(self.words[i].get('spk') is None for i in idx):     # long recording: tell the voices apart here only
                from analyze import who_said
                who_said([self.words[i] for i in idx], [(p + x, q + x, k + 1) for p, q, k in cce.speakers(raw)])
        if self.m.get('coarse') and self.m.get('video'):      # long recording: look for picture cuts here and remember them
            fps = min(30, round(self.m['fps'])); c, mo, _ = shots.analyse(self.m['path'], fps, x, t); self.P['shots'] = sorted(set(self.P['shots']) | set(c)); self.mo = getattr(self, 'mo', []) + [(x, y, mo, fps)]
            cce.jdump(self.P, os.path.join(self.dir, 'pulse.json'), None)
        self.win.append((x, y, ed, r)); return ed, r

    def sounds(self, a, b):
        g = {}
        for t, q in self.P['events']:
            if t + 1.2 > a and t + .4 < b:
                for k, v in q.items():
                    if k in ('laugh', 'yell', 'crowd', 'impact', 'gasp') and v >= .25: g[k] = max(g.get(k, 0), v)
        return g

    def motion(self, a, b):
        for x, y, mo, fps in getattr(self, 'mo', []):
            if x <= a and b <= y: q = mo[int((a - x) * fps):max(int((a - x) * fps) + 1, int((b - x) * fps))]; return float(np.mean(q)) if len(q) else 0.0
        q = self.P.get('motion5', [])[int(a * 5):max(int(a * 5) + 1, int(b * 5))]; return float(np.mean(q)) if q else 0.0


def _words_at(S, x, x0, i, lang):
    """steadier recogniser times near word i: decode the same few seconds with tiny shifts and average"""
    W = S.words; lo, hi = max(0, i - 6), min(len(W), i + 7); want = [cce.plain(w['w']) for w in W[lo:hi]]; got = {}
    a = max(x0, W[lo].get('n', W[lo]['s']) - .3); b = min(x0 + len(x) / cce.SR, W[hi - 1]['e'] + .3); y = x[int((a - x0) * cce.SR):int((b - x0) * cce.SR)]
    for sh in (0, .03, .06):
        w = cce._decode(np.concatenate([np.zeros(int(sh * cce.SR), np.float32), y]), lang)
        for op, i0, i1, j0, j1 in difflib.SequenceMatcher(None, want, [cce.plain(q['w']) for q in w], autojunk=False).get_opcodes():
            if op == 'equal' or (op == 'replace' and i1 - i0 == j1 - j0):
                for p, q in zip(range(i0, i1), range(j0, j1)): got.setdefault(lo + p, []).append(a + w[q]['s'] - sh)
    return {k: float(np.median(v)) for k, v in got.items() if len(v) >= 2}


def hear_at(S, i, x, x0, q, sd):
    """how well the word next to a cut at time q survives (word i ends there, or word i+1 starts there), and whether it is heard at all"""
    W = S.words; k = int((q - x0) * cce.SR); y = (x[k:k + int(2.2 * cce.SR)] if sd == 'in' else x[max(0, k - int(2.2 * cce.SR)):k]).copy()
    if len(y) < 800: return 0.0, False
    y[:80] *= np.linspace(0, 1, 80); y[-80:] *= np.linspace(1, 0, 80); h = [z for z in (cce.plain(z['w']) for z in cce._decode(y, S.m.get('lang', 'en'))) if z]; u = [cce.plain(z['w']) for z in (W[i + 1:i + 3] if sd == 'in' else W[max(0, i - 1):i + 1][::-1])]; h = h[:2] if sd == 'in' else h[-2:][::-1]
    if not h: return 0.0, False
    a = similar(h[0], u[0]); return a + (.4 * similar(h[1], u[1]) if len(h) > 1 and len(u) > 1 else 0) - (.6 if len(h) > 1 and a < .5 and similar(h[1], u[0]) > .7 else 0), a >= .6


def settle(S, i, side):
    """Is the silence between words i and i+1 really between THESE two? Recognisers are sometimes a word off. Listen to both
    sides, and if they come out wrong, try the other silences close by."""
    if not S.ears or not 0 <= i < len(S.words) - 1 or S.m.get('lang', 'en') not in cce.TIMED: return
    W = S.words; w, n = W[i], W[i + 1]; ed = next((q[2] for q in S.win if q[0] <= w['s'] and n['e'] <= q[1]), None)
    if ed is None or n['s'] - w['e'] > 1.5: return      # a long pause: nothing to doubt
    if ('gap', i, side) not in S.memo:
        x0 = max(0, w['s'] - 5); x = cce.pcm(S.m['path'], cce.SR, 1, x0, n['e'] + 5 - x0)
        cur = None if w.get('glue') else (w['e'], n['s']); m = sum(cur) / 2 if cur else w['e']; T = lambda r: [hear_at(S, i, x, x0, t, sd)[0] for sd, t in (('out', min(sum(r) / 2, r[0] + .08)), ('in', max(sum(r) / 2, r[1] - .06)))]; new = None
        a = T(cur) if cur else [0, 0]; best = sum(a)
        if a[side == 'in'] < .9:
            for r in sorted([r for r in ed.quiet_runs(m - .5, m + .5) if r[1] - r[0] >= .045 and abs(sum(r) / 2 - m) > .04], key=lambda r: abs(sum(r) / 2 - m))[:4 if cur else 2]:
                b = T(r)
                if min(b) >= .9 and sum(b) > best + .4: new = [round(r[0], 3), round(r[1], 3)]; break
        S.memo['gap', i, side] = new
    S.move_gap(i, side)


def split_point(S, i, side):
    """Words i and i+1 are spoken as one breath. Try the dips in the sound between them, listen to both sides of each one,
    and keep the time where the word we want is whole and its neighbour is gone. -> (time, depth in dB, heard cleanly)"""
    key = ('split', i, side)
    if key in S.memo: return S.memo[key]
    W = S.words; w, n = W[i], W[i + 1]; ed = next(q[2] for q in S.win if q[0] <= w['s'] and n['e'] <= q[1]); lang = S.m.get('lang', 'en')
    if lang not in cce.TIMED: r = S.memo[key] = (w['e'], 0.0, False); return r       # inside a phrase of a language without word times (Whisper also finishes half sentences by itself, so listening proves nothing)
    x0 = max(0, w['s'] - 5); x = cce.pcm(S.m['path'], cce.SR, 1, x0, n['e'] + 5 - x0); m = w['e']
    if ('at', i) not in S.memo: S.memo['at', i] = _words_at(S, x, x0, i, lang).get(i + 1, m)
    c = S.memo['at', i]; lo, hi = max(w['s'] + .07, min(c, m) - .15), min(n['e'] - .05, max(c, m) + .13); off = lambda q: min(abs(q - c), abs(q - m))      # two independent guesses: the recogniser's and the measured one
    ia, ib = ed.i(lo), max(ed.i(lo) + 3, ed.i(hi)); e = ed.es[ia:ib]; t = ed.t0 + np.arange(ia, ib) * cce.HOP_S
    mins = [k for k in range(1, len(e) - 1) if e[k] <= e[k - 1] and e[k] < e[k + 1]] or [int(np.argmin(e))]; mins = sorted(mins, key=lambda k: e[k] + 60 * off(t[k]))[:4]; cand = [float(t[k]) for k in mins]
    for g in (c, m):
        if all(abs(g - q) > .035 for q in cand) and lo < g < hi: cand.append(g)
    hear = lambda q, sd: hear_at(S, i, x, x0, q, sd); R = []; other = 'out' if side == 'in' else 'in'
    for q in cand:
        v, ok = hear(q, side); dep = float(ed.loud[ed.i(q)] - ed.level(q)); R.append([v + min(dep, 24) / 60 - 2 * off(q), q, dep, ok])
        if v >= .95 and dep > 4 and off(q) < .06 and hear(q, other)[0] >= .95: r = S.memo[key] = (q, dep, True); return r      # both words whole: done
    top = max(r[0] for r in R)
    for r in R:      # the neighbour starting whole on the other side says the same thing: this is where the words part
        if r[0] > top - .6: r[0] += .5 * hear(r[1], other)[0]
        else: r[0] -= 1
    b = max(R); r = S.memo[key] = (b[1], b[2], b[3]); return r


def in_edge(S, ed, i, head):
    """time to start on word i"""
    settle(S, i - 1, 'in'); w = S.words[i]; p = S.words[i - 1] if i else None
    if cce.SOFT_START.search(cce.plain(w['w'])): head += .025
    if p is not None and p.get('glue'):
        t, dep, ok = split_point(S, i - 1, 'in'); return t, 'tight' if ok or dep >= 24 else 'risky', dep
    lim = (p['e'] + .012) if p is not None else 0.0
    return max(lim, w['s'] - head, 0.0), 'clean', 60.0


def out_edge(S, ed, i, tail):
    """time to stop after word i"""
    settle(S, i, 'out'); w = S.words[i]; n = S.words[i + 1] if i + 1 < len(S.words) else None
    if cce.HARD_END.search(cce.plain(w['w'])) or cce.SOFT_END.search(cce.plain(w['w'])): tail += .03
    if w.get('glue') and n is not None:
        t, dep, ok = split_point(S, i, 'out'); return t, 'tight' if ok or dep >= 24 else 'risky', dep
    lim = (n['s'] - .012) if n is not None else S.m['duration']
    return min(lim, w['e'] + tail, S.m['duration']), 'clean', 60.0


def clean_near(S, i, side, reach=8, most=2):
    """nearest word boundaries where a cut would be clean, to offer instead of a risky one"""
    out = []
    for d in range(1, reach + 1):
        for j in ((i + d, i - d) if side == 'out' else (i - d, i + d)):
            if 0 <= j < len(S.words):
                ok = (not S.words[j].get('glue')) if side == 'out' else (j == 0 or not S.words[j - 1].get('glue'))
                if ok: out.append(j)
        if len(out) >= 2: break
    q = []
    for j in out[:2]:
        a, b = (min(i, j), max(i, j)); q.append(f'{"end after" if side == "out" else "start on"} w{j} "{S.words[j]["w"]}" ({"+" if (j > i) == (side == "out") else "-"}"{" ".join(w["w"] for w in S.words[a + (side == "out"):b + (side == "out")])}")')
    return ' or '.join(q)


def pause_limit(S, i, pace):
    w, n = S.words[i], S.words[i + 1]; mid, comma, sent, spk = PACE[pace]
    if w.get('spk') is not None and n.get('spk') is not None and w['spk'] != n['spk']: return max(spk, sent if w['w'][-1:] in '.?!' else 0)
    return sent if w['w'][-1:] in '.?!' else comma if w['w'][-1:] in ',;:' else mid


def joined(plan, k, step):
    """does the beat before (-1) or after (+1) carry on with the very next word of the same recording?"""
    if not 0 <= k + step < len(plan['beats']): return False
    p, q = (plan['beats'][k], plan['beats'][k + step])[::step]
    return 'say' in p and 'say' in q and (p.get('src') or plan.get('src')) == (q.get('src') or plan.get('src')) and wr(p['say'])[1] + 1 == wr(q['say'])[0] and wr(p['say'])[1] not in {i for c in p.get('cut', []) for i in range(wr(c)[0], wr(c)[1] + 1)} and wr(q['say'])[0] not in {i for c in q.get('cut', []) for i in range(wr(c)[0], wr(c)[1] + 1)} and not p.get('hold') and not p.get('until') and not q.get('lead')


def build(plan, base, ears=True):
    work = os.path.join(base, plan.get('work', 'work')) if not os.path.isabs(plan.get('work', 'work')) else plan['work']
    src, segs, notes, probs = {}, [], [], []
    for bi, B in enumerate(plan['beats']):
        bid = B.get('id') or f'{bi + 1}_{B.get("role", "beat")}'; name = B.get('src') or plan.get('src')
        if not name: cce.die(f'beat {bid}: which source? add "src"')
        S = src.setdefault(name, None) or Source(work, name); src[name] = S; S.ears = ears; S.who = isinstance(plan.get('captions'), dict) and plan['captions'].get('colors') == 'speaker'; role = B.get('role', ''); pace = B.get('pace') or ('natural' if role in ('payoff', 'reaction', 'button') else plan.get('pace', 'quick'))
        if pace not in PACE: cce.die(f'beat {bid}: pace must be one of {", ".join(PACE)}')
        keep_gap = {wr(k)[0]: float(v) for k, v in B.get('keep_pause', {}).items()}
        if 'say' in B:
            a, b = wr(B['say'])
            if b >= len(S.words) or a > b: cce.die(f'beat {bid}: {B["say"]} is outside {name} (w0-w{len(S.words) - 1})')
            ed, raw = S.measure(S.words[a]['s'] - 1, max(S.words[b]['e'] + 1 + B.get('hold', 0), float(B.get('until', 0)) + .5))
            gone = set()
            for c in B.get('cut', []): p, q = wr(c); gone |= set(range(p, q + 1))
            keep = [i for i in range(a, b + 1) if i not in gone]
            if not keep: cce.die(f'beat {bid}: every word is cut')
            runs = [[keep[0]]]
            for i in keep[1:]: (runs[-1].append(i) if i == runs[-1][-1] + 1 else runs.append([i]))
            for ri, R in enumerate(runs):
                if ri == 0 and joined(plan, bi, -1) and S.words[R[0] - 1].get('glue') and not B.get('lead'): cur, g_in, d_in = S.words[R[0] - 1]['e'], 'clean', 60.0
                else: cur, g_in, d_in = in_edge(S, ed, R[0], B.get('lead', HEAD[pace]) if ri == 0 else .05)
                if ri == 0 and B.get('lead', 0) > .2:
                    want = S.words[R[0]]['s'] - B['lead']; q = [w for w in S.words[:R[0]] if w['e'] > want]
                    cur = max(0, want) if not q else q[-1]['e'] + .02
                    if q: notes.append(f'{bid}: lead shortened, "{q[-1]["w"]}" is spoken there')
                first = R[0]
                for i in R[:-1]:
                    w, n = S.words[i], S.words[i + 1]; g = n['s'] - w['e']; lim = keep_gap.get(i, pause_limit(S, i, pace))
                    if g <= lim + .10 or (g - lim < .35 and i not in keep_gap and min(w['e'] - cur, S.words[R[-1]]['e'] - n['s']) < .35): continue      # saving a blink is not worth a jump next to a tiny piece
                    ev = S.sounds(w['e'] + .1, n['s'] - .05) if g > .35 else {}; lv = max([raw.level(t) for t in np.arange(w['e'] + .12, n['s'] - .05, .05)] or [-90]) - float(np.median(raw.loud))
                    if i not in keep_gap and (ev or (lv > -9 and g > .3)) and not B.get('trim_live'):
                        notes.append(f'{bid}: kept a {g:.1f}s pause after w{i} "{w["w"]}" because something is heard in it ({", ".join(ev) or "loud sound"}). Add "keep_pause": {{"w{i}": 0.3}} to shorten it'); continue
                    un = float(ed.active[ed.i(w['e'] + .1):max(ed.i(w['e'] + .1), ed.i(n['s'] - .05))].sum() * cce.HOP_S)
                    if un > .16 and i not in keep_gap and not B.get('trim_live'):
                        notes.append(f'{bid}: kept the {g:.1f}s after w{i} "{w["w"]}" ({cce.tc(w["e"])}-{cce.tc(n["s"])}): somebody makes a sound there that the transcript does not have. Look, then use "keep_pause" or "trim_live" if it can go'); continue
                    if S.motion(w['e'], n['s']) > 12 and g > .8 and i not in keep_gap: notes.append(f'{bid}: removed {g - lim:.1f}s after w{i} "{w["w"]}" but the picture moves a lot there. Look at it: action may be worth keeping')
                    tl = max(.07, lim * .6); hd = max(.045, lim - tl)
                    segs.append(dict(beat=bid, role=role, src=name, i=cur, o=w['e'] + tl, first=first, last=i, g_in=g_in, g_out='clean', d_in=d_in, d_out=60.0)); cur, g_in, d_in, first = n['s'] - hd, 'clean', 60.0, i + 1
                last_run = ri == len(runs) - 1
                if last_run and joined(plan, bi, 1) and S.words[R[-1]].get('glue') and not B.get('hold') and not B.get('until'): o, g_out, d_out = S.words[R[-1]]['e'], 'clean', 60.0      # the next beat goes straight on: no cut here
                else: o, g_out, d_out = out_edge(S, ed, R[-1], TAIL[pace] if last_run else .06)
                if last_run and (B.get('hold') or B.get('until')):
                    lw = S.words[R[-1]]; want = max(lw['s'] + .15, float(B['until'])) if B.get('until') else lw['e'] + float(B['hold']); q = [w for w in S.words[R[-1] + 1:] if w['s'] < want]
                    if want < lw['e']: lw['e'] = round(want, 3)      # laughter often sticks to the last word: the chosen frame decides
                    o = min(S.m['duration'], want) if not q else q[0]['s'] - .02
                    if q: notes.append(f'{bid}: hold shortened to {o - S.words[R[-1]]["e"]:.1f}s, "{q[0]["w"]}" (w{R[-1] + 1}) is spoken there')
                    g_out = 'clean' if not S.words[R[-1]].get('glue') or not q else g_out
                segs.append(dict(beat=bid, role=role, src=name, i=cur, o=o, first=first, last=R[-1], g_in=g_in, g_out=g_out, d_in=d_in, d_out=d_out))
        elif 'time' in B:
            a, b = [float(v) for v in B['time']]; b = min(b, S.m['duration']); ed, raw = S.measure(a - .5, b + .5)
            ws = [i for i, w in enumerate(S.words) if w['e'] > a + .02 and w['s'] < b - .02]; g_in = g_out = 'clean'
            if B.get('exact'): pass      # screams and noise: the picture decides
            elif ws and S.words[ws[0]]['s'] < a - .02:      # starts inside a word: move to a safe edge
                w = S.words[ws[0]]; a2 = in_edge(S, ed, ws[0], .05)[0] if a - w['s'] < (w['e'] - w['s']) / 2 else w['e'] + .015
                notes.append(f'{bid}: start moved {a:.2f} -> {a2:.2f}, it was inside "{w["w"]}"'); ws = ws if a2 <= w['s'] else ws[1:]; a = a2
            if ws and S.words[ws[-1]]['e'] > b + .02 and not B.get('exact'):
                w = S.words[ws[-1]]; b2, g_out, _ = out_edge(S, ed, ws[-1], .08) if b - w['s'] > (w['e'] - w['s']) / 2 else (w['s'] - .015, 'clean', 0)
                notes.append(f'{bid}: end moved {b:.2f} -> {b2:.2f}, it was inside "{w["w"]}"'); ws = ws if b2 >= w['e'] - .01 else ws[:-1]; b = b2
            for c in [] if B.get('exact') else S.P['shots']:      # don't start or end on a few frames of another camera angle
                if .01 < c - a < .25 and (not ws or c <= S.words[ws[0]]['s'] - .02): a = c
                if .01 < b - c < .25 and (not ws or c >= S.words[ws[-1]]['e'] + .02): b = c
            if b - a < .1: cce.die(f'beat {bid}: {B["time"][0]}-{B["time"][1]} sits inside spoken words, nothing whole is left. Name the words with "say", take a longer time, or add "exact": true if the picture decides')
            segs.append(dict(beat=bid, role=role, src=name, i=a, o=b, first=ws[0] if ws else None, last=ws[-1] if ws else None, g_in=g_in, g_out=g_out, d_in=60.0, d_out=60.0, timed=True))
        else: cce.die(f'beat {bid}: needs "say" (words) or "time" (seconds)')
        for q in segs:
            if q['beat'] == bid: q['opt'] = {k: v for k, v in B.items() if k in ('zoom', 'layout', 'focus', 'speed', 'gain', 'mute', 'sound_first', 'picture_first', 'freeze', 'mirror', 'push', 'prefer')}
    # merge neighbours that are really one continuous take
    M = []
    for q in segs:
        if M and M[-1]['src'] == q['src'] and 0 <= q['i'] - M[-1]['o'] < .012 and M[-1]['opt'] == q['opt'] and M[-1]['last'] is not None and q['first'] is not None and not q['opt'].get('speed'): M[-1].update(o=q['o'], last=q['last'], g_out=q['g_out'], d_out=q['d_out'])
        else: M.append(q)
    for p, q in zip(M, M[1:]):   # next beat carries straight on in the same take: never replay or skip those few frames
        if p['src'] != q['src'] or abs(q['i'] - p['o']) >= .6 or q['o'] <= p['o'] + .1: continue
        nxt = p['last'] is not None and q['first'] == p['last'] + 1
        if q['i'] < p['o'] or p['last'] is None or q['first'] is None or (nxt and (q['i'] - p['o'] < .12 or src[p['src']].words[p['last']].get('glue'))): q['i'] = p['o']; q['g_in'] = p['g_out'] = 'clean'; q['through'] = True
    return M, src, notes, probs


def similar(a, b): return difflib.SequenceMatcher(None, cce.plain(a), cce.plain(b)).ratio()


def listen(q, S):
    """hear the segment the way the viewer will: does it start and end on whole words?"""
    if q['first'] is None or q.get('timed') or not S.m['audio']: return []
    key = ('ear', round(q['i'], 3), round(q['o'], 3), q['first'], q['last'])
    if key in S.memo: return S.memo[key]
    lang = S.m.get('lang', 'en'); out = []; W = S.words; d = min(q['o'], W[q['last']]['e'] + .3) - q['i']; x = cce.pcm(S.m['path'], cce.SR, 1, q['i'], d)
    x[:80] *= np.linspace(0, 1, 80); x[-80:] *= np.linspace(1, 0, 80)
    n = 3.2
    first, last = W[q['first']]['w'], W[q['last']]['w']
    ha = cce._decode(x[:int(n * cce.SR)], lang) if d > n else cce._decode(x, lang); hb = cce._decode(x[-int(n * cce.SR):], lang) if d > n else ha
    if not ha or max(similar(first, w['w']) for w in ha[:2]) < .55: out.append(('start', first, ' '.join(w['w'] for w in ha[:3]) or '(nothing)'))
    if not hb or max(similar(last, w['w']) for w in hb[-2:]) < .55: out.append(('end', last, ' '.join(w['w'] for w in hb[-3:]) or '(nothing)'))
    S.memo[key] = out; return out


def trims(S, a, b):
    """things a human would probably cut inside the chosen words"""
    W = S.words; out = []; t = [cce.plain(w['w']) for w in W]; i = a
    while i <= b:
        if t[i] in FILLER: out.append(f'w{i} "{W[i]["w"]}" (filler)')
        for n in (7, 6, 5, 4, 3, 2):
            if i + 2 * n - 1 <= b and t[i:i + n] == t[i + n:i + 2 * n]: out.append(f'w{i}-w{i + n - 1} "{" ".join(w["w"] for w in W[i:i + n])}" (said twice in a row: keep both only if the repeat is funny)'); i += n - 1; break
        i += 1
    return out


def moved(plan, src, old):
    """the analysis was run again and word numbers shifted: say so, and find each line's new place"""
    if not old: return []
    out = []; was = old.get('beat_text', {}); hs = old.get('words_id', {})
    for bi, B in enumerate(plan['beats']):
        bid = B.get('id') or f'{bi + 1}_{B.get("role", "beat")}'; n = B.get('src') or plan.get('src'); o = was.get(bid)
        if not o or 'say' not in B or o['say'] != B['say'] or o['src'] != n or hs.get(n) == src[n].wid: continue
        a, b = wr(B['say']); W = [cce.plain(w['w']) for w in src[n].words]; T = [cce.plain(t) for t in o['text']]
        if W[a:b + 1] == T: continue
        L = len(T); best = max(range(0, max(1, len(W) - L + 1)), key=lambda k: sum(x == y for x, y in zip(W[k:k + L], T)) - abs(k - a) * .001); ok = sum(x == y for x, y in zip(W[best:best + L], T)) / max(1, L)
        out.append(f'{bid}: word numbers moved since the last cut (the analysis was run again). {B["say"]} was "{" ".join(o["text"][:7])}..." and is now "{" ".join(w["w"] for w in src[n].words[a:a + 7])}...".' + (f' The old line is now w{best}-w{best + L - 1}' if ok > .7 else ' Find the line again in story.md'))
    if out: out.append('Other word numbers in the plan (fix, punch, sfx, title "until", keep_pause, cut) moved by the same amount')
    return out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('plan'); ap.add_argument('--out'); ap.add_argument('--no-listen', action='store_true'); a = ap.parse_args()
    plan = cce.jload(a.plan); base = os.path.dirname(os.path.abspath(a.plan)); dest = a.out or os.path.join(base, 'cuts.json'); old = cce.jload(dest) if os.path.exists(dest) else None
    segs, src, notes, probs = build(plan, base, not a.no_listen); shift = moved(plan, src, old if old and old.get('plan') == os.path.abspath(a.plan) else None)
    fps = float(plan.get('fps', 30)); T = 0.0; out = []; joins = []; sheet = []; talk = 0.0
    for k, q in enumerate(segs):
        S = src[q['src']]; sp = float(q['opt'].get('speed', 1)); d = (q['o'] - q['i']) / sp; ws = []
        if q['first'] is not None:
            for i in range(q['first'], q['last'] + 1):
                w = S.words[i]; s0, e0 = max(w['s'], q['i']), min(w['e'], q['o'])
                if e0 > s0: ws.append(dict(i=i, w=w['w'], ss=round(w['s'], 3), se=round(min(w['e'], S.m['duration']), 3), s=round(T + (s0 - q['i']) / sp, 3), e=round(T + (e0 - q['i']) / sp, 3), spk=w.get('spk'), lp=w.get('lp', 0))); talk += (e0 - s0) / sp
        if q.get('timed'):      # chosen by the picture: the words in it are a bonus, not a promise
            for w in ws: w['ss'], w['se'] = max(w['ss'], round(q['i'], 3)), min(w['se'], round(q['o'], 3))
        if ws and q['g_out'] != 'clean' and ws[-1]['i'] == q['last']: ws[-1]['se'] = round(min(ws[-1]['se'], q['o']), 3)      # mid-breath: the edge found by listening is where the word ends
        if ws and q['g_in'] != 'clean' and ws[0]['i'] == q['first']: ws[0]['ss'] = round(max(ws[0]['ss'], q['i']), 3)
        if out:
            p = segs[k - 1]; same = p['src'] == q['src'] and not any(min(p['o'], q['i']) <= c <= max(p['o'], q['i']) for c in S.P['shots']) and abs(q['i'] - p['o']) < 45
            joins.append(dict(t=round(T, 3), kind='through' if q.get('through') else 'jump' if same else 'cut', left=(src[p['src']].words[p['last']]['w'] if p['last'] is not None else None), right=ws[0]['w'] if ws else None,
                              grade=max((p['g_out'], q['g_in']), key=['clean', 'tight', 'risky'].index), skipped=round(q['i'] - p['o'], 2) if p['src'] == q['src'] else None))
        flag = []; ear = {side: (want, got) for side, want, got in listen(q, S)} if not a.no_listen and S.m.get('lang', 'en') in cce.TIMED else {}
        for side, g, wi in (('start', q['g_in'], q['first']), ('end', q['g_out'], q['last'])):
            off = f', and it sounds like "{ear[side][1]}" instead of "{ear[side][0]}"' if side in ear else ''; near = clean_near(S, wi, 'out' if side == 'end' else 'in', 8 if g == 'risky' or off else 3) if g != 'clean' else ''
            if g == 'risky': flag.append(f'{side} is RISKY: "{S.words[wi]["w"]}" ' + ('runs into its neighbour' if S.m.get('lang', 'en') in cce.TIMED else 'sits inside a phrase, and in this language only phrase edges are measured') + f'{off}. Cleaner: {near or "none close"}')
            elif g == 'tight': flag.append(f'{side} is tight (no gap, cut in the dip between words{off}).' + (f' Clean edge nearby: {near}' if near else ''))
            elif off: flag.append(f'{side}: expected "{ear[side][0]}", heard "{ear[side][1]}". Loud rooms fool the listener: look at it, or move the edge')
        out.append(dict(beat=q['beat'], role=q['role'], src=q['src'], path=S.m['path'], **{'in': round(q['i'], 4), 'out': round(q['o'], 4)}, t0=round(T, 4), t1=round(T + d, 4), words=ws, grade=[q['g_in'], q['g_out']], flags=flag, opt=q['opt'], timed=bool(q.get('timed'))))
        sheet.append(f'{T:6.2f}  {q["beat"]:<14.14} {q["src"]:<14.14} {cce.tc(q["i"])}-{cce.tc(q["o"])} ({d:4.1f}s)  ' + (' '.join(w['w'] for w in ws) if ws else '[no words]')); sheet += [f'          ! {f}' for f in flag]
        T += d
    for k, s in enumerate(out):      # a picture nobody can take in
        d = s['t1'] - s['t0']; L, R = joins[k - 1]['kind'] if k else 'cut', joins[k]['kind'] if k < len(joins) else 'cut'
        if d < .34 and L == R == 'cut': notes.append(f'{s["beat"]}: only {d:.2f}s long, the picture just flashes by. Give it more words, use "hold", or put a cutaway over it')
    for B in plan['beats']:
        if 'say' in B:
            p, q = wr(B['say']); S = src[B.get('src') or plan.get('src')]; gone = set()
            for c in B.get('cut', []): x, y = wr(c); gone |= set(range(x, y + 1))
            tr = [t for t in trims(S, p, q) if wr(t.split(' ')[0])[0] not in gone]
            if tr: notes.append(f'{B.get("id") or B.get("role")}: could also trim ' + '; '.join(tr[:4]))
    risky = sum('risky' in s['grade'] for s in out); res = dict(name=plan.get('name', 'clip'), fps=fps, duration=round(T, 3), segs=out, joins=joins, notes=notes, plan=os.path.abspath(a.plan), words_id={n: S.wid for n, S in src.items()},
               beat_text={(B.get('id') or f'{bi + 1}_{B.get("role", "beat")}'): dict(say=B['say'], src=B.get('src') or plan.get('src'), text=[w['w'] for w in src[B.get('src') or plan.get('src')].words[wr(B['say'])[0]:wr(B['say'])[1] + 1]]) for bi, B in enumerate(plan['beats']) if 'say' in B})
    for S in src.values(): S.save()
    if shift and old: res['beat_text'] = old.get('beat_text', {}); res['words_id'] = old.get('words_id', {})     # keep warning until the plan is fixed
    cce.jdump(res, dest)
    print('\n'.join(sheet)); print(f'\n{T:.1f}s, {len(out)} pieces, {len(joins)} joins ({sum(j["grade"] == "clean" for j in joins)} clean, {sum(j["grade"] == "tight" for j in joins)} tight, {risky} risky), talking {talk / max(.1, T):.0%} of the time')
    if notes: print('\nNotes:\n- ' + '\n- '.join(notes))
    if shift: print('\nSTOP, the plan points at the wrong words:\n- ' + '\n- '.join(shift))
    if risky: print('\nFix the RISKY edges before rendering: take one of the cleaner word edges offered above.')
    print(f'\n-> {dest}')


if __name__ == '__main__': main()
