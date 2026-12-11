exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# NEW footage (WCW 2026 ESPN 11:56-12:10): Mr. T's throw sails past the target toward the camera. 3:4 (layout C)
SRC = '/dev/shm/k/s4.mp4'; LAYOUT = 'C'
GRADE = dict(c=1.1, s=1.15, hue=1)
SPD, PITCH = 1.06, 1.12
MUSIC = ('Fairy Spring - The Legend of Zelda The Wind Waker OST.mp3', 0.0, -5)
W = (1020, 560, 1040)
SEGS = [
    dict(s0=0.0, s1=3.45, cams=[(0, W, 0)]),
    dict(s0=2.6, s1=3.4, speed=0.5, tin='white', cams=[(0, (1060, 760, 560), 0)]),
    dict(s0=3.45, s1=13.9, tin='whip', cams=[(0, W, 0), (4.25, (1330, 520, 960), 0)]),
]
def events(et):
    return [
        dict(k='text', lines=[[('HIS', 'black'), ('DART', 'black'), ('FLEW', 'black')], [('RIGHT', 'black'), ('PAST', 'red'), ('IT', 'black')]], font='mont_xbi', size=80, y=120, shadow=False),
        CTA_C,
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=0.05, db=-8),
        dict(k='sfx', f='riser sfx.mp3', t=et(3.2) - 1.0, db=-10, end=True),
        dict(k='flash', c='red', t=et(3.2), d=0.25, a=0.5), dict(k='sfx', f='shock sfx.mp3', t=et(3.2), db=-5),
        dict(k='replay', t0=et(2.6, 1), t1=et(3.4, 1)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(2.6, 1), db=-9),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(3.45, 2), db=-8),
        dict(k='sfx', f='fahhh sfx.mp3', t=et(7.1, 2), db=-5),
    ]
