# Nico "plus one": "did you RSVP for the meeting?" "I was SUSIE'S PLUS ONE" -> Susie: "I DON'T know, JJ" -> host stares -> "maybe Susie's pulling a LEG, or like a JOKE" -> "if I don't see you in the list" -> "I was really looking FORWARD to this, I'd really like to STAY" -> Susie: "NEVER SAW him before or HEARD of him"
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import piece, setup, HQ
S = '/tmp/claude-0/s/873993270388/scratchpad'; YEL = (251, 255, 0)
def A(x, h=940): return (x, 480, h)   # po = c23 from 19:08. Names at the bottom left: cropped away
PIECES = [
    piece('po', [(15.07, 'JJ,'), (15.43, 'Joe,'), (15.78, 'did'), (15.91, 'you'), (16.22, 'RSVP'), (17.07, 'for the'), (17.35, 'MEETING'), (17.66, 'here?'), (17.93, 'because...'), (18.32, 'I'), (18.47, 'was'), (18.63, "SUSIE'S"), (19.09, 'PLUS'), (19.32, 'ONE.')], [(0, A(980), 0), (18.167, A(800), 0), (18.967, A(930), 0), (19.633, A(960), 0)], limit=19.78),
    piece('po', [(20.21, 'I'), (20.39, "DON'T"), (20.63, 'KNOW,'), (20.91, 'JJ.')], [(0, A(950), 0), (21.433, A(500), 0)], s1=22.12),
    piece('po', [], [(0, A(700), 0), (27.133, A(940), 0)], s0=26.28, s1=27.96),
    piece('po', [(28.11, 'I'), (28.18, "don't"), (28.23, 'know,'), (28.37, 'maybe'), (28.59, "SUSIE'S"), (29.14, 'like'), (29.25, 'pulling a'), (29.64, 'LEG'), (29.89, 'or'), (30.05, 'like a'), (30.23, 'JOKE.')], [(0, A(980), 0), (30.267, A(1050), 0)], limit=30.60, s1=31.9),   # somebody swears in the background after it: voice off, he only laughs
    piece('po', [(34.22, 'I'), (34.37, "don't"), (34.45, 'see'), (34.61, 'in the'), (34.77, 'LIST...')], [(0, A(880), 0), (34.9, (512, 290, 470), 0)], limit=35.01),
    piece('po', [(44.37, 'I'), (44.53, 'was'), (44.62, 'really'), (44.85, 'LOOKING'), (45.05, 'FORWARD'), (45.33, 'to this.'), (45.59, "I'd"), (45.89, 'really'), (46.17, 'like to'), (46.46, 'STAY.')], [(0, A(1060), 0)], limit=46.87, tail=.55),
    piece('po', [(51.11, 'I'), (51.19, "don't"), (51.35, 'KNOW'), (51.59, 'JJ.'), (52.47, 'NEVER'), (52.71, 'SAW'), (53.05, 'him'), (53.27, 'before'), (53.51, 'or'), (53.70, 'HEARD'), (53.94, 'of him.')], [(0, (540, 285, 460), 0), (52.24, A(940), 0)], limit=54.72, tail=.12)]
T, SEGS = setup('po', PIECES)
SEGS[5]['over'] = [(T(5, 46.72), SEGS[5]['s1'] + 1, T(5, 45.6), A(1060))]; SEGS[6]['over'] = [(T(6, 54.08), SEGS[6]['s1'] + 1, T(2, 27.16), A(940))]   # the recording jumps to the next call there
KSRC = SRC = '/dev/shm/k/po.mkv'; WORDS = D + 'po.json'; LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; SWOOSH = True; SEED = 76; SPD, PITCH = 1.05, 1.07
WM = (S + '/nico/wm.png', 540, 1580, 330)
PRE = 'deblock=filter=strong:block=8:alpha=0.12:beta=0.07:gamma=0.06:delta=0.05,hqdn3d=3:2:4:4,'
TITLE = ["He said he's ^SUSIE'S *PLUS *ONE", 'Susie is in the call {1f480}']; TITLE_SIZE = 64
GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.05); MUSIC = ('Fairy Spring - The Legend of Zelda The Wind Waker OST.mp3', 0.0, -9)
JUMPS = (1, 2, 3, 4, 5, 6); CUT_OK = {1: 'he laughs after JJ, no words'}
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    lab = lambda seg, text, y, a, b, **k: dict(k='track', seg=seg, text=text, at=(540, y), keys=[(a, 0, 0), (b, 0, 0)], **k)
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True),
        lab(0, '*this is JJ*', 95, T(0, 18.20), T(0, 19.60)), lab(1, '*this is Susie*', 95, SEGS[1]['s0'], T(1, 21.40)), lab(6, '*Susie*', 95, T(6, 52.30), T(6, 54.05)),
        dict(k='mup', t=t(3, 30.70), end=c(4), db=6),
        dict(k='flash', c='red', t=t(1, 20.41), sfx='bell-miss.mp3', rel=-2.0),
        dict(k='ipop', img='crying reading golden paper.jpeg', t=t(5, 46.60), sfx='studio-audience-awwww-sound-fx.mp3', rel=-12.0, sdur=1.3),
        dict(k='flash', c='red', t=t(6, 52.50), sfx='fahhh sfx.mp3', rel=-8.0, sdur=0.9), dict(k='hit', f='vine-boom.mp3', t=t(6, 54.30), rel=-6.0)]
