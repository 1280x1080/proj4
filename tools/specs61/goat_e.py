S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVORS NBA GOAT .mp4'; KSRC = '/dev/shm/k/goat.mp4'; WORDS = S + '/tr/goat.json'
TITLE = ['Trevor took FOREVER', 'to answer this 💀']
SEED = 51
GRADE = dict(c=1.13, s=1.24, warm=0.02)
SPD, PITCH = 1.07, 1.12   # ANTI VIEWJAIL: speed up + pitch up voices
MUSIC = ('Let Me Know on Melodica - Meme Sound Effect [l-YqEViY_xE].mp3', 0.0, -13)
WIDE = (960, 520, 1060); T_MED = (990, 570, 820); T_CL = (990, 550, 640); R_MED = (1450, 595, 820); TR2 = (1250, 580, 800)
WORDFIX = {14.2: 'Dellavedova', 14.4: None}
# straight order, the long think is the joke
SEGS = [
    dict(s0=0.00, s1=1.80, cams=[(0, T_MED, 0)]),                                     # label
    dict(s0=2.15, s1=3.65, cams=[(0, TR2, 0), (2.9, T_CL, 0.3)]),                     # "Who is your NBA goat?"
    dict(mirror=True, s0=4.30, s1=5.35, cams=[(0, T_CL, 0)]),                        # "NBA goat?"
    dict(s0=5.55, s1=7.55, cams=[(0, R_MED, 0), (6.6, WIDE, 0.3)]),                   # "Greatest of all time NBA player."
    dict(mirror=True, s0=7.55, s1=12.95, cams=[(0, T_MED, 0), (8.8, T_CL, 0), (10.2, (990, 540, 560), 0), (11.6, (990, 530, 480), 0)]),  # stepped punch-ins on the think
    dict(s0=12.95, s1=18.78, cams=[(0, T_CL, 0), (14.95, WIDE, 0.35), (17.0, T_MED, 0.4)]),
]
EXTRA_CAPS = []
def events(et):
    ev = [
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=0.05, db=-8),
        dict(k='flash', c='green', t=et(0.30), a=0.6), dict(k='sfx', f='ding sfx.mp3', t=et(0.30), db=-5),
        dict(k='label', t=et(0.30), d=1.3, head=(0, 0)),
        dict(k='pop', img='goats3 nobg.png', t0=et(2.78), t1=et(3.65) + 0.02, h=0.95, maxw=1.0),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(2.78), db=-9),
        dict(k='white', t=et(5.55)),
        dict(k='sfx', f='loading-meme.mp3', t=et(7.6), db=-10, start=True),
        dict(k='typed', text='*5 seconds later*', t0=et(7.7), t1=et(9.9)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(7.7), db=-12, start=True, dur=1.0),
        dict(k='typed', text='*still thinking*', t0=et(10.2), t1=et(12.9)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(10.2), db=-12, start=True, dur=0.9),
        dict(k='flash', c='red', t=et(14.20), d=0.25, a=0.7), dict(k='sfx', f='anime-wow-sound-effect.mp3', t=et(14.20), db=-5),
        dict(k='pop', img='delly no bg.png', t0=et(14.30), t1=et(16.3), h=0.62, anchor='bottom', slide=True),
        dict(k='typed', text='*worth the wait?*', t0=et(16.6), t1=et(18.7)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(16.6), db=-12, start=True, dur=0.8),
    ]
    EXTRA_CAPS.append(('hahaha', et(15.75), et(16.45)))
    return ev
