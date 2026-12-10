exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# NEW footage (WCW 2026 ESPN show 22:48-23:52): Dorman's dart lands 52.05 and wiggles on the board -> slow-mo -> crowd
SRC = '/dev/shm/k/m1.mp4'; LAYOUT = 'B'
GRADE = dict(c=1.12, s=1.15, hue=-1)
SPD, PITCH = 1.06, 1.12   # ANTI VIEWJAIL: speed up + pitch up
MUSIC = ('MONTAGEM ALQUIMIA (SLOWED).mp3', 0.0, -2)
W0 = (930, 470, 600)
SEGS = [
    dict(s0=49.6, s1=55.4, cams=[(0, W0, 0), (51.2, (960, 540, 460), 0.8)]),
    dict(s0=51.9, s1=53.3, speed=0.5, tin='white', cams=[(0, (970, 610, 330), 0)]),
    dict(s0=55.4, s1=57.6, tin='whip', cams=[(0, (930, 450, 700), 0)]),
]
def events(et):
    L = et(52.05, 0)
    return [
        dict(k='text', lines=[[('WAIT', 'black'), ('FOR', 'black'), ('THE', 'black')], [('WIGGLE', 'red')]], font='mont_xbi', size=86, y=300, shadow=False),
        CTA_B,
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-4),
        dict(k='arrow', at=(1065, 360), t0=0.3, t1=1.8, len=110, gap=60), dict(k='sfx', f='pop_7e9Is8L.mp3', t=0.32, db=-8),
        dict(k='sfx', f='riser sfx.mp3', t=L - 1.2, db=-10, end=True),
        dict(k='flash', c='green', t=L, a=0.55), dict(k='sfx', f='gunshot-finalshot.mp3', t=L, db=-3),
        dict(k='punch', t=L, at=(970, 640), z=1.3, d=1.4),
        dict(k='replay', t0=et(51.9, 1), t1=et(53.3, 1)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(51.9, 1), db=-9),
        dict(k='pop', text='WIGGLE', at=(970, 610), t0=et(52.2, 1), t1=et(53.3, 1), c='lime', size=64, dy=120),
        dict(k='sfx', f='correct sfx.mp3', t=et(52.2, 1), db=-6),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(55.4), db=-8),
    ]
