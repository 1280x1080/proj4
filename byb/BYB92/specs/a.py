S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = S + '/res/byb_src/TREVOR TALKS ABOUT HIS AUTO .mp4'; KSRC = '/dev/shm/k/auto.mp4'; WORDS = S + '/tr/auto.json'
T_MED = (990, 570, 820); T_CL = (990, 550, 640); WIDE = (960, 520, 1060); L_MED = (430, 600, 820); L_CL = (440, 570, 640)
WORDFIX = {4.02: 'GOATED', 26.92: 'GOATED'}
# straight story: goated pen -> no respect -> "ever seen Anthony Richardson's?" -> "looks like an ant" -> payoff: Peyton Manning told him the same
TITLE = ['Trevor ^GOATED signature', 'vs this QB *ant* auto 💀']
SEED = 922
GRADE = dict(c=1.17, s=1.24, warm=-0.02, b=-1)
SPD, PITCH = 1.02, 1.13
SWOOSH = True
MUSIC = ('Say Goodbye - Lodoni.mp3', 0.0, -11)
SEGS = [
    dict(s0=3.00, s1=4.55, cams=[(0, L_MED, 0)]),
    dict(mirror=True, s0=6.00, s1=6.58, cams=[(0, T_CL, 0)]),
    dict(s0=10.36, s1=11.95, cams=[(0, L_MED, 0)]),
    dict(s0=12.25, s1=14.40, cams=[(0, L_CL, 0), (13.9, T_CL, 0)]),
    dict(s0=14.46, s1=14.98, cams=[(0, T_CL, 0)]),
    dict(mirror=True, s0=15.15, s1=20.35, cams=[(0, L_MED, 0), (16.3, T_MED, 0), (17.6, WIDE, 0.35)]),
    dict(s0=27.30, s1=29.80, cams=[(0, T_MED, 0)]),
    dict(mirror=True, s0=30.80, s1=32.45, cams=[(0, T_CL, 0), (31.5, (990, 545, 520), 0.8)]),
]
EXTRA_CAPS = []
def events(et):
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-5, start=True),
        dict(k='label', t=et(6.0, 1), d=0.55, head=(0, 0)),
        dict(k='sfx', f='akward sfx.mp3', t=et(12.30, 3), db=-9, start=True),
        dict(k='cflash', t=et(15.15, 5)),
        dict(k='flash', c='red', t=et(16.10, 5), d=0.22, a=0.5), dict(k='sfx', f='vine-boom.mp3', t=et(16.10, 5), db=-5),
        dict(k='pop', img='skull.png', slide=True, t0=et(16.3, 5), t1=et(17.5, 5), h=0.25, dy=250),
        dict(k='pop', img='laugh.png', slide=True, t0=et(18.5, 5), t1=et(20.3, 5), h=0.3, dy=250),
        dict(k='cflash', t=et(27.30, 6)),
        dict(k='typed', text='*casual Peyton Manning name drop*', t0=et(30.85, 7), t1=et(32.45, 7)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(30.85, 7), db=-12, start=True, dur=0.9),
        dict(k='flash', c='green', t=et(31.62, 7), a=0.55), dict(k='sfx', f='anime-wow-sound-effect.mp3', t=et(31.62, 7), db=-8),
    ]
