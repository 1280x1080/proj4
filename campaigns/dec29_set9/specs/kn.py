# Nico "knitting group": "who the f are you two?" -> how it started: "Emily, you're free to leave" "and Rachel, you're free to leave" -> "is Joe the host?" "no, I'm the host" -> "I was hired on to run the meeting" -> "I have parental controls" -> You have been removed
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import setup, piece, HQ
S = '/tmp/claude-0/s/873993270388/scratchpad'
def C(x): return (x, 435, 868)   # rs = c23 from about 19:17. Burned-in captions at y > 920, names in the gallery: only tiles
AMY = (230, 535, 240); JJ = (755, 270, 235); JO = (967, 805, 230)
PIECES = [
    piece('rs', [(77.02, "I'm"), (77.34, 'the'), (77.42, 'HOST.'), (77.8, 'Who'), (77.9, 'the'), (78.1, 'FCK'), (78.4, 'are'), (78.6, 'you'), (78.76, 'TWO?')], [(0, AMY, 0), (77.1, C(900), .1)], limit=79.6),
    piece('rs', [(67.45, 'EMILY,'), (67.8, "you're"), (68.06, 'also'), (68.28, 'FREE'), (68.52, 'to'), (68.66, 'LEAVE'), (68.84, 'as'), (69.06, 'well.')], [(0, C(900), 0), (67.4, C(860), 0), (69.3, C(1000), 0)], s0=66.85, s1=70.7, limit=69.4),
    piece('rs', [(71.95, 'And'), (72.36, 'RACHEL,'), (72.78, "you're"), (73.42, 'free'), (73.56, 'to'), (73.66, 'LEAVE.'), (74.4, 'Is'), (74.9, 'JO'), (75.18, 'the'), (75.34, 'HOST'), (75.66, 'around'), (75.92, 'here?'), (76.58, 'Uh,'), (76.7, 'NO,'), (77.02, "I'm"), (77.34, 'the'), (77.42, 'HOST.'), (77.8, 'Who'), (77.9, 'the'), (78.1, 'FCK'), (78.4, 'are'), (78.6, 'you'), (78.76, 'TWO?'), (80.22, 'Uh,'), (80.5, 'EXCUSE'), (80.82, 'me?'), (81.84, 'I'), (81.88, 'was'), (82.18, 'HIRED'), (82.58, 'on'), (82.88, 'to'), (83.06, 'RUN'), (83.3, 'the'), (83.48, 'meeting'), (83.68, 'tonight,'), (83.98, 'so'), (84.18, 'you'), (84.34, 'can'), (84.58, 'POLITELY'), (84.98, 'fck'), (85.42, 'OFF.'), (86.48, 'I'), (86.48, 'have'), (86.66, 'PARENTAL'), (86.98, 'CONTROLS,'), (87.4, 'if'), (87.6, 'you'), (87.72, 'could'), (87.82, 'be'), (87.96, 'family'), (88.28, 'FRIENDLY,'), (88.78, 'Amy.')], [(0, C(900), 0), (72.0333, C(900), 0), (73.9, C(960), 0), (74.6667, C(900), 0), (76.1, AMY, 0), (77.1, C(900), .1), (79.2, C(900), 0), (79.9333, C(860), 0), (81.1667, C(900), 0), (81.9333, JO, 0), (84.5333, C(900), 0), (85.7333, C(900), 0), (86.2333, C(1050), 0), (88.6, JJ, 0), (89.5667, (690, 490, 770), 0)], s1=90.36)]
T, SEGS = setup('kn', PIECES, mirror=(1,)); SEGS[2]['hold1'] = T(2, 90.0); SEGS[2]['vend'] = T(2, 89.5); SEGS[2]['over'] = [(T(2, 76.98), T(2, 77.38), T(2, 77.45), C(900))]   # the gallery zooms in here
KSRC = SRC = '/dev/shm/k/kn.mkv'; WORDS = D + 'kn.json'; LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; SWOOSH = True; SEED = 64; SPD, PITCH = 1.05, 1.07
WM = (S + '/nico/wm.png', 540, 1580, 330)
PRE = 'deblock=filter=strong:block=8:alpha=0.12:beta=0.07:gamma=0.06:delta=0.05,hqdn3d=3:2:4:4,'
TITLE = ['%Bro acted like the ^HOST', 'of a *KNITTING group {1f62d}{1f64f}']; TITLE_SIZE = 64
GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.05); MUSIC = ('Fairy Spring - The Legend of Zelda The Wind Waker OST.mp3', 0.0, -11)
JUMPS = (2,)
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True), dict(k='riser', t=c(1)), dict(k='cflash', t=c(1)),
        dict(k='flash', c='green', t=t(1, 68.3), sfx='correct sfx.mp3', rel=-10.0), dict(k='flash', c='purple', t=t(2, 73.95), sfx='rizz sfx.mp3', rel=-12.0, sdur=0.9),
        dict(k='flash', c='red', t=t(2, 78.12), sfx='fahhh sfx.mp3', rel=-9.5, sdur=0.9), dict(k='ipop', img='speed try not to laugh.jpeg', t=t(2, 79.2), sfx='shock sfx.mp3', rel=-13.0),
        dict(k='flash', c='green', t=t(2, 86.7), sfx='anime-wow-sound-effect.mp3', rel=-13.0, sdur=0.9), dict(k='hit', f='windows-error-sound_9PcNR0C.mp3', t=t(2, 89.65), rel=-15.0), dict(k='mup', t=t(2, 89.65), end=99, db=7)]
