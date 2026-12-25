# Clix "older than LeBron": reads the chat "Clix is going to get cooked so hard" -> how old is The Professor? "let me guess, 38" -> "you're older? are you older than LeBron?" "older" -> "if I get cooked, that means LeBron can keep going" -> he drives past Clix, layup -> slow motion of it: "moving like that at 42? I don't know what peptides he's on"
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import setup, from_cuts, piece, HQ   # Dec 9 stream: oa = 0:51:58, B = 0:51:30, olp = the layup of B slowed down 1.6x + his words 3 minutes later (ob = 0:55:00, there the camera only shows his neck). Sub counter x > 1690, stream logo y > 965
def C(x, y=480, h=960): return (x, y, h)
PIECES, N = from_cuts('ol', dict(
    chat=[(0, C(1130), 0), (6.5, C(1210), .3), (8.1, C(620), .3)], age=[(0, C(780), 0)],
    thank=[(0, C(1000), 0), (34.25, C(860), .4), (35.75, C(600), .3), (36.85, C(900), .3), (37.5, C(1000), .3)], bron=[(0, C(950), 0)], pep=[(0, C(950), 0)]),
    fix={29: 'CLIX', 34: 'COOKED', 115: 'Yes...', 116: '', 117: '38?', 118: '', 119: '', 122: 'OLDER?', 128: 'LEBRON?', 129: 'OLDER.', 135: 'COOKED,', 138: 'LEBRON'}, gamma=dict(oa=1.12), age=dict(mute=True), thank=dict(mute=True))
PIECES[2] = (*PIECES[2][:5], PIECES[2][5][:-3] + [(36.56, 'OLDER.'), (37.2, 'OLDER'), (37.42, 'than'), (37.58, 'LEBRON.')], 37.86)   # listened: "older", then "older than LeBron"
PIECES = PIECES[:4] + [piece('B', [], [(0, C(960), 0), (157.15, C(790), .3), (157.85, C(930), .4)], gamma=1.12, s0=156.3, s1=160.32)]
o = 15.7; PIECES.append(piece('olp', [(16.09 - o, 'Moving'), (16.38 - o, 'like'), (16.49 - o, 'that'), (16.70 - o, 'at'), (16.75 - o, '42?'), (17.99 - o, 'I'), (18.05 - o, "don't"), (18.11 - o, 'know'), (18.17 - o, 'what'), (18.43 - o, 'PEPTIDES'), (18.87 - o, "he's"), (18.95 - o, 'on.')],
    [(0, C(980, 600, 840), 0), (1.0, C(760, 600, 840), .35), (1.75, C(880, 580, 840), .4), (2.6, C(950, 470, 920), .6)], limit=19.2 - o, gamma=1.12))
T, SEGS = setup('ol', PIECES); SEGS[2]['hold1'] = T(2, 37.84)   # then the camera whips away
KSRC = SRC = '/dev/shm/k/ol.mkv'; WORDS = D + 'ol.json'; WIN = (420, 1500); SWOOSH = True; SEED = 44; SPD = 1.05
TITLE = ["He's *OLDER than ^LEBRON", 'and still cooked %Clix {1f62d}{1f64f}']; TITLE_SIZE = 70
WM = ('/tmp/claude-0/s/601448848441/scratchpad/clix/logo/white.png', 540, 1602, 340)
PRE = 'deblock=filter=strong:block=8:alpha=0.12:beta=0.07:gamma=0.06:delta=0.05,hqdn3d=3:2:4:4,'
AF = {2: 'compand=attacks=0.01:decays=0.15:points=-80/-80|-38/-38|-30/-23|-24/-17|-12/-11|0/-5,'}   # "are you older than LeBron?" "older" is said very quietly: lifted
GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.12); MUSIC = ('Subway Surfers.mp3', 0.0, -9)
JUMPS = (2,)
IN = 159.22   # the layup goes in
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True), dict(k='flash', c='red', t=t(0, 7.68), sfx='fahhh sfx.mp3', rel=-3.0, sdur=0.9), dict(k='cflash', t=c(1)),
        dict(k='track', seg=1, text='*The Professor*', c=(130, 255, 20), keys=[(T(1, 28.62), 764, 318), (T(1, 29.2), 785, 310), (T(1, 29.8), 764, 266), (T(1, 30.35), 752, 226)]),
        dict(k='hit', f='ceeday-huh-sound-effect (1).mp3', t=t(2, 33.62), rel=-4.0),
        dict(k='flash', c='green', t=t(2, 37.22), sfx='correct sfx.mp3', rel=-1.0),
        dict(k='cflash', t=c(3)), dict(k='cflash', t=c(4)), dict(k='riser', end='flash', t=t(4, IN), t0=t(4, 157.0)), dict(k='flash', c='red', t=t(4, IN), sfx='fahhh sfx.mp3', rel=1.0, sdur=1.0),
        dict(k='cflash', t=c(5)), dict(k='ipop', img='feels the aura.jpeg', t=t(5, 17.32 - o), sfx='mogged bp sfx.mp3', rel=-6.0, sdur=1.0)]
