S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/wigs_f.mkv'; WORDS = '/home/user/proj4/byb/BYB99/specs/wigs.json'
# footage never used before: "ALL HAIL THE KING INTRO" (0-13.70 of wigs_f.mkv)
# hook = wig guy shakes his hand and goes down on one knee -> camera flash -> how it started: the chant -> nobody there -> Trevor walks in -> both kneel -> the wig falls -> Trevor laughs
TWO = (980, 480, 900); LM = (770, 330, 560); RM = (1220, 330, 560); WIDE = (1000, 540, 1080); WR = (1340, 540, 1080)
SHAKE = (1190, 540, 1080); KNEEL = (1050, 520, 1000); K2 = (1120, 510, 960); TREV = (1370, 330, 620)
TITLE = ['Grown men in Trevor ^WIGS', '*KNEELED* for him 💀']
SEED = 991
GRADE = dict(c=1.0, s=1.0, warm=0.01, b=0)
SPD, PITCH = 1.0, 1.08
SWOOSH = True
MUSIC = ('One Piece OST - Mother Sea (First Part) [Extended Version] [o231fOo8cNg] start from 0.50.mp3', 0.5, -11)
SEGS = [
    dict(s0=8.95, s1=10.85, cams=[(0, SHAKE, 0), (9.75, KNEEL, 0.3)]),
    dict(s0=0.00, s1=7.15, cams=[(0, TWO, 0), (2.62, LM, 0), (4.40, TWO, 0), (5.05, RM, 0)]),
    dict(s0=7.15, s1=13.68, cams=[(0, WR, 0), (8.75, SHAKE, 0.4), (9.80, KNEEL, 0.3), (10.75, SHAKE, 0.3), (11.95, K2, 0.3), (12.85, (1180, 540, 1080), 0.2), (13.10, TREV, 0.25)]),
]
EXTRA_CAPS = []
VB, AK = 0.085, 0.025   # first audible moment of the file
def events(et):
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True),
        dict(k='sfx', f='vine-boom.mp3', t=et(9.95, 0) - VB, rel=-4, start=True),
        dict(k='cflash', t=et(0.00, 1)),
        dict(k='sfx', f='akward sfx.mp3', t=et(4.50, 1) - AK, rel=-4, start=True),
        dict(k='flash', c='green', t=et(7.60, 2), sfx='anime-wow-sound-effect.mp3'),
        dict(k='typed', text='*the KING walks in*', green=['KING'], t0=et(7.65, 2), t1=et(9.30, 2)),
        dict(k='flash', c='purple', t=et(9.95, 2), sfx='rizz sfx.mp3', rel=0.0),
        dict(k='flash', c='red', t=et(12.30, 2)),
        dict(k='pop', img='../meme/trying not to laugh.png', slide=True, t0=et(12.90, 2), t1=et(13.66, 2), h=0.28, dy=250),
    ]
