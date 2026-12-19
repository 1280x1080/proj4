S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVORS NBA GOAT .mp4'; KSRC = '/dev/shm/k/goat.mp4'; WORDS = S + '/tr/goat.json'
WIDE = (960, 520, 1060); T_MED = (990, 570, 820); T_CL = (990, 550, 640); L_MED = (430, 600, 820)
WORDFIX = {14.2: 'Dellavedova', 14.4: None}
TITLE = ['Trevor took FOREVER to', 'pick his ^NBA ^GOAT 💀']
SEED = 433
GRADE = dict(c=1.12, s=1.16, warm=0.02, b=0)
SPD, PITCH = 1.03, 1.08
SWOOSH = True
MUSIC = ('Let Me Know on Melodica - Meme Sound Effect [l-YqEViY_xE].mp3', 0.0, -11)
# ref cut pattern (b3_5 / b5_1): "greatest of all time" as the hook -> the question -> thinking -> answer -> laugh -> tension
SEGS = [
    dict(s0=5.66, s1=7.50, cams=[(0, L_MED, 0)]),
    dict(mirror=True, s0=0.00, s1=1.80, cams=[(0, L_MED, 0)]),
    dict(s0=2.24, s1=3.66, cams=[(0, T_MED, 0)]),
    dict(s0=4.38, s1=5.30, cams=[(0, L_MED, 0)]),
    dict(mirror=True, s0=8.10, s1=12.40, cams=[(0, T_MED, 0), (8.6, (990, 545, 560), 3.2)]),
    dict(s0=13.10, s1=15.70, cams=[(0, T_CL, 0)]),
    dict(mirror=True, s0=15.70, s1=17.05, cams=[(0, WIDE, 0)]),
    dict(s0=17.05, s1=18.70, cams=[(0, T_MED, 0)]),
]
EXTRA_CAPS = []
def events(et):
    ev = [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, db=-7, start=True),
        dict(k='pop', img='bg_jordan.jpg', boom=True, t0=et(6.64, 0), t1=et(6.64, 0) + 0.95, h=0.44, dy=-275),
        dict(k='sfx', f='vine-boom.mp3', t=et(6.64, 0), db=-6),
        dict(k='white', t=et(0.0, 1)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(0.0, 1), db=-10),
        dict(k='label', t=et(2.40, 2), d=1.2, head=(0, 0)), dict(k='sfx', f='ding sfx.mp3', t=et(2.40, 2), db=-6),
        dict(k='sfx', f='loading-meme.mp3', t=et(8.7, 4), db=-10, start=True),
        dict(k='typed', text='*thinking*', t0=et(8.7, 4), t1=et(12.35, 4)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(8.7, 4), db=-12, start=True, dur=0.6),
        dict(k='flash', c='green', t=et(14.20, 5), d=0.25, a=0.6), dict(k='sfx', f='vine-boom.mp3', t=et(14.20, 5), db=-4),
        dict(k='pop', img='bg_delly.jpg', boom=True, t0=et(14.20, 5), t1=et(14.20, 5) + 1.3, h=0.44, dy=-275),
        dict(k='sfx', f='studio-audience-awwww-sound-fx.mp3', t=et(15.75, 6), db=-10, start=True, dur=1.0),
    ]
    EXTRA_CAPS.append(('hahaha', et(15.75, 6), et(16.65, 6)))
    return ev
