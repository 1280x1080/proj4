"""BYB x Trevor Lawrence -> deagzzz / iShowSpeed Speed Edit look (same pipeline as the Jynxzi / CORE edits).
Source = BYB table footage 1920x1080 -> 30 fps keyframed, FULL frame (no split): 3:4 crop on whoever talks.
z 0.75 = widest that fills the 3:4 (810x1080 source px), 1.0 = medium, 1.2+ = close."""
from sp_common import *
BASE_BZ = dict(BASE, SRC_W=1920, SRC_H=1080, VH=1080, CAP_Y=1290)   # user 2026-12-18: captions under the faces, never on the person's face


def F(a, b, cams, fx=None, **kw):
    """cams = [(cx, cy, z, len_or_None), ...] cut inside the segment, lips stay in sync."""
    kw.setdefault('zoom', 0.0)
    return dict(aud=[(a, b)], nosnap=True, float=False, fx=fx or [], v=[('sync', cx, cy, z, ln) for cx, cy, z, ln in cams], **kw)


def bend(t, emos, text, cx=990, cy=470, z=2.3, dur=2.90):
    e = ending(t, cx, cy, emos, text, dur=dur)
    e['v'] = [(t, cx, cy, z, None, cx)]
    for x in e['fx']:
        if x['kind'] == 'deagend_text': x['y'] = 1240   # ending *TEXT* under the face
    return e


# ---- v2 (user 2026-12-18): BYB resources (songs / sfx / pop-up images), not only the speed pack ----
B_ = 'public/xs/sfx/byb/'
B_AWK = B_ + 'akward_sfx.mp3'; B_TYPE = B_ + 'typing_2_sfx.mp3'; B_POP = B_ + 'pop_7e9Is8L.mp3'; B_DING = B_ + 'ding_sfx.mp3'
B_SHOCK = B_ + 'shock_sfx.mp3'; B_LOAD = B_ + 'loading-meme.mp3'; B_SWOOSH = B_ + 'swoosh-sound-effects.mp3'; B_MONEY = B_ + 'money_sfx.mp3'
B_HUH = B_ + 'ceeday-huh-sound-effect__1_.mp3'; B_RIZZ = B_ + 'rizz_sfx.mp3'; B_WOW = B_ + 'anime-wow-sound-effect.mp3'; B_AWW = B_ + 'studio-audience-awwww-sound-fx.mp3'
B_FAHH = B_ + 'fahhh_sfx.mp3'; B_SUS = B_ + 'sudden-suspense-sound-effect.mp3'; B_HIT = B_ + 'minecraft_hit_soundmp3converter.mp3'
IMG = 'xs/byb_img/'


def img(at, dur, name, size=360, y=1330, mode='swoosh'):   # BYB EDITING RESOURCES pop-up (png), drawn behind the text
    size = min(720, int(size * 1.6))   # user 2026-12-18: bigger pop-ups
    return dict(kind='emoji', at=at, dur=dur, src=IMG + name + '.png', size=size, x=540, y=1260, mode=mode)


def intro(at=0.15, dur=2.5, x=540, y=1000, ax=880, ay=760, arot=-165, color='#28ebe1'):
    """Trevor intro: dark corners except him (spotlight), Whop curved red arrow w/ white outline, typed TREVOR LAWRENCE with a moving white shine.
    Use on a segment framed on Trevor with zoom=0.22 (smooth ease-in push)."""
    return [dict(kind='spotlight', at=at, dur=dur, x=x, y=y, rx=380, ry=640, dim=0.66, feather=50),
            dict(kind='arrow', at=at + 0.10, dur=dur - 0.10, x=ax, y=ay, rot=arot, size=230, angle=-38, color='#ee1b24'),
            dict(kind='action', at=at + 0.10, dur=dur - 0.10, text='\u201cTREVOR LAWRENCE\u201d', preset='deagzzz_name_light_glow', color=color, size=64, y=1490)]


def intro_sfx(seg, at=0.15):
    return [sfx(B_SWOOSH, seg, at, 0.30), sfx(B_POP, seg, at + 0.10, 0.36), sfx(B_TYPE, seg, at + 0.10, 0.32, 1.1)]


def byb_music(g, song, start, rel_db=-7.0):
    g['MUSIC'] = dict(src='public/music/byb/' + song, start=start, rate=1.0, rel_db=rel_db, fade_out=0.45)


def name(at, dur, text, color='#28ebe1', y=1490, size=60):   # any name said on screen: typed, curly quotes, name_light_glow (+ TYPING 2 sfx)
    return dict(kind='action', at=at, dur=dur, text='\u201c' + text + '\u201d', preset='deagzzz_name_light_glow', color=color, size=size, y=y)


# ---- campaign touch (BYB_EDITING_GUIDELINE refs, user 2026-12-18 "review whole BYB") ----
def GF(at, d=0.25):   # green flash: payoff word, money words, good pop-ups (pair: cash / ding / akward / correct)
    return dict(kind='flash', at=at, dur=d, color='#16f014', intensity=0.70)


def RF(at, d=0.25):   # red flash: meme pop-ups, roasts, price drop, "no" (pair: fahh / shocked)
    return dict(kind='flash', at=at, dur=d, color='#ff1f14', intensity=0.72)


def WF(at, d=0.37):   # white overexposure: new angle, "goat", rewind after a flash-forward hook
    return dict(kind='whiteflash', at=at, dur=d)


B_CORRECT = B_ + 'correct_sfx.mp3'
