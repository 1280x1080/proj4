S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVORS NBA GOAT .mp4'; KSRC = '/dev/shm/k/goat_f.mp4'; WORDS = S + '/tr/goat.json'
WIDE = (960, 520, 1060); T_MED = (990, 570, 820); T_CL = (990, 550, 640); L_MED = (430, 600, 820)
WORDFIX = {14.2: 'Dellavedova', 14.4: None}
# hook = Trevor repeating "NBA goat?" confused -> camera flash rewind -> setup -> question -> greatest of all time -> long think -> Delly -> oh no -> tension
TITLE = ['Nobody expected THIS', '^NBA ^GOAT from Trevor 💀']
SEED = 951
GRADE = dict(c=1.0, s=1.0, warm=0.01, b=0)
SPD, PITCH = 1.03, 1.08
SWOOSH = True
MUSIC = ('One Piece OST - Mother Sea (First Part) [Extended Version] [o231fOo8cNg] start from 0.50.mp3', 0.0, -11)
SEGS = [
    dict(s0=4.38, s1=5.30, cams=[(0, T_CL, 0)]),
    dict(mirror=True, s0=0.00, s1=1.80, cams=[(0, L_MED, 0)]),
    dict(s0=2.24, s1=3.66, cams=[(0, T_MED, 0)]),
    dict(mirror=True, s0=5.66, s1=7.50, cams=[(0, L_MED, 0)]),
    dict(s0=7.80, s1=12.40, cams=[(0, T_MED, 0), (8.4, (990, 545, 560), 3.8)]),
    dict(s0=13.10, s1=14.90, cams=[(0, T_CL, 0)]),
    dict(mirror=True, s0=14.90, s1=16.40, cams=[(0, WIDE, 0)]),
    dict(s0=16.40, s1=18.70, cams=[(0, WIDE, 0), (17.05, T_MED, 0.3)]),
]
EXTRA_CAPS = []
def events(et):
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, db=-8, start=True),
        dict(k='pop', img='think.png', slide=True, t0=et(4.45, 0), t1=et(5.30, 0), h=0.26, dy=250),
        dict(k='cflash', t=et(0.00, 1)),
        dict(k='label', t=et(2.40, 2), d=1.1, head=(0, 0)),
        dict(k='sfx', f='loading-meme.mp3', t=et(8.3, 4), db=-10, start=True),
        dict(k='typed', text='*thinking*', t0=et(8.3, 4), t1=et(12.35, 4)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(8.3, 4), db=-12, start=True, dur=0.6),
        dict(k='cflash', t=et(13.10, 5)),
        dict(k='flash', c='green', t=et(14.20, 5)),
        dict(k='pop', img='bg_delly.jpg', boom=True, t0=et(14.20, 5), t1=et(14.90, 5), h=0.44, dy=-275),
        dict(k='flash', c='red', t=et(15.00, 6)),
        dict(k='pop', img='skull.png', slide=True, t0=et(15.00, 6), t1=et(16.40, 6), h=0.26, dy=250),
    ]
