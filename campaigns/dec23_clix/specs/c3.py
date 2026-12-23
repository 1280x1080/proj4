# 3 - asked for hot sauce, got HOT SAUCE. Hook = the scream, story = order -> legend walks in -> trick -> fails -> "First try. Done."
import sys, json, os; D = '/home/user/proj4/campaigns/dec23_clix/specs/'; sys.path.insert(0, D); from flow import setup
PIECES = [
 ('E', 32.62, 33.78, 1.15, [(32.62, (1150, 460, 860), 0)], [(32.7, 'Wait,'), (32.96, 'I'), (33.03, 'can'), (33.1, 'literally'), (33.34, 'scream'), (33.54, 'it?')]),
 ('E', 36.48, 37.60, 1.15, [(36.48, (1180, 460, 800), 0), (36.65, (1190, 420, 640), .12)], [(36.6, 'HOT'), (36.88, 'SAUCE!')]),
 ('E', 21.95, 25.45, 1.15, [(21.95, (1250, 520, 860), 0), (24.0, (1290, 500, 780), .4)], [(22.0, "I'm"), (22.08, 'not'), (22.16, 'gonna'), (22.26, 'lie'), (22.84, 'my'), (23.08, 'favorite'), (23.42, 'thing,'), (24.1, 'okay'), (24.4, 'I'), (24.8, 'lied'), (24.94, 'to'), (25.08, 'you.')]),
 ('E', 26.68, 28.85, 1.15, [(26.68, (1250, 520, 860), 0)], [(26.74, "It's"), (26.84, 'not'), (26.94, 'just'), (27.12, 'ranch.'), (27.36, "It's"), (27.48, 'messed'), (27.66, 'up.'), (27.96, 'I'), (28.04, 'love'), (28.18, 'hot'), (28.4, 'sauce.')]),
 ('E', 36.48, 39.42, 1.15, [(36.48, (1180, 460, 800), 0), (37.62, (900, 540, 1040), .2), (37.98, (1130, 520, 1040), .15), (38.25, (1010, 520, 1000), .3), (38.8, (870, 500, 960), .4)], [(36.6, 'HOT'), (36.88, 'SAUCE!'), (37.76, 'What'), (37.92, 'up'), (38.1, 'man,'), (38.18, 'I'), (38.24, 'heard'), (38.36, 'you'), (38.46, 'looking'), (38.72, 'for'), (38.76, 'some'), (38.88, 'hot'), (39.0, 'sauce.')]),
 ('E', 45.30, 46.35, 1.15, [(45.3, (900, 640, 800), 0)], [(45.4, 'Are'), (45.62, 'you'), (45.7, 'sure'), (45.78, "it's"), (45.9, 'hot'), (46.0, 'sauce?')]),
 ('E', 61.97, 66.05, 1.15, [(61.97, (1050, 540, 1080), 0), (62.85, (980, 500, 980), .25), (64.3, (1060, 540, 1080), .25), (65.25, (1130, 490, 940), .25)], [(62.02, 'I'), (62.08, 'heard'), (62.18, "you're"), (62.4, 'a'), (62.55, 'legend.'), (63.42, 'All'), (63.54, 'day,'), (63.8, 'man.'), (64.38, 'The'), (64.7, "world's"), (65.02, 'greatest'), (65.28, 'ankle'), (65.62, 'breaker.')]),
 ('I', 14.30, 18.62, 1.25, [(14.3, (880, 540, 1080), 0), (15.85, (900, 500, 1000), .3), (16.4, (950, 440, 760), .3), (17.5, (880, 430, 760), .3), (18.2, (1000, 420, 760), .3)], [(14.5, 'Roll'), (14.72, 'it,'), (15.26, 'pop'), (15.5, 'it'), (15.66, 'up.'), (15.94, 'Yo!'), (16.62, 'Whoa.'), (17.6, 'Whoa.'), (17.88, 'What'), (17.98, 'did'), (18.08, 'you'), (18.18, 'just'), (18.34, 'do?')]),
 ('J', 25.50, 27.10, 1.25, [(25.5, (1000, 560, 1040), 0)], [(25.52, 'Hit'), (25.6, 'the'), (25.66, 'top'), (25.78, 'of'), (25.88, 'the'), (26.0, 'ball.')]),
 ('J', 33.20, 34.45, 1.25, [(33.2, (980, 540, 1080), 0)], [(34.12, 'No'), (34.28, 'no.')]),
 ('K', 2.30, 5.60, 1.25, [(2.3, (1130, 540, 1080), 0), (3.3, (980, 540, 1080), .3), (4.2, (1130, 470, 820), .3)], []),
 ('K', 14.20, 15.42, 1.25, [(14.2, (1070, 450, 800), 0), (14.75, (1100, 430, 600), .15)], [(14.46, 'First'), (14.6, 'try!'), (14.82, 'Done!')]),
]
T, SEGS = setup('c3', PIECES)
KSRC = SRC = '/dev/shm/k/c3.mkv'; WORDS = D + 'c3.json'; WIN = (420, 1500); CAP_Y = 1300; SWOOSH = True; SEED = 5
TITLE = ["%Clix asked for *hot *sauce", "and a ^LEGEND walked in {1f480}"]; TITLE_SIZE = 68
WM = ('/tmp/claude-0/s/601448848441/scratchpad/clix/logo/white.png', 540, 1602, 340)
GRADE = dict(c=1.05, s=1.08, warm=0.0); MUSIC = ('Subway Surfers.mp3', 0.0, -7)
HD = lambda n, i: [(T(i, a), x, y) for a, x, y in json.load(open(D + n)) if PIECES[i][1] - .03 <= a <= PIECES[i][2]]
CAPCOL = {T(i, a): (255, 60, 60) for i in (1, 4) for a in (36.6, 36.88)}
def events(et):
    t = lambda i, a: et(T(i, a), i); G = (130, 255, 20)
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True), dict(k='riser', t=t(2, 21.95)), dict(k='cflash', t=t(2, 21.95)),
        dict(k='hit', f='ceeday-huh-sound-effect (1).mp3', t=t(2, 25.38), rel=-6.0),
        dict(k='track', seg=4, text='*Hot Sauce*', c=G, keys=HD('h4.json', 4)), dict(k='flash', c='red', t=t(4, 38.12), sfx='metal-gear-solid-alert-sound-effect.mp3', rel=-5.0),
        dict(k='hit', f='akward sfx.mp3', t=t(5, 46.3), rel=-4.0),
        dict(k='hit', f='vine-boom.mp3', t=t(6, 65.98), rel=-6.0),
        dict(k='flash', c='green', t=t(7, 15.98), sfx='anime-wow-sound-effect.mp3', rel=-8.0),
        dict(k='hit', f='windows-error-sound_9PcNR0C.mp3', t=t(8, 26.5), rel=-1.0, noduck=True), dict(k='hit', f='bell-miss.mp3', t=t(9, 33.75), rel=-6.0),
        dict(k='flash', c='green', t=t(10, 2.75), sfx='kaching-sound-fx.mp3', rel=-5.0),
        dict(k='hit', f='ding sfx.mp3', t=t(11, 15.2), rel=-3.0)]
