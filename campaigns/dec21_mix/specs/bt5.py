S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/bt5.mkv'; WORDS = S + '/camp10/clips/bt5.json'
O = 40.0
def r(t): return round(t - O, 3)
CAP_Y = 960
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 58
TITLE = ['He secretly ate *WORMS* and', 'called it ^pleasure {1f62d}{1f64f}']
WM = (S + '/camp10/src/wm.png', 540, 1572, 520)
# hook = Phil "I ate worms, baby. I ate all the worms." -> camera flash rewind -> mealworms stuffed in one chicken -> Phil: pure comfort food, just about pleasure -> "it's all gone, baby" -> "it can't be Phil" -> reveal 3 2 1 -> Phil's "real low point in my life" worm story -> Verna "oh no"
WORDFIX = {}
SEED = 307; SPD, PITCH = 1.05, 1.07; SWOOSH = True
GRADE = dict(c=1.06, s=1.10, warm=0.0)
MUSIC = ('One Piece OST - Mother Sea (First Part) [Extended Version] [o231fOo8cNg] start from 0.50.mp3', 0.0, -12)
def C(cx, h=1080, cy=540): return (cx, cy, h)
SEGS = [
    dict(s0=r(318.20), s1=r(322.00), cams=[(0, C(560, 620, 330), 0), (r(319.92), C(1000), 0), (r(320.88), C(880), 0)]),
    dict(s0=r(84.10), s1=r(90.15), cams=[(0, C(820), 0), (r(86.92), C(960), 0), (r(88.68), C(880), 0), (r(89.80), C(1060), 0)]),
    dict(s0=r(184.40), s1=r(190.60), cams=[(0, C(960), 0), (r(185.32), C(960), 0)]),
    dict(s0=r(230.45), s1=r(233.15), cams=[(0, C(960), 0), (r(230.68), C(760), 0), (r(231.52), C(1020), 0), (r(232.60), C(1080), 0)]),
    dict(s0=r(299.35), s1=r(300.85), cams=[(0, C(960), 0)]),
    dict(s0=r(314.10), s1=r(317.70), cams=[(0, C(920), 0), (r(315.92), C(960), 0), (r(317.16), C(760), 0)]),
    dict(s0=r(325.55), s1=r(339.95), cams=[(0, C(1000), 0), (r(327.48), C(760), 0), (r(329.64), C(1000), 0), (r(330.52), C(1180), 0),
                                       (r(332.84), C(920), 0), (r(333.84), C(860), 0), (r(336.72), C(960), 0), (r(337.60), C(960), 0), (r(339.20), C(1080), 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True),
        dict(k='flash', c='red', t=et(r(318.77), 0)),
        dict(k='cflash', t=et(r(84.10), 1)),
        dict(k='flash', c='red', t=et(r(88.01), 1)),
        dict(k='flash', c='green', t=et(r(189.99), 2)),
        dict(k='ipop', img='speed trying not to scream.jpeg', t=et(r(232.63), 3)),
        dict(k='cflash', t=et(r(314.10), 5)),
        dict(k='flash', c='red', t=et(r(334.74), 6)),
        dict(k='ipop', img='absolute cinema.jpeg', t=et(r(339.20), 6), sfx='vine-boom.mp3'),
    ]
