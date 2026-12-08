exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# reel2 red throw (0-4.4) -> slow-mo replay of the land -> score (11.3-13.2) -> shirt rip (9.13-11.3). Font: Montserrat ExtraBold Italic POV
SRC = '/dev/shm/k/reel2.mp4'; LAYOUT = 'B'
GRADE = dict(c=1.07, s=1.15, hue=-2)
SPD, PITCH = 1.06, 1.12   # ANTI VIEWJAIL: speed up + pitch up
MUSIC = ('FUNK ABNORMAL (Slowed) - DJ V12.mp3', 34.0, -3)
BD = (540, 900, 810)
SEGS = [
    dict(s0=0.0, s1=4.4, cams=[(0, BD, 0), (1.0, (560, 930, 740), 1.6)]),
    dict(s0=2.55, s1=3.45, speed=0.5, tin='white', cams=[(0, (430, 1080, 620), 0)]),
    dict(s0=11.3, s1=13.2, tin='whip', cams=[(0, (540, 1000, 810), 0)]),
    dict(s0=9.13, s1=11.3, tin='whip', cams=[(0, (540, 900, 810), 0)]),
]
def events(et):
    L = et(2.967, 0)
    return [
        dict(k='text', lines=[[('POV:', 'blue'), ('YOU', 'blue'), ('HIT', 'blue'), ('THE', 'blue')], [('CLUTCH', 'green'), ('SHOT', 'green')]], font='mont_xbi', size=74, stroke=2, sf=(10, 30, 60), y=345),
        CTA_B,
        dict(k='sfx', f='akward sfx.mp3', t=0.05, db=-5),
        dict(k='arrow', at=(754, 700), t0=0.4, t1=1.9, len=120, gap=15), dict(k='sfx', f='pop_7e9Is8L.mp3', t=0.42, db=-8),
        dict(k='sfx', f='gunreload.mp3', t=et(2.65, 0), db=-6, end=True),
        dict(k='flash', c='green', t=L, a=0.55), dict(k='sfx', f='gunshot-finalshot.mp3', t=L, db=-3),
        dict(k='punch', t=L, at=(420, 1130), z=1.3, d=1.2),
        dict(k='circle', at=(400, 1130), r=85, ry=1.4, t0=L + 0.05, t1=L + 1.2),
        dict(k='replay', t0=et(2.55, 1), t1=et(3.45, 1)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(2.55, 1), db=-9),
        dict(k='sfx', f='ding sfx.mp3', t=et(2.967, 1), db=-6),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(11.3), db=-8), dict(k='sfx', f='correct sfx.mp3', t=et(11.45), db=-6),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(9.13), db=-9),
    ]
