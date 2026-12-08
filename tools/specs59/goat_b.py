S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVORS NBA GOAT .mp4'; KSRC = '/dev/shm/k/goat.mp4'; WORDS = S + '/tr/goat.json'
TITLE = ["The one player that's", 'better than *LeBron* 💀']
SEED = 23
GRADE = dict(c=1.18, s=1.20, warm=-0.01, b=-3)
SPD, PITCH = 1.07, 1.12   # ANTI VIEWJAIL: speed up + pitch up voices
MUSIC = ('wtf u tryna say (official video).mp3', 0.0, -12)
WIDE = (960, 520, 1060); T_MED = (990, 565, 820); T_CL = (990, 545, 640); R_MED = (1460, 595, 820); TR2 = (1240, 580, 820)
WORDFIX = {14.2: 'Dellavedova', 14.4: None}
# hook (refs b1_1 / b7_4): the question first, white-flash rewind, then the talk in real order
SEGS = [
    dict(mirror=True, s0=2.20, s1=3.65, cams=[(0, R_MED, 0)]),                                    # "Who is your NBA goat?" (flash-forward)
    dict(s0=0.00, s1=1.80, cams=[(0, T_MED, 0)]),                                    # rewind: "Bring it up, but I wanna ask you the question before."
    dict(s0=2.15, s1=3.65, cams=[(0, TR2, 0), (2.62, T_CL, 0.3)]),                   # "Who is your NBA goat?"
    dict(s0=4.30, s1=5.35, cams=[(0, T_MED, 0)]),                                    # Trevor: "NBA goat?"
    dict(mirror=True, s0=5.55, s1=7.55, cams=[(0, R_MED, 0), (6.6, TR2, 0.4)]),                   # "Greatest of all time NBA player."
    dict(s0=7.55, s1=10.70, cams=[(0, T_MED, 0), (8.6, (990, 535, 640), 0), (9.6, T_CL, 0)]),   # thinking, stepped punch-ins
    dict(s0=12.95, s1=18.78, cams=[(0, T_CL, 0), (14.4, T_MED, 0.2), (14.95, WIDE, 0.35)]),
]
EXTRA_CAPS = []
def events(et):
    e1 = lambda t: et(t, 1)
    ev = [
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=0.05, db=-8),
        dict(k='pop', img='goats3 nobg.png', t0=et(2.78, 0), t1=et(3.65, 0) + 0.02, h=0.95, maxw=1.0),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(2.78, 0), db=-9),
        dict(k='white', t=e1(0.0)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=e1(0.0), db=-9),
        dict(k='flash', c='green', t=e1(0.30), a=0.6), dict(k='sfx', f='ding sfx.mp3', t=e1(0.30), db=-5),
        dict(k='label', t=e1(0.30), d=1.3, head=(0, 0)),
        dict(k='white', t=et(3.28, 2)),
        dict(k='white', t=et(5.55)),
        dict(k='pop', img='goat22 no bg.png', t0=et(5.70), t1=et(6.6), h=0.8, anchor='bottom', slide=True),
        dict(k='flash', c='green', t=et(5.70), a=0.5), dict(k='sfx', f='correct sfx.mp3', t=et(5.70), db=-7),
        dict(k='sfx', f='sudden-suspense-sound-effect.mp3', t=et(7.6), db=-8, start=True),
        dict(k='sfx', f='loading-meme.mp3', t=et(8.0), db=-10, start=True),
        dict(k='typed', text='*thinking really hard*', t0=et(7.7), t1=et(10.6)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(7.7), db=-12, start=True, dur=1.2),
        dict(k='flash', c='green', t=et(14.45), d=0.25, a=0.65), dict(k='sfx', f='ding sfx.mp3', t=et(14.45), db=-4),
        dict(k='pop', img='delly 4 no bg.png', t0=et(14.45), t1=et(16.3), h=0.72, anchor='bottom', slide=True),
        dict(k='typed', text='*comment your NBA Goat!*', t0=et(16.5), t1=et(18.7)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(16.5), db=-12, start=True, dur=1.3),
    ]
    EXTRA_CAPS.append(('hahaha', et(15.75), et(16.45)))
    return ev
