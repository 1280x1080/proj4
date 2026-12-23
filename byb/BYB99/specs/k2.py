S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/wigs_f.mkv'; WORDS = '/home/user/proj4/byb/BYB99/specs/wigs.json'
# mills clip = M + its own time. Joke already used once in BYB92 1, new order + new footage: joke first -> the same guy kneeling for Trevor earlier -> rips the pack -> Davis Mills -> EW -> joke -> Trevor hides his face
M = 13.70
G_ST = (560, 430, 860); G_CL = (560, 380, 640); T_MED = (900, 560, 820); T_CL = (900, 540, 640); J_CL = (960, 330, 640); WIDE = (960, 540, 1080); MID = (780, 520, 1000)
SHAKE = (1190, 540, 1080); KNEEL = (1050, 520, 1000)
WORDFIX = {17.22: 'Red', 18.16: 'Nashaun,'}
TITLE = ['He ^KNEELED for Trevor', 'then *roasted* a QB 💀']
SEED = 992
GRADE = dict(c=1.0, s=1.0, warm=0.01, b=0)
SPD, PITCH = 1.0, 1.08
SWOOSH = True
MUSIC = ('Ts Pmo.mp3', 0.0, -11)
SEGS = [
    dict(s0=M + 8.62, s1=M + 11.08, cams=[(0, G_CL, 0), (M + 9.85, MID, 0.3)]),
    dict(s0=8.95, s1=10.85, cams=[(0, SHAKE, 0), (9.75, KNEEL, 0.3)]),
    dict(s0=M + 2.18, s1=M + 2.80, cams=[(0, G_ST, 0)]),
    dict(s0=M + 3.45, s1=M + 5.45, cams=[(0, G_ST, 0), (M + 4.5, (700, 600, 700), 0.5)]),
    dict(s0=M + 5.80, s1=M + 8.62, cams=[(0, G_CL, 0), (M + 7.10, J_CL, 0), (M + 7.85, MID, 0)]),
    dict(s0=M + 8.62, s1=M + 11.95, cams=[(0, G_ST, 0), (M + 10.1, T_MED, 0), (M + 11.1, WIDE, 0.3)]),
    dict(s0=M + 11.95, s1=M + 15.40, cams=[(0, T_MED, 0), (M + 13.3, T_CL, 0.4)]),
]
EXTRA_CAPS = []
VB = 0.085
def events(et):
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True),
        dict(k='flash', c='red', t=et(M + 9.92, 0)),
        dict(k='cflash', t=et(8.95, 1)),
        dict(k='typed', text='*the SAME guy earlier*', green=['SAME'], t0=et(8.98, 1), t1=et(10.80, 1)),
        dict(k='sfx', f='rizz sfx.mp3', t=et(9.95, 1) - 0.195, rel=-4, start=True),   # no colour here: two camera flashes are already close
        dict(k='cflash', t=et(M + 2.18, 2)),
        dict(k='typed', text='*ripping the pack*', t0=et(M + 3.95, 3), t1=et(M + 5.40, 3)),
        dict(k='flash', c='red', t=et(M + 7.20, 4), sfx='ceeday-huh-sound-effect (1).mp3', noduck=True),
        dict(k='flash', c='red', t=et(M + 9.92, 5), sfx='vine-boom.mp3', rel=-2.0),
        dict(k='pop', img='../meme/trying not to laugh.png', slide=True, t0=et(M + 12.05, 6), t1=et(M + 13.4, 6), h=0.28, dy=250),
        dict(k='flash', c='green', t=et(M + 14.28, 6), sfx='anime-wow-sound-effect.mp3'),
    ]
