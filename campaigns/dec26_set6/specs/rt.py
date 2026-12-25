# BYB "rip table": already falling (teaser) -> "at the buzzer", redemption card says Stephen Curry auto -> "that's not possible! that can't be real life!" -> "I think I'm gonna go hands behind the back, I wanna break my nose" -> falls through the table -> "that wasn't a good idea" -> "I feel like Ron Holland"
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import setup, from_cuts, HQ   # rip_table = BYB_HOOKS "rip table.mp4" (720x1280), no burned-in text
S = '/tmp/claude-0/s/873993270388/scratchpad'
def Q(y, h=720, x=360): return (x, y, h)
PIECES, N = from_cuts('table', dict(
    teaser=[(0, Q(590), 0), (33.42, Q(700), .22)], pull=[(0, Q(660), 0), (7.23, Q(400, 640), 0)], shock=[(0, Q(400), 0), (17.35, (360, 960, 620), 0), (18.35, Q(560), 0), (19.55, Q(560), 0)],
    idea=[(0, Q(500), 0), (31.9, Q(560), .4)], fall=[(0, Q(590), 0), (33.42, Q(700), .22)], regret=[(0, Q(640), 0)], button=[(0, Q(470), 0), (41.6, (400, 440, 620), .5)]),
    fix={7: 'BUZZER!'}, work='wbyb', fall=dict(s0=32.71, s1=37.54), button=dict(s1=43.2))   # idea + fall + regret = one shot without a cut
T, SEGS = setup('rt', PIECES)
KSRC = SRC = '/dev/shm/k/rt.mkv'; WORDS = D + 'rt.json'; SPD, PITCH = 1.05, 1.05; SWOOSH = True; SEED = 31
TITLE = ['What ONE ^Steph ^Curry card', 'does to a *GROWN *MAN 💀']; GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.05); MUSIC = ('Ts Pmo.mp3', 0.0, -11); EXTRA_CAPS = []
JUMPS = (4, 5, 6)
FALL = 33.66   # the table breaks
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True), dict(k='riser', t=c(1)), dict(k='cflash', t=c(1)),
        dict(k='flash', c='green', t=t(1, 7.55), sfx='kaching-sound-fx.mp3', rel=-5.0),
        dict(k='cflash', t=c(2)), dict(k='ipop', img='speed trying not to scream.jpeg', t=t(2, 19.25), sfx='shock sfx.mp3', rel=0.0),
        dict(k='cflash', t=c(3)), dict(k='hit', f='ceeday-huh-sound-effect (1).mp3', t=t(3, 32.36), rel=2.0),
        dict(k='flash', c='red', t=t(4, FALL), sfx='fahhh sfx.mp3', rel=-2.0, sdur=1.3),
        dict(k='hit', f='bell-miss.mp3', t=t(5, 39.02), rel=-5.0), dict(k='hit', f='correct sfx.mp3', t=t(6, 42.62), rel=-2.0)]
