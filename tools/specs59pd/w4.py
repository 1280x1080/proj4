exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# flash-forward hook: celebration (7.3-9.3) -> white rewind to the throw (0.3-6.2) -> slow-mo REPLAY of the land -> side crowd (22.4-24.8). Font: Anton
SRC = '/dev/shm/k/reel1.mp4'; LAYOUT = 'B'
GRADE = dict(c=1.06, s=1.17, hue=2)
SPD, PITCH = 1.06, 1.12   # ANTI VIEWJAIL: speed up + pitch up
MUSIC = ('Ogryzek - AURA (PHONK).mp3', 22.0, -3)
BD = (540, 900, 810)
SEGS = [
    dict(s0=7.3, s1=9.3, cams=[(0, (540, 1060, 810), 0), (7.4, (540, 1020, 700), 1.9)]),
    dict(s0=0.3, s1=6.2, tin='white', cams=[(0, BD, 0), (2.0, (530, 930, 740), 2.4)]),
    dict(s0=4.25, s1=5.45, speed=0.5, tin='whip', cams=[(0, (500, 1080, 600), 0)]),
    dict(s0=22.4, s1=24.8, tin='whip', cams=[(0, (560, 980, 810), 0)]),
]
def events(et):
    L = et(4.867, 1); R = et(4.55, 1)
    return [
        dict(k='text', lines=[[('WAIT', 'black'), ('FOR', 'black'), ('THE', 'black')], [('REPLAY', 'red')]], font='anton', size=112, y=290, shadow=False),
        CTA_B,
        dict(k='sfx', f='shock sfx.mp3', t=0.05, db=-7),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(0.3, 1), db=-9),
        dict(k='circle', at=(490, 570), r=80, ry=1.15, t0=et(0.6, 1), t1=et(2.6, 1)), dict(k='arrow', at=(490, 470), t0=et(0.6, 1), t1=et(2.6, 1), len=120, gap=20),
        dict(k='sfx', f='pop_7e9Is8L.mp3', t=et(0.62, 1), db=-8),
        dict(k='sfx', f='gunreload.mp3', t=R, db=-6, end=True),
        dict(k='flash', c='green', t=L, a=0.5), dict(k='sfx', f='gunshot-finalshot.mp3', t=L, db=-3),
        dict(k='circle', at=(495, 1150), r=95, ry=1.3, t0=L + 0.1, t1=L + 1.2),
        dict(k='replay', t0=et(4.25, 2), t1=et(5.45, 2)), dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(4.25, 2), db=-8),
        dict(k='flash', c='green', t=et(4.867, 2), a=0.45), dict(k='sfx', f='ding sfx.mp3', t=et(4.867, 2), db=-5),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(22.4), db=-9),
    ]
