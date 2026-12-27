# BYB "twice": "can we get a DOUBLE? if it's a double, they gon' say it's JUICED though" -> how it started: first card, only 10 exist, "YES! out of TEN!" -> next pack, silence -> the SAME player again, signed, 1 of 10 -> hand on his mouth, falls backwards into the trash box -> "i can't even PROCESS it that fast. that is MIND-BOGGLING"
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import piece, setup, HQ   # BYB_HOOKS "trip + mind boggling.mp4" (720x1280). Burned-in title only 0 to 3.5 s: not used
def Q(y, h=720, x=360): return (x, y, h)
PIECES = [
    piece('tm', [(23.93, 'can'), (24.23, 'we'), (24.39, 'get a'), (24.63, 'DOUBLE?'), (25.45, 'if'), (25.54, "it's a"), (25.89, 'double,'), (26.23, 'they'), (26.39, "gon'"), (26.63, 'say'), (26.91, "it's"), (26.98, 'JUICED'), (27.41, 'though.')], [(0, Q(520), 0), (25.0, Q(600), .8), (27.0, Q(560), .4)], limit=28.03),
    piece('tm', [(21.03, 'YES!'), (23.05, 'out of'), (23.53, 'TEN!')], [(0, Q(780), 0), (21.55, Q(520, 720), .25), (22.45, Q(830, 560, 370), .2), (23.0, Q(560), 0)], s0=20.55, limit=23.93),
    piece('tm', [], [(0, Q(860), 0), (32.2, Q(745), .15)], s0=30.27, s1=33.70),
    piece('tm', [], [(0, Q(560), 0), (35.1, Q(620), .3)], s0=34.75, s1=38.1),
    piece('tm', [(50.78, 'i'), (50.91, "can't"), (51.13, 'even'), (51.30, 'PROCESS'), (51.70, 'it'), (51.84, 'that'), (52.02, 'FAST.'), (52.27, 'that is'), (52.52, 'MIND-BOGGLING.')], [(0, Q(560), 0)], limit=53.36)]
T, SEGS = setup('tm', PIECES)
SEGS[2]['vend'] = SEGS[2]['s0'] + .02; SEGS[3]['vend'] = SEGS[3]['s0'] + .02   # a song plays in the room there: voice track off
KSRC = SRC = '/dev/shm/k/tm.mkv'; WORDS = D + 'tm.json'; SPD, PITCH = 1.05, 1.05; SWOOSH = True; SEED = 72
TITLE = ["He said they'll call it ^RIGGED", 'if he pulls it *TWICE {1f480}']; GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.05); EXTRA_CAPS = []
MUSIC = ('QKThr [9wCfNFmpL1s] start from 0.75.mp3', 0.75, -6.5)   # the "foreshadowing" song, start 0:00.75 (owner)
JUMPS = (3, 4); CUT_OK = {}
YEL = (251, 255, 0)
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    lab = lambda seg, text, y, a, b, **k: dict(k='track', seg=seg, text=text, at=(540, y), keys=[(a, 0, 0), (b, 0, 0)], **k)
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True), dict(k='riser', t=c(1)), dict(k='cflash', t=c(1)),
        lab(0, '*juiced = rigged*', 95, T(0, 26.98), T(0, 28.2)), lab(1, '*Kon Knueppel, only 10 exist*', 905, T(1, 21.62), SEGS[1]['s1']),
        dict(k='cflash', t=c(2)),
        dict(k='flash', c='green', t=t(2, 31.60), sfx='kaching-sound-fx.mp3', rel=-9.0),
        lab(2, '*Kon Knueppel AGAIN*', 905, T(2, 31.75), SEGS[2]['s1']), lab(2, '*signed, only 10 exist*', 985, T(2, 32.2), SEGS[2]['s1'], c=YEL),
        dict(k='flash', c='purple', t=t(3, 35.93), sfx='shock sfx.mp3', rel=-13.0)]
