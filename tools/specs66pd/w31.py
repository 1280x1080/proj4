exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# NEW footage (WCW 2026 ESPN show 45:25-45:55): Mr. T's dart lands 15.95 -> "double stack" -> overhead split screen shows the stack
SRC = '/dev/shm/k/m4.mp4'; LAYOUT = 'B'
GRADE = dict(c=1.1, s=1.16, hue=0)
SPD, PITCH = 1.06, 1.12   # ANTI VIEWJAIL: speed up + pitch up
MUSIC = ('Ts Pmo.mp3', 0.0, -3)
W0 = (900, 470, 600)
SEGS = [
    dict(s0=13.6, s1=18.4, cams=[(0, W0, 0), (14.8, (950, 520, 470), 0.8)]),
    dict(s0=15.6, s1=16.5, speed=0.5, tin='white', cams=[(0, (960, 610, 330), 0)]),
    dict(s0=22.95, s1=24.35, tin='whip', cams=[(0, (1150, 520, 900), 0), (23.3, (1200, 560, 640), 1.0)]),
]
def events(et):
    L = et(15.95, 0)
    return [
        dict(k='text', lines=[[('HE', 'black'), ('STACKED', 'red'), ('IT', 'black')], [('IN', 'black'), ('THE', 'black'), ('CHAMPIONSHIP', 'dlime')]], font='mont_xbi', size=74, y=300, shadow=False),
        CTA_B,
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-4),
        dict(k='arrow', at=(995, 330), t0=0.3, t1=1.4, len=110, gap=60), dict(k='sfx', f='pop_7e9Is8L.mp3', t=0.32, db=-8),
        dict(k='sfx', f='riser sfx.mp3', t=L - 1.2, db=-10, end=True),
        dict(k='flash', c='green', t=L, a=0.55), dict(k='sfx', f='gunshot-finalshot.mp3', t=L, db=-3),
        dict(k='punch', t=L, at=(960, 620), z=1.3, d=1.2),
        dict(k='replay', t0=et(15.6, 1), t1=et(16.5, 1)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(15.6, 1), db=-9),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(22.95), db=-8),
        dict(k='pop', text='DOUBLE STACK', at=(1200, 560), t0=et(23.2), t1=et(24.35), c='lime', size=56, dy=140),
        dict(k='sfx', f='correct sfx.mp3', t=et(23.2), db=-6),
    ]
