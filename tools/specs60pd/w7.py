exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# reel2: ref measuring hook (20.17-21.6) -> white rewind to both throws (0-9.13) -> slow-mo blue land -> measuring (21.6-23.9). Font: Bebas
SRC = '/dev/shm/k/reel2.mp4'; LAYOUT = 'B'
GRADE = dict(c=1.06, s=1.14, hue=2)
SPD, PITCH = 1.06, 1.12   # ANTI VIEWJAIL: speed up + pitch up
MUSIC = ('@mistfulplays “sus” EXTENDED version ｜ start from 0.00.mp3', 0.0, -3)
BD = (540, 900, 810)
SEGS = [
    dict(s0=20.17, s1=21.6, cams=[(0, (540, 1000, 810), 0), (20.3, (500, 1080, 640), 1.2)]),
    dict(s0=0.0, s1=9.13, tin='white', cams=[(0, BD, 0), (1.0, (560, 930, 740), 1.6), (4.4, BD, 0.4)]),
    dict(s0=5.1, s1=6.1, speed=0.5, tin='whip', cams=[(0, (470, 1100, 620), 0)]),
    dict(s0=21.6, s1=23.9, tin='whip', cams=[(0, (520, 1060, 700), 0)]),
]
def events(et):
    L1 = et(2.967, 1); L2 = et(5.533, 1)
    return [
        dict(k='text', lines=[[('THE', 'black'), ('REF', 'black'), ('HAD', 'black'), ('TO', 'black')], [('MEASURE', 'red'), ('THIS', 'black')]], font='bebas', size=118, y=300, shadow=False),
        CTA_B,
        dict(k='sfx', f='metal-gear-solid-alert-sound-effect.mp3', t=0.05, db=-8),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(0.0, 1), db=-9),
        dict(k='flash', c='green', t=L1, a=0.45), dict(k='sfx', f='ding sfx.mp3', t=L1, db=-5),
        dict(k='circle', at=(400, 1130), r=85, ry=1.4, t0=L1 + 0.05, t1=L1 + 1.1),
        dict(k='flash', c='green', t=L2, a=0.55), dict(k='sfx', f='gunshot-finalshot.mp3', t=L2, db=-3),
        dict(k='punch', t=L2, at=(480, 1130), z=1.3, d=1.1),
        dict(k='replay', t0=et(5.1, 2), t1=et(6.1, 2)), dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(5.1, 2), db=-8),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(21.6, 3), db=-8),
        dict(k='sfx', f='sudden-suspense-sound-effect.mp3', t=et(21.7, 3), db=-10, start=True),
    ]
