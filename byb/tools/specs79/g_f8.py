S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVORS NBA GOAT .mp4'; KSRC = '/dev/shm/k/goat.mp4'; WORDS = S + '/tr/goat.json'
WIDE = (960, 520, 1060); T_MED = (990, 570, 820); T_CL = (990, 550, 640); R_MED = (1450, 595, 820); TR2 = (1250, 580, 800)
WORDFIX = {14.2: 'Dellavedova', 14.4: None}
D = [(0, (960, 540, 1080), 0)]
# straight start (title = hook) -> question -> thinking -> answer BLEEPED + pixel Delly -> white rewind -> real answer + reactions
TITLE = ['LeBron fans are NOT ready for', "Trevor's NBA GOAT 💀"]
SEED = 303
GRADE = dict(c=1.12, s=1.15, warm=-0.03, b=0)
SPD, PITCH = 1.05, 1.1
MUSIC = ('Let Me Know Meme - Best Part Looped (Slowed).mp3', 0.0, -12)
SEGS = [
    dict(s0=0.00, s1=1.80, cams=[(0, WIDE, 0), (1.0, T_MED, 0.4)]),
    dict(mirror=True, s0=2.15, s1=3.65, cams=[(0, (1450, 600, 700), 0)]),
    dict(mirror=True, s0=4.30, s1=5.35, cams=[(0, (990, 545, 700), 0)]),
    dict(s0=5.55, s1=7.55, cams=[(0, TR2, 0), (6.7, T_MED, 0.4)]),
    dict(mirror=True, s0=9.60, s1=12.95, cams=[(0, (990, 560, 760), 0), (9.7, (990, 545, 580), 3.2)]),
    dict(mirror=True, s0=13.05, s1=15.00, censor=(13.80, 14.80), cams=[(0, T_CL, 0)]),
    dict(s0=13.70, s1=18.78, cams=[(0, (990, 560, 700), 0), (15.0, WIDE, 0.35), (16.9, T_MED, 0.4)]),
]
EXTRA_CAPS = []
def events(et):
    R = lambda t: et(t, 6)
    ev = [
        dict(k='typed', text='*the question of the century*', t0=0.15, t1=1.75),
        dict(k='sfx', f='typing 2 sfx.mp3', t=0.15, db=-12, start=True, dur=1.1),
        dict(k='flash', c='green', t=et(1.0), a=0.55), dict(k='sfx', f='ding sfx.mp3', t=et(1.0), db=-6),
        dict(k='label', t=et(1.0), d=1.2, head=(0, 0)),
        dict(k='sfx', f='akward sfx.mp3', t=et(2.28), db=-9, start=True),
        dict(k='white', t=et(2.78)), dict(k='pop', img='goat funny 3 no bg.png', t0=et(2.80), t1=et(3.65) + 0.02, h=0.8),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(2.80), db=-9),
        dict(k='flash', c='green', t=et(5.75), a=0.5), dict(k='sfx', f='correct sfx.mp3', t=et(5.75), db=-7),
        dict(k='sfx', f='loading-meme.mp3', t=et(9.65), db=-10, start=True, dur=3.2),
        dict(k='typed', text='*cooking up an answer*', t0=et(9.8), t1=et(12.9)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(9.8), db=-12, start=True, dur=0.8),
        dict(k='flash', c='red', t=et(13.82, 5), d=0.25, a=0.55), dict(k='sfx', f='shock sfx.mp3', t=et(13.82, 5), db=-8),
        dict(k='pop', img='delly no bg.png', pix=13, pblur=6, t0=et(13.85, 5), t1=et(15.0, 5), h=0.7, anchor='bottom'),
        dict(k='typed', text='*wait... who did he say?*', t0=et(14.1, 5), t1=et(15.0, 5)),
        dict(k='white', t=R(13.70)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=R(13.70), db=-9),
        dict(k='flash', c='red', t=R(14.20), d=0.25, a=0.7), dict(k='sfx', f='fahhh sfx.mp3', t=R(14.20), db=-4),
        dict(k='pop', img='delly no bg.png', t0=R(14.25), t1=R(16.2), h=0.72, anchor='bottom', slide=True),
        dict(k='typed', text='*drop your NBA GOAT*', t0=R(16.7), t1=R(18.7)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=R(16.7), db=-12, start=True, dur=0.8),
    ]
    EXTRA_CAPS.append(('hahaha', R(15.75), R(16.45)))
    return ev
