# 1 - the waiter is The Professor. Hook = the fake-out, story = waiter -> suspicion -> reveal -> 1v1 -> callback
import sys, json, os; D = '/home/user/proj4/campaigns/dec23_clix/specs/'; sys.path.insert(0, D); from flow import setup
PIECES = [
 ('B', 202.55, 205.30, 1.18, [(202.55, (800, 560, 860), 0), (204.3, (790, 540, 740), .3)], []),
 ('A', 14.74, 16.30, 1.18, [(14.74, (1100, 480, 960), 0)], [(14.82, 'Bring'), (14.98, 'us'), (15.08, 'some'), (15.18, 'wings.')]),
 ('A', 18.75, 22.50, 1.18, [(18.75, (1150, 520, 1000), 0), (19.4, (1180, 580, 980), .15), (20.4, (900, 520, 1000), .2), (21.35, (760, 520, 1000), .25)],
  [(18.82, 'What'), (19.04, 'do'), (19.1, 'we'), (19.2, 'got'), (19.3, 'here?'), (19.88, 'Got'), (19.96, 'some'), (20.08, 'wings'), (20.3, 'for'), (20.44, 'you,'), (20.62, 'some'), (20.72, 'nuggets.'), (21.7, "I'll"), (21.96, 'be'), (22.04, 'right'), (22.14, 'back.')]),
 ('A', 27.90, 29.60, 1.25, [(27.9, (960, 470, 860), 0), (28.7, (930, 380, 640), .5)], [(27.96, 'I'), (28.16, 'think'), (28.36, 'he'), (28.46, 'had'), (28.54, 'a'), (28.7, 'shooting'), (28.92, 'sleeve'), (29.16, 'on.')]),
 ('A', 34.28, 35.50, 1.25, [(34.28, (880, 430, 760), 0)], [(34.34, 'Is'), (34.56, 'that'), (34.66, 'what'), (34.76, 'they'), (34.86, 'used'), (35.0, 'to'), (35.16, 'cook?')]),
 ('A', 233.20, 235.10, 1.22, [(233.2, (760, 540, 1080), 0)], []),
 ('A', 236.95, 238.60, 1.22, [(236.95, (900, 520, 820), 0)], []),
 ('A', 241.10, 243.50, 1.18, [(241.1, (1010, 520, 1040), 0), (241.5, (1150, 520, 1080), .25)], [(241.35, 'Yo!'), (242.3, 'the'), (242.5, 'Professor!')]),
 ('B', 203.45, 207.70, 1.18, [(203.45, (800, 560, 860), 0), (206.2, (830, 540, 940), .3), (206.7, (990, 620, 900), 0)], []),
 ('B', 220.25, 221.95, 1.18, [(220.25, (830, 430, 800), 0), (220.5, (950, 390, 560), .15), (220.85, (1120, 500, 600), .3), (221.3, (1020, 520, 600), .3)], [(220.34, 'Yo'), (220.5, "that's"), (220.64, 'bad.'), (221.12, 'That'), (221.22, 'was'), (221.32, 'pretty'), (221.54, 'bad.')]),
 ('C', 215.95, 220.42, 1.22, [(215.95, (1130, 520, 1000), 0), (218.6, (1080, 540, 1080), .3)],
  [(216.02, 'I'), (216.14, 'thought'), (216.22, 'you'), (216.32, 'were'), (216.44, 'a'), (216.7, 'Buffalo'), (216.98, 'Wild'), (217.24, 'Wings'), (217.54, 'worker'), (218.04, 'when'), (218.22, 'you'), (218.3, 'first'), (218.48, 'came'), (218.66, 'in.'), (219.08, 'I'), (219.2, 'was'), (219.32, 'working'), (219.52, 'at'), (219.64, 'first.')]),
]
T, SEGS = setup('c1', PIECES)
KSRC = SRC = '/dev/shm/k/c1.mkv'; WORDS = D + 'c1.json'; WIN = (420, 1500); CAP_Y = 1300; SWOOSH = True; SEED = 3
TITLE = ["%Clix had no idea his ^waiter", "was *The *Professor {1f62d}"]; TITLE_SIZE = 68
WM = ('/tmp/claude-0/s/601448848441/scratchpad/clix/logo/white.png', 540, 1602, 340)
GRADE = dict(c=1.05, s=1.08, warm=0.0); MUSIC = ('Ts Pmo.mp3', 0.0, -7)
HD = lambda n, i: [(T(i, a), x, y) for a, x, y in json.load(open(D + n)) if PIECES[i][1] - .03 <= a <= PIECES[i][2]]
def events(et):
    t = lambda i, a: et(T(i, a), i); G = (130, 255, 20)
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True), dict(k='riser', t=t(1, 14.74)), dict(k='cflash', t=t(1, 14.74)),
        dict(k='track', seg=1, text='*The Professor*', c=G, keys=[q for q in HD('h1.json', 1) if q[0] >= T(1, 15.0)]), dict(k='hit', f='pop_7e9Is8L.mp3', t=t(1, 15.0), rel=-6.0),
        dict(k='hit', f='ceeday-huh-sound-effect (1).mp3', t=t(4, 35.44), rel=-5.0),
        dict(k='track', seg=6, text='*The Professor*', c=G, keys=[q for q in HD('h2.json', 6) if q[0] >= T(6, 237.75)]), dict(k='hit', f='sudden-suspense-sound-effect.mp3', t=t(6, 237.0), rel=-5.0, dur=1.6),
        dict(k='flash', c='green', t=t(7, 242.3), sfx='ding sfx.mp3', rel=-6.0),
        dict(k='flash', c='red', t=t(8, 204.5), sfx='fahhh sfx.mp3'), dict(k='flash', c='green', t=t(8, 207.25), sfx='kaching-sound-fx.mp3', rel=-5.0),
        dict(k='hit', f='studio-audience-awwww-sound-fx.mp3', t=t(9, 220.55), rel=-3.0, noduck=True, dur=1.9),
        dict(k='hit', f='akward sfx.mp3', t=t(10, 219.92), rel=-3.0, noduck=True)]
