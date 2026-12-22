S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/bt6.mkv'; WORDS = S + '/camp10/clips/bt6.json'
O = 1000.0
def r(t): return round(t - O, 3)
CAP_Y = 960
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 58
TITLE = ['He ate *2 *MILLION scoville and', 'had to act ^NORMAL {1f62d}{1f64f}']
WM = (S + '/camp10/src/wm.png', 540, 1572, 520)
# hook = "How are you eating that?" "I'm not. I'm struggling. My bowels..." -> camera flash rewind -> 2 million scoville sauce on one chocolate -> Kush piled it on Mike's -> bite, everyone else blindfolded -> "you're so talented Phil" -> vote, they all think it is Chetna, Chetna thinks Mike -> "Oh, it's so spicy!"
WORDFIX = {}
SEED = 308; SPD, PITCH = 1.05, 1.07; SWOOSH = True
GRADE = dict(c=1.06, s=1.10, warm=0.0)
MUSIC = ('Let Me Know on Melodica - Meme Sound Effect [l-YqEViY_xE].mp3', 0.0, -12)
def C(cx, h=1080, cy=540): return (cx, cy, h)
SEGS = [
    dict(s0=r(1375.50), s1=r(1379.50), cams=[(0, C(1290), 0), (r(1377.17), C(1130), 0)]),
    dict(s0=r(1010.75), s1=r(1021.30), cams=[(0, C(960), 0), (r(1014.63), C(870), 0), (r(1020.13), C(1230), 0)]),
    dict(s0=r(1138.30), s1=r(1142.70), cams=[(0, C(1120), 0), (r(1140.00), C(960), 0)]),
    dict(s0=r(1150.90), s1=r(1152.60), cams=[(0, C(960), 0)]),
    dict(s0=r(1158.27), s1=r(1161.75), cams=[(0, C(1120), 0)]),
    dict(s0=r(1164.37), s1=r(1165.75), cams=[(0, C(1020), 0)]),
    dict(s0=r(1170.63), s1=r(1172.60), cams=[(0, C(990), 0)]),
    dict(s0=r(1331.15), s1=r(1337.05), cams=[(0, C(980), 0), (r(1334.57), C(1160), 0)]),
    dict(s0=r(1339.45), s1=r(1343.53), cams=[(0, C(980), 0), (r(1340.53), C(990), 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True),
        dict(k='flash', c='red', t=et(r(1377.71), 0)),
        dict(k='cflash', t=et(r(1010.75), 1)),
        dict(k='flash', c='red', t=et(r(1018.56), 1)),
        dict(k='cflash', t=et(r(1138.30), 2)),
        dict(k='flash', c='green', t=et(r(1164.69), 5)),
        dict(k='ipop', img='speed trying not to scream.jpeg', t=et(r(1171.70), 6), sfx='shock sfx.mp3'),
        dict(k='flash', c='red', t=et(r(1336.86), 7)),
        dict(k='flash', c='red', t=et(r(1340.57), 8)),
    ]
