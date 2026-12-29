# CoCo "the point of GTA": "what is the GOAL? what do you GET?" -> flash back: League of Legends stage, "I need to know more about GAMING" -> "you're stealing CARS" -> "is the winner somebody who accumulates the MOST?" -> "an alternate REALITY, there's no real OBJECTIVE"
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import piece, setup, HQ
S = '/tmp/claude-0/s/873993270388/scratchpad'
# gv = vlog from 13:34 (face lifted: light.py, voice without the vlog's own music: sepv.py), p = from 5:25, st = from 4:15 (2560x1440)
PIECES = [
    piece('gv', [(2.98, 'the'), (3.02, 'ONLY'), (3.26, 'thing'), (3.46, 'that I'), (3.72, 'feel like'), (4.24, 'I'), (4.68, 'DONT'), (5.38, 'get'), (5.58, 'about'), (5.86, 'GTA'), (6.22, 'is'), (6.44, 'what'), (6.74, 'is the'), (7.18, 'what is'), (7.46, 'the'), (7.58, 'GOAL')], [(0, (900, 775, 1080), 0), (4.0, (1000, 715, 1080), .5), (6.4, (880, 815, 1080), .5)], limit=7.93),
    piece('p', [(9.20, 'lets go'), (9.62, 'LEAGUE'), (9.82, 'of'), (10.0, 'LEGENDS')], [(0, (1500, 760, 1300), 0)], limit=10.9, tail=.15),
    piece('st', [], [(0, (1130, 690, 1180), 0)], s0=16.9, s1=18.2),
    piece('p', [(12.42, 'I'), (12.46, 'need to'), (12.68, 'KNOW'), (12.78, 'more'), (12.94, 'about'), (13.14, 'GAMING')], [(0, (1440, 780, 1300), 0)], limit=13.42),
    piece('gv', [(10.36, 'what do'), (10.64, 'you'), (10.76, 'get'), (10.96, 'OUT'), (11.14, 'of it'), (13.56, 'youre'), (13.96, 'STEALING'), (14.18, 'CARS')], [(0, (880, 815, 1080), 0), (11.9, (865, 825, 920), 1.6)], limit=14.7),
    piece('gv', [(17.42, 'so'), (17.82, 'is the'), (18.38, 'WINNER'), (18.52, 'somebody'), (18.84, 'who'), (19.06, 'ACCUMULATES'), (19.80, 'the'), (20.04, 'MOST'), (20.66, 'huh')], [(0, (860, 815, 1080), 0)], tail=.55, limit=23.7),
    piece('gv', [(23.86, 'so'), (24.26, 'its'), (24.66, 'BASICALLY'), (24.92, 'just like'), (25.26, 'an'), (25.44, 'ALTERNATE'), (25.82, 'REALITY'), (26.44, 'theres'), (26.66, 'no'), (26.78, 'REAL'), (26.98, 'OBJECTIVE')], [(0, (900, 775, 1080), 0), (25.0, (880, 775, 960), 1.8)], s1=27.78)]
T, SEGS = setup('gt', PIECES)
KSRC = SRC = '/dev/shm/k/gt.mkv'; WORDS = D + 'gt.json'; LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; SWOOSH = True; SEED = 92; SPD, PITCH = 1.05, 1.07
TITLE = ['%CoCo %Jones tries to understand', 'the *POINT of ^GTA {1f62d}{1f64f}']; TITLE_SIZE = 62
GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.05); MUSIC = ('Let Me Know on Melodica - Meme Sound Effect [l-YqEViY_xE].mp3', 0.0, -8.0)
JUMPS = (2, 3, 5, 6); CUT_OK = {}
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    lab = lambda seg, text, y, a, b, **k: dict(k='track', seg=seg, text=text, at=(540, y), keys=[(a, 0, 0), (b, 0, 0)], **k)
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True), dict(k='riser', t=c(1)), dict(k='cflash', t=c(1)),
        lab(1, '*earlier at LoL Worlds*', 95, SEGS[1]['s0'], SEGS[1]['s1']), lab(2, '*earlier at LoL Worlds*', 95, SEGS[2]['s0'], SEGS[2]['s1']),
        dict(k='cflash', t=c(4)), dict(k='flash', c='red', t=t(4, 14.2), sfx='metal-gear-solid-alert-sound-effect.mp3', rel=-7.0),
        dict(k='ipop', img='speed try not to laugh.jpeg', t=t(5, 20.75), sfx='shock sfx.mp3', rel=-8.0)]
