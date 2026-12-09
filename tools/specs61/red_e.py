S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVOR LEARNS ABOUT REDEMPTIONS .mp4'; KSRC = '/dev/shm/k/redeem.mp4'; WORDS = S + '/tr/redeem.json'
TITLE = ['This card DROPPED from', '20,000$ to 500$ 💀']
SEED = 57
GRADE = dict(c=1.15, s=1.23, warm=0.02)
SPD, PITCH = 1.07, 1.12   # ANTI VIEWJAIL: speed up + pitch up voices
MUSIC = ('joyful - chess (slowed).mp3', 2.0, -12)
TWO0 = (690, 455, 900); T_MED = (975, 520, 820); T_CL = (975, 500, 640); WIDE = (960, 520, 1060)
L_MED = (430, 600, 820); R_MED = (1400, 580, 820); TR = (1180, 520, 860); LT = (700, 530, 860)
WORDFIX = {1.18: '20,000$', 1.46: None, 5.06: '500$', 13.2: None}
# flash-forward hook "500$, maybe." -> white rewind to the price -> why -> late signing -> hobby hates it
SEGS = [
    dict(s0=4.70, s1=6.00, cams=[(0, R_MED, 0)]),                                     # "500$, maybe." (flash-forward)
    dict(s0=0.00, s1=2.85, cams=[(0, T_MED, 0), (2.05, TWO0, 0.3)]),                  # rewind, label
    dict(mirror=True, s0=6.95, s1=9.60, cams=[(0, T_CL, 0)]),                        # Trevor: "why do you have to redeem it..."
    dict(s0=9.62, s1=13.25, cams=[(0, L_MED, 0), (12.0, TR, 0.3)]),
    dict(s0=13.85, s1=14.45, cams=[(0, T_CL, 0)]),                                    # "I see."
    dict(s0=17.10, s1=20.88, cams=[(0, L_MED, 0), (18.6, WIDE, 0.35)]),
    dict(mirror=True, s0=20.88, s1=23.96, cams=[(0, TR, 0), (22.4, T_CL, 0.3)]),     # "They don't have it yet... haven't packed yet."
    dict(s0=24.14, s1=27.55, cams=[(0, LT, 0), (27.15, T_CL, 0)]),
]
EXTRA_CAPS = []
def events(et):
    ev = [
        dict(k='flash', c='red', t=et(5.06, 0), d=0.25, a=0.7), dict(k='sfx', f='windows-error-sound_9PcNR0C.mp3', t=et(5.06, 0), db=-5),
        dict(k='pop', img='skull.png', t0=et(5.08, 0), t1=et(6.0, 0), h=0.28, dy=250),
        dict(k='white', t=et(0.0, 1)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(0.0, 1), db=-9),
        dict(k='flash', c='green', t=et(0.30, 1), a=0.6), dict(k='sfx', f='ding sfx.mp3', t=et(0.30, 1), db=-5),
        dict(k='label', t=et(0.30, 1), d=1.2, head=(0, 0)),
        dict(k='flash', c='green', t=et(1.25), a=0.55), dict(k='sfx', f='money sfx.mp3', t=et(1.25), db=-6),
        dict(k='typed', text='*Trevor asks the real question*', t0=et(7.1), t1=et(9.5)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(7.1), db=-12, start=True, dur=1.1),
        dict(k='flash', c='green', t=et(14.02), a=0.45), dict(k='sfx', f='ding sfx.mp3', t=et(14.02), db=-6),
        dict(k='pop', img='think.png', t0=et(21.3), t1=et(23.9), h=0.28, dy=250),
        dict(k='white', t=et(24.14)),
        dict(k='flash', c='red', t=et(25.94), d=0.25, a=0.6), dict(k='sfx', f='shock sfx.mp3', t=et(25.94), db=-6),
        dict(k='sfx', f='akward sfx.mp3', t=et(27.2), db=-6, start=True),
    ]
    return ev
