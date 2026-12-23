"""Clix x BWW flows. A spec lists its cuts as pieces of the stream; build.py makes one source file per video from them.
PIECES = [(hq file, start, end, gamma, cams, words), ...]   times = seconds inside the hq file, cams = [(t, (cx, cy, h), ease)], words = [(t, 'word'), ...]"""
PAD = 0.6
def setup(name, PIECES):
    off = 0.0; O = []
    for p in PIECES: O.append(off - (p[1] - PAD)); off += round((p[2] - p[1] + 2 * PAD) * 30 + .499) / 30
    T = lambda i, t: round(t + O[i], 4)
    segs = [dict(s0=T(i, p[1]), s1=T(i, p[2]), cams=[(T(i, c[0]), c[1], c[2]) for c in p[4]]) for i, p in enumerate(PIECES)]
    return T, segs
