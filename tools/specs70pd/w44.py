exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# NEW footage (WCW 2026 ESPN 22:48-23:07): "the double-doying", the commentator's favorite shot. 3:4 (layout C)
SRC = '/dev/shm/k/t1.mp4'; LAYOUT = 'C'
GRADE = dict(c=1.1, s=1.15, hue=1)
SPD, PITCH = 1.06, 1.12
MUSIC = ('MONTAGEM ALQUIMIA (SLOWED).mp3', 0.0, -5)
W = (980, 560, 1000)
SEGS = [
    dict(s0=3.8, s1=9.6, cams=[(0, W, 0)]),
    dict(s0=8.6, s1=9.5, speed=0.5, tin='white', cams=[(0, (1080, 680, 460), 0)]),
    dict(s0=9.6, s1=18.4, tin='whip', cams=[(0, W, 0)]),
    dict(s0=19.0, s1=23.0, tin='whip', cams=[(0, (870, 540, 1080), 0)]),
]
def events(et):
    return [
        dict(k='text', lines=[[('THE', 'black'), ('COMMENTATORS', 'black')], [('FAVORITE', 'red'), ('SHOT', 'dlime')]], font='mont_xbi', size=78, y=120, shadow=False),
        CTA_C,
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=0.05, db=-8),
        dict(k='sfx', f='riser sfx.mp3', t=et(9.1) - 1.0, db=-10, end=True),
        dict(k='flash', c='green', t=et(9.1), a=0.45), dict(k='sfx', f='pop_7e9Is8L.mp3', t=et(9.1), db=-7),
        dict(k='replay', t0=et(8.6, 1), t1=et(9.5, 1)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(8.6, 1), db=-9),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(9.6, 2), db=-8),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(19.0, 3), db=-8),
    ]
