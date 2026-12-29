# CoCo "the warrior": too much like HEY, then GRR -> this week is about League of Legends -> most rehearsing ever (just kidding) -> SHOW TIME -> "DAMN it's a lot of people out there"
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import piece, setup, HQ
S = '/tmp/claude-0/s/873993270388/scratchpad'
# vlog ep 4 (2560x1440): w1 from 0:02, w2 from 3:01, w3 from 3:54, w4 from 5:26
W = lambda s, d: [(round(float(x.split('@')[1]) - d, 3), x.split('@')[0].replace('_', ' ')) for x in s.split()]
PIECES = [
    piece('w3', W("sometimes@237.40 I@237.66 FORGET@237.86 that@238.06 im@238.22 SUPPOSED@238.34 to_be@238.46 a@238.68 CHARACTER@238.76 and@238.98 im@239.16 too_much@239.36 like@239.62 HEY@240.48 and_then@240.74 im_like@240.90 mm_mm@241.36 GRR@241.58 I@242.20 FORGET@242.46 I@243.90 have_to@244.08 be@244.26 WARRIOR@244.38", 234), [(0, (1290, 640, 1240), 0), (4.9, (1060, 640, 1240), .5), (7.8, (1080, 610, 1080), .5)], limit=11.64),
    piece('w1', W("this@5.58 week@5.74 is@5.98 about@6.46 LEAGUE@6.66 of@7.08 LEGENDS@7.40", 2), [(0, (1190, 640, 1200), 0)], limit=6.7),
    piece('w2', W("so@183.86 BASICALLY@183.92 weve_been@184.38 REHEARSING@184.58 this_is@184.82 the@185.10 MOST@185.20 REHEARSING@185.34 ive_EVER@185.74 done@186.10 NO@186.48 im@186.60 just@186.66 KIDDING@186.74", 181), [(0, (1080, 700, 1300), 0), (5.2, (1210, 690, 1180), .5)], limit=6.56),
    piece('w4', W("GIRL@328.66 its@329.38 SHOW@329.64 TIME@329.78 finally@330.54 im@331.02 gonna@331.28 hit@331.40 the@331.56 STAGE@331.70 after@331.90 all_of_these@332.14 FREAKING@332.54 days@332.72 of@333.24 PREPARATION@333.36", 326), [(0, (1180, 700, 1300), 0), (5.0, (1420, 700, 1300), .6)], limit=8.30),
    piece('w4', W("DAMN@342.00 its@342.20 a@342.26 LOT@342.34 of@342.44 PEOPLE@342.50 out@342.68 THERE@342.84 alright@343.14 this_has@343.58 been@343.84 CUTE@343.94", 326), [(0, (1360, 840, 1200), 0)], limit=18.48)]
T, SEGS = setup('wa', PIECES)
KSRC = SRC = '/dev/shm/k/wa.mkv'; WORDS = D + 'wa.json'; LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; SWOOSH = True; SEED = 101; SPD, PITCH = 1.05, 1.07
TITLE = ['%CoCo %Jones had to be a ^WARRIOR', 'but she is *TOO *NICE {1f62d}{1f64f}']; TITLE_SIZE = 58
GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.12); MUSIC = ('aura_even.wav', 0.0, -8.0)
JUMPS = (); CUT_OK = {}
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    lab = lambda seg, text, y, a, b, **k: dict(k='track', seg=seg, text=text, at=(540, y), keys=[(a, 0, 0), (b, 0, 0)], **k)
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True), dict(k='riser', t=c(1)), dict(k='cflash', t=c(1)), dict(k='cflash', t=c(2)), dict(k='cflash', t=c(3)), dict(k='cflash', t=c(4)),
        lab(1, '*days before the show*', 95, SEGS[1]['s0'], SEGS[1]['s1']), lab(4, '*seconds before the stage*', 985, SEGS[4]['s0'], SEGS[4]['s1']),
        dict(k='flash', c='green', t=t(3, 3.64), sfx='ding sfx.mp3', rel=-7.0), dict(k='flash', c='red', t=t(4, 16.0), sfx='fahhh sfx.mp3', rel=-7.0)]
