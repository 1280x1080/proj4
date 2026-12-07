S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVOR LEARNS ABOUT REDEMPTIONS .mp4'; KSRC = '/dev/shm/k/redeem.mp4'; WORDS = S + '/tr/redeem.json'
TITLE = ['Why collectors HATE', 'late redemption cards 💀']
SEED = 41
GRADE = dict(c=1.13, s=1.13, warm=0.0, b=-2)
MUSIC = ('Say Goodbye - Lodoni.mp3', 0.0, -15)
T_MED = (975, 500, 660); T_CL = (975, 470, 500); WIDE = (960, 520, 1060)
L_MED = (440, 585, 700); R_MED = (1410, 565, 700); TR = (1190, 520, 860); LT = (700, 530, 860)
WORDFIX = {}
SEGS = [
    dict(s0=6.98, s1=10.95, cams=[(0, T_MED, 0), (8.2, L_MED, 0.35), (9.6, R_MED, 0.4)]),
    dict(s0=17.10, s1=20.42, cams=[(0, (1400, 545, 600), 0), (19.5, TR, 0.4)]),
    dict(s0=20.88, s1=22.75, cams=[(0, R_MED, 0)]),
    dict(s0=24.15, s1=33.98, cams=[(0, (1405, 550, 600), 0), (27.15, T_CL, 0.25), (27.9, R_MED, 0.3), (28.6, LT, 0.4), (31.6, (600, 560, 640), 1.2)]),
]
EXTRA_CAPS = []
def events(et):
    ev = [
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=0.05, db=-8),
        dict(k='sfx', f='akward sfx.mp3', t=0.0, db=-5, start=True),
        dict(k='flash', c='green', t=0.5, a=0.6), dict(k='sfx', f='ding sfx.mp3', t=0.5, db=-5),
        dict(k='label', t=0.48, d=0.75, head=(975, 380)),
        dict(k='white', t=et(17.10)),
        dict(k='typed', text='*talking business*', t0=et(17.2), t1=et(19.4)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(17.2), db=-12, start=True, dur=1.0),
        dict(k='flash', c='red', t=et(26.0), d=0.25, a=0.65), dict(k='sfx', f='shock sfx.mp3', t=et(26.0), db=-5),
        dict(k='sfx', f='akward sfx.mp3', t=et(27.2), db=-6, start=True),
        dict(k='flash', c='green', t=et(31.9), a=0.65), dict(k='sfx', f='ding sfx.mp3', t=et(31.9), db=-4),
        dict(k='pop', img='card1.png', t0=et(29.45), t1=et(32.9), h=0.62, dy=-40),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(29.45), db=-8),
        dict(k='typed', text='*most expensive sale ever*', t0=et(31.95), t1=et(33.95)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(31.95), db=-12, start=True, dur=1.3),
    ]
    return ev
