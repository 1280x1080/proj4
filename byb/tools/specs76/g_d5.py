S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVORS NBA GOAT .mp4'; KSRC = '/dev/shm/k/goat.mp4'; WORDS = S + '/tr/goat.json'
WIDE = (960, 520, 1060); T_MED = (990, 570, 820); T_CL = (990, 550, 640); R_MED = (1450, 595, 820); TR2 = (1250, 580, 800)
WORDFIX = {14.2: 'Dellavedova', 14.4: None}
D = [(0, (960, 540, 1080), 0)]
# censored teaser first (Trevor close-up) -> white rewind -> question from the host -> long thinking hold -> real answer
TITLE = ['This NBA GOAT pick gave everyone', 'a cortisol SPIKE 💀']
SEED = 253
GRADE = dict(c=1.1, s=1.16, warm=-0.02, b=0)
SPD, PITCH = 1.05, 1.1
MUSIC = ('Fairy Spring - The Legend of Zelda The Wind Waker OST.mp3', 0.0, -12)
SEGS = [
    dict(mirror=True, s0=13.10, s1=15.62, censor=(13.80, 14.80), cams=[(0, (990, 545, 620), 0)]),
    dict(s0=0.00, s1=1.80, cams=[(0, (1450, 600, 820), 0)]),
    dict(mirror=True, s0=2.15, s1=3.65, cams=[(0, TR2, 0)]),
    dict(s0=4.30, s1=5.35, cams=[(0, WIDE, 0)]),
    dict(s0=5.55, s1=7.55, cams=[(0, (1450, 600, 700), 0), (6.6, (990, 560, 820), 0.35)]),
    dict(mirror=True, s0=8.20, s1=12.95, cams=[(0, (990, 560, 820), 0), (8.3, (990, 545, 560), 4.4)]),
    dict(s0=13.05, s1=18.78, cams=[(0, WIDE, 0), (14.3, T_CL, 0), (16.6, (990, 560, 760), 0.4)]),
]
EXTRA_CAPS = []
def events(et):
    R = lambda t: et(t, 6)
    ev = [
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=0.05, db=-8),
        dict(k='pop', img='delly no bg.png', pix=13, pblur=6, t0=et(13.85, 0), t1=et(15.55, 0), h=0.68, anchor='bottom'),
        dict(k='flash', c='red', t=et(13.82, 0), d=0.25, a=0.5), dict(k='sfx', f='sudden-suspense-sound-effect.mp3', t=et(13.82, 0), db=-9, start=True),
        dict(k='typed', text='*elite ball knowledge?*', t0=et(14.1, 0), t1=et(15.6, 0)),
        dict(k='white', t=et(0.0, 1)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(0.0, 1), db=-9),
        dict(k='sfx', f='akward sfx.mp3', t=et(0.05, 1), db=-9, start=True),
        dict(k='flash', c='green', t=et(2.30), a=0.6), dict(k='sfx', f='ding sfx.mp3', t=et(2.30), db=-5),
        dict(k='label', t=et(2.30), d=1.2, head=(0, 0)),
        dict(k='pop', img='goats3 nobg.png', t0=et(4.40), t1=et(5.30), h=0.85, maxw=1.0),
        dict(k='sfx', f='pop_7e9Is8L.mp3', t=et(4.40), db=-8),
        dict(k='white', t=et(5.55)),
        dict(k='sfx', f='sudden-suspense-sound-effect.mp3', t=et(8.30), db=-8, start=True),
        dict(k='typed', text='*bro is cooking something*', t0=et(8.5), t1=et(12.6)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(8.5), db=-12, start=True, dur=1.0),
        dict(k='flash', c='red', t=R(14.20), d=0.25, a=0.7), dict(k='sfx', f='shock sfx.mp3', t=R(14.20), db=-4),
        dict(k='pop', img='delly no bg.png', t0=R(14.25), t1=R(16.3), h=0.7, anchor='bottom', slide=True),
        dict(k='typed', text='*bro definitely gatekeeping*', t0=R(16.6), t1=R(18.7)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=R(16.6), db=-12, start=True, dur=0.9),
    ]
    EXTRA_CAPS.append(('hahaha', R(15.75), R(16.45)))
    return ev
