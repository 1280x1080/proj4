S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/ct.mkv'; WORDS = S + '/nico/clips/ct.json'
O = 0.0
def r(t): return round(t - O, 3)
CAP_Y = 1410
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 58
TITLE = ['%Bro asked if this was a *CULT', 'and they said ^THIS {1f62d}{1f64f}']
WM = (S + '/nico/wm.png', 540, 1580, 330)
WORDFIX = {}
SEED = 21; SPD, PITCH = 1.05, 1.07; SWOOSH = True
GRADE = dict(c=1.06, s=1.10, warm=0.0)
MUSIC = None   # no added bg music, the source already has music
SEGS = [
    dict(s0=r(36.40), s1=r(37.95), cams=[(36.400, (960, 435, 868), 0), (37.400, (1520, 220, 312), 0)]),
    dict(s0=r(8.30), s1=r(11.98), cams=[(8.300, (1124, 512, 700), 0)]),
    dict(s0=r(13.85), s1=r(14.75), cams=[(13.850, (960, 435, 868), 0), (14.683, (1187, 540, 250), 0)]),
    dict(s0=r(16.55), s1=r(17.35), cams=[(16.550, (875, 435, 868), 0)]),
    dict(s0=r(36.40), s1=r(43.62), cams=[(36.400, (960, 435, 868), 0), (37.400, (945, 220, 312), 0), (38.067, (960, 435, 868), 0), (38.933, (945, 220, 312), 0), (40.667, (960, 435, 868), 0), (42.267, (960, 435, 868), 0), (42.767, (960, 435, 868), 0)]),
    dict(s0=r(45.60), s1=r(51.42), cams=[(45.600, (950, 543, 308), 0), (45.900, (960, 435, 868), 0), (47.933, (960, 435, 868), 0), (48.533, (960, 435, 868), 0), (49.400, (960, 435, 868), 0), (50.200, (945, 220, 312), 0)]),
    dict(s0=r(81.55), s1=r(83.98), cams=[(81.550, (960, 435, 868), 0), (82.650, (960, 435, 868), 0), (83.150, (960, 435, 868), 0)]),
    dict(s0=r(87.66), s1=r(89.10), cams=[(87.660, (960, 435, 868), 0), (88.027, (960, 435, 868), 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True),
        dict(k='cflash', t=et(r(8.32), 1)),
        dict(k='flash', c='red', t=et(r(14.20), 2)),
        dict(k='flash', c='red', t=et(r(36.90), 4)),
        dict(k='ipop', img='an iq too high.jpeg', t=et(r(42.40), 4), ax=0.0, sfx='vine-boom.mp3'),
        dict(k='flash', c='green', t=et(r(48.50), 5)),
        dict(k='cflash', t=et(r(81.55), 6)),
        dict(k='flash', c='red', t=et(r(88.40), 7)),
    ]
