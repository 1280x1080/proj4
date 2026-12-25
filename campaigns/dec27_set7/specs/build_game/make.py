"""Streamer Half "build": python3 make.py OUTFOLDER -> spec.json + words.json (cut points measured with flow.piece)"""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from flow import piece, WORK
WW = json.load(open(WORK + 'wsrc/pl/words.json')); fix = {146: 'STUCK', 150: 'STAIRS.', 62: "EVERYBODY'S", 63: 'BUILDING.', 65: 'NEVER', 66: 'PLAYED', 67: 'BUILD.', 155: 'BUILD?', 160: 'OUT?', 168: 'BUILDING?', 182: 'SHOT', 184: 'OWN', 196: 'STORM.', 204: 'STORM?', 205: 'Oh,', 208: 'STORM.', 215: 'FUN.', 138: "don't"}
w = lambda a, b: [(WW[i]['s'], fix.get(i, WW[i]['w'])) for i in range(a, b + 1)]
L = lambda i: WW[i]['s']
P = [piece('pl', w(145, 150), [(0, 0)]), piece('pl', w(59, 73), [(0, 0)], limit=46.84), piece('pl', w(137, 141), [(0, 0)], limit=L(142)), piece('pl', w(151, 168), [(0, 0)], limit=92.16), piece('pl', w(180, 189), [(0, 0)], limit=99.6), piece('pl', w(193, 208), [(0, 0)], limit=106.16, s1=106.85), piece('pl', w(212, 215), [(0, 0)], limit=L(216))]
words = []
for p in P:
    W = p[5]
    for i, x in enumerate(W): words.append([round(x[0], 3), round(min(W[i + 1][0] if i + 1 < len(W) else p[2] - .3, x[0] + .6), 3), x[1]])
S = '/tmp/claude-0/s/873993270388/scratchpad'
json.dump(words, open(sys.argv[1] + '/words.json', 'w'))
json.dump(dict(out='bu.mp4', assets=[S + '/res/fonts', S + '/res/sfx', S + '/res/songs', S + '/camp10/emoji', S + '/ipop', '/home/user/proj4/anims/capcut_nightview_sharpen', '/home/user/proj4/anims/capcut_popup_punch', '/home/user/proj4/.claude/skills/clean-cuts/scripts', os.path.abspath(sys.argv[1])],
    split=800, top=dict(file='pl.mkv', crop=[0, 768, 419, 310], light=1.25), bottom=dict(file='pl.mkv', crop=[506, 110, 887, 920], light=1.05),
    segments=[[p[1], p[2], p[6]] for p in P], words='words.json', title=['%Sydeon played ^BUILD once', 'and got *STUCK {1f62d}'], caption_y=1060, seed=48,
    music=dict(file='Fairy Spring - The Legend of Zelda The Wind Waker OST.mp3', start=0, level=-11), opening_sfx='akward sfx.mp3', camera_flash=[1, 3, 5], jumps=[2, 4, 6],
    events=[dict(at=45.27, seg=1, flash='red', sfx='windows-error-sound_9PcNR0C.mp3', level=1), dict(at=83.0, seg=2, sfx='bell-miss.mp3', level=-4), dict(at=88.72, seg=3, popup='patrick star water jug head.jpeg', sfx='pop_7e9Is8L.mp3', level=-2),
        dict(at=97.13, seg=4, sfx='slap-sound-effect-funny-memes.mp3', flash='purple', level=-2), dict(at=103.05, seg=5, sfx='metal-gear-solid-alert-sound-effect.mp3', level=-4), dict(at=106.1, seg=5, flash='red', sfx='fahhh sfx.mp3', level=0, length=0.9), dict(at=L(215), seg=6, flash='green', sfx='anime-wow-sound-effect.mp3', level=-3, length=1.0)]), open(sys.argv[1] + '/spec.json', 'w'), indent=1)
for p in P: print(p[1], p[2], p[6], ' '.join(x[1] for x in p[5]))
print(sum(p[2] - p[1] for p in P) / 1.05)
