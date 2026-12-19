S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVOR LEARNS ABOUT REDEMPTIONS .mp4'; KSRC = '/dev/shm/k/redeem_f.mp4'; WORDS = S + '/tr/redeem.json'
TWO0 = (690, 455, 900); T_MED = (975, 520, 820); T_CL = (975, 500, 640); WIDE = (960, 520, 1060)
L_MED = (430, 600, 820); R_MED = (1400, 580, 820); TR = (1180, 520, 860); LT = (700, 530, 860)
WORDFIX = {1.18: '20,000$', 1.46: None, 5.06: '500$'}
# Trevor asks why you redeem -> players sign late -> product ships without them -> hobby hates it -> payoff: the $20,000 card is now $500
TITLE = ['Why this Trevor card is', 'now only *$500* 💀']
SEED = 934
GRADE = dict(c=1.02, s=1.0, warm=0.0, b=0)
SPD, PITCH = 1.03, 1.14
SWOOSH = True
MUSIC = ('Let Me Know Meme - Best Part Looped (Slowed).mp3', 0.0, -11)
SEGS = [
    dict(s0=6.95, s1=9.60, cams=[(0, T_MED, 0)]),
    dict(mirror=True, s0=9.62, s1=13.25, cams=[(0, L_MED, 0), (12.0, TR, 0.3)]),
    dict(s0=13.95, s1=14.40, cams=[(0, T_CL, 0)]),
    dict(s0=17.10, s1=18.60, cams=[(0, L_MED, 0)]),
    dict(mirror=True, s0=21.90, s1=22.78, cams=[(0, (930, 510, 560), 0)]),
    dict(s0=24.15, s1=27.50, cams=[(0, LT, 0), (27.15, T_CL, 0)]),
    dict(mirror=True, s0=0.00, s1=2.82, cams=[(0, T_MED, 0), (2.05, TWO0, 0.3)]),
    dict(s0=4.98, s1=5.95, cams=[(0, R_MED, 0)]),
]
EXTRA_CAPS = []
def events(et):
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-6, start=True),
        dict(k='label', t=et(7.30, 0), d=1.0, head=(0, 0)),
        dict(k='pop', img='think.png', slide=True, t0=et(12.3, 1), t1=et(13.25, 1), h=0.28, dy=250),
        dict(k='typed', text='*they sign LATE*', t0=et(17.10, 3), t1=et(18.60, 3)),
        dict(k='flash', c='red', t=et(25.94, 5)),
        dict(k='cflash', t=et(0.00, 6)),
        dict(k='flash', c='green', t=et(1.20, 6)),
        dict(k='pop', img='card1.png', boom=True, t0=et(1.20, 6), t1=et(1.20, 6) + 1.0, h=0.44, dy=-275),
        dict(k='flash', c='red', t=et(5.10, 7)),
        dict(k='pop', img='crying sob.png', slide=True, t0=et(5.15, 7), t1=et(5.95, 7), h=0.3, dy=250),
    ]
