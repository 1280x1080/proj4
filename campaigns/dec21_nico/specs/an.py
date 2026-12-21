S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/an.mkv'; WORDS = S + '/nico/clips/an.json'
O = 0.0
def r(t): return round(t - O, 3)
CAP_Y = 1300
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 58
TITLE = ['%Bro stole her *NAME', 'in a ^Zoom class {1f62d}{1f64f}']
WM = (S + '/nico/wm.png', 540, 1580, 330)
WORDFIX = {}
SEED = 21; SPD, PITCH = 1.05, 1.07; SWOOSH = True
GRADE = dict(c=1.06, s=1.10, warm=0.0)
MUSIC = None   # no added bg music, the source already has music
SEGS = [
    dict(s0=r(64.85), s1=r(67.30), cams=[(64.850, (960, 467, 935), 0), (65.217, (759, 538, 262), 0), (66.917, (960, 467, 935), 0)]),
    dict(s0=r(22.30), s1=r(25.25), cams=[(22.300, (965, 538, 320), 0), (22.867, (1106, 615, 639), 0), (24.100, (964, 537, 307), 0)]),
    dict(s0=r(29.35), s1=r(32.25), cams=[(29.350, (1000, 540, 1000), 0), (30.650, (960, 467, 935), 0), (31.050, (960, 401, 803), 0)]),
    dict(s0=r(32.44), s1=r(34.85), cams=[(32.440, (962, 532, 326), 0)]),
    dict(s0=r(43.05), s1=r(44.00), cams=[(43.050, (965, 210, 317), 0), (43.850, (960, 467, 935), 0)]),
    dict(s0=r(56.30), s1=r(58.85), cams=[(56.300, (960, 467, 935), 0), (56.667, (960, 467, 935), 0), (58.833, (759, 404, 529), 0)]),
    dict(s0=r(61.50), s1=r(64.30), cams=[(61.500, (961, 480, 520), 0), (62.267, (960, 467, 935), 0), (62.900, (960, 467, 935), 0)]),
    dict(s0=r(64.85), s1=r(67.30), cams=[(64.850, (960, 467, 935), 0), (65.217, (760, 532, 262), 0), (66.917, (960, 467, 935), 0)]),
    dict(s0=r(68.90), s1=r(71.45), cams=[(68.900, (882, 467, 935), 0), (69.267, (1230, 270, 262), 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-10, start=True),
        dict(k='flash', c='red', t=et(r(67.04), 0)),
        dict(k='cflash', t=et(r(22.32), 1)),
        dict(k='ipop', img='speed try not to laugh.jpeg', t=et(r(31.62), 2), sfx='shock sfx.mp3', db=-9),
        dict(k='flash', c='green', t=et(r(43.92), 4)),
        dict(k='flash', c='red', t=et(r(64.06), 6)),
        dict(k='ipop', img='speed trying not to scream.jpeg', t=et(r(67.04), 7), sfx='vine-boom.mp3', db=-10),
    ]
