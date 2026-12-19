S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVOR LEARNS ABOUT REDEMPTIONS .mp4'; KSRC = '/dev/shm/k/redeem.mp4'; WORDS = S + '/tr/redeem.json'
TWO0 = (690, 455, 900); T_MED = (975, 520, 820); T_CL = (975, 500, 640); WIDE = (960, 520, 1060)
L_MED = (430, 600, 820); R_MED = (1400, 580, 820); TR = (1180, 520, 860); LT = (700, 530, 860)
WORDFIX = {1.18: '20,000$', 1.46: None, 5.06: '500$'}
TITLE = ['Trevor learned the ^TRUTH', 'about *redemption* cards 💀']
SEED = 437
GRADE = dict(c=1.17, s=1.24, warm=0.05, b=-1)
SPD, PITCH = 1.08, 1.13
SWOOSH = True
MUSIC = ('Say Goodbye - Lodoni.mp3', 0.0, -11)
# natural order: why redeem -> players sign late -> product ships without them -> hobby hates it -> but his best sale ever
SEGS = [
    dict(s0=6.95, s1=9.60, cams=[(0, T_MED, 0)]),
    dict(mirror=True, s0=9.62, s1=13.25, cams=[(0, L_MED, 0), (12.0, TR, 0.3)]),
    dict(s0=17.10, s1=20.85, cams=[(0, L_MED, 0), (18.6, WIDE, 0.35), (20.4, T_CL, 0)]),
    dict(mirror=True, s0=21.90, s1=22.78, cams=[(0, (930, 510, 560), 0)]),
    dict(s0=24.15, s1=27.50, cams=[(0, LT, 0), (27.15, T_CL, 0)]),
    dict(mirror=True, s0=28.55, s1=33.10, cams=[(0, L_MED, 0), (29.6, WIDE, 0.35), (31.9, T_MED, 0.3)]),
]
EXTRA_CAPS = []
def events(et):
    ev = [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, db=-7, start=True),
        dict(k='label', t=et(7.30, 0), d=1.2, head=(0, 0)), dict(k='sfx', f='ding sfx.mp3', t=et(7.30, 0), db=-7),
        dict(k='flash', c='green', t=et(12.22, 1), a=0.45), dict(k='sfx', f='ding sfx.mp3', t=et(12.22, 1), db=-7),
        dict(k='flash', c='green', t=et(20.45, 2), a=0.45), dict(k='sfx', f='correct sfx.mp3', t=et(20.45, 2), db=-8),
        dict(k='flash', c='red', t=et(25.94, 4), d=0.25, a=0.6), dict(k='sfx', f='shock sfx.mp3', t=et(25.94, 4), db=-6),
        dict(k='typed', text='*the hobby HATES it*', t0=et(25.94, 4), t1=et(27.5, 4)),
        dict(k='white', t=et(28.55, 5)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(28.55, 5), db=-10),
        dict(k='pop', img='card1.png', boom=True, t0=et(31.88, 5), t1=et(33.1, 5), h=0.44, dy=-275),
        dict(k='flash', c='green', t=et(31.88, 5), a=0.65), dict(k='sfx', f='vine-boom.mp3', t=et(31.88, 5), db=-5),
        dict(k='sfx', f='money sfx.mp3', t=et(32.0, 5), db=-9),
    ]
    return ev
