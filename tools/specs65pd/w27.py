exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# NEW footage (WCW 2026 ESPN show 33:08-33:37): tower shot on the overhead cam -> crowd gets Mr. T to do push-ups -> laughs
SRC = '/dev/shm/k/n3.mp4'; LAYOUT = 'B'
GRADE = dict(c=1.1, s=1.15, hue=0)
SPD, PITCH = 1.06, 1.12   # ANTI VIEWJAIL: speed up + pitch up
MUSIC = ('FUNK ABNORMAL (Slowed) - DJ V12.mp3', 0.0, -2)
SEGS = [
    dict(s0=4.0, s1=7.15, cams=[(0, (1120, 540, 1000), 0), (5.0, (1120, 470, 700), 1.6)]),
    dict(s0=8.9, s1=10.4, tin='whip', cams=[(0, (720, 540, 560), 0)]),
    dict(s0=10.5, s1=14.0, tin='whip', cams=[(0, (960, 560, 1000), 0), (11.5, (980, 520, 860), 2.0)]),
]
def events(et):
    return [
        dict(k='text', lines=[[('HE', 'black'), ('DID', 'black'), ('PUSH-UPS', 'red')], [('IN', 'black'), ('THE', 'black'), ('MIDDLE', 'black'), ('OF', 'black'), ('A', 'black'), ('MATCH', 'dlime')]], font='mont_xbi', size=70, y=300, shadow=False),
        CTA_B,
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-4),
        dict(k='circle', at=(1265, 465), r=80, ry=1.1, t0=0.5, t1=2.2), dict(k='sfx', f='pop_7e9Is8L.mp3', t=0.52, db=-8),
        dict(k='pop', text='TOWER SHOT', at=(1265, 465), t0=0.6, t1=2.2, c='lime', size=60, dy=130),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(8.9), db=-8),
        dict(k='flash', c='green', t=et(9.1), a=0.5), dict(k='sfx', f='fahhh sfx.mp3', t=et(9.1), db=-5),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(10.5), db=-9),
    ]
