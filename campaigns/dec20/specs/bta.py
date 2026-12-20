S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/bta.mkv'; WORDS = S + '/camp10/clips/bta.json'
O = 740.0
def r(t): return round(t - O, 3)
CAP_Y = 1340
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 64
TITLE = ['Everyone blamed *HER* but he', 'had the mayo dessert {1f62d}{1f64f}']
WM = (S + '/camp10/src/wm.png', 540, 1572, 520)
SEED = 101; SPD, PITCH = 1.05, 1.07; SWOOSH = True
GRADE = dict(c=1.06, s=1.10, warm=0.0)
MUSIC = ('@mistfulplays “sus” EXTENDED version ｜ start from 0.00.mp3', 0.0, -13)
def C(cx, h=1080, cy=540): return (cx, cy, h)
SEGS = [
    dict(s0=r(810.22), s1=r(811.70), cams=[(0, C(1000, 1000, 520), 0)]),
    dict(s0=r(813.92), s1=r(814.72), cams=[(0, C(1100), 0)]),
    dict(s0=r(756.54), s1=r(759.05), cams=[(0, C(960), 0)]),
    dict(s0=r(875.58), s1=r(879.95), cams=[(0, C(720), 0)]),
    dict(s0=r(886.80), s1=r(889.05), cams=[(0, C(960), 0)]),
    dict(s0=r(891.00), s1=r(892.98), cams=[(0, C(1000), 0)]),
    dict(s0=r(898.00), s1=r(900.67), cams=[(0, C(960), 0)]),
    dict(s0=r(900.67), s1=r(908.60), cams=[(0, C(900), 0)]),
    dict(s0=r(944.81), s1=r(945.90), cams=[(0, C(900, 1000, 500), 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, db=-8, start=True),
        dict(k='cflash', t=et(r(756.54), 2)),
        dict(k='flash', c='red', t=et(r(758.72), 2)),
        dict(k='cflash', t=et(r(886.80), 4)),
        dict(k='sfx', f='sudden-suspense-sound-effect.mp3', t=et(r(898.0), 6), db=-10, start=True),
        dict(k='flash', c='green', t=et(r(907.45), 7)),
    ]
