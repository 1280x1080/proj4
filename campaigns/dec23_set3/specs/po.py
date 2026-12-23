# Nico: joins a speech club -> barges in while somebody talks -> "how do I mess up everything?" -> asks for permission to go potty -> really goes
import sys, json, os; D = '/home/user/proj4/campaigns/dec23_set3/specs/'; sys.path.insert(0, D); from flow import setup
HQ = '/tmp/claude-0/s/601448848441/scratchpad/nico/'   # c23 = the 2023 compilation (45:41 to 46:09)
S = '/tmp/claude-0/s/873993270388/scratchpad'
A = [(2756.7, 'Is'), (2756.84, 'it'), (2756.96, 'okay'), (2757.14, 'if'), (2757.26, 'I'), (2757.36, 'go'), (2757.52, 'POTTY?')]
PIECES = [
 ('c23', 2756.67, 2758.60, 1.0, [(2756.67, (840, 435, 868), 0), (2757.833, (1020, 435, 868), 0)], A + [(2758.18, 'Of'), (2758.3, 'COURSE.')]),
 ('c23', 2741.00, 2743.20, 1.0, [(2741.0, (1040, 435, 868), 0)], [(2741.06, "You're"), (2741.3, 'going'), (2741.6, 'to'), (2741.74, 'talk'), (2741.88, 'about'), (2742.1, 'pizza'), (2742.34, 'making,'), (2742.94, 'huh?')]),
 ('c23', 2743.62, 2748.47, 1.0, [(2743.62, (1110, 470, 868), 0), (2745.267, (1080, 435, 868), 0), (2746.667, (330, 355, 330), 0)], [(2743.7, 'HEY'), (2744.02, 'JJ!'), (2744.8, "It's"), (2744.98, 'Frank.'), (2745.42, 'Hey'), (2745.68, 'Frank,'), (2746.04, "I'm"), (2746.22, 'JJ.'), (2746.78, "We're"), (2746.94, 'in'), (2747.04, 'the'), (2747.14, 'middle'), (2747.34, 'of'), (2747.6, 'doing'), (2747.86, 'a'), (2748.06, 'speech.')]),
 ('c23', 2748.47, 2756.10, 1.0, [(2748.47, (1040, 435, 868), 0), (2749.767, (940, 435, 868), 0), (2750.9, (900, 435, 868), 0), (2752.5, (320, 350, 340), 0), (2752.98, (960, 350, 340), 0)], [(2748.52, 'Oh'), (2748.7, 'f*ck,'), (2748.98, 'sorry.'), (2749.8, 'F*cking'), (2750.2, 'sh*t'), (2750.5, 'bro.'), (2750.78, 'How'), (2750.98, 'do'), (2751.12, 'I'), (2751.3, 'f*ck'), (2751.5, 'up'), (2751.7, 'EVERYTHING?'), (2752.36, "It's"), (2752.7, 'okay.'), (2753.0, "I'm"), (2753.24, 'used'), (2753.4, 'to'), (2753.6, 'like'), (2753.8, 'messing'), (2754.1, 'stuff'), (2754.36, 'up.'), (2754.7, 'My'), (2754.82, "life's"), (2755.12, 'pretty'), (2755.3, 'sh*t.')]),
 ('c23', 2756.67, 2766.95, 1.0, [(2756.67, (840, 435, 868), 0), (2757.833, (1020, 435, 868), 0), (2758.6, (1040, 435, 868), 0), (2763.733, (780, 435, 868), 0), (2766.8, (1250, 435, 868), 0)], A + [(2758.18, 'Of'), (2758.3, 'COURSE.'), (2758.68, 'Okay,'), (2759.04, 'what'), (2759.3, 'the'), (2759.44, 'freak,'), (2759.72, "you're"), (2760.0, 'a'), (2760.54, 'GROWN'), (2760.8, 'man,'), (2761.1, 'buddy.'), (2761.5, "You're"), (2761.8, 'pushing'), (2762.08, '30'), (2762.42, 'and'), (2762.56, 'you'), (2762.68, 'just'), (2762.84, 'asked'), (2763.04, 'to'), (2763.2, 'go'), (2763.34, 'potty?'), (2763.84, 'I'), (2763.94, 'just'), (2764.1, 'wanted'), (2764.3, 'to'), (2764.48, 'ask'), (2764.72, 'if'), (2764.86, 'it'), (2764.96, 'was'), (2765.1, 'okay.'), (2765.34, 'I'), (2765.44, "didn't"), (2765.58, 'want'), (2765.68, 'to'), (2765.74, 'be'), (2765.84, 'disrespectful.'), (2766.4, "I'm"), (2766.6, 'sorry.')]),
 ('c23', 2766.95, 2768.75, 1.0, [(2766.95, (1250, 435, 868), 0)], []),
]
T, SEGS = setup('po', PIECES)
KSRC = SRC = '/dev/shm/k/po.mkv'; WORDS = D + 'po.json'; CAP_Y = 1410
LAYOUT = 'win'; WIN = (420, 1500); TITLE_STYLE = 'plain'; TITLE_SIZE = 62
TITLE = ['%Bro asked to go ^POTTY in the', 'middle of a *SPEECH {1f62d}']
WM = (S + '/nico/wm.png', 540, 1580, 330)
SEED = 6; SPD, PITCH = 1.05, 1.07; SWOOSH = True
GRADE = dict(c=1.06, s=1.10, warm=0.0)
MUSIC = None   # the source already has music
def events(et):
    t = lambda i, a: et(T(i, a), i)
    return [
        dict(k='sfx', f='ding sfx.mp3', t=0.0, start=True), dict(k='riser', t=t(1, 2741.0)), dict(k='cflash', t=t(1, 2741.0)),
        dict(k='hit', f='metal-gear-solid-alert-sound-effect.mp3', t=t(2, 2743.66), rel=-7.0),
        dict(k='flash', c='red', t=t(3, 2748.72), sfx='windows-error-sound_9PcNR0C.mp3', rel=-6.0),
        dict(k='hit', f='akward sfx.mp3', t=t(3, 2755.72), rel=-4.0),
        dict(k='flash', c='green', t=t(4, 2758.32), sfx='correct sfx.mp3', rel=-7.0),
        dict(k='hit', f='bell-miss.mp3', t=t(4, 2762.1), rel=-7.0),
        dict(k='flash', c='green', t=t(5, 2767.3), sfx='anime-wow-sound-effect.mp3', rel=-6.0)]
