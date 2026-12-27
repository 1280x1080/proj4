"""Hand the safe cuts to a style builder the user already has, so the look stays theirs and the cuts stay clean.

  python3 scripts/export_style.py cuts.json --style streamer_half --out edit/spec.json     (STREAMER_HALF.md renderer)
  python3 scripts/export_style.py cuts.json --style me_editing --out edit/clip             (tools/xs builders in the me-editing repo)
  python3 scripts/export_style.py cuts.json --style plain --out edit/segments.json         (any other tool: in, out, words)

Crops come from "regions" in the plan ("cam", "game" as fractions x0,y0,x1,y1). Word times written here are the measured ones,
so captions land on the word. Never re-time or re-snap these ranges in the other tool."""
import argparse, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cce
from render import Clock, fixes


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('cuts'); ap.add_argument('--style', required=True, choices=['streamer_half', 'me_editing', 'plain']); ap.add_argument('--out', required=True); ap.add_argument('--second', help='streamer_half: second recording for the bottom half'); ap.add_argument('--offset', type=float, default=0.0)
    a = ap.parse_args(); C = cce.jload(a.cuts); plan = cce.jload(C['plan']); base = os.path.dirname(C['plan']); work = plan.get('work', 'work'); work = work if os.path.isabs(work) else os.path.join(base, work)
    if any(float(s['opt'].get('speed', 1)) != 1 for s in C['segs']): print('! "speed" is ignored by this export: set it in the style builder')
    # one entry per continuous range; joins that simply carry on are merged
    R = []
    for s in C['segs']:
        if R and R[-1]['src'] == s['src'] and abs(R[-1]['out'] - s['in']) < .002 and (R[-1]['role'] == 'hook') == (s['role'] == 'hook'): R[-1]['out'] = s['out']
        else: R.append({'src': s['src'], 'path': s['path'], 'in': s['in'], 'out': s['out'], 'beat': s['beat'], 'role': s['role']})
        s['_r'] = len(R) - 1
    clk = Clock(C)
    def source_time(v):
        t = clk.at(v); s = next((q for q in C['segs'] if q['t0'] - .001 <= t < q['t1']), C['segs'][-1]); return round(s['in'] + t - s['t0'], 3), s['_r']
    cap = plan.get('captions', {}); cap = cap if isinstance(cap, dict) else {}; tx = {(w['src'], w['i']): w['text'] for w in fixes(cap, C)}; srcs = sorted({r['src'] for r in R}); W = {}
    for n in srcs:
        words = cce.jload(os.path.join(work, n, 'words.json')); used = {w['i']: (s, w) for s in C['segs'] if s['src'] == n for w in s['words']}; out = []
        for i, w in enumerate(words):
            if i in used: s, q = used[i]; out.append([round(s['in'] + q['s'] - s['t0'], 3), round(s['in'] + q['e'] - s['t0'], 3), tx.get((n, i), w['w'])])
            else: out.append([w['s'], w['e'], w['w']])
        W[n] = out
    d = os.path.dirname(os.path.abspath(a.out)); os.makedirs(d, exist_ok=True)
    if a.style == 'plain': cce.jdump(dict(ranges=R, words=W), a.out); print('->', a.out); return
    if len(srcs) > 1: cce.die(f'{a.style} builds from one recording, this edit uses {len(srcs)}: {", ".join(srcs)}. Use render.py, or join them first')
    n = srcs[0]; m = cce.jload(os.path.join(work, n, 'meta.json')); reg = plan.get('regions', {}).get(n, {})
    def px(b): x0, y0, x1, y1 = b; return [round(x0 * m['w']), round(y0 * m['h']), round((x1 - x0) * m['w']), round((y1 - y0) * m['h'])]
    if a.style == 'streamer_half':
        if not reg.get('cam') or not (reg.get('game') or a.second): cce.die('needs regions.cam and regions.game in the plan (read them off look.py --still)')
        two = bool(a.second); f = os.path.basename(m['path']); t = plan.get('title', {}); t = t if isinstance(t, dict) else {'text': t}
        wf = os.path.splitext(a.out)[0] + '.words.json'; cce.jdump(W[n], wf, 0)
        spec = dict(out=plan.get('name', 'clip') + '.mp4', assets=[os.path.dirname(m['path'])] + plan.get('assets', []), split=960 if two else 800, top=dict(file=f, crop=px(reg['cam'])),
                    bottom=dict(file=os.path.basename(a.second), crop=px(reg.get('second', reg.get('game', [0, 0, 1, 1]))), offset=a.offset) if two else dict(file=f, crop=px(reg['game'])),
                    segments=[[round(r['in'], 3), round(r['out'], 3)] for r in R], zooms=[], words=os.path.basename(wf), names=plan.get('names', []), title=t.get('lines', ['LINE ONE IN 3-5 WORDS', '%Name does the *thing {1f62d}']), caption_y=835 if two else 1060, seed=7,
                    music=dict(file='Ts Pmo.mp3', start=0, level=-11), opening_sfx='akward sfx.mp3', events=[])
        for e in plan.get('sfx', []):      # sounds placed in the plan become events; "flash": green / red / purple adds the colour
            at, k = source_time(e['at']); ev = dict(at=at, seg=k, sfx=os.path.basename(e['file']), level=e.get('gain', -6))
            if e.get('dur'): ev['length'] = e['dur']
            if e.get('flash'): ev['flash'] = e['flash']
            spec['events'].append(ev); d_ = os.path.dirname(os.path.join(base, e['file'])); spec['assets'] += [d_] if d_ not in spec['assets'] else []
        for p_ in plan.get('punch', [])[:2]:
            at, _ = source_time(p_['at']); x, y, w, h = spec['bottom' if p_.get('half') == 'bottom' else 'top']['crop']; k = 1 / float(p_.get('to', 1.2)); spec['zooms'].append(dict(half=p_.get('half', 'top'), crop=[round(x + w * (1 - k) / 2), round(y + h * (1 - k) * .4), round(w * k), round(h * k)], **{'from': at, 'to': round(at + float(p_.get('dur', 1.2)), 2)}))
        if len(R) < 2: print('! this style needs a hook segment and a story: give the first beat "role": "hook"')
        cce.jdump(spec, a.out); print(f'-> {a.out}\n   {len(R)} segments, {sum(r["out"] - r["in"] for r in R) / 1.05:.1f}s at 1.05x. First segment = hook.' + ('' if t.get('lines') else '\n   Still to write: "title" (two lines) and "events" (sounds and flashes)'))
    else:
        wf = a.out + '.words.json'; seg, cur = [], []
        for w in W[n]:
            cur.append(w)
            if w[2][-1:] in '.?!' or len(cur) > 14: seg.append(cur); cur = []
        if cur: seg.append(cur)
        cce.jdump([dict(s=c[0][0], e=c[-1][1], t=' '.join(w[2] for w in c), w=[[w[0], w[1], ' ' + w[2]] for w in c]) for c in seg], wf, None)
        rg = ', '.join(f"({r['in']:.3f}, {r['out']:.3f}, 'keep')" for r in R); py = a.out + '.ranges.py'
        open(py, 'w').write(f'"""{plan.get("name", "clip")}: ranges measured by campaign-clip-editor. Already safe on both edges, so they are \'keep\' / nosnap=True: do not pad or re-snap."""\nSRC = {m["path"]!r}\nRANGES = [{rg}]\n# _jy.make(globals(), NAME, CLIP, RANGES, hook, end_text, ...)            words file: {os.path.basename(wf)} (copy to footage/jynx/<clip>.words.json)\n# build_xsf project: SEGS = [dict(aud=[(a, b)], nosnap=True, v=[(\'sync\', CX, CY, Z, None)]) for a, b, _ in RANGES], WORDS = [({os.path.basename(wf)!r}, 0.0)]\n'); print('->', wf, py)


if __name__ == '__main__': main()
