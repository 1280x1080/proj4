exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# reel2: red throw (0-4.4) -> slow-mo land -> score (11.3-13.2) -> wide celebration (14.07-17.1). Font: Lemon Milk
SRC = '/dev/shm/k/reel2.mp4'; LAYOUT = 'A'
INTRO_DY = 260
GRADE = dict(c=1.08, s=1.14, hue=-2)
SPD, PITCH = 1.06, 1.12   # ANTI VIEWJAIL: speed up + pitch up
MUSIC = ('MONTAGEM ALQUIMIA (SLOWED).mp3', 50.0, 3)
AD = (540, 1170, 1500)
SEGS = [
    dict(s0=0.0, s1=4.4, cams=[(0, AD, 0), (1.2, (500, 1140, 1350), 1.4)]),
    dict(s0=2.5, s1=3.5, speed=0.5, tin='white', cams=[(0, (420, 1110, 640), 0)]),
    dict(s0=11.3, s1=13.2, tin='whip', cams=[(0, (540, 1000, 1500), 0)]),
    dict(s0=14.07, s1=17.1, tin='whip', cams=[(0, (540, 1120, 1500), 0), (14.2, (540, 1080, 1300), 2.8)]),
]
def events(et):
    L = et(2.967, 0)
    return [
        dict(k='text', lines=[[('WHAT', 'white'), ('WOULD', 'white'), ('YOU', 'white')], [('DO', 'white'), ('FOR', 'white'), ('25,000$?', 'lime')]], font='lemon', size=68, stroke=4, sf='black', y=1440),
        CTA_A,
        dict(k='sfx', f='money sfx.mp3', t=0.05, db=-6),
        dict(k='arrow', at=(754, 560), t0=0.3, t1=2.2, len=120, gap=15), dict(k='sfx', f='pop_7e9Is8L.mp3', t=0.32, db=-8),
        dict(k='flash', c='green', t=L, a=0.55), dict(k='sfx', f='gunshot-finalshot.mp3', t=L, db=-3),
        dict(k='punch', t=L, at=(420, 1130), z=1.3, d=1.1),
        dict(k='circle', at=(400, 1130), r=85, ry=1.4, t0=L + 0.05, t1=L + 1.1),
        dict(k='replay', t0=et(2.5, 1), t1=et(3.5, 1)), dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(2.5, 1), db=-9),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(11.3), db=-8), dict(k='sfx', f='correct sfx.mp3', t=et(11.45), db=-6),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(14.07), db=-9),
    ]
