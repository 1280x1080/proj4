exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# NEW footage (WCW 2026 ESPN show 28:36-29:17): fan challenge, "if I make this shot she wins 10,000" -> throw lands on the target 34.8 but no win -> reaction
SRC = '/dev/shm/k/n4.mp4'; LAYOUT = 'B'
GRADE = dict(c=1.1, s=1.15, hue=1)
SPD, PITCH = 1.06, 1.12   # ANTI VIEWJAIL: speed up + pitch up
MUSIC = ('kai-cenat-suspense.mp3', 0.0, -3)
W0 = (960, 470, 600)
SEGS = [
    dict(s0=9.2, s1=14.3, cams=[(0, (980, 560, 900), 0), (11.8, (980, 500, 700), 1.8)]),
    dict(s0=32.6, s1=36.2, tin='whip', cams=[(0, W0, 0), (33.6, (960, 530, 470), 0.8)]),
    dict(s0=34.3, s1=35.4, speed=0.5, tin='white', cams=[(0, (960, 620, 330), 0)]),
    dict(s0=37.6, s1=40.0, tin='whip', cams=[(0, (1000, 540, 960), 0)]),
]
def events(et):
    L = et(34.8, 1)
    return [
        dict(k='text', lines=[[('HE', 'black'), ('THREW', 'black'), ('FOR', 'black'), ('HER', 'red')], [('10,000$', 'dlime'), ('SHOT', 'black')]], font='mont_xbi', size=80, y=300, shadow=False),
        CTA_B,
        dict(k='sfx', f='money sfx.mp3', t=0.05, db=-6),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(32.6), db=-8),
        dict(k='circle', at=(960, 670), r=80, ry=0.7, t0=et(32.8), t1=et(34.2)), dict(k='sfx', f='pop_7e9Is8L.mp3', t=et(32.82), db=-8),
        dict(k='sfx', f='riser sfx.mp3', t=L - 1.2, db=-10, end=True),
        dict(k='flash', c='green', t=L, a=0.5), dict(k='sfx', f='gunshot-finalshot.mp3', t=L, db=-3),
        dict(k='punch', t=L, at=(960, 650), z=1.25, d=1.1),
        dict(k='replay', t0=et(34.3, 2), t1=et(35.4, 2)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(34.3, 2), db=-9),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(37.6), db=-9),
        dict(k='flash', c='red', t=et(37.7), d=0.25, a=0.5), dict(k='sfx', f='fahhh sfx.mp3', t=et(37.7), db=-5),
    ]
