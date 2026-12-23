S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/dv.mkv'; WORDS = '/home/user/proj4/campaigns/dec23_set2/specs/dv.json'   # clip = the 2023 compilation from second 1244
O = 0.0
def r(t): return round(t - O, 3)
CAP_Y = 1410
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 62
TITLE = ['%Bro waited for the host to', '*LEAVE and then said ^THIS {1f62d}']
WM = (S + '/nico/wm.png', 540, 1580, 330)
SEED = 9; SPD, PITCH = 1.05, 1.07; SWOOSH = True
GRADE = dict(c=1.06, s=1.10, warm=0.0)
MUSIC = None   # the source already has music
SEGS = [
    dict(s0=r(20.25), s1=r(24.10), cams=[(20.25, (1530, 368, 332), 0), (21.35, (1240, 474, 860), 0), (21.617, (960, 435, 868), 0), (23.35, (1360, 706, 330), 0)]),
    dict(s0=r(9.10), s1=r(13.95), cams=[(9.1, (960, 435, 868), 0), (9.8, (500, 278, 512), 0), (11.7, (960, 435, 868), 0)]),
    dict(s0=r(13.98), s1=r(17.00), cams=[(13.98, (960, 435, 868), 0)]),
    dict(s0=r(17.55), s1=r(20.25), cams=[(17.55, (434, 435, 868), 0), (18.75, (960, 435, 868), 0), (19.583, (960, 350, 306), 0)]),
    dict(s0=r(20.25), s1=r(26.20), cams=[(20.25, (1530, 368, 332), 0), (21.35, (1240, 474, 860), 0), (21.617, (960, 435, 868), 0), (23.35, (1360, 706, 330), 0), (24.117, (994, 430, 848), 0), (25.45, (1150, 435, 868), 0)]),
    dict(s0=r(30.05), s1=r(35.20), cams=[(30.05, (960, 435, 868), 0), (33.45, (960, 435, 868), 0)]),
    dict(s0=r(36.55), s1=r(43.90), cams=[(36.55, (800, 435, 868), 0), (37.783, (880, 435, 868), 0), (38.283, (1040, 435, 868), 0), (39.517, (960, 435, 868), 0), (40.45, (420, 215, 312), 0), (41.117, (1000, 435, 868), 0), (41.783, (960, 435, 868), 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True),
        dict(k='riser', t=et(9.10, 1)),
        dict(k='cflash', t=et(9.10, 1)),
        dict(k='flash', c='red', t=et(16.62, 2), sfx='shock sfx.mp3', rel=-6.0),
        dict(k='hit', f='ceeday-huh-sound-effect (1).mp3', t=et(24.55, 4), rel=-6.0),
        dict(k='flash', c='green', t=et(34.44, 5), sfx='anime-wow-sound-effect.mp3', rel=-8.0),
        dict(k='flash', c='red', t=et(41.14, 6), sfx='bell-miss.mp3', rel=-5.0),
        dict(k='hit', f='akward sfx.mp3', t=et(42.3, 6), rel=-4.0),
    ]
