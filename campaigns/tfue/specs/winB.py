S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/winB.mkv'; WORDS = S + '/tfue/winB.json'
LAYOUT = 'split'; SPLIT_T = 0; FT = 840; SPLIT_B = 1920; FACE = (1500, 246, 298, 232); TITLE_STYLE = 'box_white'; TITLE_SIZE = 54; TITLE_UP = 75; CAP_Y = 1120
TITLE = ['*1 *GUY left in a ^$100K cup', 'and NOBODY can find him {1f62d}{1f64f}']
SEED = 404; SPD, PITCH = 1.05, 1.05; SWOOSH = True
GRADE = dict(c=1.05, s=1.06, warm=0.0)
MUSIC = ('Ogryzek - EMPIRE Slowed (Official Visualiser).mp3', 0.0, -15)
G = (800, 540, 1080); V = (936, 540, 1080)
SEGS = [
    dict(s0=17.20, s1=22.90, cams=[(0, G, 0)]),
    dict(s0=28.65, s1=35.85, cams=[(0, G, 0)]),
    dict(s0=43.00, s1=45.60, cams=[(0, G, 0)]),
    dict(s0=47.90, s1=55.20, cams=[(0, G, 0), (50.0, V, 0.3)]),
]
def events(et):
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True),
        dict(k='flash', c='red', t=et(20.18, 0), sfx='gunshot-sound.mp3'),
        dict(k='cflash', t=et(28.65, 1)),
        dict(k='flash', c='green', t=et(32.80, 1)),
        dict(k='cflash', t=et(43.00, 2)),
        dict(k='flash', c='red', t=et(45.04, 2)),
        dict(k='flash', c='green', t=et(51.18, 3), sfx='correct sfx.mp3'),
    ]
