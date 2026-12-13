"""Jynxzi x Post Malone / First-Person (Reach campaign) -> same Speed Edit x deagzzz look as the Fortnite sp1-sp4 edits.
Source = Jynxzi's Twitch VOD 2955962691 (only 2:42:00-4:50:00, the campaign's allowed window), 1920x1080 -> 30 fps keyframed.
Layout: split screen, Jynxzi's facecam (bottom-left cut-out on stream) on top, the game / Post Malone skin below.
No stream logos in frame (Twitch/YouTube badge top-left and chat top-right are cropped out)."""
from sp_common import *
BASE_JX = dict(BASE, SRC_W=1920, SRC_H=1080, VH=1080)
CAM = (0, 570, 600, 970)


def jsplit(game=(330, 180, 1410, 900), cam=CAM):
    return dict(top=dict(x0=cam[0], y0=cam[1], x1=cam[2], y1=cam[3], zoom=1.0, push=0.03),
                bot=dict(x0=game[0], y0=game[1], x1=game[2], y1=game[3], zoom=1.0, push=0.02),
                ratio=0.50, bar=10, barColor='#ffffff')


def jseg(a, b, sp, fx=None, **kw):
    kw.setdefault('zoom', 0.0)
    return dict(aud=[(a, b)], nosnap=True, split=sp, float=False, fx=fx or [], v=[('sync', 960, 540, Z_FULL_GAME, None)], **kw)


def jending(t, emos, text, cx=275, cy=790, z=2.3, dur=2.90, wash=None):
    e = ending(t, cx, cy, emos, text, dur=dur, wash=wash)
    e['v'] = [(t, cx, cy, z, None, cx)]
    return e
