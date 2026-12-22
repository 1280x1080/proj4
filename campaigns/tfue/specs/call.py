S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/call.mkv'; WORDS = S + '/tfue/call.json'
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 52; CAP_Y = 1290
TITLE = ['%Jynxzi forgot the ^$100K', 'tournament *28 *MINUTES before {1f62d}{1f64f}']
SEED = 401; SPD, PITCH = 1.05, 1.06; SWOOSH = True
GRADE = dict(c=1.05, s=1.08, warm=0.0)
MUSIC = ('@mistfulplays “sus” EXTENDED version ｜ start from 0.00.mp3', 0.0, -15)
R = (700, 620, 800); R2 = (740, 620, 640); J = (895, 430, 850); J2 = (895, 380, 640)
SEGS = [
    dict(s0=15.92, s1=17.46, cams=[(0, R, 0)]),
    dict(s0=19.35, s1=20.95, cams=[(0, R, 0), (19.86, R2, 0)]),
    dict(s0=24.30, s1=25.45, cams=[(0, R, 0)]),
    dict(s0=27.20, s1=28.35, voff=70 + 16.4 - 27.20, cams=[(0, J, 0)]),
    dict(s0=28.50, s1=30.00, cams=[(0, R, 0)]),
    dict(s0=32.50, s1=33.80, voff=70 + 20.3 - 32.50, cams=[(0, J, 0)]),
    dict(s0=33.85, s1=35.55, cams=[(0, R2, 0)]),
    dict(s0=37.95, s1=40.95, voff=70 + 22.7 - 37.95, cams=[(0, J, 0), (39.46, J2, 0)]),
    dict(s0=40.98, s1=41.80, cams=[(0, R2, 0)]),
    dict(s0=50.35, s1=52.45, cams=[(0, R, 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True),
        dict(k='flash', c='red', t=et(20.22, 1)),
        dict(k='cflash', t=et(27.20, 3)),
        dict(k='flash', c='green', t=et(34.40, 6)),
        dict(k='cflash', t=et(37.95, 7)),
        dict(k='flash', c='red', t=et(41.14, 8)),
        dict(k='flash', c='red', t=et(51.52, 9), sfx='bell-miss.mp3'),
    ]
