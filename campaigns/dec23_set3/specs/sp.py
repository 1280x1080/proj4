# Tim: falls in love with a Fortnite sprite -> night and day -> finds one -> "it changed the game for me" -> gets emotional -> loses it
import sys, json, os; D = '/home/user/proj4/campaigns/dec23_set3/specs/'; sys.path.insert(0, D); from flow import setup
HQ = '/tmp/claude-0/s/601448848441/scratchpad/tim/hq/'   # e1 = stream 1:11:50, e2 = 1:28:30, e3 = 1:43:00, e4 = 1:56:00 (1080p60)
G = (1200, 520, 813); B = (1200, 480, 813)
PIECES = [
 ('e2', 31.52, 33.62, 1.05, [(31.52, G, 0)], [(31.6, 'You'), (31.76, 'okay?'), (32.26, 'No,'), (32.6, "I'm"), (32.78, 'getting'), (32.96, 'EMOTIONAL.')]),
 ('e1', 16.55, 20.98, 1.05, [(16.55, G, 0)], [(16.62, 'After'), (16.78, 'playing'), (17.1, 'with'), (17.3, 'it'), (17.44, 'now,'), (17.8, 'and'), (17.92, 'now'), (18.04, "I'm"), (18.16, 'trying'), (18.34, 'to'), (18.48, 'play'), (18.66, 'with'), (18.88, 'this'), (19.04, 'one,'), (19.4, 'it'), (19.52, 'is'), (19.64, 'like'), (20.0, 'NIGHT'), (20.3, 'and'), (20.52, 'DAY.')]),
 ('e1', 61.95, 66.72, 1.05, [(61.95, G, 0), (63.3, (1100, 560, 700), .3)], [(62.0, 'Dude,'), (62.2, 'is'), (62.32, 'this'), (62.44, 'a'), (62.54, 'random'), (62.76, 'one?'), (63.06, 'Oh'), (63.18, 'my'), (63.28, 'God,'), (63.48, 'I'), (63.56, 'found'), (63.7, 'a'), (63.76, 'random'), (63.92, 'one.'), (64.76, 'Nice.'), (65.06, 'Come'), (65.18, 'here,'), (65.34, 'little'), (65.54, 'guy.'), (66.06, 'Come'), (66.2, 'here.')]),
 ('e1', 68.08, 68.76, 1.05, [(68.08, G, 0)], [(68.24, 'Thank'), (68.42, 'GOD.')]),
 ('e2', 16.22, 19.48, 1.05, [(16.22, B, 0)], [(16.3, 'Hey,'), (16.48, 'see'), (16.6, 'what'), (16.74, "I'm"), (16.8, 'saying?'), (16.96, 'You'), (17.1, 'sprint'), (17.38, 'and'), (17.54, 'jump'), (17.88, 'and'), (18.0, 'you'), (18.12, 'get'), (18.22, 'a'), (18.28, 'little'), (18.44, 'BOOST'), (18.72, 'and'), (18.86, 'then'), (18.98, 'you'), (19.06, 'can'), (19.2, 'pull.')]),
 ('e2', 19.95, 22.98, 1.05, [(19.95, B, 0), (20.5, (1030, 480, 620), .5)], [(20.02, 'Yeah,'), (20.14, 'this'), (20.3, 'sprite'), (20.52, 'changed'), (20.84, 'the'), (20.96, 'f*cking'), (21.24, 'GAME'), (21.5, 'for'), (21.64, 'me'), (21.76, 'bro.'), (22.26, 'Straight'), (22.62, 'up.')]),
 ('e2', 31.52, 33.62, 1.05, [(31.52, G, 0)], [(31.6, 'You'), (31.76, 'okay?'), (32.26, 'No,'), (32.6, "I'm"), (32.78, 'getting'), (32.96, 'EMOTIONAL.')]),
 ('e2', 39.32, 42.12, 1.05, [(39.32, G, 0)], [(39.4, 'He'), (39.54, 'really'), (39.76, 'does'), (40.16, 'LOVE'), (40.4, 'the'), (40.54, 'sprite.'), (40.98, 'I'), (41.12, 'just'), (41.28, 'LOVE'), (41.5, 'the'), (41.64, 'sprite.')]),
 ('e3', 6.50, 8.02, 1.05, [(6.5, G, 0)], [(6.58, 'Oh'), (6.72, 'wait,'), (6.88, 'I'), (7.0, 'gotta'), (7.12, 'get'), (7.24, 'my'), (7.38, 'good'), (7.56, 'sprite.')]),
 ('e3', 54.68, 55.86, 1.05, [(54.68, G, 0)], [(54.76, "Where's"), (54.96, 'the'), (55.08, 'f*cking'), (55.34, 'SPRITE'), (55.58, 'at?')]),
 ('e3', 58.42, 59.00, 1.05, [(58.42, G, 0)], [(58.48, 'Where'), (58.6, 'is'), (58.72, 'he?')]),
 ('e4', 18.72, 19.42, 1.05, [(18.72, G, 0)], [(18.78, "Where's"), (18.98, 'the'), (19.16, 'fella?')]),
 ('e4', 20.18, 21.72, 1.05, [(20.18, G, 0)], [(20.28, "Where's"), (20.42, 'the'), (20.54, 'LITTLE'), (20.76, 'fella?')]),
]
T, SEGS = setup('sp', PIECES)
KSRC = SRC = '/dev/shm/k/sp.mkv'; WORDS = D + 'sp.json'
LAYOUT = 'split'; SPLIT_T = 420; FT = 890; SPLIT_B = 1500; FACE = (110, 449, 362, 157)   # cuts off his logo (no logos in this campaign)
TITLE_STYLE = 'stroke'; TITLE_SIZE = 60; CAP_Y = 1360; CAP_CANVAS = True; SWOOSH = True; SEED = 14
TITLE = ['%Tim got ^EMOTIONAL over a', 'tiny Fortnite *SPRITE {1f480}']
GRADE = dict(c=1.04, s=1.04, warm=0.0); MUSIC = ('Subway Surfers.mp3', 0.0, -9)
def events(et):
    t = lambda i, a: et(T(i, a), i)
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True), dict(k='riser', t=t(1, 16.55)), dict(k='cflash', t=t(1, 16.55)),
        dict(k='hit', f='pop_7e9Is8L.mp3', t=t(2, 64.4), rel=-6.0),
        dict(k='flash', c='green', t=t(3, 68.44), sfx='correct sfx.mp3', rel=-6.0),
        dict(k='flash', c='green', t=t(5, 21.26), sfx='anime-wow-sound-effect.mp3', rel=-8.0),
        dict(k='flash', c='purple', t=t(7, 41.3), sfx='rizz sfx.mp3', rel=-5.0),
        dict(k='flash', c='red', t=t(9, 55.38), sfx='fahhh sfx.mp3', rel=-5.0),
        dict(k='hit', f='akward sfx.mp3', t=t(12, 20.98), rel=-4.0)]
