S = '/tmp/claude-0/s/873993270388/scratchpad'
TWO0 = (690, 455, 900); T_MED = (990, 570, 820); T_CL = (990, 550, 640); WIDE = (960, 520, 1060)
L_MED = (430, 600, 820); L_CL = (440, 570, 640); R_MED = (1450, 595, 820); R_CL = (1470, 570, 640)
D = [(0, (960, 540, 1080), 0)]
SRC = S + '/res/byb_src/10.20 GRANT GIFTS TREVOR TICKET.mp4'; KSRC = '/dev/shm/k/ticket.mp4'; WORDS = S + '/tr/ticket.json'
WORDFIX = {76.22: '2,000$', 76.40: None, 28.72: 'in', 24.56: 'championship', 68.70: 'game'}
# straight start: "I brought you a gift" -> "I'm gifting you with you" (laugh) -> signed national championship ticket -> "what is this for me?" -> value -> "Wow, that's nice"
TITLE = ['Bro gifted Trevor a gift', 'of HIMSELF 💀']
SEED = 273
GRADE = dict(c=1.12, s=1.18, warm=0.05, b=0)
SPD, PITCH = 1.07, 1.12
MUSIC = ('One Piece OST - Mother Sea (First Part) [Extended Version] [o231fOo8cNg] start from 0.50.mp3', 50.0, -12)
SEGS = [
    dict(s0=9.80, s1=11.55, cams=[(0, L_MED, 0)]),
    dict(mirror=True, s0=13.90, s1=17.30, cams=[(0, L_MED, 0), (14.6, T_MED, 0), (15.9, WIDE, 0.35)]),
    dict(s0=21.55, s1=29.15, cams=[(0, L_MED, 0), (23.4, (700, 640, 700), 0.4), (26.0, T_CL, 0.4)]),
    dict(s0=29.40, s1=29.95, cams=[(0, T_CL, 0)]),
    dict(mirror=True, s0=30.40, s1=33.15, cams=[(0, T_MED, 0), (32.25, WIDE, 0.3)]),
    dict(s0=73.65, s1=80.62, cams=[(0, L_MED, 0), (76.1, (990, 560, 820), 0.35)]),
    dict(mirror=True, s0=80.62, s1=82.00, cams=[(0, T_CL, 0)]),
]
EXTRA_CAPS = []
def events(et):
    ev = [
        dict(k='typed', text='*getting a gift*', t0=0.1, t1=et(11.5)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=0.1, db=-12, start=True, dur=0.8),
        dict(k='flash', c='red', t=et(16.06), d=0.25, a=0.55), dict(k='sfx', f='ceeday-huh-sound-effect (1).mp3', t=et(16.06), db=-7),
        dict(k='pop', img='laugh.png', t0=et(16.2), t1=et(17.3), h=0.3, dy=250),
        dict(k='white', t=et(21.55)),
        dict(k='flash', c='green', t=et(25.66), a=0.55), dict(k='sfx', f='ding sfx.mp3', t=et(25.66), db=-6),
        dict(k='flash', c='green', t=et(29.48), a=0.6), dict(k='sfx', f='correct sfx.mp3', t=et(29.48), db=-7),
        dict(k='label', t=et(29.48), d=1.1, head=(0, 0)),
        dict(k='sfx', f='akward sfx.mp3', t=et(30.45), db=-9, start=True),
        dict(k='white', t=et(73.65)),
        dict(k='flash', c='green', t=et(76.30), a=0.6), dict(k='sfx', f='money sfx.mp3', t=et(76.30), db=-5),
        dict(k='flash', c='green', t=et(80.42), a=0.5), dict(k='sfx', f='apple-pay-sound-effect-original.mp3', t=et(80.42), db=-8),
        dict(k='typed', text='*Did you know this?*', t0=et(80.7), t1=et(82.0)),
    ]
    return ev
