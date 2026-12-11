exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# NEW footage (WCW 2026 ESPN 36:36-36:51): "Oh, the gun show" - players flex before the semifinal. 3:4 (layout C)
SRC = '/dev/shm/k/t3.mp4'; LAYOUT = 'C'
GRADE = dict(c=1.1, s=1.15, hue=1)
SPD, PITCH = 1.06, 1.12
MUSIC = ('Sentamento Agressivo.mp3', 0.0, -6)
SEGS = [
    dict(s0=8.0, s1=23.0, cams=[(0, (960, 540, 1080), 0), (9.4, (470, 560, 980), 0.5), (12.3, (1180, 560, 980), 0.5), (14.0, (500, 560, 980), 0.5),
                                 (18.9, (1150, 560, 980), 0.5), (21.6, (900, 540, 1080), 0.5)]),
]
def events(et):
    return [
        dict(k='text', lines=[[('THEY', 'black'), ('STARTED', 'black'), ('A', 'black')], [('GUN', 'red'), ('SHOW', 'red'), ('MID', 'black'), ('MATCH', 'black')]], font='mont_xbi', size=76, y=120, shadow=False),
        CTA_C,
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=0.05, db=-8),
        dict(k='punch', t=et(9.7), at=(470, 560), z=1.15, d=0.7), dict(k='sfx', f='correct sfx.mp3', t=et(9.7), db=-7),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(12.3), db=-10),
        dict(k='flash', c='green', t=et(14.4), a=0.35), dict(k='sfx', f='ding sfx.mp3', t=et(14.4), db=-7),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(18.9), db=-10),
        dict(k='sfx', f='fahhh sfx.mp3', t=et(20.0), db=-6),
    ]
