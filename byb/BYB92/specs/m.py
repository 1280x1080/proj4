S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/GRANT CRACKS JOKE ON MILLS.mp4'; KSRC = '/dev/shm/k/mills.mp4'; WORDS = S + '/tr/mills.json'
WIDE = (960, 540, 1080); G_ST = (560, 430, 860); G_CL = (560, 380, 640); T_MED = (900, 560, 820); T_CL = (900, 540, 640); J_CL = (960, 330, 640)
WORDFIX = {3.52: 'Red', 4.46: 'Nashaun,'}
# hook = Trevor losing it -> camera flash rewind -> rip names -> Davis Mills -> "Ew!" (awkward beat kept) -> the neck joke -> Trevor laughing (payoff)
TITLE = ['Grant ^roasted this', "QB's NECK 💀"]
SEED = 921
GRADE = dict(c=1.12, s=1.16, warm=0.03, b=0)
SPD, PITCH = 1.0, 1.10
SWOOSH = True
MUSIC = ('wtf u tryna say (official video).mp3', 0.0, -11)
SEGS = [
    dict(s0=13.95, s1=15.40, cams=[(0, T_CL, 0)]),
    dict(mirror=True, s0=0.00, s1=1.40, cams=[(0, WIDE, 0)]),
    dict(s0=2.18, s1=2.80, cams=[(0, G_ST, 0)]),
    dict(s0=3.45, s1=5.45, cams=[(0, G_ST, 0), (4.5, (700, 600, 700), 0.5)]),
    dict(mirror=True, s0=5.80, s1=8.85, cams=[(0, G_CL, 0), (7.10, J_CL, 0), (7.85, T_CL, 0)]),
    dict(s0=8.85, s1=11.95, cams=[(0, G_ST, 0), (10.1, T_MED, 0), (11.1, WIDE, 0.3)]),
    dict(mirror=True, s0=12.00, s1=16.00, cams=[(0, WIDE, 0), (13.4, T_CL, 0.4)]),
]
EXTRA_CAPS = []
def events(et):
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, db=-6, start=True),
        dict(k='typed', text='*Trevor can NOT breathe*', t0=0.15, t1=et(15.40, 0)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=0.15, db=-12, start=True, dur=0.8),
        dict(k='cflash', t=et(0.00, 1)),
        dict(k='typed', text='*ripping the pack*', t0=et(3.45, 3), t1=et(5.45, 3)),
        dict(k='cflash', t=et(5.80, 4)),
        dict(k='sfx', f='ceeday-huh-sound-effect (1).mp3', t=et(7.40, 4), db=-7),
        dict(k='flash', c='red', t=et(9.92, 5), d=0.25, a=0.55), dict(k='sfx', f='fahhh sfx.mp3', t=et(9.92, 5), db=-5),
        dict(k='pop', img='skull.png', slide=True, t0=et(10.2, 5), t1=et(11.3, 5), h=0.25, dy=250),
        dict(k='label', t=et(11.2, 5), d=0.9, head=(0, 0)),
        dict(k='pop', img='laugh.png', slide=True, t0=et(14.2, 6), t1=et(15.5, 6), h=0.3, dy=250),
        dict(k='sfx', f='anime-wow-sound-effect.mp3', t=et(14.3, 6), db=-10),
    ]
