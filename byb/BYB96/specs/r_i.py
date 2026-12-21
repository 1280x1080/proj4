S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVOR LEARNS ABOUT REDEMPTIONS .mp4'; KSRC = '/dev/shm/k/redeem_f.mp4'; WORDS = S + '/tr/redeem.json'
TWO0 = (690, 455, 900); T_MED = (975, 520, 820); T_CL = (975, 500, 640); WIDE = (960, 520, 1060)
L_MED = (430, 600, 820); R_MED = (1400, 580, 820); TR = (1180, 520, 860); LT = (700, 530, 860)
WORDFIX = {1.18: '20,000$', 1.46: None, 5.06: '500$'}
# straight story order, whole convo (nothing cut): 20000 promise -> 500 -> why redeem -> sign on time -> don't have it yet -> hobby dislikes -> most expensive sale ever
TITLE = ['Trevor asked how his', 'OWN cards ^work 💀']
SEED = 962
GRADE = dict(c=1.0, s=0.97, warm=0.02, b=0)
SPD, PITCH = 1.08, 1.12
SWOOSH = True
MUSIC = ('wtf u tryna say (official video).mp3', 0.0, -11)
SEGS = [
    dict(s0=0.00, s1=2.82, cams=[(0, T_MED, 0), (2.05, TWO0, 0.3)]),
    dict(s0=4.98, s1=5.95, cams=[(0, R_MED, 0)]),
    dict(s0=6.95, s1=9.60, cams=[(0, (930, 510, 560), 0)]),
    dict(mirror=True, s0=9.62, s1=13.25, cams=[(0, L_MED, 0), (12.0, TR, 0.3)]),
    dict(s0=13.95, s1=15.45, cams=[(0, T_MED, 0)]),
    dict(mirror=True, s0=16.55, s1=20.85, cams=[(0, L_MED, 0), (19.0, WIDE, 0.3)]),
    dict(s0=20.92, s1=24.00, cams=[(0, T_MED, 0)]),
    dict(mirror=True, s0=24.15, s1=28.10, cams=[(0, LT, 0), (27.15, T_CL, 0)]),
    dict(s0=28.55, s1=34.05, cams=[(0, L_MED, 0), (29.6, WIDE, 0.35), (31.9, T_MED, 0.3)]),
]
EXTRA_CAPS = []
def events(et):
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True),
        dict(k='flash', c='red', t=et(5.06, 1)),
        dict(k='pop', img='crying sob.png', slide=True, t0=et(5.10, 1), t1=et(5.95, 1), h=0.3, dy=250),
        dict(k='typed', text='*how redemptions work*', t0=et(9.62, 3), t1=et(13.25, 3)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(9.62, 3), start=True, dur=0.8),
        dict(k='cflash', t=et(13.95, 4)),
        dict(k='flash', c='red', t=et(21.30, 6)),
        dict(k='cflash', t=et(24.15, 7)),
        dict(k='flash', c='red', t=et(25.94, 7)),
        dict(k='flash', c='green', t=et(31.66, 8)),
        dict(k='sfx', f='money sfx.mp3', t=et(31.50, 8), start=True),
        dict(k='pop', img='card1.png', boom=True, t0=et(31.66, 8), t1=et(33.3, 8), h=0.44, dy=-275),
    ]
