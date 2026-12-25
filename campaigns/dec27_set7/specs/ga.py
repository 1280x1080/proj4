# BYB "that's the goat": "THAT'S THE GOAT! the greatest player of all time!" -> how it started: "yo, I think we did it, that's gotta be debut" -> "this could be a million dollar sports card" -> "I never thought a blue piece of paper could do this to a grown man" -> the card: Anderson Garcia -> "top two Anderson fans in the world"
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import setup, from_cuts, HQ   # BYB_HOOKS "thats the goat.mp4" (720x1280). Burned-in text at 0-3 s and from 69.5 s (y 830 to 990): cropped out
S = '/tmp/claude-0/s/873993270388/scratchpad'
def Q(y, h=720, x=360): return (x, y, h)
PIECES, N = from_cuts('ga', dict(
    goat=[(0, Q(560), 0), (52.5, Q(520), .4)], debut=[(0, Q(360), 0), (8.12, Q(700), .2), (9.75, Q(400), .3)], million=[(0, Q(300, 600), 0)], blue=[(0, Q(640), 0), (37.9, Q(520), .5)],
    who=[(0, Q(700), 0), (48.2, Q(560), 0), (49.0, Q(700), 0), (49.4, Q(560), .2)], fans=[(0, Q(430, 600), 0)]),
    fix={137: 'GOAT!', 140: 'GREATEST', 141: 'PLAYER', 29: 'DEBUT.', 32: 'DEBUT!', 52: 'MILLION', 53: 'DOLLAR', 120: 'DOING', 133: 'ANDERSON', 134: 'GARCIA.'}, goat=dict(s0=50.84))
PIECES[4] = (*PIECES[4][:2], 50.75, *PIECES[4][3:5], PIECES[4][5][:-2] + [(49.0, 'ANDERSON'), (49.55, 'GARCIA.')], 50.3)   # listened: "Garcia" is over at 50.15, the screaming starts at 50.8
T, SEGS = setup('ga', PIECES)
KSRC = SRC = '/dev/shm/k/ga.mkv'; WORDS = D + 'ga.json'; SPD, PITCH = 1.05, 1.05; SWOOSH = True; SEED = 41
TITLE = ["Bro said it's a ^$1,000,000 ^CARD", 'then saw *WHO is on it 💀']; GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.05); MUSIC = ('Let Me Know on Melodica - Meme Sound Effect [l-YqEViY_xE].mp3', 0.0, -11); EXTRA_CAPS = []
JUMPS = (2,)
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True), dict(k='flash', c='green', t=t(0, 52.27), sfx='anime-wow-sound-effect.mp3', rel=-3.0, sdur=1.2), dict(k='riser', t=c(1)), dict(k='cflash', t=c(1)),
        dict(k='flash', c='green', t=t(2, 18.95), sfx='kaching-sound-fx.mp3', rel=-4.0),
        dict(k='cflash', t=c(3)), dict(k='ipop', img='speed trying not to scream.jpeg', t=t(3, 39.95), sfx='shock sfx.mp3', rel=-1.0),
        dict(k='cflash', t=c(4)), dict(k='flash', c='red', t=t(4, 48.98), sfx='fahhh sfx.mp3', rel=0.0, sdur=1.2),
        dict(k='cflash', t=c(5)), dict(k='hit', f='vine-boom.mp3', t=t(5, 73.2), rel=1.0)]
