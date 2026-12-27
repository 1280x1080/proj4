# Clix "take the charge": "you gotta SHOOT it!" -> dunk -> "I don't NEED to shoot it" -> "how do you GUARD that?" "take the CHARGE. it works EVERY TIME" -> dunked on, Clix on the floor -> "that's a CHARGE! RED BALL! RED BALL!"
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import piece, setup, HQ
S = '/tmp/claude-0/s/873993270388/scratchpad'; YEL = (251, 255, 0)
def C(x, y=405, h=810): return (x, y, h)   # ch = stream 1:26:28.6 (score board y > 815 between x 510 and 1390, sub counter x > 1700: never in the picture)
PIECES = [
    piece('ch', [(8.91, 'yeah,'), (9.31, 'SHOOT it!'), (9.83, "you're"), (10.13, 'SHOOTING it!'), (12.43, 'I'), (12.60, "don't"), (12.75, 'NEED to'), (13.07, 'shoot it.')], [(0, C(800), 0), (10.05, C(930), .3), (11.2, C(850), .5), (12.1, C(690, 420, 720), .4)], gamma=1.25),
    piece('ch', [(15.48, 'how'), (15.64, 'do'), (15.81, 'you'), (15.91, 'GUARD'), (16.15, 'that?!')], [(0, C(900), 0)], gamma=1.25, limit=16.95),
    piece('ch', [(17.83, 'take the'), (18.14, 'CHARGE.'), (18.77, 'you gotta'), (19.05, 'STAND'), (19.41, 'like this.'), (20.15, 'put your'), (20.47, 'HANDS'), (20.63, 'UP.'), (21.12, 'it works'), (21.39, 'EVERY'), (21.57, 'TIME.')], [(0, C(890), 0), (18.2, C(985, 380, 700), .4), (19.2, C(940, 400, 740), .3), (20.45, C(1070), .3), (20.8, C(1160), .25), (21.2, C(960), .25), (21.5, C(840), .2)], gamma=1.25, limit=21.74),
    piece('ch', [(36.15, 'YO!'), (36.71, 'CHARGE!')], [(0, C(830, 540, 540), 0), (33.967, C(560), 0), (35.85, C(980, 480, 560), 0), (36.02, C(1250, 560, 500), 0), (36.12, C(1615, 815, 430), 0)], gamma=1.2, s0=32.75, s1=37.5, limit=37.27),
    piece('ch', [(39.27, "RED'S"), (39.51, 'BALL!')], [(0, C(1000), 0)], gamma=1.2, limit=39.91),
    piece('ch', [(42.51, 'yo'), (42.67, 'yo'), (42.99, 'YO!')], [(0, C(1010), 0), (43.15, C(780), .2)], gamma=1.2, s1=43.80)]
T, SEGS = setup('ch', PIECES)
KSRC = SRC = '/dev/shm/k/ch.mkv'; WORDS = D + 'ch.json'; WIN = (420, 1500); SWOOSH = True; SEED = 77; SPD, PITCH = 1.05, 1.05
WM = ('/tmp/claude-0/s/601448848441/scratchpad/clix/logo/white.png', 540, 1602, 340)
PRE = 'deblock=filter=strong:block=8:alpha=0.12:beta=0.07:gamma=0.06:delta=0.05,hqdn3d=3:2:4:4,'
TITLE = ['%Clix tried ^ONE ^TRICK to stop', "the world's *BEST *DUNKER {1f62d}"]; TITLE_SIZE = 68
GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.1); MUSIC = ('Let Me Know on Melodica - Meme Sound Effect [l-YqEViY_xE].mp3', 0.0, -6)
JUMPS = (1, 2, 4, 5); CUT_OK = {0: 'only steps after SHOOT IT', 5: 'laughing, no words'}
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    lab = lambda seg, text, y, a, b, **k: dict(k='track', seg=seg, text=text, at=(540, y), keys=[(a, 0, 0), (b, 0, 0)], **k)
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True),
        dict(k='flash', c='red', t=t(0, 10.74), sfx='fahhh sfx.mp3', rel=-1.5, sdur=0.9),
        lab(0, '*red pants = Clix*', 95, T(0, 8.95), T(0, 10.65)), lab(3, '*he wants the foul*', 95, T(3, 36.15), SEGS[3]['s1']),
        lab(2, '*charge = foul on the dunker*', 95, T(2, 18.20), T(2, 20.10)),
        dict(k='hit', f='correct sfx.mp3', t=t(2, 20.63), rel=-9.5), dict(k='cflash', t=c(3)),
        dict(k='riser', end='flash', t=t(3, 34.97), t0=c(3) + .25), lab(3, '*dunked on AGAIN*', 95, T(3, 35.05), T(3, 36.10), c=(251, 255, 0)), dict(k='flash', c='red', t=t(3, 34.97), sfx='shock sfx.mp3', rel=-19.0),
        dict(k='ipop', img='absolute cinema.jpeg', t=t(5, 42.62), sfx='mogged bp sfx.mp3', rel=-6.5)]
