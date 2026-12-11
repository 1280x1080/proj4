exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# NEW footage (WCW 2026 ESPN 47:20-47:52): Slaymaker's championship T-Nobber close-up, celebration, trophy. 3:4 (layout C)
SRC = '/dev/shm/k/t4.mp4'; LAYOUT = 'C'
GRADE = dict(c=1.1, s=1.15, hue=1)
SPD, PITCH = 1.06, 1.12
MUSIC = ('Ogryzek - AURA (PHONK).mp3', 0.0, -4)
SEGS = [
    dict(s0=6.0, s1=9.5, cams=[(0, (960, 560, 1000), 0)]),
    dict(s0=13.0, s1=15.9, tin='white', cams=[(0, (760, 640, 820), 0)]),
    dict(s0=16.0, s1=19.8, tin='whip', cams=[(0, (480, 560, 1080), 0), (17.6, (1000, 560, 1080), 0.5)]),
    dict(s0=32.0, s1=38.4, tin='whip', cams=[(0, (520, 540, 1080), 0), (35.3, (860, 520, 1080), 0.4), (36.6, (560, 540, 1080), 0.4)]),
]
def events(et):
    L = et(14.9, 1)
    return [
        dict(k='text', lines=[[('THE', 'black'), ('TITLE', 'black'), ('WAS', 'black'), ('WON', 'black')], [('ON', 'black'), ('A', 'black'), ('T-NOBBER', 'dlime')]], font='mont_xbi', size=74, y=120, shadow=False),
        CTA_C,
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=0.05, db=-8),
        dict(k='sfx', f='swoosh-sound-effects (1).mp3', t=et(13.0, 1), db=-9),
        dict(k='sfx', f='riser sfx.mp3', t=L - 1.2, db=-10, end=True),
        dict(k='flash', c='green', t=L, a=0.55), dict(k='sfx', f='ding sfx.mp3', t=L, db=-4),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(16.0, 2), db=-8),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(32.0, 3), db=-8),
        dict(k='flash', c='green', t=et(36.0, 3), a=0.35), dict(k='sfx', f='correct sfx.mp3', t=et(36.0, 3), db=-6),
    ]
