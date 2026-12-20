S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVOR LEARNS ABOUT REDEMPTIONS .mp4'; KSRC = '/dev/shm/k/redeem_f.mp4'; WORDS = S + '/tr/redeem.json'
TWO0 = (690, 455, 900); T_MED = (975, 520, 820); T_CL = (975, 500, 640); WIDE = (960, 520, 1060)
L_MED = (430, 600, 820); R_MED = (1400, 580, 820); TR = (1180, 520, 860); LT = (700, 530, 860)
WORDFIX = {1.18: '20,000$', 1.46: None, 5.06: '500$'}
# hook = "do you sign like on time? I see. You feel me?" (they ask Trevor himself) -> flash rewind -> 20000 promise -> 500 -> why redeem -> finish on time -> don't have it yet -> hobby dislikes -> most expensive sale
TITLE = ['They asked Trevor if he', 'signs his cards *ON TIME* 💀']
SEED = 954
GRADE = dict(c=1.0, s=0.97, warm=0.02, b=0)
SPD, PITCH = 1.06, 1.10
SWOOSH = True
MUSIC = ('Let Me Know on Melodica - Meme Sound Effect [l-YqEViY_xE].mp3', 0.0, -11)
SEGS = [
    dict(s0=9.62, s1=15.45, cams=[(0, L_MED, 0), (12.0, TR, 0.3), (14.0, T_CL, 0.3)]),
    dict(mirror=True, s0=0.00, s1=2.82, cams=[(0, T_MED, 0), (2.05, TWO0, 0.3)]),
    dict(s0=4.98, s1=5.95, cams=[(0, R_MED, 0)]),
    dict(mirror=True, s0=6.95, s1=9.60, cams=[(0, (930, 510, 560), 0)]),
    dict(s0=16.55, s1=20.85, cams=[(0, L_MED, 0), (19.5, T_MED, 0.3)]),
    dict(mirror=True, s0=24.15, s1=27.55, cams=[(0, LT, 0), (27.15, T_CL, 0)]),
    dict(s0=28.55, s1=33.10, cams=[(0, L_MED, 0), (29.6, WIDE, 0.35), (31.9, T_MED, 0.3)]),
]
EXTRA_CAPS = []
def events(et):
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, db=-8, start=True),
        dict(k='flash', c='red', t=et(12.94, 0)),
        dict(k='pop', img='skull.png', slide=True, t0=et(12.94, 0), t1=et(14.36, 0), h=0.26, dy=250),
        dict(k='cflash', t=et(0.00, 1)),
        dict(k='flash', c='green', t=et(1.20, 1)),
        dict(k='pop', img='card1.png', boom=True, t0=et(1.20, 1), t1=et(1.20, 1) + 1.0, h=0.44, dy=-275),
        dict(k='flash', c='red', t=et(5.10, 2)),
        dict(k='typed', text='*how redemptions work*', t0=et(16.55, 4), t1=et(20.85, 4)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(16.55, 4), db=-12, start=True, dur=0.8),
        dict(k='cflash', t=et(28.55, 6)),
        dict(k='flash', c='green', t=et(31.88, 6)),
        dict(k='pop', img='card1.png', boom=True, t0=et(31.88, 6), t1=et(33.1, 6), h=0.44, dy=-275),
    ]
