# BYB "rise up": "SUPER! FOR FREE! OH MY GOD!" -> two people on the stream every day, never buy a thing, always positive -> a viewer (Rise Up) bought them a free box -> the 1 of 1 Dylan Harper superfractor -> scream -> "rise up and bring the earth down!"
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import setup, from_cuts, HQ   # BYB_HOOKS "rise up and bring the earth down.mp4" (720x1280), burned-in text only in the first 5 s (not used)
S = '/tmp/claude-0/s/873993270388/scratchpad'
def Q(y, h=720, x=360): return (x, y, h)
PIECES, N = from_cuts('rise', dict(
    hook=[(0, Q(320, 630), 0)], people=[(0, Q(500, 660, 380), 0)], flip=[(0, Q(790), 0)],
    scream=[(0, Q(790), 0), (40.55, (360, 320, 630), 0), (45.0, Q(560), 0)], rise=[(0, Q(520), 0)]),
    fix={57: 'UP', 113: 'EARTH', 95: '', 96: '', 97: 'HARPER', 98: '', 99: 'SUPER!', 100: 'FOR FREE!'}, work='wbyb', hook=dict(s0=40.6))
PIECES[-1][5][-3:] = [(48.08, 'the'), (48.15, 'EARTH'), (48.65, 'down!')]   # listened
T, SEGS = setup('ru', PIECES)
KSRC = SRC = '/dev/shm/k/ru.mkv'; WORDS = D + 'ru.json'; SPD, PITCH = 1.05, 1.05; SWOOSH = True; SEED = 32
TITLE = ['They ^NEVER buy a thing', 'so a viewer did *THIS 💀']; GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.05); MUSIC = ('Say Goodbye - Lodoni.mp3', 0.0, -11); EXTRA_CAPS = []
JUMPS = (3, 4)
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True), dict(k='riser', t=c(1)), dict(k='cflash', t=c(1)), 
        dict(k='hit', f='ceeday-huh-sound-effect (1).mp3', t=t(1, 18.42), rel=0.0), dict(k='flash', c='green', t=t(1, 22.09), sfx='kaching-sound-fx.mp3', rel=-4.0),
        dict(k='cflash', t=c(2)), dict(k='riser', end='flash', t=t(2, 39.32), t0=t(2, 37.25)), dict(k='flash', c='green', t=t(2, 39.32), sfx=None), dict(k='hit', f='anime-wow-sound-effect.mp3', t=t(2, 39.32), rel=-4.0, dur=1.2),
        dict(k='ipop', img='squid game celebration.jpeg', t=t(3, 43.62), sfx='vine-boom.mp3', rel=3.0),
        dict(k='flash', c='green', t=t(4, 48.65), sfx='correct sfx.mp3', rel=-5.0)]
