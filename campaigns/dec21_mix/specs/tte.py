S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/tatF.mkv'; WORDS = S + '/camp10/clips/tatF.json'
LAYOUT = 'split'; SPLIT_T = 420; FT = 890; SPLIT_B = 1500; FACE = (0, 405, 475, 205)
TITLE_STYLE = 'box_white'; TITLE_SIZE = 54; TITLE_UP = 60
TITLE = ['^TimTheTatman explained his', 'death like *THIS* {1f480}']
CAP_Y = 890; CAP_CANVAS = True
# hook = "bro shooting my thing out of the sky, is this guy f'ing serious?" -> camera flash rewind -> the fight on the hill -> oh no, they hold us out -> we saved that (RUN SAVED) -> should've left, bad crash pad -> good news we saved it -> "I just froze like a little antelope in Africa and saw the pack of lions"
WORDFIX = {}
SEED = 306; SPD, PITCH = 1.05, 1.05; SWOOSH = True
GRADE = dict(c=1.04, s=1.06, warm=0.0)
MUSIC = ('joyful - chess (slowed).mp3', 0.0, -17)
G = (1200, 540, 813)
SEGS = [
    dict(s0=92.90, s1=96.35, cams=[(0, G, 0)]),
    dict(s0=28.00, s1=30.75, cams=[(0, G, 0)]),
    dict(s0=32.55, s1=41.30, cams=[(0, G, 0)]),
    dict(s0=43.95, s1=45.70, cams=[(0, G, 0)]),
    dict(s0=63.80, s1=66.60, cams=[(0, G, 0)]),
    dict(s0=86.95, s1=96.35, cams=[(0, G, 0)]),
    dict(s0=99.20, s1=102.05, cams=[(0, G, 0)]),
    dict(s0=164.50, s1=175.80, cams=[(0, G, 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True),
        dict(k='flash', c='red', t=et(95.80, 0)),
        dict(k='cflash', t=et(28.00, 1)),
        dict(k='flash', c='red', t=et(39.10, 2)),
        dict(k='cflash', t=et(63.80, 4)),
        dict(k='flash', c='green', t=et(101.60, 6)),
        dict(k='ipop', img='crying reading golden paper.jpeg', t=et(171.30, 7), sfx='vine-boom.mp3'),
        dict(k='flash', c='red', t=et(174.00, 7)),
    ]
