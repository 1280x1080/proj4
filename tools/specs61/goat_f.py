S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVORS NBA GOAT .mp4'; KSRC = '/dev/shm/k/goat.mp4'; WORDS = S + '/tr/goat.json'
TITLE = ['Trevor picked the most', 'RANDOM NBA GOAT 💀']
SEED = 53
GRADE = dict(c=1.17, s=1.2, warm=-0.01, b=-2)
SPD, PITCH = 1.07, 1.12   # ANTI VIEWJAIL: speed up + pitch up voices
MUSIC = ('QKThr [9wCfNFmpL1s] start from 0.75.mp3', 0.75, -12)
WIDE = (960, 520, 1060); T_MED = (990, 570, 820); T_CL = (990, 550, 640); R_MED = (1450, 595, 820); TR2 = (1250, 580, 800)
WORDFIX = {14.2: 'Dellavedova', 14.4: None}
# flash-forward hook: "Oh no... I can feel the tension." -> white rewind -> real order
SEGS = [
    dict(s0=16.95, s1=18.75, cams=[(0, WIDE, 0), (17.6, T_MED, 0.5)]),                # "I can feel the tension."
    dict(s0=0.00, s1=1.80, cams=[(0, T_MED, 0)]),                                     # rewind, label
    dict(s0=2.15, s1=3.65, cams=[(0, R_MED, 0)]),
    dict(mirror=True, s0=4.30, s1=5.35, cams=[(0, T_MED, 0)]),
    dict(s0=5.55, s1=7.55, cams=[(0, R_MED, 0), (6.6, TR2, 0.4)]),
    dict(s0=7.55, s1=12.95, cams=[(0, T_CL, 0), (9.5, T_MED, 0.6), (11.3, T_CL, 1.4)]),
    dict(mirror=True, s0=12.95, s1=16.90, cams=[(0, T_CL, 0), (14.95, WIDE, 0.35)]),
]
EXTRA_CAPS = []
def events(et):
    ev = [
        dict(k='sfx', f='akward sfx.mp3', t=0.05, db=-7, start=True),
        dict(k='white', t=et(0.0, 1)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(0.0, 1), db=-9),
        dict(k='flash', c='green', t=et(0.30, 1), a=0.6), dict(k='sfx', f='ding sfx.mp3', t=et(0.30, 1), db=-5),
        dict(k='label', t=et(0.30, 1), d=1.3, head=(0, 0)),
        dict(k='flash', c='green', t=et(2.80), a=0.5), dict(k='sfx', f='correct sfx.mp3', t=et(2.80), db=-7),
        dict(k='pop', img='goat22 no bg.png', t0=et(5.70), t1=et(7.4), h=0.8, anchor='bottom', slide=True),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(5.70), db=-9),
        dict(k='sfx', f='sudden-suspense-sound-effect.mp3', t=et(7.6), db=-8, start=True),
        dict(k='typed', text='*thinking very hard*', t0=et(7.7), t1=et(10.6)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(7.7), db=-12, start=True, dur=1.1),
        dict(k='pop', img='think.png', t0=et(10.8), t1=et(12.9), h=0.28, dy=250),
        dict(k='flash', c='red', t=et(14.20), d=0.25, a=0.7), dict(k='sfx', f='fahhh sfx.mp3', t=et(14.20), db=-3),
        dict(k='pop', img='delly 2 no bg.png', t0=et(14.30), t1=et(16.3), h=0.68, anchor='bottom', slide=True),
        dict(k='typed', text='*comment your NBA Goat!*', t0=et(15.2), t1=et(16.9)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(15.2), db=-12, start=True, dur=0.9),
    ]
    EXTRA_CAPS.append(('hahaha', et(15.75), et(16.45)))
    return ev
