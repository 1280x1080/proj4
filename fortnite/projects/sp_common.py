"""Captions follow DEAGZZZ_TEXT_STYLES_PROMPT.md: 1440->1080 sizes (x0.75, ~60 px), centred at 42% of the 3:4 frame
(user 2026-12-08: main caption CENTERED in the 3:4 frame -> centre y 960, box top 925), one line of 1-4 words, normal captions rotate yellow_shine / pink_italic / cyan_italic /
white_yellow_accent, *actions* checking_orange_type (typed, a bit above centre), ending ending_gold_sweep.

Shared bits for the Speed Edit x deagzzz Fortnite campaign edits (sp1-sp4).
Speed Edit prompt: white title slider, pre-drop black flash (~0.24) < drop black flash (~0.40), vipfx_shake1 on the drop,
Joyful Chess drop on the ending's first frame, AKWARD on every question, TYPING 2 on every typed text,
red circle + Ding/Akward/Correct, centred pop-ups each with a sfx, deagend ending (whip blur, freeze, snow, emoji over *TEXT*).
Text = deagzzz presets (Lemon Milk). All SFX from whop ai v2.
"""
FPS = 30
W_ = 'public/xs/sfx/whop/'
E = 'xs/emoji/'
IOS = 'xs/ios/'          # Apple iOS emojis (whop FULL IOS EMOJI PACK, picked with the gen-z emoji guide)
MEME = 'xs/meme/'
POPI = 'xs/pop/'


def ios(*codes): return [IOS + c.replace('.png', '') + '.png' for c in codes]
Z_FULL_GAME = 0.75
Z_FULL_CAM = 2.74
CHESS_DROP = 91.95

AKWARD = W_ + 'akward sfx.mp3'
TYPING = W_ + 'typing 2 sfx.mp3'
DING = W_ + 'ding sfx.mp3'
CORRECT = W_ + 'correct sfx.mp3'
MONEY = W_ + 'money sfx.mp3'
SWOOSH = W_ + 'swoosh-sound-effects.mp3'
TWITCH = W_ + 'javex-breast-twitch.mp3'
POP = W_ + 'pop_7e9Is8L.mp3'
LOADING = W_ + 'loading-meme.mp3'
SUSPENSE = W_ + 'sudden-suspense-sound-effect.mp3'
SHOCK = W_ + 'shock sfx.mp3'
HIT = W_ + 'minecraft_hit_soundmp3converter.mp3'
FLASH = W_ + 'camera flash sfx.mp3'
RISER = W_ + 'riser sfx.mp3'

CAP_PRESETS = ['deagzzz_yellow_shine', 'deagzzz_pink_italic', 'deagzzz_cyan_italic', 'deagzzz_white_yellow_accent']


def split(cam=(2, 416, 594, 812), game=(560, 120, 2400, 1347)):
    return dict(top=dict(x0=cam[0], y0=cam[1], x1=cam[2], y1=cam[3], zoom=1.0, push=0.03),
                bot=dict(x0=game[0], y0=game[1], x1=game[2], y1=game[3], zoom=1.0, push=0.02),
                ratio=0.50, bar=10, barColor='#ffffff')


def seg(a, b, sp, fx=None, src=None, off=0.0, **kw):
    kw.setdefault('zoom', 0.0)
    d = dict(aud=[(a, b)], nosnap=True, split=sp, float=False, fx=fx or [], **kw)
    d['v'] = [(a + off, 1280, 720, Z_FULL_GAME, b - a)] if src else [('sync', 1280, 720, Z_FULL_GAME, None)]
    if src: d['src'] = src
    return d


def slider(text, emos=('1f62d', '1f480'), dur=3.62, size=72):   # SF Pro Bold Italic + iOS gen-z combo, shadows
    if isinstance(emos, str): emos = (emos,)
    return dict(kind='slider', at=0.0, dur=dur, text=text, srcs=ios(*emos), size=size, y=240)


def action(at, dur, text, size=61, **_old):      # typed *action* text (checking_orange_type) -> TYPING 2 sfx; centred, or under the caption
    return dict(kind='action', at=at, dur=dur, text=text, preset='deagzzz_checking_orange_type', size=size, mode='center')


def popup(at, dur, emo, size=280, y=1060):        # centred big iOS emoji pop-up (drawn behind the text)
    return dict(kind='emoji', at=at, dur=dur, src=IOS + emo + '.png', size=size, x=540, y=y)


def meme(at, dur, src, mode='swoosh', size=620, y=960):   # whop POP-OUT ANIMATIONS: 'swoosh' (casual) / 'boom' (shock)
    return dict(kind='emoji', at=at, dur=dur, src=src, size=size, x=540, y=y, mode=mode)


def circle(at, dur, x, y, rx, ry, color='#ff1f1f'):
    return dict(kind='circle', at=at, dur=dur, okeys=[[0.0, x, y], [dur, x, y]], rx=rx, ry=ry, color=color)


def arrow(at, dur, x, y, rot, size=200):          # fades in tilted, eases round onto the target
    return dict(kind='arrow', at=at, dur=dur, x=x, y=y, size=size, rot=rot, angle=-38, color='#ee1b24')


def PZ(at):
    return dict(kind='poori_zoom', at=at, dur=0.40, mode='elastic', fromScale=1.10, toScale=1.0, intensity=0.70)


def SH(at, d=0.45):
    return dict(kind='poori_shake', at=at, dur=d, intensity=0.50)


def ending(t, cx, cy, emos, text, dur=2.90, wash=None):   # emos = iOS gen-z combo codes
    if isinstance(emos, str): emos = (emos,)
    fx = [dict(kind='deagend', at=0.0, dur=dur),
          dict(kind='vipfx_shake1', at=0.0, dur=0.70, intensity=0.50),
          dict(kind='speedlines', at=0.0, dur=0.45, intensity=0.9),
          dict(kind='overlay', at=0.0, dur=dur, src='xs/overlays/snow.mp4', opacity=0.24, mode='deagend'),
          dict(kind='deagend_text', at=0.0, dur=dur, srcs=ios(*emos), text=text,
               preset='deagzzz_ending_gold_sweep', size=66, y=860, emojiSize=150)]
    if wash: fx.insert(1, dict(kind='wash', at=0.0, dur=0.50, color=wash, intensity=0.75))
    return dict(aud=[], tail=dur, v=[(t, cx, cy, Z_FULL_CAM, None, cx)], slowmo=60.0, nocaps=True, fx=fx)


def sfx(src, s, off, vol=0.40, ln=None, ss=None):
    d = dict(src=src, seg=s, off=off, vol=vol)
    if ln: d['len'] = ln
    if ss is not None: d['ss'] = ss
    return d


def finalize(g):
    S = g['SEGS']; end = len(S) - 1
    t0 = [0.0]
    for x in S: t0.append(t0[-1] + sum(b - a for a, b in x.get('aud', [])) + x.get('tail', 0.0))
    end_t = t0[end]
    g['END_SEG'] = end
    g['MUSIC'] = dict(src='public/music/joyful-chess-slowed.mp3', start=round(CHESS_DROP - end_t, 3), rate=1.0,
                      rel_db=-4.0, fade_out=0.45, boost=dict(seg=end, off=0.0, db=1.5, bass_db=1.0))
    g['CAP_OVERRIDES'] = [dict(t0=round(t0[i], 3), t1=round(t0[i + 1], 3), preset=CAP_PRESETS[i % len(CAP_PRESETS)], track=False)
                          for i in range(end)]
    ef = int(round(end_t * FPS))
    g['GLOBAL_FX'] = [dict(kind='blackflash', f0=0, f1=ef, opacity=0.24, freq=4.37, mag=0.75),
                      dict(kind='blackflash', f0=ef, opacity=0.40, freq=4.37, mag=0.75)]
    g['SFX'] = g.get('SFX', []) + [sfx(FLASH, end, 0.0, 0.22, 0.6), sfx(HIT, end, 0.0, 0.34, 0.6)]


BASE = dict(
    SRC_W=2560, SRC_H=1440, VH=1440, FPS=FPS, CROP_PAD=240, TRACK='shots', HEAD_FOLLOW=False, GRADE='null',
    GRADE_AUTO=False, ALLOW_EARLY_FX=True, CENSOR={'FUCK': 'F*CK', 'FUCK?': 'F*CK?', 'FUCKING': 'F*CKING', 'SHIT': 'SH*T'},
    FIX={}, COLORS={}, LINE_CHARS=22, MAX_WORDS=4, CAP_Y=925, CAP_STYLE=dict(preset='deagzzz_white_yellow_accent', size=60),
    CAP_TRACK=False, DUCK=False, SFX_NORM=True, ENTER=[None], AUTO_FX=False, AUTO_SFX=False,
)
