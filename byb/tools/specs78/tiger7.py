S = '/tmp/claude-0/s/873993270388/scratchpad'
D = [(0, (960, 540, 1080), 0)]; WIDE = (960, 540, 1080)
SRC = S + '/res/byb_src/GRANT GIVES TREVOR THE TIGER WOODS SLAB .mp4'; KSRC = '/dev/shm/k/tiger.mp4'; WORDS = S + '/tr/tiger.json'
L_MED = (400, 600, 820); L_CL = (400, 570, 640); T_MED = (950, 570, 820); T_CL = (950, 550, 640); BOOK = (780, 700, 700); LT = (660, 580, 900)
WORDFIX = {10.00: '9.5', 10.08: None, 4.56: 'This', 5.48: 'exquisite.', 3.28: 'PC'}
# hook = "That's for me? Yeah it's for you" -> white rewind -> setup (4 years in my PC) -> the reveal: Tiger Woods game worn patch auto -> what's inside -> care package -> because you're a golfer -> his signature's sick
TITLE = ['Trevor got a gift from a', 'golf LEGEND 💀']
SEED = 281
GRADE = dict(c=1.14, s=1.2, warm=0.04, b=-1)
SPD, PITCH = 1.07, 1.12
MUSIC = ('Ogryzek - EMPIRE Slowed (Official Visualiser).mp3', 0.0, -13)
SEGS = [
    dict(s0=25.98, s1=27.32, cams=[(0, T_CL, 0), (26.8, L_MED, 0)]),
    dict(mirror=True, s0=0.00, s1=1.80, cams=[(0, LT, 0)]),
    dict(s0=2.62, s1=4.40, cams=[(0, L_MED, 0)]),
    dict(s0=4.50, s1=6.95, cams=[(0, BOOK, 0), (6.0, T_CL, 0)]),
    dict(mirror=True, s0=8.05, s1=11.40, cams=[(0, BOOK, 0), (9.6, (780, 700, 560), 1.6)]),
    dict(s0=17.85, s1=23.35, cams=[(0, L_MED, 0), (19.9, BOOK, 0.35), (22.95, T_CL, 0)]),
    dict(mirror=True, s0=24.08, s1=26.00, cams=[(0, LT, 0)]),
    dict(s0=27.80, s1=29.27, cams=[(0, L_MED, 0), (28.85, T_CL, 0)]),
    dict(s0=29.27, s1=32.50, cams=[(0, T_MED, 0), (31.5, WIDE, 0.3)]),
]
EXTRA_CAPS = []
def events(et):
    ev = [
        dict(k='label', t=0.15, d=0.9, head=(0, 0)),
        dict(k='sfx', f='akward sfx.mp3', t=0.03, db=-9, start=True),
        dict(k='typed', text='*getting a gift*', t0=0.1, t1=et(27.3, 0)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=0.1, db=-12, start=True, dur=0.8),
        dict(k='white', t=et(0.0)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(0.0), db=-9),
        dict(k='sfx', f='sudden-suspense-sound-effect.mp3', t=et(2.7), db=-9, start=True),
        dict(k='flash', c='green', t=et(6.62), a=0.6), dict(k='sfx', f='money sfx.mp3', t=et(6.62), db=-5),
        dict(k='flash', c='green', t=et(9.22), a=0.5), dict(k='sfx', f='ding sfx.mp3', t=et(9.22), db=-6),
        dict(k='pop', img='skull.png', t0=et(10.1), t1=et(11.3), h=0.25, dy=250),
        dict(k='white', t=et(17.85)),
        dict(k='flash', c='green', t=et(23.02), a=0.55), dict(k='sfx', f='correct sfx.mp3', t=et(23.02), db=-7),
        dict(k='pop', img='rizz.png', t0=et(28.4), t1=et(29.25), h=0.3, dy=250),
        dict(k='typed', text='*Tiger Woods auto for a golfer*', t0=et(29.4), t1=et(32.05)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(29.4), db=-12, start=True, dur=1.0),
    ]
    return ev
