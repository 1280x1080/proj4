# Clix "injured dunker": gets dunked on -> "have you showed us your craziest dunk yet?" "I'm a little injured right now" -> "this is your injured effort?" -> "avulsion fracture in my hamstring" "and you just did that?" -> "I haven't dunked in two months" -> another dunk
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import setup, piece, HQ
S = '/tmp/claude-0/s/873993270388/scratchpad'
def C(x, y=480, h=960): return (x, y, h)   # inj = stream 1:42:27, N = 1:26:28.6 (score board y > 815)
PIECES = [
    piece('N', [], [(0, (900, 405, 810), 0), (136.4, (930, 405, 810), .3)], gamma=1.2, s0=135.3, s1=138.25),
    piece('inj', [(15.56, 'Have'), (15.74, 'you'), (15.86, 'showed'), (16.06, 'us'), (16.18, 'your'), (16.3, 'CRAZIEST'), (16.66, 'dunk'), (16.8, 'yet?'), (17.5, 'No,'), (17.68, 'I'), (17.74, "haven't.")], [(0, C(1235), 0), (17.35, C(1160, 430, 760), .3)], limit=19.0, gamma=1.15),
    piece('inj', [(20.46, 'You'), (20.6, 'see,'), (20.8, "I'm"), (20.9, 'a'), (21.0, 'LITTLE'), (21.16, 'INJURED'), (21.48, 'right'), (21.68, 'now.'), (21.9, "You're"), (22.1, 'INJURED?'), (22.64, 'Yeah.')], [(0, C(1090, 430, 760), 0), (21.85, C(1235), .3)], limit=24.2, gamma=1.15),
    piece('inj', [(25.32, 'This'), (25.46, 'is'), (25.6, 'your'), (25.7, 'INJURED'), (26.08, 'effort,'), (26.58, 'right?'), (26.68, 'This'), (26.74, 'is'), (26.82, 'my'), (26.94, 'INJURED'), (27.24, 'effort,'), (27.44, 'yeah.')], [(0, C(1010, 480, 900), 0), (26.9, C(1250, 440, 800), .4)], limit=28.25, gamma=1.15),
    piece('inj', [(29.56, 'I'), (29.58, 'have'), (30.02, 'an'), (30.1, 'avulsion'), (30.44, 'FRACTURE'), (30.86, 'in'), (31.0, 'my'), (31.14, 'HAMSTRING'), (31.56, 'right'), (32.0, 'now,'), (32.22, 'actually.'), (32.7, 'And'), (32.76, 'you'), (32.84, 'just'), (32.98, 'DID'), (33.12, 'that?'), (33.48, 'Yeah,'), (33.84, "that's"), (33.98, 'why'), (34.08, 'I'), (34.14, 'was'), (34.22, 'running'), (34.38, 'up'), (34.52, 'SLOW.')], [(0, C(1210, 440, 820), 0), (31.0, C(960, 440, 820), .4), (32.65, C(1240), .3), (33.45, C(930, 440, 820), .3)], limit=35.05, gamma=1.15),
    piece('inj', [(41.6, 'Yeah,'), (42.34, 'I'), (42.46, "haven't"), (42.76, 'DUNKED'), (42.94, 'in'), (43.0, 'like'), (43.1, 'TWO'), (43.24, 'MONTHS.'), (44.48, 'And'), (44.54, 'you'), (44.66, 'dunked'), (44.9, 'on'), (44.94, 'a'), (45.12, 'CLIX'), (45.22, 'stream'), (45.48, 'for'), (45.64, 'the'), (45.72, 'FIRST'), (45.9, 'time?'), (46.36, 'Yeah.')], [(0, C(960, 450, 820), 0), (44.2, C(1235), .3)], limit=47.0, gamma=1.15),
    piece('N', [], [(0, (860, 405, 810), 0), (221.0, (900, 405, 810), .3)], gamma=1.2, s0=220.72, s1=221.98)]
T, SEGS = setup('ij', PIECES); SEGS[2]['vend'] = 11.71
KSRC = SRC = '/dev/shm/k/ij.mkv'; WORDS = D + 'ij.json'; WIN = (420, 1500); SWOOSH = True; SEED = 61; SPD, PITCH = 1.05, 1.05
WM = ('/tmp/claude-0/s/601448848441/scratchpad/clix/logo/white.png', 540, 1602, 340)
PRE = 'deblock=filter=strong:block=8:alpha=0.12:beta=0.07:gamma=0.06:delta=0.05,hqdn3d=3:2:4:4,'
TITLE = ['%Clix got *DUNKED *ON', 'by an ^INJURED player {1f62d}{1f64f}']; TITLE_SIZE = 70
GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.1); MUSIC = ('Subway Surfers.mp3', 0.0, -9)
JUMPS = (2, 3, 4, 5)
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True), dict(k='flash', c='red', t=t(0, 137.12), sfx='fahhh sfx.mp3', rel=-6.0, sdur=1.0), dict(k='cflash', t=c(1)),
        dict(k='flash', c='purple', t=t(2, 21.18), sfx='bell-miss.mp3', rel=-4.5),
        dict(k='flash', c='red', t=t(4, 30.46), sfx='metal-gear-solid-alert-sound-effect.mp3', rel=-12.0, sdur=0.9),
        dict(k='ipop', img='curry 1 percent shot.jpeg', t=t(5, 43.55), sfx='shock sfx.mp3', rel=-21.0),
        dict(k='cflash', t=c(6)), dict(k='flash', c='red', t=t(6, 221.6), sfx='vine-boom.mp3', rel=-8.0)]
