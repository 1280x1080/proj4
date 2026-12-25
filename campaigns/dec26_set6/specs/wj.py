# Nico "living W": "I'm JJ, I'm a walking W" "what does that mean?" "you're an L, I'm a W" "like the letter L?" -> next Zoom "what do you do for work?" "I'm just a living W right now, but in the future I just plan to live" -> next Zoom "I recently became a full-time W, I used to do part-time"
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import setup, from_cuts, HQ   # 2022 compilation: wc from 19:04, wa from 36:53, wb from 40:38
S = '/tmp/claude-0/s/873993270388/scratchpad'
def C(x): return (x, 435, 868)
TR, MAN, TEAL = (960, 372, 560), (1540, 215, 300), (430, 215, 300); JB, LB = (1395, 292, 440), (600, 292, 440)
PIECES, N = from_cuts('wjob', dict(
    hook=[(0, TR, 0), (9.867, C(1000), 0), (10.8, MAN, 0), (11.5, C(940), 0), (12.383, TR, 0), (14.517, C(1020), 0), (15.2, TEAL, 0), (16.25, C(945), 0), (17.433, C(1000), 0)],
    job=[(0, C(1030), 0), (15.9, C(1130), 0), (17.033, C(950), 0), (19.35, (990, 215, 300), 0), (20.5, C(1130), 0)],
    full=[(0, JB, 0), (25.55, C(1000), 0), (26.65, JB, 0), (27.7, LB, 0), (28.65, C(1060), 0), (29.8, JB, 0), (31.05, LB, 0), (31.55, JB, 0)]),
    fix={}, hook=dict(limit=18.5))   # the letter L ends at 18.45, the recording jumps to a shared screen (full names) at 18.55: never show it
W0 = PIECES[0][5]; i = [w[1] for w in W0].index('J'); W0[i] = (W0[i][0], 'JJ.'); del W0[i + 1]; i = [w[1] for w in W0].index('Does'); W0[i:i + 1] = [(16.3, 'What'), (16.45, 'does')]
for p in PIECES: p[5][:] = [(a, {'L.': 'L', 'W.': 'W', 'for': 'for'}.get(w, w)) for a, w in p[5]]
T, SEGS = setup('wj', PIECES); SEGS[0]['hold1'] = T(0, 18.55); SEGS[1]['hold1'] = T(1, 21.767); SEGS[1]['hold0'] = T(1, 14.117)   # the recording fades over 3 frames from the gallery with names
KSRC = SRC = '/dev/shm/k/wj.mkv'; WORDS = D + 'wj.json'; LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 66
TITLE = ['%Bro told every ^ZOOM ^CALL', 'his job is being a *W {1f62d}{1f64f}']
WM = (S + '/nico/wm.png', 540, 1580, 330); SEED = 37; SPD, PITCH = 1.05, 1.07; SWOOSH = True; GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.12); MUSIC = ('joyful - chess (slowed).mp3', 2.0, -9)   # MEME BGSONGS, start 0:02 (user 2026-12-25: Nico gets a bg song)
PRE = 'deblock=filter=strong:block=8:alpha=0.12:beta=0.07:gamma=0.06:delta=0.05,hqdn3d=3:2:4:4,'
JUMPS = ()
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True),
        dict(k='flash', c='green', t=t(0, 10.47), sfx='ding sfx.mp3', rel=-5.0),
        dict(k='flash', c='red', t=t(0, 14.95), sfx='fahhh sfx.mp3', rel=-5.0, sdur=1.0),
        dict(k='riser', t=c(1)), dict(k='cflash', t=c(1)), dict(k='hit', f='metal-gear-solid-alert-sound-effect.mp3', t=t(1, 17.64), rel=-6.0, dur=1.0),
        dict(k='cflash', t=c(2)), dict(k='flash', c='green', t=t(2, 28.75), sfx='kaching-sound-fx.mp3', rel=-5.0),
        dict(k='ipop', img='absolute cinema.jpeg', t=t(2, 31.6), sfx='correct sfx.mp3', rel=-6.0)]
