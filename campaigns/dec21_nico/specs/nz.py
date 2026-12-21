S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/nz.mkv'; WORDS = S + '/nico/clips/nz.json'
O = 700.0
def r(t): return round(t - O, 3)
CAP_Y = 1300
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 58
TITLE = ['He turned the whole class *RED*', 'then said "I didnt touch it" {1f62d}']
WM = (S + '/nico/wm.png', 540, 1580, 330)
WORDFIX = {}
SEED = 21; SPD, PITCH = 1.05, 1.07; SWOOSH = True
GRADE = dict(c=1.06, s=1.10, warm=0.0)
MUSIC = ('sinking tung.mp3', 0.0, -14)
def C(cx, h=900, cy=470): return (cx, cy, h)   # crop above Nico's burned-in subtitles (y>930)
SEGS = [
    dict(s0=r(728.80), s1=r(736.90), cams=[(0, C(960), 0)]),
    dict(s0=r(712.00), s1=r(728.70), cams=[(0, C(960), 0)]),
    dict(s0=r(737.00), s1=r(743.00), cams=[(0, C(960), 0)]),
    dict(s0=r(746.55), s1=r(751.50), cams=[(0, C(960), 0)]),
    dict(s0=r(753.20), s1=r(766.30), cams=[(0, C(960), 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, db=-10, start=True),
        dict(k='flash', c='red', t=et(r(731.26), 0)),
        dict(k='sfx', f='windows-error-sound_9PcNR0C.mp3', t=et(r(733.2), 0), db=-11, start=True),
        dict(k='cflash', t=et(r(712.02), 1)),
        dict(k='sfx', f='metal-gear-solid-alert-sound-effect.mp3', t=et(r(713.0), 1), db=-11, start=True),
        dict(k='sfx', f='ceeday-huh-sound-effect (1).mp3', t=et(r(716.2), 1), db=-11, start=True),
        dict(k='flash', c='red', t=et(r(722.28), 1)),
        dict(k='sfx', f='shock sfx.mp3', t=et(r(728.18), 1), db=-11, start=True),
        dict(k='cflash', t=et(r(746.57), 3)),
        dict(k='flash', c='green', t=et(r(750.5), 3)),
        dict(k='flash', c='red', t=et(r(760.36), 4)),
        dict(k='sfx', f='vine-boom.mp3', t=et(r(765.82), 4), db=-11, start=True),
    ]
