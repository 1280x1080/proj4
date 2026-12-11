exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# NEW footage (WCW 2026 ESPN show 40:48-41:33): fan Jeremy's 10,000$ shot. 3:4 window (layout C)
SRC = '/dev/shm/k/p1.mp4'; LAYOUT = 'C'
GRADE = dict(c=1.1, s=1.15, hue=1)
SPD, PITCH = 1.06, 1.12   # ANTI VIEWJAIL: speed up + pitch up
MUSIC = ('kai-cenat-suspense.mp3', 0.0, -3)
SEGS = [
    dict(s0=0.2, s1=3.6, cams=[(0, (900, 560, 1080), 0)]),
    dict(s0=20.4, s1=29.3, tin='whip', cams=[(0, (650, 540, 1080), 0), (21.6, (900, 540, 1080), 0.8), (23.8, (1300, 540, 1080), 0.9), (25.6, (1120, 540, 1080), 0.8), (27.6, (900, 540, 1080), 0.8)]),
    dict(s0=29.4, s1=32.6, tin='whip', cams=[(0, (740, 500, 760), 0), (30.4, (800, 560, 600), 0.9)]),
    dict(s0=30.8, s1=32.2, speed=0.5, tin='white', cams=[(0, (840, 640, 420), 0)]),
    dict(s0=33.5, s1=37.2, tin='whip', cams=[(0, (900, 540, 1080), 0), (35.0, (650, 540, 1080), 1.0)]),
]
def events(et):
    L = et(31.75, 2)
    return [
        dict(k='text', lines=[[('HE', 'black'), ('FLEXED', 'red'), ('BEFORE', 'black')], [('HIS', 'black'), ('10,000$', 'dlime'), ('SHOT', 'black')]], font='mont_xbi', size=78, y=120, shadow=False),
        CTA_C,
        dict(k='sfx', f='money sfx.mp3', t=0.05, db=-6),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(20.4), db=-8),
        dict(k='flash', c='green', t=et(22.4), a=0.4), dict(k='sfx', f='ding sfx.mp3', t=et(22.4), db=-6),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(29.4), db=-9),
        dict(k='circle', at=(860, 650), r=80, ry=0.8, t0=et(29.6), t1=et(30.8)), dict(k='sfx', f='pop_7e9Is8L.mp3', t=et(29.62), db=-8),
        dict(k='sfx', f='riser sfx.mp3', t=L - 1.2, db=-10, end=True),
        dict(k='flash', c='red', t=L, d=0.3, a=0.5), dict(k='sfx', f='shock sfx.mp3', t=L, db=-4),
        dict(k='punch', t=L, at=(900, 680), z=1.25, d=0.8),
        dict(k='replay', t0=et(30.8, 3), t1=et(32.2, 3)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(30.8, 3), db=-9),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(33.5), db=-8), dict(k='sfx', f='fahhh sfx.mp3', t=et(33.6), db=-5),
    ]
