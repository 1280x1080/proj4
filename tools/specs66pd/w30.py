exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# NEW footage (WCW 2026 ESPN show 17:58-18:38): Mr. G's dart lands 13.5 -> ref measures from above -> crowd chants -> "back from the dead"
SRC = '/dev/shm/k/m2.mp4'; LAYOUT = 'B'
GRADE = dict(c=1.12, s=1.15, hue=1)
SPD, PITCH = 1.06, 1.12   # ANTI VIEWJAIL: speed up + pitch up
MUSIC = ('Ogryzek - AURA (PHONK).mp3', 20.0, -3)
W0 = (900, 470, 600)
SEGS = [
    dict(s0=11.6, s1=14.4, cams=[(0, W0, 0), (12.6, (980, 520, 470), 0.8)]),
    dict(s0=13.2, s1=14.0, speed=0.5, tin='white', cams=[(0, (1060, 620, 330), 0)]),
    dict(s0=27.0, s1=34.6, tin='whip', cams=[(0, (1000, 540, 1000), 0), (28.5, (1000, 520, 760), 2.5)]),
    dict(s0=38.6, s1=39.3, tin='whip', cams=[(0, (900, 560, 900), 0)]),
]
def events(et):
    L = et(13.5, 0)
    return [
        dict(k='text', lines=[[('THE', 'black'), ('REF', 'black'), ('HAD', 'black'), ('TO', 'black')], [('MEASURE', 'red'), ('THIS', 'black'), ('ONE', 'dlime')]], font='mont_xbi', size=78, y=300, shadow=False),
        CTA_B,
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-4),
        dict(k='arrow', at=(780, 360), t0=0.3, t1=1.4, len=110, gap=60), dict(k='sfx', f='pop_7e9Is8L.mp3', t=0.32, db=-8),
        dict(k='flash', c='green', t=L, a=0.5), dict(k='sfx', f='gunshot-finalshot.mp3', t=L, db=-3),
        dict(k='punch', t=L, at=(1065, 650), z=1.25, d=0.9),
        dict(k='replay', t0=et(13.2, 1), t1=et(14.0, 1)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(13.2, 1), db=-9),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(27.0), db=-8),
        dict(k='sfx', f='sudden-suspense-sound-effect.mp3', t=et(27.2), db=-10, start=True),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(38.6), db=-9),
    ]
