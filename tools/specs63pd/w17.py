exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# reel2: blue throw (4.4-9.13) -> slow-mo land -> score (11.3-13.2). Font: Anton
SRC = '/dev/shm/k/reel2.mp4'; LAYOUT = 'B'
GRADE = dict(c=1.07, s=1.15, hue=1)
SPD, PITCH = 1.06, 1.12   # ANTI VIEWJAIL: speed up + pitch up
MUSIC = ('Ogryzek - AURA (PHONK).mp3', 80.0, -3)
BD = (540, 900, 810)
SEGS = [
    dict(s0=4.4, s1=9.13, cams=[(0, BD, 0), (4.6, (520, 940, 740), 0.9)]),
    dict(s0=5.1, s1=6.1, speed=0.5, tin='white', cams=[(0, (480, 1100, 620), 0)]),
    dict(s0=11.3, s1=13.2, tin='whip', cams=[(0, (540, 1000, 810), 0)]),
]
def events(et):
    R = et(5.2, 0); L = et(5.533, 0)
    return [
        dict(k='text', lines=[[('THE', 'black'), ('T-NOBBER', 'red')], [('EVERYONE', 'black'), ('WANTED', 'black')]], font='anton', size=104, y=300, shadow=False),
        CTA_B,
        dict(k='sfx', f='ding sfx.mp3', t=0.05, db=-5),
        dict(k='arrow', at=(490, 590), t0=0.3, t1=R - 0.1, len=130, gap=20), dict(k='sfx', f='pop_7e9Is8L.mp3', t=0.32, db=-8),
        dict(k='flash', c='green', t=L, a=0.55), dict(k='sfx', f='gunshot-finalshot.mp3', t=L, db=-3),
        dict(k='punch', t=L, at=(480, 1130), z=1.3, d=1.1),
        dict(k='circle', at=(482, 1140), r=90, ry=1.35, t0=L + 0.1, t1=L + 1.1),
        dict(k='replay', t0=et(5.1, 1), t1=et(6.1, 1)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(5.1, 1), db=-9),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(11.3), db=-8), dict(k='sfx', f='correct sfx.mp3', t=et(11.45), db=-6),
    ]
