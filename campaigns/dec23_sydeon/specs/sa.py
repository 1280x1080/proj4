S = '/tmp/claude-0/s/873993270388/scratchpad'
# Sydeon VOD 2965361933 from about 55:09 (= source time 0). Same moment as viral format 1, own cut.
SRC = KSRC = '/dev/shm/k/sydA.mkv'; WORDS = '/home/user/proj4/campaigns/dec23_sydeon/specs/sa.json'
LAYOUT = 'split'; FT = 800; FACE = (0, 768, 419, 310)
TITLE = ['Bro tried to *STEAL from', '%Sydeon and instantly ^REGRETTED it {1f62d}']
TITLE_SIZE = 50
CAP_Y = 1060; CAP_CANVAS = True; CAPCOL = {25.52: (255, 255, 255)}   # "smack" white: purple on the purple flash is hard to read
SEED = 5; SPD, PITCH = 1.05, 1.05; SWOOSH = True
GRADE = dict(c=1.04, s=1.06, warm=0.0)
MUSIC = ('Ts Pmo.mp3', 0.0, -7)
G = (900, 600, 940); T = (960, 600, 760)
SEGS = [
    dict(s0=13.66, s1=16.45, cams=[(0, G, 0), (14.75, T, 0.25)]),      # hook starts ON the scream (13.70)
    dict(s0=4.10, s1=7.55, cams=[(0, G, 0)]),
    dict(s0=8.35, s1=19.00, cams=[(0, G, 0), (14.75, T, 0.25), (16.5, G, 0.25)]),
    dict(s0=21.00, s1=23.15, cams=[(0, G, 0)]),
    dict(s0=25.40, s1=27.20, cams=[(0, G, 0)]),
    dict(s0=29.20, s1=31.40, cams=[(0, G, 0)]),
]
# SFX plan (sfx-mastery skill): every sound has a reason, normal cuts stay silent
def events(et):
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True),   # Swoosh IN keeps its awkward, camp.py sets +7 dB and timing (house rule)
        dict(k='riser', t=et(4.10, 1)), dict(k='cflash', t=et(4.10, 1)),                       # hook -> main video, time jump (house rule)
        dict(k='flash', c='green', t=et(10.78, 2), sfx='money sfx.mp3', sdur=0.6, rel=-6),     # "unless you got SOMETHING": she wants a bribe
        dict(k='flash', c='red', t=et(13.50, 2), sfx='metal-gear-solid-alert-sound-effect.mp3', rel=-6, noduck=True),   # she SEES the thief, just before the scream. Never on the scream
        # cut at 21.00: same chase, voice runs over it -> silent
        dict(k='flash', c='purple', t=et(25.54, 4), sfx='slap-sound-effect-funny-memes.mp3', rel=-4, noduck=True),   # hand hits the thief, just before "smack" (user: slap sfx + purple flash rgb(161, 20, 222))
        dict(k='flash', c='green', t=et(30.72, 5), sfx='kaching-sound-fx.mp3', rel=-4),             # "NICE try": base locked, she won
    ]
