"""BYB x Trevor Lawrence -> deagzzz / iShowSpeed Speed Edit look (same pipeline as the Jynxzi / CORE edits).
Source = BYB table footage 1920x1080 -> 30 fps keyframed, FULL frame (no split): 3:4 crop on whoever talks.
z 0.75 = widest that fills the 3:4 (810x1080 source px), 1.0 = medium, 1.2+ = close."""
from sp_common import *
BASE_BZ = dict(BASE, SRC_W=1920, SRC_H=1080, VH=1080)


def F(a, b, cams, fx=None, **kw):
    """cams = [(cx, cy, z, len_or_None), ...] cut inside the segment, lips stay in sync."""
    kw.setdefault('zoom', 0.0)
    return dict(aud=[(a, b)], nosnap=True, float=False, fx=fx or [], v=[('sync', cx, cy, z, ln) for cx, cy, z, ln in cams], **kw)


def bend(t, emos, text, cx=990, cy=470, z=2.3, dur=2.90):
    e = ending(t, cx, cy, emos, text, dur=dur)
    e['v'] = [(t, cx, cy, z, None, cx)]
    return e
