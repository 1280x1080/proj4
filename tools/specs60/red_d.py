S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVOR LEARNS ABOUT REDEMPTIONS .mp4'; KSRC = '/dev/shm/k/redeem.mp4'; WORDS = S + '/tr/redeem.json'
TITLE = ['Trevor found out about his', 'most EXPENSIVE sale 💀']
SEED = 43
GRADE = dict(c=1.16, s=1.22, warm=0.01, b=-2)
SPD, PITCH = 1.07, 1.12   # ANTI VIEWJAIL: speed up + pitch up voices
MUSIC = ('Say Goodbye - Lodoni.mp3', 0.0, -12)
TWO0 = (690, 455, 900); T_MED = (975, 520, 820); T_CL = (975, 500, 640); WIDE = (960, 520, 1060)
L_MED = (430, 600, 820); R_MED = (1400, 580, 820); TR = (1180, 520, 860); LT = (700, 530, 860)
WORDFIX = {1.18: '20,000$', 1.46: None, 5.06: '500$', 13.2: None}
# hook: "this product we just ripped had your most expensive sale ever" -> white rewind -> the redemption talk
SEGS = [
    dict(s0=28.55, s1=33.10, cams=[(0, L_MED, 0), (29.6, WIDE, 0.35), (31.9, T_MED, 0.3)]),   # hook
    dict(s0=0.00, s1=2.85, cams=[(0, T_MED, 0)]),                                     # rewind, label
    dict(s0=4.70, s1=6.00, cams=[(0, R_MED, 0)]),                                     # "500$, maybe."
    dict(mirror=True, s0=8.08, s1=13.25, cams=[(0, T_CL, 0), (9.6, L_MED, 0.35), (12.0, T_MED, 0.3)]),
    dict(s0=13.85, s1=14.45, cams=[(0, T_CL, 0)]),                                    # "I see."
    dict(s0=17.10, s1=20.88, cams=[(0, L_MED, 0), (18.6, WIDE, 0.35), (20.4, T_CL, 0)]),
    dict(mirror=True, s0=24.14, s1=27.55, cams=[(0, LT, 0), (27.15, T_CL, 0)]),      # "people dislike that in the hobby" "Oh really?"
]
EXTRA_CAPS = []
def events(et):
    ev = [
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=0.05, db=-8),
        dict(k='pop', img='card1.png', t0=et(29.6, 0), t1=et(31.85, 0), h=0.62, dy=-40),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(29.6, 0), db=-8),
        dict(k='flash', c='green', t=et(31.88, 0), a=0.65), dict(k='sfx', f='money sfx.mp3', t=et(31.88, 0), db=-4),
        dict(k='white', t=et(0.0, 1)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(0.0, 1), db=-9),
        dict(k='flash', c='green', t=et(0.30, 1), a=0.6), dict(k='sfx', f='ding sfx.mp3', t=et(0.30, 1), db=-5),
        dict(k='label', t=et(0.30, 1), d=1.2, head=(0, 0)),
        dict(k='flash', c='green', t=et(1.25), a=0.5), dict(k='sfx', f='apple-pay-sound-effect-original.mp3', t=et(1.25), db=-7),
        dict(k='flash', c='red', t=et(5.06), d=0.25, a=0.7), dict(k='sfx', f='fahhh sfx.mp3', t=et(5.06), db=-3),
        dict(k='pop', img='skull.png', t0=et(5.08), t1=et(6.0), h=0.28, dy=250),
        dict(k='typed', text='*Trevor learning the hobby*', t0=et(9.7), t1=et(12.4)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(9.7), db=-12, start=True, dur=1.2),
        dict(k='white', t=et(24.14)),
        dict(k='sfx', f='akward sfx.mp3', t=et(27.2), db=-6, start=True),
        dict(k='typed', text='*would you wait?*', t0=et(25.9), t1=et(27.55)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(25.9), db=-12, start=True, dur=0.8),
    ]
    return ev
