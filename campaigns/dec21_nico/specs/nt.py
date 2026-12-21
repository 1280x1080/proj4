S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/nt.mkv'; WORDS = S + '/nico/clips/nt.json'
O = 550.0
def r(t): return round(t - O, 3)
CAP_Y = 1300
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 58
TITLE = ['She ate *MEAT* for $250', 'and never got paid {1f62d}{1f64f}']
WM = (S + '/nico/wm.png', 540, 1580, 330)
WORDFIX = {}
SEED = 21; SPD, PITCH = 1.05, 1.07; SWOOSH = True
GRADE = dict(c=1.06, s=1.10, warm=0.0)
MUSIC = ('joyful - chess (slowed).mp3', 0.0, -13)
def C(cx, h=900, cy=470): return (cx, cy, h)   # crop above Nico's burned-in subtitles (y>930)
SEGS = [
    dict(s0=r(659.60), s1=r(664.50), cams=[(0, C(960), 0)]),
    dict(s0=r(553.60), s1=r(556.50), cams=[(0, C(960), 0)]),
    dict(s0=r(593.50), s1=r(595.00), cams=[(0, C(960), 0)]),
    dict(s0=r(562.75), s1=r(563.95), cams=[(0, C(960), 0)]),
    dict(s0=r(605.95), s1=r(609.35), cams=[(0, C(960), 0)]),
    dict(s0=r(636.10), s1=r(644.00), cams=[(0, C(960), 0)]),
    dict(s0=r(648.00), s1=r(658.30), cams=[(0, C(960), 0)]),
    dict(s0=r(667.35), s1=r(673.55), cams=[(0, C(960), 0)]),
    dict(s0=r(680.95), s1=r(682.45), cams=[(0, C(960), 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-10, start=True),
        dict(k='flash', c='red', t=et(r(664.19), 0)),
        dict(k='cflash', t=et(r(553.62), 1)),
        dict(k='flash', c='green', t=et(r(555.56), 1)),
        dict(k='sfx', f='money sfx.mp3', t=et(r(594.51), 2), db=-11, start=True),
        dict(k='sfx', f='akward sfx.mp3', t=et(r(563.0), 3), db=-11, start=True),
        dict(k='sfx', f='vine-boom.mp3', t=et(r(609.03), 4), db=-11, start=True),
        dict(k='cflash', t=et(r(636.12), 5)),
        dict(k='sfx', f='anime-wow-sound-effect.mp3', t=et(r(640.2), 5), db=-11, start=True),
        dict(k='flash', c='red', t=et(r(653.22), 6)),
        dict(k='sfx', f='bell-miss.mp3', t=et(r(654.02), 6), db=-11, start=True),
        dict(k='sfx', f='windows-error-sound_9PcNR0C.mp3', t=et(r(672.07), 7), db=-11, start=True),
        dict(k='flash', c='red', t=et(r(682.11), 8)),
        dict(k='sfx', f='vine-boom.mp3', t=et(r(682.11), 8), db=-11, start=True),
    ]
