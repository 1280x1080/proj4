exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# CLIPS: reel2 0-4.4 (red throw), 9.13-14.07 (shirt rip, ref, red celebration), 18.33-20.17 (crowd), Meta POV 134440 src 10-11.6 (stage)
SRC = '/dev/shm/k/reel2.mp4'; LAYOUT = 'A'
GRADE = dict(c=1.09, s=1.12, hue=-3)
MUSIC = ('Ogryzek - AURA (PHONK).mp3', 22.0, -3)
AD = (540, 1170, 1500)
M = '/dev/shm/k/m134.mp4'
SEGS = [
    dict(s0=0.0, s1=4.4, cams=[(0, AD, 0), (1.6, (520, 1130, 1350), 1.4)]),
    dict(s0=9.13, s1=10.73, tin='whip', cams=[(0, AD, 0)]),
    dict(s0=10.73, s1=12.43, tin='white', cams=[(0, (540, 1150, 1500), 0)]),
    dict(s0=12.43, s1=14.07, tin='whip', cams=[(0, (540, 1120, 1500), 0)]),
    dict(s0=18.33, s1=20.17, tin='white', cams=[(0, AD, 0)]),
    dict(src=M, s0=2.0, s1=3.6, tin='whip', cams=[(0, (560, 820, 1100), 0)]),
]
def events(et):
    L1 = et(2.967)
    return [
        dict(k='text', lines=[[('HE', 'white'), ('RIPPED', 'red'), ('HIS', 'white'), ('SHIRT', 'white')], [('OVER', 'white'), ('THIS', 'yellow'), ('THROW', 'white')]], font='anton', size=96, stroke=4, sf='black', y=1450, emoji='crying sob.png', emoji_dy=10),
        CTA_A,
        dict(k='sfx', f='akward sfx.mp3', t=0.25, db=-5),
        dict(k='text', lines=[[("RED'S", 'red'), ('TURN!', 'white')]], font='anton', size=84, stroke=4, sf='black', y=1090, t0=0.3, t1=L1 + 0.6, anim='pop'),
        dict(k='arrow', at=(754, 580), t0=0.3, t1=1.8, len=130, gap=20), dict(k='sfx', f='pop_7e9Is8L.mp3', t=0.35, db=-8),
        dict(k='sfx', f='gunreload.mp3', t=et(2.65), db=-7, end=True),
        dict(k='flash', c='green', t=L1, a=0.55), dict(k='sfx', f='gunshot-finalshot.mp3', t=L1, db=-3),
        dict(k='punch', t=L1, at=(400, 1130), z=1.3, d=1.3),
        dict(k='circle', at=(400, 1130), r=80, ry=1.4, t0=L1 + 0.05, t1=et(4.35)),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(9.13), db=-8),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(10.73), db=-9),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(12.43), db=-8),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(18.33), db=-9),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(2.0, 5), db=-8),
    ]
