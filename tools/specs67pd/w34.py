exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# NEW footage (WCW 2026 ESPN show 35:38-36:05): host asks Mr. T for push-ups for the fans -> both do push-ups -> crowd. 3:4 window
SRC = '/dev/shm/k/p2.mp4'; LAYOUT = 'C'
GRADE = dict(c=1.08, s=1.15, hue=-1)
SPD, PITCH = 1.06, 1.12   # ANTI VIEWJAIL: speed up + pitch up
MUSIC = ('FUNK ABNORMAL (Slowed) - DJ V12.mp3', 20.0, -3)
SEGS = [
    dict(s0=4.8, s1=11.9, cams=[(0, (740, 540, 1080), 0), (8.0, (760, 500, 860), 2.5)]),
    dict(s0=13.0, s1=18.6, tin='whip', cams=[(0, (900, 600, 1080), 0), (14.6, (820, 560, 1000), 1.5)]),
    dict(s0=19.0, s1=25.0, tin='whip', cams=[(0, (900, 540, 1080), 0), (22.5, (880, 520, 960), 1.5)]),
]
def events(et):
    return [
        dict(k='text', lines=[[('THEY', 'black'), ('DID', 'black'), ('PUSH-UPS', 'red')], [('FOR', 'black'), ('THE', 'black'), ('FANS', 'dlime')]], font='mont_xbi', size=80, y=120, shadow=False),
        CTA_C,
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-4),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(13.0), db=-8),
        dict(k='flash', c='green', t=et(13.3), a=0.45), dict(k='sfx', f='fahhh sfx.mp3', t=et(13.3), db=-6),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(19.0), db=-9), dict(k='sfx', f='correct sfx.mp3', t=et(19.2), db=-7),
    ]
