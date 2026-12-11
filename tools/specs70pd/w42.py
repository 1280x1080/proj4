exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# NEW footage (WCW 2026 ESPN 27:05-27:40): players explain what landing a T-Nobber feels like + celebrations. 3:4 (layout C)
SRC = '/dev/shm/k/t2.mp4'; LAYOUT = 'C'
GRADE = dict(c=1.1, s=1.15, hue=1)
SPD, PITCH = 1.06, 1.12
MUSIC = ('One Piece OST - Mother Sea (First Part) [Extended Version] [o231fOo8cNg] start from 0.50.mp3', 0.0, -7)
C = (960, 540, 1080)
SEGS = [
    dict(s0=6.8, s1=12.9, cams=[(0, (900, 540, 1080), 0), (9.6, (1180, 560, 1080), 0)]),
    dict(s0=17.0, s1=20.0, tin='whip', cams=[(0, C, 0)]),
    dict(s0=25.0, s1=35.0, tin='whip', cams=[(0, C, 0), (27.0, (1000, 540, 1080), 0)]),
    dict(s0=37.6, s1=42.8, tin='whip', cams=[(0, (1100, 560, 1080), 0), (40.6, (900, 540, 1080), 0)]),
]
def events(et):
    return [
        dict(k='text', lines=[[('WHAT', 'black'), ('A', 'black'), ('T-NOBBER', 'dlime')], [('REALLY', 'black'), ('FEELS', 'red'), ('LIKE', 'black')]], font='mont_xbi', size=78, y=120, shadow=False),
        CTA_C,
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=0.05, db=-8),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(17.0, 1), db=-8),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(25.0, 2), db=-9),
        dict(k='flash', c='green', t=et(27.0, 2), a=0.4), dict(k='sfx', f='money sfx.mp3', t=et(27.0, 2), db=-7),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(37.6, 3), db=-8),
        dict(k='flash', c='green', t=et(40.3, 3), a=0.4), dict(k='sfx', f='ding sfx.mp3', t=et(40.3, 3), db=-6),
    ]
