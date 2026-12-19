S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/GRANT GIVES TREVOR THE TIGER WOODS SLAB .mp4'; KSRC = '/dev/shm/k/tiger.mp4'; WORDS = S + '/tr/tiger.json'
WIDE = (960, 540, 1080); L_MED = (400, 600, 820); L_CL = (400, 570, 640); T_MED = (950, 570, 820); T_CL = (950, 550, 640); BOOK = (780, 700, 700); LT = (660, 580, 900)
WORDFIX = {10.00: '9.5', 10.08: None, 4.56: 'This', 5.48: 'exquisite.', 3.28: 'PC', 15.58: 'coffee', 15.68: 'coaster'}
# 4 years in the PC -> Tiger Woods game worn patch auto -> "use it as a coffee coaster" -> care package -> "That's for me?" -> payoff "because you're a golfer" + Trevor's face
TITLE = ['Trevor got a ^Tiger ^Woods', 'card as a *coaster* 💀']
SEED = 924
GRADE = dict(c=1.15, s=1.2, warm=0.0, b=-1)
SPD, PITCH = 1.08, 1.11
SWOOSH = True
MUSIC = ('The Legend of Zelda Ocarina of Time Title Theme 近藤浩治 [Koji Kondo].mp3', 0.0, -11)
SEGS = [
    dict(s0=2.62, s1=4.40, cams=[(0, L_MED, 0)]),
    dict(mirror=True, s0=4.50, s1=5.56, cams=[(0, BOOK, 0)]),
    dict(s0=6.55, s1=6.95, cams=[(0, T_CL, 0)]),
    dict(s0=8.05, s1=11.40, cams=[(0, BOOK, 0), (9.6, (780, 700, 560), 1.6)]),
    dict(mirror=True, s0=11.95, s1=14.00, cams=[(0, L_MED, 0)]),
    dict(s0=15.50, s1=17.50, cams=[(0, L_MED, 0), (16.4, T_CL, 0)]),
    dict(s0=24.08, s1=27.32, cams=[(0, LT, 0), (26.0, T_CL, 0), (26.8, L_MED, 0)]),
    dict(mirror=True, s0=27.80, s1=29.30, cams=[(0, L_MED, 0), (28.85, T_CL, 0)]),
    dict(s0=29.30, s1=31.50, cams=[(0, T_MED, 0)]),
]
EXTRA_CAPS = []
def events(et):
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, db=-7, start=True),
        dict(k='cflash', t=et(4.50, 1)),
        dict(k='flash', c='green', t=et(6.62, 2), a=0.6), dict(k='sfx', f='ding sfx.mp3', t=et(6.62, 2), db=-6),
        dict(k='label', t=et(6.62, 2), d=0.4, head=(0, 0)),
        dict(k='typed', text='*coffee coaster*', t0=et(15.55, 5), t1=et(17.50, 5)),
        dict(k='sfx', f='bell-miss.mp3', t=et(15.62, 5), db=-9),
        dict(k='pop', img='skull.png', slide=True, t0=et(16.0, 5), t1=et(17.4, 5), h=0.25, dy=250),
        dict(k='cflash', t=et(24.08, 6)),
        dict(k='sfx', f='ceeday-huh-sound-effect (1).mp3', t=et(26.40, 6), db=-8),
        dict(k='flash', c='green', t=et(28.20, 7), a=0.55), dict(k='sfx', f='vine-boom.mp3', t=et(28.20, 7), db=-6),
        dict(k='pop', img='rizz.png', slide=True, t0=et(28.4, 7), t1=et(29.3, 7), h=0.3, dy=250),
    ]
