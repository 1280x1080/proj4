# Nico: "I'm actually out in Visa, it's off the map" -> "where are you?" "New Zealand" "where at in New Zealand?" -> holds his laugh -> "uh, Visa" -> "so you can't find it online" -> friend cannot find it -> shows his phone: Google "visa new zealand"
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import setup, piece, HQ   # ni = the 2023 compilation (45:06 to 45:29)
S = '/tmp/claude-0/s/873993270388/scratchpad'
def C(x): return (x, 435, 868)
JT, FT = (960, 356, 345), (1285, 728, 345)   # tiles of the gallery, without the name tags
VI = [(2714.36, 'Oh,'), (2714.62, "I'm"), (2714.76, 'actually'), (2714.98, 'out'), (2715.12, 'in'), (2715.26, 'VISA.'), (2715.54, "It's"), (2715.86, 'off'), (2715.98, 'the'), (2716.12, 'MAP.')]
PIECES = [
 piece('ni', VI, [(0, JT, 0)], limit=2716.36),
 piece('ni', [(2706.64, 'Where'), (2706.84, 'are'), (2707.0, 'you?'), (2707.3, "I'm"), (2707.42, 'in'), (2707.54, 'NEW'), (2707.68, 'ZEALAND.'), (2708.28, 'Oh'), (2708.5, 'wow.'), (2708.96, 'Yeah.'), (2709.26, 'Where'), (2709.44, 'at'), (2709.6, 'in'), (2709.74, 'NEW'), (2709.9, 'ZEALAND?'), (2711.05, 'Uh,'), (2711.32, 'VISA.'),
   (2711.92, 'So'), (2712.14, 'you'), (2712.22, 'said'), (2712.38, "you're"), (2712.6, 'from'), (2712.82, 'WHERE'), (2713.1, 'in'), (2713.48, 'New'), (2713.82, 'Zealand'), (2714.06, 'again?')] + VI + [(2716.24, 'so'), (2716.36, 'you'), (2716.5, "can't"), (2716.68, 'find'), (2716.82, 'it'), (2716.94, 'ONLINE.'),
   (2717.2, 'Yeah,'), (2717.4, 'cause'), (2717.58, "I'm"), (2717.78, 'LOOKING'), (2717.98, 'here'), (2718.32, 'and'), (2718.66, 'not'), (2718.86, 'SEEING.'), (2719.84, "That's"), (2720.1, 'WEIRD.'), (2720.34, 'I'), (2720.5, 'could'), (2720.62, 'actually'), (2720.96, 'pull'), (2721.18, 'it'), (2721.28, 'up'), (2721.38, 'on'), (2721.42, 'my'), (2721.58, 'PHONE.'), (2721.78, "I'll"), (2722.0, 'show'), (2722.14, 'you.')],
   [(0, C(1070), 0), (2707.133, C(900), 0), (2708.267, C(735), 0), (2708.867, C(1042), 0), (2709.167, C(700), 0), (2710.233, C(960), 0), (2711.867, FT, 0), (2714.3, JT, 0), (2717.2, FT, 0), (2719.767, C(880), 0)], limit=2722.38),
 piece('ni', [(2726.84, 'NOT'), (2727.2, 'QUITE.')], [(0, (1215, 470, 900), 0)], s0=2725.92, s1=2728.28),
]
T, SEGS = setup('nz', PIECES); SEGS[2]['mirror'] = True   # his webcam is mirrored: flipped, so "visa new zealand" can be read
KSRC = SRC = '/dev/shm/k/nz.mkv'; WORDS = D + 'nz.json'; LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 66
TITLE = ['%Bro said he lives in ^VISA,', '*NEW *ZEALAND {1f62d}{1f64f}']
WM = (S + '/nico/wm.png', 540, 1580, 330); SEED = 25; SPD, PITCH = 1.05, 1.07; SWOOSH = True; GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.12); MUSIC = None   # the source already has music
PRE = 'deblock=filter=strong:block=8:alpha=0.12:beta=0.07:gamma=0.06:delta=0.05,hqdn3d=3:2:4:4,'
JUMPS = ()
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True), dict(k='riser', t=c(1)), dict(k='cflash', t=c(1)),
        dict(k='ipop', img='speed try not to laugh.jpeg', t=t(1, 2711.62), sfx='shock sfx.mp3', rel=-6.0),
        dict(k='flash', c='green', t=t(1, 2715.3), sfx='bell-miss.mp3', rel=-6.0),
        dict(k='ipop', img='an iq too high.jpeg', t=t(1, 2718.98), sfx='vine-boom.mp3', rel=-6.0),
        dict(k='cflash', t=c(2)), dict(k='hit', f='fahhh sfx.mp3', t=t(2, 2727.25), rel=-5.0)]
