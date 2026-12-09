exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# reel1: crowd from behind (22.4-24.6) as the hook -> white rewind to the throw (0.3-6.2) -> celebration (7.3-9.3). Font: Lemon Milk
SRC = '/dev/shm/k/reel1.mp4'; LAYOUT = 'A'
INTRO_DY = 260
GRADE = dict(c=1.09, s=1.12, hue=2)
SPD, PITCH = 1.06, 1.12   # ANTI VIEWJAIL: speed up + pitch up
MUSIC = ('Sentamento Agressivo.mp3', 50.0, 2)
AD = (540, 1170, 1500)
SEGS = [
    dict(s0=22.4, s1=24.6, cams=[(0, (540, 1000, 1500), 0), (22.5, (560, 980, 1300), 2.0)]),
    dict(s0=0.3, s1=6.2, tin='white', cams=[(0, AD, 0), (2.0, (530, 1140, 1380), 2.6)]),
    dict(s0=7.3, s1=9.3, tin='whip', cams=[(0, (540, 1000, 1500), 0), (7.4, (540, 960, 1250), 1.9)]),
]
def events(et):
    L = et(4.867, 1); R = et(4.55, 1)
    return [
        dict(k='text', lines=[[('THE', 'white'), ('CROWD', 'yellow'), ('COULD', 'white'), ('NOT', 'white')], [('BELIEVE', 'red'), ('IT', 'white')]], font='lemon', size=64, stroke=4, sf='black', y=1440),
        CTA_A,
        dict(k='sfx', f='shock sfx.mp3', t=0.05, db=-7),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(0.3, 1), db=-9),
        dict(k='circle', at=(490, 570), r=80, ry=1.15, t0=et(0.8, 1), t1=et(2.5, 1)), dict(k='sfx', f='pop_7e9Is8L.mp3', t=et(0.82, 1), db=-8),
        dict(k='text', lines=[[('HERE', 'ty'), ('IT', 'ty'), ('COMES...', 'ty')]], font='bebas', size=100, stroke=4, sf='black', y=1100, t0=et(2.6, 1), t1=R - 0.05, anim='type', cps=12),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(2.6, 1), db=-10, start=True, dur=1.0, po=0),
        dict(k='flash', c='green', t=L, a=0.55), dict(k='sfx', f='gunshot-finalshot.mp3', t=L, db=-3),
        dict(k='punch', t=L, at=(500, 1120), z=1.3, d=1.2),
        dict(k='circle', at=(495, 1150), r=95, ry=1.3, t0=L + 0.1, t1=L + 1.2),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(7.3), db=-8), dict(k='sfx', f='correct sfx.mp3', t=et(7.45), db=-6),
    ]
