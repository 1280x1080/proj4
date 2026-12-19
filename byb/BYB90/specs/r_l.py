S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVOR LEARNS ABOUT REDEMPTIONS .mp4'; KSRC = '/dev/shm/k/redeem.mp4'; WORDS = S + '/tr/redeem.json'
TWO0 = (690, 455, 900); T_MED = (975, 520, 820); T_CL = (975, 500, 640); WIDE = (960, 520, 1060)
L_MED = (430, 600, 820); R_MED = (1400, 580, 820); TR = (1180, 520, 860); LT = (700, 530, 860)
WORDFIX = {1.18: '20,000$', 1.46: None, 5.06: '500$', 13.2: None}
D = [(0, (960, 540, 1080), 0)]
TITLE = ['Trevor found out the ^TRUTH', 'about *redemption* cards 💀']
SEED = 427
GRADE = dict(c=1.17, s=1.24, warm=0.05, b=-1)
SPD, PITCH = 1.08, 1.13   # ANTI VIEWJAIL: speed up + pitch up voices
MUSIC = ('The Legend of Zelda Ocarina of Time Title Theme 近藤浩治 [Koji Kondo].mp3', 0.0, -11)
# hook "They don't have it yet. They haven't packed yet." -> white rewind to Trevor's question -> answer -> hobby hates it -> biggest sale
SEGS = [
    dict(s0=21.90, s1=23.96, cams=[(0, (930, 510, 560), 0)]),
    dict(mirror=True, s0=6.95, s1=9.60, cams=[(0, T_MED, 0)]),                                     # rewind, label
    dict(mirror=True, s0=9.62, s1=13.25, cams=[(0, L_MED, 0), (12.0, TR, 0.3)]),
    dict(s0=13.85, s1=15.40, cams=[(0, (930, 510, 560), 0)]),
    dict(mirror=True, s0=16.55, s1=21.90, cams=[(0, L_MED, 0), (18.6, WIDE, 0.35), (20.4, T_CL, 0)]),
    dict(mirror=True, s0=24.14, s1=28.15, cams=[(0, LT, 0), (27.15, T_CL, 0)]),
    dict(mirror=True, s0=28.55, s1=33.10, cams=[(0, L_MED, 0), (29.6, WIDE, 0.35), (31.9, T_MED, 0.3)]),
]
EXTRA_CAPS = []
def events(et):
    ev = [
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=0.05, db=-8),
        dict(k='white', t=et(6.95)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(6.95), db=-9),
        dict(k='flash', c='green', t=et(7.30), a=0.6), dict(k='sfx', f='ding sfx.mp3', t=et(7.30), db=-5),
        dict(k='label', t=et(7.30), d=1.2, head=(0, 0)),
        dict(k='typed', text='*the hobby explained*', t0=et(9.8), t1=et(12.4)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(9.8), db=-12, start=True, dur=1.0),
        dict(k='flash', c='green', t=et(14.02), a=0.45), dict(k='sfx', f='ding sfx.mp3', t=et(14.02), db=-6),
        dict(k='flash', c='green', t=et(20.45), a=0.45), dict(k='sfx', f='correct sfx.mp3', t=et(20.45), db=-7),
        dict(k='white', t=et(24.14)),
        dict(k='flash', c='red', t=et(25.94), d=0.25, a=0.6), dict(k='sfx', f='shock sfx.mp3', t=et(25.94), db=-6),
        dict(k='typed', text='*the hobby HATES it*', t0=et(25.94), t1=et(28.1)),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(28.55), db=-9),
        dict(k='pop', img='card1.png', boom=True, t0=et(31.88), t1=et(33.1), h=0.44, dy=-275), dict(k='sfx', f='vine-boom.mp3', t=et(31.88), db=-5),
        dict(k='flash', c='green', t=et(31.88), a=0.65), dict(k='sfx', f='money sfx.mp3', t=et(31.88), db=-4),
        dict(k='typed', text='*his biggest sale*', t0=et(31.9), t1=et(33.1)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(31.9), db=-12, start=True, dur=1.0),
    ]
    return ev
