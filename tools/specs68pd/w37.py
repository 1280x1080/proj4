exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# NEW footage (WCW 2026 ESPN 44:28-44:42): Slaymaker's dart lands right next to the target, "Get out of here". 3:4 (layout C)
SRC = '/dev/shm/k/s1.mp4'; LAYOUT = 'C'
GRADE = dict(c=1.1, s=1.15, hue=1)
SPD, PITCH = 1.06, 1.12
MUSIC = ('FUNK ABNORMAL (Slowed) - DJ V12.mp3', 0.0, -4)
B = (1240, 500, 900)
SEGS = [
    dict(s0=7.6, s1=14.9, cams=[(0, B, 0), (11.0, (1240, 520, 760), 0.6)]),
    dict(s0=13.75, s1=14.6, speed=0.5, tin='white', cams=[(0, (1235, 515, 440), 0)]),
    dict(s0=14.9, s1=20.3, tin='whip', cams=[(0, B, 0), (16.95, (870, 540, 1080), 0)]),
]
def events(et):
    L = et(14.1)
    return [
        dict(k='text', lines=[[('THEY', 'black'), ('COULD', 'black'), ('NOT', 'red')], [('BELIEVE', 'black'), ('THIS', 'dlime'), ('ONE', 'black')]], font='mont_xbi', size=78, y=120, shadow=False),
        CTA_C,
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=0.05, db=-8),
        dict(k='sfx', f='pop_7e9Is8L.mp3', t=et(11.3), db=-8),
        dict(k='sfx', f='riser sfx.mp3', t=L - 1.2, db=-10, end=True),
        dict(k='flash', c='green', t=L, a=0.5), dict(k='sfx', f='ding sfx.mp3', t=L, db=-5),
        dict(k='punch', t=L, at=(1240, 500), z=1.2, d=0.7),
        dict(k='replay', t0=et(13.75, 1), t1=et(14.6, 1)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(13.75, 1), db=-9),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(14.9, 2), db=-8),
        dict(k='sfx', f='shock sfx.mp3', t=et(15.7, 2), db=-5),
    ]
