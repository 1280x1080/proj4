S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVOR LEARNS ABOUT REDEMPTIONS .mp4'; KSRC = '/dev/shm/k/redeem.mp4'; WORDS = S + '/tr/redeem.json'
TITLE = ['This card was worth 20,000$', 'until THIS happened 💀']
SEED = 5
GRADE = dict(c=1.13, s=1.26, warm=0.025)
SPD, PITCH = 1.07, 1.12   # ANTI VIEWJAIL: speed up + pitch up voices
MUSIC = ('joyful - chess (slowed).mp3', 2.0, -12)
TWO0 = (690, 455, 900); T_MED = (975, 520, 820); T_CL = (975, 500, 640); WIDE = (960, 520, 1060)
L_MED = (430, 600, 820); R_MED = (1400, 580, 820); TR = (1180, 520, 860); LT = (700, 530, 860)
WORDFIX = {1.18: '20,000$', 1.46: None, 5.06: '500$', 13.2: None}
# straight hook (title + money line). real order: price -> drop -> why -> late signing -> "I see" -> hobby hates it -> "Oh really?" -> biggest sale ever
SEGS = [
    dict(s0=0.00, s1=2.85, cams=[(0, TWO0, 0), (2.05, T_MED, 0.3)]),                 # "Call this card, I promise you 20,000$. What is it now?"
    dict(mirror=True, s0=4.70, s1=6.00, cams=[(0, R_MED, 0)]),                                    # "500$, maybe."
    dict(s0=8.08, s1=13.25, cams=[(0, T_MED, 0), (9.6, L_MED, 0.35), (12.0, TR, 0.3)]),  # "why do you have to redeem it..." / "because sometimes the players..."
    dict(s0=13.85, s1=14.45, cams=[(0, T_CL, 0)]),                                   # "I see."
    dict(mirror=True, s0=24.14, s1=27.55, cams=[(0, LT, 0), (27.15, T_CL, 0)]),                   # "So then people actually very much dislike that in the hobby." "Oh really?"
    dict(s0=27.90, s1=33.10, cams=[(0, L_MED, 0), (29.4, WIDE, 0.35), (31.9, T_MED, 0.3)]),  # "Yeah. Because this product we just ripped had your most expensive sale ever."
]
EXTRA_CAPS = []
def events(et):
    ev = [
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=0.05, db=-8),
        dict(k='flash', c='green', t=et(1.25), a=0.6), dict(k='sfx', f='money sfx.mp3', t=et(1.25), db=-6),
        dict(k='flash', c='green', t=et(2.30), a=0.6), dict(k='sfx', f='ding sfx.mp3', t=et(2.30), db=-5),
        dict(k='label', t=et(2.30), d=1.2, head=(0, 0)),
        dict(k='flash', c='red', t=et(5.06), d=0.25, a=0.7), dict(k='sfx', f='fahhh sfx.mp3', t=et(5.06), db=-3),
        dict(k='pop', img='crying sob.png', t0=et(5.08), t1=et(6.0), h=0.3, dy=-260),
        dict(k='white', t=et(9.62)),
        dict(k='typed', text='*learning the hobby*', t0=et(9.7), t1=et(12.2)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(9.7), db=-12, start=True, dur=1.1),
        dict(k='white', t=et(24.14)),
        dict(k='flash', c='red', t=et(25.94), d=0.25, a=0.6), dict(k='sfx', f='shock sfx.mp3', t=et(25.94), db=-6),
        dict(k='sfx', f='akward sfx.mp3', t=et(27.2), db=-6, start=True),
        dict(k='pop', img='card1.png', t0=et(29.4), t1=et(31.85), h=0.62, dy=-40),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(29.4), db=-8),
        dict(k='flash', c='green', t=et(31.88), a=0.65), dict(k='sfx', f='money sfx.mp3', t=et(31.88), db=-4),
        dict(k='typed', text='*most expensive sale ever*', t0=et(31.9), t1=et(33.1)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(31.9), db=-12, start=True, dur=1.0),
    ]
    return ev
