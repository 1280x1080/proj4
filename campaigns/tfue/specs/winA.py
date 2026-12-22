S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/winA.mkv'; WORDS = S + '/tfue/winA.json'
LAYOUT = 'split'; SPLIT_T = 0; FT = 840; SPLIT_B = 1920; FACE = (1500, 246, 298, 232); TITLE_STYLE = 'stroke'; TITLE_SIZE = 58; TITLE_UP = 150; CAP_Y = 1120
TITLE = ['%Tfue made a ^$100K tournament', 'and won his *OWN game {1f62d}{1f64f}']
SEED = 403; SPD, PITCH = 1.05, 1.05; SWOOSH = True
GRADE = dict(c=1.05, s=1.06, warm=0.0)
MUSIC = ('Ogryzek - AURA (PHONK).mp3', 0.0, -15)
G = (800, 540, 1080); V = (936, 540, 1080)
SEGS = [
    dict(s0=45.20, s1=47.45, cams=[(0, V, 0)]),
    dict(s0=30.40, s1=34.95, cams=[(0, G, 0)]),
    dict(s0=35.10, s1=39.60, cams=[(0, V, 0)]),
    dict(s0=43.10, s1=52.00, cams=[(0, V, 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True),
        dict(k='flash', c='green', t=et(46.56, 0)),
        dict(k='cflash', t=et(30.40, 1)),
        dict(k='flash', c='red', t=et(33.96, 1), sfx='gunshot-finalshot.mp3'),
        dict(k='cflash', t=et(35.10, 2)),
        dict(k='flash', c='green', t=et(46.56, 3), sfx='correct sfx.mp3'),
        dict(k='flash', c='green', t=et(50.94, 3), sfx='money sfx.mp3'),
    ]
