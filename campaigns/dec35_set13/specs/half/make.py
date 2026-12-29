"""Streamer Half, QuarterJade set 13: python3 make.py sl|eg OUTFOLDER -> spec.json + words.json
sl = "breaking into Sydeon's house"  QuarterJade VOD 49:36 to 52:54 (2 parts joined). bottom = the game or Sydeon
eg = "eggs for the broke friend"     QuarterJade VOD 2:19:31 to 2:21:07. bottom = Sydeon, Masayoshi or the game, whoever matters
who talks was measured: a line arrives first in the recording of the person who says it"""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from flow import piece
n = sys.argv[1]
def t(x): return round(x - 20 if n == 'eg' else x if x < 100 else x - 110, 3)   # words below: seconds in the downloaded part
W = lambda s: [(t(float(x.split('@')[1])), x.split('@')[0]) for x in s.split()]
o = os.path.abspath(sys.argv[2]); os.makedirs(o, exist_ok=True); p_ = lambda s, limit=None, **k: piece(n, W(s), [(0, 0)], limit=limit and t(limit), **{a: (t(b) if a in ('s0', 's1') else b) for a, b in k.items()})
S = '/tmp/claude-0/s/873993270388/scratchpad'; A = '/home/user/proj4/'
if n == 'sl':
    P = [p_("can@75.05 you@75.12 go@75.28 STEAL@75.44 from@75.69 SOMEBODY@75.84 ELSE@76.08 I@76.56 CAN'T@76.64 I'm@77.05 STUCK@77.28 in@77.61 HERE@77.77", limit=78.15),
         p_("NONE@0.87 of@1.03 these@1.19 HOUSES@1.35 are@1.91 UNLOCKED@2.15", limit=3.3),
         p_("OH@47.78 you're@48.02 the@48.26 ONLY@48.34 one@48.58 that's@48.74 UNLOCKED@48.98", limit=50.9),
         p_("AWKWARD@55.78 this@56.42 is@56.58 so@56.74 AWKWARD@56.98", limit=58.05),
         p_("can@67.36 I@67.61 like@67.84 DO@68.08 something@68.33 to@68.64 you@68.81 OTHER@69.05 than@69.20 SLAP@69.44 you@69.77 WAIT@70.00 I@70.25 think@70.33 I@70.41 need@70.48 to@70.64 SLAP@70.81 you@71.12 OUTSIDE@71.28", limit=71.9),
         p_("what@193.47 would@193.72 you@194.03 EXPECT@194.28 I@195.56 don't@195.63 KNOW@195.88 MAYBE@196.12 you@196.35 just@196.51 STEAL@196.68 from@197.00 SOMEBODY@197.16 ELSE@197.47", limit=197.85)]
    X = dict(title=["%QuarterJade broke into", "%Sydeon's house and got *STUCK {1f480}"], seed=113, music=dict(file='wtf_loop.wav', start=0, level=-11), opening_sfx='ding sfx.mp3', camera_flash=[2, 3, 4, 5], jumps=[],
        LOW=[(75, 76.5), (67, 72), (195.4, 198)], labels=[(0, '*Sydeon*', 1540, 75.0, 76.2), (0, '*QuarterJade*', 88, 75.0, 77.4), (2, '*Sydeon is at home*', 88, 47.6, 49.4), (4, '*Sydeon*', 1540, 67.3, 69.8)],
        zooms=[('top', 55.6, 57.6, [30, 14, 315, 280])],
        events=[dict(at=48.98, seg=2, flash='green', sfx='money sfx.mp3', length=.6, level=-8), dict(at=55.78, seg=3, sfx='akward sfx.mp3', level=-7), dict(at=69.44, seg=4, flash='purple', sfx='slap-sound-effect-funny-memes.mp3', level=-7), dict(at=196.68, seg=5, flash='red', sfx='fahhh sfx.mp3', level=-7, length=.9)])
else:
    P = [p_("I'm@24.54 BROKE@24.86 as@25.18 HECK@25.34 YEAH@25.66 she@25.82 IS@25.98", limit=26.6),
         p_("wait@29.82 JOHN@29.98 JOHN@30.30 JOHN@30.54 JOHN@30.86 let's@31.25 go@31.50 and@31.66 get@31.73 an@31.89 EGG@32.05 for@32.30 SYDNEY@32.38 come@32.85 on@33.09", limit=33.9),
         p_("I@80.25 don't@80.34 UNDERSTAND@80.58 where@80.81 JOHN@81.06 is@81.38 but@81.53 I@82.73 have@82.81 an@82.89 EGG@82.97 as@83.22 WELL@83.30 I'm@83.53 gonna@83.61 LEAVE@83.78 it@83.94 at@84.02 the@84.09 GATE@84.17 for@84.34 you@84.41 sydney@84.58 okay@84.97", limit=85.3),
         p_("THANK@103.40 you@103.64 WOW@103.88 that's@104.20 so@104.44 KIND@104.60 guys@104.76 thank@105.08 you@105.24 I'm@105.48 BACK@105.64 in@105.80 the@105.96 GAME@106.04 BABY@106.36 I'm@106.84 BACK@107.00 in@107.16 the@107.32 GAME@107.40", limit=107.64),
         p_("you're@110.60 gonna@110.84 get@111.00 a@111.08 LEGENDARY@111.16 that's@111.64 a@111.72 LEGENDARY@111.80 WOW@113.24 thank@113.72 YOU@113.96", limit=114.44)]
    X = dict(title=["%Sydeon was BROKE so", "%QuarterJade stole her an ^EGG {1f62d}"], seed=114, music=dict(file='QKThr [9wCfNFmpL1s] start from 0.75.mp3', start=.75, level=-11), opening_sfx='akward sfx.mp3', camera_flash=[2, 3], jumps=[4],
        LOW=[(24.5, 26.5), (82.6, 85.3), (103, 115)], labels=[(0, '*Sydeon*', 1540, 24.4, 25.6), (0, '*QuarterJade*', 88, 24.4, 26.3), (1, '*Masayoshi (John)*', 1540, 29.7, 32.4), (2, '*the owner of the egg chases you*', 88, 80.2, 82.6)],
        zooms=[],
        events=[dict(at=32.05, seg=1, flash='green', sfx='ding sfx.mp3', level=-7), dict(at=81.06, seg=2, flash='red', sfx='metal-gear-solid-alert-sound-effect.mp3', level=-6), dict(at=106.04, seg=3, flash='green', sfx='kaching-sound-fx.mp3', level=-6), dict(at=111.16, seg=4, popup='legendary golden scar.jpeg', half='top', sfx='pop_7e9Is8L.mp3', level=-5)])
words = []; seen = set()
for p in P:
    w = p[5]
    for i, x in enumerate(w):
        if x[0] in seen: continue
        seen.add(x[0]); words.append([round(x[0], 3), round(min(w[i + 1][0] if i + 1 < len(w) else (p[6] or p[2] - .3), x[0] + .6), 3), x[1]])
words = [w + ['low'] * any(t(a) <= w[0] < t(b) for a, b in X['LOW']) for w in words]; del X['LOW']
X['labels'] = [dict(seg=s, text=x, y=y, **{'from': t(a), 'to': t(b)}) for s, x, y, a, b in X['labels']]; X['zooms'] = [dict(half=h, crop=c, **{'from': t(a), 'to': t(b)}) for h, a, b, c in X['zooms']]
for e in X['events']: e['at'] = t(e['at'])
words.sort(); json.dump(words, open(o + '/words.json', 'w'))
json.dump(dict(out=n + '.mp4', assets=[S + '/res/fonts', S + '/res/sfx', S + '/res/songs', S + '/camp10/emoji', S + '/ipop', A + 'anims/capcut_nightview_sharpen', A + 'anims/capcut_color_bounce', A + 'anims/capcut_popup_punch', A + '.claude/skills/clean-cuts/scripts', '/dev/shm/dl/hq', o],
    split=960, caption_y=835, caption_y_low=1118, top=dict(file=n + '.mkv', crop=[0, 0, 384, 342], light=1.0), bottom=dict(file=n + '_b.mkv', crop=[0, 0, 1080, 960], light=1.05), segments=[[p[1], p[2], p[6]] for p in P], words='words.json', **X), open(o + '/spec.json', 'w'), indent=1)
for p in P: print(p[1], p[2], p[6], ' '.join(x[1] for x in p[5]))
print('%.1f s' % (sum(p[2] - p[1] for p in P) / 1.05))
