"""Streamer Half, QuarterJade set 12: python3 make.py ig|um OUTFOLDER -> spec.json + words.json
ig = "I can hear you ignoring me"  QuarterJade VOD from 45:50 (spec time = VOD - 2750 s). bottom = the lobby, then Sydeon (VOD from 34:00)
um = "vendetta against ThisUmbrella" QuarterJade VOD 1:17:52, 1:20:43, 1:22:14 (3 parts joined). bottom = Sydeon, the game or Masayoshi, whoever talks
who talks was measured: a line arrives first in the recording of the person who says it"""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from flow import piece
n = sys.argv[1]
def t(x):   # words below: seconds in the downloaded part
    if n == 'ig': return round(x, 3)
    return round(x - (55 if x < 100 else 214 if x < 300 else 281), 3)
W = lambda s: [(t(float(x.split('@')[1])), x.split('@')[0]) for x in s.split()]
o = os.path.abspath(sys.argv[2]); os.makedirs(o, exist_ok=True); p_ = lambda s, limit=None, **k: piece(n, W(s), [(0, 0)], limit=limit and t(limit), **{a: (t(b) if a in ('s0', 's1') else b) for a, b in k.items()})
S = '/tmp/claude-0/s/873993270388/scratchpad'; A = '/home/user/proj4/'
if n == 'ig':
    P = [p_("I@19.83 HEARD@19.99 her@20.31 DOWNSTAIRS@20.55 IGNORING@21.27 me@21.91 and@22.15 TALKING@22.39 over@22.71 ME@22.87", limit=23.72),
         p_("then@68.83 SYDNEY@69.07 left@69.79 her@70.19 LEASE@70.51 and@70.91 then@70.99 came@71.23 HERE@71.63 and@72.34 then@72.58 MOVED@72.90 IN@73.14 with@73.30 US@73.46", limit=73.84),
         p_("I@13.35 was@13.51 TALKING@13.75 and@14.07 SYDNEY'S@14.15 not@14.55 RESPONDING@14.71 because@15.03 she's@15.19 not@15.35 LISTENING@15.43 because@15.75 she's@15.91 TALKING@16.15 over@16.55 ME@16.87", limit=17.75),
         p_("I@23.75 was@23.83 THANKING@23.91 someone@24.23 who@24.47 gifted@24.63 me@24.95 SUBS@25.11 okay@25.67 that's@26.23 FAIR@26.55 gift@26.93 her@27.23 MORE@27.39 and@27.64 we'll@27.80 be@28.04 OKAY@28.20", limit=29.9)]
    X = dict(title=["%QuarterJade can HEAR %Sydeon", '*IGNORING her from downstairs {1f62d}'], seed=103, music=dict(file='@mistfulplays \u201csus\u201d EXTENDED version \uff5c start from 0.00.mp3', start=0, level=-11), opening_sfx='akward sfx.mp3', camera_flash=[2], jumps=[3],
        LOW=[(23.7, 26.1)], labels=[(0, '*QuarterJade*', 88, 19.7, 21.8), (1, '*Sydeon lives here too*', 1540, 68.9, 73.8), (3, '*Sydeon*', 1540, 23.7, 25.9)],
        zooms=[('top', 14.7, 17.6, [30, 14, 315, 280])],
        events=[dict(at=73.14, seg=1, flash='green', sfx='ding sfx.mp3', level=-7), dict(at=16.15, seg=2, flash='red', sfx='fahhh sfx.mp3', level=-6, length=.9), dict(at=27.39, seg=3, flash='green', sfx='kaching-sound-fx.mp3', level=-7)])
else:
    P = [p_("if@325.31 YOU@325.47 leave@325.63 the@325.87 HOUSE@325.95 he's@326.27 in@326.43 YOUR@326.59 house@326.75 if@327.55 you@327.71 go@327.79 to@327.95 HIS@328.11 house@328.27 he's@328.67 in@328.91 HIS@329.07 house@329.23", limit=331),
         p_("SOMEBODY@57.59 just@57.99 STOLE@58.16 something@58.40 REALLY@58.63 good@58.80 from@58.95 ME@59.03", limit=59.35),
         p_("it@64.72 was@64.80 THIS@64.95 guy@65.03 this@65.35 UMBRELLA@65.52", limit=67.1),
         p_("I@228.31 would@228.39 arguably@228.55 say@229.19 I'm@229.43 PETTY@229.75 we@230.95 have@231.27 a@231.67 VENDETTA@231.83", limit=232.65),
         p_("I'm@245.31 HIDING@245.47 in@245.70 the@245.78 I'm@246.03 HIDING@246.26 in@246.50 the@246.66 OH@247.70 he's@247.94 IN@248.10 there@248.26", limit=248.57),
         p_("that@319.79 guy@320.03 is@320.27 STREAM@320.51 SNIPING@320.91 he@321.87 WON'T@322.03 let@322.27 you@322.43", limit=323.1),
         p_("bro's@332.48 GLUED@333.11 to@333.54 the@333.67 MINIMAP@333.75", limit=334.78)]
    X = dict(title=['%QuarterJade started a ^VENDETTA', 'but the thief never *LEAVES home {1f480}'], seed=104, music=dict(file='kai_loop.wav', start=0, level=-11), opening_sfx='ding sfx.mp3', camera_flash=[3, 4, 5], jumps=[2, 6],
        LOW=[(57, 60), (230.8, 232.6), (319, 336)], labels=[(0, '*Masayoshi*', 1540, 325.3, 327.4), (0, '*QuarterJade*', 88, 325.3, 327.4), (1, '*Sydeon*', 1540, 57.5, 59.2), (4, '*waiting for his gate to open*', 88, 245.2, 248.6)],
        zooms=[('top', 229.4, 230.7, [30, 14, 315, 280])],
        events=[dict(at=58.16, seg=1, flash='red', sfx='shock sfx.mp3', level=-7), dict(at=229.75, seg=3, flash='purple', sfx='slap-sound-effect-funny-memes.mp3', level=-8), dict(at=247.75, seg=4, popup='speed trying not to scream.jpeg', half='bottom', sfx='metal-gear-solid-alert-sound-effect.mp3', level=-6), dict(at=320.91, seg=5, flash='red', sfx='fahhh sfx.mp3', level=-7, length=.9)])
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
    split=960, caption_y=835, caption_y_low=1118, top=dict(file=n + '.mkv', crop=[0, 0, 384, 342], light=1.0), bottom=dict(file=n + '_b.mkv', crop=[0, 0, 1080, 960], light=1.0 if n == 'ig' else 1.1), segments=[[p[1], p[2], p[6]] for p in P], words='words.json', **X), open(o + '/spec.json', 'w'), indent=1)
for p in P: print(p[1], p[2], p[6], ' '.join(x[1] for x in p[5]))
print('%.1f s' % (sum(p[2] - p[1] for p in P) / 1.05))
