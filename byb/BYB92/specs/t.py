S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/10.20 GRANT GIFTS TREVOR TICKET.mp4'; KSRC = '/dev/shm/k/ticket.mp4'; WORDS = S + '/tr/ticket.json'
T_MED = (990, 570, 820); T_CL = (990, 550, 640); WIDE = (960, 520, 1060); L_MED = (430, 600, 820); L_CL = (440, 570, 640)
WORDFIX = {28.72: 'in', 24.56: 'championship'}
# gift setup -> "gifting you with you" -> camera flash reveal: signed national championship ticket -> "So what is this for me?" -> payoff: Trevor calls it weird
TITLE = ['Bro gave Trevor a gift', 'of *HIMSELF* 💀']
SEED = 923
GRADE = dict(c=1.10, s=1.14, warm=0.06, b=1)
SPD, PITCH = 1.08, 1.10
SWOOSH = True
MUSIC = ('Ts Pmo.mp3', 0.0, -11)
SEGS = [
    dict(s0=9.80, s1=11.85, cams=[(0, L_MED, 0)]),
    dict(mirror=True, s0=13.90, s1=16.60, cams=[(0, L_MED, 0), (14.6, T_MED, 0)]),
    dict(s0=21.55, s1=23.05, cams=[(0, L_MED, 0)]),
    dict(s0=23.40, s1=28.75, cams=[(0, (700, 640, 700), 0), (26.0, T_CL, 0.4)]),
    dict(mirror=True, s0=30.40, s1=32.72, cams=[(0, T_MED, 0), (32.25, WIDE, 0.3)]),
    dict(s0=37.85, s1=42.30, cams=[(0, T_MED, 0), (40.0, T_CL, 0.5)]),
]
EXTRA_CAPS = []
def events(et):
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-5, start=True),
        dict(k='sfx', f='ceeday-huh-sound-effect (1).mp3', t=et(16.10, 1), db=-7),
        dict(k='pop', img='think.png', slide=True, t0=et(15.0, 1), t1=et(16.5, 1), h=0.28, dy=250),
        dict(k='cflash', t=et(21.55, 2)),
        dict(k='flash', c='green', t=et(25.66, 3), a=0.55), dict(k='sfx', f='anime-wow-sound-effect.mp3', t=et(25.66, 3), db=-8),
        dict(k='label', t=et(26.2, 3), d=1.1, head=(0, 0)),
        dict(k='cflash', t=et(30.40, 4)),
        dict(k='sfx', f='akward sfx.mp3', t=et(37.85, 5), db=-8, start=True),
        dict(k='flash', c='red', t=et(41.85, 5), d=0.25, a=0.5), dict(k='sfx', f='vine-boom.mp3', t=et(41.85, 5), db=-5),
        dict(k='pop', img='skull.png', slide=True, t0=et(41.9, 5), t1=et(42.3, 5) + 0.01, h=0.25, dy=250),
    ]
