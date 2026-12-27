# BYB "yum yum sauce": first 1 of 1 -> "ICE! it's COLD when you FEEL the HEAT" -> 5 boxes later "TWO papas in one case is so DISGUSTING" "there's a TECTONIC SHIFT" -> the second 1 of 1 -> "it's like FRIED RICE with extra YUM YUM SAUCE" "how's your YUM YUM?"
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import piece, setup, HQ   # BYB_HOOKS "omg we cant be hotter.mp4" 720x1280, burned-in title only 0 to 11 s
def Q(y, h=720, x=360): return (x, y, h)
PIECES = [
    piece('omg', [(14.95, 'ICE!'), (16.87, "it's"), (17.19, 'COLD'), (17.59, 'when you'), (18.07, 'FEEL'), (18.31, 'the'), (18.55, 'HEAT.')], [(0, Q(560), 0), (15.4, Q(660, 660), .3), (16.70, Q(620), 0)], s0=14.45, limit=19.88, mute=True),
    piece('omg', [(33.31, 'TWO'), (33.71, 'papas'), (34.19, 'in one'), (34.51, 'CASE'), (34.83, 'is so'), (35.23, 'DISGUSTING.')], [(0, Q(860), 0), (34.6, Q(780, 620), .4)], limit=36.08),
    piece('omg', [(46.59, "there's a"), (46.91, 'TECTONIC'), (47.55, 'SHIFT.'), (48.03, 'the shift'), (48.27, 'is'), (48.43, 'SHIFTING'), (48.59, 'in the'), (48.83, 'AIR.')], [(0, Q(620), 0), (48.0, Q(600, 600, 400), .5)], s1=49.2),
    piece('omg', [(51.05, 'CEDRIC'), (52.17, 'DISGUSTING!')], [(0, Q(850), 0), (50.95, Q(770, 520), .1), (51.45, Q(720, 440), 0), (52.3, Q(600, 480), .3)], s0=49.65),
    piece('omg', [(54.81, 'we'), (54.97, "can't"), (55.29, 'be'), (55.53, 'HOTTER!'), (56.41, "it's"), (56.65, 'like'), (56.89, 'FRIED'), (57.29, 'RICE'), (57.69, 'with'), (58.01, 'extra'), (58.33, 'YUM'), (58.73, 'YUM'), (59.13, 'SAUCE!')], [(0, Q(660), 0), (55.2, Q(560), .3), (56.0, Q(680), .3), (58.2, Q(560), .3)], limit=59.75),
    piece('omg', [(61.85, "how's"), (62.09, 'your'), (62.17, 'YUM'), (62.49, 'YUM?')], [(0, Q(560), 0), (62.0, Q(640), 0)], limit=63.4)]
T, SEGS = setup('omg', PIECES)
KSRC = SRC = '/dev/shm/k/omg.mkv'; WORDS = D + 'omg.json'; SPD, PITCH = 1.05, 1.05; SWOOSH = True; SEED = 82
TITLE = ['He pulled a ^1 ^OF ^1', 'then he did it *AGAIN {1f480}']; GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.0); EXTRA_CAPS = []
MUSIC = ('ts_pmo_loop.wav', 0.0, -9.0)
JUMPS = (2, 3, 5); CUT_OK = {}
YEL = (251, 255, 0)
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    lab = lambda seg, text, y, a, b, **k: dict(k='track', seg=seg, text=text, at=(540, y), keys=[(a, 0, 0), (b, 0, 0)], **k)
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True), lab(0, '*Trae Young, only 1 exists*', 95, T(0, 14.9), T(0, 16.65)), dict(k='flash', c='green', t=t(0, 17.22), sfx='ding sfx.mp3', rel=-6.0),
        dict(k='cflash', t=c(1)), lab(1, '*a few boxes later*', 95, SEGS[1]['s0'], T(1, 34.4)), lab(1, '*papa = only 1 exists*', 95, T(1, 34.45), SEGS[1]['s1'], c=YEL),
        dict(k='riser', end='flash', t=t(3, 51.10), t0=c(2) + .2), dict(k='flash', c='green', t=t(3, 51.10), sfx='kaching-sound-fx.mp3', rel=-6.0), lab(3, '*Cedric Coward, only 1 exists*', 95, T(3, 51.45), SEGS[3]['s1']),
        dict(k='cflash', t=c(4)), dict(k='flash', c='purple', t=t(4, 58.36), sfx='bell-miss.mp3', rel=-9.0), dict(k='ipop', img='feels the aura.jpeg', t=t(5, 62.75), sfx='pop_7e9Is8L.mp3', rel=-4.0)]
