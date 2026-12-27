# TEST VIDEO of the skill human-clip-mastery (BYB): "that could have been any one of you! it was the LAST spot!" -> the pack: "what is that? it's an auto!" -> they scream, the card is not shown -> "are you kidding me? LAST SPOT!" -> "what did that spot sell for?" -> the card: Shohei Ohtani, signed, 5-figure -> "we tried telling you!"
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import piece, setup, HQ   # BYB_HOOKS "funny scream.mp4" (720x1280). Burned-in text 0-3 s (bottom) and from 48.6 s (middle): not in the picture
S = '/tmp/claude-0/s/873993270388/scratchpad'
def Q(y, h=720, x=360): return (x, y, h)
SCREAM = 24.09
PIECES = [
    piece('fs', [(44.66, 'THAT'), (44.87, 'could'), (45.06, 'have'), (45.24, 'been'), (45.35, 'any'), (45.51, 'one'), (45.66, 'of'), (45.80, 'YOU!'), (46.07, 'it was'), (46.20, 'the'), (46.31, 'LAST'), (46.66, 'SPOT!')], [(0, Q(430, 700, 372), 0)], limit=47.35),
    piece('fs', [(7.07, 'what'), (7.28, 'is'), (7.34, 'THAT?')], [(0, Q(820), 0)], limit=7.69),
    piece('fs', [(8.82, "it's"), (9.03, 'an'), (9.11, 'AUTO!')], [(0, Q(840, 640), 0)], limit=9.52),
    piece('fs', [(21.05, 'oh'), (21.39, 'my'), (21.45, 'GOD')], [(0, Q(840), 0), (22.8667, Q(325, 620, 400), 0)], s1=SCREAM),
    piece('fs', [(30.87, 'are'), (31.25, 'you'), (31.53, 'KIDDING'), (31.98, 'me?!'), (32.72, 'LAST'), (33.17, 'SPOT!')], [(0, Q(590, 700, 368), 0), (32.55, Q(450, 700, 368), .25), (33.25, Q(560, 700, 368), .3)], limit=34.52),
    piece('fs', [(42.15, 'what'), (42.33, 'are'), (42.49, 'we'), (42.75, 'DOING?!')], [(0, Q(520, 610, 335), 0), (42.45, Q(612), .35)], s0=42.0, s1=43.5, limit=43.61),
    piece('fs', [(50.49, 'we'), (50.66, 'TRIED'), (51.19, 'telling'), (51.59, 'YOU!')], [(0, Q(620), 0)], limit=52.25, tail=.45),
    piece('fs', [], [(0, Q(620), 0)], s0=43.35, s1=46.80),
    piece('fs', [], [(0, Q(470, 640, 400), 0)], s0=19.45, s1=20.55)]   # only pictures for the last line: the card comes closer, then he points at the viewer (his "any one of YOU" 45.80 fits the lips on "telling YOU" 51.59). Not a part of the video
T, SEGS = setup('fs', PIECES); SEGS = SEGS[:7]
SEGS[0]['hold0'] = T(0, 45.20); SEGS[3]['over'] = [(SEGS[3]['s0'], T(3, 22.10), T(8, 19.47), Q(470, 640, 400))]; SEGS[6]['over'] = [(SEGS[6]['s0'], T(6, 50.98), T(7, 43.36), Q(620)), (T(6, 50.98), SEGS[6]['s1'] + 1, T(7, 45.19), Q(430, 700, 372))]
KSRC = SRC = '/dev/shm/k/fs.mkv'; WORDS = D + 'fs.json'; SPD, PITCH = 1.05, 1.05; SWOOSH = True; SEED = 61
TITLE = ['POV: you skipped the', '^LAST ^SPOT in a *card *break {1f480}']; GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.05); EXTRA_CAPS = []
MUSIC = ('one_piece_mother_sea_even.wav', 1.2, -5.0)   # sad on purpose (fake tragedy). It gets louder at 12.7 in the file = 11.5 in the video = the card
JUMPS = (2, 3, 4, 5, 6); CUT_OK = {3: 'cut in the middle of the long scream on purpose, 7 s of it in the source'}
YEL = (251, 255, 0)
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    lab = lambda seg, text, y, a, b, **k: dict(k='track', seg=seg, text=text, at=(540, y), keys=[(a, 0, 0), (b, 0, 0)], **k)
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True), dict(k='riser', t=c(1)), dict(k='cflash', t=c(1)),
        lab(2, '*signed card hiding in here*', 95, T(2, 8.95), SEGS[2]['s1']), lab(3, '*the last spot wins this card*', 95, T(3, 22.10), SEGS[3]['s1']),
        lab(4, '*the last spot wins this card*', 95, SEGS[4]['s0'] - 3, T(4, 34.7)),
        dict(k='flash', c='green', t=c(5) + .03, sfx='kaching-sound-fx.mp3', rel=-8.5),
        lab(5, '*signed by Shohei Ohtani*', 905, SEGS[5]['s0'], SEGS[5]['s1']), lab(6, '*signed by Shohei Ohtani*', 905, SEGS[6]['s0'] - 3, T(6, 50.97)),
        lab(4, '*worth $10,000+*', 985, T(4, 31.53), SEGS[4]['s1'], c=YEL), lab(5, '*worth $10,000+*', 985, SEGS[5]['s0'] - 3, SEGS[5]['s1'], c=YEL), lab(6, '*worth $10,000+*', 985, SEGS[6]['s0'] - 3, T(6, 50.97), c=YEL)]
