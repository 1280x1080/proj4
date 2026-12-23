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
MUSIC = ('Ts Pmo.mp3', 0.0, -7)
J = (1620, 480, 960); JZ = (1620, 440, 820)
SEGS = [
    dict(s0=13.35, s1=16.60, cams=[(0, J, 0)]),
    dict(s0=4.10, s1=11.90, cams=[(0, J, 0)]),
    dict(s0=18.25, s1=20.40, cams=[(0, J, 0)]),
    dict(s0=24.85, s1=37.85, cams=[(0, J, 0), (30.2, JZ, 0.3), (32.4, J, 0.3)]),
]
# SFX plan (sfx-mastery skill): every sound has a reason, normal cuts stay silent
def events(et):
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True, rel=-8),                            # Swoosh IN keeps its ding (house rule)
        dict(k='riser', t=et(4.10, 1)), dict(k='cflash', t=et(4.10, 1)),                       # hook -> main video, time jump (house rule)
        dict(k='sfx', f='akward sfx.mp3', t=et(11.17, 1) - 0.03, start=True, rel=-9, noduck=True),   # joke on a finished sentence: right after "my brainrots"
        # cut at 18.25: normal cut -> silent. cut at 24.85: voice runs over it -> silent
        dict(k='flash', c='green', t=et(27.44, 3), sfx='money sfx.mp3', sdur=0.55, rel=-6, noduck=True),   # right after "V-Bucks for Christmas?", in the pause
        dict(k='flash', c='red', t=et(30.98, 3), sfx='shock sfx.mp3', rel=-5),                 # twist: "for EVERY occasion"
        dict(k='flash', c='green', t=et(36.92, 3), rel=-8),                                    # after her pause: "GIFT", warm ending
    ]
