# BYB: smells Trevor's jersey, "smells like Moses, he split the sea" -> "the true GOAT, the chosen one" -> pulls out the signed #1 pick jersey, "Duval!" -> "I love you!" -> "41 touchdowns! 41!" -> "oh my God... smells like Moses"
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import setup, piece, HQ   # rig = BYB_HOOKS "theyre gonna say its rigged!" (720x1280), burned-in text at y < 236: every crop stays below it
S = '/tmp/claude-0/s/873993270388/scratchpad'
def Q(y, h=720, x=360): return (x, y, h)
def p(*a, **k): return piece('rig', *a, spd=1.0, **k)
MOS = [(66.08, 'Smells'), (66.26, 'like'), (66.44, 'MOSES.'), (67.02, 'He'), (67.14, 'SPLIT'), (67.38, 'the'), (67.6, 'SEA.')]
PIECES = [
 p(MOS, [(0, Q(640), 0), (66.1, Q(620, 600), .4)], limit=68.28, lead=.55),
 p([(24.76, 'The'), (24.86, 'true'), (25.2, 'GOAT.'), (26.3, 'The'), (26.46, 'CHOSEN'), (27.04, 'one.')], [(0, Q(620), 0)], s1=28.02),
 p([(30.7, 'NUMBER'), (31.02, 'ONE'), (31.3, 'pick!'), (32.46, 'DUVAL!')], [(0, Q(620), 0)], s0=29.88, limit=33.66),
 p([(35.14, 'I'), (35.4, 'LOVE'), (35.7, 'you!')], [(0, Q(620), 0)], limit=36.68),
 p([(39.08, '41'), (39.3, 'TOUCHDOWNS!'), (40.62, '41!')], [(0, Q(700), 0)], limit=41.9),
 p([(63.02, 'Oh'), (64.32, 'my'), (64.58, 'GOD.')] + MOS + [(68.3, 'Oh,'), (68.84, 'MOSES.')], [(0, Q(640), 0), (65.0, Q(700, 620), .4), (67.9, Q(700), .3)]),
]
T, SEGS = setup('mo', PIECES)
KSRC = SRC = '/dev/shm/k/mo.mkv'; WORDS = D + 'mo.json'; SPD, PITCH = 1.0, 1.05; SWOOSH = True; SEED = 27
TITLE = ["Bro said ^Trevor's jersey", 'smells like *MOSES 💀']; GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.08); MUSIC = ('Ts Pmo.mp3', 0.0, -11); EXTRA_CAPS = []
JUMPS = (2, 3, 4)
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True), dict(k='riser', t=c(1)), dict(k='cflash', t=c(1)),
        dict(k='riser', end='flash', t=t(2, 29.98), t0=t(1, 26.3)), dict(k='flash', c='green', t=t(2, 29.98), sfx=None), dict(k='hit', f='anime-wow-sound-effect.mp3', t=t(2, 29.98), rel=-4.0, dur=1.4),
        dict(k='ipop', img='legendary golden scar.jpeg', t=t(2, 31.62), sfx='kaching-sound-fx.mp3', rel=-5.0),
        dict(k='cflash', t=c(5)),
        dict(k='flash', c='green', t=t(5, 66.5), sfx='ding sfx.mp3', rel=-6.0),
        dict(k='ipop', img='patrick star water jug head.jpeg', t=t(5, 67.92), sfx='vine-boom.mp3', rel=-4.0)]
