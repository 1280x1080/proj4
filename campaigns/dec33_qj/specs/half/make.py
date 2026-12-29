"""Streamer Half, QuarterJade set: python3 make.py pl|ch OUTFOLDER -> spec.json + words.json
pl = "the scorpion plan"  QuarterJade VOD from 2:10:16 (spec time = VOD - 7816 s). top = QuarterJade facecam + sound, bottom = Masayoshi (VOD 1:50:46.55), QuarterJade's game while the animal bites
ch = "not chronically online"  QuarterJade VOD from 1:28:03 (spec time = VOD - 5283 s). bottom = Sydeon (VOD 1:15:51.14), later QuarterJade's game ("Carry it with pride!", text box enlarged)
who talks was measured: a line arrives first in the recording of the person who says it"""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from flow import piece
n = sys.argv[1]; D = {'pl': 18.0, 'ch': 5.0}[n]                               # words below: seconds in the downloaded part
W = lambda s: [(round(float(x.split('@')[1]) - D, 3), x.split('@')[0]) for x in s.split()]; t = lambda x: round(x - D, 3)
o = os.path.abspath(sys.argv[2]); os.makedirs(o, exist_ok=True); p_ = lambda s, limit=None, **k: piece(n, W(s), [(0, 0)], limit=limit and t(limit), **{a: (t(b) if a in ('s0', 's1') else b) for a, b in k.items()})
S = '/tmp/claude-0/s/873993270388/scratchpad'; A = '/home/user/proj4/'
if n == 'pl':
    P = [p_("I@72.90 DON'T@73.12 UNDERSTAND.@73.32 use@73.68 your@74.00 WORDS.@74.16", limit=75.2),
         p_("I'm@22.40 gonna@23.04 grab@23.16 one@23.72 of@23.90 the@23.98 EGGS.@24.28 the@24.54 SCORPION's@24.78 gonna@25.30 AGGRO@25.52 to@25.84 ME.@25.96 I'm@26.14 gonna@26.44 run@26.54 the@26.76 OPPOSITE@26.90 direction.@27.26 YOU@27.66 run@27.90 HOME,@28.06 okay?@28.26", limit=28.56),
         p_("okay@49.60 so@49.88 you're@50.26 gonna@50.72 grab@50.86 an@51.04 EGG@51.20 and@51.40 then@51.54 PUT@51.64 it@51.74 DOWN@51.86 or@52.12 WHAT?@52.32 NO,@52.83 I'm@53.10 just@53.28 gonna@53.36 RUN@53.48 with@53.60 it.@53.76", limit=53.88),
         p_("I@65.00 got@65.10 EATEN.@65.22", limit=65.75, s1=66.45),
         p_("I'm@76.60 gonna@76.96 grab@77.10 the@77.54 EGG.@77.84 SCORPION's@78.22 gonna@79.12 CHASE@79.24 me@79.46 while@79.72 YOU@79.96 run@80.18 with@80.44 it.@80.70", limit=81.0),
         p_("okay@84.66 but@85.46 ISN'T@85.66 that@86.12 what@86.18 I@86.38 JUST@86.56 DID?@86.80 YEAH,@87.70 but@88.14 the@88.28 TIMING@88.48 is@88.66 a@88.78 little@88.88 OFF.@89.0", s1=90.2)]
    X = dict(title=['%Masayoshi had the ^PERFECT plan', 'but QuarterJade had *QUESTIONS {1f62d}'], seed=95, music=dict(file='Subway Surfers.mp3', start=0, level=-11), opening_sfx='akward sfx.mp3', camera_flash=[3], jumps=[2, 4, 5],
        LOW=[(22.3, 28.5), (52.8, 54.2), (76.5, 81), (87.6, 89.5)], labels=[(0, '*QuarterJade*', 88, 72.8, 74.5), (1, '*Masayoshi*', 1540, 22.4, 24.6), (1, '*goal: steal an egg*', 88, 22.4, 25.2), (3, '*1st try*', 88, 64.5, 65.5)],
        zooms=[('bottom', 26.1, 28.5, [100, 90, 886, 788]), ('top', 85.5, 87.3, [30, 14, 315, 280])],
        events=[dict(at=25.52, seg=1, flash='red', sfx='metal-gear-solid-alert-sound-effect.mp3', level=-5), dict(at=52.32, seg=2, sfx='ceeday-huh-sound-effect (1).mp3', level=-6), dict(at=65.22, seg=3, flash='red', sfx='fahhh sfx.mp3', level=-5, length=.9),
                dict(at=79.24, seg=4, popup='iq no logo.jpeg', half='top', sfx='pop_7e9Is8L.mp3', level=-5), dict(at=89.0, seg=5, flash='purple', sfx='bell-miss.mp3', level=-6)])
else:
    P = [p_("we@8.48 have@8.64 someone@8.78 in@9.04 here@9.20 called@9.34 I@9.56 HUSS@9.82 HUSS@10.10 HUSS.@10.30 wait@10.70 Jodi,@10.86 do@11.14 you@11.26 KNOW@11.32 that@11.46 one?@11.72 NO.@12.42", limit=13.15, s1=13.5),
         p_("it@17.32 just@17.50 goes@17.76 to@18.66 SHOW@18.98 how@19.28 NOT@19.56 CHRONICALLY@20.10 ONLINE@20.75 you@21.36 ARE.@21.74", limit=22.05),
         p_("no@23.66 I@23.84 WANT@23.98 to@24.12 KNOW.@24.20 I@24.98 want@25.16 to@25.28 be@25.36 INVOLVED.@25.50", limit=26.1),
         p_("I@90.74 do@92.60 REALIZE@92.78 I'm@93.32 like@93.78 oh@93.90 what@94.18 does@94.40 it@94.52 MEAN@94.68 to@94.96 like@95.20 get@95.34 OLDER?@95.58 and@95.92 it@96.10 means@96.22 to@96.44 NOT@96.70 CARE@96.96 ANYMORE@97.30 to@97.66 like@97.94 be@98.12 in@98.38 the@98.52 KNOW.@98.62".replace('I@90.74', 'I@92.42'), limit=99.0),
         p_("I@101.02 know@101.70 I@101.80 don't@101.94 I@102.26 DON'T@102.40 CARE@103.00 anymore.@103.14", limit=104.3),
         p_("CARRY@104.45 it@104.62 with@104.74 PRIDE.@104.90 okay@105.12 I'll@105.38 CARRY@105.58 it@105.76 with@105.88 PRIDE.@106.0", limit=106.38, s1=106.75)]
    X = dict(title=["%QuarterJade found out she's", 'not *CHRONICALLY *ONLINE anymore {1f480}'], seed=96, music=dict(file='Fairy Spring - The Legend of Zelda The Wind Waker OST.mp3', start=0, level=-11), opening_sfx='ding sfx.mp3', hook_flash=False, camera_flash=[3], jumps=[1, 2, 4, 5],
        LOW=[(8.4, 12.2), (17.2, 22)], labels=[(0, '*Sydeon*', 1540, 8.5, 10.6), (0, '*QuarterJade*', 88, 8.5, 10.6), (0, '*a joke name in the game*', 1720, 9.6, 12.0), (3, '*later, to her chat*', 88, 92.5, 94.6)],
        zooms=[('top', 23.7, 25.9, [30, 14, 315, 280]), ('top', 96.4, 99.0, [30, 14, 315, 280])],
        events=[dict(at=12.5, seg=0, popup='patrick star water jug head.jpeg', half='bottom', sfx='windows-error-sound_9PcNR0C.mp3', level=-6), dict(at=20.10, seg=1, flash='purple', sfx='slap-sound-effect-funny-memes.mp3', level=-7), dict(at=25.62, seg=2, sfx='studio-audience-awwww-sound-fx.mp3', level=-7, length=1.0),
                dict(at=104.90, seg=5, flash='green', sfx='ding sfx.mp3', level=-6)])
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
json.dump(dict(out=n + '.mp4', assets=[S + '/res/fonts', S + '/res/sfx', S + '/res/songs', S + '/camp10/emoji', S + '/ipop', A + 'anims/capcut_nightview_sharpen', A + 'anims/capcut_color_bounce', A + 'anims/capcut_popup_punch', A + '.claude/skills/clean-cuts/scripts', '/tmp/claude-0/s/601448848441/scratchpad/dec33/hq', o],
    split=960, caption_y=835, caption_y_low=1118, top=dict(file=n + '.mkv', crop=[0, 0, 384, 342], light=1.0), bottom=dict(file=n + '_b.mkv', crop=[0, 0, 1080, 960], light=1.0 if n == 'ch' else 1.15), segments=[[p[1], p[2], p[6]] for p in P], words='words.json', **X), open(o + '/spec.json', 'w'), indent=1)
for p in P: print(p[1], p[2], p[6], ' '.join(x[1] for x in p[5]))
print('%.1f s' % (sum(p[2] - p[1] for p in P) / 1.05))
