"""Streamer Half "egg heist": python3 make.py OUTFOLDER -> spec.json + words.json (es = Sydeon's stream 1:57:29)"""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from flow import piece
W = lambda s: [(float(x.split('@')[1]), x.split('@')[0]) for x in s.split()]
f = 'es'
P = [piece(f, W("He's@125.74 SO@126.14 FAST!@126.34 He's@127.18 REALLY@127.7 FAST.@127.94"), [(0, 0)]),
     piece(f, W("I'm@94.06 going@94.22 to@94.32 GRAB@94.52 the@94.8 EGG.@95.14 SCORPION'S@96.06 going@96.38 to@96.52 CHASE@96.56 me@96.74 while@97.0 YOU@97.24 RUN@97.46 with@97.74 it.@97.98"), [(0, 0)], limit=98.8),
     piece(f, W("Okay,@102.26 but@102.66 ISN'T@103.06 that@103.52 what@103.6 I@103.8 JUST@103.98 DID?@104.22 Yeah,@104.56 but@105.4 the@105.56 TIMING@105.76 is@105.94 a@106.06 little@106.16 OFF.@106.24"), [(0, 0)]),
     piece(f, W("I@121.3 can@121.7 GRAB@122.1 it,@122.4 I@123.26 can@123.28 GET@123.4 this@123.52 EGG.@123.72 He's@125.74 SO@126.14 FAST!@126.34 He's@127.18 REALLY@127.7 FAST.@127.94"), [(0, 0)], s1=129.9),
     piece(f, W("I'm@150.32 LITERALLY@150.5 getting@150.8 SPAWN@151.52 CAMPED.@152.06"), [(0, 0)])]
words = []; seen = set()
for p in P:
    w = p[5]
    for i, x in enumerate(w):
        if x[0] in seen: continue
        seen.add(x[0]); words.append([round(x[0], 3), round(min(w[i + 1][0] if i + 1 < len(w) else p[2] - .3, x[0] + .6), 3), x[1]])
S = '/tmp/claude-0/s/873993270388/scratchpad'; o = os.path.abspath(sys.argv[1])
words.sort()
json.dump(words, open(o + '/words.json', 'w'))
json.dump(dict(out='es.mp4', assets=[S + '/res/fonts', S + '/res/sfx', S + '/res/songs', S + '/camp10/emoji', S + '/ipop', '/home/user/proj4/anims/capcut_nightview_sharpen', '/home/user/proj4/anims/capcut_popup_punch', '/home/user/proj4/.claude/skills/clean-cuts/scripts', o],
    split=800, top=dict(file='es.mkv', crop=[0, 768, 419, 310], light=1.25, mirror=[1, 4]), bottom=dict(file='es.mkv', crop=[500, 110, 887, 920], light=1.05),
    segments=[[p[1], p[2], p[6]] for p in P], zooms=[dict(half='bottom', to=129.9, crop=[590, 230, 730, 757], **{'from': 126.0})],
    words='words.json', title=["%Sydeon's *EGG *HEIST", 'had a perfect ^PLAN {1f62d}'], caption_y=1060, seed=65,
    music=dict(file='Let Me Know on Melodica - Meme Sound Effect [l-YqEViY_xE].mp3', start=0, level=-11), opening_sfx='akward sfx.mp3', camera_flash=[1, 3, 4], jumps=[2],
    events=[dict(at=95.14, seg=1, flash='green', sfx='correct sfx.mp3', level=-4), dict(at=104.0, seg=2, flash='purple', sfx='bell-miss.mp3', level=-3), dict(at=105.55, seg=2, popup='an iq too high.jpeg', half='bottom', sfx='pop_7e9Is8L.mp3', level=-3),
        dict(at=123.74, seg=3, sfx='anime-wow-sound-effect.mp3', flash='green', level=-6, length=.9), dict(at=128.55, seg=3, flash='red', sfx='fahhh sfx.mp3', level=0, length=.9), dict(at=151.54, seg=4, flash='red', sfx='vine-boom.mp3', level=-3)]), open(o + '/spec.json', 'w'), indent=1)
for p in P: print(p[1], p[2], p[6], ' '.join(x[1] for x in p[5]))
print(sum(p[2] - p[1] for p in P) / 1.05)
