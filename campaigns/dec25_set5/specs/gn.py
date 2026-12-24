# Nico: "then why are you here?" "observation" -> late to game night, "I just hit a family of five with my truck, but I'm here now" "oh no, that's okay" -> "I don't play games anyways" -> "you won't be able to observe either, you have to have the board" -> "is that an insult?"
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import setup, piece, HQ   # ni = the 2023 compilation (22:11 to 22:46)
S = '/tmp/claude-0/s/873993270388/scratchpad'
def C(x): return (x, 435, 868)
W1 = [(1357.38, 'Then'), (1357.54, 'WHY'), (1357.7, 'are'), (1357.82, 'you'), (1357.94, 'here?'), (1358.28, 'OBSERVATION.')]; C1 = [(1357.333, C(790), 0), (1358.267, C(1195), 0)]
PIECES = [
 piece('ni', W1, [(0, C(790), 0), (1358.267, C(1195), 0)], limit=1359.04),
 piece('ni', [(1331.5, 'Hey!'), (1331.78, "I'm"), (1331.95, 'JJ.'), (1332.2, 'Sorry'), (1332.36, "I'm"), (1332.48, 'late.'), (1332.7, 'I'), (1332.76, 'just'), (1332.9, 'HIT'), (1333.0, 'a'), (1333.12, 'FAMILY'), (1333.36, 'of'), (1333.48, 'FIVE'), (1333.66, 'with'), (1333.78, 'my'), (1333.88, 'TRUCK,'), (1334.14, 'but'), (1334.3, "I'm"), (1334.44, 'here'), (1334.54, 'now.'),
   (1335.62, 'Oh'), (1335.98, 'no,'), (1336.28, "that's"), (1336.52, 'OKAY.'), (1336.8, 'Yeah,'), (1337.1, "it's"), (1337.22, 'all'), (1337.36, 'GOOD.')],
   [(0, (1240, 300, 450), 0), (1332.067, C(1095), 0), (1334.1, (1440, 290, 450), 0), (1334.767, C(970), 0), (1336.233, (515, 285, 440), 0)], limit=1337.72),
 piece('ni', [(1353.06, 'You'), (1353.26, "won't"), (1353.42, 'be'), (1353.5, 'able'), (1353.62, 'to'), (1353.76, 'PLAY'), (1353.92, 'though,'), (1354.12, 'JJ,'), (1354.4, 'so...'), (1354.78, 'I'), (1355.0, "don't"), (1355.1, 'play'), (1355.28, 'GAMES'), (1355.58, 'anyways.')] + W1 + [(1359.04, 'Oh,'), (1359.46, 'well,'), (1359.74, 'you'), (1359.94, "won't"), (1360.08, 'really'), (1360.3, 'be'), (1360.36, 'able'), (1360.42, 'to'), (1360.5, 'OBSERVE'), (1360.96, 'anything'), (1361.4, 'either,'), (1361.82, 'because'), (1362.08, 'you'), (1362.24, 'have'), (1362.36, 'to'), (1362.46, 'have'), (1362.54, 'the'), (1362.7, 'BOARD.'),
   (1362.94, 'Is'), (1363.14, 'that'), (1363.32, 'an'), (1363.46, 'INSULT?'), (1363.78, 'No,'), (1364.12, 'no.'), (1364.28, 'Sorry,'), (1364.7, 'no'), (1365.02, 'BRAGGING,'), (1365.34, 'miss.')],
   [(0, C(765), 0), (1354.767, C(1095), 0), (1356.1, C(945), 0)] + C1 + [(1359.167, (450, 262, 440), 0), (1361.833, C(965), 0), (1362.9, C(1290), 0), (1363.867, C(1094), 0), (1364.367, C(1135), 0)], limit=1365.64),
]
T, SEGS = setup('gn', PIECES)
KSRC = SRC = '/dev/shm/k/gn.mkv'; WORDS = D + 'gn.json'; LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 66
TITLE = ['%Bro joined a ^GAME ^NIGHT', 'just for *OBSERVATION {1f62d}{1f64f}']
WM = (S + '/nico/wm.png', 540, 1580, 330); SEED = 26; SPD, PITCH = 1.05, 1.07; SWOOSH = True; GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.12); MUSIC = None   # the source already has music
PRE = 'deblock=filter=strong:block=8:alpha=0.12:beta=0.07:gamma=0.06:delta=0.05,hqdn3d=3:2:4:4,'
JUMPS = ()
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True), dict(k='riser', t=c(1)), dict(k='cflash', t=c(1)),
        dict(k='flash', c='red', t=t(1, 1333.14), sfx='fahhh sfx.mp3', rel=-6.0, sdur=1.2),
        dict(k='ipop', img='speed trying not to scream.jpeg', t=t(1, 1334.86), sfx='vine-boom.mp3', rel=-4.0),
        dict(k='cflash', t=c(2)),
        dict(k='ipop', img='an iq too high.jpeg', t=t(2, 1358.96), sfx='shock sfx.mp3', rel=-7.0),
        dict(k='flash', c='green', t=t(2, 1363.5), sfx='ceeday-huh-sound-effect (1).mp3', rel=-6.0)]
