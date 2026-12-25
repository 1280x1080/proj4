# BYB "Viva Mexico": two people scream "no way you did it!" -> how it started: "our guy came in here for the first time, he said Viva la Mexico, I'm only buying Mexico" -> "he may go for our guy! our man! rookie!" -> the card: Gilberto Mora -> "MORA!" -> "and he did, unbelievable"
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import setup, from_cuts, HQ   # BYB_HOOKS "no way he did it.mp4" (720x1280). Burned-in text at 0-3 s and from 51 s (y > 1000)
S = '/tmp/claude-0/s/873993270388/scratchpad'
def Q(y, h=720, x=360): return (x, y, h)
PIECES, N = from_cuts('mx', dict(
    noway=[(0, Q(640), 0), (33.95, Q(760), .25), (35.2, Q(580), .5)], guy=[(0, Q(700), 0), (41.9, Q(620), 0), (46.9, Q(300, 600), 0)],
    may=[(0, Q(400), 0), (20.467, Q(590), 0)], mora=[(0, Q(760, 700), 0), (30.833, Q(560), 0), (31.733, Q(560), 0)], did=[(0, Q(500), 0)]),
    fix={99: 'DID', 100: 'IT!', 119: 'VIVA', 120: 'LA', 121: 'MEXICO.', 129: 'ONLY', 130: 'BUYING', 131: 'MEXICO', 132: 'for Gilberto', 133: 'MORA.', 73: 'ROOKIE!', 90: 'MORA!'}, mora=dict(s0=29.9), did=dict(mute=True))
T, SEGS = setup('mx', PIECES)
KSRC = SRC = '/dev/shm/k/mx.mkv'; WORDS = D + 'mx.json'; SPD, PITCH = 1.05, 1.05; SWOOSH = True; SEED = 42
TITLE = ['Bro ONLY wanted ^MEXICO', 'then THIS *CARD came out 💀']; GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.05); MUSIC = ('One Piece OST - Mother Sea (First Part) [Extended Version] [o231fOo8cNg] start from 0.50.mp3', 0.5, -11); EXTRA_CAPS = []
JUMPS = ()
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True), dict(k='riser', t=c(1)), dict(k='cflash', t=c(1)),
        dict(k='flash', c='green', t=t(1, 44.16), sfx='correct sfx.mp3', rel=-2.0),
        dict(k='cflash', t=c(2)), dict(k='cflash', t=c(3)), dict(k='hit', f='metal-gear-solid-alert-sound-effect.mp3', t=t(2, 22.78), rel=-12.0, dur=0.9),
        dict(k='flash', c='green', t=t(3, 30.86), sfx='kaching-sound-fx.mp3', rel=2.0), dict(k='ipop', img='legendary golden scar.jpeg', t=t(3, 32.4), sfx='shock sfx.mp3', rel=-2.0),
        dict(k='cflash', t=c(4)), dict(k='hit', f='vine-boom.mp3', t=t(4, 51.72), rel=3.0)]
