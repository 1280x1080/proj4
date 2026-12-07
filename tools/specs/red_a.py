S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVOR LEARNS ABOUT REDEMPTIONS .mp4'; KSRC = '/dev/shm/k/redeem.mp4'; WORDS = S + '/tr/redeem.json'
TITLE = ['This card was worth 20,000$', 'until this happened 💀']
SEED = 5
GRADE = dict(c=1.09, s=1.18, warm=0.025)
MUSIC = ('joyful - chess (slowed).mp3', 2.0, -12)
TWO0 = (690, 455, 900); T_MED = (975, 500, 680); T_CL = (975, 470, 520); WIDE = (960, 520, 1060)
L_MED = (430, 580, 720); R_MED = (1400, 560, 740); TR = (1180, 520, 860)
WORDFIX = {1.18: '20,000$', 1.46: None, 5.06: '500$', 13.2: None}
SEGS = [
    dict(s0=0.00, s1=2.85, cams=[(0, TWO0, 0), (2.0, T_MED, 0.3)]),
    dict(s0=4.62, s1=6.05, cams=[(0, R_MED, 0)]),
    dict(s0=6.90, s1=13.30, cams=[(0, L_MED, 0), (9.55, R_MED, 0.4), (12.3, TR, 0.3)]),
    dict(s0=13.80, s1=20.85, cams=[(0, T_CL, 0), (14.6, WIDE, 0.3), (17.1, R_MED, 0.35), (20.35, T_MED, 0.3)]),
]
EXTRA_CAPS = []
def events(et):
    ev = [
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=0.05, db=-8),
        dict(k='typed', text='*Shows 20,000$ card*', t0=0.3, t1=2.3, green=['20,000$']),
        dict(k='sfx', f='typing 2 sfx.mp3', t=0.3, db=-12, start=True, dur=1.1),
        dict(k='flash', c='green', t=et(1.25), a=0.6), dict(k='sfx', f='money sfx.mp3', t=et(1.25), db=-6),
        dict(k='sfx', f='akward sfx.mp3', t=et(2.12), db=-5, start=True),
        dict(k='flash', c='green', t=et(2.3), a=0.5), dict(k='sfx', f='ding sfx.mp3', t=et(2.3), db=-6),
        dict(k='label', t=et(2.2), d=0.65, head=(975, 380)),
        dict(k='flash', c='red', t=et(5.1), d=0.25, a=0.7), dict(k='sfx', f='fahhh sfx.mp3', t=et(5.1), db=-3),
        dict(k='pop', img='crying sob.png', t0=et(5.12), t1=et(6.0), h=0.3, dy=-260),
        dict(k='sfx', f='akward sfx.mp3', t=et(8.12), db=-6, start=True),
        dict(k='white', t=et(13.8)),
        dict(k='typed', text='*learning the hobby*', t0=et(14.05), t1=et(16.4)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(14.05), db=-12, start=True, dur=1.1),
        dict(k='typed', text='*Did you know this?*', t0=et(18.3), t1=et(20.6)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(18.3), db=-12, start=True, dur=1.1),
        dict(k='flash', c='green', t=et(20.45), a=0.45),
    ]
    EXTRA_CAPS.append(('hahaha', et(15.45), et(16.4)))
    return ev
