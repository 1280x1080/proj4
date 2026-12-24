# Clix: "I gotta feed their grandkids" -> winner "Yeeting Grandmas" followed 3 hours ago -> "we got a granny in the chat" -> "a grandma's in your arms, are you going to prevail?" -> the pro dunker hits his shots, "125" -> "$125 in Buffalo Wild Wings credit" -> later at the table: "I just saw Yeeting Grandmas, he said thank you Hazard"
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import setup, piece, HQ   # Dec 9 stream: ga = 1:57:07.5, gc = 1:59:49, gb = 2:40:37.4 (each file starts there). Sub counter + red logo x > 1690, stream logo y > 965, shot counter bottom left: cropped out
def C(x, h=900, y=None): return (x, y or h / 2 + 2, h)
CLIX, PROF, NAME = (372, 418, 254), (172, 420, 254), (802, 392, 254)   # camera box and winner window on his screen
FEED = [(51.06, 'Are'), (51.26, 'you'), (51.38, 'going'), (51.5, 'to'), (51.6, 'PREVAIL?'), (52.36, 'I'), (52.42, 'gotta'), (52.5, 'FEED'), (52.64, 'their'), (52.78, 'GRANDKIDS!')]
PIECES = [
 piece('gc', FEED, [(0, C(1240), 0)], limit=53.3, gamma=1.28),
 piece('ga', [(52.3, 'Followed'), (52.5, 'me'), (52.62, 'THREE'), (53.0, 'HOURS'), (53.44, 'ago,'), (53.96, "Yeeting's"), (54.58, 'GRANDMA.')], [(0, CLIX, 0), (52.95, NAME, .25)], limit=55.22, gamma=1.18),
 piece('ga', [(57.86, 'We'), (58.3, 'got'), (58.74, 'a'), (58.84, 'GRANNY'), (59.14, 'in'), (59.2, 'the'), (59.32, 'CHAT!')], [(0, PROF, 0)], limit=59.56, gamma=1.18),
 piece('gc', [(49.0, 'A'), (49.74, "GRANDMA'S"), (50.3, 'in'), (50.46, 'your'), (50.62, 'ARMS.')] + FEED, [(0, C(880), 0), (50.9, C(1240), .35)], limit=53.3, gamma=1.28),
 piece('gc', [(58.42, 'GO!')], [(0, C(1250, 860), 0), (59.95, C(940, 860), 0)], s0=58.36, s1=61.05, gamma=1.24),
 piece('gc', [(79.78, '125!')], [(0, C(1245, 860), 0), (79.02, (560, 330, 640), .22)], s0=78.45, gamma=1.24),
 piece('gc', [(94.98, 'CONGRATULATIONS.'), (95.82, '$125'), (95.96, 'in'), (96.46, 'BUFFALO'), (96.76, 'WILD'), (97.0, 'WINGS'), (97.16, 'credit!')], [(0, C(800, 860), 0)], gamma=1.24),
 piece('gb', [(19.72, 'I'), (20.28, 'just'), (20.48, 'saw'), (20.64, 'YEETING'), (21.1, 'GRANDMAS.'), (21.52, 'He'), (21.68, 'said'), (21.8, 'THANK'), (22.08, 'you,'), (22.24, 'HAZARD.'), (22.52, "LET'S"), (22.94, 'GO!')], [(0, (640, 520, 980), 0)], limit=24.04, gamma=1.12),
]
T, SEGS = setup('gr', PIECES)
KSRC = SRC = '/dev/shm/k/gr.mkv'; WORDS = D + 'gr.json'; WIN = (420, 1500); SWOOSH = True; SEED = 29; SPD = 1.05
TITLE = ['%Clix gave a *GRANDMA', '^$125 of ^FREE ^WINGS {1f62d}{1f64f}']; TITLE_SIZE = 70
WM = ('/tmp/claude-0/s/601448848441/scratchpad/clix/logo/white.png', 540, 1602, 340)
PRE = 'deblock=filter=strong:block=8:alpha=0.12:beta=0.07:gamma=0.06:delta=0.05,hqdn3d=3:2:4:4,'
GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.1); MUSIC = ('Ts Pmo.mp3', 0.0, -9)
JUMPS = (2, 4, 5, 6); CUT_OK = {4: 'only GO!, then the shot: the crowd may be heard'}
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True), dict(k='riser', t=c(1)), dict(k='cflash', t=c(1)),
        dict(k='hit', f='ceeday-huh-sound-effect (1).mp3', t=t(1, 54.98), rel=-7.0, dur=.9),
        dict(k='cflash', t=c(3)),
        dict(k='ipop', img='crying reading golden paper.jpeg', t=t(3, 53.16), sfx='studio-audience-awwww-sound-fx.mp3', rel=-8.0, sdur=1.3),
        dict(k='riser', end='flash', t=t(4, 60.42), t0=t(4, 58.7)), dict(k='flash', c='green', t=t(4, 60.42), sfx='kaching-sound-fx.mp3', rel=-4.0),
        dict(k='flash', c='green', t=t(5, 79.48), sfx='ding sfx.mp3', rel=-4.0),
        dict(k='ipop', img='squid game celebration.jpeg', t=t(6, 97.5), sfx='correct sfx.mp3', rel=-6.0),
        dict(k='cflash', t=c(7))]
