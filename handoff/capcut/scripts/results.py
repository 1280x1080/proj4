"""Results log: what did we plan, what did the feed say, which rules hold?

  python3 results.py add results.csv story.json --video NAME [--channel X] [--date 2026-12-27]     one row per finished video
  python3 results.py stats results.csv NAME --views 12000 [--stayed 71] [--viewed 88] [--likes 300] [--comments 12] [--note "..."]
  python3 results.py report results.csv                                                             compares inside each channel

stayed = "stayed to watch" in YouTube Studio (old name: viewed vs swiped away), viewed = average percentage viewed."""
import argparse, collections, csv, datetime, json, os, statistics as st, sys
COL = ['date', 'video', 'channel', 'campaign', 'shape', 'hook_pattern', 'title', 'length_s', 'payoff_s', 'effects', 'adds', 'expected_quote', 'views', 'stayed_pct', 'viewed_pct', 'likes', 'comments', 'note']


def read(p): return list(csv.DictReader(open(p, encoding='utf8'))) if os.path.exists(p) else []
def write(p, R):
    with open(p, 'w', newline='', encoding='utf8') as f: w = csv.DictWriter(f, COL, lineterminator='\n'); w.writeheader(); w.writerows([{k: r.get(k, '') for k in COL} for r in R])
def num(v):
    try: return float(str(v).replace(',', '').rstrip('%'))
    except ValueError: return None


def report(R):
    n_all = 0
    for ch, Q in sorted(collections.defaultdict(list, {c: [r for r in R if r['channel'] == c] for c in {r['channel'] for r in R}}).items()):
        D = [r for r in Q if num(r['views']) is not None]; n_all += len(D); print(f'\n## {ch or "(no channel)"}: {len(Q)} videos, {len(D)} with numbers')
        if len(D) < 2: print('  nothing to compare yet'); continue
        base = st.median(num(r['views']) for r in D) or 1
        for r in sorted(D, key=lambda r: -num(r['views'])):
            s, v = num(r['stayed_pct']), num(r['viewed_pct']); why = []
            if s is not None and s < 60: why.append(f'only {s:.0f} % stayed: first second and moment are the problem, not the edit in the middle')
            if s is not None and s >= 70 and v is not None and v < 70: why.append(f'{s:.0f} % stayed but only {v:.0f} % of the video was watched: a hole in the middle or a late ending. Read the curve for the second')
            if v is not None and v >= 95: why.append('watched to the end: keep this shape')
            print(f'  {num(r["views"]) / base:5.1f}x  {r["video"][:44]:44s} {r["shape"][:26]:26s} {r["hook_pattern"][:26]:26s} {"; ".join(why)}')
        if len(D) < 10: print('  fewer than 10 videos with numbers: too early for a rule'); continue
        for k in ('shape', 'hook_pattern'):
            G = collections.defaultdict(list); [G[r[k]].append(num(r['views']) / base) for r in D if r[k]]
            for g, v in sorted(G.items(), key=lambda z: -st.median(z[1])):
                if len(v) >= 3: print(f'  {k} "{g}": {st.median(v):.1f}x in {len(v)} videos' + ('  -> write it into references/results-log.md as a rule' if st.median(v) >= 1.5 else '  -> use it less' if st.median(v) <= .6 else ''))
        for name, f in (('payoff in the last quarter', lambda r: num(r['payoff_s']) / num(r['length_s']) >= .75), ('20 s or shorter', lambda r: num(r['length_s']) <= 20)):
            a = [num(r['views']) / base for r in D if num(r['length_s']) and num(r['payoff_s']) and f(r)]; b = [num(r['views']) / base for r in D if num(r['length_s']) and num(r['payoff_s']) and not f(r)]
            if len(a) >= 3 and len(b) >= 3: print(f'  {name}: {st.median(a):.1f}x against {st.median(b):.1f}x')
    if not n_all: print('\nNo numbers yet. Ask for the stats 2 to 7 days after posting.')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); s = ap.add_subparsers(dest='cmd', required=True)
    a = s.add_parser('add'); a.add_argument('csv'); a.add_argument('story'); a.add_argument('--video', required=True); a.add_argument('--channel', default=''); a.add_argument('--date', default=datetime.date.today().isoformat())
    t = s.add_parser('stats'); t.add_argument('csv'); t.add_argument('video'); [t.add_argument('--' + k) for k in ('views', 'stayed', 'viewed', 'likes', 'comments', 'note')]
    r = s.add_parser('report'); r.add_argument('csv'); q = ap.parse_args(); R = read(q.csv)
    if q.cmd == 'add':
        d = json.load(open(q.story, encoding='utf8')); ti = d.get('title', ''); A = (d.get('angles') or [{}]); p = A[min(int(d.get('picked') or 0), len(A) - 1)]
        row = dict(date=q.date, video=q.video, channel=q.channel, campaign=d.get('campaign', ''), shape=d.get('shape', ''), hook_pattern=p.get('pattern', ''), title=ti if isinstance(ti, str) else ' / '.join(ti), length_s=d['beats'][-1]['t'][1], payoff_s=d['payoff']['t'], effects=len(d.get('effects', [])), adds=d.get('adds', ''), expected_quote=d.get('quote', ''))
        R = [x for x in R if x['video'] != q.video] + [row]; write(q.csv, R); print(f'{q.video}: added ({len(R)} rows)')
    elif q.cmd == 'stats':
        H = [x for x in R if x['video'] == q.video] or [x for x in R if q.video.lower() in x['video'].lower()]
        if len(H) != 1: sys.exit(f'{len(H)} rows fit "{q.video}": ' + ', '.join(x['video'] for x in R))
        for k, c in (('views', 'views'), ('stayed', 'stayed_pct'), ('viewed', 'viewed_pct'), ('likes', 'likes'), ('comments', 'comments'), ('note', 'note')):
            if getattr(q, k) is not None: H[0][c] = getattr(q, k)
        write(q.csv, R); print('saved. Now: results.py report'); report([x for x in R if x['channel'] == H[0]['channel']])
    else: report(R)


if __name__ == '__main__': main()
