# Clix food: chat catches him -> how he ordered (across the restaurant) -> The Professor questions his taste -> "germaphobe?" -> eats a wing anyway
import sys, json, os; D = '/home/user/proj4/campaigns/dec23_set2/specs/'; sys.path.insert(0, D); from flow import setup
HQ = '/tmp/claude-0/s/601448848441/scratchpad/clix/hq/'   # L = stream 1:07:30.7, A = 0:46:58.6 (1080p60)
TWO = (850, 540, 1080); CX = (1235, 520, 900); PR = (500, 500, 860)
PIECES = [
 ('L', 98.45, 101.42, 1.12, [(98.45, (1190, 520, 900), 0), (99.95, (1190, 470, 680), .15)], [(98.52, 'Chicken'), (98.84, 'NUGGETS'), (99.02, 'at'), (99.26, 'your'), (99.46, 'grown'), (99.72, 'age?'), (100.14, 'All'), (100.2, 'right'), (100.28, 'dude'), (100.44, 'chat,'), (100.62, "don't"), (100.7, 'do'), (100.8, 'that.')]),
 ('L', 75.98, 77.25, 1.12, [(75.98, TWO, 0)], [(76.04, 'Wait,'), (76.18, 'can'), (76.24, 'we'), (76.32, 'get'), (76.42, 'some'), (76.57, 'chicken'), (76.8, 'tenders?')]),
 ('L', 83.22, 89.35, 1.12, [(83.22, CX, 0), (84.5, PR, .15), (85.32, TWO, .15), (88.0, (850, 520, 1020), .3)], [(83.3, 'You'), (83.5, 'want'), (83.66, 'to'), (83.72, 'ask'), (83.86, 'for'), (83.98, 'chicken'), (84.1, 'tenders?'), (84.6, 'What,'), (84.77, 'chicken'), (84.92, 'tenders?'), (85.4, 'Yeah,'), (85.58, 'but'), (85.62, 'you'), (85.68, 'said'), (85.8, 'it'), (86.0, 'out'), (86.14, 'loud.'), (86.64, 'Can'), (86.7, 'we'), (86.74, 'get'), (86.8, 'some'), (86.9, 'chicken'), (87.08, 'tenders?'), (88.06, 'HEY,'), (88.24, 'can'), (88.3, 'we'), (88.38, 'get'), (88.48, 'some'), (88.62, 'chicken'), (88.78, 'TENDERS?')]),
 ('L', 92.42, 93.80, 1.12, [(92.42, (1150, 540, 1080), 0), (92.85, (1000, 540, 1080), .4)], [(92.5, 'Yeah,'), (92.72, 'I'), (92.8, 'think'), (92.88, 'that'), (92.98, 'worked.'), (93.18, 'I'), (93.24, 'think'), (93.32, 'that'), (93.44, 'worked.')]),
 ('L', 126.05, 127.02, 1.12, [(126.05, TWO, 0)], [(126.12, 'What'), (126.38, 'are'), (126.58, 'you?')]),
 ('L', 127.85, 129.08, 1.12, [(127.85, PR, 0)], [(127.92, 'I'), (128.06, 'get'), (128.2, 'a'), (128.48, 'classic')]),
 ('L', 130.15, 134.42, 1.12, [(130.15, PR, 0)], [(130.24, 'honey'), (130.9, 'barbecue,'), (132.04, 'honey'), (132.28, 'barbecue'), (132.68, 'and'), (132.9, 'um'), (133.3, 'lemon'), (134.1, 'pepper.')]),
 ('L', 134.42, 139.45, 1.12, [(134.42, CX, 0), (135.42, TWO, .25), (137.25, CX, .25)], [(134.44, "I've"), (134.64, 'never'), (134.84, 'had'), (134.94, 'that'), (135.06, 'before.'), (135.42, 'Never?'), (136.0, 'Never'), (136.48, 'had'), (136.64, 'lemon'), (136.92, 'pepper?'), (137.34, 'I'), (137.64, "don't"), (137.92, 'like'), (138.2, 'a'), (138.5, 'flavored'), (139.02, 'wing.')]),
 ('L', 194.55, 198.40, 1.12, [(194.55, CX, 0), (197.05, TWO, .2)], [(194.62, 'I'), (194.76, "can't"), (194.96, 'do'), (195.04, 'the'), (195.16, 'wings.'), (195.82, 'I'), (195.92, "can't"), (196.12, 'get'), (196.2, 'messy'), (196.46, 'in'), (196.52, 'my'), (196.68, 'hands.'), (197.1, 'Really?'), (197.6, "I'm"), (197.78, 'weird'), (198.18, 'dude.')]),
 ('L', 203.12, 208.15, 1.12, [(203.12, TWO, 0), (205.65, CX, .2), (206.75, (560, 450, 800), .25)], [(203.22, 'Wait,'), (203.44, 'are'), (203.52, 'you'), (203.6, 'a'), (203.72, 'germaphobe?'), (204.46, 'Yeah.'), (205.0, 'Oh'), (205.14, 'you'), (205.24, 'are,'), (205.34, 'a'), (205.4, 'little'), (205.56, 'bit.'), (205.7, 'I'), (205.98, "don't"), (206.22, 'know'), (206.32, 'what'), (206.42, 'that'), (206.54, 'means,'), (206.96, 'but'), (207.1, 'to'), (207.6, 'an'), (207.78, 'extent.')]),
 ('A', 42.05, 44.85, 1.18, [(42.05, (940, 520, 1040), 0), (43.4, (840, 440, 880), .3)], [(42.36, 'Cheers.')]),
]
T, SEGS = setup('cl', PIECES)
KSRC = SRC = '/dev/shm/k/cl.mkv'; WORDS = D + 'cl.json'; WIN = (420, 1500); CAP_Y = 1360; SWOOSH = True; SEED = 6
TITLE = ["%Clix ordered ^chicken ^tenders", "and chat was *NOT having it {1f62d}"]; TITLE_SIZE = 62
WM = ('/tmp/claude-0/s/601448848441/scratchpad/clix/logo/white.png', 540, 1602, 340)
GRADE = dict(c=1.05, s=1.08, warm=0.0); MUSIC = ('Subway Surfers.mp3', 0.0, -9)
def events(et):
    t = lambda i, a: et(T(i, a), i)
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True), dict(k='riser', t=t(1, 75.98)), dict(k='cflash', t=t(1, 75.98)),
        dict(k='hit', f='ceeday-huh-sound-effect (1).mp3', t=t(2, 85.12), rel=-7.0),
        dict(k='flash', c='green', t=t(3, 92.98), sfx='ding sfx.mp3', rel=-6.0),
        dict(k='hit', f='bell-miss.mp3', t=t(7, 139.4), rel=-6.0),
        dict(k='flash', c='red', t=t(8, 196.7), sfx='shock sfx.mp3', rel=-6.0),
        dict(k='hit', f='akward sfx.mp3', t=t(9, 204.62), rel=-6.0),
        dict(k='flash', c='green', t=t(10, 44.0), sfx='kaching-sound-fx.mp3', rel=-5.0)]
