exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# reel1: the throw (0.3-6.2) -> slow-mo land -> score call (12.3-15.0) -> crowd from behind (22.4-25.5). Font: Montserrat ExtraBold Italic
SRC = '/dev/shm/k/reel1.mp4'; LAYOUT = 'B'
GRADE = dict(c=1.06, s=1.17, hue=-1)
SPD, PITCH = 1.06, 1.12   # ANTI VIEWJAIL: speed up + pitch up
MUSIC = ('MONTAGEM ALQUIMIA (SLOWED).mp3', 70.0, -3)
BD = (540, 900, 810)
SEGS = [
    dict(s0=0.3, s1=6.2, cams=[(0, BD, 0), (2.2, (530, 930, 720), 2.4)]),
    dict(s0=4.3, s1=5.4, speed=0.5, tin='white', cams=[(0, (500, 1080, 600), 0)]),
    dict(s0=12.3, s1=15.0, tin='whip', cams=[(0, (540, 1000, 810), 0)]),
    dict(s0=22.4, s1=25.5, tin='whip', cams=[(0, (560, 980, 810), 0)]),
]
def events(et):
    L = et(4.867, 0); R = et(4.55, 0)
    return [
        dict(k='text', lines=[[('COULD', 'blue'), ('YOU', 'blue'), ('HIT', 'blue')], [('THIS', 'blue'), ('SHOT?', 'green')]], font='mont_xbi', size=84, stroke=2, sf=(10, 30, 60), y=330),
        CTA_B,
        dict(k='sfx', f='pop_7e9Is8L.mp3', t=0.1, db=-8),
        dict(k='circle', at=(490, 570), r=80, ry=1.15, t0=0.6, t1=2.3),
        dict(k='sfx', f='riser sfx.mp3', t=R - 1.2, db=-10, end=True),
        dict(k='flash', c='green', t=L, a=0.55), dict(k='sfx', f='gunshot-finalshot.mp3', t=L, db=-3),
        dict(k='punch', t=L, at=(500, 1120), z=1.3, d=1.1),
        dict(k='replay', t0=et(4.3, 1), t1=et(5.4, 1)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(4.3, 1), db=-9),
        dict(k='flash', c='green', t=et(4.867, 1), a=0.45), dict(k='sfx', f='correct sfx.mp3', t=et(4.867, 1), db=-6),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(12.3), db=-8), dict(k='sfx', f='ding sfx.mp3', t=et(12.45), db=-5),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(22.4), db=-9),
    ]
