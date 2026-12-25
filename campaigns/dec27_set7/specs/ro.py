# Nico "roast": "try to make sense when you make fun of this, come on, you can do it" -> "looking at the hyper probability of the retro perspective, I guess you could say" -> "you gotta sound better than that, you don't sound good" "that was actually rude" "well, I wouldn't be rude if you sounded good" -> "you guys have probably had some trouble at school, I'd imagine" "I dropped out three years ago" "I believe it"
import sys, os, json; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import setup, piece, HQ, WORK   # ro = c22 from 42:10. Gallery has names: only single tiles or close-ups are shown
S = '/tmp/claude-0/s/873993270388/scratchpad'; WW = json.load(open(WORK + 'wsrc/ro/words.json')); fix = {131: 'that', 58: 'FUN', 70: 'HYPER', 71: 'PROBABILITY', 74: 'RETRO', 75: 'PERSPECTIVE,', 122: 'BETTER', 128: 'GOOD.', 134: 'RUDE.', 139: 'RUDE', 143: 'GOOD.', 230: 'TROUBLE', 232: 'SCHOOL,', 236: 'DROPPED', 237: 'OUT', 241: '', 243: 'BELIEVE', 244: 'IT.'}
def w(a, b): return [(WW[i]['s'], fix.get(i, WW[i]['w'])) for i in range(a, b + 1) if fix.get(i, 1)]
def C(x): return (x, 435, 868)
HO, JJ = (600, 292, 470), (1405, 292, 470)   # host tile, JJ tile
PIECES = [
    piece('ro', w(51, 80), [(0, C(990), 0), (17.3, (575, 296, 470), 0), (18.367, JJ, 0), (20.117, C(960), 0), (21.517, (1368, 300, 520), 0), (21.75, (1290, 370, 700), .3), (22.1, C(1190), .4)], limit=22.86),
    piece('ro', w(117, 143), [(0, (588, 290, 470), 0), (34.95, (1415, 290, 470), 0), (35.733, C(1015), 0), (36.65, (640, 300, 480), 0), (37.0, (740, 380, 660), .5), (37.7, C(920), .5), (38.717, C(870), 0)], limit=39.03, s1=40.2),
    piece('ro', w(224, 244), [(0, C(1060), 0), (65.017, C(980), 0), (66.883, HO, 0), (67.417, C(945), 0), (68.567, JJ, 0), (69.0, (640, 292, 470), 0), (69.717, C(890), 0), (70.333, (1290, 740, 500), 0), (70.5, (1290, 640, 700), .15), (70.75, C(1200), .3), (71.0, C(1130), .2)], limit=70.8, s1=71.2)]
T, SEGS = setup('ro', PIECES); SEGS[0]['hold1'] = T(0, 22.76)   # next picture = he switched his camera off
KSRC = SRC = '/dev/shm/k/ro.mkv'; WORDS = D + 'ro.json'; LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 68
TITLE = ['%Bro tried to ^TROLL a Zoom', 'and got *ROASTED back {1f62d}{1f64f}']
WM = (S + '/nico/wm.png', 540, 1580, 330); SEED = 47; SPD, PITCH = 1.05, 1.07; SWOOSH = True; GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.0); MUSIC = ('The Legend of Zelda Ocarina of Time Title Theme 近藤浩治 [Koji Kondo].mp3', 0.0, -8)
PRE = 'deblock=filter=strong:block=8:alpha=0.12:beta=0.07:gamma=0.06:delta=0.05,hqdn3d=3:2:4:4,'
JUMPS = ()
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True), dict(k='flash', c='green', t=t(0, 18.87), sfx='ceeday-huh-sound-effect (1).mp3', rel=-6.0),
        dict(k='ipop', img='an iq too high.jpeg', t=t(0, 20.93), sfx='pop_7e9Is8L.mp3', rel=-2.0),
        dict(k='cflash', t=c(1)), dict(k='hit', f='bell-miss.mp3', t=t(1, 35.02), rel=-6.0),
        dict(k='flash', c='red', t=t(1, 39.06), sfx='fahhh sfx.mp3', rel=-2.0, sdur=0.7),
        dict(k='cflash', t=c(2)), dict(k='hit', f='metal-gear-solid-alert-sound-effect.mp3', t=t(2, 68.98), rel=-10.0, dur=0.8),
        dict(k='flash', c='red', t=t(2, 70.84), sfx='vine-boom.mp3', rel=0.0), dict(k='mup', t=t(2, 70.84), end=99, db=7)]
