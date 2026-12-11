exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# NEW footage (WCW 2026 ESPN show 10:26-11:00): B. Slaymaker needs to stick darts to win, not close enough -> overhead board -> Cat Head Dad interview. 3:4 window
SRC = '/dev/shm/k/p4.mp4'; LAYOUT = 'C'
GRADE = dict(c=1.1, s=1.15, hue=1)
SPD, PITCH = 1.06, 1.12   # ANTI VIEWJAIL: speed up + pitch up
MUSIC = ('Ts Pmo.mp3', 20.0, -3)
SEGS = [
    dict(s0=11.4, s1=17.4, cams=[(0, (930, 470, 720), 0), (12.2, (980, 540, 600), 0.8), (15.0, (950, 480, 700), 0.8)]),
    dict(s0=25.0, s1=33.0, tin='whip', cams=[(0, (800, 600, 1080), 0), (27.0, (760, 560, 900), 2.5)]),
]
def events(et):
    return [
        dict(k='text', lines=[[('HE', 'black'), ('HAD', 'black'), ('TO', 'black'), ('STICK', 'red'), ('IT', 'black')], [('TO', 'black'), ('WIN', 'dlime')]], font='mont_xbi', size=82, y=120, shadow=False),
        CTA_C,
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-4),
        dict(k='arrow', at=(1040, 330), t0=0.3, t1=1.6, len=110, gap=60), dict(k='sfx', f='pop_7e9Is8L.mp3', t=0.32, db=-8),
        dict(k='sfx', f='sudden-suspense-sound-effect.mp3', t=et(13.5), db=-10, start=True),
        dict(k='flash', c='red', t=et(16.2), d=0.3, a=0.5), dict(k='sfx', f='fahhh sfx.mp3', t=et(16.2), db=-5),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(25.0), db=-9), dict(k='flash', c='green', t=et(25.1), a=0.4), dict(k='sfx', f='correct sfx.mp3', t=et(25.1), db=-6),
    ]
