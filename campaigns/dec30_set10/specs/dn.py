# BYB "dinosaur": man in a hat dances and yells "i feel like a DINOSAUR!" -> how it started: "boys and girls, we have not had a sweat of a card like this caliber. not ONE. in 20 CASES" -> back of a card, silence, "NO!" -> signed Victor Wembanyama, only 5 exist -> full dinosaur dance, friend: "ride it, COWBOY!"
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import piece, setup, HQ   # BYB_HOOKS "i feel like a dinasour.mp4" (720x1280). Burned-in title 0 to 6 s and from 36 s: not used
def Q(y, h=720, x=360): return (x, y, h)
PIECES = [
    piece('dn', [(18.98, 'I'), (19.06, 'feel'), (19.39, 'like'), (19.51, 'a'), (19.75, 'DINOSAUR!')], [(0, Q(600), 0), (19.10, Q(400), .45)], s0=18.66, s1=21.95),
    piece('dn', [(7.19, 'boys'), (7.36, 'and'), (7.43, 'girls,'), (7.83, 'we'), (7.92, 'have'), (8.05, 'NOT'), (8.22, 'had'), (8.37, 'a'), (8.55, 'sweat'), (9.00, 'of a'), (9.27, 'card'), (9.79, 'like'), (9.88, 'this'), (10.15, 'caliber.'), (10.63, 'not'), (10.87, 'ONE.'), (11.19, 'in'), (11.28, '20'), (11.78, 'CASES.')], [(0, Q(860), 0), (9.300, Q(470), 0)]),
    piece('dn', [(14.47, 'NO!')], [(0, Q(860), 0), (13.4, Q(840, 600), 1.5), (16.233, Q(700, 620, 380), 0)], s0=13.35, s1=17.2),
    piece('dn', [(24.05, 'ride it,'), (24.38, 'COWBOY!')], [(0, Q(560), 0), (22.5, Q(480), .5), (24.4, Q(640), .5)], s0=21.95, s1=25.8)]
T, SEGS = setup('dn', PIECES)
KSRC = SRC = '/dev/shm/k/dn.mkv'; WORDS = D + 'dn.json'; SPD, PITCH = 1.05, 1.05; SWOOSH = True; SEED = 71
TITLE = ['He got *NOTHING in ^20 ^CASES', 'then he pulled ^THIS {1f480}']; GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.05); EXTRA_CAPS = []
MUSIC = ('joyful - chess (slowed).mp3', 2.0, -9)   # the dancing rat beat, start 0:02 (owner)
JUMPS = (2,); CUT_OK = {0: 'the yell ends at 21.6, measured. After it only shoes and room', 2: 'his scream after NO belongs to the moment, no words', 3: 'dance noises, no words'}
YEL = (251, 255, 0)
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    lab = lambda seg, text, y, a, b, **k: dict(k='track', seg=seg, text=text, at=(540, y), keys=[(a, 0, 0), (b, 0, 0)], **k)
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True), dict(k='riser', t=c(1)), dict(k='cflash', t=c(1)),
        lab(1, '*moments earlier*', 95, SEGS[1]['s0'], T(1, 8.75)),
        dict(k='flash', c='green', t=t(2, 15.10), sfx='ding sfx.mp3', rel=-2.0),
        lab(2, '*signed Victor Wembanyama*', 905, T(2, 15.95), SEGS[2]['s1']), lab(2, '*only 5 in the world*', 985, T(2, 16.25), SEGS[2]['s1'], c=YEL),
        dict(k='cflash', t=c(3)), dict(k='ipop', img='squid game celebration.jpeg', t=t(3, 24.80), sfx='anime-wow-sound-effect.mp3', rel=-1.0, sdur=0.9)]
