S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVOR LEARNS ABOUT REDEMPTIONS .mp4'; KSRC = '/dev/shm/k/redeem.mp4'; WORDS = S + '/tr/redeem.json'
TWO0 = (690, 455, 900); T_MED = (975, 520, 820); T_CL = (975, 500, 640); WIDE = (960, 520, 1060)
L_MED = (430, 600, 820); R_MED = (1400, 580, 820); TR = (1180, 520, 860); LT = (700, 530, 860)
WORDFIX = {1.18: '20,000$', 1.46: None, 5.06: '500$', 13.2: None}
D = [(0, (960, 540, 1080), 0)]
TITLE = ['Why your autograph card', 'might be LATE 💀']
SEED = 89
GRADE = dict(c=1.16, s=1.21, warm=0.0, b=-2)
SPD, PITCH = 1.07, 1.12   # ANTI VIEWJAIL: speed up + pitch up voices
MUSIC = ('Leaving [7kyfGV7a1xo] start from 1.00.mp3', 30.0, -12)
# hook "So if they don't finish on time... a product releases." -> white rewind to Trevor's question -> answer -> hobby hates it
SEGS = [
    dict(mirror=True, s0=17.10, s1=20.42, cams=[(0, L_MED, 0), (18.9, (520, 580, 700), 0.4)]),
    dict(s0=6.95, s1=9.60, cams=[(0, T_MED, 0)]),                                     # rewind, label
    dict(s0=9.62, s1=13.25, cams=[(0, L_MED, 0), (12.0, TR, 0.3)]),
    dict(s0=13.85, s1=14.45, cams=[(0, T_CL, 0)]),
    dict(s0=20.42, s1=23.96, cams=[(0, T_CL, 0), (21.9, TR, 0.3)]),                   # "I got it. So they just don't have it yet..."
    dict(mirror=True, s0=24.14, s1=28.15, cams=[(0, LT, 0), (27.15, T_CL, 0)]),
]
EXTRA_CAPS = []
def events(et):
    ev = [
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=0.05, db=-8),
        dict(k='pop', img='think.png', t0=et(18.6), t1=et(20.4), h=0.28, dy=250),
        dict(k='white', t=et(6.95)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(6.95), db=-9),
        dict(k='flash', c='green', t=et(7.30), a=0.6), dict(k='sfx', f='ding sfx.mp3', t=et(7.30), db=-5),
        dict(k='label', t=et(7.30), d=1.2, head=(0, 0)),
        dict(k='typed', text='*late signings*', t0=et(9.8), t1=et(12.4)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(9.8), db=-12, start=True, dur=1.0),
        dict(k='flash', c='green', t=et(14.02), a=0.45), dict(k='sfx', f='ding sfx.mp3', t=et(14.02), db=-6),
        dict(k='flash', c='green', t=et(20.45), a=0.45), dict(k='sfx', f='correct sfx.mp3', t=et(20.45), db=-7),
        dict(k='white', t=et(24.14)),
        dict(k='flash', c='red', t=et(25.94), d=0.25, a=0.6), dict(k='sfx', f='shock sfx.mp3', t=et(25.94), db=-6),
        dict(k='typed', text='*did you know this?*', t0=et(26.5), t1=et(28.15)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(26.5), db=-12, start=True, dur=0.8),
    ]
    return ev
