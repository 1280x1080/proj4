S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/hj.mkv'; WORDS = S + '/nico/clips/hj.json'
O = 0.0
def r(t): return round(t - O, 3)
CAP_Y = 1300
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 58
TITLE = ['%Bro made her *SNAP in', 'a ^Zoom meeting {1f62d}{1f64f}']
WM = (S + '/nico/wm.png', 540, 1580, 330)
WORDFIX = {}
SEED = 21; SPD, PITCH = 1.05, 1.07; SWOOSH = True
GRADE = dict(c=1.06, s=1.10, warm=0.0)
MUSIC = None   # no added bg music, the source already has music
SEGS = [
    dict(s0=r(123.85), s1=r(126.90), cams=[(123.850, (960, 467, 935), 0), (124.117, (960, 540, 319), 0), (125.450, (960, 467, 935), 0), (126.717, (960, 467, 935), 0)]),
    dict(s0=r(17.25), s1=r(18.30), cams=[(17.250, (535, 294, 474), 0)]),
    dict(s0=r(20.55), s1=r(24.30), cams=[(20.550, (1387, 778, 479), 0), (22.283, (1000, 500, 900), 0), (23.383, (1387, 778, 479), 0)]),
    dict(s0=r(63.25), s1=r(65.85), cams=[(63.250, (393, 858, 318), 0)]),
    dict(s0=r(66.00), s1=r(66.95), cams=[(66.000, (960, 218, 315), 0), (66.333, (960, 540, 1000), 0)]),
    dict(s0=r(79.00), s1=r(83.50), cams=[(79.000, (960, 467, 935), 0), (79.933, (393, 218, 315), 0), (81.333, (960, 467, 935), 0), (83.000, (962, 539, 240), 0)]),
    dict(s0=r(98.30), s1=r(100.15), cams=[(98.300, (960, 467, 935), 0), (100.100, (393, 858, 316), 0)]),
    dict(s0=r(115.30), s1=r(122.10), cams=[(115.300, (960, 467, 935), 0), (115.967, (393, 858, 318), 0), (116.833, (960, 467, 935), 0), (118.500, (960, 467, 935), 0), (119.867, (960, 540, 318), 0), (121.367, (960, 467, 935), 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, db=-10, start=True),
        dict(k='flash', c='red', t=et(r(126.28), 0)),
        dict(k='cflash', t=et(r(17.27), 1)),
        dict(k='ipop', img='speed try not to laugh.jpeg', t=et(r(22.90), 2), sfx='shock sfx.mp3'),
        dict(k='flash', c='red', t=et(r(66.48), 4)),
        dict(k='ipop', img='speed trying not to scream.jpeg', t=et(r(98.30), 6), sfx='vine-boom.mp3'),
        dict(k='flash', c='red', t=et(r(118.60), 7)),
    ]
