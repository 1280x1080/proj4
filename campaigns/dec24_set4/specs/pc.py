# Clix: "you just ruined a kid's Christmas" -> the best dunker misses the shot for a fan's free PC, blames the ceiling -> Hot Sauce: "your life is on the line" "WHAT?" -> NBA finals, tie game, just need one -> Clix makes it -> "you just won yourself a free gaming computer"
import sys, json, os; D = '/home/user/proj4/campaigns/dec24_set4/specs/'; sys.path.insert(0, D); from flow import setup
HQ = '/tmp/claude-0/s/601448848441/scratchpad/dec24/'   # P = stream 2:11:56.3, P2 = 2:12:36.3, Q = 2:16:13.8 (1080p60). Sub counter + red logo x > 1705: cropped out
def C(x, h=950): return (x, 475, h)
PIECES = [
 ('P', 20.16, 23.88, 1.28, [(20.16, C(830), 0), (21.1, C(620), .35), (22.7, (540, 420, 760), .25)], [(20.24, 'You'), (20.42, 'just'), (21.1, 'RUINED'), (21.56, 'a'), (21.74, "KID'S"), (22.02, 'CHRISTMAS.'), (22.78, 'He'), (22.88, 'was'), (23.02, 'EIGHT'), (23.22, 'years'), (23.44, 'old.')]),
 ('P2', 32.76, 34.72, 1.1, [(32.76, (1010, 485, 950), 0)], []),
 ('P2', 72.92, 75.22, 1.28, [(72.92, (1040, 505, 900), 0), (73.4, (1000, 505, 900), .3)], [(72.98, "It's"), (73.4, 'the'), (73.62, 'CEILING,'), (74.12, 'Shotz,'), (74.84, 'bro.')]),
 ('Q', 27.26, 31.04, 1.28, [(27.26, C(540), 0), (28.1, C(476), .3), (29.5, C(560), .4), (30.16, (1310, 400, 700), 0), (30.68, C(1010), 0)], [(27.32, 'Ignore'), (27.6, 'the'), (27.88, 'noise.'), (28.5, 'Your'), (28.62, 'LIFE'), (28.72, 'is'), (28.86, 'ON'), (28.96, 'the'), (29.1, 'LINE.'), (30.22, 'WHAT?')]),
 ('Q', 47.58, 48.9, 1.28, [(47.58, C(880), 0)], [(47.64, 'NBA'), (48.04, 'FINALS.')]),
 ('Q', 50.76, 51.98, 1.28, [(50.76, C(950), 0)], [(50.82, 'TIE'), (51.4, 'game.')]),
 ('Q', 59.0, 62.4, 1.28, [(59.0, C(890), 0), (60.6, C(1180), .3)], [(59.06, 'You'), (59.5, 'got'), (59.94, '29.'), (60.36, 'You'), (61.7, 'just'), (61.8, 'need'), (61.98, 'ONE.')]),
 ('Q', 75.66, 77.52, 1.15, [(75.66, C(800), 0), (76.367, (960, 485, 950), 0)], []),
 ('Q', 79.6, 81.66, 1.28, [(79.6, C(1000), 0)], [(80.16, 'YEAH!')]),
 ('Q', 87.4, 91.72, 1.28, [(87.4, C(1120), 0), (87.75, C(960), .2), (88.45, C(890), .2), (89.0, C(1030), .25), (89.6, C(950), .25)], [(87.44, 'You'), (87.52, 'just'), (87.7, 'WON'), (87.94, 'yourself'), (88.28, 'a'), (88.58, 'FREE'), (88.94, 'gaming'), (89.5, 'computer.'), (90.1, 'W'), (90.72, 'Buffalo'), (91.06, 'Wild'), (91.34, 'Wings.')]),
]
T, SEGS = setup('pc', PIECES)
KSRC = SRC = '/dev/shm/k/pc.mkv'; WORDS = D + 'pc.json'; WIN = (420, 1500); SWOOSH = True; SEED = 27
TITLE = ["%Clix had *ONE *SHOT to win", "a fan a ^FREE ^PC {1f62d}{1f64f}"]; TITLE_SIZE = 69
WM = ('/tmp/claude-0/s/601448848441/scratchpad/clix/logo/white.png', 540, 1602, 340)
GRADE = dict(c=1.05, s=1.08, warm=0.0); MUSIC = ('Ts Pmo.mp3', 0.0, -9)
CAPCOL = {T(9, 88.58): (130, 255, 20)}
def events(et):
    t = lambda i, a: et(T(i, a), i)
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True), dict(k='riser', t=t(1, 32.76)), dict(k='cflash', t=t(1, 32.76)),
        dict(k='flash', c='red', t=t(1, 34.06), sfx='fahhh sfx.mp3', rel=-2.0),
        dict(k='track', seg=2, text='*best dunker in the world*', c=(130, 255, 20), keys=[(T(2, a), x, y) for a, x, y in ((72.95, 1040, 495), (73.5, 1000, 400), (74.1, 900, 435), (74.7, 1000, 285), (75.2, 960, 200))]),
        dict(k='cflash', t=t(3, 27.26)),
        dict(k='hit', f='metal-gear-solid-alert-sound-effect.mp3', t=t(3, 29.5), rel=-5.0),
        dict(k='riser', end='flash', t=t(7, 76.96), t0=t(6, 61.6)),
        dict(k='flash', c='green', t=t(7, 76.96), sfx='kaching-sound-fx.mp3', rel=-3.0),
        dict(k='flash', c='green', t=t(9, 88.6), sfx='correct sfx.mp3', rel=-6.0)]
