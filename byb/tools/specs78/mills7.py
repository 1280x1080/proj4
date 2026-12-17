S = '/tmp/claude-0/s/873993270388/scratchpad'
D = [(0, (960, 540, 1080), 0)]; WIDE = (960, 540, 1080)
SRC = S + '/res/byb_src/GRANT CRACKS JOKE ON MILLS.mp4'; KSRC = '/dev/shm/k/mills.mp4'; WORDS = S + '/tr/mills.json'
G_ST = (560, 430, 860); G_CL = (560, 380, 640); T_MED = (900, 560, 820); T_CL = (900, 540, 640); J_CL = (960, 330, 640)
WORDFIX = {3.52: 'Red', 4.46: 'Nashaun,'}
# hook = the punchline about the neck -> white rewind -> ripping cards, name by name -> "Davis Mills." -> "Ew!" -> the joke again + "You know it, Trevor" -> Trevor laughing "Oh, you guys"
TITLE = ["This QB's neck got", 'COOKED live 💀']
SEED = 287
GRADE = dict(c=1.13, s=1.18, warm=0.02, b=0)
SPD, PITCH = 1.0, 1.08
MUSIC = ('sinking tung.mp3', 0.0, -13)
SEGS = [
    dict(s0=8.85, s1=11.95, cams=[(0, G_ST, 0), (10.0, T_CL, 0)]),
    dict(s0=0.00, s1=2.80, cams=[(0, WIDE, 0)]),
    dict(mirror=True, s0=3.45, s1=5.45, cams=[(0, G_ST, 0), (4.5, (700, 600, 700), 0.5)]),
    dict(s0=5.80, s1=6.55, cams=[(0, G_CL, 0)]),
    dict(s0=7.10, s1=8.80, cams=[(0, J_CL, 0), (7.85, T_CL, 0)]),
    dict(mirror=True, s0=8.85, s1=11.95, cams=[(0, G_ST, 0), (10.1, T_MED, 0), (11.1, WIDE, 0.3)]),
    dict(s0=12.00, s1=15.75, cams=[(0, WIDE, 0), (13.4, T_CL, 0.4)]),
]
EXTRA_CAPS = []
def events(et):
    ev = [
        dict(k='flash', c='red', t=et(9.68, 0), d=0.25, a=0.55), dict(k='sfx', f='fahhh sfx.mp3', t=et(9.68, 0), db=-5),
        dict(k='white', t=et(0.0)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(0.0), db=-9),
        dict(k='typed', text='*ripping the pack*', t0=et(2.2), t1=et(5.4)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(2.2), db=-12, start=True, dur=0.8),
        dict(k='sfx', f='akward sfx.mp3', t=et(5.86), db=-9, start=True),
        dict(k='flash', c='red', t=et(7.22), d=0.22, a=0.5), dict(k='sfx', f='windows-error-sound_9PcNR0C.mp3', t=et(7.22), db=-9),
        dict(k='pop', img='skull.png', t0=et(9.95, 5), t1=et(11.0, 5), h=0.25, dy=250),
        dict(k='sfx', f='bell-miss.mp3', t=et(10.6, 5), db=-9),
        dict(k='label', t=et(11.2, 5), d=0.9, head=(0, 0)),
        dict(k='typed', text='*Trevor can NOT breathe*', t0=et(13.7), t1=et(15.7)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(13.7), db=-12, start=True, dur=0.8),
    ]
    return ev
