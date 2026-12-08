S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVOR LEARNS ABOUT REDEMPTIONS .mp4'; KSRC = '/dev/shm/k/redeem.mp4'; WORDS = S + '/tr/redeem.json'
TITLE = ['Why collectors HATE', 'late redemption cards 💀']
SEED = 41
GRADE = dict(c=1.17, s=1.21, warm=0.0, b=-2)
SPD, PITCH = 1.07, 1.12   # ANTI VIEWJAIL: speed up + pitch up voices
MUSIC = ('Say Goodbye - Lodoni.mp3', 0.0, -19)
TWO0 = (690, 455, 900); T_MED = (975, 520, 820); T_CL = (975, 500, 640); WIDE = (960, 520, 1060)
L_MED = (440, 605, 820); R_MED = (1410, 585, 820); TR = (1190, 520, 860); LT = (700, 530, 860)
WORDFIX = {1.18: '20,000$', 1.46: None, 5.06: '500$', 13.2: None}
# hook (refs b1_1 / b3_5): the hobby line first, white-flash rewind, then real order:
# price -> drop -> why -> late signing -> "I see" -> how it happens -> "I got it" -> hobby hates it -> "Oh really?"
SEGS = [
    dict(s0=24.12, s1=27.10, cams=[(0, LT, 0)]),                                     # flash-forward: "So then people actually very much dislike that in the hobby."
    dict(s0=0.00, s1=2.85, cams=[(0, T_MED, 0)]),                                    # rewind: "Call this card, I promise you 20,000$. What is it now?"
    dict(mirror=True, s0=4.70, s1=6.00, cams=[(0, R_MED, 0)]),                                    # "500$, maybe."
    dict(s0=8.08, s1=13.25, cams=[(0, T_CL, 0), (9.6, L_MED, 0.35), (12.0, T_MED, 0.3)]),
    dict(s0=13.85, s1=14.45, cams=[(0, T_CL, 0)]),                                   # "I see."
    dict(mirror=True, s0=17.10, s1=20.88, cams=[(0, L_MED, 0), (18.6, WIDE, 0.35), (20.4, T_CL, 0)]),   # "So if they don't finish on time..." "I got it."
    dict(s0=24.12, s1=28.15, cams=[(0, LT, 0), (27.15, T_CL, 0)]),                   # "...dislike that in the hobby." "Oh really?" "Yeah."
]
EXTRA_CAPS = []
def events(et):
    e1 = lambda t: et(t, 1)
    ev = [
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=0.05, db=-8),
        dict(k='flash', c='red', t=et(25.94, 0), d=0.25, a=0.6), dict(k='sfx', f='shock sfx.mp3', t=et(25.94, 0), db=-6),
        dict(k='white', t=e1(0.0)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=e1(0.0), db=-9),
        dict(k='flash', c='green', t=e1(0.25), a=0.6), dict(k='sfx', f='ding sfx.mp3', t=e1(0.25), db=-5),
        dict(k='label', t=e1(0.25), d=1.3, head=(0, 0)),
        dict(k='flash', c='green', t=e1(1.25), a=0.5), dict(k='sfx', f='money sfx.mp3', t=e1(1.25), db=-6),
        dict(k='flash', c='red', t=et(5.06), d=0.25, a=0.7), dict(k='sfx', f='fahhh sfx.mp3', t=et(5.06), db=-3),
        dict(k='white', t=et(9.62)),
        dict(k='typed', text='*talking business*', t0=et(9.7), t1=et(12.4)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(9.7), db=-12, start=True, dur=1.0),
        dict(k='white', t=et(17.10, 5)),
        dict(k='sfx', f='akward sfx.mp3', t=et(20.42, 5), db=-7, start=True),
        dict(k='white', t=et(24.12, 6)),
        dict(k='flash', c='red', t=et(25.94, 6), d=0.25, a=0.6), dict(k='sfx', f='shock sfx.mp3', t=et(25.94, 6), db=-6),
        dict(k='typed', text='*Did you know this?*', t0=et(26.4, 6), t1=et(28.15, 6)),
    ]
    return ev
