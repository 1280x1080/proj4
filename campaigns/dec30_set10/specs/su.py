# Nico "shut up and write": "I've done like SHUT UP and WRITE meetings before" "DON'T tell us to SHUT UP!" -> "that's the NAME of the program" -> "oh my gosh, SORRY" -> 1 minute later Dorothy: "this is nothing like shut up and write" -> "DOROTHY, SHUT UP. so basically"
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import piece, setup, HQ
S = '/tmp/claude-0/s/873993270388/scratchpad'; YEL = (251, 255, 0)
FULL = 1040; H = (1560, 706, 316); DO = (400, 695, 318); NI = (952, 362, 326); GL = (1556, 356, 320); RR = (930, 706, 316)   # su = c22 from 31:48. H = hooded friend, DO = Dorothy, NI = Nico, GL = man with glasses, RR = red rocks. Only one tile at a time: the names at the bottom left of the tiles stay outside
def N(x, h=FULL): return (x, 520, h)
PIECES = [
    piece('su', [(22.93, "I've"), (23.08, 'done'), (23.32, 'like'), (23.46, 'SHUT'), (23.69, 'UP'), (23.76, 'and'), (23.89, 'WRITE'), (24.07, 'meetings'), (24.65, 'before.'), (25.09, "DON'T"), (25.26, 'tell'), (25.49, 'us to'), (25.70, 'SHUT'), (26.12, 'UP!')], [(0, H, 0), (24.07, GL, 0), (25.0, N(1130), 0), (26.05, GL, 0)], limit=27.82),
    piece('su', [(27.82, 'NO,'), (28.11, 'no,'), (28.45, "that's the"), (28.95, "that's the"), (29.25, 'NAME'), (29.69, 'of the...'), (30.17, 'of the'), (30.37, 'PROGRAM.'), (30.89, "it's called"), (31.13, 'SHUT'), (31.41, 'UP'), (31.48, 'and'), (31.60, 'WRITE.')], [(0, H, 0), (28.9, N(1070), 0), (29.983, H, 0), (30.89, DO, 0), (31.75, N(930), 0)], limit=32.12),
    piece('su', [(32.12, 'OH...'), (32.90, 'oh my'), (33.18, 'GOSH.'), (33.56, 'SORRY!')], [(0, N(930), 0), (32.467, NI, 0), (33.483, N(930), 0)], limit=34.07),
    piece('su', [(90.42, 'this is'), (90.86, 'NOTHING'), (91.12, 'like'), (91.30, 'SHUT'), (91.64, 'UP'), (91.74, 'and'), (91.90, 'WRITE.')], [(0, N(960), 0), (92.033, DO, 0)], limit=92.22),
    piece('su', [(94.11, 'DOROTHY,'), (94.75, 'SHUT'), (95.00, 'UP.'), (95.44, 'so'), (95.77, 'BASICALLY')], [(0, N(900), 0), (94.717, N(1080), 0), (95.2, (1080, 520, 860), .45), (95.683, N(830), 0), (96.483, N(940), 0)], mute=True, s1=97.25)]
T, SEGS = setup('su', PIECES)
KSRC = SRC = '/dev/shm/k/su.mkv'; WORDS = D + 'su.json'; LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; SWOOSH = True; SEED = 74; SPD, PITCH = 1.05, 1.07
WM = (S + '/nico/wm.png', 540, 1580, 330)
PRE = 'deblock=filter=strong:block=8:alpha=0.12:beta=0.07:gamma=0.06:delta=0.05,hqdn3d=3:2:4:4,'
TITLE = ['He thought they told him', 'to ^SHUT ^UP {1f480}']; TITLE_SIZE = 70   # does not give away that it is a name (blind viewer 12-27)
GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.1); MUSIC = ('@mistfulplays “sus” EXTENDED version ｜ start from 0.00.mp3', 0.0, -9.7)
JUMPS = (1, 2, 4); CUT_OK = {4: 'quiet laughing after SO BASICALLY, no words'}
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    lab = lambda seg, text, y, a, b, **k: dict(k='track', seg=seg, text=text, at=(540, y), keys=[(a, 0, 0), (b, 0, 0)], **k)
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True),
        dict(k='flash', c='red', t=t(0, 25.74), sfx='fahhh sfx.mp3', rel=-10.0, sdur=0.9), dict(k='flash', c='green', t=t(1, 31.16), sfx='ding sfx.mp3', rel=-9.0),
        dict(k='cflash', t=c(3)), lab(3, '*1 minute later*', 95, SEGS[3]['s0'], T(3, 91.2)), lab(3, '*this is Dorothy*', 95, T(3, 91.25), SEGS[3]['s1'], c=YEL),
        lab(4, '*now he uses it*', 95, SEGS[4]['s0'], T(4, 95.60), c=YEL),
        dict(k='hit', f='vine-boom.mp3', t=t(4, 95.26), rel=-11.0), dict(k='ipop', img='speed try not to laugh.jpeg', t=t(4, 96.35), sfx='pop_7e9Is8L.mp3', rel=0.0)]
