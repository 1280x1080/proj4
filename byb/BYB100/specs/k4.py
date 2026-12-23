S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/trev_f.mkv'; WORDS = '/home/user/proj4/byb/BYB100/specs/trev.json'
# list video (new format): 3 moments Trevor was not ready for: they kneel, the $20,000 card is $500, the neck joke. All moments were used one by one before (BYB92, 98, 99)
M = 13.680; R = 49.216
WIDE = (960, 540, 1080); T_MED = (900, 560, 820); T_CL = (900, 540, 640); G_ST = (560, 430, 860); G_CL = (560, 380, 640); J_CL = (960, 330, 640); MID = (780, 520, 1000)
SHAKE = (1190, 540, 1080); KNEEL = (1050, 520, 1000); K2 = (1120, 510, 960); TREV = (1370, 330, 620)
RT = (975, 520, 820); RC = (975, 480, 620); RG = (690, 455, 900)
WORDFIX = {round(R + 1.18, 2): '20,000$', round(R + 1.46, 2): None, round(R + 5.06, 2): '500$'}
TITLE = ['^3 ^times Trevor was *NOT', 'ready for these guys 💀']
SEED = 1002
GRADE = dict(c=1.0, s=1.0, warm=0.01, b=0)
SPD, PITCH = 1.0, 1.08
SWOOSH = True
MUSIC = ('Subway Surfers.mp3', 0.0, -11)
SEGS = [
    dict(s0=M + 11.95, s1=M + 13.75, cams=[(0, T_MED, 0)]),
    dict(s0=8.95, s1=10.70, cams=[(0, SHAKE, 0), (9.75, KNEEL, 0.3)]),
    dict(s0=12.05, s1=13.66, cams=[(0, K2, 0), (12.80, TREV, 0.3)]),
    dict(s0=R + 0.00, s1=R + 2.82, cams=[(0, RG, 0), (R + 2.05, RT, 0.3)]),
    dict(s0=R + 4.98, s1=R + 6.60, cams=[(0, WIDE, 0), (R + 5.95, RC, 0.25)]),
    dict(s0=M + 5.80, s1=M + 8.62, cams=[(0, G_CL, 0), (M + 7.10, J_CL, 0), (M + 7.85, MID, 0)]),
    dict(s0=M + 8.62, s1=M + 11.08, cams=[(0, G_ST, 0), (M + 9.95, T_MED, 0)]),
    dict(s0=M + 13.20, s1=M + 15.40, cams=[(0, T_MED, 0), (M + 13.6, T_CL, 0.4)]),
]
EXTRA_CAPS = []
def events(et):
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True),
        dict(k='typed', text='*Trevor can NOT hold it*', green=['NOT'], t0=0.25, t1=et(M + 13.70, 0)),
        dict(k='cflash', t=et(8.95, 1)),
        dict(k='typed', text='*1. they KNEELED*', green=['1.'], t0=et(9.05, 1), t1=et(10.68, 1)),
        dict(k='flash', c='purple', t=et(9.95, 1), sfx='rizz sfx.mp3', rel=0.0),
        dict(k='cflash', t=et(R + 0.0, 3)),
        dict(k='typed', text='*2. his card lost $19,500*', green=['2.'], t0=et(R + 0.1, 3), t1=et(R + 2.78, 3)),
        dict(k='flash', c='red', t=et(R + 5.08, 4)),
        dict(k='cflash', t=et(M + 5.80, 5)),
        dict(k='typed', text='*3. the NECK joke*', green=['3.'], t0=et(M + 5.90, 5), t1=et(M + 8.55, 5)),
        dict(k='flash', c='red', t=et(M + 9.92, 6), sfx='vine-boom.mp3', rel=-2.0),
        dict(k='flash', c='green', t=et(M + 13.9, 7), sfx='anime-wow-sound-effect.mp3'),
        dict(k='pop', img='../meme/trying not to laugh.png', slide=True, t0=et(M + 14.3, 7), t1=et(M + 15.3, 7), h=0.28, dy=250),
    ]
