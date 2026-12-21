S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/nt.mkv'; WORDS = S + '/nico/clips/nt.json'
O = 550.0
def r(t): return round(t - O, 3)
CAP_Y = 1300
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 58
TITLE = ['She ate *MEAT* for $250', 'and never got paid {1f62d}{1f64f}']
WM = (S + '/nico/wm.png', 540, 1580, 330)
WORDFIX = {}
SEED = 21; SPD, PITCH = 1.05, 1.07; SWOOSH = True
GRADE = dict(c=1.06, s=1.10, warm=0.0)
MUSIC = None   # user 2026-12-21: no added bg music, the source already has music
def C(cx, h=900, cy=470): return (cx, cy, h)   # crop above Nico's burned-in subtitles (y>930)
SEGS = [
    dict(s0=r(659.60), s1=r(664.50), cams=[(109.600, (1004, 467, 935), 0), (109.967, (960, 486, 898), 0), (111.500, (900, 467, 935), 0), (112.167, (955, 485, 900), 0), (112.733, (1008, 467, 935), 0), (113.400, (1025, 493, 883), 0)]),
    dict(s0=r(553.60), s1=r(557.85), cams=[(3.600, (884, 503, 864), 0), (6.767, (1028, 467, 935), 0)]),
    dict(s0=r(593.50), s1=r(595.00), cams=[(43.500, (1039, 467, 935), 0), (44.000, (1025, 502, 866), 0)]),
    dict(s0=r(562.75), s1=r(563.95), cams=[(12.750, (963, 485, 900), 0)]),
    dict(s0=r(605.95), s1=r(609.35), cams=[(55.950, (894, 467, 935), 0), (57.217, (1460, 540, 295), 0)]),
    dict(s0=r(636.10), s1=r(644.00), cams=[(86.100, (909, 467, 935), 0), (86.767, (1460, 540, 295), 0), (87.267, (908, 467, 935), 0), (90.000, (945, 845, 300), 0)]),
    dict(s0=r(648.00), s1=r(658.30), cams=[(98.000, (912, 467, 935), 0), (99.500, (1036, 467, 935), 0), (101.333, (960, 486, 898), 0), (102.133, (1460, 540, 295), 0), (103.867, (960, 485, 900), 0), (105.233, (985, 485, 900), 0), (105.667, (909, 467, 935), 0), (106.433, (960, 486, 898), 0), (107.667, (958, 485, 900), 0)]),
    dict(s0=r(667.35), s1=r(673.55), cams=[(117.350, (960, 509, 852), 0), (119.350, (953, 485, 900), 0), (121.083, (960, 509, 852), 0), (121.750, (1460, 540, 295), 0)]),
    dict(s0=r(680.95), s1=r(682.90), cams=[(130.950, (1039, 512, 846), 0), (131.417, (958, 485, 900), 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-10, start=True),
        dict(k='flash', c='red', t=et(r(664.19), 0)),
        dict(k='cflash', t=et(r(553.62), 1)),
        dict(k='flash', c='green', t=et(r(555.56), 1)),
        dict(k='sfx', f='money sfx.mp3', t=et(r(594.51), 2), db=-11, start=True),
        dict(k='sfx', f='akward sfx.mp3', t=et(r(563.0), 3), db=-11, start=True),
        dict(k='sfx', f='vine-boom.mp3', t=et(r(609.03), 4), db=-11, start=True),
        dict(k='cflash', t=et(r(636.12), 5)),
        dict(k='flash', c='red', t=et(r(653.22), 6)),
        dict(k='sfx', f='bell-miss.mp3', t=et(r(654.02), 6), db=-11, start=True),
        dict(k='sfx', f='windows-error-sound_9PcNR0C.mp3', t=et(r(672.07), 7), db=-11, start=True),
        dict(k='flash', c='red', t=et(r(682.11), 8)),
        dict(k='sfx', f='vine-boom.mp3', t=et(r(682.11), 8), db=-11, start=True),
    ]
