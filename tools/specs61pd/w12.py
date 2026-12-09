exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# reel1: flash-forward celebration (7.3-9.3) -> white rewind to the throw (0.3-6.2) -> side angle crowd (18.2-22.4). Font: Bebas
SRC = '/dev/shm/k/reel1.mp4'; LAYOUT = 'A'
INTRO_DY = 260
GRADE = dict(c=1.09, s=1.13, hue=-1)
SPD, PITCH = 1.06, 1.12   # ANTI VIEWJAIL: speed up + pitch up
MUSIC = ('Sentamento Agressivo.mp3', 30.0, 2)
AD = (540, 1170, 1500)
SEGS = [
    dict(s0=7.3, s1=9.3, cams=[(0, (540, 1000, 1500), 0), (7.4, (540, 960, 1250), 1.9)]),
    dict(s0=0.3, s1=6.2, tin='white', cams=[(0, AD, 0), (2.0, (530, 1140, 1380), 2.6)]),
    dict(s0=18.2, s1=22.4, tin='whip', cams=[(0, (540, 1000, 1500), 0), (18.3, (560, 980, 1300), 4.0)]),
]
def events(et):
    L = et(4.867, 1); R = et(4.55, 1)
    return [
        dict(k='text', lines=[[('THE', 'white'), ('REACTION', 'yellow')], [('SAYS', 'white'), ('IT', 'white'), ('ALL', 'red')]], font='bebas', size=124, stroke=4, sf='black', y=1430),
        CTA_A,
        dict(k='sfx', f='shock sfx.mp3', t=0.05, db=-7),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(0.3, 1), db=-9),
        dict(k='arrow', at=(490, 470), t0=et(0.8, 1), t1=et(2.5, 1), len=120, gap=20), dict(k='sfx', f='pop_7e9Is8L.mp3', t=et(0.82, 1), db=-8),
        dict(k='text', lines=[[('WAIT', 'ty'), ('FOR', 'ty'), ('IT...', 'ty')]], font='bebas', size=100, stroke=4, sf='black', y=1100, t0=et(2.6, 1), t1=R - 0.05, anim='type', cps=10),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(2.6, 1), db=-10, start=True, dur=1.0, po=0),
        dict(k='flash', c='green', t=L, a=0.55), dict(k='sfx', f='gunshot-finalshot.mp3', t=L, db=-3),
        dict(k='punch', t=L, at=(500, 1120), z=1.3, d=1.2),
        dict(k='circle', at=(495, 1150), r=95, ry=1.3, t0=L + 0.1, t1=L + 1.2),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(18.2), db=-8),
    ]
