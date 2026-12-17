S = '/tmp/claude-0/s/873993270388/scratchpad'
D = [(0, (960, 540, 1080), 0)]; WIDE = (960, 540, 1080)
SRC = S + '/res/byb_src/10.23 GRANT TELLS TREVOR ABOUT BACKYARD PACKS.mp4'; KSRC = '/dev/shm/k/packs.mp4'; WORDS = S + '/tr/packs.json'
L_MED = (380, 600, 820); L_CL = (380, 570, 640); T_MED = (920, 570, 820); T_CL = (920, 550, 640); LT = (640, 580, 900)
WORDFIX = {4.54: 'BackyardPacks.com', 5.22: None, 16.22: 'T-Law', 16.24: None, 18.42: 'T-Law', 18.66: None}
# hook = "every pack you open would be a Trevor Lawrence. Would be you." -> white rewind -> what Backyard Packs is -> T-Law packs -> repeat the line -> Trevor: "Like every card?"
TITLE = ['Imagine opening a pack and', 'pulling YOURSELF 💀']
SEED = 283
GRADE = dict(c=1.15, s=1.24, warm=0.0, b=-1)
SPD, PITCH = 1.06, 1.11
MUSIC = ('FUNK ABNORMAL (Slowed) - DJ V12.mp3', 0.0, -13)
SEGS = [
    dict(s0=19.24, s1=22.20, cams=[(0, L_MED, 0), (21.5, T_CL, 0)]),
    dict(mirror=True, s0=2.58, s1=5.75, cams=[(0, LT, 0)]),
    dict(s0=5.75, s1=9.50, cams=[(0, L_MED, 0), (8.3, T_MED, 0.3)]),
    dict(s0=11.58, s1=11.92, cams=[(0, T_CL, 0)]),
    dict(mirror=True, s0=15.52, s1=19.20, cams=[(0, L_MED, 0), (17.3, (380, 590, 700), 0.4)]),
    dict(s0=19.24, s1=22.20, cams=[(0, (650, 570, 760), 0), (21.5, T_CL, 0)]),
    dict(mirror=True, s0=22.66, s1=23.10, cams=[(0, T_MED, 0)]),
    dict(s0=23.22, s1=25.20, cams=[(0, T_CL, 0), (24.1, WIDE, 0.3)]),
]
EXTRA_CAPS = []
def events(et):
    ev = [
        dict(k='flash', c='red', t=et(20.80, 0), d=0.25, a=0.55), dict(k='sfx', f='ceeday-huh-sound-effect (1).mp3', t=et(20.80, 0), db=-7),
        dict(k='white', t=et(2.58)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(2.58), db=-9),
        dict(k='flash', c='green', t=et(4.6), a=0.55), dict(k='sfx', f='ding sfx.mp3', t=et(4.6), db=-6),
        dict(k='typed', text='*no wax box needed*', t0=et(8.5), t1=et(9.45)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(8.5), db=-12, start=True, dur=0.8),
        dict(k='label', t=et(23.30), d=0.9, head=(0, 0)),
        dict(k='flash', c='green', t=et(18.45), a=0.55), dict(k='sfx', f='correct sfx.mp3', t=et(18.45), db=-7),
        dict(k='flash', c='red', t=et(20.80, 5), d=0.25, a=0.6), dict(k='sfx', f='shock sfx.mp3', t=et(20.80, 5), db=-6),
        dict(k='pop', img='think.png', t0=et(21.9, 5), t1=et(22.2, 5) + 0.6, h=0.28, dy=250),
        dict(k='sfx', f='akward sfx.mp3', t=et(23.26), db=-9, start=True),
        dict(k='pop', img='laugh.png', t0=et(24.2), t1=et(25.2), h=0.3, dy=250),
        dict(k='typed', text='*every pack is a T-Law pack*', t0=et(24.2), t1=et(25.2)),
    ]
    return ev
