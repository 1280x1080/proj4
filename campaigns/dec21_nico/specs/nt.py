S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/nt.mkv'; WORDS = S + '/nico/clips/nt.json'
O = 550.0
def r(t): return round(t - O, 3)
CAP_Y = 1300
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 58
TITLE = ['Vegan ate ^MEAT ^for ^$250', 'and then this happened... {1f62d}{1f64f}']
WM = (S + '/nico/wm.png', 540, 1580, 330)
WORDFIX = {}
SEED = 21; SPD, PITCH = 1.05, 1.07; SWOOSH = True
GRADE = dict(c=1.06, s=1.10, warm=0.0)
MUSIC = None   # user 2026-12-21: no added bg music, the source already has music
def C(cx, h=900, cy=470): return (cx, cy, h)   # crop above Nico's burned-in subtitles (y>930)
SEGS = [
    dict(s0=r(659.60), s1=r(661.70), cams=[(109.600, (1004, 467, 935), 0), (109.967, (960, 486, 898), 0), (111.500, (900, 467, 935), 0)]),
    dict(s0=r(680.95), s1=r(683.35), cams=[(130.950, (1039, 512, 846), 0), (131.417, (958, 485, 900), 0), (133.183, (1023, 467, 935), 0)]),
    dict(s0=r(591.50), s1=r(595.05), cams=[(41.500, (895, 467, 935), 0), (42.967, (1039, 467, 935), 0), (44.000, (1025, 502, 866), 0)]),
    dict(s0=r(558.00), s1=r(560.80), cams=[(8.000, (1548, 540, 330), 0)]),
    dict(s0=r(605.95), s1=r(609.40), cams=[(55.950, (894, 467, 935), 0), (57.217, (1460, 540, 295), 0)]),
    dict(s0=r(638.80), s1=r(641.05), cams=[(88.800, (908, 467, 935), 0), (90.000, (945, 845, 300), 0)]),
    dict(s0=r(648.00), s1=r(650.95), cams=[(98.000, (912, 467, 935), 0), (99.500, (1036, 467, 935), 0)]),
    dict(s0=r(653.60), s1=r(655.15), cams=[(103.600, (1460, 540, 295), 0), (103.867, (960, 485, 900), 0)]),
    dict(s0=r(670.50), s1=r(673.80), cams=[(120.500, (953, 485, 900), 0), (121.067, (960, 509, 852), 0), (121.733, (1460, 540, 295), 0)]),
    dict(s0=r(662.90), s1=r(664.80), cams=[(112.900, (1008, 467, 935), 0), (113.400, (1025, 493, 883), 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-10, start=True),
        dict(k='flash', c='red', t=et(r(682.11), 1)),
        dict(k='cflash', t=et(r(591.52), 2)),
        dict(k='flash', c='green', t=et(r(593.19), 2)),
        dict(k='sfx', f='money sfx.mp3', t=et(r(594.51), 2), db=-12, start=True),
        dict(k='flash', c='green', t=et(r(609.03), 4)),
        dict(k='sfx', f='akward sfx.mp3', t=et(r(648.56), 6), db=-12, start=True),
        dict(k='flash', c='red', t=et(r(671.93), 8)),
        dict(k='sfx', f='vine-boom.mp3', t=et(r(664.19), 9), db=-11, start=True),
    ]
