S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVORS NBA GOAT .mp4'; KSRC = '/dev/shm/k/goat.mp4'; WORDS = S + '/tr/goat.json'
WIDE = (960, 520, 1060); T_MED = (990, 570, 820); T_CL = (990, 550, 640); R_MED = (1450, 595, 820); TR2 = (1250, 580, 800)
WORDFIX = {14.2: 'Dellavedova', 14.4: None}
D = [(0, (960, 540, 1080), 0)]
TITLE = ['Is this the WORST NBA', 'GOAT pick ever 💀']
SEED = 79
GRADE = dict(c=1.12, s=1.27, warm=0.03, b=-2)
SPD, PITCH = 1.07, 1.12   # ANTI VIEWJAIL: speed up + pitch up voices
MUSIC = ('Ts Pmo.mp3', 0.0, -12)
# b-roll hook "Come on, that's the best player of all time!" -> the answer (flash-forward) -> white rewind -> real order
SEGS = [
    dict(hook='cmon thats the best player oat.mp4', s0=2.20, s1=4.98, cams=D, fy=0.40),
    dict(s0=13.05, s1=14.90, cams=[(0, T_CL, 0)]),
    dict(s0=0.00, s1=1.80, cams=[(0, T_MED, 0)]),
    dict(s0=2.15, s1=3.65, cams=[(0, TR2, 0), (2.9, T_CL, 0.3)]),
    dict(mirror=True, s0=4.30, s1=5.35, cams=[(0, T_CL, 0)]),
    dict(s0=5.55, s1=7.55, cams=[(0, R_MED, 0), (6.6, WIDE, 0.3)]),
    dict(s0=7.55, s1=10.70, cams=[(0, T_MED, 0), (8.6, (990, 535, 700), 0), (9.6, T_CL, 0)]),
    dict(mirror=True, s0=12.95, s1=18.78, cams=[(0, T_MED, 0), (14.95, WIDE, 0.35)]),
]
EXTRA_CAPS = []
def events(et):
    h = lambda t: t - 2.20
    for w, a, b in [('Come', 2.3, 2.74), ('on,', 2.74, 3.18), ("that's", 3.36, 3.48), ('the', 3.48, 3.58), ('best', 3.58, 3.86),
                    ('player', 3.86, 4.18), ('of', 4.18, 4.38), ('all', 4.38, 4.58), ('time!', 4.58, 4.96)]:
        EXTRA_CAPS.append((w, h(a), h(b)))
    ev = [
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=0.05, db=-8),
        dict(k='white', t=et(13.05, 1)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(13.05, 1), db=-9),
        dict(k='flash', c='red', t=et(14.20, 1), d=0.25, a=0.6), dict(k='sfx', f='shock sfx.mp3', t=et(14.20, 1), db=-7),
        dict(k='white', t=et(0.0, 2)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(0.0, 2), db=-9),
        dict(k='flash', c='green', t=et(0.30, 2), a=0.6), dict(k='sfx', f='ding sfx.mp3', t=et(0.30, 2), db=-5),
        dict(k='label', t=et(0.30, 2), d=1.3, head=(0, 0)),
        dict(k='pop', img='goats no bg.png', t0=et(2.78, 3), t1=et(3.65, 3) + 0.02, h=0.95, maxw=1.0),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(2.78, 3), db=-9),
        dict(k='white', t=et(5.55)),
        dict(k='sfx', f='sudden-suspense-sound-effect.mp3', t=et(7.6), db=-8, start=True),
        dict(k='typed', text='*the GOAT is...*', t0=et(7.7), t1=et(10.6)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(7.7), db=-12, start=True, dur=1.0),
        dict(k='flash', c='red', t=et(14.20, 7), d=0.25, a=0.7), dict(k='sfx', f='fahhh sfx.mp3', t=et(14.20, 7), db=-3),
        dict(k='pop', img='delly 2 no bg.png', t0=et(14.30, 7), t1=et(16.3, 7), h=0.68, anchor='bottom', slide=True),
        dict(k='typed', text='*comment your NBA Goat!*', t0=et(16.5, 7), t1=et(18.7, 7)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(16.5, 7), db=-12, start=True, dur=1.0),
    ]
    EXTRA_CAPS.append(('hahaha', et(15.75, 7), et(16.45, 7)))
    return ev
