S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVOR LEARNS ABOUT REDEMPTIONS .mp4'; KSRC = '/dev/shm/k/redeem_f.mp4'; WORDS = S + '/tr/redeem.json'
TWO0 = (690, 455, 900); T_MED = (975, 520, 820); T_CL = (975, 500, 640); WIDE = (960, 520, 1060)
L_MED = (430, 600, 820); R_MED = (1400, 580, 820); TR = (1180, 520, 860); LT = (700, 530, 860)
WORDFIX = {1.18: '20,000$', 1.46: None, 5.06: '500$'}
# hook = "$500, maybe." -> camera flash rewind -> $20,000 promise -> why redeem -> players sign late -> hobby hates it -> payoff: his most expensive sale ever
TITLE = ['From ^$20000 to *$500*', "but here's the TWIST 💀"]
SEED = 933
GRADE = dict(c=1.0, s=0.97, warm=0.02, b=0)
SPD, PITCH = 1.08, 1.12
SWOOSH = True
MUSIC = ('One Piece OST - Mother Sea (First Part) [Extended Version] [o231fOo8cNg] start from 0.50.mp3', 50.0, -11)
SEGS = [
    dict(s0=4.98, s1=5.95, cams=[(0, R_MED, 0)]),
    dict(s0=0.00, s1=2.82, cams=[(0, T_MED, 0), (2.05, TWO0, 0.3)]),
    dict(mirror=True, s0=6.95, s1=9.60, cams=[(0, (930, 510, 560), 0)]),
    dict(s0=9.62, s1=13.25, cams=[(0, L_MED, 0), (12.0, TR, 0.3)]),
    dict(s0=13.95, s1=14.40, cams=[(0, T_CL, 0)]),
    dict(mirror=True, s0=17.10, s1=18.60, cams=[(0, L_MED, 0)]),
    dict(s0=24.15, s1=27.55, cams=[(0, LT, 0), (27.15, T_CL, 0)]),
    dict(mirror=True, s0=28.55, s1=33.10, cams=[(0, L_MED, 0), (29.6, WIDE, 0.35), (31.9, T_MED, 0.3)]),
]
EXTRA_CAPS = []
def events(et):
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, db=-7, start=True),
        dict(k='flash', c='red', t=et(5.10, 0)),
        dict(k='pop', img='crying sob.png', slide=True, t0=et(5.10, 0), t1=et(5.95, 0), h=0.3, dy=250),
        dict(k='cflash', t=et(0.00, 1)),
        dict(k='label', t=et(0.30, 1), d=0.9, head=(0, 0)),
        dict(k='flash', c='green', t=et(1.20, 1)),
        dict(k='pop', img='card1.png', boom=True, t0=et(1.20, 1), t1=et(1.20, 1) + 1.0, h=0.44, dy=-275),
        dict(k='typed', text='*how redemptions work*', t0=et(9.62, 3), t1=et(13.25, 3)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(9.62, 3), db=-12, start=True, dur=0.8),
        dict(k='flash', c='red', t=et(25.94, 6)),
        dict(k='cflash', t=et(28.55, 7)),
        dict(k='flash', c='green', t=et(31.88, 7)),
        dict(k='pop', img='card1.png', boom=True, t0=et(31.88, 7), t1=et(33.1, 7), h=0.44, dy=-275),
    ]
