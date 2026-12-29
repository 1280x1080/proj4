# CoCo "practice in the mirror": last run through -> you NEED to be prepared, a test, an essay, a tough conversation -> most practice ever -> the stage -> "this was a FUN experience"
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import piece, setup, HQ
S = '/tmp/claude-0/s/873993270388/scratchpad'
W = lambda s, d: [(round(float(x.split('@')[1]) - d, 3), x.split('@')[0].replace('_', ' ')) for x in s.split()]
# vlog ep 4 (2560x1440): p3 from 4:47, p4 from 4:30, p6 from 6:34
PIECES = [
    piece('p3', W("GIRL@304.67 PRACTICE@305.07 that@305.39 SHT@305.55 in_the@305.79 MIRROR@305.95", 287), [(0, (1700, 800, 1240), 0), (18.6, (1450, 800, 1240), .6)], limit=19.75),
    piece('p3', W("LAST@288.99 run@289.39 through@289.71 BEFORE@290.11 this@290.43 sht@290.67 is@291.07 ACTUALLY@291.31 REAL@291.63", 287), [(0, (1500, 740, 1240), 0)], limit=6.1),
    piece('p3', W("this_just@294.99 SHOWS@295.47 you_guys@295.71 when_you@296.27 VALUE@296.67 SOMETHING@297.07", 287), [(0, (1640, 740, 1240), 0), (9.4, (1800, 740, 1240), .8)], limit=11.8),
    piece('p3', W("you@299.15 really@299.31 NEED@299.47 to_be@299.63 PREPARED@299.71 I_dont@300.19 know_if@300.43 yall@300.59 got_a@300.83 TEST@301.07 or_an@301.31 ESSAY@301.55 coming@302.03 up@302.43 or_a@303.07 TOUGH@303.39 CONVERSATION@303.79", 287), [(0, (1850, 740, 1240), 0), (13.6, (1740, 740, 1240), .8), (15.4, (1580, 740, 1240), .8)], limit=17.6),
    piece('p3', W("this_is@306.66 the@307.07 MOST@307.15 PRACTICE@307.31 ive_EVER@307.63 had@308.11 for@308.27 ANYTHING@308.51 for@309.15 REAL@309.55", 287), [(0, (1450, 790, 1240), 0)], limit=23.2),
    piece('p4', [], [(0, (1150, 680, 1200), 0)], s0=1.5, s1=3.6),
    piece('p6', W("THIS@395.99 was@396.23 a@396.39 FUN@396.47 EXPERIENCE@396.71", 394), [(0, (1000, 660, 1240), 0)], limit=3.6, s1=4.3)]
T, SEGS = setup('mi', PIECES)
KSRC = SRC = '/dev/shm/k/mi.mkv'; WORDS = D + 'mi.json'; LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; SWOOSH = True; SEED = 112; SPD, PITCH = 1.05, 1.07
TITLE = ['%CoCo %Jones has the best ^ADVICE', 'before something *SCARY {1f64f}']; TITLE_SIZE = 60
GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.1); MUSIC = ('Fairy Spring - The Legend of Zelda The Wind Waker OST.mp3', 0.0, -8.0)
GAIN = {5: -9}; JUMPS = (2, 3, 4); CUT_OK = {}
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    lab = lambda seg, text, y, a, b, **k: dict(k='track', seg=seg, text=text, at=(540, y), keys=[(a, 0, 0), (b, 0, 0)], **k)
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True), dict(k='riser', t=c(1)), dict(k='cflash', t=c(1)), dict(k='cflash', t=c(5)), dict(k='cflash', t=c(6)),
        lab(1, '*backstage at LoL Worlds*', 95, SEGS[1]['s0'], SEGS[1]['s1']), lab(5, '*on stage*', 95, SEGS[5]['s0'], SEGS[5]['s1']), lab(6, '*after the show*', 95, SEGS[6]['s0'], SEGS[6]['s1']),
        dict(k='flash', c='red', t=t(3, 14.07), sfx='windows-error-sound_9PcNR0C.mp3', rel=-7.0), dict(k='flash', c='green', t=t(6, 2.47), sfx='ding sfx.mp3', rel=-6.0)]
