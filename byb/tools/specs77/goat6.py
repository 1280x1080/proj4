S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVORS NBA GOAT .mp4'; KSRC = '/dev/shm/k/goat.mp4'; WORDS = S + '/tr/goat.json'
WIDE = (960, 520, 1060); T_MED = (990, 570, 820); T_CL = (990, 550, 640); R_MED = (1450, 595, 820); TR2 = (1250, 580, 800)
WORDFIX = {14.2: 'Dellavedova', 14.4: None}
D = [(0, (960, 540, 1080), 0)]
# b-roll hook "That's the GOAT! greatest player of all time!" + pixel Delly -> white -> question -> NBA goat? -> thinking hold -> real answer + reactions
TITLE = ['This NBA GOAT answer needs', 'to be STUDIED 💀']
SEED = 277
GRADE = dict(c=1.13, s=1.2, warm=0.0, b=-1)
SPD, PITCH = 1.06, 1.11
MUSIC = ('@mistfulplays “sus” EXTENDED version ｜ start from 0.00.mp3', 0.0, -13)
SEGS = [
    dict(hook='thats the goat.mp4', s0=0.00, s1=3.10, cams=D, fy=0.40),
    dict(s0=0.00, s1=1.80, cams=[(0, (1450, 600, 700), 0), (1.0, T_MED, 0)]),
    dict(mirror=True, s0=2.15, s1=3.65, cams=[(0, WIDE, 0), (3.1, T_CL, 0.3)]),
    dict(s0=4.30, s1=5.35, cams=[(0, T_MED, 0)]),
    dict(mirror=True, s0=5.55, s1=7.55, cams=[(0, R_MED, 0)]),
    dict(s0=9.00, s1=12.95, cams=[(0, (990, 565, 760), 0), (9.1, (990, 540, 540), 3.8)]),
    dict(s0=13.05, s1=18.78, cams=[(0, T_MED, 0), (14.3, (990, 545, 600), 0), (15.6, WIDE, 0.35), (17.0, T_CL, 0.4)]),
]
EXTRA_CAPS = []
def events(et):
    h = lambda t: t
    for w, a, b in [("That's", 0.0, 0.3), ('the', 0.3, 0.46), ('GOAT!', 0.46, 0.9), ("That's", 1.22, 1.34), ('the', 1.34, 1.4), ('greatest', 1.4, 1.72),
                    ('player', 1.72, 2.04), ('of', 2.04, 2.3), ('all', 2.3, 2.52), ('time!', 2.52, 3.06)]:
        EXTRA_CAPS.append((w, a, b))
    ev = [
        dict(k='flash', c='red', t=0.46, d=0.22, a=0.5), dict(k='sfx', f='swoosh-sound-effects.mp3', t=0.46, db=-8),
        dict(k='pop', img='delly 3 no bg.png', pix=13, pblur=6, t0=1.1, t1=3.05, h=0.7, anchor='bottom'),
        dict(k='typed', text='*but who is it?*', t0=1.6, t1=3.05),
        dict(k='white', t=et(0.0, 1)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(0.0, 1), db=-9),
        dict(k='flash', c='green', t=et(1.0, 1), a=0.55), dict(k='sfx', f='ding sfx.mp3', t=et(1.0, 1), db=-6),
        dict(k='label', t=et(1.0, 1), d=1.1, head=(0, 0)),
        dict(k='sfx', f='akward sfx.mp3', t=et(2.28), db=-9, start=True),
        dict(k='pop', img='goat22 no bg.png', t0=et(2.80), t1=et(3.65) + 0.02, h=0.85, maxw=1.0),
        dict(k='sfx', f='pop_7e9Is8L.mp3', t=et(2.80), db=-9),
        dict(k='white', t=et(5.55)),
        dict(k='sfx', f='sudden-suspense-sound-effect.mp3', t=et(9.05), db=-8, start=True),
        dict(k='typed', text='*he is actually thinking*', t0=et(9.2), t1=et(12.5)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(9.2), db=-12, start=True, dur=1.0),
        dict(k='flash', c='red', t=et(14.20), d=0.25, a=0.7), dict(k='sfx', f='fahhh sfx.mp3', t=et(14.20), db=-4),
        dict(k='pop', img='delly 3 no bg.png', t0=et(14.25), t1=et(15.9), h=0.72, anchor='bottom', slide=True),
        dict(k='typed', text='*comment your NBA GOAT*', t0=et(16.6), t1=et(18.7)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(16.6), db=-12, start=True, dur=0.9),
    ]
    EXTRA_CAPS.append(('hahaha', et(15.75), et(16.45)))
    return ev
