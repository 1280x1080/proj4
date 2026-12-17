S = '/tmp/claude-0/s/873993270388/scratchpad'
D = [(0, (960, 540, 1080), 0)]; WIDE = (960, 540, 1080)
SRC = S + '/res/byb_src/10.23 TRAVELING TEVORS VS ROGERS REALM.mp4'; KSRC = '/dev/shm/k/rogers.mp4'; WORDS = S + '/tr/rogers.json'
L_MED = (420, 600, 820); T_MED = (930, 570, 820); T_CL = (930, 550, 640); R_MED = (1450, 600, 820); ST = (480, 420, 900); LT = (680, 560, 900)
WORDFIX = {7.06: 'That', 7.76: 'Steelers'}
# hook = guy jumping up to box -> white rewind -> crowd story -> "Rogers realm of Traveling Trevor" -> "we should box him" -> "We need to make that happen"
TITLE = ['Traveling Trevor wants to', 'BOX this guy 💀']
SEED = 289
GRADE = dict(c=1.16, s=1.22, warm=0.03, b=-1)
SPD, PITCH = 1.07, 1.12
MUSIC = ('Ts Pmo.mp3', 0.0, -13)
SEGS = [
    dict(s0=15.48, s1=17.30, cams=[(0, ST, 0)]),
    dict(mirror=True, s0=0.00, s1=3.82, cams=[(0, LT, 0), (2.3, T_MED, 0.3)]),
    dict(s0=3.80, s1=4.98, cams=[(0, T_CL, 0)]),
    dict(s0=9.95, s1=12.75, cams=[(0, R_MED, 0), (11.2, WIDE, 0.3)]),
    dict(mirror=True, s0=12.75, s1=14.15, cams=[(0, T_CL, 0)]),
    dict(s0=14.22, s1=17.30, cams=[(0, R_MED, 0), (15.4, ST, 0)]),
    dict(mirror=True, s0=17.24, s1=20.60, cams=[(0, WIDE, 0), (19.4, ST, 0.4)]),
]
EXTRA_CAPS = []
def events(et):
    ev = [
        dict(k='sfx', f='minecraft_hit_soundmp3converter.mp3', t=0.3, db=-8),
        dict(k='flash', c='red', t=0.3, d=0.22, a=0.5),
        dict(k='white', t=et(0.0)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(0.0), db=-9),
        dict(k='label', t=et(4.2), d=0.9, head=(0, 0)),
        dict(k='flash', c='green', t=et(11.30), a=0.55), dict(k='sfx', f='ding sfx.mp3', t=et(11.30), db=-6),
        dict(k='sfx', f='akward sfx.mp3', t=et(12.80), db=-9, start=True),
        dict(k='pop', img='laugh.png', t0=et(13.1), t1=et(14.1), h=0.3, dy=250),
        dict(k='flash', c='red', t=et(14.72, 5), d=0.25, a=0.6), dict(k='sfx', f='gunshot-finalshot.mp3', t=et(14.72, 5), db=-10),
        dict(k='typed', text='*Traveling Trevor vs Rogers Realm*', t0=et(17.3, 6), t1=et(20.55, 6)),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(17.3, 6), db=-12, start=True, dur=1.0),
        dict(k='flash', c='green', t=et(20.10), a=0.5), dict(k='sfx', f='correct sfx.mp3', t=et(20.10), db=-7),
    ]
    return ev
