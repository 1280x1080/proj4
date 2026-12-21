S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/pr.mkv'; WORDS = S + '/nico/clips/pr.json'
O = 0.0
def r(t): return round(t - O, 3)
CAP_Y = 1300
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 58
TITLE = ['%Bro said his name was', '*THIS in a ^pronoun class {1f62d}{1f64f}']
WM = (S + '/nico/wm.png', 540, 1580, 330)
WORDFIX = {}
SEED = 21; SPD, PITCH = 1.05, 1.07; SWOOSH = True
GRADE = dict(c=1.06, s=1.10, warm=0.0)
MUSIC = None   # no added bg music, the source already has music
SEGS = [
    dict(s0=r(96.60), s1=r(100.60), cams=[(96.600, (960, 467, 935), 0), (98.033, (960, 467, 935), 0), (99.000, (960, 467, 935), 0), (100.567, (960, 467, 935), 0)]),
    dict(s0=r(16.55), s1=r(22.40), cams=[(16.550, (748, 178, 236), 0), (17.017, (960, 467, 935), 0), (17.950, (960, 467, 935), 0), (18.750, (960, 467, 935), 0), (19.283, (960, 467, 935), 0), (20.117, (1000, 467, 935), 0), (20.883, (960, 467, 935), 0), (21.383, (960, 467, 935), 0), (21.983, (755, 467, 935), 0)]),
    dict(s0=r(26.85), s1=r(29.30), cams=[(26.850, (260, 274, 260), 0), (27.983, (750, 467, 935), 0), (28.617, (960, 467, 935), 0)]),
    dict(s0=r(30.15), s1=r(35.70), cams=[(30.150, (960, 467, 935), 0), (31.250, (960, 467, 935), 0), (32.717, (1185, 541, 250), 0), (33.517, (960, 467, 935), 0), (34.117, (752, 467, 935), 0), (35.283, (1096, 477, 915), 0), (35.650, (744, 467, 935), 0)]),
    dict(s0=r(88.70), s1=r(92.40), cams=[(88.700, (850, 540, 1080), 0), (89.467, (727, 548, 774), 0), (90.400, (285, 285, 250), 0), (91.867, (960, 467, 935), 0), (92.267, (960, 467, 935), 0)]),
    dict(s0=r(101.50), s1=r(105.95), cams=[(101.500, (960, 467, 935), 0), (103.133, (960, 467, 935), 0), (104.033, (960, 467, 935), 0), (105.200, (960, 467, 935), 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, db=-10, start=True),
        dict(k='flash', c='red', t=et(r(99.40), 0)),
        dict(k='cflash', t=et(r(16.57), 1)),
        dict(k='ipop', img='an iq too high.jpeg', t=et(r(19.70), 1), ax=0.0, sfx='vine-boom.mp3', db=-10),
        dict(k='flash', c='green', t=et(r(28.12), 2)),
        dict(k='ipop', img='speed try not to laugh.jpeg', t=et(r(35.50), 3), sfx='shock sfx.mp3', db=-9),
        dict(k='flash', c='green', t=et(r(91.88), 4)),
        dict(k='ipop', img='absolute cinema.jpeg', t=et(r(104.72), 5), sfx='vine-boom.mp3', db=-10),
    ]
