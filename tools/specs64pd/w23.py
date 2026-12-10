exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# reel1: the throw (0.3-6.2) -> slow-mo replay -> celebration (7.3-9.3) -> side angle (18.2-20.6). Font: Montserrat ExtraBold Italic
SRC = '/dev/shm/k/reel1.mp4'; LAYOUT = 'A'
INTRO_DY = 260
GRADE = dict(c=1.09, s=1.13, hue=1)
SPD, PITCH = 1.06, 1.12   # ANTI VIEWJAIL: speed up + pitch up
MUSIC = ('Sentamento Agressivo.mp3', 90.0, 2)
AD = (540, 1170, 1500)
SEGS = [
    dict(s0=0.3, s1=6.2, cams=[(0, AD, 0), (2.0, (530, 1140, 1380), 2.6)]),
    dict(s0=4.3, s1=5.4, speed=0.5, tin='white', cams=[(0, (500, 1120, 640), 0)]),
    dict(s0=7.3, s1=9.3, tin='whip', cams=[(0, (540, 1000, 1500), 0), (7.4, (540, 960, 1250), 1.9)]),
    dict(s0=18.2, s1=20.6, tin='whip', cams=[(0, (540, 1000, 1500), 0)]),
]
def events(et):
    L = et(4.867, 0); R = et(4.55, 0)
    return [
        dict(k='text', lines=[[('SLOW', 'yellow'), ('MOTION', 'yellow'), ('MAKES', 'white')], [('IT', 'white'), ('EVEN', 'white'), ('BETTER', 'red')]], font='mont_xbi', size=70, stroke=4, sf='black', y=1440),
        CTA_A,
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-4),
        dict(k='arrow', at=(490, 470), t0=0.6, t1=2.3, len=120, gap=20), dict(k='sfx', f='pop_7e9Is8L.mp3', t=0.62, db=-8),
        dict(k='flash', c='green', t=L, a=0.55), dict(k='sfx', f='gunshot-finalshot.mp3', t=L, db=-3),
        dict(k='punch', t=L, at=(500, 1120), z=1.3, d=1.1),
        dict(k='replay', t0=et(4.3, 1), t1=et(5.4, 1)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(4.3, 1), db=-9),
        dict(k='flash', c='green', t=et(4.867, 1), a=0.45), dict(k='sfx', f='correct sfx.mp3', t=et(4.867, 1), db=-6),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(7.3), db=-8),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(18.2), db=-9),
    ]
