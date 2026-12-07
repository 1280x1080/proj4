S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVORS NBA GOAT .mp4'; KSRC = '/dev/shm/k/goat.mp4'; WORDS = S + '/tr/goat.json'
TITLE = ['This pick is elite', 'ball knowledge 💀']
SEED = 11
GRADE = dict(c=1.10, s=1.17, warm=0.02)
MUSIC = ('kai-cenat-suspense.mp3', 0.0, -12)
WIDE = (960, 520, 1060); T_MED = (990, 550, 720); T_CL = (990, 520, 520); R_MED = (1450, 575, 720); TR2 = (1250, 580, 800)
WORDFIX = {14.2: 'Dellavedova', 14.4: None}
SEGS = [
    dict(s0=0.00, s1=1.80, cams=[(0, R_MED, 0)]),
    dict(s0=2.15, s1=4.00, cams=[(0, TR2, 0), (2.55, T_MED, 0.3)]),
    dict(s0=4.30, s1=5.40, cams=[(0, T_CL, 0)]),
    dict(s0=5.50, s1=11.55, cams=[(0, WIDE, 0), (7.55, T_MED, 0), (7.6, T_CL, 3.9)]),
    dict(s0=12.95, s1=18.78, cams=[(0, T_MED, 0), (14.9, WIDE, 0.35)]),
]
EXTRA_CAPS = []
def events(et):
    ev = [
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=0.05, db=-8),
        dict(k='sfx', f='akward sfx.mp3', t=et(2.28), db=-5, start=True),
        dict(k='flash', c='green', t=et(2.85)), dict(k='sfx', f='ding sfx.mp3', t=et(2.85), db=-5),
        dict(k='label', t=et(2.80), d=1.15, head=(990, 450)),
        dict(k='white', t=et(5.40)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(5.40), db=-9),
        dict(k='pop', img='goats no bg.png', t0=et(5.52), t1=et(6.55), h=0.95, maxw=1.0),
        dict(k='flash', c='green', t=et(5.55), a=0.55), dict(k="sfx", f="correct sfx.mp3", t=et(5.55), db=-6),
        dict(k='sfx', f='sudden-suspense-sound-effect.mp3', t=et(7.62), db=-8, start=True),
        dict(k='sfx', f='loading-meme.mp3', t=et(8.3), db=-10, start=True),
        dict(k='typed', text='*bros thinking hard*', t0=et(8.1), t1=et(10.4)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(8.1), db=-12, start=True, dur=1.1),
        dict(k='flash', c='red', t=et(14.45), d=0.25, a=0.7), dict(k='sfx', f='fahhh sfx.mp3', t=et(14.45), db=-3),
        dict(k='pop', img='delly no bg.png', t0=et(14.45), t1=et(16.45), h=0.62, anchor='bottom', slide=True),
        dict(k='typed', text='*Do you agree?*', t0=et(16.6), t1=et(18.2)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(16.6), db=-12, start=True, dur=0.8),
    ]
    EXTRA_CAPS.append(('hahaha', et(15.75), et(16.45)))
    return ev
