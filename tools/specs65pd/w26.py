exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# NEW footage (WCW 2026 ESPN show 46:19-47:03): kid waits -> Mr. T's last throw crashes into the darts (17.45) -> new champion -> trophy
SRC = '/dev/shm/k/n2.mp4'; LAYOUT = 'B'
GRADE = dict(c=1.1, s=1.16, hue=1)
SPD, PITCH = 1.06, 1.12   # ANTI VIEWJAIL: speed up + pitch up
MUSIC = ('Sentamento Agressivo.mp3', 60.0, -2)
W0 = (900, 470, 600)
SEGS = [
    dict(s0=9.6, s1=11.9, cams=[(0, (1280, 520, 900), 0), (10.2, (1280, 480, 760), 1.6)]),
    dict(s0=15.9, s1=19.4, tin='whip', cams=[(0, W0, 0), (16.6, (920, 520, 470), 0.7)]),
    dict(s0=17.1, s1=18.1, speed=0.5, tin='white', cams=[(0, (930, 600, 360), 0)]),
    dict(s0=19.4, s1=22.0, cams=[(0, W0, 0)]),
    dict(s0=29.4, s1=33.6, tin='whip', cams=[(0, (900, 520, 1000), 0), (30.4, (880, 480, 820), 2.0)]),
]
def events(et):
    L = et(17.45, 1)
    return [
        dict(k='text', lines=[[('THE', 'black'), ('LAST', 'red'), ('THROW', 'black')], [('OF', 'black'), ('THE', 'black'), ('CHAMPIONSHIP', 'dlime')]], font='mont_xbi', size=74, y=300, shadow=False),
        CTA_B,
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-4),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(15.9), db=-8),
        dict(k='arrow', at=(985, 330), t0=et(16.0), t1=et(16.7), len=110, gap=70), dict(k='sfx', f='pop_7e9Is8L.mp3', t=et(16.02), db=-8),
        dict(k='sfx', f='riser sfx.mp3', t=L - 1.2, db=-10, end=True),
        dict(k='flash', c='red', t=L, d=0.3, a=0.6), dict(k='sfx', f='shock sfx.mp3', t=L, db=-4),
        dict(k='punch', t=L, at=(930, 640), z=1.25, d=1.1),
        dict(k='replay', t0=et(17.1, 2), t1=et(18.1, 2)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(17.1, 2), db=-9),
        dict(k='circle', at=(940, 650), r=90, ry=0.75, t0=et(17.4, 2), t1=et(18.1, 2)),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(29.4), db=-9),
        dict(k='flash', c='green', t=et(29.6), a=0.5), dict(k='sfx', f='correct sfx.mp3', t=et(29.6), db=-6),
    ]
