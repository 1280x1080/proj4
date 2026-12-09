exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# reel2: red throw (0-4.4) -> blue throw (4.4-9.13), RED / BLUE tags, slow-mo of the blue land -> ref check (20.17-23.9). Font: Anton
SRC = '/dev/shm/k/reel2.mp4'; LAYOUT = 'B'
GRADE = dict(c=1.07, s=1.16, hue=-2)
SPD, PITCH = 1.06, 1.12   # ANTI VIEWJAIL: speed up + pitch up
MUSIC = ('FUNK ABNORMAL (Slowed) - DJ V12.mp3', 60.0, -3)
BD = (540, 900, 810)
SEGS = [
    dict(s0=0.0, s1=4.4, cams=[(0, BD, 0), (1.0, (560, 930, 740), 1.6)]),
    dict(s0=4.4, s1=9.13, tin='whip', cams=[(0, BD, 0), (4.6, (520, 940, 740), 0.9)]),
    dict(s0=5.1, s1=6.1, speed=0.5, tin='white', cams=[(0, (480, 1100, 620), 0)]),
    dict(s0=20.17, s1=23.9, tin='whip', cams=[(0, (540, 1000, 810), 0), (21.0, (520, 1060, 700), 2.0)]),
]
def events(et):
    L1 = et(2.967, 0); L2 = et(5.533, 1)
    return [
        dict(k='text', lines=[[('RED', 'red'), ('OR', 'black'), ('BLUE?', 'blue')], [('WHO', 'black'), ('DID', 'black'), ('IT', 'black'), ('BETTER', 'black')]], font='anton', size=104, y=300, shadow=False),
        CTA_B,
        dict(k='sfx', f='ding sfx.mp3', t=0.05, db=-5),
        dict(k='flash', c='green', t=L1, a=0.5), dict(k='sfx', f='gunshot-finalshot.mp3', t=L1, db=-4),
        dict(k='circle', at=(400, 1130), r=85, ry=1.4, t0=L1 + 0.05, t1=L1 + 1.0),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(4.4, 1), db=-8),
        dict(k='flash', c='green', t=L2, a=0.55), dict(k='sfx', f='gunshot-finalshot.mp3', t=L2, db=-3),
        dict(k='punch', t=L2, at=(480, 1130), z=1.3, d=1.0),
        dict(k='replay', t0=et(5.1, 2), t1=et(6.1, 2)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(5.1, 2), db=-9),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(20.17), db=-8),
        dict(k='sfx', f='sudden-suspense-sound-effect.mp3', t=et(20.4), db=-10, start=True),
    ]
