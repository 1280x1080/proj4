S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVOR LEARNS ABOUT REDEMPTIONS .mp4'; KSRC = '/dev/shm/k/redeem.mp4'; WORDS = S + '/tr/redeem.json'
TWO0 = (690, 455, 900); T_MED = (975, 520, 820); T_CL = (975, 500, 640); WIDE = (960, 520, 1060)
L_MED = (430, 600, 820); R_MED = (1400, 580, 820); TR = (1180, 520, 860); LT = (700, 530, 860)
WORDFIX = {1.18: '20,000$', 1.46: None, 5.06: '500$', 13.2: None}
TITLE = ["Collectors can't STAND", 'these cards 💀']
SEED = 67
GRADE = dict(c=1.13, s=1.25, warm=0.025)
SPD, PITCH = 1.07, 1.12   # ANTI VIEWJAIL: speed up + pitch up voices
MUSIC = ('Ts Pmo.mp3', 0.0, -12)
# straight order from the price line to "Oh really?"
SEGS = [
    dict(s0=0.00, s1=2.85, cams=[(0, T_MED, 0), (2.05, TWO0, 0.3)]),                  # label
    dict(s0=4.70, s1=6.00, cams=[(0, R_MED, 0)]),
    dict(s0=6.95, s1=9.60, cams=[(0, T_CL, 0)]),
    dict(mirror=True, s0=9.62, s1=13.25, cams=[(0, L_MED, 0), (12.0, TR, 0.3)]),
    dict(s0=13.85, s1=15.40, cams=[(0, T_CL, 0), (14.8, LT, 0)]),
    dict(s0=16.55, s1=20.88, cams=[(0, L_MED, 0), (18.6, WIDE, 0.35), (20.4, T_CL, 0)]),
    dict(mirror=True, s0=24.14, s1=28.15, cams=[(0, LT, 0), (27.15, T_CL, 0)]),
]
EXTRA_CAPS = []
def events(et):
    ev = [
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=0.05, db=-8),
        dict(k='flash', c='green', t=et(0.30), a=0.6), dict(k='sfx', f='ding sfx.mp3', t=et(0.30), db=-5),
        dict(k='label', t=et(0.30), d=1.2, head=(0, 0)),
        dict(k='flash', c='green', t=et(1.25), a=0.55), dict(k='sfx', f='money sfx.mp3', t=et(1.25), db=-6),
        dict(k='flash', c='red', t=et(5.06), d=0.25, a=0.7), dict(k='sfx', f='fahhh sfx.mp3', t=et(5.06), db=-3),
        dict(k='pop', img='crying sob.png', t0=et(5.08), t1=et(6.0), h=0.3, dy=250),
        dict(k='white', t=et(6.95)),
        dict(k='typed', text='*the real reason*', t0=et(9.8), t1=et(12.4)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(9.8), db=-12, start=True, dur=1.0),
        dict(k='flash', c='green', t=et(14.02), a=0.45), dict(k='sfx', f='ding sfx.mp3', t=et(14.02), db=-6),
        dict(k='pop', img='think.png', t0=et(17.2), t1=et(19.0), h=0.28, dy=250),
        dict(k='white', t=et(24.14)),
        dict(k='flash', c='red', t=et(25.94), d=0.25, a=0.6), dict(k='sfx', f='shock sfx.mp3', t=et(25.94), db=-6),
        dict(k='typed', text='*would you wait?*', t0=et(26.5), t1=et(28.15)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(26.5), db=-12, start=True, dur=0.8),
    ]
    return ev
