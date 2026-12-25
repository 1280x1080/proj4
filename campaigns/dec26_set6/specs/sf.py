# Clix "six foot": "you're not even six foot, man" "what?" -> how it started: "so I could be the best dunker? are you six one?" "six two" -> "do I look six foot? don't lie, let me see" -> "the chat always says I'm 5'5" -> "he's 5'10" -> he goes up on his toes, the camera checks his shoes -> "no, they're not!"
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import setup, from_cuts, HQ   # Dec 9 stream: m = 1:17:58.6. Sub counter + red logo x > 1690, stream logo y > 965: cropped out
def C(x, y=480, h=960): return (x, y, h)
PIECES, N = from_cuts('six', dict(
    hook=[(0, C(780), 0), (30.45, C(900), .4), (31.0, C(990), .4), (31.6, C(900), .4)],
    duo=[(0, C(980), 0), (21.35, C(1210), .25), (22.2, C(1190), .3)],
    look=[(0, C(900), 0), (34.72, C(1210), .15), (35.25, C(960), .3), (35.62, C(1210), .15), (36.02, C(980), .15)],
    chat=[(0, C(1050, 465, 930), 0), (41.1, C(800, 465, 930), .3), (42.2, C(890, 465, 930), .4), (44.95, C(1190, 465, 930), .4), (46.35, C(930, 465, 930), .4), (47.15, C(1100, 465, 930), .2), (47.9, C(1160, 500, 860), .4), (49.15, C(980, 465, 930), .2), (49.5, C(900, 465, 930), .3)]),
    fix={152: '5\'10', 166: 'MEME', 119: 'SIX', 120: 'FOOT,', 179: '', 180: '', 181: '', 182: '', 183: '', 184: '', 185: '', 186: '', 188: 'YOUR', 189: 'FEET', 190: '', 191: 'NO,'}, gamma=dict(m=1.25), hook=dict(limit=32.32), duo=dict(limit=25.32), look=dict(s0=33.96, s1=36.9))
PIECES[2][5][:2] = [(34.03, 'Do'), (34.13, 'I')]   # listened: "do I" starts at 34.03, not 34.29
p = PIECES[1]; PIECES[1] = (*p[:2], 25.34, *p[3:5], [w for w in p[5] if w[0] < 22.7] + [(22.72, 'Are'), (22.9, 'you'), (23.0, 'six'), (23.15, 'one?'), (24.17, 'Six'), (24.3, 'two.'), (24.7, 'Six'), (24.82, 'two.')], 25.02)   # he says the second "six two" very quietly at 24.7 to 24.95
T, SEGS = setup('sf', PIECES)
KSRC = SRC = '/dev/shm/k/sf.mkv'; WORDS = D + 'sf.json'; WIN = (420, 1500); SWOOSH = True; SEED = 34; SPD = 1.05
TITLE = ["%Clix asked if he's", 'really *SIX *FOOT {1f62d}{1f64f}']; TITLE_SIZE = 74
WM = ('/tmp/claude-0/s/601448848441/scratchpad/clix/logo/white.png', 540, 1602, 340)
PRE = 'deblock=filter=strong:block=8:alpha=0.12:beta=0.07:gamma=0.06:delta=0.05,hqdn3d=3:2:4:4,'
GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.1); MUSIC = ('Ts Pmo.mp3', 0.0, -9)
JUMPS = (2,)
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True), dict(k='flash', c='red', t=t(0, 30.77), sfx='fahhh sfx.mp3', rel=-4.0, sdur=1.0), dict(k='riser', t=c(1)), dict(k='cflash', t=c(1)),
        dict(k='flash', c='green', t=t(1, 24.72), sfx='mogged bp sfx.mp3', rel=-5.0, sdur=1.2),
        dict(k='cflash', t=c(3)), dict(k='ipop', img='crying reading golden paper.jpeg', t=t(3, 41.8), sfx='studio-audience-awwww-sound-fx.mp3', rel=-7.0, sdur=1.2),
        dict(k='flash', c='green', t=t(3, 44.12), sfx='correct sfx.mp3', rel=-6.0),
        dict(k='hit', f='metal-gear-solid-alert-sound-effect.mp3', t=t(3, 47.62), rel=-5.0, dur=1.0), dict(k='hit', f='vine-boom.mp3', t=t(3, 49.55), rel=-3.0)]
