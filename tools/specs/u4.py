exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# CLIPS: reel1 13.7-18.07 (ref measuring), 18.07-24.67 (wide angle reaction), 24.67-28.1 (crowd)
SRC = '/dev/shm/k/reel1.mp4'; LAYOUT = 'A'
GRADE = dict(c=1.10, s=1.18, hue=-2)
MUSIC = ('Sentamento Agressivo.mp3', 56.0, -3)
AD = (540, 1170, 1500)
SEGS = [
    dict(s0=13.7, s1=18.07, cams=[(0, (540, 1150, 1500), 0), (14.5, (510, 1100, 1250), 2.5)]),
    dict(s0=18.07, s1=24.67, tin='whip', cams=[(0, (540, 1120, 1500), 0), (19.0, (560, 1080, 1250), 4.0)]),
    dict(s0=24.67, s1=28.1, tin='white', cams=[(0, AD, 0)]),
]
def events(et):
    return [
        dict(k='text', lines=[[('THE', 'white'), ('REF', 'yellow'), ('HAD', 'white'), ('TO', 'white')], [('MEASURE', 'white'), ('THIS', 'white'), ('ONE', 'red')]], font='lemon', size=64, stroke=4, sf='black', y=1460),
        CTA_A,
        dict(k='sfx', f='ding sfx.mp3', t=0.25, db=-4),
        dict(k='text', lines=[[('IS', 'ty'), ('IT', 'ty'), ('IN...?', 'ty')]], font='bebas', size=100, stroke=4, sf='black', y=1250, t0=0.4, t1=2.2, anim='type', cps=10),
        dict(k='sfx', f='typing 2 sfx.mp3', t=0.4, db=-10, start=True, dur=1.0, po=0),
        dict(k='sfx', f='riser sfx.mp3', t=et(16.2), db=-10, end=True),
        dict(k='flash', c='green', t=et(16.2), a=0.45), dict(k='sfx', f='correct sfx.mp3', t=et(16.2), db=-5),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(18.07), db=-8),
        dict(k='text', lines=[[('THE', 'white'), ('WHOLE', 'white'), ('ARENA', 'yellow')], [('LOST', 'white'), ('IT', 'red')]], font='anton', size=84, stroke=4, sf='black', y=1080, t0=et(18.2), t1=et(21.5), anim='pop'),
        dict(k='sfx', f='pop_7e9Is8L.mp3', t=et(18.22), db=-8),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(24.67), db=-9),
    ]
