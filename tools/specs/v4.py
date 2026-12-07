exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# F5 trick shot HUD - reel2 blue T-nobber, celebration last. Font: Bebas Neue
SRC = '/dev/shm/k/reel2.mp4'; LAYOUT = 'A'
GRADE = dict(c=1.06, s=1.14, hue=3)
MUSIC = ('Sentamento Agressivo.mp3', 56.0, 3)
AD = (540, 1170, 1500)
SEGS = [
    dict(s0=1.6, s1=9.13, cams=[(0, AD, 0), (3.2, (520, 1140, 1350), 1.2)]),
    dict(s0=12.43, s1=14.07, tin='whip', cams=[(0, (540, 1120, 1500), 0)]),
    dict(s0=14.07, s1=17.1, tin='white', cams=[(0, (540, 1170, 1500), 0)]),
]
def events(et):
    R = et(5.2); L = et(5.533)
    arc = [(525 - 45 * f, 690 + (1090 - 690) * f - 330 * 4 * f * (1 - f)) for f in [i / 20 for i in range(21)]]
    return [
        dict(k='text', lines=[[('HOW', 'white'), ('DID', 'white'), ('HE', 'white'), ('EVEN', 'white')], [('MAKE', 'lime'), ('THAT?!', 'red')]], font='bebas', size=124, stroke=4, sf='black', y=1430),
        CTA_A,
        dict(k='sfx', f='akward sfx.mp3', t=0.0, db=-5),
        dict(k='hud', text='TARGET LOCK', at=(490, 600), dx=260, dy=10, t0=et(4.0), t1=R),
        dict(k='sfx', f='hd-pew.mp3', t=et(4.0), db=-10),
        dict(k='dash', at=(486, 1190), r=75, t0=et(4.1), t1=L),
        dict(k='sfx', f='gunreload.mp3', t=R, db=-6, end=True),
        dict(k='traj', pts=arc, t0=R, t1=L + 1.0, draw=L - R),
        dict(k='flash', c='green', t=L, a=0.55), dict(k='sfx', f='gunshot-finalshot.mp3', t=L, db=-3),
        dict(k='punch', t=L, at=(480, 1130), z=1.3, d=1.3),
        dict(k='circle', at=(482, 1140), r=90, ry=1.35, t0=L + 0.1, t1=L + 1.3),
        dict(k='flash', c='green', t=et(2.967), a=0.3), dict(k='sfx', f='ding sfx.mp3', t=et(2.967), db=-6),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(12.43), db=-8),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(14.07), db=-9),
    ]
