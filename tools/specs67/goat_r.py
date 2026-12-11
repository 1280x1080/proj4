S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVORS NBA GOAT .mp4'; KSRC = '/dev/shm/k/goat.mp4'; WORDS = S + '/tr/goat.json'
WIDE = (960, 520, 1060); T_MED = (990, 570, 820); T_CL = (990, 550, 640); R_MED = (1450, 595, 820); TR2 = (1250, 580, 800)
WORDFIX = {14.2: 'Dellavedova', 14.4: None}
D = [(0, (960, 540, 1080), 0)]
TITLE = ['Ask Trevor his GOAT', 'and he says THIS 💀']
SEED = 157
GRADE = dict(c=1.18, s=1.2, warm=-0.01, b=-2)
SPD, PITCH = 1.07, 1.12   # ANTI VIEWJAIL: speed up + pitch up voices
MUSIC = ('MONTAGEM ALQUIMIA (SLOWED).mp3', 0.0, -13)
# b-roll hook "That's the GOAT! That's the GOAT!" -> the answer -> white rewind -> real order -> reactions
SEGS = [
    dict(hook='cmon thats the best player oat.mp4', s0=2.28, s1=5.00, cams=D, fy=0.40),
    dict(s0=13.05, s1=14.90, cams=[(0, T_CL, 0)]),
    dict(s0=2.15, s1=3.65, cams=[(0, T_MED, 0)]),
    dict(mirror=True, s0=4.30, s1=5.35, cams=[(0, T_CL, 0)]),
    dict(s0=5.55, s1=7.55, cams=[(0, R_MED, 0), (6.6, TR2, 0.4)]),
    dict(s0=7.55, s1=12.95, cams=[(0, T_MED, 0), (9.0, T_CL, 0.6), (11.2, (990, 540, 560), 1.5)]),
    dict(mirror=True, s0=14.90, s1=18.78, cams=[(0, (990, 560, 760), 0), (16.8, T_CL, 0.4)]),
]
EXTRA_CAPS = []
def events(et):
    h = lambda t: t - 2.28
    for w, a, b in [('Come', 2.3, 2.74), ('on,', 2.74, 3.18), ("that's", 3.36, 3.48), ('the', 3.48, 3.58), ('best', 3.58, 3.86),
                    ('player', 3.86, 4.18), ('of', 4.18, 4.38), ('all', 4.38, 4.58), ('time!', 4.58, 4.96)]:
        EXTRA_CAPS.append((w, h(a), h(b)))
    ev = [
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=0.05, db=-8),
        dict(k='white', t=et(13.05, 1)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(13.05, 1), db=-9),
        dict(k='flash', c='green', t=et(14.20, 1), d=0.25, a=0.6), dict(k='sfx', f='ding sfx.mp3', t=et(14.20, 1), db=-5),
        dict(k='pop', img='delly no bg.png', t0=et(14.25, 1), t1=et(14.90, 1) + 0.02, h=0.62, anchor='bottom', slide=True),
        dict(k='white', t=et(2.15, 2)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(2.15, 2), db=-9),
        dict(k='flash', c='green', t=et(2.40, 2), a=0.6), dict(k='sfx', f='ding sfx.mp3', t=et(2.40, 2), db=-5),
        dict(k='label', t=et(2.40, 2), d=1.2, head=(0, 0)),
        dict(k='pop', img='goat22 no bg.png', t0=et(5.70), t1=et(7.4), h=0.8, anchor='bottom', slide=True),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(5.70), db=-9),
        dict(k='sfx', f='loading-meme.mp3', t=et(7.7), db=-10, start=True),
        dict(k='typed', text='*the room goes quiet*', t0=et(7.7), t1=et(10.4)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(7.7), db=-12, start=True, dur=0.8),
        dict(k='pop', img='think.png', t0=et(10.6), t1=et(12.9), h=0.28, dy=250),
        dict(k='sfx', f='akward sfx.mp3', t=et(15.0, 6), db=-7, start=True),
        dict(k='typed', text='*who is YOUR GOAT?*', t0=et(16.6, 6), t1=et(18.7, 6)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(16.6, 6), db=-12, start=True, dur=1.0),
    ]
    EXTRA_CAPS.append(('hahaha', et(15.75, 6), et(16.45, 6)))
    return ev
