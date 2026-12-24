# Clix at the table: "1v1, first to 11, who's winning?" -> Hot Sauce: "people thought me and Professor was rivals, he never was my rival, he was my little brother" -> Clix asks the question -> "Sauce beat you? how bad?" -> "I told him he could do anything, I just shoot threes" -> The Professor: "I think so, yeah"
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import setup, piece, HQ   # Dec 9 stream: gd starts at 2:41:28.1. No overlays in this camera
def B(x, h=900, y=None): return (x, y or 500, h)
WIN11 = [(41.62, '1v1,'), (41.94, 'FIRST'), (42.06, 'to'), (42.22, '11,'), (42.48, "who's"), (42.72, 'WINNING?')]
PIECES = [
 piece('gd', WIN11, [(0, B(480, 950, 530), 0), (42.6, B(1330, 950, 530), .3)], limit=43.14),
 piece('gd', [(25.74, 'People'), (25.9, 'thought'), (26.14, 'me'), (26.32, 'and'), (26.5, 'PROFESSOR'), (26.68, 'was'), (26.88, 'RIVALS.'), (27.5, 'He'), (27.62, 'NEVER'), (27.78, 'was'), (27.96, 'my'), (28.1, 'rival.'), (28.4, 'He'), (28.42, 'was'), (28.48, 'my'), (28.54, 'LITTLE'), (28.66, 'BROTHER.')], [(0, B(1490, 860, 470), 0)], limit=29.1),
 piece('gd', [(37.46, 'I'), (37.54, 'gotta,'), (38.04, 'I'), (38.18, 'gotta'), (38.28, 'ask'), (38.4, 'a'), (38.52, 'QUESTION,'), (38.82, 'bro.'), (39.58, 'If'), (39.68, 'it'), (39.74, 'was'), (39.82, 'a'), (39.92, '1V1,'), (40.28, "who's"), (40.52, 'WINNING?')], [(0, B(620), 0)], limit=41.62, mute=True),
 piece('gd', [(50.58, 'Sauce'), (50.7, 'BEAT'), (51.06, 'you?'), (51.52, 'Back'), (51.7, 'in'), (51.8, 'the'), (51.88, 'day?'), (52.16, 'How'), (52.26, 'BAD?')], [(0, B(1385, 1000, 530), 0)], limit=52.58),
 piece('gd', [(55.36, 'It'), (55.4, 'was'), (55.45, 'one'), (55.5, 'game'), (55.66, 'I'), (55.82, 'CHALLENGED'), (56.12, 'him,'), (56.68, 'where'), (56.96, 'I'), (57.56, 'told'), (57.74, 'him'), (57.9, 'he'), (58.0, 'could'), (58.12, 'do'), (58.24, 'ANYTHING,'), (58.68, 'I'), (58.72, 'just'), (58.86, 'shoot'), (59.04, 'THREES.')], [(0, B(1240, 1000, 530), 0), (56.8, B(1180, 1000, 530), .5)], limit=59.56),
 piece('gd', [(60.44, 'I'), (60.56, 'THINK'), (60.7, 'so,'), (61.06, 'yeah.')], [(0, B(1470, 880, 470), 0)], limit=62.02, mute=True),
]
T, SEGS = setup('hs', PIECES)
KSRC = SRC = '/dev/shm/k/hs.mkv'; WORDS = D + 'hs.json'; WIN = (420, 1500); SWOOSH = True; SEED = 30; SPD = 1.05
TITLE = ['%Clix asked who wins,', '^Professor or *Hot *Sauce {1f62d}{1f64f}']; TITLE_SIZE = 68
WM = ('/tmp/claude-0/s/601448848441/scratchpad/clix/logo/white.png', 540, 1602, 340)
PRE = 'deblock=filter=weak:block=8,hqdn3d=2:1.5:4:4,'
GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.3); MUSIC = ('Subway Surfers.mp3', 0.0, -9)
JUMPS = (3, 4, 5)
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i); G = (130, 255, 20)
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True), dict(k='riser', t=c(1)), dict(k='cflash', t=c(1)),
        dict(k='track', seg=1, text='*Hot Sauce*', c=G, keys=[(T(1, 25.6), 1615, 128), (T(1, 26.6), 1650, 120), (T(1, 27.4), 1630, 105), (T(1, 28.2), 1655, 95), (T(1, 29.4), 1600, 105)]),
        dict(k='flash', c='red', t=t(1, 28.68), sfx='fahhh sfx.mp3', rel=-4.0, sdur=1.1),
        dict(k='cflash', t=c(2)),
        dict(k='track', seg=3, text='*The Professor*', c=G, keys=[(T(3, 50.4), 1490, 240), (T(3, 51.2), 1530, 235), (T(3, 51.8), 1535, 235), (T(3, 52.4), 1580, 290), (T(3, 53.0), 1580, 290)]),
        dict(k='hit', f='ceeday-huh-sound-effect (1).mp3', t=t(3, 52.5), rel=-7.0, dur=.9),
        dict(k='ipop', img='curry 1 percent shot.jpeg', t=t(4, 59.12), sfx='vine-boom.mp3', rel=-4.0),
        dict(k='flash', c='green', t=t(5, 61.1), sfx='correct sfx.mp3', rel=-6.0)]
