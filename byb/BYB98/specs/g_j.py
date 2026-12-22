S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVORS NBA GOAT .mp4'; KSRC = '/dev/shm/k/goat_f.mp4'; WORDS = S + '/tr/goat.json'
WIDE = (960, 520, 1060); T_MED = (990, 570, 820); T_CL = (990, 550, 640); L_MED = (430, 600, 820)
WORDFIX = {14.2: 'Dellavedova', 14.4: None}
# opens straight on the question. During the long think the obvious answers pop up one by one (LeBron, Jordan, Curry) -> he picks Delly -> oh no -> tension
TITLE = ['Trevor picked ^HIM as the', 'GOAT over *LeBron* 💀']
SEED = 981
GRADE = dict(c=1.0, s=1.0, warm=0.01, b=0)
SPD, PITCH = 1.0, 1.08
SWOOSH = True
MUSIC = ('The Legend of Zelda Ocarina of Time Title Theme 近藤浩治 [Koji Kondo].mp3', 0.0, -11)
SEGS = [
    dict(mirror=True, s0=2.24, s1=3.66, cams=[(0, L_MED, 0)]),
    dict(mirror=True, s0=4.38, s1=5.30, cams=[(0, T_CL, 0)]),
    dict(s0=5.66, s1=7.50, cams=[(0, L_MED, 0)]),
    dict(mirror=True, s0=7.50, s1=13.05, cams=[(0, T_MED, 0), (8.4, (990, 545, 580), 4.2)]),
    dict(s0=13.10, s1=14.90, cams=[(0, T_CL, 0)]),
    dict(s0=14.90, s1=16.40, cams=[(0, WIDE, 0)]),
    dict(mirror=True, s0=16.40, s1=18.70, cams=[(0, WIDE, 0), (17.05, T_MED, 0.3)]),
]
EXTRA_CAPS = []
def events(et):
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True),
        dict(k='flash', c='green', t=et(6.76, 2)),
        dict(k='pop', img='bg_lebron.jpg', boom=True, t0=et(8.30, 3), t1=et(9.60, 3), h=0.30, dx=-355, dy=-300),
        dict(k='pop', img='bg_jordan.jpg', boom=True, t0=et(9.85, 3), t1=et(11.15, 3), h=0.30, dx=-355, dy=-300),
        dict(k='pop', img='bg_curry.jpg', boom=True, t0=et(11.40, 3), t1=et(12.70, 3), h=0.30, dx=-355, dy=-300),
        dict(k='cflash', t=et(13.10, 4)),
        dict(k='flash', c='green', t=et(14.20, 4)),
        dict(k='pop', img='bg_delly.jpg', boom=True, t0=et(14.20, 4), t1=et(16.30, 5), h=0.32, dx=-355, dy=-290),
        dict(k='flash', c='red', t=et(15.28, 5)),
        dict(k='pop', img='../meme/shock.png', slide=True, t0=et(15.28, 5), t1=et(16.40, 5), h=0.28, dy=250),
    ]
