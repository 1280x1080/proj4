exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# NEW footage (WCW 2026 ESPN show 25:55-26:27): Slaymaker's dart lands 6.25 -> handshake, he wins the semi -> "basically everything". 3:4 window
SRC = '/dev/shm/k/p3.mp4'; LAYOUT = 'C'
GRADE = dict(c=1.1, s=1.15, hue=0)
SPD, PITCH = 1.06, 1.12   # ANTI VIEWJAIL: speed up + pitch up
MUSIC = ('Ogryzek - EMPIRE Slowed (Official Visualiser).mp3', 10.0, -3)
SEGS = [
    dict(s0=3.8, s1=10.2, cams=[(0, (880, 470, 720), 0), (5.2, (920, 560, 560), 0.8), (7.4, (900, 480, 720), 0.8)]),
    dict(s0=5.7, s1=6.8, speed=0.5, tin='white', cams=[(0, (950, 640, 420), 0)]),
    dict(s0=12.6, s1=16.4, tin='whip', cams=[(0, (900, 560, 900), 0), (14.6, (900, 600, 760), 1.4)]),
    dict(s0=21.9, s1=26.0, tin='whip', cams=[(0, (1250, 560, 1080), 0), (23.0, (1300, 520, 900), 2.5)]),
]
def events(et):
    L = et(6.25, 0)
    return [
        dict(k='text', lines=[[('HE', 'black'), ('SAID', 'black'), ('BASICALLY', 'red')], [('EVERYTHING', 'dlime'), ('WENT', 'black'), ('RIGHT', 'black')]], font='mont_xbi', size=74, y=120, shadow=False),
        CTA_C,
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-4),
        dict(k='arrow', at=(800, 330), t0=0.3, t1=1.4, len=110, gap=60), dict(k='sfx', f='pop_7e9Is8L.mp3', t=0.32, db=-8),
        dict(k='sfx', f='riser sfx.mp3', t=L - 1.0, db=-10, end=True),
        dict(k='flash', c='green', t=L, a=0.5), dict(k='sfx', f='gunshot-finalshot.mp3', t=L, db=-3),
        dict(k='punch', t=L, at=(950, 660), z=1.25, d=1.0),
        dict(k='replay', t0=et(5.7, 1), t1=et(6.8, 1)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(5.7, 1), db=-9),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(12.6), db=-8), dict(k='flash', c='green', t=et(13.8), a=0.4), dict(k='sfx', f='correct sfx.mp3', t=et(13.8), db=-6),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(21.9), db=-9),
    ]
