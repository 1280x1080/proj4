S = '/tmp/claude-0/s/873993270388/scratchpad'
# Sydeon VOD 2965361933 from about 55:09 (= source time 0). Same moment as viral format 1, own cut.
SRC = KSRC = '/dev/shm/k/sydA.mkv'; WORDS = '/home/user/proj4/campaigns/dec23_sydeon/specs/sa.json'
LAYOUT = 'split'; FT = 800; FACE = (0, 768, 419, 310)
TITLE = ['Bro tried to *STEAL from', '%Sydeon and instantly ^REGRETTED it {1f62d}']
TITLE_SIZE = 50
CAP_Y = 1060; CAP_CANVAS = True
SEED = 5; SPD, PITCH = 1.05, 1.05; SWOOSH = True
GRADE = dict(c=1.04, s=1.06, warm=0.0)
MUSIC = ('Subway Surfers.mp3', 0.0, -17)
G = (900, 600, 940); T = (960, 600, 760)
SEGS = [
    dict(s0=14.30, s1=16.45, cams=[(0, G, 0), (14.75, T, 0.25)]),
    dict(s0=4.10, s1=7.55, cams=[(0, G, 0)]),
    dict(s0=8.35, s1=19.00, cams=[(0, G, 0), (14.75, T, 0.25), (16.5, G, 0.25)]),
    dict(s0=21.00, s1=23.15, cams=[(0, G, 0)]),
    dict(s0=25.40, s1=27.20, cams=[(0, G, 0)]),
    dict(s0=29.20, s1=31.40, cams=[(0, G, 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True),
        dict(k='flash', c='red', t=et(15.74, 0)),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(4.10, 1), start=True),
        dict(k='flash', c='green', t=et(11.92, 2), sfx='money sfx.mp3'),
        dict(k='flash', c='red', t=et(14.92, 2), sfx='metal-gear-solid-alert-sound-effect.mp3'),
        dict(k='cflash', t=et(21.00, 3)),
        dict(k='sfx', f='minecraft_hit_soundmp3converter.mp3', t=et(25.52, 4), start=True),
        dict(k='flash', c='green', t=et(30.70, 5)),
    ]
