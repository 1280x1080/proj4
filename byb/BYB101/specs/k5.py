S = '/tmp/claude-0/s/873993270388/scratchpad'
# sf_f = "SUPERFRACTOR ON RELEASE DAY" (user upload 2026-12-24, 720x1280) with the 4K + Rich Color filter, keyed. Story: "no way guys" -> release day -> is this first Bowman super? -> how hard it is -> the gold card -> they lose it
SRC = KSRC = '/dev/shm/k/sf_f.mp4'; WORDS = '/home/user/proj4/byb/BYB101/specs/sf.json'
A = (360, 360, 720); B = (360, 420, 720); HAND = (360, 800, 700); CARD = (365, 850, 540); TAB = (360, 560, 720); FACE = (360, 560, 720)
TITLE = ['They pulled the ^RAREST card', 'on *RELEASE *DAY 💀']
SEED = 1011
GRADE = dict(c=1.0, s=1.0, warm=0.0, b=0)
SPD, PITCH = 1.0, 1.05
SWOOSH = True
MUSIC = ('Ts Pmo.mp3', 0.0, -11)
SEGS = [
    dict(s0=4.98, s1=6.54, cams=[(0, B, 0)]),
    dict(s0=0.0, s1=1.52, cams=[(0, FACE, 0), (.45, (370, 520, 600), .5)]),
    dict(s0=1.82, s1=3.38, cams=[(0, (360, 640, 720), 0), (2.35, (400, 600, 600), .6)]),
    dict(s0=6.56, s1=8.02, cams=[(0, A, 0)]),
    dict(s0=10.94, s1=12.66, cams=[(0, B, 0)]),
    dict(s0=12.84, s1=14.86, cams=[(0, B, 0)]),
    dict(s0=17.12, s1=21.18, cams=[(0, TAB, 0)]),
    dict(s0=22.80, s1=24.14, cams=[(0, HAND, 0)]),
    dict(s0=24.80, s1=28.20, cams=[(0, HAND, 0), (26.75, CARD, .35)]),
    dict(s0=28.26, s1=30.0, cams=[(0, FACE, 0)]),
    dict(s0=31.44, s1=33.76, cams=[(0, FACE, 0)]),
]
EXTRA_CAPS = []
def events(et):
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True),
        dict(k='cflash', t=et(0.0, 1)),
        dict(k='tw', text='*Release Day*', t=et(0.30, 1), type=.75, hold=.12, fade=.25),
        dict(k='flash', c='green', t=et(7.50, 3), sfx='ding sfx.mp3'),
        dict(k='hit', f='bell-miss.mp3', t=et(20.98, 6), rel=-7.0),
        dict(k='flash', c='green', t=et(26.80, 8), sfx='anime-wow-sound-effect.mp3', rel=-4.0),
        dict(k='flash', c='green', t=et(33.0, 10), sfx='kaching-sound-fx.mp3', rel=-5.0),
    ]
