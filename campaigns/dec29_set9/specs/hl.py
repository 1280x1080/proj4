# Clix "12 hours a day": "how do I look in your eyes as a basketball player?" -> "I play video games 12 hours a day for 8 years" -> the coach shows the pop up move, "looks like you have a string on there" -> Clix tries, "no, dang it" -> "first try, done"
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import setup, piece, HQ
S = '/tmp/claude-0/s/873993270388/scratchpad'
def C(x, y=480, h=960): return (x, y, h)   # hl = stream 2:19:48.8
PIECES = [
    piece('hl', [(14.34, 'Be'), (14.42, 'HONEST.'), (15.18, 'You'), (15.26, "haven't"), (15.44, 'seen'), (15.56, 'me'), (15.72, 'play,'), (16.44, 'but'), (16.56, 'how'), (16.68, 'do'), (16.78, 'I'), (16.88, 'LOOK'), (17.04, 'in'), (17.16, 'your'), (17.32, 'EYES?'), (17.96, 'As'), (18.12, 'a'), (18.14, 'BASKETBALL'), (18.42, 'player.')], [(0, C(1420), 0), (15.0, C(1100), .3), (16.4, C(1130, 440, 860), .3), (17.1, C(1240), .3)], limit=19.0, gamma=1.3),
    piece('hl', [(52.96, "I've"), (53.36, 'played'), (53.76, 'VIDEO'), (53.9, 'GAMES'), (54.16, 'for'), (54.62, '12'), (54.66, 'HOURS'), (54.86, 'a'), (55.0, 'DAY'), (55.1, 'for'), (55.42, '8'), (55.76, 'YEARS.')], [(0, C(960), 0), (55.3, C(860), .3)], limit=56.8, gamma=1.3),
    piece('hl', [(71.3, 'Whoa,'), (71.58, 'whoa,'), (71.86, 'WHAT'), (71.98, 'did'), (72.08, 'you'), (72.2, 'just'), (72.36, 'DO?'), (72.92, 'Wait,'), (73.1, 'wait,'), (73.18, 'do'), (73.22, 'that'), (73.82, 'AGAIN,'), (74.34, 'man.'), (74.94, 'It'), (75.02, 'looks'), (75.08, 'like'), (75.18, 'you'), (75.26, 'have'), (75.36, 'a'), (75.5, 'STRING'), (75.72, 'on'), (75.9, 'there.')], [(0, C(900), 0), (70.3, C(980), .3), (74.2, C(1000), .3), (75.2, C(960), .3)], limit=76.25, gamma=1.3, s0=68.5),
    piece('hl', [(127.12, 'Roll'), (127.2, 'it.'), (127.7, 'Yeah.'), (128.16, 'No,'), (128.52, 'no,'), (128.62, 'no.'), (129.12, 'DANG'), (129.54, 'it.')], [(0, C(1000), 0)], limit=130.5, gamma=1.3),
    piece('hl', [(166.72, 'Hey,'), (168.54, 'FIRST'), (168.76, 'TRY,'), (169.34, 'DONE.')], [(0, C(960), 0)], gamma=1.3, s1=170.75)]
T, SEGS = setup('hl', PIECES); SEGS[4]['vend'] = 28.29
KSRC = SRC = '/dev/shm/k/hl.mkv'; WORDS = D + 'hl.json'; WIN = (420, 1500); SWOOSH = True; SEED = 62; SPD, PITCH = 1.05, 1.05
WM = ('/tmp/claude-0/s/601448848441/scratchpad/clix/logo/white.png', 540, 1602, 340)
PRE = 'deblock=filter=strong:block=8:alpha=0.12:beta=0.07:gamma=0.06:delta=0.05,hqdn3d=3:2:4:4,'
TITLE = ['%Clix games ^12 ^HOURS a day', 'then tried a *PRO *MOVE {1f62d}{1f64f}']; TITLE_SIZE = 62
GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.12); MUSIC = ('joyful - chess (slowed).mp3', 2.0, -9)
JUMPS = ()
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True), dict(k='riser', t=c(1), t0=c(1) - 2.5), dict(k='cflash', t=c(1)),
        dict(k='flash', c='red', t=t(1, 54.64), sfx='windows-error-sound_9PcNR0C.mp3', rel=-9.0),
        dict(k='cflash', t=c(2)), dict(k='flash', c='green', t=t(2, 71.88), sfx='anime-wow-sound-effect.mp3', rel=-8.5, sdur=0.9),
        dict(k='cflash', t=c(3)), dict(k='flash', c='red', t=t(3, 129.14), sfx='fahhh sfx.mp3', rel=-5.0, sdur=0.8),
        dict(k='cflash', t=c(4)), dict(k='flash', c='green', t=t(4, 168.56), sfx='correct sfx.mp3', rel=-3.0), dict(k='ipop', img='feels the aura.jpeg', t=t(4, 169.68), sfx='shock sfx.mp3', rel=-13.0)]
