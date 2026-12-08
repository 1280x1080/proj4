exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# reel1 throw (0.3-6.2) -> side-angle crowd eruption (18.2-22.4) -> T-NOBBER score (12.3-15.0). Font: Lemon Milk
SRC = '/dev/shm/k/reel1.mp4'; LAYOUT = 'A'
INTRO_DY = 260
GRADE = dict(c=1.08, s=1.15, hue=1)
SPD, PITCH = 1.06, 1.12   # ANTI VIEWJAIL: speed up + pitch up
MUSIC = ('MONTAGEM ALQUIMIA (SLOWED).mp3', 26.0, 3)
AD = (540, 1170, 1500)
SEGS = [
    dict(s0=0.3, s1=6.2, cams=[(0, AD, 0), (2.0, (530, 1140, 1380), 2.6)]),
    dict(s0=18.2, s1=22.4, tin='whip', cams=[(0, (540, 1000, 1500), 0), (18.3, (560, 980, 1300), 4.0)]),
    dict(s0=12.3, s1=15.0, tin='white', cams=[(0, (540, 1120, 1500), 0)]),
]
def events(et):
    L = et(4.867); R = et(4.55)
    return [
        dict(k='text', lines=[[('THE', 'white'), ('CROWD', 'yellow'), ('WENT', 'white')], [('CRAZY', 'red'), ('FOR', 'white'), ('THIS', 'white')]], font='lemon', size=70, stroke=4, sf='black', y=1440),
        CTA_A,
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-4),
        dict(k='circle', at=(490, 570), r=80, ry=1.15, t0=0.6, t1=2.3), dict(k='arrow', at=(490, 470), t0=0.6, t1=2.3, len=120, gap=20),
        dict(k='sfx', f='pop_7e9Is8L.mp3', t=0.62, db=-8),
        dict(k='text', lines=[[('HERE', 'ty'), ('IT', 'ty'), ('COMES...', 'ty')]], font='bebas', size=100, stroke=4, sf='black', y=1250, t0=2.5, t1=R - 0.05, anim='type', cps=12),
        dict(k='sfx', f='typing 2 sfx.mp3', t=2.5, db=-10, start=True, dur=1.0, po=0),
        dict(k='sfx', f='gunreload.mp3', t=R, db=-6, end=True),
        dict(k='flash', c='green', t=L, a=0.55), dict(k='sfx', f='gunshot-finalshot.mp3', t=L, db=-3),
        dict(k='punch', t=L, at=(500, 1120), z=1.3, d=1.25),
        dict(k='circle', at=(495, 1150), r=95, ry=1.3, t0=L + 0.1, t1=L + 1.2),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(18.2), db=-8),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(12.3), db=-9), dict(k='sfx', f='correct sfx.mp3', t=et(12.45), db=-6),
    ]
