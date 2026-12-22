S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/call2.mkv'; WORDS = S + '/set7/jr.json'
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 56; CAP_Y = 1420
TITLE = ['Ron *LIED to get %Jynxzi', 'in a ^$100K tournament {1f62d}{1f64f}']
SEED = 411; SPD, PITCH = 1.05, 1.06; SWOOSH = True
GRADE = dict(c=1.05, s=1.08, warm=0.0)
MUSIC = ('fat little chud song.mp3', 0.0, -15)
R = (700, 620, 800); R2 = (740, 620, 640); J = (895, 430, 850); J2 = (895, 400, 700)
def jv(s0, x): return 62 + x - s0
SEGS = [
    dict(s0=35.36, s1=37.50, cams=[(0, R, 0), (36.30, R2, 0)]),
    dict(s0=8.95, s1=10.60, cams=[(0, R, 0)]),
    dict(s0=12.38, s1=13.34, voff=jv(12.38, 3.0), cams=[(0, J, 0)]),
    dict(s0=13.34, s1=15.05, cams=[(0, R, 0)]),
    dict(s0=17.92, s1=18.92, voff=jv(17.92, 44.0), cams=[(0, J2, 0)]),
    dict(s0=18.98, s1=20.42, cams=[(0, R2, 0)]),
    dict(s0=24.48, s1=26.00, voff=jv(24.48, 20.5), cams=[(0, J, 0)]),
    dict(s0=26.00, s1=26.66, cams=[(0, R, 0)]),
    dict(s0=37.52, s1=40.42, cams=[(0, R, 0), (39.0, R2, 0.3)]),
    dict(s0=41.15, s1=42.50, voff=jv(41.15, 51.0), cams=[(0, J, 0)]),
    dict(s0=42.50, s1=43.40, cams=[(0, R, 0)]),
    dict(s0=44.05, s1=47.82, voff=jv(44.05, 24.0), cams=[(0, J, 0), (46.55, J2, 0)]),
    dict(s0=47.82, s1=48.35, cams=[(0, R, 0)]),
    dict(s0=55.90, s1=57.35, cams=[(0, R2, 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True),
        dict(k='cflash', t=et(8.95, 1)),
        dict(k='flash', c='red', t=et(19.75, 5)),
        dict(k='flash', c='green', t=et(38.05, 8)),
        dict(k='cflash', t=et(41.15, 9)),
        dict(k='flash', c='green', t=et(45.0, 11)),
        dict(k='flash', c='red', t=et(56.35, 13), sfx='bell-miss.mp3'),
    ]
