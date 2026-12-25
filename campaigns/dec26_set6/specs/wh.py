# Clix "wheel": "it's gonna land on PC!" -> "whoa no no no", stops one slot next to PC -> "you got the Hank plushie" -> "can I keep it? I'm keeping this one" -> "yo bud, we need a PC" -> lands on PC -> "you just won a brand new computer!" -> "how did I just land on that?"
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import setup, from_cuts, HQ   # Dec 9 stream: w = 0:44:55.5, a = 0:46:58.6 (each file starts there). Sub counter + red logo x > 1690: cropped out
def C(x, y=480, h=960): return (x, y, h)
PIECES, N = from_cuts('wheel', dict(
    hook=[(0, C(1190), 0), (42.6, C(1100), .5)], miss=[(0, C(1060), 0), (48.7, C(1130), .4)], prize=[(0, C(900), 0), (63.45, C(1180), .3), (64.3, C(1130), .2), (65.0, C(1200), .25)], keep=[(0, C(1080), 0), (75.45, C(860), .35), (75.85, C(620), .4)],
    need=[(0, C(1000, 540, 1080), 0)], land=[(0, C(1110, 540, 1080), 0), (135.55, C(1060, 540, 980), .2), (136.2, C(1070, 540, 780), .3), (137.35, C(1150, 560, 800), .3), (138.45, C(1210, 600, 960), 0), (139.9, C(1050, 540, 960), 0), (140.65, C(560, 520, 900), .3), (141.75, C(950, 540, 900), 0)],
    button=[(0, C(520), 0), (146.75, C(840), .4), (147.55, C(960), .3)]),
    fix={110: 'ON', 152: 'BUFFALO', 320: '', 321: '', 322: 'PC', 324: ''}, gamma=dict(hook=1.0, w=1.22, a=1.2), land=dict(whole=True), button=dict(s1=148.0))
_w = PIECES[4][5]; _i = [w[1] for w in _w].index('bud,'); _w[_i] = (_w[_i][0] - .68, 'bud,'); _w[_i + 1] = (_w[_i + 1][0] - .3, _w[_i + 1][1])   # listened: "yo bud" is one word group, the pause comes after it
T, SEGS = setup('wh', PIECES)
KSRC = SRC = '/dev/shm/k/wh.mkv'; WORDS = D + 'wh.json'; WIN = (420, 1500); SWOOSH = True; SEED = 33; SPD = 1.05
TITLE = ["%Clix's wheel *REFUSED", 'to give a ^FREE ^PC {1f62d}{1f64f}']; TITLE_SIZE = 70
WM = ('/tmp/claude-0/s/601448848441/scratchpad/clix/logo/white.png', 540, 1602, 340)
PRE = 'deblock=filter=strong:block=8:alpha=0.12:beta=0.07:gamma=0.06:delta=0.05,hqdn3d=3:2:4:4,'
GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.1); MUSIC = ('Subway Surfers.mp3', 0.0, -10)
JUMPS = (6,)
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True), dict(k='riser', t=c(1)), dict(k='cflash', t=c(1)),
        dict(k='flash', c='red', t=t(1, 49.22), sfx='fahhh sfx.mp3', rel=-2.0, sdur=1.0),
        dict(k='cflash', t=c(2)), dict(k='cflash', t=c(3)), dict(k='hit', f='ceeday-huh-sound-effect (1).mp3', t=t(3, 76.72), rel=-5.0, dur=.8),
        dict(k='cflash', t=c(4)), dict(k='cflash', t=c(5)),
        dict(k='riser', end='flash', t=t(5, 137.52), t0=t(5, 135.3)), dict(k='flash', c='green', t=t(5, 137.52), sfx='kaching-sound-fx.mp3', rel=-3.0),
        dict(k='ipop', img='squid game celebration.jpeg', t=t(5, 140.72), sfx='correct sfx.mp3', rel=-5.0)]
