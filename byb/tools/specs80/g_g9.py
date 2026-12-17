S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVORS NBA GOAT .mp4'; KSRC = '/dev/shm/k/goat.mp4'; WORDS = S + '/tr/goat.json'
WIDE = (960, 520, 1060); T_MED = (990, 570, 820); T_CL = (990, 550, 640); R_MED = (1450, 595, 820); TR2 = (1250, 580, 800)
WORDFIX = {14.2: 'Dellavedova', 14.4: None}
D = [(0, (960, 540, 1080), 0)]
TITLE = ['Nobody saw this NBA GOAT', 'pick COMING 💀']
SEED = 311
GRADE = dict(c=1.15, s=1.21, warm=0.01, b=-1)
SPD, PITCH = 1.06, 1.11
MUSIC = ('MONTAGEM ALQUIMIA (SLOWED).mp3', 20.0, -13)
SEGS = [
    dict(mirror=True, s0=13.05, s1=15.75, censor=(13.80, 14.80), cams=[(0, T_CL, 0), (14.9, (990, 560, 760), 0.3)]),
    dict(mirror=True, s0=0.00, s1=1.80, cams=[(0, T_MED, 0)]),
    dict(mirror=True, s0=2.15, s1=3.65, cams=[(0, R_MED, 0), (3.2, T_CL, 0)]),
    dict(s0=4.30, s1=5.35, cams=[(0, T_CL, 0)]),
    dict(mirror=True, s0=5.55, s1=7.55, cams=[(0, R_MED, 0), (6.6, WIDE, 0.3)]),
    dict(mirror=True, s0=9.20, s1=12.95, cams=[(0, T_MED, 0), (9.3, T_CL, 3.4)]),
    dict(s0=13.05, s1=18.78, cams=[(0, T_CL, 0), (14.95, (990, 560, 760), 0.35)]),
]
EXTRA_CAPS = []
def events(et):
    R = lambda t: et(t, 6)
    ev = [
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=0.05, db=-8),
        dict(k='flash', c='red', t=et(13.82, 0), d=0.25, a=0.55), dict(k='sfx', f='shock sfx.mp3', t=et(13.82, 0), db=-8),
        dict(k='pop', img='delly 4 no bg.png', pix=24, pblur=5, t0=et(13.85, 0), t1=et(15.70, 0), h=0.7, anchor='bottom'),
        dict(k='typed', text='*hold on... WHO?*', t0=et(14.15, 0), t1=et(15.75, 0)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(14.15, 0), db=-12, start=True, dur=0.7),
        dict(k='white', t=et(0.0, 1)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(0.0, 1), db=-9),
        dict(k='flash', c='green', t=et(0.30, 1), a=0.6), dict(k='sfx', f='ding sfx.mp3', t=et(0.30, 1), db=-5),
        dict(k='label', t=et(0.30, 1), d=1.3, head=(0, 0)),
        dict(k='sfx', f='akward sfx.mp3', t=et(2.28), db=-9, start=True),
        dict(k='pop', img='goat22 no bg.png', t0=et(2.78), t1=et(3.65) + 0.02, h=0.95, maxw=1.0),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(2.78), db=-9),
        dict(k='white', t=et(5.55)),
        dict(k='flash', c='green', t=et(5.70), a=0.5), dict(k='sfx', f='correct sfx.mp3', t=et(5.70), db=-7),
        dict(k='sfx', f='sudden-suspense-sound-effect.mp3', t=et(9.25), db=-8, start=True),
        dict(k='typed', text='*brain fully loading*', t0=et(9.4), t1=et(12.2)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(9.4), db=-12, start=True, dur=1.1),
        dict(k='flash', c='red', t=R(14.20), d=0.25, a=0.7), dict(k='sfx', f='fahhh sfx.mp3', t=R(14.20), db=-4),
        dict(k='pop', img='delly 4 no bg.png', t0=R(14.30), t1=R(16.3), h=0.7, anchor='bottom', slide=True),
        dict(k='typed', text='*valid or nah?*', t0=R(16.7), t1=R(18.7)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=R(16.7), db=-12, start=True, dur=0.8),
    ]
    EXTRA_CAPS.append(('hahaha', R(15.75), R(16.45)))
    return ev
