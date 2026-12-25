# Nico "software meeting": "I used to eat guys like you for lunch" -> how it started: "am I late?", "Yubikeys guy or 2FA guy?" -> "is this family friendly? no swearing" -> "what does that entail?" -> chat: back off -> "how about Murray backs off?" -> "I'm gonna sign off now" "you need to sign off"
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import setup, piece, HQ
S = '/tmp/claude-0/s/873993270388/scratchpad'
def C(x): return (x, 435, 868)   # yu = c23 from 13:26. Burned-in captions at y > 920, names in the gallery: only tiles
JJ = (940, 372, 330); BOB = (1264, 712, 320)
PIECES = [
    piece('yu', [(40.02, 'William,'), (40.38, 'let'), (40.58, 'me'), (40.68, 'tell'), (40.86, 'you,'), (41.06, 'I'), (41.18, 'used'), (41.34, 'to'), (41.46, 'EAT'), (41.54, 'GUYS'), (41.78, 'like'), (41.98, 'you'), (42.12, 'for'), (42.3, 'LUNCH,'), (42.54, 'all'), (42.74, 'right?')], [(0, BOB, 0), (41.1, C(1020), 0), (42.8333, C(980), 0)], limit=43.65),
    piece('yu', [(18.58, 'Everyone,'), (19.06, "I'm"), (19.48, 'JJ,'), (19.74, 'just'), (20.06, 'popping'), (20.3, 'in'), (20.5, 'now.'), (20.84, 'Am'), (20.9, 'I'), (20.98, 'LATE?'), (21.24, 'Are'), (21.32, 'you'), (21.5, 'a'), (21.66, 'YUBIKEYS'), (21.92, 'guy'), (22.16, 'or'), (22.28, 'a'), (22.34, '2FA'), (22.74, 'guy?'), (23.2, 'Oh,'), (23.3, "I'm"), (23.44, 'gonna'), (23.48, 'have'), (23.58, 'to'), (23.66, 'go'), (23.94, 'YUBIKEYS'), (24.18, 'for'), (24.32, 'SURE.')], [(0, (960, 500, 1000), 0), (19.8667, C(1000), 0), (21.1, C(860), 0), (23.0, C(1000), 0)], limit=24.86),
    piece('yu', [(35.68, 'Is'), (35.72, 'this'), (35.86, 'a'), (36.02, 'FAMILY'), (36.26, 'FRIENDLY'), (36.5, 'group?'), (36.86, 'Cause'), (36.96, 'I'), (37.08, "don't"), (37.22, 'want'), (37.4, 'no'), (37.86, 'SWEARING.')], [(0, C(900), 0), (38.4, C(860), 0)], lead=0.08),
    piece('yu', [(46.76, 'Did'), (46.82, 'I'), (46.94, 'hear'), (47.06, 'that'), (47.22, 'correctly?'), (47.52, 'Used'), (47.7, 'to'), (47.86, 'EAT'), (48.02, 'guys'), (48.36, 'like'), (48.56, 'HIM'), (48.72, 'for'), (48.88, 'LUNCH?'), (49.28, 'What'), (49.32, 'does'), (49.48, 'that'), (49.78, 'ENTAIL?'), (50.66, 'BACK'), (50.82, 'OFF.'), (51.42, 'How'), (51.5, 'about'), (51.8, 'MURRAY'), (52.12, 'backs'), (52.5, 'off?'), (53.1, 'So'), (53.2, 'Murray,'), (53.7, "can't"), (53.88, 'HEAR'), (53.98, 'you'), (54.16, 'little'), (54.32, 'guy.'), (54.68, 'You'), (54.78, 'mic'), (54.94, 'up.'), (55.34, "I'm"), (55.46, 'gonna'), (55.56, 'SIGN'), (55.82, 'OFF'), (56.14, 'now.'), (56.46, 'You'), (56.92, 'NEED'), (57.12, 'to'), (57.28, 'sign'), (57.46, 'off.')], [(0, C(860), 0), (49.1, JJ, 0), (49.7, C(900), 0), (51.5667, C(860), 0), (52.9333, JJ, 0), (53.6, C(880), 0), (54.5667, JJ, 0), (55.2, (960, 500, 900), 0), (56.4333, C(860), 0)], limit=57.72)]
T, SEGS = setup('yu', PIECES, mirror=(2,))
SEGS[3]['over'] = [(T(3, 50.3667), T(3, 51.5667), T(1, 21.4), C(860))]   # the chat message shows a full name
KSRC = SRC = '/dev/shm/k/yu.mkv'; WORDS = D + 'yu.json'; LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; SWOOSH = True; SEED = 63; SPD, PITCH = 1.05, 1.07
WM = (S + '/nico/wm.png', 540, 1580, 330)
PRE = 'deblock=filter=strong:block=8:alpha=0.12:beta=0.07:gamma=0.06:delta=0.05,hqdn3d=3:2:4:4,'
TITLE = ['%Bro started *BEEF', 'in a ^SOFTWARE meeting {1f62d}{1f64f}']; TITLE_SIZE = 64
GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.05); MUSIC = ('@mistfulplays “sus” EXTENDED version ｜ start from 0.00.mp3', 0.0, -10)
JUMPS = (2, 3)
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, start=True), dict(k='flash', c='red', t=t(0, 41.48), sfx='metal-gear-solid-alert-sound-effect.mp3', rel=-7.5, sdur=0.9), dict(k='cflash', t=c(1)),
        dict(k='flash', c='green', t=t(1, 23.96), sfx='correct sfx.mp3', rel=-10.0), dict(k='ipop', img='an iq too high.jpeg', t=t(1, 22.0), sfx='shock sfx.mp3', rel=-13.0),
        dict(k='flash', c='purple', t=t(3, 49.8), sfx='bell-miss.mp3', rel=-13.0), dict(k='flash', c='red', t=t(3, 51.82), sfx='slap-sound-effect-funny-memes.mp3', rel=-6.5),
        dict(k='flash', c='red', t=t(3, 56.94), sfx='fahhh sfx.mp3', rel=-7.5, sdur=0.8)]
