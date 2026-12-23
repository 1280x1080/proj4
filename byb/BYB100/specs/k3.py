S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/trev_f.mkv'; WORDS = '/home/user/proj4/byb/BYB100/specs/trev.json'
# trev_f = king intro 0 / mills M / NBA goat G / redemptions R, one keyed source. Goat answer used before (BYB90-98), new story: they hail him as the king -> ask his goat -> Dellavedova -> the wig guys lose it
G = 30.447
TWO = (980, 480, 900); SHAKE = (1190, 540, 1080); WR = (1340, 540, 1080)
WIDE = (960, 540, 1080); T_MED = (990, 570, 820); T_CL = (990, 550, 640); L_GUY = (430, 580, 860); LEFT = (450, 480, 880); RIGHT = (1560, 480, 860)
WORDFIX = {round(G + 14.2, 2): 'Dellavedova', round(G + 14.4, 2): None}
TITLE = ['They hailed him as ^KING', 'then he picked *HIM as GOAT 💀']
SEED = 1001
GRADE = dict(c=1.0, s=1.0, warm=0.01, b=0)
SPD, PITCH = 1.0, 1.08
SWOOSH = True
MUSIC = ('Ts Pmo.mp3', 0.0, -11)
SEGS = [
    dict(s0=G + 14.90, s1=G + 16.80, cams=[(0, T_CL, 0), (G + 15.62, LEFT, 0)]),
    dict(s0=5.05, s1=6.75, cams=[(0, TWO, 0)]),
    dict(s0=7.45, s1=9.35, cams=[(0, WR, 0), (8.6, SHAKE, 0.35)]),
    dict(s0=G + 5.62, s1=G + 7.50, cams=[(0, L_GUY, 0), (G + 6.55, WIDE, 0)]),
    dict(s0=G + 9.00, s1=G + 11.70, cams=[(0, T_MED, 0), (G + 9.4, (990, 545, 580), 2.3)]),
    dict(s0=G + 13.10, s1=G + 14.90, cams=[(0, T_CL, 0)]),
    dict(s0=G + 14.90, s1=G + 18.72, cams=[(0, WIDE, 0), (G + 15.62, RIGHT, 0), (G + 16.45, LEFT, 0), (G + 17.0, T_MED, 0), (G + 17.85, (760, 500, 980), 0.25)]),
]
EXTRA_CAPS = []
def events(et):
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True),
        dict(k='cflash', t=et(5.05, 1)),
        dict(k='flash', c='green', t=et(7.62, 2), sfx='anime-wow-sound-effect.mp3'),
        dict(k='typed', text='*the KING walks in*', green=['KING'], t0=et(7.66, 2), t1=et(9.30, 2)),
        dict(k='pop', img='bg_lebron.jpg', boom=True, t0=et(G + 9.10, 4), t1=et(G + 10.25, 4), h=0.30, dx=-355, dy=-300),
        dict(k='pop', img='bg_jordan.jpg', boom=True, t0=et(G + 10.40, 4), t1=et(G + 11.60, 4), h=0.30, dx=-355, dy=-300),
        dict(k='flash', c='green', t=et(G + 14.22, 5), sfx='correct sfx.mp3'),
        dict(k='pop', img='bg_delly.jpg', boom=True, t0=et(G + 14.22, 5), t1=et(G + 14.88, 5), h=0.32, dx=-355, dy=-290),
        dict(k='flash', c='red', t=et(G + 15.30, 6)),
        dict(k='pop', img='../meme/trying not to laugh.png', slide=True, t0=et(G + 16.95, 6), t1=et(G + 17.75, 6), h=0.28, dy=250),
    ]
