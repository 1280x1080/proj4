# User flow (2026-12-24): bribes the ref -> "clean game, no cheating" -> 1v1, faked out (cut + zoom into his face, red flash + fah) -> "I don't think the ref can save me" -> asks for a move -> dunked on (red flash + fah)
import sys, json, os; D = '/home/user/proj4/campaigns/dec24_clix/specs/'; sys.path.insert(0, D); from flow import setup
HQ = '/tmp/claude-0/s/601448848441/scratchpad/clix/hq/'   # B = stream 0:51:30, M = 1:15:48.4 (1080p60). Sub counter + red logo x > 1705: cropped out
R = (1060, 540, 1080)
PIECES = [
 ('B', 110.62, 114.17, 1.22, [(110.62, (920, 500, 960), 0), (111.6, (1040, 490, 990), .8)], [(110.76, '$1,000'), (111.58, 'in'), (111.96, 'Buffalo'), (112.2, 'Wild'), (112.44, 'Wings'), (112.6, 'credit'), (112.92, 'if'), (113.0, 'you'), (113.08, 'fully'), (113.58, 'rig'), (113.78, 'the'), (113.92, 'game.')]),
 ('B', 121.30, 123.62, 1.22, [(121.3, (1080, 560, 900), 0), (122.95, (1000, 540, 1000), .2)], [(121.9, 'Referee,'), (122.3, 'hey,'), (122.56, 'clean'), (122.78, 'game,'), (123.06, 'no'), (123.2, 'CHEATING.')]),
 ('B', 202.20, 204.92, 1.2, [(202.2, (820, 560, 900), 0), (203.9, (830, 540, 780), .3)], []),
 ('S', 1.0, 2.20, 1.25, [(1.0, (838, 432, 400), 0), (1.12, (790, 440, 290), .45), (1.75, (780, 440, 250), .4)], []),   # his face in slow-mo, see slow.sh
 ('B', 206.10, 207.90, 1.18, [(206.1, (830, 540, 940), 0), (206.7, (990, 620, 900), 0)], []),
 ('B', 214.92, 216.78, 1.22, [(214.92, (800, 470, 860), 0), (215.3, (680, 340, 600), .2), (215.85, (780, 330, 640), .25), (216.1, (890, 400, 800), .25), (216.54, (950, 330, 640), 0)], [(215.0, 'I'), (215.2, "don't"), (215.55, 'think'), (215.86, 'the'), (215.96, 'REF'), (216.12, 'can'), (216.28, 'save'), (216.5, 'me.')]),
 ('Y', .6, 1.6, 1.22, [(.6, (890, 330, 640), 0), (.65, (905, 390, 580), .8)], [(.6, 'me.')]),   # his smile in slow-mo, room for the fah, see slow.sh
 ('M', 23.86, 25.90, 1.35, [(23.86, (1040, 540, 1080), 0), (24.75, (960, 540, 1080), .15), (25.45, (1170, 540, 1080), .2)], [(23.92, 'Hey,'), (24.42, 'show'), (24.66, 'me'), (24.82, 'a'), (24.96, 'move'), (25.12, 'where'), (25.27, 'I'), (25.42, 'can'), (25.56, 'learn.')]),
 ('M', 38.10, 42.05, 1.25, [(38.1, (820, 540, 1000), 0), (39.1, (900, 540, 1080), .12), (39.6, R, .2), (41.4, (1160, 540, 1080), .3)], []),
 ('M', 47.30, 48.35, 1.25, [(47.3, (870, 540, 1000), 0), (47.75, (1030, 500, 800), .3)], [(47.36, 'Yo,'), (47.52, 'what'), (47.62, 'just'), (47.76, 'happened'), (48.02, 'to'), (48.14, 'me?')]),
 ('X', 2.35, 4.97, 1.25, [(2.35, (880, 540, 1000), 0), (3.75, (700, 540, 1000), .15), (4.5, (865, 540, 1080), .35)], [(2.42, 'Yo,'), (2.6, 'did'), (2.7, 'I'), (2.8, 'just'), (2.94, 'get'), (3.04, 'DUNKED'), (3.5, 'bro?'), (3.88, 'Yeah'), (4.02, 'you'), (4.12, 'did.')]),   # X = M from 48.0, see slow.sh
]
T, SEGS = setup('rg', PIECES)
GAIN = {4: -4}   # crowd under the kaching
AF = {1: "volume=0.2:enable='lt(t,1.14)',"}   # somebody mumbles before 'Referee': turned down
CAPCOL = {T(0, 112.6): (130, 255, 20), T(5, 216.5): (255, 255, 255), T(6, .6): (255, 255, 255)}   # credit = the colour of its flash
KSRC = SRC = '/dev/shm/k/rg.mkv'; WORDS = D + 'rg.json'; WIN = (420, 1500); SWOOSH = True; SEED = 11
TITLE = ["%Clix ^rigged the game", "and still got *COOKED {1f62d}{1f64f}"]; TITLE_SIZE = 69   # text word for word from the user, emojis too
WM = ('/tmp/claude-0/s/601448848441/scratchpad/clix/logo/white.png', 540, 1602, 340)
FILTER = 'nightview'; GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.3)   # user 2026-12-24: CapCut Night-view Color + Sharpen Edges; g = light lift, the filter makes the dark restaurant too dark
PRE = 'deblock=filter=strong:block=8:alpha=0.12:beta=0.07:gamma=0.06:delta=0.05,hqdn3d=3:2:4:4,'   # cleans the stream's compression squares before the sharpening
MUSIC = ('Ts Pmo.mp3', 0.0, -9)
G = (130, 255, 20)
def events(et):
    t = lambda i, a: et(T(i, a), i)
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True), dict(k='riser', t=t(1, 121.30)), dict(k='cflash', t=t(1, 121.30)),
        dict(k='flash', c='green', t=t(0, 112.6), sfx='kaching-sound-fx.mp3', rel=-4.0),   # user: on 'credit'
        dict(k='flash', c='green', t=t(1, 121.80), sfx='ding sfx.mp3', rel=-3.0),   # user: The Professor comes into view (Clix steps aside)
        dict(k='track', seg=1, text='*The Professor*', c=G, keys=[(T(1, a), x, y) for a, x, y in json.load(open(D + 'h1.json'))]) if os.path.exists(D + 'h1.json') else dict(k='none'),
        dict(k='hit', f='shock sfx.mp3', t=t(2, 202.22), rel=-4.0),
        dict(k='flash', c='red', t=t(3, 1.02), sfx='fahhh sfx.mp3', rel=-2.0),
        dict(k='flash', c='green', t=t(4, 207.25), sfx='kaching-sound-fx.mp3', rel=-4.0),   # user: his shot goes in, rim camera
        dict(k='flash', c='red', t=t(5, 216.52), sfx='fahhh sfx.mp3', rel=-2.0),   # user: on 'me' ("I don't think the ref can save me")
        dict(k='cflash', t=t(7, 23.86)),
        dict(k='track', seg=8, text='*best dunker in the world*', c=G, keys=[(T(8, a), x, y) for a, x, y in ((38.15, 870, 330), (38.5, 825, 330), (38.8, 735, 330), (39.0, 745, 390), (39.1, 750, 400))]),
        dict(k='hit', f='metal-gear-solid-alert-sound-effect.mp3', t=t(8, 38.2), rel=-6.0),
        dict(k='riser', end='flash', t=t(8, 41.25), t0=t(8, 39.1)),   # user: riser under the dunk, stops when the red flash starts
        dict(k='flash', c='red', t=t(8, 41.25), sfx='fahhh sfx.mp3', rel=-2.0),
        dict(k='hit', f='ceeday-huh-sound-effect (1).mp3', t=t(9, 48.26), rel=-6.0),
        dict(k='hit', f='akward sfx.mp3', t=t(10, 4.42), rel=-3.0)]
