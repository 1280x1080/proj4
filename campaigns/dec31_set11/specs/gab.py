# Nico "wrong Zoom": "hey GABBY, welcome to our meeting. we're just hovering over the analysis of the HYPER PROBABILITIES" -> "I think I'm in the WRONG meeting" -> "no no no, you're in the RIGHT space. this is a SAFE place" -> "what do you think about FOREIGN POLICY and the INDUSTRIAL REVOLUTION?" -> she is gone
import sys, os; D = os.path.dirname(os.path.abspath(sys.argv[1] if sys.argv[1].endswith('.py') else sys.argv[2])) + '/'; sys.path.insert(0, D); from flow import piece, setup, HQ
S = '/tmp/claude-0/s/873993270388/scratchpad'; YEL = (251, 255, 0)
# gab = c22 from 11:40. G = Gabby's tile, B = tile with the blue shirt, J = tile with the red microphone. Names bottom left stay outside
G = (700, 295, 440); B = (1450, 300, 440); J = (470, 775, 440)
def N(x, h=940, y=480): return (x, y, h)
PIECES = [
    piece('gab', [(107.34, 'hey'), (107.46, 'GABBY,'), (107.91, 'welcome'), (108.06, 'to our'), (108.22, 'MEETING.'), (108.62, "we're"), (108.79, 'just'), (108.86, 'kind of'), (109.10, 'HOVERING'), (109.41, 'over the'), (109.74, 'ANALYSIS'), (110.09, 'of the'), (110.39, 'HYPER'), (110.78, 'PROBABILITIES.')], [(0, N(870), 0), (108.55, G, 0), (109.5, B, 0)], limit=111.57),
    piece('gab', [(115.84, 'yes, I'), (116.33, "think"), (116.41, "I'm in"), (116.65, 'the'), (116.81, 'WRONG'), (117.05, 'MEETING.'), (117.58, 'SORRY'), (117.64, 'about'), (117.85, 'that.')], [(0, N(900), 0), (115.95, N(1040), 0), (117.367, G, 0)], limit=118.0),
    piece('gab', [(118.01, 'no,'), (118.25, 'NO,'), (118.48, 'no.'), (118.65, 'no,'), (118.83, 'NO,'), (118.97, 'no.'), (119.19, "you're"), (119.37, 'in the'), (119.61, 'RIGHT'), (119.72, 'space.'), (120.01, "you're"), (120.09, 'in the'), (120.34, 'RIGHT'), (120.44, 'space.'), (120.94, 'this is'), (121.47, 'a'), (121.53, 'SAFE'), (121.82, 'place.')], [(0, J, 0), (118.467, (600, 730, 350), 0), (119.95, (650, 352, 340), 0), (120.6, J, 0), (122.167, (600, 540, 1000), 0)], limit=122.6),
    piece('gab', [(129.25, 'what'), (129.37, 'do you'), (130.01, 'THINK'), (130.37, 'about'), (130.90, 'our'), (131.04, 'CURRENT'), (131.33, 'issues'), (131.69, 'on'), (131.93, 'FOREIGN'), (132.26, 'POLICY'), (132.66, 'and the'), (133.07, 'INDUSTRIAL'), (133.62, 'REVOLUTION?')], [(0, J, 0), (130.25, N(900), 0), (132.283, N(900), 0), (134.183, G, 0), (135.767, (590, 300, 440), 0)], limit=134.25, s1=136.85)]
T, SEGS = setup('gab', PIECES)
KSRC = SRC = '/dev/shm/k/gab.mkv'; WORDS = D + 'gab.json'; LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; SWOOSH = True; SEED = 85; SPD, PITCH = 1.05, 1.07
WM = (S + '/nico/wm.png', 540, 1580, 330)
PRE = 'deblock=filter=strong:block=8:alpha=0.12:beta=0.07:gamma=0.06:delta=0.05,hqdn3d=3:2:4:4,'
TITLE = ['Gabby joined the *WRONG *ZOOM', "now there is ^NO ^EXIT {1f480}"]; TITLE_SIZE = 60
GRADE = dict(c=1.0, s=1.0, warm=0.0, g=1.1); MUSIC = ('joyful - chess (slowed).mp3', 2.0, -11.0)
JUMPS = (1, 2, 3); CUT_OK = {}
def events(et):
    t = lambda i, a: et(T(i, a), i); c = lambda i: et(SEGS[i]['s0'], i)
    lab = lambda seg, text, y, a, b, **k: dict(k='track', seg=seg, text=text, at=(540, y), keys=[(a, 0, 0), (b, 0, 0)], **k)
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True), lab(0, '*Gabby*', 95, T(0, 108.60), T(0, 109.48)),
        dict(k='flash', c='red', t=t(1, 116.83), sfx='windows-error-sound_9PcNR0C.mp3', rel=-7.0), dict(k='flash', c='green', t=t(2, 121.55), sfx='ding sfx.mp3', rel=-8.0),
        dict(k='flash', c='purple', t=t(3, 133.64), sfx='bell-miss.mp3', rel=-9.0), dict(k='hit', f='windows-error-sound_9PcNR0C.mp3', t=t(3, 135.80), rel=-4.0), lab(3, '*Gabby left the call*', 95, T(3, 135.80), SEGS[3]['s1'], c=YEL)]
