# Nico "is this a cult?": "so this is a CULT, essentially?" "NO, we just started literally TODAY. how can it be a cult?" -> "I'm trying to JOIN" -> "one of the 10 COMMANDMENTS" -> "let's just say it's a CULT" "LET'S SAY it's a cult" -> "do we sign a CONTRACT?" "HALF of your TRUST FUND" -> You have been removed
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import piece, setup, HQ
S = '/tmp/claude-0/s/873993270388/scratchpad'; YEL = (251, 255, 0)
# cult = c23 from 34:05. Only one tile at a time, names (bottom left of the tiles) and burned-in words stay outside. RI = host tile, JJ = hooded friend tile, R(x) / N(x) = close-ups
RI = (950, 212, 290); JJ = (1520, 212, 290); JO = (950, 512, 290)
def R(x=960, h=860): return (x, 435, h)
PIECES = [
    piece('cult', [(27.41, 'so'), (27.63, 'this is'), (27.78, 'a'), (27.90, 'CULT,'), (28.54, 'essentially?')], [(0, R(930), 0), (28.333, JJ, 0), (29.0, R(), 0)], gamma=1.25, limit=29.95, mute=True),
    piece('cult', [(29.98, 'NO,'), (30.21, 'we'), (30.38, 'just'), (30.57, 'STARTED'), (30.91, 'the program'), (31.59, 'like'), (31.71, 'literally'), (32.10, 'TODAY.'), (32.42, 'how can'), (32.67, 'it'), (32.75, 'be a'), (33.02, 'CULT?')], [(0, RI, 0), (31.6, R(), 0), (32.4, R(), 0)], limit=33.35),
    piece('cult', [(33.65, 'it'), (33.71, 'SEEMS'), (33.86, 'like a'), (34.09, 'CULT'), (34.43, 'to me.')], [(0, R(880), 0), (34.667, R(), 0)], gamma=1.2, limit=36.88),
    piece('cult', [(40.08, "I'm"), (40.41, 'trying to'), (40.72, 'JOIN.'), (41.26, "that's"), (41.46, 'actually'), (41.59, 'kind of'), (41.72, 'what'), (41.88, 'I was'), (42.16, 'LOOKING'), (42.28, 'for.')], [(0, R(990), 0), (40.333, R(960), 0), (41.133, (960, 537, 290), 0), (42.533, (960, 525, 290), 0)], limit=42.72),
    piece('cult', [(43.78, 'so'), (44.20, "here's"), (44.45, 'one of'), (44.97, 'the'), (45.02, 'TEN'), (45.70, 'COMMANDMENTS.')], [(0, RI, 0), (44.0, (960, 480, 940), 0)], limit=46.50),
    piece('cult', [(53.29, 'all right,'), (53.63, "let's just"), (53.80, 'say'), (54.04, "it's a"), (54.24, 'CULT.'), (54.51, 'like,'), (54.73, 'COME ON.'), (56.12, "LET'S"), (56.33, 'SAY'), (56.56, "it's a"), (56.77, 'CULT.')], [(0, R(990), 0), (54.0, R(1020), 0), (54.433, RI, 0), (55.533, R(900), 0), (56.1, R(925), 0), (56.933, RI, 0)], limit=57.22),
    piece('cult', [(72.58, 'do we'), (72.87, 'sign a'), (73.20, 'CONTRACT'), (73.66, 'or'), (73.84, 'no?'), (74.50, 'of'), (74.78, 'COURSE.')], [(0, R(1050), 0), (73.633, R(1020), 0), (74.067, R(1000), 0), (75.133, R(990), 0)], limit=75.08),
    piece('cult', [(75.73, 'and we'), (76.29, 'have to'), (76.92, 'TAKE'), (77.05, 'your...')], [(0, R(990), 0), (75.867, RI, 0), (77.567, R(960), 0)], limit=77.75),
    piece('cult', [(79.03, 'HALF'), (79.31, 'of your'), (79.61, 'TRUST'), (80.01, 'FUND.')], [(0, R(960), 0), (80.433, R(1010), 0), (81.1, (790, 540, 980), 0)], s0=78.95, limit=80.9, s1=82.6)]
T, SEGS = setup('cult', PIECES)
KSRC = SRC = '/dev/shm/k/cult.mkv'; WORDS = D + 'cult.json'; LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; SWOOSH = True; SEED = 84; SPD, PITCH = 1.05, 1.07
WM = (S + '/nico/wm.png', 540, 1580, 330)
PRE = 'deblock=filter=strong:block=8:alpha=0.12:beta=0.07:gamma=0.06:delta=0.05,hqdn3d=3:2:4:4,'
TITLE = ['He asked ^ONE ^QUESTION', 'in a *SELF *HELP group {1f480}']; TITLE_SIZE = 66
GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.08); MUSIC = ('@mistfulplays “sus” EXTENDED version ｜ start from 0.00.mp3', 0.0, -9.7)
JUMPS = (1, 2, 3, 4, 6, 7, 8); CUT_OK = {}
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    lab = lambda seg, text, y, a, b, **k: dict(k='track', seg=seg, text=text, at=(540, y), keys=[(a, 0, 0), (b, 0, 0)], **k)
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True), lab(1, '*the host*', 95, SEGS[1]['s0'], T(1, 31.6)),
        dict(k='flash', c='red', t=t(4, 45.72), sfx='metal-gear-solid-alert-sound-effect.mp3', rel=-8.0),
        dict(k='cflash', t=c(5)), dict(k='flash', c='green', t=t(5, 56.79), sfx='ding sfx.mp3', rel=-7.0),
        dict(k='flash', c='purple', t=t(8, 79.63), sfx='kaching-sound-fx.mp3', rel=-7.0), dict(k='hit', f='windows-error-sound_9PcNR0C.mp3', t=t(8, 81.15), rel=-5.0)]
