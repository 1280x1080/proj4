S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/gl.mkv'; WORDS = S + '/nico/clips/gl.json'
O = 0.0
def r(t): return round(t - O, 3)
CAP_Y = 1300
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 58
TITLE = ['%Bro whacked a *TURKEY', 'for a ^VEGAN class {1f62d}{1f64f}']
WM = (S + '/nico/wm.png', 540, 1580, 330)
WORDFIX = {}
SEED = 21; SPD, PITCH = 1.05, 1.07; SWOOSH = True
GRADE = dict(c=1.06, s=1.10, warm=0.0)
MUSIC = None   # no added bg music, the source already has music
SEGS = [
    dict(s0=r(49.70), s1=r(52.40), cams=[(49.700, (960, 467, 935), 0)]),
    dict(s0=r(11.55), s1=r(13.45), cams=[(11.550, (960, 467, 935), 0), (12.650, (960, 467, 935), 0)]),
    dict(s0=r(20.50), s1=r(23.30), cams=[(20.500, (960, 467, 935), 0), (21.067, (960, 467, 935), 0)]),
    dict(s0=r(24.55), s1=r(27.50), cams=[(24.550, (470, 285, 506), 0)]),
    dict(s0=r(31.15), s1=r(32.35), cams=[(31.150, (960, 467, 935), 0)]),
    dict(s0=r(36.80), s1=r(39.30), cams=[(36.800, (960, 467, 935), 0), (39.200, (960, 467, 935), 0)]),
    dict(s0=r(42.10), s1=r(52.40), cams=[(42.100, (960, 467, 935), 0), (42.733, (1250, 728, 376), 0), (48.633, (960, 467, 935), 0), (49.900, (960, 467, 935), 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, db=-10, start=True),
        dict(k='flash', c='red', t=et(r(51.98), 0)),
        dict(k='cflash', t=et(r(11.57), 1)),
        dict(k='ipop', img='an iq too high.jpeg', t=et(r(23.00), 2), ax=0.0, sfx='vine-boom.mp3', db=-10),
        dict(k='flash', c='red', t=et(r(38.32), 5)),
        dict(k='flash', c='red', t=et(r(48.28), 6)),
        dict(k='ipop', img='patrick star water jug head.jpeg', t=et(r(50.68), 6), sfx='windows-error-sound_9PcNR0C.mp3', db=-9),
    ]
