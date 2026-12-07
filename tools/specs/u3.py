exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# CLIPS: reel2 4.4-9.13 (blue throw), 14.07-18.33 (wide alt + ref), 20.17-23.9 (ref measuring)
SRC = '/dev/shm/k/reel2.mp4'; LAYOUT = 'B'
GRADE = dict(c=1.06, s=1.14, hue=3)
MUSIC = ('Ogryzek - EMPIRE Slowed (Official Visualiser).mp3', 20.0, -3)
BD = (540, 900, 810)
SEGS = [
    dict(s0=4.4, s1=9.13, cams=[(0, BD, 0), (4.5, (520, 930, 740), 0.9)]),
    dict(s0=14.07, s1=17.1, tin='whip', cams=[(0, (540, 1050, 810), 0)]),
    dict(s0=17.1, s1=18.33, tin='white', cams=[(0, (540, 1000, 810), 0)]),
    dict(s0=20.17, s1=23.9, tin='whip', cams=[(0, BD, 0)]),
]
def events(et):
    R = et(5.2); L = et(5.533)
    arc = [(525 - 45 * f, 690 + (1090 - 690) * f - 330 * 4 * f * (1 - f)) for f in [i / 20 for i in range(21)]]
    return [
        dict(k='text', lines=[[('HOW', 'black'), ('DID', 'black'), ('HE', 'black'), ('EVEN', 'black')], [('MAKE', 'dlime'), ('THAT?!', 'red')]], font='bebas', size=128, y=285, shadow=False),
        CTA_B,
        dict(k='sfx', f='akward sfx.mp3', t=0.1, db=-5),
        dict(k='hud', text='TARGET LOCK', at=(490, 600), dx=260, dy=10, t0=0.1, t1=R),
        dict(k='sfx', f='hd-pew.mp3', t=0.12, db=-10),
        dict(k='dash', at=(486, 1190), r=75, t0=0.3, t1=L),
        dict(k='sfx', f='gunreload.mp3', t=R, db=-6, end=True),
        dict(k='traj', pts=arc, t0=R, t1=L + 1.0, draw=L - R),
        dict(k='flash', c='green', t=L, a=0.55), dict(k='sfx', f='correct sfx.mp3', t=L, db=-4), dict(k='sfx', f='ding sfx.mp3', t=L, db=-6),
        dict(k='punch', t=L, at=(480, 1130), z=1.3, d=1.3),
        dict(k='circle', at=(482, 1140), r=90, ry=1.35, t0=L + 0.1, t1=L + 1.4),
        dict(k='text', lines=[[('T-NOBBER!', 'dlime')]], font='mont_blk', size=72, stroke=0, y=505, shadow=False, t0=L + 1.0, t1=et(9.1), anim='pop'),
        dict(k='sfx', f='pop_7e9Is8L.mp3', t=L + 1.0, db=-8),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(14.07), db=-8),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(17.1), db=-9),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(20.17), db=-8),
    ]
