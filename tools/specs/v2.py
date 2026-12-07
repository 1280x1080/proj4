exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# F3 versus turns - reel2 red + blue throws back to back, celebration last. Font: Anton
SRC = '/dev/shm/k/reel2.mp4'; LAYOUT = 'A'
GRADE = dict(c=1.09, s=1.12, hue=-3)
MUSIC = ('Ogryzek - AURA (PHONK).mp3', 22.0, 3)
AD = (540, 1170, 1500)
SEGS = [
    dict(s0=0.0, s1=9.13, cams=[(0, AD, 0), (3.6, (520, 1130, 1350), 1.4)]),
    dict(s0=12.43, s1=14.07, tin='whip', cams=[(0, (540, 1120, 1500), 0)]),
    dict(s0=14.07, s1=15.6, tin='white', cams=[(0, AD, 0)]),
]
def events(et):
    L1 = et(2.967); L2 = et(5.533)
    return [
        dict(k='text', lines=[[('WHO', 'white'), ('WINS', 'yellow'), ('THE', 'white')], [('THROW-OFF?!', 'red')]], font='anton', size=104, stroke=4, sf='black', y=1440),
        CTA_A,
        dict(k='sfx', f='akward sfx.mp3', t=0.0, db=-5),
        dict(k='text', lines=[[("RED'S", 'red'), ('TURN!', 'white')]], font='anton', size=84, stroke=4, sf='black', y=1090, t0=0.5, t1=L1 + 0.6, anim='pop'),
        dict(k='arrow', at=(754, 580), t0=0.5, t1=1.8, len=130, gap=20), dict(k='sfx', f='pop_7e9Is8L.mp3', t=0.52, db=-8),
        dict(k='sfx', f='gunreload.mp3', t=et(2.65), db=-7, end=True),
        dict(k='flash', c='green', t=L1, a=0.35), dict(k='sfx', f='ding sfx.mp3', t=L1, db=-5),
        dict(k='circle', at=(400, 1130), r=80, ry=1.4, t0=L1 + 0.05, t1=L1 + 1.0),
        dict(k='text', lines=[[("BLUE'S", 'blue'), ('TURN!', 'white')]], font='anton', size=84, stroke=4, sf='black', y=1090, t0=et(3.9), t1=L2 + 0.4, anim='pop'),
        dict(k='arrow', at=(490, 590), t0=et(3.9), t1=et(5.0), len=130, gap=20), dict(k='sfx', f='pop_7e9Is8L.mp3', t=et(3.92), db=-8),
        dict(k='sfx', f='gunreload.mp3', t=et(5.2), db=-6, end=True),
        dict(k='flash', c='green', t=L2, a=0.6), dict(k='sfx', f='gunshot-finalshot.mp3', t=L2, db=-3),
        dict(k='punch', t=L2, at=(480, 1130), z=1.35, d=1.4),
        dict(k='pop', text='+10', at=(480, 1060), t0=L2 + 0.05, t1=L2 + 0.6, size=90),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(12.43), db=-8),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(14.07), db=-9),
    ]
