S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVORS NBA GOAT .mp4'; KSRC = '/dev/shm/k/goat.mp4'; WORDS = S + '/tr/goat.json'
TITLE = ["Trevor's NBA GOAT answer", 'is UNREAL 💀']
SEED = 31
GRADE = dict(c=1.15, s=1.22, warm=0.015)
SPD, PITCH = 1.07, 1.12   # ANTI VIEWJAIL: speed up + pitch up voices
MUSIC = ('james doakes dexter meme [kIte0CuJZ5E] start from 0.00.mp3', 0.0, -12)
WIDE = (960, 520, 1060); T_MED = (990, 570, 820); T_CL = (990, 550, 640); R_MED = (1450, 595, 820); TR2 = (1250, 580, 800)
WORDFIX = {14.2: 'Dellavedova', 14.4: None}
# flash-forward hook: the answer first -> white rewind -> talk in real order
SEGS = [
    dict(s0=13.05, s1=14.90, cams=[(0, T_CL, 0)]),                                    # "Gotta be Matthew Dellavedova" (flash-forward)
    dict(s0=0.00, s1=1.80, cams=[(0, T_MED, 0)]),                                     # rewind, label
    dict(s0=2.15, s1=3.65, cams=[(0, R_MED, 0)]),                                     # "Who is your NBA goat?"
    dict(mirror=True, s0=4.30, s1=5.35, cams=[(0, T_CL, 0)]),                        # "NBA goat?"
    dict(s0=5.55, s1=7.55, cams=[(0, R_MED, 0), (6.6, WIDE, 0.3)]),                   # "Greatest of all time NBA player."
    dict(s0=7.55, s1=10.70, cams=[(0, T_MED, 0), (8.6, (990, 535, 700), 0), (9.6, T_CL, 0)]),
    dict(mirror=True, s0=12.95, s1=18.78, cams=[(0, T_MED, 0), (14.9, WIDE, 0.35), (17.0, T_CL, 0.4)]),
]
EXTRA_CAPS = []
def events(et):
    ev = [
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=0.05, db=-8),
        dict(k='flash', c='red', t=et(14.20, 0), d=0.25, a=0.6), dict(k='sfx', f='shock sfx.mp3', t=et(14.20, 0), db=-7),
        dict(k='pop', img='delly 2 no bg.png', t0=et(14.20, 0), t1=et(14.90, 0) + 0.02, h=0.62, anchor='bottom', slide=True),
        dict(k='white', t=et(0.0, 1)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(0.0, 1), db=-9),
        dict(k='flash', c='green', t=et(0.30, 1), a=0.6), dict(k='sfx', f='ding sfx.mp3', t=et(0.30, 1), db=-5),
        dict(k='label', t=et(0.30, 1), d=1.3, head=(0, 0)),
        dict(k='pop', img='goats no bg.png', t0=et(2.78), t1=et(3.65) + 0.02, h=0.95, maxw=1.0),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(2.78), db=-9),
        dict(k='white', t=et(5.55)),
        dict(k='flash', c='green', t=et(5.70), a=0.5), dict(k='sfx', f='correct sfx.mp3', t=et(5.70), db=-7),
        dict(k='sfx', f='loading-meme.mp3', t=et(7.7), db=-10, start=True),
        dict(k='typed', text='*the longest think ever*', t0=et(7.7), t1=et(10.6)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(7.7), db=-12, start=True, dur=1.2),
        dict(k='flash', c='red', t=et(14.20, 6), d=0.25, a=0.7), dict(k='sfx', f='fahhh sfx.mp3', t=et(14.20, 6), db=-3),
        dict(k='pop', img='delly 3 no bg.png', t0=et(14.40, 6), t1=et(16.3, 6), h=0.7, anchor='bottom', slide=True),
        dict(k='typed', text='*was he right?*', t0=et(16.6, 6), t1=et(18.7, 6)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(16.6, 6), db=-12, start=True, dur=0.8),
    ]
    EXTRA_CAPS.append(('hahaha', et(15.75, 6), et(16.45, 6)))
    return ev
