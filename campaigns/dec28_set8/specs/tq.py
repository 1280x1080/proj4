# Nico "vegan cooking class": "as a vegan to a vegan, I just had a quick question... how do we feel about beef and cheese taquitos?" -> the host only stares -> "that's not the topic of this class, and I think you know that" -> "everyone eats steak here and there, let's be honest" -> "Chris, remove that young man" "no one likes steak here?" -> You have been removed
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import setup, piece, HQ   # c2a = c22 from 0:40, c2b = c22 from 1:12. Gallery has full names: only single tiles or close-ups are shown
S = '/tmp/claude-0/s/873993270388/scratchpad'
def C(x): return (x, 435, 868)
JJ = (960, 215, 300); HO = (393, 215, 300)
PIECES = [
    piece('c2a', [(10.42, 'Uh,'), (10.82, 'as'), (11.06, 'a'), (11.26, 'VEGAN'), (11.48, 'to'), (11.7, 'a'), (11.84, 'VEGAN,'), (12.12, 'I'), (12.42, 'just'), (12.52, 'had'), (12.62, 'a'), (12.7, 'quick'), (12.84, 'QUESTION.')], [(0, C(1010), 0), (10.8167, JJ, 0)], limit=13.34),
    piece('c2b', [(0.9, 'Of'), (1.08, 'course,'), (1.38, 'I'), (1.64, 'just'), (1.76, 'want'), (1.88, 'to'), (1.96, 'know'), (2.2, 'how'), (2.44, 'we'), (2.68, 'feel'), (2.98, 'about'), (3.36, 'BEEF'), (3.68, 'and'), (3.84, 'CHEESE'), (4.08, 'TAQUITOS.')], [(0, C(1010), 0), (1.4667, JJ, 0), (3.3167, C(960), 0), (4.7, C(880), 0), (4.75, (880, 330, 560), 1.2)], limit=6.1, s1=5.85),
    piece('c2b', [(11.42, "that's"), (11.58, 'not'), (11.72, 'the'), (11.86, 'TOPIC'), (12.14, 'that'), (12.38, 'is'), (12.56, 'part'), (12.82, 'of'), (12.94, 'this'), (13.08, 'CLASS.'), (13.46, 'And'), (13.72, 'I'), (13.84, 'think'), (13.98, 'you'), (14.12, 'KNOW'), (14.34, 'that.')], [(0, C(1010), 0), (13.5, (900, 320, 620), .4)], limit=14.9),
    piece('c2b', [(25.26, 'Anyways,'), (25.74, 'I'), (26.06, 'was'), (26.36, 'saying'), (26.64, 'I'), (26.88, 'was'), (27.04, 'a'), (27.26, 'VEGAN,'), (27.5, 'but'), (27.88, 'you'), (28.1, 'know,'), (28.44, 'everyone'), (28.8, 'eats'), (29.04, 'STEAK'), (29.32, 'here'), (29.52, 'and'), (29.62, 'there.'), (29.8, "Let's"), (30.02, 'be'), (30.12, 'HONEST,'), (30.46, 'like'), (30.64, 'we'), (30.78, 'ALL'), (30.9, 'like'), (31.08, 'STEAK.')], [(0, C(1010), 0), (27.6167, JJ, 0), (28.3167, C(960), 0), (29.7833, JJ, 0), (30.45, C(960), 0), (31.4, C(960), 0)], limit=32.1),
    piece('c2b', [(32.16, 'Okay,'), (32.7, 'so'), (32.96, "I'm"), (33.2, 'gonna,'), (33.42, "I'm"), (34.1, 'gonna'), (34.2, 'ask'), (34.42, 'Chris,'), (34.64, 'REMOVE'), (34.92, 'that'), (35.18, 'young'), (35.4, 'MAN.'), (35.9, 'No'), (36.02, 'one'), (36.14, 'likes'), (36.34, 'STEAK'), (36.58, 'here?')], [(0, C(960), 0), (32.7667, C(960), 0), (33.95, HO, 0), (35.8167, C(960), 0), (36.8, JJ, 0)]),
    piece('c2b', [], [(0, (625, 500, 930), 0), (38.15, (625, 500, 890), 1.2)], s0=38.1, s1=39.5)]
T, SEGS = setup('tq', PIECES, mirror=(3,)); SEGS[5]['hold1'] = T(5, 38.7); SEGS[3]['hold1'] = T(3, 31.36); SEGS[2]['hold1'] = T(2, 14.6); SEGS[5]['vend'] = T(5, 38.88); SEGS[1]['vend'] = 8.91; SEGS[4]['vend'] = 29.52   # his "steak" talk is flipped; the screen "You have been removed" stands still at the end
KSRC = SRC = '/dev/shm/k/tq.mkv'; WORDS = D + 'tq.json'; LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 66
TITLE = ['%Bro asked a ^VEGAN class', 'about *BEEF *TAQUITOS {1f62d}{1f64f}']
WM = (S + '/nico/wm.png', 540, 1580, 330); SEED = 53; SPD, PITCH = 1.05, 1.07; SWOOSH = True; GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.1); MUSIC = ('Fairy Spring - The Legend of Zelda The Wind Waker OST.mp3', 0.0, -12.5)
PRE = 'deblock=filter=strong:block=8:alpha=0.12:beta=0.07:gamma=0.06:delta=0.05,hqdn3d=3:2:4:4,'
JUMPS = (1, 2, 4)
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True),
        dict(k='riser', end='flash', t=t(1, 3.36), t0=c(1), rel=-6.0), dict(k='flash', c='red', t=t(1, 3.36), sfx='metal-gear-solid-alert-sound-effect.mp3', rel=-12.0, sdur=0.9),
        dict(k='flash', c='green', t=t(2, 14.12), sfx='correct sfx.mp3', rel=-13.0), dict(k='cflash', t=c(3)),
        dict(k='flash', c='purple', t=t(3, 29.04), sfx='rizz sfx.mp3', rel=-14.0, sdur=1.0), dict(k='ipop', img='speed try not to laugh.jpeg', t=t(3, 31.42), sfx='shock sfx.mp3', rel=-13.0),
        dict(k='cflash', t=c(5)), dict(k='hit', f='windows-error-sound_9PcNR0C.mp3', t=t(5, 38.32), rel=-8.0), dict(k='mup', t=t(5, 38.4), end=99, db=7)]
