# Nico "writing": writing class, "have you written a book?" "no, I play Fortnite" -> "why are you on the Zoom?" "just trying to get into like reading" -> "this isn't a Zoom reading, it's about writing" -> the friend: "if you're not here to write, then get the f out" -> the teacher stares, the other guest laughs
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import setup, from_cuts, piece, HQ   # fn = the 2022 compilation from 22:26. Gallery has full names: only single tiles or JJ + friend are shown
S = '/tmp/claude-0/s/873993270388/scratchpad'
def C(x): return (x, 435, 868)
H1, H2, H3, TR, FR = (1560, 190, 310), (1525, 208, 300), (1550, 208, 300), (964, 372, 568), (980, 535, 300)   # host tile (3 gallery layouts), JJ above his friend, friend tile
PIECES, N = from_cuts('writing', dict(
    hook=[(0, H1, 0), (18.983, TR, 0), (20.233, C(950), 0)],
    why=[(0, C(1000), 0), (23.783, H3, 0), (24.817, C(1020), 0), (25.917, C(1000), 0), (27.767, H3, 0), (29.667, (960, 366, 600), 0), (31.633, H2, 0)],
    out=[(0, FR, 0), (35.667, C(1080), 0), (36.867, FR, 0), (37.717, C(1030), 0), (38.2, TR, 0), (39.667, C(1000), 0)]),
    fix={100: 'SH*T', 81: 'FORTNITE.', 135: 'FCK'}, out=dict(s1=40.45), why=dict(limit=32.55))
PIECES[2][5][-1] = (39.31, 'out.')   # listened
PIECES[2] = (*PIECES[2][:6], 39.72)   # after "out" only our song, not the boom of the recording
PIECES.append(piece('fn', [], [(0, C(1010), 0)], s0=44.03, s1=45.2))
T, SEGS = setup('wr', PIECES); SEGS[0]['hold1'] = T(0, 21.35); SEGS[3]['vend'] = SEGS[3]['s0'] + .03   # next picture = the gallery with full names
KSRC = SRC = '/dev/shm/k/wr.mkv'; WORDS = D + 'wr.json'; LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 66
TITLE = ['%Bro joined a ^WRITING ^CLASS', 'but he plays *FORTNITE {1f62d}{1f64f}']
WM = (S + '/nico/wm.png', 540, 1580, 330); SEED = 36; SPD, PITCH = 1.05, 1.07; SWOOSH = True; GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.12); MUSIC = ('@mistfulplays “sus” EXTENDED version ｜ start from 0.00.mp3', 0.0, -8)   # MEME BGSONGS, start 0.00 (user 2026-12-25: Nico gets a bg song). The source has no music under the voices, the swear words are bleeped in it
PRE = 'deblock=filter=strong:block=8:alpha=0.12:beta=0.07:gamma=0.06:delta=0.05,hqdn3d=3:2:4:4,'
JUMPS = (1, 2, 3)
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True),
        dict(k='flash', c='green', t=t(0, 20.95), sfx='ceeday-huh-sound-effect (1).mp3', rel=-5.0),
        dict(k='ipop', img='an iq too high.jpeg', t=t(1, 27.0), sfx='shock sfx.mp3', rel=-1.0),
        dict(k='riser', end='flash', t=t(2, 39.03), t0=t(2, 37.0)), dict(k='flash', c='red', t=t(2, 39.03), sfx='fahhh sfx.mp3', rel=-3.0, sdur=1.0),
        dict(k='mup', t=t(2, 39.72), end=99, db=8), dict(k='hit', f='vine-boom.mp3', t=t(3, 44.05), rel=-3.0)]
