exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# NEW footage (WCW 2026 ESPN 3:23-3:47): opening ceremony, whole crowd throws, "not one dart was in the neighborhood". 3:4 (layout C)
SRC = '/dev/shm/k/s3.mp4'; LAYOUT = 'C'
GRADE = dict(c=1.1, s=1.15, hue=1)
SPD, PITCH = 1.06, 1.12
MUSIC = ('Let Me Know on Melodica - Meme Sound Effect [l-YqEViY_xE].mp3', 0.0, -6)
H = (1000, 540, 1080)
SEGS = [
    dict(s0=6.9, s1=14.6, cams=[(0, H, 0)]),
    dict(s0=15.0, s1=23.6, tin='whip', cams=[(0, (1200, 560, 1000), 0)]),
    dict(s0=23.9, s1=31.2, tin='whip', cams=[(0, H, 0)]),
]
def events(et):
    return [
        dict(k='text', lines=[[('THE', 'black'), ('WHOLE', 'black'), ('CROWD', 'red')], [('THREW', 'black'), ('AT', 'black'), ('ONCE', 'dlime')]], font='mont_xbi', size=80, y=120, shadow=False),
        CTA_C,
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=0.05, db=-8),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(15.0, 1), db=-8),
        dict(k='sfx', f='riser sfx.mp3', t=et(19.8, 1) - 1.0, db=-10, end=True),
        dict(k='punch', t=et(19.8, 1), at=(1200, 560), z=1.15, d=0.7),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(23.9, 2), db=-9),
        dict(k='flash', c='red', t=et(25.9, 2), d=0.25, a=0.5), dict(k='sfx', f='fahhh sfx.mp3', t=et(25.9, 2), db=-5),
    ]
