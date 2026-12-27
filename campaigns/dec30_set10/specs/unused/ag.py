# Clix "same age": "WORLD'S BEST DUNKER in the house!" -> "how OLD are you?" "21. your AGE" "WHAT?!" -> "I've WATCHED you like as a KID" "HELL yeah!" -> "as a kid we were the SAME AGE" -> "WHEN we were the SAME AGE... FOUR YEARS AGO, back in the day" "NOTED"
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import piece, setup, HQ
S = '/tmp/claude-0/s/873993270388/scratchpad'; YEL = (251, 255, 0)
def C(x, y=480, h=960): return (x, y, h)   # ci = stream 1:16:18 (no score board), ca = 1:40:25. Sub counter x > 1700: outside
PIECES = [
    piece('ci', [(30.61, "WORLD'S"), (31.25, 'BEST'), (31.70, 'DUNKER'), (32.31, 'in the'), (32.57, 'HOUSE!')], [(0, C(1140, 540, 1040), 0), (31.85, C(900, 540, 1040), .3)], gamma=1.15, limit=33.15),
    piece('ci', [(115.10, 'how'), (115.23, 'OLD'), (115.39, 'are'), (115.47, 'you?'), (115.87, '21.'), (116.22, 'your'), (116.46, 'AGE.'), (117.72, 'WHAT?!')], [(0, C(900), 0), (116.3, C(900, 470, 860), .35)], gamma=1.35, limit=118.5),
    piece('ca', [(30.27, 'so'), (30.56, "you've"), (30.77, 'been'), (30.82, 'watching'), (31.11, 'FORTNITE'), (31.66, 'like'), (31.88, 'CRAZY?'), (32.41, 'yeah,'), (32.70, 'I mean'), (33.05, "I've"), (33.19, 'WATCHED'), (33.48, 'you'), (33.90, 'like'), (34.05, 'as a'), (34.25, 'KID.'), (34.72, 'HELL'), (34.95, 'yeah!'), (35.27, 'I mean,'), (35.55, 'well,'), (35.69, 'as a'), (35.91, 'KID,'), (36.12, 'like'), (36.25, 'we were'), (36.49, 'the'), (36.55, 'SAME'), (36.68, 'AGE.')], [(0, C(1130), 0), (32.9, C(1120), .4), (35.0, C(1180), .3)], gamma=1.05, limit=37.60),
    piece('ca', [(41.08, 'when'), (41.21, 'we were'), (41.45, 'the same'), (41.65, 'age...'), (41.90, 'FOUR'), (42.05, 'YEARS'), (42.21, 'AGO.'), (42.42, 'back in'), (42.63, 'the day.'), (42.90, 'yeah'), (43.05, 'yeah'), (43.20, 'yeah.'), (43.41, 'NOTED.')], [(0, C(800), 0), (41.85, C(1150), .35), (42.7, C(1205), .3)], gamma=1.05, limit=43.80),
    piece('cd', [], [(0, (1150, 405, 810), 0)], gamma=1.25, s0=75.85, s1=77.15)]   # only pictures: a dunk from the same afternoon (1:29:54), proof for "best dunker"
T, SEGS = setup('ag', PIECES); SEGS = SEGS[:4]; SEGS[2]['vend'] = 15.83; SEGS[0]['hold0'] = T(0, 30.93); SEGS[0]['over'] = [(T(0, 31.72), SEGS[0]['s1'] + 1, T(4, 75.85), (1150, 405, 810))]
KSRC = SRC = '/dev/shm/k/ag.mkv'; WORDS = D + 'ag.json'; WIN = (420, 1500); SWOOSH = True; SEED = 78; SPD, PITCH = 1.05, 1.05
WM = ('/tmp/claude-0/s/601448848441/scratchpad/clix/logo/white.png', 540, 1602, 340)
PRE = 'deblock=filter=strong:block=8:alpha=0.12:beta=0.07:gamma=0.06:delta=0.05,hqdn3d=3:2:4:4,'
TITLE = ["The world's ^BEST ^DUNKER", 'grew up watching %Clix {1f480}']; TITLE_SIZE = 70
GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.05); MUSIC = ('ts_pmo_loop.wav', 0.0, -8)   # Ts Pmo, only the part without a voice, looped
JUMPS = (3,); CUT_OK = {}
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    lab = lambda seg, text, y, a, b, **k: dict(k='track', seg=seg, text=text, at=(540, y), keys=[(a, 0, 0), (b, 0, 0)], **k)
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True), dict(k='riser', t=c(1)), dict(k='cflash', t=c(1)),
        dict(k='hit', f='metal-gear-solid-alert-sound-effect.mp3', t=t(1, 116.46), rel=-15.5, dur=0.9), lab(1, '*both are 21*', 95, T(1, 116.46), SEGS[1]['s1']), dict(k='cflash', t=c(2)),
        dict(k='flash', c='green', t=t(2, 34.27), sfx='correct sfx.mp3', rel=-10.0),
        dict(k='ipop', img='patrick star water jug head.jpeg', t=t(2, 36.80), sfx='windows-error-sound_9PcNR0C.mp3', rel=-8.0),
        dict(k='flash', c='purple', t=t(3, 42.22), sfx='rizz sfx.mp3', rel=-6.0, sdur=0.9)]
