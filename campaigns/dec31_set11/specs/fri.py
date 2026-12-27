# BYB "hug me, brother": "this is a SUPERFRACTOR. this has LEBRON, this has CURRY" (name covered) -> "we sweat a QUARTER MILLION. this is why we WOKE UP" -> "if it's HIM, I'm saying BUGSY, HUG ME, brother" -> Dylan Harper -> the hug, the scream
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import piece, setup, HQ   # BYB_HOOKS "friendship.mp4" 720x1280, burned-in words at y 860 to 910: always outside
def Q(y, h=720, x=360): return (x, y, h)
PIECES = [
    piece('fri', [(20.15, 'this is'), (20.47, 'a'), (20.71, 'SUPERFRACTOR.')], [(0, Q(630, 450, 390), 0)], s0=19.95, limit=21.91),
    piece('fri', [(23.75, 'this has'), (24.23, 'LEBRON.'), (25.19, 'this has'), (25.91, 'CURRY.')], [(0, Q(630, 450, 440), 0)], limit=26.36),
    piece('fri', [(32.07, 'we'), (32.23, 'SWEAT'), (32.55, 'in a'), (32.79, 'QUARTER'), (33.03, 'MILLION.'), (33.35, 'this is'), (33.59, 'why'), (33.67, 'we'), (33.75, 'WOKE'), (33.99, 'UP.')], [(0, Q(470), 0)], limit=34.29),
    piece('fri', [(46.63, 'if'), (46.71, "it's"), (46.95, 'HIM,'), (47.19, "I'm"), (47.35, 'saying'), (47.59, 'BUGSY,'), (48.07, 'HUG'), (48.31, 'ME,'), (48.55, 'BROTHER.')], [(0, Q(500), 0), (47.6, Q(480, 620, 400), .8)], s1=48.86),
    piece('fri', [], [(0, Q(680, 460, 360), 0), (50.9, Q(740, 540, 380), .2), (51.27, Q(610, 640, 420), 0)], s0=49.45, s1=52.2),
    piece('fri', [], [(0, Q(700), 0), (54.6, Q(660), .5), (55.3, Q(540, 720), .4)], s0=54.05, s1=56.95),
    piece('fri', [], [(0, Q(560), 0)], s0=58.75, s1=60.35)]
T, SEGS = setup('fri', PIECES)
KSRC = SRC = '/dev/shm/k/fri.mkv'; WORDS = D + 'fri.json'; SPD, PITCH = 1.05, 1.05; SWOOSH = True; SEED = 81
TITLE = ['They hit a ^1 ^OF ^1 card', 'but the *NAME is *COVERED {1f62d}']; TITLE_SIZE = 66; GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.05); EXTRA_CAPS = []
MUSIC = ('One Piece OST - Mother Sea (First Part) [Extended Version] [o231fOo8cNg] start from 0.50.mp3', 0.5, -6.0)
JUMPS = (1, 3, 4, 6); CUT_OK = {}
YEL = (251, 255, 0)
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    lab = lambda seg, text, y, a, b, **k: dict(k='track', seg=seg, text=text, at=(540, y), keys=[(a, 0, 0), (b, 0, 0)], **k)
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True), lab(0, '*look BEHIND this card*', 95, T(0, 20.3), SEGS[0]['s1']), lab(1, '*only 1 exists, name covered*', 95, SEGS[1]['s0'], SEGS[1]['s1'], c=YEL),
        dict(k='cflash', t=c(2)),
        dict(k='riser', end='flash', t=t(4, 51.02), t0=c(4) + .1), dict(k='flash', c='green', t=t(4, 51.02), sfx='anime-wow-sound-effect.mp3', rel=-6.0), lab(4, '*it IS him: Dylan Harper*', 985, T(4, 51.35), SEGS[4]['s1']),
        dict(k='cflash', t=c(5)), dict(k='ipop', img='speed trying not to scream.jpeg', t=t(6, 59.55), sfx='vine-boom.mp3', rel=-6.0)]
