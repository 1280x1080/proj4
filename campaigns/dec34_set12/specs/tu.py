# CoCo "the truth": sometimes the truth HURTS -> what do girls need most -> just the TRUTH -> no one's telling them -> "HEY GIRL you might need to HUMBLE yourself a little bit"
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import piece, setup, HQ
S = '/tmp/claude-0/s/873993270388/scratchpad'
# vlog ep 4 (2560x1440): t1 from 12:22
W = lambda s, d: [(round(float(x.split('@')[1]) - d, 3), x.split('@')[0].replace('_', ' ')) for x in s.split()]
PIECES = [
    piece('t1', W("SOMETIMES@342.96 the@343.26 TRUTH@343.46 HURTS@343.60", 312), [(0, (1290, 560, 820), 0)], limit=32.3),
    piece('t1', W("what@315.20 do@315.28 you@315.38 THINK@315.56 GIRLS@315.74 need@316.16 MOST@316.40 right@316.70 NOW@316.92", 312), [(0, (1500, 720, 1300), 0)], limit=5.45),
    piece('t1', W("I@318.08 feel@318.14 like@318.34 GIRLS@318.44 need@318.70 JUST@318.94 the@319.16 TRUTH@319.38", 312), [(0, (1250, 580, 860), 0)], limit=8.45),
    piece('t1', W("ive@323.94 seen@324.20 a_lot@324.36 of@324.68 GIRLS@324.78 in@325.20 my@325.60 INDUSTRY@325.76 and@326.52 NO@326.56 ones@326.72 TELLING@326.92 them@327.12 the@327.32 TRUTH@327.46", 312), [(0, (1240, 580, 960), 0), (14.3, (1240, 560, 780), 1.2)], limit=16.4, tail=.08),
    piece('t1', W("ive@344.98 had@345.90 so@346.28 MUCH@346.52 GROWTH@346.74 through@347.80 those@348.06 CONVERSATIONS@348.56 that@349.56 I@350.00 didnt@350.16 NECESSARILY@350.42 wanna@350.84 HEAR@351.26 like@351.76 HEY@352.12 GIRL@352.36 you@352.58 MIGHT@352.66 need@352.78 to@352.94 HUMBLE@353.06 YOURSELF@353.32 a@353.54 little@353.68 BIT@353.80", 312), [(0, (1290, 580, 960), 0), (39.6, (1330, 520, 720), .4)], limit=42.12)]
T, SEGS = setup('tu', PIECES)
KSRC = SRC = '/dev/shm/k/tu.mkv'; WORDS = D + 'tu.json'; LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; SWOOSH = True; SEED = 102; SPD, PITCH = 1.05, 1.07
TITLE = ['%CoCo %Jones tells girls what', '*NOBODY in music ^TELLS them {1f64f}']; TITLE_SIZE = 58
GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.1); MUSIC = ('one_piece_mother_sea_even.wav', 0.5, -6.2)
JUMPS = (2,); CUT_OK = {}
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    lab = lambda seg, text, y, a, b, **k: dict(k='track', seg=seg, text=text, at=(540, y), keys=[(a, 0, 0), (b, 0, 0)], **k)
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True), dict(k='riser', t=c(1)), dict(k='cflash', t=c(1)), dict(k='cflash', t=c(3)), dict(k='cflash', t=c(4)),
        lab(1, '*at a charity for girls*', 95, SEGS[1]['s0'], SEGS[1]['s1']),
        dict(k='flash', c='green', t=t(2, 7.38), sfx='ding sfx.mp3', rel=-1.0), dict(k='flash', c='red', t=t(4, 41.06), sfx='fahhh sfx.mp3', rel=-8.0)]
