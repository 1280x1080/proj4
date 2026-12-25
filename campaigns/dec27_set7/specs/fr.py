# Nico "French class": "are you just here to make trouble?" -> how it started: "are you able to understand me, the basic French?" "I'm a giant beginner. How do I say 'Stefan, kiss me' in French?" "uh no, I don't think you want to say that" -> "are you here to learn French?" "I'm actually here for rehab, but f yeah, I'm down for the French" -> "that's not acceptable, I'm sorry" -> You have been removed
import sys, os, json; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import setup, piece, HQ, WORK   # fr = c23 from 39:25. Gallery has full names: only single tiles or close-ups are shown
S = '/tmp/claude-0/s/873993270388/scratchpad'; WW = json.load(open(WORK + 'wsrc/fr/words.json')); fix = {45: 'UNDERSTAND', 49: 'FRENCH?', 50: '', 53: 'GIANT', 54: 'BEGINNER.', 59: 'Stefan', 60: 'KISS', 61: 'ME', 63: 'FRENCH?', 80: 'TROUBLE?', 176: '', 177: 'REHAB,', 179: 'FCK', 184: 'the', 192: 'ACCEPTABLE.'}
def w(a, b): return [(WW[i]['s'], fix.get(i, WW[i]['w'])) for i in range(a, b + 1) if fix.get(i, 1)]
def C(x): return (x, 435, 868)
PIECES = [
    piece('fr', w(74, 80), [(0, C(1020), 0)], limit=34.1),
    piece('fr', w(41, 73), [(0, (384, 205, 300), 0), (23.2, C(930), 0), (23.967, C(900), .3), (25.367, (1530, 858, 300), 0), (26.267, C(1030), 0), (27.433, (430, 535, 300), 0), (28.3, C(1150), 0), (29.567, (390, 218, 310), 0), (30.3, C(1000), 0)], limit=32.19),
    piece('fr2', [(t - 54, x) for t, x in w(166, 194)], [(0, C(890), 0), (2.1, C(1130), 0), (5.167, C(870), 0), (7.6333, (905, 590, 900), 0), (7.7, (905, 590, 860), 1.8)], limit=8.03, s1=9.2)]   # fr2 = fr from 54.0, the picture "You have been removed" stands still at the end (other people's names covered)
T, SEGS = setup('fr', PIECES); SEGS[0]['hold1'] = T(0, 33.9)   # next picture = the gallery with full names
KSRC = SRC = '/dev/shm/k/fr.mkv'; WORDS = D + 'fr.json'; LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 66
TITLE = ['%Bro joined a ^FRENCH ^CLASS', 'for the *WRONG reason {1f62d}{1f64f}']
WM = (S + '/nico/wm.png', 540, 1580, 330); SEED = 46; SPD, PITCH = 1.05, 1.07; SWOOSH = True; GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.12); MUSIC = ('@mistfulplays “sus” EXTENDED version ｜ start from 0.00.mp3', 0.0, -8)
PRE = 'deblock=filter=strong:block=8:alpha=0.12:beta=0.07:gamma=0.06:delta=0.05,hqdn3d=3:2:4:4,'
JUMPS = ()
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True), dict(k='riser', t=c(1)), dict(k='cflash', t=c(1)),
        dict(k='flash', c='green', t=t(1, 23.95), sfx='correct sfx.mp3', rel=-13.0),
        dict(k='flash', c='purple', t=t(1, 26.97), sfx='rizz sfx.mp3', rel=-4.0, sdur=1.0), dict(k='ipop', img='speed try not to laugh.jpeg', t=t(1, 28.72), sfx='shock sfx.mp3', rel=-4.0),
        dict(k='cflash', t=c(2)), dict(k='flash', c='red', t=t(2, 3.13), sfx='ceeday-huh-sound-effect (1).mp3', rel=-11.0),
        dict(k='hit', f='windows-error-sound_9PcNR0C.mp3', t=t(2, 7.65), rel=-4.0), dict(k='flash', c='red', t=t(2, 8.12), sfx='fahhh sfx.mp3', rel=2.0, sdur=0.8), dict(k='mup', t=t(2, 8.12), end=99, db=7)]
