exec(open('/tmp/claude-0/s/873993270388/scratchpad/specs/pd_common.py').read())
# NEW footage (WCW 2026 ESPN show 43:35-44:45): split screen, both players' faces + overhead board, darts land one after another
SRC = '/dev/shm/k/m3.mp4'; LAYOUT = 'B'
GRADE = dict(c=1.08, s=1.14, hue=1)
SPD, PITCH = 1.06, 1.12   # ANTI VIEWJAIL: speed up + pitch up
MUSIC = ('Sentamento Agressivo.mp3', 30.0, -2)
SC = (1100, 540, 1080)
SEGS = [
    dict(s0=26.2, s1=31.0, cams=[(0, SC, 0), (27.0, (1150, 520, 900), 1.5)]),
    dict(s0=31.0, s1=36.6, tin='whip', cams=[(0, SC, 0), (32.0, (1150, 520, 900), 1.5)]),
]
def events(et):
    return [
        dict(k='text', lines=[[('KID', 'black'), ('VS', 'red'), ('MR.', 'black'), ('T', 'black')], [('FROM', 'black'), ('ABOVE', 'dlime')]], font='mont_xbi', size=84, y=300, shadow=False),
        CTA_B,
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-4),
        dict(k='sfx', f='swoosh-sound-effects.mp3', t=et(31.0), db=-8),
        dict(k='flash', c='green', t=et(35.0), a=0.45), dict(k='sfx', f='shock sfx.mp3', t=et(35.0), db=-6),
    ]
