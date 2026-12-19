S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVOR LEARNS ABOUT REDEMPTIONS .mp4'; KSRC = '/dev/shm/k/redeem.mp4'; WORDS = S + '/tr/redeem.json'
TWO0 = (690, 455, 900); T_MED = (975, 520, 820); T_CL = (975, 500, 640); WIDE = (960, 520, 1060)
L_MED = (430, 600, 820); R_MED = (1400, 580, 820); TR = (1180, 520, 860); LT = (700, 530, 860)
WORDFIX = {1.18: '20,000$', 1.46: None, 5.06: '500$'}
TITLE = ['His card went from ^$20000', 'to *$500* 💀']
SEED = 435
GRADE = dict(c=1.12, s=1.2, warm=0.0, b=-1)
SPD, PITCH = 1.07, 1.12
SWOOSH = True
MUSIC = ('Ts Pmo.mp3', 0.0, -11)
# natural order, dead air cut: 20k -> what is it now -> 500 maybe -> why redeem -> players sign late -> hobby hates it
SEGS = [
    dict(s0=0.00, s1=2.82, cams=[(0, T_MED, 0), (2.05, TWO0, 0.3)]),
    dict(s0=4.98, s1=5.95, cams=[(0, R_MED, 0)]),
    dict(mirror=True, s0=6.95, s1=9.60, cams=[(0, (930, 510, 560), 0)]),
    dict(s0=9.62, s1=13.25, cams=[(0, L_MED, 0), (12.0, TR, 0.3)]),
    dict(mirror=True, s0=17.10, s1=20.85, cams=[(0, L_MED, 0), (18.6, WIDE, 0.35), (20.4, T_CL, 0)]),
    dict(s0=24.15, s1=27.55, cams=[(0, LT, 0), (27.15, T_CL, 0)]),
]
EXTRA_CAPS = []
def events(et):
    ev = [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-5, start=True),
        dict(k='label', t=et(0.35, 0), d=1.0, head=(0, 0)),
        dict(k='pop', img='card1.png', boom=True, t0=et(1.20, 0), t1=et(1.20, 0) + 1.0, h=0.44, dy=-275),
        dict(k='flash', c='green', t=et(1.20, 0), a=0.55), dict(k='sfx', f='vine-boom.mp3', t=et(1.20, 0), db=-5),
        dict(k='sfx', f='money sfx.mp3', t=et(1.30, 0), db=-10),
        dict(k='flash', c='red', t=et(5.06, 1), d=0.25, a=0.7), dict(k='sfx', f='fahhh sfx.mp3', t=et(5.06, 1), db=-3),
        dict(k='pop', img='crying sob.png', t0=et(5.10, 1), t1=et(5.95, 1), h=0.3, dy=250),
        dict(k='white', t=et(6.95, 2)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(6.95, 2), db=-10),
        dict(k='flash', c='green', t=et(12.22, 3), a=0.45), dict(k='sfx', f='ding sfx.mp3', t=et(12.22, 3), db=-7),
        dict(k='pop', img='think.png', t0=et(17.3, 4), t1=et(19.2, 4), h=0.28, dy=250),
        dict(k='flash', c='red', t=et(25.94, 5), d=0.25, a=0.6), dict(k='sfx', f='shock sfx.mp3', t=et(25.94, 5), db=-6),
        dict(k='typed', text='*the hobby HATES it*', t0=et(25.94, 5), t1=et(27.55, 5)),
    ]
    return ev
