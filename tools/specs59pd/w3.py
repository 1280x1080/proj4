exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# reel2 blue throw (4.4-9.13) -> wide alt (14.07-17.1) -> ref measuring (20.17-23.9). Font: Bebas Neue
SRC = '/dev/shm/k/reel2.mp4'; LAYOUT = 'A'
INTRO_DY = 260
GRADE = dict(c=1.09, s=1.13, hue=3)
SPD, PITCH = 1.06, 1.12   # ANTI VIEWJAIL: speed up + pitch up
MUSIC = ('Ogryzek - EMPIRE Slowed (Official Visualiser).mp3', 20.0, 3)
AD = (540, 1170, 1500)
SEGS = [
    dict(s0=4.4, s1=9.13, cams=[(0, AD, 0), (4.5, (520, 1140, 1350), 0.9)]),
    dict(s0=14.07, s1=17.1, tin='whip', cams=[(0, (540, 1120, 1500), 0)]),
    dict(s0=20.17, s1=23.9, tin='white', cams=[(0, AD, 0), (21.0, (520, 1150, 1350), 2.5)]),
]
def events(et):
    R = et(5.2); L = et(5.533)
    return [
        dict(k='text', lines=[[('NOBODY', 'white'), ('EXPECTED', 'yellow')], [('THIS', 'white'), ('THROW', 'red')]], font='bebas', size=124, stroke=4, sf='black', y=1430),
        CTA_A,
        dict(k='sfx', f='akward sfx.mp3', t=0.0, db=-5),
        dict(k='arrow', at=(490, 590), t0=0.3, t1=R - 0.1, len=130, gap=20), dict(k='sfx', f='pop_7e9Is8L.mp3', t=0.32, db=-8),
        dict(k='text', lines=[[('WAIT', 'ty'), ('FOR', 'ty'), ('IT.....', 'ty')]], font='bebas', size=100, stroke=4, sf='black', y=1100, t0=0.25, t1=R - 0.05, anim='type', cps=12),
        dict(k='sfx', f='typing 2 sfx.mp3', t=0.25, db=-10, start=True, dur=0.6, po=0),
        dict(k='sfx', f='gunreload.mp3', t=R, db=-6, end=True),
        dict(k='flash', c='green', t=L, a=0.55), dict(k='sfx', f='gunshot-finalshot.mp3', t=L, db=-3),
        dict(k='punch', t=L, at=(480, 1130), z=1.3, d=1.3),
        dict(k='circle', at=(482, 1140), r=90, ry=1.35, t0=L + 0.1, t1=L + 1.3),
        dict(k='pop', text='+10', at=(480, 1060), t0=L + 0.1, t1=L + 0.8, size=90),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(14.07), db=-8),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(20.17), db=-9),
        dict(k='text', lines=[[('MEASURING...', 'ty')]], font='bebas', size=96, stroke=4, sf='black', y=1100, t0=et(20.4), t1=et(22.6), anim='type', cps=10),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(20.4), db=-10, start=True, dur=1.0, po=0),
        dict(k='sfx', f='correct sfx.mp3', t=et(23.0), db=-6),
    ]
