S = '/tmp/claude-0/s/873993270388/scratchpad'
SRC = KSRC = '/dev/shm/k/tatD.mkv'; WORDS = S + '/camp10/clips/tatD.json'
LAYOUT = 'split'; SPLIT_T = 420; FT = 890; SPLIT_B = 1500; FACE = (120, 445, 350, 152)
TITLE_STYLE = 'box_white'; TITLE_SIZE = 54; TITLE_UP = 60
TITLE = ['^TimTheTatman thought they', 'were *BOTS* until this {1f480}']
CAP_Y = 890; CAP_CANVAS = True
# hook = the random in proximity chat "we weren't bots... I got killed by you three" -> camera flash rewind -> the fight -> knock -> 32 win streak line -> the random speaks -> sorry man, merry christmas, who did we kill that was a bot
WORDFIX = {48.67: None, 68.73: None, 74.83: None}
SEED = 305; SPD, PITCH = 1.05, 1.05; SWOOSH = True
GRADE = dict(c=1.04, s=1.06, warm=0.0)
MUSIC = ('james doakes dexter meme [kIte0CuJZ5E] start from 0.00.mp3', 0.0, -17)
G = (1200, 540, 813); Z = (1100, 540, 700)
SEGS = [
    dict(s0=59.20, s1=63.45, cams=[(0, G, 0)]),
    dict(s0=10.90, s1=18.20, cams=[(0, G, 0)]),
    dict(s0=20.70, s1=24.80, cams=[(0, G, 0)]),
    dict(s0=47.40, s1=52.45, cams=[(0, G, 0)]),
    dict(s0=59.20, s1=63.45, cams=[(0, Z, 0)]),
    dict(s0=68.55, s1=79.20, cams=[(0, G, 0)]),
]
def events(et):
    return [
        dict(k='sfx', f='akward sfx.mp3', t=0.0, db=-10, start=True),
        dict(k='cflash', t=et(10.90, 1)),
        dict(k='cflash', t=et(59.20, 4)),
        dict(k='flash', c='red', t=et(60.53, 4)),
        dict(k='flash', c='green', t=et(72.89, 5)),
    ]
