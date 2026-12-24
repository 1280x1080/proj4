# BYB: "Thomas Edison Brady the third, invented the light bulb" -> "there are only ten in the entire set" -> he pulls it, screams -> "7X Super Bowl champion, Thomas Edison Brady... better than Edison, better than Benjamin, better than Georgie, Abraham"
import sys, os, json; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import piece
S = '/tmp/claude-0/s/873993270388/scratchpad'   # holy_k = BYB_HOOKS "holy scream.mp4" (720x1280), keyed. Burned-in text only in the first 7 s (not used)
KSRC = SRC = '/dev/shm/k/holy_k.mkv'; WORDS = D + 'ed.json'
def Q(y, h=720, x=360): return (x, y, h)
TE = [(48.44, 'THOMAS'), (49.04, 'EDISON'), (49.4, 'BRADY'), (49.78, 'the'), (49.95, 'third.'), (50.74, 'INVENTED'), (51.22, 'the'), (51.38, 'LIGHT'), (51.52, 'BULB.')]
P = [
 piece('holy', TE, [(0, Q(700), 0)], limit=51.86, spd=1.0),
 piece('holy', [(9.12, 'There'), (9.2, 'are'), (9.32, 'only'), (9.52, 'TEN'), (9.78, 'in'), (9.96, 'the'), (10.08, 'ENTIRE'), (10.5, 'set.')], [(0, Q(620), 0)], limit=11.62, spd=1.0),
 piece('holy', [(18.68, 'OH'), (19.48, 'MY!'), (20.28, 'Oh'), (21.08, 'my'), (21.24, 'GOODNESS!')], [(0, Q(380), 0), (21.75, Q(600), 0)], limit=23.3, spd=1.0),
 piece('holy', [(46.52, '7X'), (47.08, 'SUPER'), (47.38, 'BOWL'), (47.52, 'CHAMPION.')] + TE + [(51.86, "He's"), (52.02, 'better'), (52.18, 'than'), (52.36, 'EDISON.'), (52.92, "He's"), (53.52, 'better'), (53.72, 'than'), (53.9, 'BENJAMIN.'), (54.88, 'Better'), (55.02, 'than'), (55.26, 'GEORGIE.'), (55.98, 'ABRAHAM.'), (56.36, "It's"), (57.14, 'THOMAS'), (57.4, 'EDISON'), (57.78, 'BRADY.')], [(0, Q(490), 0)], s1=59.0, spd=1.0),
]
T = lambda i, t: t
SEGS = [dict(s0=p[1], s1=p[2], cams=[(c[0], c[1], c[2]) for c in p[4]], **({'vend': p[6]} if p[6] else {})) for p in P]
SEGS[0]['over'] = [(0, 50.45, 17.45 - (48.38 - SEGS[0]['s0']) + 0, Q(380)), (50.45, 99, 37.0, Q(420))]; SEGS[0]['over'][0] = (SEGS[0]['s0'], 50.45, 17.45, Q(380))
SEGS[3]['over'] = [(SEGS[3]['s0'], 48.2, 34.75, Q(620)), (48.2, 50.5, 54.6, Q(490)), (50.5, 51.8, 36.95, Q(420)), (51.8, 53.0, 52.3, Q(490)), (53.0, 54.7, 28.9, Q(560)), (54.7, 55.9, 33.0, Q(640))]
_w = [w for p in P for w in p[5]]; _e = [[w[0], min([x[0] for x in sorted(_w) if x[0] > w[0] + .01] + [w[0] + .6]), w[1]] for w in sorted(set(_w))]
json.dump(dict(words=[[a, min(b, a + .6), c] for a, b, c in _e]), open(WORDS, 'w'))
SPD, PITCH = 1.0, 1.05; SWOOSH = True; SEED = 28; EXTRA_CAPS = []; JUMPS = ()
TITLE = ['Bro said ^Tom ^Brady invented', 'the *LIGHT *BULB 💀']; GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.08); MUSIC = ('Ts Pmo.mp3', 0.0, -11)
def events(et):
    t = lambda i, a: et(a, i); c = lambda i: et(SEGS[i]['s0'], i)
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True), dict(k='riser', t=c(1)), dict(k='cflash', t=c(1)),
        dict(k='cflash', t=c(2)), dict(k='flash', c='green', t=t(2, 19.52), sfx='kaching-sound-fx.mp3', rel=-4.0),
        dict(k='cflash', t=c(3)),
        dict(k='ipop', img='an iq too high.jpeg', t=t(3, 52.0), sfx='shock sfx.mp3', rel=1.0),
        dict(k='flash', c='green', t=t(3, 56.02), sfx='bell-miss.mp3', rel=-6.0),
        dict(k='ipop', img='absolute cinema.jpeg', t=t(3, 57.98), sfx='vine-boom.mp3', rel=-4.0)]
