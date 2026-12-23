S = '/tmp/claude-0/s/873993270388/scratchpad'
# Sydeon VOD 2965361933 from about 1:14:19 (= source time 0) + QuarterJade VOD 2965352724 synced. Same moment as viral format 2, own cut.
# KSRC = both facecams side by side, 1080x960 each
SRC = KSRC = '/dev/shm/k/sydB.mkv'; WORDS = '/home/user/proj4/campaigns/dec23_sydeon/specs/sb.json'
LAYOUT = 'split'; FT = 960; FACE = (0, 0, 1080, 960)
TITLE_SIZE = 54
TITLE = ["%Sydeon's *39 year old sister", 'still gets ^V-BUCKS for Christmas {1f62d}']
CAP_Y = 835; CAP_CANVAS = True
SEED = 11; SPD, PITCH = 1.05, 1.05; SWOOSH = True
GRADE = dict(c=1.04, s=1.06, warm=0.0)
MUSIC = ('fat little chud song.mp3', 0.0, -7)
J = (1620, 480, 960); JZ = (1620, 440, 820)
SEGS = [
    dict(s0=13.35, s1=16.60, cams=[(0, J, 0)]),
    dict(s0=4.10, s1=11.90, cams=[(0, J, 0)]),
    dict(s0=18.25, s1=20.40, cams=[(0, J, 0)]),
    dict(s0=24.85, s1=37.85, cams=[(0, J, 0), (30.2, JZ, 0.3), (32.4, J, 0.3)]),
]
def events(et):
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True),
        dict(k='flash', c='red', t=et(15.60, 0)),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(4.10, 1), start=True),
        dict(k='flash', c='green', t=et(10.64, 1), sfx='anime-wow-sound-effect.mp3'),
        dict(k='sfx', f='pop_7e9Is8L.mp3', t=et(18.25, 2), start=True),
        dict(k='cflash', t=et(24.85, 3)),
        dict(k='flash', c='green', t=et(26.38, 3)),
        dict(k='flash', c='red', t=et(31.36, 3), sfx='vine-boom.mp3'),
        dict(k='flash', c='green', t=et(36.92, 3), sfx='correct sfx.mp3'),
    ]
