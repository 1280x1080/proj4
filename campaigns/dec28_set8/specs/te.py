# Clix "his waiter became his teacher": "I'm not gonna lie, I just got cooked" -> how it started: a waiter brings the wings, "yeah, I work here, man" -> 1v1, the ball goes between Clix's legs, shot in -> the same man teaches him the move: "go in, bring it back" -> "I hit you earlier, you opened up, then I went between your legs" (flashback) -> Clix does it himself, "I like that, bro, solid"
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import setup, piece, HQ   # Dec 9 stream: A = 0:46:58.6, B = 0:51:30, C = 0:55:30, D = 2:22:50. Sub counter x > 1690, stream logo y > 965, score board y > 815
def C(x, y=480, h=960): return (x, y, h)
PIECES = [
    piece('C', [(237.2, "You're"), (237.4, 'actually...'), (237.62, "I'm"), (237.7, 'not'), (237.75, 'gonna'), (237.85, 'lie,'), (238.1, 'I'), (238.16, 'just'), (238.26, 'got'), (238.45, 'COOKED.')], [(0, C(950, 520, 900), 0), (238.0, C(1080, 480, 720), .5)], limit=239.15, gamma=1.75),
    piece('A', [(19.88, 'Got'), (19.96, 'some'), (20.08, 'WINGS'), (20.3, 'for'), (20.44, 'you,'), (20.62, 'some'), (20.72, 'NUGGETS.')], [(0, C(1180, 600, 900), 0), (19.95, C(1000, 620, 900), .25), (20.25, C(700, 620, 900), .25), (20.65, C(800, 540, 960), .2), (21.0, C(960, 500, 900), .2)], limit=21.66, gamma=1.18),
    piece('A', [(223.4, 'Yeah,'), (223.68, 'I'), (223.76, 'WORK'), (223.88, 'HERE,'), (224.06, 'man.')], [(0, C(880, 440, 880), 0), (223.7, C(1010, 440, 880), .5)], limit=224.3, gamma=1.1),
    piece('B', [], [(0, C(860, 560, 860), 0), (204.15, C(790, 600, 760), .25), (205.2, C(850, 540, 900), .3), (206.1, C(870, 520, 900), .2), (206.62, C(985, 620, 900), 0)], gamma=1.2, s0=203.0, s1=208.4),
    piece('D', [(102.45, 'Go'), (102.65, 'IN,'), (103.0, 'and'), (103.1, 'then'), (103.22, 'BRING'), (103.4, 'it'), (103.52, 'BACK.')], [(0, C(900), 0)], gamma=1.3, limit=105.3),
    piece('D', [(124.0, 'I'), (124.25, 'HIT'), (124.45, 'you'), (124.62, 'EARLIER,'), (125.1, 'like'), (125.24, 'you'), (125.42, 'OPENED'), (125.62, 'UP,'), (125.86, 'then'), (125.96, 'I'), (126.02, 'went'), (126.12, 'BETWEEN'), (126.36, 'your'), (126.5, 'LEGS.')], [(0, C(680), 0), (125.0, C(790), .3)], limit=126.72, gamma=1.3),
    piece('D', [(139.1, 'IN'), (139.2, 'and'), (139.32, 'OUT.'), (139.82, 'CROSS.'), (141.02, 'BOOM.'), (141.42, 'BOOM.'), (143.42, 'I'), (143.55, 'LIKE'), (143.72, 'that,'), (143.9, 'bro.')], [(0, C(900), 0), (140.5, C(880), .3), (141.2, C(1000), .3), (141.75, C(1050), .2)], limit=144.45, gamma=1.3)]
T, SEGS = setup('te', PIECES, mirror=())
SEGS[5]['over'] = [(T(5, 123.4), T(5, 124.45), T(5, 126.55), (860, 430, 860)), (T(5, 125.45), T(5, 127.6), T(3, 203.65), (800, 640, 640))]   # the camera whips over from the hoop at the start; flashback: the ball goes between his legs
SEGS[6]['over'] = [(T(6, 142.05), T(6, 145.5), T(5, 126.3), (1080, 460, 860))]   # his smile instead of the missed shot
KSRC = SRC = '/dev/shm/k/te.mkv'; WORDS = D + 'te.json'; WIN = (420, 1500); SWOOSH = True; SEED = 51; SPD, PITCH = 1.05, 1.05
TITLE = ['His ^WAITER cooked %Clix', 'then became his *TEACHER {1f62d}{1f64f}']; TITLE_SIZE = 60
WM = ('/tmp/claude-0/s/601448848441/scratchpad/clix/logo/white.png', 540, 1602, 340)
PRE = 'deblock=filter=strong:block=8:alpha=0.12:beta=0.07:gamma=0.06:delta=0.05,hqdn3d=3:2:4:4,'
GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.12); MUSIC = ('joyful - chess (slowed).mp3', 2.0, -9)
JUMPS = (5,)
G = (130, 255, 20)
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True), dict(k='riser', t=c(1)), dict(k='cflash', t=c(1)),
        dict(k='cflash', t=c(2)), dict(k='track', seg=2, text='*The Professor*', c=G, keys=[(T(2, 223.32), 860, 190), (T(2, 223.8), 960, 170), (T(2, 224.4), 1100, 160)]),
        dict(k='cflash', t=c(3)), dict(k='flash', c='red', t=t(3, 204.5), sfx='fahhh sfx.mp3', rel=-3.0, sdur=1.0), dict(k='flash', c='green', t=t(3, 207.3), sfx='kaching-sound-fx.mp3', rel=-1.0),
        dict(k='cflash', t=c(4)), dict(k='cflash', t=c(6)),
        dict(k='ipop', img='absolute cinema.jpeg', t=t(6, 141.95), sfx='shock sfx.mp3', rel=-6.0),
        dict(k='hit', f='correct sfx.mp3', t=t(6, 144.05), rel=-3.5)]
