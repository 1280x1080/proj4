# CoCo "the dress": "if I want something done I've got to do it MYSELF" -> tailor "too much WORK" -> "even I can do it" -> maid of honor's dress, LIME GREEN thread -> TERROR -> "sometimes you DON'T need to do things on your own"
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import piece, setup, HQ
S = '/tmp/claude-0/s/873993270388/scratchpad'
# v1 = vlog from 7:10, v2 = from 9:25 (2560x1440)
PIECES = [
    piece('v1', [(4.40, 'if'), (4.62, 'I'), (4.74, 'want'), (4.96, 'something'), (5.20, 'DONE'), (5.64, "I've"), (5.84, 'got to'), (6.24, 'do it'), (6.48, 'MYSELF')], [(0, (1400, 825, 1080), 0)]),
    piece('v1', [(29.48, 'I'), (29.62, 'brought'), (29.78, 'them all'), (30.10, 'to a'), (30.30, 'TAILOR')], [(0, (1390, 818, 1240), 0)], limit=30.46),
    piece('v1', [(34.76, 'he'), (34.92, 'was like'), (35.50, 'this is'), (35.86, 'TOO'), (36.02, 'MUCH'), (36.18, 'WORK')], [(0, (1395, 745, 1000), 0)], limit=36.66),
    piece('v1', [(40.84, 'I was'), (41.02, 'like'), (41.38, 'EVEN'), (41.64, 'I can'), (41.96, 'do it')], [(0, (1440, 815, 1180), 0)], limit=43.0),
    piece('v1', [(50.70, 'I did'), (51.10, 'SEW'), (51.56, 'my'), (51.84, 'maid of'), (52.14, 'honors'), (52.42, 'DRESS')], [(0, (1480, 765, 1020), 0)], limit=53.33),
    piece('v1', [(57.45, 'I just'), (57.64, 'happened'), (57.92, 'to use'), (58.32, 'LIME'), (58.66, 'GREEN'), (58.90, 'thread'), (59.14, 'because'), (59.34, 'I didnt'), (59.56, 'want to'), (59.70, 'use'), (59.82, 'all my'), (60.15, 'GOOD'), (60.36, 'thread')], [(0, (1420, 805, 1180), 0)], limit=60.74),
    piece('v1', [(65.20, 'the'), (65.70, 'SHEER'), (66.15, 'TERROR'), (66.74, 'on'), (67.52, 'everyones'), (68.18, 'FACE'), (68.42, 'when'), (68.86, 'she'), (69.09, 'came'), (69.36, 'upstairs'), (69.85, 'and'), (70.21, 'her dress'), (70.60, 'was'), (70.79, 'ALL'), (71.25, 'LIME'), (71.72, 'GREEN')], [(0, (1390, 785, 1040), 0), (67.4, (1420, 785, 1040), .6), (69.8, (1420, 785, 960), 1.6)], limit=72.06),
    piece('v2', [(3.95, 'sometimes'), (4.20, 'you'), (4.70, 'DONT'), (4.94, 'need to'), (5.18, 'do'), (5.28, 'things'), (5.44, 'on your'), (5.70, 'OWN')], [(0, (1210, 765, 1060), 0)], limit=5.95)]
T, SEGS = setup('dr', PIECES)
KSRC = SRC = '/dev/shm/k/dr.mkv'; WORDS = D + 'dr.json'; LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; SWOOSH = True; SEED = 91; SPD, PITCH = 1.05, 1.07
TITLE = ['%CoCo %Jones "fixed" her', "*BRIDESMAID'S dress ^HERSELF {1f480}"]; TITLE_SIZE = 58
GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.1); MUSIC = ('joyful - chess (slowed).mp3', 2.0, -8.2)
JUMPS = (2, 3, 4, 5, 6); CUT_OK = {}
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    lab = lambda seg, text, y, a, b, **k: dict(k='track', seg=seg, text=text, at=(540, y), keys=[(a, 0, 0), (b, 0, 0)], **k)
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True), dict(k='riser', t=c(1)), dict(k='cflash', t=c(1)),
        lab(1, '*bridesmaid dresses*', 95, SEGS[1]['s0'], SEGS[1]['s1']),
        dict(k='flash', c='green', t=t(5, 58.32), sfx='ding sfx.mp3', rel=-7.0),
        dict(k='flash', c='red', t=t(6, 66.18), sfx='fahhh sfx.mp3', rel=-7.0),
        dict(k='ipop', img='speed trying not to scream.jpeg', t=t(6, 68.2), sfx='shock sfx.mp3', rel=-8.0),
        dict(k='cflash', t=c(7))]
