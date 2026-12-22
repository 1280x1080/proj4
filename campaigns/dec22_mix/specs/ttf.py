S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/tatH.mkv'; WORDS = S + '/camp10/clips/tatG.json'
LAYOUT = 'split'; SPLIT_T = 420; FT = 890; SPLIT_B = 1500; FACE = (0, 405, 475, 205)
TITLE_STYLE = 'box_white'; TITLE_SIZE = 54; TITLE_UP = 60
TITLE = ['Bro put *HOT *SAUCE on WHAT', 'in front of ^TimTheTatman {1f480}']
CAP_Y = 890; CAP_CANVAS = True
# hook = "that's fucking disgusting" -> camera flash rewind -> what'd you say Danny -> I got food -> a pound of broccoli -> Frank's on it -> disgusting -> huh? what do you mean huh -> Tim retells it -> hot sauce on broccoli -> butter defence
WORDFIX = {}
SEED = 307; SPD, PITCH = 1.05, 1.05; SWOOSH = True
GRADE = dict(c=1.04, s=1.06, warm=0.0)
MUSIC = ('sinking tung.mp3', 0.0, -17)
G = (1200, 540, 813)
SEGS = [
    dict(s0=15.30, s1=17.25, cams=[(0, G, 0)]),
    dict(s0=1.35, s1=2.45, cams=[(0, G, 0)]),
    dict(s0=5.05, s1=8.20, cams=[(0, G, 0)]),
    dict(s0=9.20, s1=17.25, cams=[(0, G, 0)]),
    dict(s0=18.20, s1=32.75, cams=[(0, G, 0)]),
    dict(s0=42.48, s1=48.50, cams=[(0, G, 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True),
        dict(k='flash', c='red', t=et(16.54, 0)),
        dict(k='cflash', t=et(1.35, 1)),
        dict(k='flash', c='green', t=et(12.50, 3)),
        dict(k='flash', c='red', t=et(16.54, 3)),
        dict(k='flash', c='green', t=et(25.36, 4)),
        dict(k='flash', c='red', t=et(29.24, 4)),
        dict(k='cflash', t=et(42.48, 5)),
        dict(k='flash', c='green', t=et(45.52, 5)),
    ]
