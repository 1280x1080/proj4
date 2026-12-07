exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# CLIPS: reel1 0.3-6.2 (throw), 7.3-12.3 (celebration), 12.3-13.7 (ref start)
SRC = '/dev/shm/k/reel1.mp4'; LAYOUT = 'B'
GRADE = dict(c=1.07, s=1.16, hue=2)
MUSIC = ('FUNK ABNORMAL (Slowed) - DJ V12.mp3', 34.0, -3)
BD = (540, 900, 810)
SEGS = [
    dict(s0=0.3, s1=6.2, cams=[(0, BD, 0), (2.0, (530, 930, 740), 2.4)]),
    dict(s0=7.3, s1=12.3, tin='whip', cams=[(0, (540, 1060, 810), 0), (7.4, (540, 1020, 700), 4.5)]),
    dict(s0=12.3, s1=13.7, tin='white', cams=[(0, BD, 0)]),
]
def events(et):
    L = et(4.867); R = et(4.55)
    return [
        dict(k='text', lines=[[('POV:', 'blue'), ('YOU', 'blue'), ('JUST', 'blue'), ('HIT', 'blue'), ('THE', 'blue')], [('SHOT', 'green'), ('OF', 'green'), ('YOUR', 'green'), ('LIFE', 'green')]], font='mont_xbi', size=70, stroke=2, sf=(10, 30, 60), y=345),
        CTA_B,
        dict(k='sfx', f='ding sfx.mp3', t=0.25, db=-4),
        dict(k='circle', at=(490, 560), r=80, ry=1.15, t0=0.35, t1=2.2), dict(k='arrow', at=(490, 470), t0=0.35, t1=2.2, len=120, gap=20),
        dict(k='sfx', f='pop_7e9Is8L.mp3', t=0.4, db=-8),
        dict(k='text', lines=[[('WAIT', 'red'), ('FOR', 'red'), ('IT.....', 'red')]], font='bebas', size=96, y=480, shadow=False, t0=2.4, t1=R - 0.1, anim='type', cps=12),
        dict(k='sfx', f='typing 2 sfx.mp3', t=2.4, db=-10, start=True, dur=1.0, po=0),
        dict(k='sfx', f='gunreload.mp3', t=R, db=-6, end=True),
        dict(k='flash', c='green', t=L, a=0.55), dict(k='sfx', f='gunshot-finalshot.mp3', t=L, db=-3),
        dict(k='punch', t=L, at=(500, 1120), z=1.3, d=1.3),
        dict(k='circle', at=(495, 1150), r=95, ry=1.3, t0=L + 0.1, t1=L + 1.3),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(7.3), db=-8),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(12.3), db=-9),
        dict(k='text', lines=[[('T-NOBBER', 'dlime'), ('=', 'black'), ('+10', 'dlime')]], font='mont_blk', size=70, stroke=0, y=480, shadow=False, t0=et(12.35), t1=et(13.68), anim='pop'),
        dict(k='sfx', f='correct sfx.mp3', t=et(12.4), db=-6),
    ]
