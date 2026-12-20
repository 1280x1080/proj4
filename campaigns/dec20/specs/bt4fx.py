S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/bt4.mkv'; WORDS = S + '/camp10/clips/bt4.json'
O = 725.0
def r(t): return round(t - O, 3)
CAP_Y = 960
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 58
TITLE = ['His dumpling was *RAW* *GARLIC*', 'and nobody voted for him {1f62d}{1f64f}']
WM = (S + '/camp10/src/wm.png', 540, 1572, 520)
# hook = "Why is the soil here? ... it is actually soil." -> camera flash rewind -> 90% raw garlic -> gritty coriander -> "very nice, lovely sauce" -> votes William / Verna -> reveal "evil, evil man" -> "worse than the worms"
WORDFIX = {}
SEED = 406; SPD, PITCH = 1.05, 1.07; SWOOSH = True
GRADE = dict(c=1.06, s=1.10, warm=0.0)
MUSIC = ('kai-cenat-suspense.mp3', 0.0, -13)
def C(cx, h=1080, cy=540): return (cx, cy, h)
SEGS = [
    dict(s0=r(943.45), s1=r(949.90), cams=[(0, C(960), 0)]),
    dict(s0=r(741.65), s1=r(749.75), cams=[(0, C(960), 0)]),
    dict(s0=r(754.55), s1=r(757.60), cams=[(0, C(960), 0)]),
    dict(s0=r(811.20), s1=r(814.75), cams=[(0, C(960), 0)]),
    dict(s0=r(904.90), s1=r(910.00), cams=[(0, C(960), 0)]),
    dict(s0=r(926.30), s1=r(934.55), cams=[(0, C(960), 0)]),
    dict(s0=r(959.55), s1=r(963.15), cams=[(0, C(960), 0)]),
]
# color-flash-sfx skill test (2026-12-20): flashes on keywords ~1 per 5 s, camera flash on scene jumps, SFX-only hits between
def events(et):
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, db=-10, start=True),
        dict(k='flash', c='green', t=et(220.025, 0)),
        dict(k='cflash', t=et(16.66, 1)),
        dict(k='sfx', f='shock sfx.mp3', t=et(20.521, 1), db=-12, start=True),
        dict(k='flash', c='red', t=et(23.829, 1)),
        dict(k='sfx', f='akward sfx.mp3', t=et(32.136, 2), db=-12, start=True),
        dict(k='sfx', f='ceeday-huh-sound-effect (1).mp3', t=et(181.745, 4), db=-10, start=True),
        dict(k='cflash', t=et(201.3, 5)),
        dict(k='flash', c='green', t=et(205.941, 5)),
        dict(k='flash', c='red', t=et(236.517, 6)),
        dict(k='sfx', f='vine-boom.mp3', t=et(237.913, 6), db=-10, start=True),
    ]
