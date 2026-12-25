# Clix "tried everything": the Professor drives past him and scores -> 5 ways to not get cooked: call a travel, pay the ref ($1,000 in credit to rig the game), change the rules, "it works at home", blame the sun -> still gets dunked on -> "his legs were here, it was crazy"
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import setup, piece, HQ   # Dec 9 stream: B = 0:51:30, C = 0:55:30, M = 1:15:48.4, N = 1:26:28.6. C + N have the score board at y > 815
def C(x, y=405, h=810): return (x, y, h)
PIECES = [
    piece('C', [], [(0, C(800), 0), (99.167, C(1220), 0)], gamma=1.2, s0=97.95, s1=99.9),
    piece('C', [(108.5, 'Hey,'), (108.68, 'I'), (109.0, 'swear,'), (110.1, 'I'), (110.28, 'swear'), (110.6, "that's"), (110.75, 'a'), (110.86, 'TRAVEL.')], [(0, C(760), 0), (108.6, C(1060), .3), (109.3, C(920), .3), (110.1, C(850), .3), (110.7, C(740), .3), (110.98, C(980), .25)], limit=111.46, gamma=1.2, lead=0.2),
    piece('B', [(110.76, '$1,000'), (111.58, 'in'), (111.96, 'Buffalo'), (112.2, 'Wild'), (112.44, 'Wings'), (112.6, 'CREDIT'), (112.92, 'if'), (113.0, 'you'), (113.08, 'fully'), (113.58, 'RIG'), (113.78, 'the'), (113.92, 'GAME.')], [(0, C(985, 480, 960), 0), (112.0, C(1050, 480, 960), .5)], limit=114.18, gamma=1.2),
    piece('C', [(126.22, 'What'), (126.42, 'does'), (126.6, 'that'), (126.9, 'MEAN?'), (127.28, 'That'), (127.5, 'means'), (127.74, 'FIRST'), (127.96, 'to'), (128.1, 'FOUR.')], [(0, C(1100, 390, 700), 0), (126.7, C(1290, 390, 700), .3)], limit=128.5, gamma=1.2),
    piece('C', [(151.6, "I'm"), (152.0, 'SELLING.'), (153.0, 'I'), (153.1, 'usually'), (153.3, 'hit'), (153.5, 'those'), (153.65, 'at'), (153.8, 'HOME,'), (154.15, 'I'), (154.35, 'swear'), (154.58, 'to'), (154.75, 'you.')], [(0, C(400, 400, 800), 0), (151.8, C(1000, 400, 800), .3), (153.0, C(900), .3), (154.2, C(820), .3)], limit=155.04, gamma=1.2, s1=155.75),
    piece('C', [(165.65, 'Yo,'), (165.92, 'the'), (166.04, 'SUN!'), (166.55, 'bro.')], [(0, C(1000), 0), (166.3, C(930), .4)], gamma=1.2),
    piece('C', [(168.6, "Sun's"), (168.88, 'in'), (168.94, 'my'), (169.06, 'EYES.')], [(0, C(1060), 0), (169.0, C(1000), .3), (169.6333, C(1150), 0)], gamma=1.2, s1=170.35),
    piece('N', [], [(0, C(950), 0), (83.5, C(930), .3), (84.3, C(1010), .4)], gamma=1.2, s0=82.85, s1=85.2),
    piece('M', [(86.32, 'His'), (86.6, 'like'), (86.86, 'LEGS'), (87.1, 'were'), (87.34, 'HERE.'), (87.8, 'Like,'), (87.95, 'yeah,'), (88.4, 'it'), (88.55, 'was'), (88.66, 'CRAZY.')], [(0, C(1020, 480, 960), 0)], limit=89.06, gamma=1.2)]
T, SEGS = setup('ex', PIECES, mirror=(2,)); SEGS[8]['hold1'] = T(8, 88.98)   # the talk with the ref is flipped (no text in the picture); the camera whips away after the last word
KSRC = SRC = '/dev/shm/k/ex.mkv'; WORDS = D + 'ex.json'; WIN = (420, 1500); SWOOSH = True; SEED = 52; SPD, PITCH = 1.05, 1.05
TITLE = ['%Clix tried ^EVERYTHING', 'to not get *COOKED {1f62d}{1f64f}']; TITLE_SIZE = 70
WM = ('/tmp/claude-0/s/601448848441/scratchpad/clix/logo/white.png', 540, 1602, 340)
PRE = 'deblock=filter=strong:block=8:alpha=0.12:beta=0.07:gamma=0.06:delta=0.05,hqdn3d=3:2:4:4,'
GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.12); MUSIC = ('@mistfulplays “sus” EXTENDED version ｜ start from 0.00.mp3', 0.0, -9)
JUMPS = (6, 8)
G = (130, 255, 20)
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    lab = lambda i, x, j=None: dict(k='track', seg=i, text=x, c=G, at=(540, 95), keys=[(SEGS[i]['s0'], 0, 0), (SEGS[i]['s1'], 0, 0)])
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True), dict(k='flash', c='red', t=t(0, 99.42), sfx='vine-boom.mp3', rel=-11.0), dict(k='cflash', t=c(1)), lab(1, '*call a travel*'),
        dict(k='cflash', t=c(2)), lab(2, '*pay the ref*'), dict(k='flash', c='green', t=t(2, 112.62), sfx='kaching-sound-fx.mp3', rel=-10.0),
        dict(k='cflash', t=c(3)), lab(3, '*change the rules*'),
        dict(k='cflash', t=c(4)), lab(4, '*it works at home*'), dict(k='ipop', img='patrick star water jug head.jpeg', t=t(4, 155.0), sfx='shock sfx.mp3', rel=-14.0),
        dict(k='cflash', t=c(5)), lab(5, '*blame the sun*'), lab(6, '*blame the sun*'),
        dict(k='cflash', t=c(7)), dict(k='flash', c='red', t=t(7, 84.22), sfx='fahhh sfx.mp3', rel=-6.0, sdur=1.0), dict(k='riser', end='flash', t=t(7, 84.22), t0=c(7)),
        dict(k='hit', f='studio-audience-awwww-sound-fx.mp3', t=t(8, 88.95), rel=-6.0)]
