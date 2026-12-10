exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# NEW footage (WCW 2026 ESPN show 14:00-14:28): Mr. T throw lands 9.4 -> fist pump -> slow-mo replay -> close-ups
SRC = '/dev/shm/k/n1.mp4'; LAYOUT = 'B'
GRADE = dict(c=1.12, s=1.15, hue=-1)
SPD, PITCH = 1.06, 1.12   # ANTI VIEWJAIL: speed up + pitch up
MUSIC = ('Ogryzek - EMPIRE Slowed (Official Visualiser).mp3', 0.0, -2)
W0 = (930, 480, 620)
SEGS = [
    dict(s0=6.4, s1=12.4, cams=[(0, W0, 0), (8.3, (945, 520, 470), 0.9), (10.4, W0, 0.6)]),
    dict(s0=8.9, s1=9.9, speed=0.5, tin='white', cams=[(0, (950, 610, 340), 0)]),
    dict(s0=21.0, s1=23.3, tin='whip', cams=[(0, (960, 540, 1000), 0)]),
]
def events(et):
    L = et(9.4, 0)
    return [
        dict(k='text', lines=[[('MR.', 'black'), ('T', 'black'), ('FLIPPED', 'red')], [('THE', 'black'), ('WHOLE', 'black'), ('BOARD', 'dlime')]], font='mont_xbi', size=80, y=300, shadow=False),
        CTA_B,
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-4),
        dict(k='arrow', at=(985, 380), t0=0.3, t1=2.0, len=110, gap=60), dict(k='sfx', f='pop_7e9Is8L.mp3', t=0.32, db=-8),
        dict(k='sfx', f='riser sfx.mp3', t=L - 1.2, db=-10, end=True),
        dict(k='flash', c='green', t=L, a=0.55), dict(k='sfx', f='gunshot-finalshot.mp3', t=L, db=-3),
        dict(k='punch', t=L, at=(950, 650), z=1.3, d=1.2),
        dict(k='circle', at=(950, 670), r=85, ry=0.7, t0=L + 0.1, t1=L + 1.3),
        dict(k='replay', t0=et(8.9, 1), t1=et(9.9, 1)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(8.9, 1), db=-9),
        dict(k='flash', c='green', t=et(9.4, 1), a=0.45), dict(k='sfx', f='correct sfx.mp3', t=et(9.4, 1), db=-6),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(21.0), db=-8),
    ]
