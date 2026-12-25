# Nico "cryptid meeting": "anyone have any favorite cryptids?" "oh me, absolutely, number seven" -> "is there a list that we don't see? number seven?" -> "what is cryptids?" -> "all right, we're getting to the root of this", "isn't this a cryptid meeting? shouldn't you know what a cryptid is?" -> "no, I do. Number seven is my favorite, easily" -> "what is number seven?"
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import setup, piece, HQ   # cr = c23 from 24:44. Burned-in captions at y > 927. Gallery: only single tiles
S = '/tmp/claude-0/s/873993270388/scratchpad'
def C(x): return (x, 435, 868)
JJ = (1524, 538, 300); MAN = (393, 538, 300)
PIECES = [
    piece('cr', [(6.28, 'So'), (6.78, 'anyone'), (7.04, 'have'), (7.24, 'any'), (7.48, 'favorite'), (7.76, 'CRYPTIDS?')], [(0, C(1000), 0)]),
    piece('cr', [(9.22, 'Oh'), (9.36, 'ME,'), (10.26, 'absolutely.'), (10.98, "I'm"), (11.06, 'gonna'), (11.16, 'have'), (11.32, 'to'), (11.34, 'go'), (11.5, 'with'), (11.66, 'NUMBER'), (11.82, 'SEVEN.'), (12.58, 'Number'), (12.62, 'SEVEN?')], [(0, C(915), 0), (9.7667, JJ, 0), (10.2333, C(915), 0), (10.8667, JJ, 0), (12.3, C(880), 0)], limit=13.1),
    piece('cr', [(15.44, "I'm"), (15.62, 'not'), (15.8, 'sure'), (16.12, "I'm"), (16.86, 'AWARE'), (16.98, 'of'), (17.14, 'that'), (17.28, 'one.')], [(0, C(1040), 0)], limit=17.58, lead=0.06),
    piece('cr', [(20.78, 'Is'), (21.1, 'there'), (21.28, 'a'), (21.5, 'LIST'), (21.8, 'that'), (22.18, "you're"), (22.94, 'looking'), (23.18, 'at'), (23.48, 'that'), (23.62, 'we'), (23.8, "DON'T"), (24.04, 'SEE?'), (24.28, 'Number'), (24.7, 'SEVEN?')], [(0, C(690), 0), (21.5333, C(960), 0), (22.4, C(1040), 0), (23.3, JJ, 0), (24.2333, (960, 500, 600), 0)], limit=25.38),
    piece('cr', [(32.64, 'What'), (32.72, 'is'), (32.84, 'CRYPTIDS?')], [(0, C(915), 0)], limit=33.22),
    piece('cr', [(34.6, 'All'), (35.0, 'right,'), (35.24, "we're"), (35.48, 'getting'), (35.68, 'to'), (35.86, 'the'), (36.0, 'ROOT'), (36.16, 'of'), (36.32, 'this.')], [(0, (960, 500, 600), 0), (35.2667, C(960), 0)], limit=36.6),
    piece('cr', [(39.8, "Isn't"), (40.18, 'this'), (40.36, 'a'), (40.56, 'CRYPTID'), (40.98, 'meeting?'), (41.34, 'Like,'), (41.62, "shouldn't"), (41.86, 'you'), (41.98, 'KNOW'), (42.14, 'what'), (42.24, 'a'), (42.36, 'cryptid'), (42.66, 'IS?')], [(0, C(960), 0), (41.4, MAN, 0)], limit=42.94),
    piece('cr', [(42.96, 'No,'), (43.18, 'I'), (43.32, 'DO.'), (43.46, 'Number'), (43.82, 'SEVEN'), (44.14, 'is'), (44.34, 'gonna'), (44.5, 'have'), (44.64, 'to'), (44.72, 'be'), (44.82, 'my'), (44.98, 'FAVORITE'), (45.22, 'for'), (45.4, 'sure,'), (45.62, 'EASILY.'), (46.0, 'What'), (46.24, 'is'), (46.38, 'NUMBER'), (46.64, 'SEVEN?')], [(0, C(915), 0), (46.0333, C(800), 0)], limit=47.1)]
T, SEGS = setup('cr', PIECES, mirror=(2, 7))   # two cuts are flipped (no text in the picture)
KSRC = SRC = '/dev/shm/k/cr.mkv'; WORDS = D + 'cr.json'; LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 55
TITLE = ['%Bro joined a ^CRYPTID ^MEETING', 'and has *NO *IDEA what that is {1f62d}{1f64f}']
WM = (S + '/nico/wm.png', 540, 1580, 330); SEED = 54; SPD, PITCH = 1.05, 1.07; SWOOSH = True; GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.0); MUSIC = ('The Legend of Zelda Ocarina of Time Title Theme 近藤浩治 [Koji Kondo].mp3', 0.0, -10.5)
PRE = 'deblock=filter=strong:block=8:alpha=0.12:beta=0.07:gamma=0.06:delta=0.05,hqdn3d=3:2:4:4,'
JUMPS = (1, 2, 3, 4, 5, 7)
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True),
        dict(k='flash', c='green', t=t(1, 11.7), sfx='correct sfx.mp3', rel=-7.0), dict(k='ipop', img='an iq too high.jpeg', t=t(1, 12.24), sfx='shock sfx.mp3', rel=-13.0),
        dict(k='riser', end='flash', t=t(4, 32.9), t0=c(3) + 1), dict(k='flash', c='red', t=t(4, 32.9), sfx='fahhh sfx.mp3', rel=-9.5, sdur=1.0),
        dict(k='cflash', t=c(6)), dict(k='flash', c='green', t=t(7, 45.0), sfx='anime-wow-sound-effect.mp3', sdur=0.9, rel=-12.5),
        dict(k='flash', c='red', t=t(7, 46.42), sfx='ceeday-huh-sound-effect (1).mp3', rel=-10.0)]
