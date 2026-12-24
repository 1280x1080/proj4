S = '/tmp/claude-0/s/873993270388/scratchpad'
# rig_f = BYB_HOOKS "theyre gonna say its rigged!" (720x1280) with the 4K + Rich Color filter, keyed. Burned-in text at y < 236: every crop stays below it
# Story: "NO! oh no, they're gonna say it's rigged!" -> free jerseys, Fanatics Under Wraps -> "the chosen one" -> Trevor's signed #1 pick jersey -> "what are the odds?" -> $325 jersey, Burrow / Allen / Lamar 99 bucks at Lids, "Trevor? 325!" -> "congratulations, welcome to Duval!"
SRC = KSRC = '/dev/shm/k/rig_f.mp4'; WORDS = '/home/user/proj4/byb/BYB101/specs/rig.json'
def Q(y, h=720, x=360): return (x, y, h)
TITLE = ["Bro pulled Trevor's ^SIGNED jersey", 'and it looks *RIGGED 💀']
SEED = 1012
GRADE = dict(c=1.0, s=1.0, warm=0.0, b=0)
SPD, PITCH = 1.0, 1.05
SWOOSH = True
MUSIC = ('Ts Pmo.mp3', 0.0, -11)
SEGS = [
    dict(s0=0.36, s1=3.72, cams=[(0, Q(600), 0), (2.2, Q(600, 640), .4)]),
    dict(s0=10.48, s1=11.86, cams=[(0, Q(620), 0)]),
    dict(s0=12.20, s1=13.86, cams=[(0, Q(720), 0)]),
    dict(s0=26.27, s1=27.72, cams=[(0, Q(600), 0)]),
    dict(s0=29.88, s1=31.62, cams=[(0, Q(620), 0)]),
    dict(s0=32.42, s1=33.40, cams=[(0, Q(640), 0)]),
    dict(s0=42.04, s1=44.32, cams=[(0, Q(650), 0)]),
    dict(s0=47.40, s1=49.02, cams=[(0, Q(620), 0)]),
    dict(s0=52.36, s1=53.46, cams=[(0, Q(600), 0)]),
    dict(s0=53.76, s1=54.98, cams=[(0, Q(620), 0)]),
    dict(s0=55.36, s1=56.38, cams=[(0, Q(620), 0)]),
    dict(s0=56.54, s1=57.78, cams=[(0, Q(620), 0)]),
    dict(s0=58.06, s1=58.92, cams=[(0, Q(620), 0)]),
    dict(s0=59.30, s1=60.50, cams=[(0, Q(620), 0)]),
    dict(s0=61.04, s1=61.62, cams=[(0, Q(640), 0)]),
    dict(s0=61.94, s1=62.92, cams=[(0, Q(720, 600, 300), 0)]),
    dict(s0=75.72, s1=76.36, cams=[(0, Q(620), 0)]),
    dict(s0=78.84, s1=80.36, cams=[(0, Q(620), 0)]),
]
EXTRA_CAPS = []
def events(et):
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True),
        dict(k='riser', t=et(10.48, 1)), dict(k='cflash', t=et(10.48, 1)),
        dict(k='riser', end='flash', t=et(29.98, 4), t0=et(26.30, 3)),
        dict(k='flash', c='green', t=et(29.98, 4), sfx='anime-wow-sound-effect.mp3', rel=-4.0),
        dict(k='flash', c='red', t=et(43.28, 6), sfx='fahhh sfx.mp3'),
        dict(k='cflash', t=et(47.40, 7)),
        dict(k='flash', c='red', t=et(59.98, 13), sfx='bell-miss.mp3', rel=-6.0),
        dict(k='flash', c='green', t=et(62.0, 15), sfx='kaching-sound-fx.mp3', rel=-4.0),
        dict(k='flash', c='green', t=et(79.50, 17), sfx='correct sfx.mp3', rel=-5.0),
    ]
