# BYB "free box": "whoever lands on this is getting a FREE 1,850 dollar box. is that okay? why not? who CARES?" -> "two... and that's going to OBI-WAN KENOBI!" -> "we have a PAPA for FREE for actually NO REASON!" -> silence, red card behind the blue one -> "chase BURNS!" the only one in the world, on the drop of the song -> "FEEL the BURN! i got ECZEMA!"
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import piece, setup, HQ   # BYB_HOOKS "it burns.mp4" (720x1280). Burned-in captions at y 860 to 920 from 5 to 41.6 s: every crop there ends above y 850. Usernames on the laptop are not shown
def Q(y, h=720, x=360): return (x, y, h)
MAN = Q(196, 390, 500)   # his camera in the top part of the picture
PIECES = [
    piece('ib', [(7.87, 'whoever'), (8.17, 'lands'), (8.49, 'on'), (8.66, 'this'), (8.88, 'is'), (9.06, 'getting'), (9.27, 'a'), (9.45, 'FREE'), (9.66, '$1,850'), (10.92, 'BOX'), (11.35, 'with'), (11.51, 'potential'), (11.91, 'SLABS.'), (12.40, 'is that'), (12.77, 'okay?'), (13.18, 'why'), (13.41, 'not?'), (13.89, 'who'), (14.03, 'CARES?')], [(0, MAN, 0), (9.60, Q(490), .3), (12.25, MAN, .3)], limit=14.62),
    piece('ib', [(19.32, 'and'), (19.42, "that's"), (19.68, 'going'), (19.84, 'to'), (20.05, 'OBI-WAN'), (20.89, 'KENOBI!')], [(0, MAN, 0)], limit=21.75),
    piece('ib', [(31.91, 'we'), (32.23, 'have a'), (32.45, 'PAPA'), (33.01, 'for'), (33.09, 'FREE'), (33.48, 'for'), (33.66, 'actually'), (34.29, 'NO'), (34.53, 'REASON!')], [(0, Q(480), 0)], limit=35.17),
    piece('ib', [], [(0, Q(700), 0), (42.6, Q(560, 620), 1.8)], s0=42.21, s1=44.96),
    piece('ib', [(45.26, 'chase'), (45.91, 'BURNS!')], [(0, Q(540, 700, 350), 0), (45.4, Q(480, 700, 350), .3), (46.300, Q(560), 0)], limit=47.48, s0=44.96, s1=47.8),
    piece('ib', [(49.16, 'FEEL'), (49.43, 'the'), (49.62, 'BURN!'), (50.47, 'i'), (50.63, 'got'), (50.79, 'ECZEMA!')], [(0, Q(650), 0), (50.35, Q(620), .3), (50.85, Q(780), .35)], limit=51.76)]
T, SEGS = setup('ib', PIECES); SEGS[5]['s1'] = T(5, 51.74)   # the picture jumps to another room at 51.767
KSRC = SRC = '/dev/shm/k/ib.mkv'; WORDS = D + 'ib.json'; SPD, PITCH = 1.05, 1.05; SWOOSH = True; SEED = 73
TITLE = ['He gave a random viewer', 'a ^$1,850 ^BOX for *FREE {1f62d}']; GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.05)
EXTRA_CAPS = [(w, *(sum(q['s1'] - q['s0'] for q in SEGS[:3]) + x - PIECES[3][1] for x in (a, b))) for a, b, w in ((42.71, 42.95, 'put a'), (42.95, 43.43, "HURTIN'"), (43.43, 43.70, 'on me,'), (43.75, 44.10, 'put a'), (44.10, 44.68, "HURTIN'"), (44.71, 44.96, 'on me'))]   # said very quietly while the card slides away
MUSIC = ('Subway Surfers.mp3', 0.93, -8)   # its break is at 14 to 16 s and the drop at 16.1 = the card
JUMPS = (3, 4, 5); CUT_OK = {4: 'the yell BURNS goes on until 47.5, cut after it', 5: 'the word ends at 51.53, the picture jumps at 51.767'}
YEL = (251, 255, 0)
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    lab = lambda seg, text, y, a, b, **k: dict(k='track', seg=seg, text=text, at=(540, y), keys=[(a, 0, 0), (b, 0, 0)], **k)
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True),
        dict(k='flash', c='green', t=t(0, 9.66), sfx='kaching-sound-fx.mp3', rel=-8.0),
        dict(k='cflash', t=c(1)), dict(k='cflash', t=c(2)),
        lab(2, "*opening Obi-Wan's box*", 95, SEGS[2]['s0'], SEGS[2]['s1']), lab(2, '*papa = only 1 in the world*', 985, T(2, 32.45), SEGS[2]['s1']), lab(3, '*papa = only 1 in the world*', 985, SEGS[3]['s0'] - 3, SEGS[3]['s1']),
        dict(k='flash', c='green', t=c(4) + .02, sfx='ding sfx.mp3', rel=-3.0),
        lab(4, '*Chase Burns, 1 of 1*', 985, SEGS[4]['s0'] + .1, T(4, 46.27), c=YEL),
        lab(1, '*username of the winner*', 95, T(1, 20.0), SEGS[1]['s1']), lab(5, '*Obi-Wan gets it for FREE*', 95, SEGS[5]['s0'], SEGS[5]['s1'])]
