exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# reel2 in real order: blue throw (4.4-9.13) -> shirt rip (9.25-11.2) -> wide celebration (14.07-17.1). Font: Bebas
SRC = '/dev/shm/k/reel2.mp4'; LAYOUT = 'A'
INTRO_DY = 260
GRADE = dict(c=1.08, s=1.15, hue=2)
SPD, PITCH = 1.06, 1.12   # ANTI VIEWJAIL: speed up + pitch up
MUSIC = ('Ogryzek - EMPIRE Slowed (Official Visualiser).mp3', 60.0, 3)
AD = (540, 1170, 1500)
SEGS = [
    dict(s0=4.4, s1=9.13, cams=[(0, AD, 0), (4.5, (520, 1140, 1350), 0.9)]),
    dict(s0=9.25, s1=11.2, tin='whip', cams=[(0, (540, 960, 1500), 0), (9.4, (540, 900, 1250), 1.7)]),
    dict(s0=14.07, s1=17.1, tin='white', cams=[(0, (540, 1120, 1500), 0)]),
]
def events(et):
    R = et(5.2); L = et(5.533)
    return [
        dict(k='text', lines=[[('WAIT', 'white'), ('FOR', 'white'), ('THE', 'white')], [('SHIRT', 'yellow'), ('RIP', 'red')]], font='bebas', size=124, stroke=4, sf='black', y=1430),
        CTA_A,
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-4),
        dict(k='arrow', at=(490, 590), t0=0.3, t1=R - 0.1, len=130, gap=20), dict(k='sfx', f='pop_7e9Is8L.mp3', t=0.32, db=-8),
        dict(k='flash', c='green', t=L, a=0.55), dict(k='sfx', f='gunshot-finalshot.mp3', t=L, db=-3),
        dict(k='punch', t=L, at=(480, 1130), z=1.3, d=1.2),
        dict(k='circle', at=(482, 1140), r=90, ry=1.35, t0=L + 0.1, t1=L + 1.2),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(9.25), db=-8), dict(k='sfx', f='shock sfx.mp3', t=et(9.4), db=-6),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(14.07), db=-9),
    ]
