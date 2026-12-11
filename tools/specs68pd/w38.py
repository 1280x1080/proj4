exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# NEW footage (WCW 2026 ESPN 38:02-38:44): Slaymaker keeps adding points vs Cat Head Kid. 3:4 (layout C)
SRC = '/dev/shm/k/s2.mp4'; LAYOUT = 'C'
GRADE = dict(c=1.1, s=1.15, hue=1)
SPD, PITCH = 1.06, 1.12
MUSIC = ('QKThr [9wCfNFmpL1s] start from 0.75.mp3', 0.0, -4)
B = (1240, 500, 940)
SEGS = [
    dict(s0=2.0, s1=6.6, cams=[(0, B, 0)]),
    dict(s0=5.7, s1=6.5, speed=0.5, tin='white', cams=[(0, (1235, 500, 480), 0)]),
    dict(s0=6.6, s1=10.6, tin='whip', cams=[(0, B, 0), (8.55, (380, 740, 430), 0)]),
    dict(s0=33.4, s1=43.6, tin='whip', cams=[(0, (980, 560, 1080), 0)]),
]
def events(et):
    return [
        dict(k='text', lines=[[('HE', 'black'), ('JUST', 'black'), ('KEPT', 'black')], [('STACKING', 'red'), ('POINTS', 'dlime')]], font='mont_xbi', size=80, y=120, shadow=False),
        CTA_C,
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=0.05, db=-8),
        dict(k='sfx', f='pop_7e9Is8L.mp3', t=et(3.6), db=-9),
        dict(k='flash', c='green', t=et(6.05), a=0.45), dict(k='sfx', f='ding sfx.mp3', t=et(6.05), db=-6),
        dict(k='replay', t0=et(5.7, 1), t1=et(6.5, 1)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(5.7, 1), db=-9),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(6.6, 2), db=-8),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(8.55, 2), db=-9),
        dict(k='punch', t=et(8.9, 2), at=(380, 740), z=1.15, d=0.6), dict(k='sfx', f='correct sfx.mp3', t=et(8.9, 2), db=-6),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(33.4, 3), db=-8),
        dict(k='flash', c='green', t=et(42.2, 3), a=0.4), dict(k='sfx', f='money sfx.mp3', t=et(42.2, 3), db=-7),
    ]
