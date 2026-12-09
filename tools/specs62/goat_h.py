S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVORS NBA GOAT .mp4'; KSRC = '/dev/shm/k/goat.mp4'; WORDS = S + '/tr/goat.json'
WIDE = (960, 520, 1060); T_MED = (990, 570, 820); T_CL = (990, 550, 640); R_MED = (1450, 595, 820); TR2 = (1250, 580, 800)
WORDFIX = {14.2: 'Dellavedova', 14.4: None}
D = [(0, (960, 540, 1080), 0)]
TITLE = ['The greatest player to EVER', 'touch a basketball 💀']
SEED = 63
GRADE = dict(c=1.16, s=1.21, warm=0.0, b=-2)
SPD, PITCH = 1.07, 1.12   # ANTI VIEWJAIL: speed up + pitch up voices
MUSIC = ('james doakes dexter meme [kIte0CuJZ5E] start from 0.00.mp3', 0.0, -12)
# b-roll hook "The greatest player to ever touch a basketball." -> white -> question -> long think -> answer
SEGS = [
    dict(hook='the greatest player.mp4', s0=0.00, s1=3.25, cams=D, fy=0.40),
    dict(s0=2.15, s1=3.65, cams=[(0, T_MED, 0)]),                                     # "Who is your NBA goat?" (label)
    dict(s0=4.30, s1=5.35, cams=[(0, T_CL, 0)]),
    dict(mirror=True, s0=5.55, s1=7.55, cams=[(0, R_MED, 0), (6.6, TR2, 0.4)]),
    dict(s0=7.55, s1=12.95, cams=[(0, T_MED, 0), (9.0, T_CL, 0.6), (11.2, (990, 540, 560), 1.5)]),
    dict(mirror=True, s0=12.95, s1=18.78, cams=[(0, T_CL, 0), (14.95, WIDE, 0.35), (17.0, T_MED, 0.4)]),
]
EXTRA_CAPS = []
def events(et):
    for w, a, b in [('The', 0.0, 0.34), ('greatest', 0.34, 0.74), ('player', 0.74, 1.18), ('to', 1.18, 1.74), ('ever', 1.74, 2.0),
                    ('touch', 2.0, 2.28), ('a', 2.28, 2.52), ('basketball.', 2.52, 3.18)]:
        EXTRA_CAPS.append((w, a, b))
    ev = [
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=0.05, db=-8),
        dict(k='white', t=et(2.15, 1)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(2.15, 1), db=-9),
        dict(k='flash', c='green', t=et(2.40, 1), a=0.6), dict(k='sfx', f='ding sfx.mp3', t=et(2.40, 1), db=-5),
        dict(k='label', t=et(2.40, 1), d=1.2, head=(0, 0)),
        dict(k='pop', img='goat22 no bg.png', t0=et(5.70), t1=et(7.4), h=0.8, anchor='bottom', slide=True),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(5.70), db=-9),
        dict(k='sfx', f='loading-meme.mp3', t=et(7.7), db=-10, start=True),
        dict(k='typed', text='*thinking really hard*', t0=et(7.7), t1=et(10.4)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(7.7), db=-12, start=True, dur=1.0),
        dict(k='pop', img='think.png', t0=et(10.6), t1=et(12.9), h=0.28, dy=250),
        dict(k='flash', c='green', t=et(14.20), d=0.25, a=0.65), dict(k='sfx', f='anime-wow-sound-effect.mp3', t=et(14.20), db=-5),
        dict(k='pop', img='delly 4 no bg.png', t0=et(14.30), t1=et(16.3), h=0.72, anchor='bottom', slide=True),
        dict(k='typed', text='*comment your NBA Goat!*', t0=et(16.5), t1=et(18.7)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(16.5), db=-12, start=True, dur=1.0),
    ]
    EXTRA_CAPS.append(('hahaha', et(15.75), et(16.45)))
    return ev
