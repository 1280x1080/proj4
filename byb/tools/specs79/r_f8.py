S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVOR LEARNS ABOUT REDEMPTIONS .mp4'; KSRC = '/dev/shm/k/redeem.mp4'; WORDS = S + '/tr/redeem.json'
TWO0 = (690, 455, 900); T_MED = (975, 520, 820); T_CL = (975, 500, 640); WIDE = (960, 520, 1060)
L_MED = (430, 600, 820); R_MED = (1400, 580, 820); TR = (1180, 520, 860); LT = (700, 530, 860)
WORDFIX = {1.18: '20,000$', 1.46: None, 5.06: '500$', 13.2: None}
# hook = the price drop ("What is it now? 500 maybe") -> white rewind to "I promise you 20,000" -> why redeem -> late signatures -> biggest sale ever
TITLE = ['Bro could have bought 40 PS5', 'Pros with this CARD 💀']
SEED = 307
GRADE = dict(c=1.17, s=1.26, warm=0.05, b=-1)
SPD, PITCH = 1.08, 1.13
MUSIC = ('Subway Surfers.mp3', 0.0, -13)
SEGS = [
    dict(s0=2.08, s1=2.80, cams=[(0, (930, 510, 600), 0)]),
    dict(mirror=True, s0=4.85, s1=5.90, cams=[(0, T_CL, 0)]),
    dict(mirror=True, s0=0.00, s1=1.95, cams=[(0, WIDE, 0), (1.1, (440, 430, 900), 0.3)]),
    dict(s0=8.05, s1=9.60, cams=[(0, TR, 0)]),
    dict(mirror=True, s0=9.62, s1=13.25, cams=[(0, LT, 0), (12.0, T_CL, 0.3)]),
    dict(s0=16.55, s1=21.90, cams=[(0, L_MED, 0), (18.6, (975, 520, 700), 0.35)]),
    dict(mirror=True, s0=24.14, s1=28.15, cams=[(0, LT, 0), (27.15, T_CL, 0)]),
    dict(s0=28.55, s1=32.95, cams=[(0, WIDE, 0), (29.6, L_MED, 0.35), (31.9, T_CL, 0.3)]),
]
EXTRA_CAPS = []
def events(et):
    ev = [
        dict(k='sfx', f='akward sfx.mp3', t=0.05, db=-9, start=True),
        dict(k='flash', c='red', t=et(5.06), d=0.25, a=0.7), dict(k='sfx', f='fahhh sfx.mp3', t=et(5.06), db=-3),
        dict(k='pop', img='skull.png', t0=et(5.08), t1=et(5.9), h=0.3, dy=250),
        dict(k='white', t=et(0.0, 2)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(0.0, 2), db=-9),
        dict(k='flash', c='green', t=et(1.25, 2), a=0.6), dict(k='sfx', f='money sfx.mp3', t=et(1.25, 2), db=-5),
        dict(k='flash', c='green', t=et(8.15), a=0.55), dict(k='sfx', f='ding sfx.mp3', t=et(8.15), db=-5),
        dict(k='label', t=et(8.15), d=1.2, head=(0, 0)),
        dict(k='typed', text='*the hobby explained*', t0=et(10.0), t1=et(12.2)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(10.0), db=-12, start=True, dur=0.8),
        dict(k='flash', c='red', t=et(21.3), d=0.22, a=0.5), dict(k='sfx', f='ceeday-huh-sound-effect (1).mp3', t=et(21.3), db=-8),
        dict(k='flash', c='red', t=et(25.94), d=0.25, a=0.6), dict(k='sfx', f='shock sfx.mp3', t=et(25.94), db=-6),
        dict(k='white', t=et(28.55)),
        dict(k='flash', c='green', t=et(31.70), a=0.55), dict(k='sfx', f='money sfx.mp3', t=et(31.70), db=-6),
        dict(k='pop', img='laugh.png', t0=et(32.0), t1=et(32.95), h=0.3, dy=250),
        dict(k='typed', text='*lowkenuinely painful*', t0=et(31.9), t1=et(32.95)),
    ]
    return ev
