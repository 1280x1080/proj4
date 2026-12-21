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
    dict(s0=r(729.40), s1=r(731.85), cams=[(29.400, (1448, 540, 277), 0), (31.133, (904, 467, 935), 0)]),
    dict(s0=r(732.40), s1=r(735.00), cams=[(32.400, (898, 467, 935), 0), (33.333, (1014, 467, 935), 0), (34.133, (1016, 488, 893), 0), (34.800, (901, 467, 935), 0)]),
    dict(s0=r(712.00), s1=r(713.10), cams=[(12.000, (960, 470, 935), 0)]),
    dict(s0=r(713.80), s1=r(717.50), cams=[(13.800, (1012, 467, 935), 0), (15.300, (808, 541, 230), 0), (17.433, (1010, 483, 903), 0)]),
    dict(s0=r(719.60), s1=r(720.75), cams=[(19.600, (971, 467, 935), 0), (20.267, (971, 467, 935), 0), (20.533, (805, 305, 232), 0)]),
    dict(s0=r(724.05), s1=r(725.65), cams=[(24.050, (898, 485, 900), 0)]),
    dict(s0=r(727.40), s1=r(728.85), cams=[(27.400, (903, 490, 890), 0)]),
    dict(s0=r(756.44), s1=r(761.40), cams=[(56.440, (894, 492, 886), 0), (56.867, (958, 705, 300), 0), (59.233, (1019, 491, 888), 0)]),
    dict(s0=r(762.55), s1=r(769.45), cams=[(62.550, (1555, 371, 245), 0), (65.083, (1016, 484, 902), 0), (66.950, (1554, 370, 252), 0), (67.217, (590, 334, 412), 0), (67.717, (1326, 334, 308), 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-10, start=True),
        dict(k='flash', c='red', t=et(r(731.26), 0)),
        dict(k='sfx', f='windows-error-sound_9PcNR0C.mp3', t=et(r(733.20), 1), db=-12, start=True),
        dict(k='cflash', t=et(r(712.02), 2)),
        dict(k='flash', c='red', t=et(r(713.86), 3)),
        dict(k='sfx', f='ceeday-huh-sound-effect (1).mp3', t=et(r(720.44), 4), db=-12, start=True),
        dict(k='sfx', f='shock sfx.mp3', t=et(r(728.18), 6), db=-12, start=True),
        dict(k='cflash', t=et(r(756.52), 7)),
        dict(k='flash', c='green', t=et(r(760.36), 7)),
        dict(k='sfx', f='vine-boom.mp3', t=et(r(768.62), 8), db=-11, start=True),
    ]
