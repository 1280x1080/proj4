exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# reel2: shirt-rip hook (9.25-11.2) -> white rewind to the blue throw (4.4-9.13) -> slow-mo land -> celebration (11.3-13.2). Font: Anton
SRC = '/dev/shm/k/reel2.mp4'; LAYOUT = 'A'
INTRO_DY = 260
GRADE = dict(c=1.08, s=1.16, hue=-1)
SPD, PITCH = 1.06, 1.12   # ANTI VIEWJAIL: speed up + pitch up
MUSIC = ('Sentamento Agressivo.mp3', 10.0, 2)
AD = (540, 1170, 1500)
SEGS = [
    dict(s0=9.25, s1=11.2, cams=[(0, (540, 960, 1500), 0), (9.4, (540, 900, 1250), 1.7)]),
    dict(s0=4.4, s1=9.13, tin='white', cams=[(0, AD, 0), (4.5, (520, 1140, 1350), 0.9)]),
    dict(s0=5.1, s1=6.1, speed=0.5, tin='whip', cams=[(0, (480, 1110, 640), 0)]),
    dict(s0=11.3, s1=13.2, tin='whip', cams=[(0, (540, 1000, 1500), 0)]),
]
def events(et):
    R = et(5.2, 1); L = et(5.533, 1)
    return [
        dict(k='text', lines=[[('HE', 'white'), ('RIPPED', 'red'), ('HIS', 'white')], [('SHIRT', 'yellow'), ('FOR', 'white'), ('THIS', 'white')]], font='anton', size=104, stroke=4, sf='black', y=1440),
        CTA_A,
        dict(k='sfx', f='shock sfx.mp3', t=0.05, db=-6),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(4.4, 1), db=-9),
        dict(k='arrow', at=(490, 590), t0=et(4.6, 1), t1=R - 0.1, len=130, gap=20), dict(k='sfx', f='pop_7e9Is8L.mp3', t=et(4.62, 1), db=-8),
        dict(k='flash', c='green', t=L, a=0.55), dict(k='sfx', f='gunshot-finalshot.mp3', t=L, db=-3),
        dict(k='punch', t=L, at=(480, 1130), z=1.3, d=1.2),
        dict(k='circle', at=(482, 1140), r=90, ry=1.35, t0=L + 0.1, t1=L + 1.2),
        dict(k='replay', t0=et(5.1, 2), t1=et(6.1, 2)), dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(5.1, 2), db=-8),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(11.3), db=-8), dict(k='sfx', f='correct sfx.mp3', t=et(11.45), db=-6),
    ]
