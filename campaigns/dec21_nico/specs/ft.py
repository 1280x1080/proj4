S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/ft.mkv'; WORDS = S + '/nico/clips/ft.json'
O = 0.0
def r(t): return round(t - O, 3)
CAP_Y = 1300
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 58
TITLE = ['%Bro got blamed for', 'asking for *THIS {1f62d}{1f64f}']
WM = (S + '/nico/wm.png', 540, 1580, 330)
WORDFIX = {}
SEED = 21; SPD, PITCH = 1.05, 1.07; SWOOSH = True
GRADE = dict(c=1.06, s=1.10, warm=0.0)
MUSIC = None   # no added bg music, the source already has music
SEGS = [
    dict(s0=r(35.70), s1=r(37.75), cams=[(35.700, (956, 467, 935), 0), (36.200, (960, 467, 935), 0)]),
    dict(s0=r(13.40), s1=r(17.60), cams=[(13.400, (960, 467, 935), 0)]),
    dict(s0=r(19.95), s1=r(25.10), cams=[(19.950, (960, 467, 935), 0), (20.350, (960, 467, 935), 0), (21.383, (960, 467, 935), 0), (23.717, (960, 467, 935), 0)]),
    dict(s0=r(25.20), s1=r(26.00), cams=[(25.200, (960, 467, 935), 0), (25.600, (960, 467, 935), 0), (25.867, (960, 467, 935), 0)]),
    dict(s0=r(27.00), s1=r(28.40), cams=[(27.000, (960, 467, 935), 0)]),
    dict(s0=r(31.00), s1=r(34.10), cams=[(31.000, (960, 467, 935), 0)]),
    dict(s0=r(34.15), s1=r(41.40), cams=[(34.150, (960, 467, 935), 0), (34.717, (956, 467, 935), 0), (36.217, (960, 467, 935), 0), (37.817, (526, 406, 812), 0), (39.217, (960, 467, 935), 0), (40.283, (960, 467, 935), 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-10, start=True),
        dict(k='flash', c='red', t=et(r(37.54), 0)),
        dict(k='cflash', t=et(r(13.42), 1)),
        dict(k='flash', c='red', t=et(r(17.24), 1)),
        dict(k='ipop', img='speed trying not to scream.jpeg', t=et(r(24.50), 2), sfx='shock sfx.mp3', db=-9),
        dict(k='flash', c='red', t=et(r(34.96), 6)),
        dict(k='flash', c='green', t=et(r(38.34), 6)),
        dict(k='ipop', img='absolute cinema.jpeg', t=et(r(40.18), 6), sfx='vine-boom.mp3', db=-10),
    ]
