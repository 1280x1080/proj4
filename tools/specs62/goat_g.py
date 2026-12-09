S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVORS NBA GOAT .mp4'; KSRC = '/dev/shm/k/goat.mp4'; WORDS = S + '/tr/goat.json'
WIDE = (960, 520, 1060); T_MED = (990, 570, 820); T_CL = (990, 550, 640); R_MED = (1450, 595, 820); TR2 = (1250, 580, 800)
WORDFIX = {14.2: 'Dellavedova', 14.4: None}
D = [(0, (960, 540, 1080), 0)]
TITLE = ["Trevor's NBA GOAT is", 'NOT who you think 💀']
SEED = 61
GRADE = dict(c=1.14, s=1.23, warm=0.02)
SPD, PITCH = 1.07, 1.12   # ANTI VIEWJAIL: speed up + pitch up voices
MUSIC = ('kai-cenat-suspense.mp3', 0.0, -12)
# b-roll hook "That's the GOAT! That's the greatest player of all time!" -> white -> talk in real order
SEGS = [
    dict(hook='thats the goat.mp4', s0=0.00, s1=3.10, cams=D, fy=0.40),
    dict(s0=0.00, s1=1.80, cams=[(0, T_MED, 0)]),
    dict(s0=2.15, s1=3.65, cams=[(0, R_MED, 0), (3.2, T_CL, 0)]),
    dict(mirror=True, s0=4.30, s1=5.35, cams=[(0, T_CL, 0)]),
    dict(s0=5.55, s1=7.55, cams=[(0, R_MED, 0), (6.6, WIDE, 0.3)]),
    dict(s0=7.55, s1=10.70, cams=[(0, T_MED, 0), (9.1, T_CL, 1.4)]),
    dict(mirror=True, s0=12.95, s1=18.78, cams=[(0, T_CL, 0), (14.95, WIDE, 0.35)]),
]
EXTRA_CAPS = []
def events(et):
    for w, a, b in [("That's", 0.0, 0.3), ('the', 0.3, 0.46), ('GOAT!', 0.46, 0.88), ("That's", 1.14, 1.34), ('the', 1.34, 1.4), ('greatest', 1.4, 1.7),
                    ('player', 1.7, 2.04), ('of', 2.04, 2.3), ('all', 2.3, 2.56), ('time!', 2.56, 3.06)]:
        EXTRA_CAPS.append((w, a, b))
    ev = [
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=0.05, db=-8),
        dict(k='flash', c='green', t=0.46, d=0.25, a=0.5), dict(k='sfx', f='correct sfx.mp3', t=0.46, db=-8),
        dict(k='white', t=et(0.0, 1)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(0.0, 1), db=-9),
        dict(k='flash', c='green', t=et(0.30, 1), a=0.6), dict(k='sfx', f='ding sfx.mp3', t=et(0.30, 1), db=-5),
        dict(k='label', t=et(0.30, 1), d=1.3, head=(0, 0)),
        dict(k='pop', img='goats no bg.png', t0=et(2.78), t1=et(3.65) + 0.02, h=0.95, maxw=1.0),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(2.78), db=-9),
        dict(k='white', t=et(5.55)),
        dict(k='sfx', f='sudden-suspense-sound-effect.mp3', t=et(7.5), db=-8, start=True),
        dict(k='typed', text='*picking the GOAT*', t0=et(7.6), t1=et(10.6)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(7.6), db=-12, start=True, dur=1.1),
        dict(k='flash', c='red', t=et(14.20), d=0.25, a=0.7), dict(k='sfx', f='fahhh sfx.mp3', t=et(14.20), db=-3),
        dict(k='pop', img='delly 3 no bg.png', t0=et(14.30), t1=et(16.3), h=0.7, anchor='bottom', slide=True),
        dict(k='typed', text='*not who we expected*', t0=et(16.6), t1=et(18.7)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(16.6), db=-12, start=True, dur=0.9),
    ]
    EXTRA_CAPS.append(('hahaha', et(15.75), et(16.45)))
    return ev
