exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# reel1: 25,000$ stakes, the throw (0.3-6.2) -> celebration (7.3-9.3) -> T-NOBBER score (12.3-15.0). Font: Montserrat ExtraBold Italic
SRC = '/dev/shm/k/reel1.mp4'; LAYOUT = 'B'
GRADE = dict(c=1.07, s=1.18, hue=-2)
SPD, PITCH = 1.06, 1.12   # ANTI VIEWJAIL: speed up + pitch up
MUSIC = ('Ogryzek - AURA (PHONK).mp3', 40.0, -3)
BD = (540, 900, 810)
SEGS = [
    dict(s0=0.3, s1=6.2, cams=[(0, BD, 0), (2.2, (530, 930, 720), 2.4)]),
    dict(s0=7.3, s1=9.3, tin='whip', cams=[(0, (540, 1060, 810), 0), (7.4, (540, 1020, 700), 1.9)]),
    dict(s0=12.3, s1=15.0, tin='white', cams=[(0, (540, 1000, 810), 0)]),
]
def events(et):
    L = et(4.867); R = et(4.55)
    return [
        dict(k='text', lines=[[('PLAYING', 'black'), ('FOR', 'black')], [('25,000$', 'dlime'), ('ON', 'black'), ('THIS', 'black')]], font='mont_xbi', size=80, y=300, shadow=False),
        CTA_B,
        dict(k='sfx', f='money sfx.mp3', t=0.05, db=-6),
        dict(k='circle', at=(490, 570), r=80, ry=1.15, t0=0.6, t1=2.3), dict(k='sfx', f='pop_7e9Is8L.mp3', t=0.62, db=-8),
        dict(k='sfx', f='riser sfx.mp3', t=R - 1.2, db=-10, end=True),
        dict(k='flash', c='green', t=L, a=0.55), dict(k='sfx', f='gunshot-finalshot.mp3', t=L, db=-3),
        dict(k='punch', t=L, at=(500, 1120), z=1.3, d=1.25),
        dict(k='circle', at=(495, 1150), r=95, ry=1.3, t0=L + 0.1, t1=L + 1.2),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(7.3), db=-8),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(12.3), db=-9), dict(k='sfx', f='ding sfx.mp3', t=et(12.45), db=-5),
    ]
