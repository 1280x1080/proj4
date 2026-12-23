S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/gm.mkv'; WORDS = '/home/user/proj4/campaigns/dec23_set2/specs/gm.json'   # clip = the 2023 compilation from second 1550
O = 0.0
def r(t): return round(t - O, 3)
CAP_Y = 1410
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 62
TITLE = ['%Bro kept asking to watch the', '^GAME until he got *KICKED {1f62d}']
WM = (S + '/nico/wm.png', 540, 1580, 330)
SEED = 4; SPD, PITCH = 1.05, 1.07; SWOOSH = True
GRADE = dict(c=1.06, s=1.10, warm=0.0)
MUSIC = None   # the source already has music
SEGS = [
    dict(s0=r(21.55), s1=r(24.45), cams=[(21.55, (370, 538, 312), 0), (23.117, (1190, 435, 868), 0)]),
    dict(s0=r(7.00), s1=r(11.72), cams=[(7.0, (394, 217, 296), 0), (7.567, (370, 538, 312), 0), (8.9, (800, 435, 868), 0), (10.8, (370, 538, 312), 0)]),
    dict(s0=r(13.55), s1=r(17.75), cams=[(13.55, (505, 435, 868), 0), (16.25, (760, 435, 868), 0)]),
    dict(s0=r(24.50), s1=r(29.92), cams=[(24.5, (1030, 538, 312), 0), (26.85, (370, 538, 312), 0), (29.233, (670, 435, 868), 0)]),
    dict(s0=r(49.60), s1=r(58.70), cams=[(49.6, (830, 435, 868), 0), (50.433, (1545, 535, 320), 0), (53.4, (1060, 435, 868), 0), (57.833, (910, 435, 868), 0)]),
    dict(s0=r(63.38), s1=r(69.95), cams=[(63.38, (1030, 538, 312), 0), (63.647, (640, 435, 868), 0), (64.547, (1310, 365, 728), 0), (65.713, (975, 215, 312), 0), (68.98, (1060, 435, 868), 0)]),
    dict(s0=r(70.45), s1=r(73.60), cams=[(70.45, (940, 435, 868), 0), (72.317, (430, 378, 638), 0)]),
    dict(s0=r(76.10), s1=r(79.60), cams=[(76.1, (975, 215, 312), 0), (78.933, (900, 540, 1080), 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True),
        dict(k='riser', t=et(7.00, 1)),
        dict(k='cflash', t=et(7.00, 1)),
        dict(k='flash', c='red', t=et(15.98, 2), sfx='bell-miss.mp3', rel=-5.0),
        dict(k='flash', c='green', t=et(29.62, 3), sfx='correct sfx.mp3', rel=-7.0),
        dict(k='hit', f='akward sfx.mp3', t=et(58.62, 4), rel=-4.0),
        dict(k='hit', f='ceeday-huh-sound-effect (1).mp3', t=et(69.1, 5), rel=-6.0),
        dict(k='flash', c='red', t=et(73.0, 6), sfx='windows-error-sound_9PcNR0C.mp3', rel=-3.0),
        dict(k='hit', f='vine-boom.mp3', t=et(79.0, 7), rel=-3.0, noduck=True),
    ]
