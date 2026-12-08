S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVORS NBA GOAT .mp4'; KSRC = '/dev/shm/k/goat.mp4'; WORDS = S + '/tr/goat.json'
TITLE = ['Nobody saw this NBA GOAT', 'pick COMING 💀']
SEED = 37
GRADE = dict(c=1.12, s=1.28, warm=0.03, b=-2)
SPD, PITCH = 1.07, 1.12   # ANTI VIEWJAIL: speed up + pitch up voices
MUSIC = ('Ts Pmo.mp3', 0.0, -12)
WIDE = (960, 520, 1060); T_MED = (990, 570, 820); T_CL = (990, 550, 640); R_MED = (1450, 595, 820); TR2 = (1250, 580, 800)
WORDFIX = {14.2: 'Dellavedova', 14.4: None}
# hook: "Greatest of all time NBA player." first -> white rewind -> real order -> long think -> answer
SEGS = [
    dict(s0=5.55, s1=7.50, cams=[(0, R_MED, 0), (6.6, TR2, 0.4)]),                    # hook: "Greatest of all time, NBA player."
    dict(s0=0.00, s1=1.80, cams=[(0, T_MED, 0)]),                                     # rewind, label
    dict(mirror=True, s0=2.15, s1=3.65, cams=[(0, R_MED, 0), (3.2, T_CL, 0)]),       # "Who is your NBA goat?"
    dict(s0=4.30, s1=5.35, cams=[(0, T_MED, 0)]),                                     # "NBA goat?"
    dict(mirror=True, s0=7.55, s1=12.95, cams=[(0, T_CL, 0), (9.0, T_MED, 0.5), (11.0, (990, 540, 600), 1.6)]),   # long think
    dict(s0=12.95, s1=18.78, cams=[(0, T_CL, 0), (14.95, WIDE, 0.35)]),
]
EXTRA_CAPS = []
def events(et):
    ev = [
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=0.05, db=-8),
        dict(k='pop', img='goat22 no bg.png', t0=et(5.75, 0), t1=et(7.45, 0), h=0.7, anchor='bottom', slide=True),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(5.75, 0), db=-9),
        dict(k='white', t=et(0.0, 1)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(0.0, 1), db=-9),
        dict(k='flash', c='green', t=et(0.30, 1), a=0.6), dict(k='sfx', f='ding sfx.mp3', t=et(0.30, 1), db=-5),
        dict(k='label', t=et(0.30, 1), d=1.3, head=(0, 0)),
        dict(k='flash', c='green', t=et(2.80), a=0.5), dict(k='sfx', f='correct sfx.mp3', t=et(2.80), db=-7),
        dict(k='sfx', f='sudden-suspense-sound-effect.mp3', t=et(7.6), db=-8, start=True),
        dict(k='typed', text='*bro is cooking*', t0=et(7.7), t1=et(10.4)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(7.7), db=-12, start=True, dur=1.0),
        dict(k='pop', img='think.png', t0=et(10.6), t1=et(12.9), h=0.28, dy=250),
        dict(k='flash', c='green', t=et(14.20), d=0.25, a=0.65), dict(k='sfx', f='ding sfx.mp3', t=et(14.20), db=-4),
        dict(k='pop', img='delly 4 no bg.png', t0=et(14.40), t1=et(16.3), h=0.72, anchor='bottom', slide=True),
        dict(k='typed', text='*comment your NBA Goat!*', t0=et(16.5), t1=et(18.7)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(16.5), db=-12, start=True, dur=1.0),
    ]
    EXTRA_CAPS.append(('hahaha', et(15.75), et(16.45)))
    return ev
