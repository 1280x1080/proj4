# Nico "book club": "I think the BOOK was LOW-KEY MID" -> host: "the book was Seven Husbands of Evelyn Hugo" "JJ, you want to go next?" -> nonsense -> "most of the characters were a W, but towards the end it became a WALKING L. let's be TBH here" -> he stares, frozen -> "sorry, my GAME FROZE" "no worries"
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import piece, setup, HQ
S = '/tmp/claude-0/s/873993270388/scratchpad'; YEL = (251, 255, 0)
NC = (950, 480, 940); NT = (952, 370, 336); HT = (300, 362, 308); LT = (1550, 370, 336)   # mi = c22 from 2:34. NC = close-up, NT / HT / LT = tiles of Nico, the host, a lady. Burned-in *random words* at y 980: crops end above it
PIECES = [
    piece('mi', [(34.76, 'I'), (34.89, 'think'), (35.05, 'the'), (35.30, 'BOOK'), (35.50, 'was'), (35.62, 'LOW-KEY'), (36.23, 'MID.'), (36.56, "I'm"), (36.72, 'not'), (36.91, 'even'), (37.03, 'gonna'), (37.26, 'CAP'), (37.45, 'right'), (37.67, 'now.')], [(0, NC, 0), (36.40, (952, 368, 312), 0), (37.40, LT, 0)], limit=37.99),
    piece('mi', [(16.36, 'the'), (16.48, 'BOOK'), (16.66, 'was'), (16.80, 'SEVEN'), (17.11, 'HUSBANDS'), (17.30, 'of'), (17.55, 'EVELYN'), (17.91, 'HUGO.')], [(0, (860, 480, 940), 0)], limit=18.30),
    piece('mi', [(22.98, 'JJ,'), (23.43, 'you'), (23.51, 'want to'), (23.73, 'GO'), (23.97, 'NEXT?')], [(0, (700, 480, 940), 0), (24.117, NT, 0)], limit=24.38),
    piece('mi', [(25.50, 'well'), (25.84, 'now'), (26.14, 'looking'), (26.36, 'at the'), (26.61, 'book'), (26.92, 'from a'), (27.18, 'DIFFERENT'), (27.49, 'PERSPECTIVE'), (27.95, 'of'), (28.01, 'course'), (28.70, 'as a'), (28.89, 'RETRO'), (29.35, 'PERSPECTIVE')], [(0, NT, 0), (25.733, NC, 0), (28.117, HT, 0)], limit=29.72, s1=30.42),
    piece('mi', [(39.67, 'because'), (39.84, 'like'), (40.06, 'well'), (40.30, 'MOST'), (40.47, 'of the'), (40.66, 'CHARACTERS'), (41.11, 'were'), (41.35, 'a'), (41.48, 'W'), (41.89, 'but'), (41.99, 'towards'), (42.24, 'the'), (42.34, 'END'), (43.23, 'it just'), (43.48, 'became'), (43.57, 'a'), (43.76, 'WALKING'), (44.12, 'L.'), (44.36, 'like'), (44.52, "let's"), (44.65, 'be'), (44.78, 'TBH'), (45.21, 'here,'), (45.41, 'you'), (45.52, 'know what'), (45.67, 'I'), (45.80, 'mean?'), (46.16, 'and...')], [(0, (960, 368, 312), 0), (39.80, (960, 373, 345), .3), (40.10, (960, 378, 412), .2), (40.30, (960, 385, 474), .2), (40.50, (960, 394, 532), .2), (40.70, (960, 402, 620), .3), (41.00, (962, 420, 770), .5), (41.50, (962, 455, 880), .7), (43.267, LT, 0), (44.25, NC, 0), (45.717, (950, 372, 326), 0), (46.5, (970, 445, 570), 1.2)], s1=47.75),
    piece('mi', [(49.78, 'SORRY,'), (50.22, 'my'), (50.35, 'GAME'), (50.57, 'FROZE.'), (50.96, 'my'), (51.23, 'BAD.'), (51.65, 'no,'), (51.88, 'no'), (51.98, 'WORRIES.')], [(0, (1020, 520, 790), 0), (49.683, NT, 0), (50.1, NC, 0), (50.833, HT, 0)], s0=49.0, limit=52.55),
    piece('mi', [], [(0, NC, 0)], s0=32.30, s1=33.36)]   # only pictures: his close-up for the first words (the recording shows the whole gallery there)
T, SEGS = setup('mi', PIECES); SEGS = SEGS[:6]
SEGS[0]['over'] = [(SEGS[0]['s0'], T(0, 35.633), T(6, 32.36), NC)]; SEGS[1]['over'] = [(T(1, 18.17), SEGS[1]['s1'] + 1, T(1, 17.2), (860, 480, 940))]
KSRC = SRC = '/dev/shm/k/mi.mkv'; WORDS = D + 'mi.json'; LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; SWOOSH = True; SEED = 75; SPD, PITCH = 1.05, 1.07
WM = (S + '/nico/wm.png', 540, 1580, 330)
PRE = 'deblock=filter=strong:block=8:alpha=0.12:beta=0.07:gamma=0.06:delta=0.05,hqdn3d=3:2:4:4,'
TITLE = ['When you join a ^BOOK ^CLUB', 'but never *READ the book {1f480}']; TITLE_SIZE = 66
GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.05); MUSIC = ('The Legend of Zelda Ocarina of Time Title Theme 近藤浩治 [Koji Kondo].mp3', 0.0, -8)
JUMPS = (2, 3, 4, 5); CUT_OK = {4: 'he only stares, that is the joke'}
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    lab = lambda seg, text, y, a, b, **k: dict(k='track', seg=seg, text=text, at=(540, y), keys=[(a, 0, 0), (b, 0, 0)], **k)
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True),
        dict(k='flash', c='red', t=t(0, 36.25), sfx='fahhh sfx.mp3', rel=-4.0, sdur=0.8), dict(k='cflash', t=c(1)),
        dict(k='ipop', img='an iq too high.jpeg', t=t(3, 29.50), sfx='pop_7e9Is8L.mp3', rel=-1.0),
        dict(k='hit', f='bell-miss.mp3', t=t(4, 44.14), rel=-12.0), dict(k='hit', f='loading-meme.mp3', t=t(4, 46.75), rel=-12.0, dur=1.6),
        dict(k='flash', c='red', t=t(5, 50.42), sfx='windows-error-sound_9PcNR0C.mp3', rel=-8.0)]
