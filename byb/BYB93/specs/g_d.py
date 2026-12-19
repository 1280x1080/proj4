S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVORS NBA GOAT .mp4'; KSRC = '/dev/shm/k/goat_f.mp4'; WORDS = S + '/tr/goat.json'
WIDE = (960, 520, 1060); T_MED = (990, 570, 820); T_CL = (990, 550, 640); L_MED = (430, 600, 820)
WORDFIX = {14.2: 'Dellavedova', 14.4: None}
# hook = Trevor's thinking face -> camera flash -> the question -> greatest of all time -> think -> Delly (payoff) -> laugh + tension
TITLE = ['Trevor needed a ^MINUTE for', 'this NBA question 💀']
SEED = 932
GRADE = dict(c=1.02, s=0.98, warm=-0.01, b=0)
SPD, PITCH = 1.02, 1.12
SWOOSH = True
MUSIC = ('Say Goodbye - Lodoni.mp3', 0.0, -11)
SEGS = [
    dict(mirror=True, s0=9.00, s1=10.60, cams=[(0, T_CL, 0)]),
    dict(s0=2.24, s1=3.66, cams=[(0, L_MED, 0), (2.9, T_MED, 0)]),
    dict(s0=4.38, s1=5.30, cams=[(0, T_MED, 0)]),
    dict(mirror=True, s0=5.66, s1=7.50, cams=[(0, L_MED, 0)]),
    dict(s0=7.80, s1=12.40, cams=[(0, T_MED, 0), (8.6, (990, 545, 600), 3.4)]),
    dict(mirror=True, s0=13.10, s1=15.70, cams=[(0, T_CL, 0)]),
    dict(s0=15.70, s1=18.70, cams=[(0, WIDE, 0), (17.05, T_MED, 0.3)]),
]
EXTRA_CAPS = []
def events(et):
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-6, start=True),
        dict(k='typed', text='*one simple question*', t0=0.2, t1=et(10.60, 0)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=0.2, db=-12, start=True, dur=0.8),
        dict(k='cflash', t=et(2.24, 1)),
        dict(k='label', t=et(3.0, 1), d=0.6, head=(0, 0)),
        dict(k='sfx', f='loading-meme.mp3', t=et(8.4, 4), db=-10, start=True),
        dict(k='pop', img='think.png', slide=True, t0=et(9.2, 4), t1=et(11.6, 4), h=0.28, dy=250),
        dict(k='cflash', t=et(13.10, 5)),
        dict(k='flash', c='green', t=et(14.20, 5)),
        dict(k='pop', img='bg_delly.jpg', boom=True, t0=et(14.20, 5), t1=et(14.20, 5) + 1.3, h=0.44, dy=-275),
        dict(k='pop', img='laugh.png', slide=True, t0=et(15.9, 6), t1=et(17.0, 6), h=0.3, dy=250),
        dict(k='flash', c='red', t=et(17.74, 6)),
    ]
