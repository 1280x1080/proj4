"""Find where a song drops, so the drop can sit on the payoff.

  python3 scripts/song.py song.mp3        -> times where the bass comes back after a gap, strongest first
Use one as "drop_in_song" in the plan's music block, with "drop_at" on the payoff moment."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cce


def drops(path, n=10):
    x = cce.pcm(path); h = 800; k = len(x) // h
    if k < 40: return []
    F = np.abs(np.fft.rfft(x[:k * h].reshape(k, h) * np.hanning(h), axis=1)); lo = 20 * np.log10(F[:, 1:8].mean(1) + 1e-5); lo = np.maximum(lo, lo.max() - 45); al = cce.env_db(x, win=1600, hop=h)[:k]; out = []
    for i in range(12, k - 24): out.append((i * h / cce.SR, float(lo[i:i + 20].mean() - lo[i - 10:i].mean() + .4 * (al[i:i + 20].mean() - al[i - 10:i].mean()))))
    pick = []
    for t, v in sorted(out, key=lambda q: -q[1]):
        if v < 5 or len(pick) >= n: break
        if all(abs(t - p[0]) > 2 for p in pick): pick.append((t, v))
    return pick


if __name__ == '__main__':
    for f in sys.argv[1:]:
        d = drops(f); m = max([v for _, v in d] or [1]); print(f'{os.path.basename(f)}  ({cce.tc(cce.probe(f)["duration"])})')
        print('\n'.join(f'   {t:7.2f}s  {"#" * max(1, int(20 * v / m))}' for t, v in d) or '   no clear drop: use it as a quiet bed')
