S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVORS NBA GOAT .mp4'; KSRC = '/dev/shm/k/goat.mp4'; WORDS = S + '/tr/goat.json'
TITLE = ["The one player that's", 'better than LeBron 💀']
SEED = 23
GRADE = dict(c=1.14, s=1.12, warm=-0.01, b=-3)
MUSIC = ('wtf u tryna say (official video).mp3', 0.0, -12)
WIDE = (960, 520, 1060); T_MED = (990, 545, 700); T_CL = (990, 515, 500); R_MED = (1460, 575, 700); L_MED = (420, 570, 720); TR2 = (1240, 580, 820)
WORDFIX = {14.2: 'Dellavedova', 14.4: None}
SEGS = [
    dict(s0=2.20, s1=3.70, cams=[(0, T_MED, 0)]),                      # question first (flash-forward)
    dict(s0=0.00, s1=1.80, cams=[(0, R_MED, 0)]),                      # rewind to the set-up
    dict(s0=2.15, s1=4.00, cams=[(0, TR2, 0), (2.6, T_CL, 0.3)]),
    dict(s0=4.30, s1=5.40, cams=[(0, T_MED, 0)]),
    dict(s0=5.50, s1=7.55, cams=[(0, R_MED, 0), (6.6, TR2, 0.4)]),
    dict(s0=7.55, s1=10.60, cams=[(7.55, T_MED, 0), (8.6, (990, 535, 640), 0), (9.6, T_CL, 0)]),   # stepped punch-ins
    dict(s0=12.95, s1=18.78, cams=[(0, T_CL, 0), (14.4, T_MED, 0.2), (14.95, WIDE, 0.35)]),
]
EXTRA_CAPS = []
def events(et):
    e1 = lambda t: et(t, 1); e2 = lambda t: et(t, 2)
    ev = [
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=0.05, db=-8),
        dict(k='sfx', f='akward sfx.mp3', t=et(2.28, 0), db=-5, start=True),
        dict(k='flash', c='green', t=0.5, a=0.6), dict(k='sfx', f='ding sfx.mp3', t=0.5, db=-5),
        dict(k='label', t=0.48, d=1.0, head=(990, 450)),
        dict(k='white', t=e1(0.0)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=e1(0.0), db=-9),
        dict(k='typed', text='*rewind*', t0=e1(0.05), t1=e1(1.1)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=e1(0.05), db=-12, start=True, dur=0.5),
        dict(k='white', t=et(4.30)),
        dict(k='pop', img='goats3 nobg.png', t0=et(4.80), t1=et(5.40) + 0.02, h=0.95, maxw=1.0),
        dict(k='flash', c='green', t=et(4.82), a=0.55), dict(k='sfx', f='correct sfx.mp3', t=et(4.82), db=-6),
        dict(k='pop', img='goat22 no bg.png', t0=et(5.52), t1=et(6.5), h=0.8, anchor='bottom', slide=True),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(5.52), db=-9),
        dict(k='sfx', f='sudden-suspense-sound-effect.mp3', t=et(7.6), db=-8, start=True),
        dict(k='sfx', f='loading-meme.mp3', t=et(8.0), db=-10, start=True),
        dict(k='typed', text='*thinking really hard*', t0=et(8.2), t1=et(10.4)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(8.2), db=-12, start=True, dur=1.2),
        dict(k='flash', c='green', t=et(14.45), d=0.25, a=0.65), dict(k='sfx', f='ding sfx.mp3', t=et(14.45), db=-4),
        dict(k='pop', img='delly 4 no bg.png', t0=et(14.45), t1=et(16.3), h=0.72, anchor='bottom', slide=True),
        dict(k='typed', text='*comment your NBA Goat!*', t0=et(16.5), t1=et(18.3)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(16.5), db=-12, start=True, dur=1.3),
    ]
    EXTRA_CAPS.append(('hahaha', et(15.75), et(16.45)))
    return ev
