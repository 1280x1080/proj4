S = '/tmp/claude-0/s/873993270388/scratchpad'
TWO0 = (690, 455, 900); T_MED = (990, 570, 820); T_CL = (990, 550, 640); WIDE = (960, 520, 1060)
L_MED = (430, 600, 820); L_CL = (440, 570, 640); R_MED = (1450, 595, 820); R_CL = (1470, 570, 640)
D = [(0, (960, 540, 1080), 0)]
SRC = S + '/res/byb_src/TREVOR TALKS ABOUT HIS AUTO .mp4'; KSRC = '/dev/shm/k/auto.mp4'; WORDS = S + '/tr/auto.json'
WORDFIX = {4.02: 'GOATED', 26.92: 'GOATED'}
# hook = the punchline ("His auto looks like an ant") -> white rewind -> goated pen -> no respect -> who? -> ant + Trevor laughing -> Peyton Manning told Trevor the same thing
TITLE = ["This QB's autograph got", 'ROASTED on camera 💀']
SEED = 271
GRADE = dict(c=1.15, s=1.22, warm=0.02, b=-1)
SPD, PITCH = 1.07, 1.12
MUSIC = ('MONTAGEM ALQUIMIA (SLOWED).mp3', 20.0, -13)
SEGS = [
    dict(s0=15.15, s1=16.48, cams=[(0, L_CL, 0)]),
    dict(s0=3.00, s1=4.75, cams=[(0, T_MED, 0)]),
    dict(mirror=True, s0=9.28, s1=11.95, cams=[(0, L_MED, 0)]),
    dict(s0=12.25, s1=14.40, cams=[(0, L_MED, 0), (13.9, T_CL, 0)]),
    dict(s0=14.46, s1=14.95, cams=[(0, T_CL, 0)]),
    dict(mirror=True, s0=15.15, s1=20.05, cams=[(0, L_MED, 0), (16.3, T_MED, 0), (17.6, WIDE, 0.35)]),
    dict(s0=22.38, s1=25.12, cams=[(0, WIDE, 0), (24.1, (990, 700, 600), 0.4)]),
    dict(s0=27.30, s1=29.45, cams=[(0, T_MED, 0)]),
    dict(mirror=True, s0=30.80, s1=32.05, cams=[(0, T_CL, 0)]),
    dict(s0=33.95, s1=40.20, cams=[(0, T_MED, 0), (37.7, T_CL, 0.4)]),
]
EXTRA_CAPS = []
def events(et):
    ev = [
        dict(k='flash', c='red', t=et(16.10, 0), d=0.25, a=0.6), dict(k='sfx', f='fahhh sfx.mp3', t=et(16.10, 0), db=-5),
        dict(k='white', t=et(3.0)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(3.0), db=-9),
        dict(k='flash', c='green', t=et(3.2), a=0.6), dict(k='sfx', f='ding sfx.mp3', t=et(3.2), db=-5),
        dict(k='label', t=et(3.2), d=1.2, head=(0, 0)),
        dict(k='sfx', f='akward sfx.mp3', t=et(12.30), db=-9, start=True),
        dict(k='flash', c='red', t=et(16.10, 5), d=0.22, a=0.5), dict(k='sfx', f='shock sfx.mp3', t=et(16.10, 5), db=-8),
        dict(k='pop', img='laugh.png', t0=et(16.4, 5), t1=et(17.6, 5), h=0.3, dy=250),
        dict(k='flash', c='green', t=et(24.30), a=0.5), dict(k='sfx', f='correct sfx.mp3', t=et(24.30), db=-7),
        dict(k='flash', c='green', t=et(31.60), a=0.6), dict(k='sfx', f='money sfx.mp3', t=et(31.60), db=-7),
        dict(k='typed', text='*casual Peyton Manning name drop*', t0=et(31.0), t1=et(32.05)),
        dict(k='typed', text='*is your signature GOATED?*', t0=et(38.4), t1=et(40.2)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(38.4), db=-12, start=True, dur=0.9),
    ]
    return ev
