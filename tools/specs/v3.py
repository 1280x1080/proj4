exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# F4 payoff first - celebration hook, whip back to the throw, celebration again last. Font: Lemon Milk
SRC = '/dev/shm/k/reel1.mp4'; LAYOUT = 'A'
GRADE = dict(c=1.10, s=1.18, hue=-2)
MUSIC = ('Ogryzek - EMPIRE Slowed (Official Visualiser).mp3', 20.0, 3)
AD = (540, 1170, 1500)
SEGS = [
    dict(s0=7.3, s1=9.3, cams=[(0, (540, 1150, 1500), 0), (7.3, (540, 1110, 1350), 2.0)]),
    dict(s0=0.0, s1=6.2, tin='whip', cams=[(0, AD, 0), (2.5, (520, 1140, 1380), 2.5)]),
    dict(s0=9.3, s1=12.3, tin='whip', cams=[(0, (540, 1100, 1380), 0)]),
    dict(s0=18.07, s1=18.9, tin='white', cams=[(0, (540, 1120, 1500), 0)]),
]
def events(et):
    L = et(4.867); R = et(4.55)
    return [
        dict(k='text', lines=[[('ONE', 'red'), ('FINAL', 'white'), ('THROW', 'white')], [('TO', 'white'), ('WIN', 'white'), ('IT', 'white'), ('ALL', 'yellow')]], font='lemon', size=66, stroke=4, sf='black', y=1450),
        CTA_A,
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-4),
        dict(k='arrow', at=(560, 470), t0=0.5, t1=1.9, len=120, gap=20), dict(k='sfx', f='pop_7e9Is8L.mp3', t=0.52, db=-8),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(0.0, 1), db=-8),
        dict(k='text', lines=[[('HERE', 'ty'), ('IT', 'ty'), ('COMES...', 'ty')]], font='bebas', size=100, stroke=4, sf='black', y=1250, t0=et(2.7, 1), t1=R - 0.05, anim='type', cps=12),
        dict(k='sfx', f='typing 2 sfx.mp3', t=et(2.7, 1), db=-10, start=True, dur=1.0, po=0),
        dict(k='circle', at=(490, 570), r=85, ry=1.15, t0=et(1.0, 1), t1=et(2.6, 1)), dict(k='sfx', f='pop_7e9Is8L.mp3', t=et(1.02, 1), db=-8),
        dict(k='sfx', f='gunreload.mp3', t=R, db=-6, end=True),
        dict(k='flash', c='green', t=L, a=0.55), dict(k='sfx', f='gunshot-finalshot.mp3', t=L, db=-3),
        dict(k='pop', text='+10', at=(500, 1060), t0=L + 0.05, t1=L + 0.9, size=90),
        dict(k='punch', t=L, at=(500, 1120), z=1.3, d=1.2),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(9.3), db=-9),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(18.07), db=-9),
    ]
