S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/nz.mkv'; WORDS = S + '/nico/clips/nz.json'
O = 700.0
def r(t): return round(t - O, 3)
CAP_Y = 1300
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 58
TITLE = ['He turned the whole class *RED*', 'then said "I didnt touch it" {1f62d}']
WM = (S + '/nico/wm.png', 540, 1580, 330)
WORDFIX = {}
SEED = 21; SPD, PITCH = 1.05, 1.07; SWOOSH = True
GRADE = dict(c=1.06, s=1.10, warm=0.0)
MUSIC = None   # user 2026-12-21: no added bg music, the source already has music
def C(cx, h=900, cy=470): return (cx, cy, h)   # crop above Nico's burned-in subtitles (y>930)
SEGS = [
    dict(s0=r(728.80), s1=r(736.90), cams=[(28.800, (1448, 540, 277), 0), (31.133, (904, 467, 935), 0), (31.867, (898, 467, 935), 0), (33.333, (1014, 467, 935), 0), (34.133, (1016, 488, 893), 0), (34.800, (901, 467, 935), 0), (35.100, (1018, 467, 935), 0), (35.833, (904, 467, 935), 0), (36.500, (904, 467, 935), 0)]),
    dict(s0=r(712.00), s1=r(728.70), cams=[(12.000, (960, 470, 935), 0), (13.133, (959, 467, 935), 0), (13.900, (1012, 467, 935), 0), (15.300, (808, 541, 230), 0), (17.433, (1010, 483, 903), 0), (18.433, (917, 467, 935), 0), (19.700, (971, 467, 935), 0), (20.267, (971, 467, 935), 0), (20.533, (805, 305, 232), 0), (22.333, (959, 494, 882), 0), (23.667, (960, 486, 897), 0), (24.300, (898, 485, 900), 0), (25.800, (960, 467, 935), 0), (26.700, (960, 467, 935), 0), (27.433, (903, 490, 890), 0)]),
    dict(s0=r(737.00), s1=r(743.00), cams=[(37.000, (960, 482, 905), 0), (38.167, (1014, 467, 935), 0), (38.433, (902, 467, 935), 0), (39.767, (1448, 540, 272), 0), (41.333, (1014, 467, 935), 0), (42.833, (438, 467, 935), 0)]),
    dict(s0=r(746.55), s1=r(751.50), cams=[(46.550, (960, 470, 935), 0), (47.317, (960, 472, 925), 0), (49.383, (512, 541, 504), 0)]),
    dict(s0=r(753.45), s1=r(762.28), cams=[(53.450, (1325, 331, 405), 0), (55.300, (894, 492, 886), 0), (56.867, (958, 705, 300), 0), (59.233, (1019, 491, 888), 0), (61.500, (894, 492, 886), 0), (61.967, (591, 705, 300), 0)]),
    dict(s0=r(762.55), s1=r(766.30), cams=[(62.550, (1555, 371, 245), 0), (65.067, (1016, 484, 902), 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-10, start=True),
        dict(k='flash', c='red', t=et(r(731.26), 0)),
        dict(k='sfx', f='windows-error-sound_9PcNR0C.mp3', t=et(r(733.2), 0), db=-11, start=True),
        dict(k='cflash', t=et(r(712.02), 1)),
        dict(k='sfx', f='metal-gear-solid-alert-sound-effect.mp3', t=et(r(713.0), 1), db=-11, start=True),
        dict(k='sfx', f='ceeday-huh-sound-effect (1).mp3', t=et(r(716.2), 1), db=-11, start=True),
        dict(k='flash', c='red', t=et(r(722.28), 1)),
        dict(k='sfx', f='shock sfx.mp3', t=et(r(728.18), 1), db=-11, start=True),
        dict(k='cflash', t=et(r(746.57), 3)),
        dict(k='flash', c='green', t=et(r(750.5), 3)),
        dict(k='flash', c='red', t=et(r(760.36), 4)),
        dict(k='sfx', f='vine-boom.mp3', t=et(r(765.82), 5), db=-11, start=True),
    ]
