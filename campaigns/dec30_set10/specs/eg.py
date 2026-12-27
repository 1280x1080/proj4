# Clix "no ego": "I'm not gonna LIE, I just got COOKED" -> "I'm gonna INTRODUCE myself, professional FORTNITE player, every single CHAMPIONSHIP I've won since I was 13" "REALLY?" -> "I'm like, NO EGO. I am the BEST PLAYER in the WORLD. just on some like STATISTICS. FACTS"
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import piece, setup, HQ
S = '/tmp/claude-0/s/873993270388/scratchpad'; YEL = (251, 255, 0)
def C(x, y=540, h=1080): return (x, y, h)   # eg = stream 0:59:00. Swear word at 65.5 is silent in the source copy. Sub counter x > 1700: outside
TWO = C(870); CX = C(1240, 480, 860); PR = C(440, 480, 760)
PIECES = [
    piece('cp', [], [(0, (960, 480, 860), 0)], gamma=1.45, s0=50.95, s1=52.95),   # the loss itself (stream 0:55:36): the Professor plays the ball through Clix's legs and walks around him
    piece('eg', [(27.02, "I'm"), (27.11, 'not'), (27.21, 'gonna'), (27.34, 'LIE,'), (27.61, 'I'), (27.70, 'just'), (27.84, 'got'), (28.07, 'COOKED.')], [(0, TWO, 0)], gamma=1.55, limit=28.55, s1=28.98),   # somebody else talks at 28.6, Clix starts the next sentence at 29.0: voice off, cut before it
    piece('eg', [(49.60, 'well'), (49.80, 'hey,'), (49.97, "I'm"), (50.05, 'gonna'), (50.27, 'INTRODUCE'), (50.45, 'myself.'), (51.48, "I'm a"), (52.05, 'PROFESSIONAL'), (52.95, 'FORTNITE'), (53.27, 'player.')], [(0, TWO, 0), (51.4, CX, .4)], gamma=1.4, limit=54.02),
    piece('eg', [(57.09, 'every'), (57.48, 'SINGLE'), (57.66, 'CHAMPIONSHIP'), (57.98, "I've"), (58.19, 'won'), (58.57, 'ever'), (58.62, 'since'), (58.80, 'I was'), (58.97, '13.'), (59.20, 'REALLY?'), (59.74, 'yeah.')], [(0, CX, 0), (59.12, PR, 0), (59.68, CX, 0)], gamma=1.4, limit=59.88),
    piece('eg', [(61.95, "I'm"), (62.03, 'like,'), (62.34, 'NO'), (62.51, 'EGO.'), (63.41, 'WOW.'), (63.55, 'I'), (63.66, 'am'), (63.80, 'the'), (63.91, 'BEST'), (64.10, 'PLAYER'), (64.28, 'in the'), (64.44, 'WORLD.'), (64.60, 'not'), (64.78, 'even'), (64.93, 'on some'), (65.21, 'EGO'), (65.48, 'sh*t.'), (65.73, 'just'), (65.81, 'on'), (66.07, 'some'), (66.20, 'like'), (66.32, 'STATISTICS.'), (66.76, 'FACTS.'), (67.53, 'like,'), (67.77, 'FACTS.')], [(0, CX, 0), (62.75, PR, 0), (63.5, CX, 0), (66.7, C(1240, 450, 700), .25), (67.75, TWO, .3)], gamma=1.4, limit=68.11, tail=.75)]
T, SEGS = setup('eg', PIECES)
KSRC = SRC = '/dev/shm/k/eg.mkv'; WORDS = D + 'eg.json'; WIN = (420, 1500); SWOOSH = True; SEED = 79; SPD, PITCH = 1.05, 1.05
WM = ('/tmp/claude-0/s/601448848441/scratchpad/clix/logo/white.png', 540, 1602, 340)
PRE = 'deblock=filter=strong:block=8:alpha=0.12:beta=0.07:gamma=0.06:delta=0.05,hqdn3d=3:2:4:4,'
TITLE = ['%Clix lost to a *42 *YEAR *OLD', 'so he told him ^WHO ^HE ^IS {1f62d}']; TITLE_SIZE = 66
GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.05); MUSIC = ('wtf_loop.wav', 0.0, -10.5)   # only the part without a voice, looped
JUMPS = (2, 3, 4); CUT_OK = {}
SEGS[0]['vend'] = SEGS[0]['s0'] + .02   # somebody yells something nobody understands there: voice off
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    YEL = (251, 255, 0); lab = lambda seg, text, y, a, b, x=540, **k: dict(k='track', seg=seg, text=text, at=(x, y), keys=[(a, 0, 0), (b, 0, 0)], **k)
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True), dict(k='riser', t=c(1)), dict(k='cflash', t=c(1)), lab(0, '*Clix*', 95, SEGS[0]['s0'], SEGS[0]['s1'], x=240), lab(0, '*42 years old*', 95, SEGS[0]['s0'], SEGS[0]['s1'], x=800), lab(0, '*through the legs*', 985, T(0, 51.85), SEGS[0]['s1'], c=YEL), lab(1, '*The Professor*', 985, SEGS[1]['s0'], SEGS[1]['s1'], x=290), lab(1, '*Clix*', 985, SEGS[1]['s0'], SEGS[1]['s1'], x=840),
        dict(k='flash', c='red', t=t(1, 28.09), sfx='fahhh sfx.mp3', rel=-1.5, sdur=0.9),
        dict(k='flash', c='green', t=t(3, 57.70), sfx='kaching-sound-fx.mp3', rel=-2.0),
        dict(k='hit', f='impostor-sus.mp3', t=t(4, 62.80), rel=1.0, dur=0.75),
        dict(k='flash', c='green', t=t(4, 64.46), sfx='anime-wow-sound-effect.mp3', rel=-4.0, sdur=0.9),
        dict(k='ipop', img='an iq too high.jpeg', t=t(4, 68.05), sfx='vine-boom.mp3', rel=-9.0)]
