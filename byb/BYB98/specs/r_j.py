S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVOR LEARNS ABOUT REDEMPTIONS .mp4'; KSRC = '/dev/shm/k/redeem_f.mp4'; WORDS = S + '/tr/redeem.json'
TWO0 = (690, 455, 900); T_MED = (975, 520, 820); T_CL = (975, 500, 640); WIDE = (960, 520, 1060)
L_MED = (430, 600, 820); R_MED = (1400, 580, 820); TR = (1180, 520, 860); LT = (700, 530, 860)
WORDFIX = {1.18: '20,000$', 1.46: None, 5.06: '500$'}
# straight order, ends on Trevor's shocked "Oh really?": 20000 -> 500 -> why redeem -> sign on time -> don't have it yet -> hobby dislikes it -> oh really?
TITLE = ['This Trevor card *LOST*', '^$19,500 and here is WHY 💀']
SEED = 982
GRADE = dict(c=1.0, s=0.97, warm=0.02, b=0)
SPD, PITCH = 1.07, 1.09
SWOOSH = True
MUSIC = ('Ts Pmo.mp3', 0.0, -11)
SEGS = [
    dict(mirror=True, s0=0.00, s1=2.82, cams=[(0, TWO0, 0), (2.05, T_MED, 0.3)]),
    dict(mirror=True, s0=4.98, s1=5.95, cams=[(0, R_MED, 0)]),
    dict(mirror=True, s0=6.95, s1=9.60, cams=[(0, T_CL, 0)]),
    dict(s0=9.62, s1=13.25, cams=[(0, WIDE, 0), (11.4, L_MED, 0.3)]),
    dict(mirror=True, s0=13.95, s1=15.45, cams=[(0, T_CL, 0)]),
    dict(s0=16.55, s1=20.85, cams=[(0, LT, 0), (19.0, T_MED, 0.3)]),
    dict(mirror=True, s0=20.92, s1=24.00, cams=[(0, WIDE, 0)]),
    dict(s0=24.15, s1=28.15, cams=[(0, L_MED, 0), (27.15, (975, 500, 560), 0)]),
]
EXTRA_CAPS = []
def events(et):
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True),
        dict(k='flash', c='green', t=et(1.18, 0)),
        dict(k='pop', img='card1.png', boom=True, t0=et(1.18, 0), t1=et(2.60, 0), h=0.32, dx=-350, dy=-290),
        dict(k='flash', c='red', t=et(5.06, 1)),
        dict(k='pop', img='../meme/cooked.png', slide=True, t0=et(5.10, 1), t1=et(5.95, 1), h=0.28, dy=250),
        dict(k='flash', c='green', t=et(12.76, 3)),
        dict(k='cflash', t=et(16.55, 5)),
        dict(k='flash', c='red', t=et(21.30, 6)),
        dict(k='cflash', t=et(24.15, 7)),
        dict(k='flash', c='red', t=et(25.94, 7)),
        dict(k='pop', img='../meme/genuinely shocked.png', slide=True, t0=et(27.20, 7), t1=et(28.12, 7), h=0.30, dy=250),
    ]
