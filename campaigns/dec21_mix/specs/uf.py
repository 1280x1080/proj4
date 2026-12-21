S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/uf.mkv'; WORDS = S + '/nico/clips/uf.json'
O = 0.0
def r(t): return round(t - O, 3)
CAP_Y = 1300
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 58
TITLE = ['%Bro got *ROASTED* for', 'trolling a ^Zoom call {1f62d}{1f64f}']
WM = (S + '/nico/wm.png', 540, 1580, 330)
WORDFIX = {}
SEED = 21; SPD, PITCH = 1.05, 1.07; SWOOSH = True
GRADE = dict(c=1.06, s=1.10, warm=0.0)
MUSIC = None   # no added bg music, the source already has music
SEGS = [
    dict(s0=r(82.10), s1=r(83.30), cams=[(82.100, (960, 440, 860), 0), (82.633, (960, 440, 860), 0)]),
    dict(s0=r(6.05), s1=r(11.98), cams=[(6.050, (960, 440, 860), 0), (8.817, (960, 440, 860), 0), (9.683, (1540, 470, 760), 0), (11.150, (960, 440, 860), 0)]),
    dict(s0=r(20.45), s1=r(23.95), cams=[(20.450, (960, 440, 860), 0), (21.950, (960, 440, 860), 0), (23.317, (960, 440, 860), 0)]),
    dict(s0=r(40.50), s1=r(44.50), cams=[(40.500, (960, 440, 860), 0), (41.667, (960, 440, 860), 0), (43.567, (960, 440, 860), 0)]),
    dict(s0=r(54.25), s1=r(58.50), cams=[(54.250, (1100, 440, 860), 0), (58.417, (960, 440, 860), 0)]),
    dict(s0=r(74.95), s1=r(83.30), cams=[(74.950, (960, 440, 860), 0), (76.017, (1100, 440, 860), 0), (78.083, (1490, 440, 860), 0), (78.550, (1490, 440, 860), 0), (80.617, (1000, 440, 860), 0), (82.050, (960, 440, 860), 0), (82.650, (960, 440, 860), 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True),
        dict(k='cflash', t=et(r(6.07), 1)),
        dict(k='flash', c='red', t=et(r(6.66), 1)),
        dict(k='flash', c='red', t=et(r(20.98), 2)),
        dict(k='ipop', img='an iq too high.jpeg', t=et(r(22.54), 2), ax=0.0, sfx='vine-boom.mp3'),
        dict(k='flash', c='green', t=et(r(43.76), 3)),
        dict(k='ipop', img='speed trying not to scream.jpeg', t=et(r(56.92), 4), sfx='shock sfx.mp3'),
        dict(k='flash', c='red', t=et(r(75.02), 5)),
        dict(k='ipop', img='speed try not to laugh.jpeg', t=et(r(82.14), 5), sfx='shock sfx.mp3'),
    ]
