# Tim: says he does not save the win streak -> saves it the very next game -> dies -> run saved -> "it's a fake 30, it's real to me"
import sys, json, os; D = '/home/user/proj4/campaigns/dec23_set2/specs/'; sys.path.insert(0, D); from flow import setup
HQ = '/tmp/claude-0/s/601448848441/scratchpad/tim/hq/'   # a = stream 0:51:20, b = 1:01:10, c = 1:14:00, d = 1:00:30 (1080p60)
LB = (1200, 407, 813); G = (1200, 540, 813)
PIECES = [
 ('c', 44.22, 47.05, 1.05, [(44.22, LB, 0)], [(44.3, "it's"), (44.5, 'real'), (44.7, 'to'), (44.88, 'me'), (45.14, 'dammit!'), (46.22, "It's"), (46.5, 'real!')]),
 ('a', 12.48, 15.62, 1.05, [(12.48, LB, 0)], [(12.52, 'I'), (12.62, 'said'), (13.06, 'I'), (13.18, 'was'), (13.28, 'doing'), (13.46, 'it'), (13.62, 'raw.'), (14.14, 'Like'), (14.22, 'I'), (14.32, 'was'), (14.44, 'doing'), (14.58, 'a'), (14.76, 'raw'), (15.02, '30.')]),
 ('a', 18.42, 22.00, 1.05, [(18.42, (1230, 330, 640), 0)], [(18.5, 'Everybody'), (18.9, 'else'), (19.3, 'is'), (19.48, 'doing'), (19.64, 'it.'), (20.62, "I'm"), (21.02, 'not'), (21.16, 'doing'), (21.36, 'it'), (21.5, 'bro.')]),
 ('a', 46.40, 49.24, 1.05, [(46.4, LB, 0)], [(46.44, 'You'), (46.68, 'got'), (47.24, 'me'), (47.42, 'thinking,'), (47.74, 'should'), (48.24, 'I'), (48.4, 'not'), (48.6, 'do'), (48.78, 'it'), (48.94, 'raw?')]),
 ('a', 190.55, 193.40, 1.05, [(190.55, (1130, 640, 760), 0)], [(190.62, "I've"), (190.98, 'never'), (191.12, 'actually'), (191.4, 'used'), (191.66, 'this.'), (191.9, 'Level'), (192.06, 'protected.'), (193.0, 'Thank'), (193.24, 'you.')]),
 ('a', 196.20, 198.00, 1.05, [(196.2, G, 0), (196.95, (820, 790, 560), 0.15)], [(196.38, 'How'), (196.52, 'do'), (196.6, 'I'), (196.7, 'know'), (196.82, 'if'), (196.96, 'I'), (197.1, 'did'), (197.22, 'it?')]),
 ('d', 39.60, 42.60, 1.05, [(39.6, G, 0), (40.95, LB, 0.2)], []),
 ('b', 39.93, 42.30, 1.05, [(39.93, (1200, 470, 813), 0)], [(39.96, 'Okay,'), (40.24, 'well'), (40.4, 'listen,'), (40.66, 'good'), (40.98, 'news'), (41.2, 'is'), (41.4, 'we'), (41.64, 'saved'), (41.94, 'it.')]),
 ('c', 38.95, 47.05, 1.05, [(38.95, LB, 0)], [(39.48, "It's"), (39.98, 'a'), (40.06, 'fake'), (40.32, '30'), (40.74, 'but'), (40.8, 'I'), (40.9, 'got'), (41.1, 'it'), (41.24, 'bro.'), (41.46, 'You'), (41.6, 'know'), (41.74, 'what'), (41.86, "I'm"), (41.98, 'saying?'), (42.16, 'Fake'), (42.6, '30?'), (42.9, "It's"), (43.22, 'real.'), (43.52, 'Real.'), (44.3, "It's"), (44.5, 'real'), (44.7, 'to'), (44.88, 'me'), (45.14, 'dammit!'), (46.22, "It's"), (46.5, 'real!')]),
]
T, SEGS = setup('t1', PIECES)
KSRC = SRC = '/dev/shm/k/t1.mkv'; WORDS = D + 't1.json'
LAYOUT = 'split'; SPLIT_T = 420; FT = 890; SPLIT_B = 1500; FACE = (110, 449, 362, 157)   # cuts off his logo (no logos in this campaign)
TITLE_STYLE = 'stroke'; TITLE_SIZE = 56; CAP_Y = 1360; CAP_CANVAS = True; SWOOSH = True; SEED = 12
TITLE = ['%Tim said no ^saving his streak', 'then did it the *NEXT *GAME {1f480}']
GRADE = dict(c=1.04, s=1.04, warm=0.0); MUSIC = ('Ts Pmo.mp3', 0.0, -9)
def events(et):
    t = lambda i, a: et(T(i, a), i)
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True), dict(k='riser', t=t(1, 12.48)), dict(k='cflash', t=t(1, 12.48)),
        dict(k='flash', c='red', t=t(2, 21.04), sfx='bell-miss.mp3', rel=-2.5),
        dict(k='hit', f='ceeday-huh-sound-effect (1).mp3', t=t(3, 49.22), rel=-6.0),
        dict(k='flash', c='green', t=t(4, 192.1), sfx='correct sfx.mp3', rel=-7.0),
        dict(k='flash', c='red', t=t(6, 40.95), sfx='fahhh sfx.mp3'), dict(k='flash', c='green', t=t(7, 41.66), sfx='ding sfx.mp3', rel=-6.0),
        dict(k='hit', f='akward sfx.mp3', t=t(8, 42.0), rel=-6.0),
        dict(k='flash', c='green', t=t(8, 45.16), sfx='kaching-sound-fx.mp3', rel=-6.0)]
