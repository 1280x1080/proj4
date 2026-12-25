# Clix "gold ball": "if I make this ball, this is a PC, so this is a $3,000 ball" -> he misses, misses again, "I'm getting nervous" -> "PC, PC baby, $3,000 computer" -> the gold ball dances on the rim and drops in -> "free computer for the homie Strawberry! the one shot I made was the one that mattered"
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import setup, from_cuts, piece, HQ   # Dec 9 stream: ba = 1:46:46, bb = 1:55:55. Sub counter x > 1690, red goal bar x 60-640 / y > 850, stream logo y > 965: cropped out
def C(x, y=480, h=960): return (x, y, h)
PIECES, N = from_cuts('bl', dict(
    hook=[(0, C(1010, 470, 940), 0), (41.4, C(770, 470, 940), .35), (42.2, C(890, 470, 940), .3), (42.85, C(1040, 470, 940), .3), (43.5, C(870, 470, 940), .3), (44.25, C(1000, 470, 940), .3), (44.95, C(1110, 470, 940), .3), (46.0, C(1010, 470, 940), .4)],
    nerv=[(0, C(940, 425, 850), 0)], pc=[(0, C(1260, 430, 840), 0)],
    win=[(0, C(1080), 0), (61.0, C(1130), .3), (64.15, C(1210), .4), (65.15, C(1130), .3)]),
    fix={88: 'Coaching', 94: 'NERVOUS.', 107: 'PC,', 108: 'PC', 110: '$3,000', 111: '', 112: '', 113: 'COMPUTER!', 124: 'FREE', 125: 'COMPUTER', 129: 'STRAWBERRY!', 139: 'MATTERED.'}, gamma=dict(ba=1.12, bb=1.12), nerv=dict(s0=40.95))
PIECES[0][5][:] = [(41.17, 'And'), (41.34, 'if'), (41.49, 'I'), (41.69, 'make'), (41.85, 'this'), (41.95, 'BALL,'), (42.77, 'this'), (42.87, 'is'), (43.01, 'a'), (43.2, 'PC.'), (44.27, 'So'), (44.53, 'this'), (44.74, 'is'), (44.88, 'a'), (45.10, '$3,000'), (45.70, 'DOLLAR'), (46.2, 'BALL.')]   # listened
PIECES.insert(1, piece('bb', [], [(0, C(940, 425, 850), 0)], gamma=1.12, s0=37.64, s1=38.95))
p = PIECES[3] = (*PIECES[3][:2], 52.52, *PIECES[3][3:]); PIECES.insert(4, piece('bb', [], [(0, C(1260, 430, 840), 0), (52.56, C(470, 425, 830), .7), (54.12, C(720, 425, 830), .5)], gamma=1.12, s0=p[2], s1=55.15))   # same shot goes on, no visible cut
T, SEGS = setup('bl', PIECES)
KSRC = SRC = '/dev/shm/k/bl.mkv'; WORDS = D + 'bl.json'; WIN = (420, 1500); SWOOSH = True; SEED = 43; SPD = 1.05
TITLE = ['%Clix gets *ONE ^GOLD ^BALL', 'if it goes in = *FREE *PC {1f62d}{1f64f}']; TITLE_SIZE = 72
WM = ('/tmp/claude-0/s/601448848441/scratchpad/clix/logo/white.png', 540, 1602, 340)
PRE = 'deblock=filter=strong:block=8:alpha=0.12:beta=0.07:gamma=0.06:delta=0.05,hqdn3d=3:2:4:4,'
GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.12); MUSIC = ('Ts Pmo.mp3', 0.0, -9)
JUMPS = (2, 4)
IN = 53.88   # the gold ball drops through the rim
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True), dict(k='flash', c='green', t=t(0, 43.22), sfx='ding sfx.mp3', rel=-4.0), dict(k='riser', t=c(1)), dict(k='cflash', t=c(1)),
        dict(k='hit', f='bell-miss.mp3', t=t(1, 38.45), rel=-3.0), dict(k='hit', f='windows-error-sound_9PcNR0C.mp3', t=t(2, 41.98), rel=-5.0),
        dict(k='ipop', img='curry 1 percent shot.jpeg', t=t(2, 42.84), sfx='pop_7e9Is8L.mp3', rel=0.0),
        dict(k='cflash', t=c(3)), dict(k='riser', end='flash', t=t(4, IN), t0=t(4, 52.56)), dict(k='flash', c='green', t=t(4, IN), sfx='kaching-sound-fx.mp3', rel=0.0),
        dict(k='cflash', t=c(5)), dict(k='hit', f='correct sfx.mp3', t=t(5, 62.92), rel=-6.0), dict(k='ipop', img='squid game celebration.jpeg', t=t(5, 64.6), sfx='shock sfx.mp3', rel=-3.0),
        dict(k='hit', f='vine-boom.mp3', t=t(5, 65.42), rel=-3.0)]
