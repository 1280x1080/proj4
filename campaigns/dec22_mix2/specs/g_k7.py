S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVORS NBA GOAT .mp4'; KSRC = '/dev/shm/k/goat_f.mp4'; WORDS = S + '/tr/goat.json'
WIDE = (960, 520, 1060); T_MED = (990, 570, 820); T_CL = (990, 550, 640); L_MED = (430, 600, 820)
WORDFIX = {14.2: 'Dellavedova', 14.4: None}
# hook = "oh no" + "I can feel the tension" -> camera flash rewind -> question -> long think -> Delly -> oh no
TITLE = ['This ^NBA ^GOAT answer', 'should be *ILLEGAL* 💀']
SEED = 991
GRADE = dict(c=1.0, s=1.0, warm=0.01, b=0)
SPD, PITCH = 1.0, 1.08
SWOOSH = True
MUSIC = ('wtf u tryna say (official video).mp3', 0.0, -11)
SEGS = [
    dict(mirror=True, s0=14.90, s1=16.40, cams=[(0, WIDE, 0)]),
    dict(mirror=True, s0=16.40, s1=18.70, cams=[(0, WIDE, 0), (17.05, T_CL, 0.3)]),
    dict(s0=2.24, s1=3.66, cams=[(0, L_MED, 0)]),
    dict(s0=4.38, s1=5.30, cams=[(0, T_CL, 0)]),
    dict(mirror=True, s0=5.66, s1=7.50, cams=[(0, L_MED, 0)]),
    dict(s0=7.80, s1=12.60, cams=[(0, T_MED, 0), (8.6, (990, 545, 580), 3.6)]),
    dict(mirror=True, s0=13.10, s1=14.90, cams=[(0, T_CL, 0)]),
    dict(s0=14.90, s1=16.40, cams=[(0, WIDE, 0)]),
]
EXTRA_CAPS = []
def events(et):
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True),
        dict(k='flash', c='red', t=et(17.90, 1)),
        dict(k='cflash', t=et(2.24, 2)),
        dict(k='flash', c='green', t=et(6.76, 4)),
        dict(k='pop', img='think.png', slide=True, t0=et(9.20, 5), t1=et(12.40, 5), h=0.28, dy=250),
        dict(k='cflash', t=et(13.10, 6)),
        dict(k='flash', c='green', t=et(14.20, 6)),
        dict(k='pop', img='bg_delly.jpg', boom=True, t0=et(14.20, 6), t1=et(16.30, 7), h=0.32, dx=-355, dy=-290),
        dict(k='flash', c='red', t=et(15.28, 7)),
        dict(k='pop', img='../meme/cooked.png', slide=True, t0=et(15.28, 7), t1=et(16.38, 7), h=0.28, dy=250),
    ]
