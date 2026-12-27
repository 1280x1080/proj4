# Clix "game point": he yells "YES! YES!" -> 45 seconds earlier he talks the dunker into shooting ("Duke's watching right now, they wanna RECRUIT you, but they gotta know if you're a SHOOTER") -> "GAME POINT. I wish you the best of luck" -> the dunker goes up and simply misses -> "YES! I DEFENDED the BEST DUNKER!" over a replay of the miss
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import piece, setup, HQ
S = '/tmp/claude-0/s/873993270388/scratchpad'; YEL = (251, 255, 0)
def C(x, y=405, h=810): return (x, y, h)   # gp = stream 1:28:38.6 (score board y > 815: never in the picture)
PIECES = [
    piece('gp', [(78.33, 'YES!')], [(0, C(545, 480, 620), 0), (78.7, C(680, 480, 640), .3), (79.05, C(735, 480, 620), .3)], gamma=1.3, limit=79.30, s0=78.15, s1=79.52),
    piece('gp', [(33.55, 'but'), (33.71, "DUKE'S"), (34.03, 'watching'), (34.27, 'right'), (34.35, 'now.'), (34.51, 'they'), (34.59, 'wanna'), (34.77, 'RECRUIT'), (35.13, 'you'), (35.40, 'but'), (35.52, 'they'), (35.78, 'gotta'), (35.96, 'KNOW'), (36.08, 'if'), (36.15, "you're"), (36.27, 'a'), (36.36, 'SHOOTER.')], [(0, C(560), 0), (34.5, C(730), .3), (34.85, C(890), .3), (35.2, C(1010), .25), (35.75, C(1230), .2), (36.0, C(1085), .2)], gamma=1.3, limit=36.76),
    piece('gp', [(38.87, 'I'), (38.95, "don't"), (39.10, 'need to'), (39.32, 'SHOOT.'), (39.78, 'they'), (39.90, 'gotta'), (40.12, 'KNOW'), (40.27, 'if'), (40.34, "you're"), (40.46, 'a'), (40.55, 'SHOOTER,'), (41.03, 'though.')], [(0, C(810), 0), (39.3, C(890), .3), (40.45, C(760), .15), (40.7, C(1040), .2), (41.1, C(900), .3)], gamma=1.3, limit=41.62, mute=True),
    piece('gp', [(61.99, 'hey,'), (62.27, 'GAME'), (62.51, 'POINT.'), (62.73, 'I'), (62.81, 'wish'), (62.89, 'you'), (62.97, 'the'), (63.05, 'BEST'), (63.21, 'of'), (63.29, 'LUCK.'), (63.53, 'I'), (63.69, 'appreciate'), (63.93, 'it.'), (64.17, 'I'), (64.25, 'wish'), (64.41, 'YOU'), (64.57, 'luck.')], [(0, C(930), 0), (62.75, C(800), .3), (63.42, C(1470), .2), (64.08, C(1020), .3)], gamma=1.3, limit=65.45),
    piece('gp', [(77.23, 'YES!')], [(0, C(1010), 0), (74.7, C(950), .4), (75.75, C(1115), .25), (77.02, C(376, 480, 540), 0)], gamma=1.3, s0=74.25, s1=77.95),
    piece('gp', [(79.63, 'YES!'), (80.03, 'I'), (80.19, 'DEFENDED'), (80.87, 'the'), (81.03, 'BEST'), (81.35, 'DUNKER!')], [(0, C(900, 440, 720), 0), (79.9, C(690, 420, 760), .3)], gamma=1.3, s0=79.52, limit=82.05)]
T, SEGS = setup('gp', PIECES)
SEGS[5]['over'] = [(T(5, 80.78), SEGS[5]['s1'] + 1, T(4, 75.98), (1025, 350, 660))]   # replay of the miss while he claims it
KSRC = SRC = '/dev/shm/k/gp.mkv'; WORDS = D + 'gp.json'; WIN = (420, 1500); SWOOSH = True; SEED = 80; SPD, PITCH = 1.05, 1.05
WM = ('/tmp/claude-0/s/601448848441/scratchpad/clix/logo/white.png', 540, 1602, 340)
PRE = 'deblock=filter=strong:block=8:alpha=0.12:beta=0.07:gamma=0.06:delta=0.05,hqdn3d=3:2:4:4,'
TITLE = ['*GAME *POINT against the', "world's ^BEST ^DUNKER {1f480}"]; TITLE_SIZE = 70
GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.05); MUSIC = ('aura_even.wav', 8.63, -9)   # phonk for the most undeserved celebration, the drop comes with "YES! I DEFENDED"
JUMPS = (2, 4, 5); CUT_OK = {0: 'he only yells', 4: 'he yells YES, the cut comes before the next yell'}
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    lab = lambda seg, text, y, a, b, x=540, **k: dict(k='track', seg=seg, text=text, at=(x, y), keys=[(a, 0, 0), (b, 0, 0)], **k)
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True), dict(k='riser', t=c(1)), dict(k='cflash', t=c(1)),
        lab(1, '*45 seconds earlier*', 95, SEGS[1]['s0'], T(1, 35.1)), dict(k='ipop', img='curry 1 percent shot.jpeg', t=t(1, 36.40), sfx='pop_7e9Is8L.mp3', rel=-4.0),
        lab(2, '*a shooter does not dunk*', 95, T(2, 39.75), SEGS[2]['s1'], c=YEL),
        dict(k='cflash', t=c(3)), dict(k='flash', c='green', t=t(3, 63.29), sfx='ding sfx.mp3', rel=-6.0),
        dict(k='flash', c='purple', t=t(4, 76.62), sfx='bell-miss.mp3', rel=-4.0), lab(4, '*he MISSED*', 95, T(4, 76.62), T(4, 77.60), c=YEL), lab(0, '*Clix*', 95, SEGS[0]['s0'], SEGS[0]['s1']),
        ]
