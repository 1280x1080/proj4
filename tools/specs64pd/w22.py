exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# reel2 in order: red throw (0-4.4) -> blue throw (4.4-9.13) -> shirt rip (9.25-11.2). Font: Anton
SRC = '/dev/shm/k/reel2.mp4'; LAYOUT = 'A'
INTRO_DY = 260
GRADE = dict(c=1.08, s=1.16, hue=3)
SPD, PITCH = 1.06, 1.12   # ANTI VIEWJAIL: speed up + pitch up
MUSIC = ('MONTAGEM ALQUIMIA (SLOWED).mp3', 30.0, 3)
AD = (540, 1170, 1500)
SEGS = [
    dict(s0=0.0, s1=9.13, cams=[(0, AD, 0), (1.2, (500, 1140, 1350), 1.4), (4.4, AD, 0.4), (4.6, (520, 1140, 1350), 0.9)]),
    dict(s0=9.25, s1=11.2, tin='whip', cams=[(0, (540, 960, 1500), 0), (9.4, (540, 900, 1250), 1.7)]),
]
def events(et):
    L1 = et(2.967); L2 = et(5.533)
    return [
        dict(k='text', lines=[[('THIS', 'white'), ('IS', 'white'), ('WHY', 'white')], [('POPDARTS', 'lime'), ('IS', 'white'), ('HYPE', 'red')]], font='anton', size=98, stroke=4, sf='black', y=1440),
        CTA_A,
        dict(k='sfx', f='pop_7e9Is8L.mp3', t=0.1, db=-8),
        dict(k='flash', c='green', t=L1, a=0.5), dict(k='sfx', f='gunshot-finalshot.mp3', t=L1, db=-4),
        dict(k='circle', at=(400, 1130), r=85, ry=1.4, t0=L1 + 0.05, t1=L1 + 1.0),
        dict(k='flash', c='green', t=L2, a=0.55), dict(k='sfx', f='gunshot-finalshot.mp3', t=L2, db=-3),
        dict(k='punch', t=L2, at=(480, 1130), z=1.3, d=1.1),
        dict(k='circle', at=(482, 1140), r=90, ry=1.35, t0=L2 + 0.1, t1=L2 + 1.2),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(9.25), db=-8), dict(k='sfx', f='shock sfx.mp3', t=et(9.4), db=-6),
    ]
