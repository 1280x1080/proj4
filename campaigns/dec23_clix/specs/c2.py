# 2 - $1,000 to the ref. Hook = the offer, story = big talk -> bonk -> cooked -> excuses -> 3-1 / 4-1
import sys, json, os; D = '/home/user/proj4/campaigns/dec23_clix/specs/'; sys.path.insert(0, D); from flow import setup
PIECES = [
 ('B', 110.62, 114.17, 1.22, [(110.62, (920, 500, 960), 0), (111.6, (1040, 490, 990), .8)], [(110.76, '$1,000'), (111.58, 'in'), (111.96, 'Buffalo'), (112.2, 'Wild'), (112.44, 'Wings'), (112.6, 'credit'), (112.92, 'if'), (113.0, 'you'), (113.08, 'fully'), (113.58, 'rig'), (113.78, 'the'), (113.92, 'game.')]),
 ('F', 15.22, 17.98, 1.18, [(15.22, (960, 480, 820), 0), (16.7, (940, 430, 640), .6)], [(15.28, 'I'), (15.68, 'was'), (15.8, 'just'), (15.96, 'telling'), (16.12, 'my'), (16.34, 'chat'), (16.54, 'I'), (16.74, 'could'), (16.86, 'beat'), (17.06, 'everybody'), (17.46, 'in'), (17.55, 'a'), (17.64, '1v1.')]),
 ('C', 2.40, 5.30, 1.18, [(2.4, (1010, 560, 1040), 0), (4.5, (960, 430, 720), .3)], []),
 ('C', 96.40, 99.12, 1.18, [(96.4, (960, 405, 810), 0), (97.45, (700, 405, 810), .3), (98.25, (830, 405, 810), .3)], []),
 ('B', 214.95, 216.65, 1.18, [(214.95, (800, 470, 860), 0), (215.3, (680, 340, 600), .2), (215.85, (780, 350, 600), .25), (216.1, (900, 400, 780), .25)], [(215.06, 'I'), (215.38, "don't"), (215.7, 'think'), (215.84, 'the'), (216.0, 'ref'), (216.08, 'can'), (216.24, 'save'), (216.44, 'me.')]),
 ('C', 165.20, 169.40, 1.18, [(165.2, (960, 405, 810), 0), (167.0, (1110, 405, 810), .3), (167.95, (1040, 405, 810), .3), (168.9, (930, 405, 810), .2)], [(165.65, 'Yo'), (165.92, 'the'), (166.04, 'sun'), (166.55, 'bruh!'), (168.6, "Sun's"), (168.88, 'in'), (168.94, 'my'), (169.06, 'eyes!')]),
 ('E', 125.14, 128.90, 1.22, [(125.14, (980, 540, 1080), 0), (127.98, (420, 500, 820), .15)], [(125.2, 'I'), (125.32, 'versed'), (125.52, 'the'), (125.72, 'Professor.'), (126.14, 'He'), (126.56, 'beat'), (126.74, 'me'), (127.2, '3-1.')]),
 ('E', 128.90, 130.34, 1.22, [(128.9, (420, 500, 820), 0), (129.2, (520, 500, 700), .25), (129.5, (720, 480, 560), .35)], [(129.15, '4-1.')]),   # own piece: "4-1" is said quietly, so it gets its own voice level
]
T, SEGS = setup('c2', PIECES)
KSRC = SRC = '/dev/shm/k/c2.mkv'; WORDS = D + 'c2.json'; WIN = (420, 1500); CAP_Y = 1300; SWOOSH = True; SEED = 8
TITLE = ["%Clix offered the ref ^$1,000", "and still got *COOKED {1f62d}"]; TITLE_SIZE = 68
WM = ('/tmp/claude-0/s/601448848441/scratchpad/clix/logo/white.png', 540, 1602, 340)
GRADE = dict(c=1.05, s=1.08, warm=0.0); MUSIC = ('kai-cenat-suspense loop.wav', 0.65, -8)   # start 0.65: the swells land on the start of the story, the ball on his head and right after "4-1"
_L = '/tmp/claude-0/s/873993270388/scratchpad/res/songs/'   # user 2026-12-23: Kai Cenat suspense. Loop version: cut at 18.12 s (file stops in the middle of a swell), quiet tails lifted so the gaps are not empty
if not os.path.exists(_L + MUSIC[0]):
    import subprocess; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', _L + 'kai-cenat-suspense.mp3', '-af', 'atrim=0:18.12,acompressor=threshold=-45dB:ratio=3.5:attack=30:release=400:makeup=12', '-ar', '48000', _L + MUSIC[0]], check=True)
HD = lambda n, i: [(T(i, a), x, y) for a, x, y in json.load(open(D + n)) if PIECES[i][1] - .03 <= a <= PIECES[i][2]]
CAPCOL = {T(0, 110.76): (130, 255, 20)}
def events(et):
    t = lambda i, a: et(T(i, a), i); G = (130, 255, 20)
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True), dict(k='riser', t=t(1, 15.22)), dict(k='cflash', t=t(1, 15.22)),
        dict(k='track', seg=2, text='*The Professor*', c=G, keys=[q for q in HD('h3.json', 2) if q[0] <= T(2, 4.85)]), dict(k='hit', f='metal-gear-solid-alert-sound-effect.mp3', t=t(2, 2.42), rel=-6.0),
        dict(k='flash', c='purple', t=t(2, 4.95), sfx='slap-sound-effect-funny-memes.mp3', rel=-3.0),
        dict(k='flash', c='red', t=t(3, 98.55), sfx='fahhh sfx.mp3'),
        dict(k='hit', f='studio-audience-awwww-sound-fx.mp3', t=t(4, 216.5), rel=-3.0, noduck=True, dur=1.5),
        dict(k='hit', f='akward sfx.mp3', t=t(5, 169.33), rel=-3.0),
        dict(k='flash', c='red', t=t(7, 129.6), sfx='vine-boom.mp3', rel=-1.0, noduck=True)]
