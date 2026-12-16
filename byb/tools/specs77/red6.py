S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVOR LEARNS ABOUT REDEMPTIONS .mp4'; KSRC = '/dev/shm/k/redeem.mp4'; WORDS = S + '/tr/redeem.json'
TWO0 = (690, 455, 900); T_MED = (975, 520, 820); T_CL = (975, 500, 640); WIDE = (960, 520, 1060)
L_MED = (430, 600, 820); R_MED = (1400, 580, 820); TR = (1180, 520, 860); LT = (700, 530, 860)
WORDFIX = {1.18: '20,000$', 1.46: None, 5.06: '500$', 13.2: None}
# hook = Trevor's question ("Why do you have to redeem it?") -> white rewind -> 20,000 -> 500 -> answer (late signatures) -> hobby hates it -> biggest sale
TITLE = ['The 19,500$ mistake nobody', 'in the hobby TALKS about 💀']
SEED = 279
GRADE = dict(c=1.17, s=1.25, warm=0.03, b=-1)
SPD, PITCH = 1.07, 1.12
MUSIC = ('Sentamento Agressivo.mp3', 20.0, -12)
SEGS = [
    dict(s0=8.05, s1=9.60, cams=[(0, T_CL, 0)]),
    dict(mirror=True, s0=0.00, s1=2.80, cams=[(0, WIDE, 0), (1.0, (440, 430, 900), 0.3)]),
    dict(s0=4.85, s1=5.90, cams=[(0, T_CL, 0)]),
    dict(mirror=True, s0=9.62, s1=13.25, cams=[(0, L_MED, 0), (12.0, TR, 0.3)]),
    dict(s0=13.85, s1=15.40, cams=[(0, T_MED, 0)]),
    dict(mirror=True, s0=16.55, s1=21.90, cams=[(0, LT, 0), (18.6, WIDE, 0.35), (20.4, T_CL, 0)]),
    dict(s0=24.14, s1=28.15, cams=[(0, L_MED, 0), (27.15, T_CL, 0)]),
]
EXTRA_CAPS = []
def events(et):
    ev = [
        dict(k='sfx', f='akward sfx.mp3', t=0.05, db=-9, start=True),
        dict(k='typed', text='*asks the real question*', t0=0.2, t1=et(9.6, 0)),
        dict(k='white', t=et(0.0)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(0.0), db=-9),
        dict(k='flash', c='green', t=et(1.25), a=0.6), dict(k='sfx', f='money sfx.mp3', t=et(1.25), db=-5),
        dict(k='flash', c='red', t=et(5.06), d=0.25, a=0.7), dict(k='sfx', f='fahhh sfx.mp3', t=et(5.06), db=-3),
        dict(k='pop', img='bandage heart.png', t0=et(5.08), t1=et(5.9), h=0.3, dy=250),
        dict(k='flash', c='green', t=et(9.70), a=0.55), dict(k='sfx', f='ding sfx.mp3', t=et(9.70), db=-6),
        dict(k='typed', text='*talking business*', t0=et(10.0), t1=et(12.4)),
        dict(k='label', t=et(14.0), d=1.1, head=(0, 0)),
        dict(k='pop', img='think.png', t0=et(17.3), t1=et(19.0), h=0.28, dy=250),
        dict(k='white', t=et(24.14)),
        dict(k='flash', c='red', t=et(25.94), d=0.25, a=0.6), dict(k='sfx', f='shock sfx.mp3', t=et(25.94), db=-6),
        dict(k='typed', text='*Did you know this?*', t0=et(26.6), t1=et(28.15)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(26.6), db=-12, start=True, dur=0.8),
    ]
    return ev
