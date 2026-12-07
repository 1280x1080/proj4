exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
SRC = '/dev/shm/k/reel1.mp4'; LAYOUT = 'A'
GRADE = dict(c=1.10, s=1.18, hue=-2)
MUSIC = ('MONTAGEM ALQUIMIA (SLOWED).mp3', 26.0, -3)
AD = (540, 1170, 1500)
SEGS = [
    dict(s0=7.3, s1=9.3, cams=[(0, (540, 1150, 1500), 0), (7.3, (540, 1120, 1350), 2.0)]),
    dict(s0=2.6, s1=6.2, tin='whip', cams=[(0, AD, 0)]),
    dict(s0=4.35, s1=5.3, speed=0.5, tin='white', cams=[(0, (500, 1050, 950), 0)]),
    dict(s0=18.07, s1=21.5, tin='whip', cams=[(0, (540, 1120, 1500), 0)]),
    dict(s0=24.67, s1=26.6, tin='white', cams=[(0, AD, 0)]),
]
def events(et):
    L = et(4.867, 1); L2 = et(4.867, 2)
    return [
        dict(k='text', lines=[[('THE', 'white'), ('SHOT', 'yellow'), ('THAT', 'white'), ('SENT', 'white')], [('THE', 'white'), ('CROWD', 'white'), ('CRAZY!', 'red')]], font='lemon', size=64, stroke=4, sf='black', y=1460),
        CTA_A,
        dict(k='sfx', f='ding sfx.mp3', t=0.25, db=-4),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(2.6, 1), db=-8),
        dict(k='text', lines=[[('HERE', 'ty'), ('IT', 'ty'), ('COMES...', 'ty')]], font='bebas', size=100, stroke=4, sf='black', y=1250, t0=et(2.7, 1), t1=et(4.45, 1), anim='type', cps=12),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(2.7, 1), db=-10, start=True, dur=1.0, po=0),
        dict(k='circle', at=(490, 560), r=85, ry=1.15, t0=et(3.3, 1), t1=et(4.5, 1)), dict(k='sfx', f='pop_7e9Is8L.mp3', t=et(3.32, 1), db=-8),
        dict(k='sfx', f='gunreload.mp3', t=et(4.55, 1), db=-6, end=True),
        dict(k='flash', c='green', t=L, a=0.55), dict(k='sfx', f='gunshot-finalshot.mp3', t=L, db=-3),
        dict(k='pop', text='+10', at=(500, 1080), t0=L + 0.05, t1=L + 1.0, size=90),
        dict(k='punch', t=L, at=(500, 1120), z=1.3, d=1.25),
        dict(k='replay', t0=et(4.35, 2), t1=et(5.3, 2)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(4.35, 2), db=-9),
        dict(k='sfx', f='riser sfx.mp3', t=L2, db=-10, end=True),
        dict(k='flash', c='green', t=L2, a=0.45), dict(k='sfx', f='ding sfx.mp3', t=L2, db=-5),
        dict(k='circle', at=(495, 1150), r=95, ry=1.3, t0=L2 + 0.05, t1=et(5.3, 2)),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(18.07), db=-8),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(24.67), db=-9),
    ]
