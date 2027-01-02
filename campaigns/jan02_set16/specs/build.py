"""Set 16, 2027-01-02: 3 My Mini Pregnant Doll (d1 to d3) + 3 Modo Rips (m4 to m6), XSHOT paused. Black Bars MEME Style.  python3 build.py -> /dev/shm/n16/<name>/s.json
Sources in /dev/shm/dl/k: creator talks of the campaign folder (ids in the folder listing, under 10 MB through the Drive connector). Words checked with two speech models, word ends measured."""
import json, os
OUT = '/dev/shm/n16/'; D = '/dev/shm/dl/'; S = lambda f: D + ('modo/m.mp4' if f == 'modo' else f'k/{f}.mp4')
T, F, SW, IR, WA, RE = 'show the word', 'flashback', 'show what is meant', 'irony', 'who is watching', 'result'
def b(at, to, word, job, f, i, crop, end=None, **k): return dict(at=at, to=to, word=word, job=job, file=S(f), **{'in': i}, crop=list(crop), crop_end=list(end or (crop[0], crop[1], round(crop[2] * .94))), **k)
def clip(f, i, o, keys, words='', br=(), **k):
    W = [(float(x.rsplit('@', 1)[1]), x.rsplit('@', 1)[0]) for x in words.split()]; keys = keys if isinstance(keys, list) else [keys]
    K = [[i, *keys[0]], [o, *keys[-1]]] if all(len(c) == 3 for c in keys) else [list(c) for c in keys]
    return dict(file=S(f), **{'in': i, 'out': o}, crop_keys=K, words=[[t, round(min(W[n + 1][0] if n + 1 < len(W) else 1e9, t + .7, o), 3), w] for n, (t, w) in enumerate(W)], broll=list(br), **k)
def hit(c, t, boom=1, fah=-3, late=0): return [dict(clip=c, at=t, flash='red'), dict(clip=c, at=t + late, sfx='vine-boom.mp3', level=boom), dict(clip=c, at=t + late + .06, sfx='fahhh sfx.mp3', level=fah)]
def good(c, t, sfx='ding sfx.mp3', level=-3, **k): return [dict(clip=c, at=t, flash='green', sfx=sfx, level=level, **k)]
boom = lambda c, t, level=1: [dict(clip=c, at=t, sfx='vine-boom.mp3', level=level)]
V = {}
shock = lambda c, t, level=-1, **k: [dict(clip=c, at=t, flash='red', sfx='shock sfx.mp3', level=level, length=.85, **k)]
# ------------------------------------------------ DOLL
V['d1'] = dict(title='Nobody can *AGREE on this doll 😭🙏', seed=161, opening_sfx='akward sfx.mp3', camera_flash=[], music=dict(file='ts_pmo_loop.wav', start=0, level=-13), clips=[
    clip('shop4686', .92, 3.93, [(.92, 540, 760, 980), (2.3, 540, 720, 760), (2.35, 540, 760, 980), (3.93, 560, 720, 720)], "are@1.00 we@1.19 horrified@1.43 or@2.39 do@2.63 we@2.87 have@3.11 to@3.35 have@3.51 it@3.67"),
    clip('brenda', 0.0, 1.45, [(540, 900, 900), (540, 900, 800)], "I@0.02 don't@0.09 know@0.23 how@0.39 to@0.55 feel@0.71 about@0.95 this@1.15", [b(0.0, 1.45, '(her face)', WA, 'brenda', 13.3, (690, 800, 820), (690, 760, 640), free=True)], cut_ok='this is over at 1.38, then she goes on'),
    clip('tap8797', 2.2, 4.3, [(540, 985, 1060), (600, 910, 900)], "we@2.25 can't@2.39 even@2.63 agree@2.79 on@3.03 it@3.11 we@3.43 cannot@3.59 agree@3.91"),
    clip('mama', 10.24, 13.92, [(10.24, 600, 640, 1000), (11.6, 600, 620, 900), (11.65, 560, 560, 700), (13.92, 600, 560, 760)], "a@10.29 lot@10.43 of@10.53 people@10.61 find@10.77 this@10.93 kind@11.09 of@11.25 weird@11.33 but@11.65 I@11.73 think@11.81 it's@11.89 so@12.13 fun@12.21 and@12.45 I@12.61 would@12.69 have@12.77 loved@12.85 this@13.09 as@13.25 a@13.41 little@13.49 girl@13.57", cut_ok='girl is over at 13.90'),
    clip('kari', 0.05, 1.74, [(540, 820, 1080), (540, 840, 900)], "okay@0.09 where@0.47 was@0.71 this@0.87 when@1.11 I@1.27 was@1.43 a@1.51 kid@1.59", cut_ok='kid is over at 1.72'),
    clip('shop4686', 3.93, 7.34, [(3.93, 540, 760, 980), (5.3, 540, 720, 800), (5.35, 540, 720, 700), (7.34, 560, 700, 560)], "because@3.99 I@4.23 had@4.47 to@4.71 have@4.95 it@5.11 even@5.43 though@5.59 I@5.83 am@5.99 still@6.31 horrified@6.63"),
    clip('shop4686', 34.7, 36.12, [(570, 760, 960), (570, 740, 860)], "let@34.74 me@34.90 know@35.03 in@35.35 the@35.51 comments@35.59"),
    clip('shop4686', 36.3, 38.6, [(570, 760, 960), (570, 720, 600)], "horrified@36.33 or@36.95 super@37.19 adorable@37.59", voice_off=38.1)],
    events=[*shock(0, 2.2, -3), *good(3, 12.3, 'ding sfx.mp3', -4), *good(5, 5.22, 'kaching-sound-fx.mp3', -4, length=.9), *boom(5, 7.24, 1), dict(clip=7, at=38.06, flash='green', sfx='studio-audience-awwww-sound-fx.mp3', level=0)])
V['d2'] = dict(title='^GRANDMA *speedrun 😭🙏', seed=162, opening_sfx='ding sfx.mp3', camera_flash=[], music=dict(file='melodica_loop.wav', start=0, level=-11), clips=[
    clip('jen2', 0.06, 1.19, [(540, 860, 1000), (540, 860, 900)], "I'm@0.10 predicting@0.23 a@0.63 baby@0.71 boom@0.95", [b(.06, .7, '(her face)', WA, 'jen', 5.9, (800, 800, 760), (810, 790, 660), free=True), b(.7, 1.19, 'baby boom', T, 'jen', .05, (540, 1100, 1080), (540, 1100, 1000))], cut_ok='M of boom is over at 1.19, the next word starts at 1.20'),
    clip('jen2', 14.36, 16.01, [(540, 860, 1000), (540, 860, 900)], "you@14.40 could@14.50 become@14.61 a@14.77 grandma@14.85 in@15.25 your@15.41 own@15.49 living@15.65 room@15.89", [b(14.36, 15.7, 'grandma', T, 'jen', 11.9, (480, 860, 900), (760, 880, 700), free=True)], cut_ok='M of room is over at 16.01, the next word starts at 16.02'),
    clip('jen2', 16.7, 19.54, [(540, 860, 1000), (540, 860, 900)], "with@16.85 a@16.95 quick@17.05 on@17.28 call@17.45 delivery@17.68 complete@18.03 with@18.27 slime@18.43 amniotic@18.83 fluid@19.31", [b(17.05, 18.35, 'delivery', T, 'jen', 20.3, (540, 880, 860), (540, 900, 700)), b(18.35, 19.54, 'slime', T, 'tanja1', 29.0, (540, 900, 1000), (540, 880, 800))]),
    clip('jen2', 19.54, 22.35, [(540, 860, 1000), (540, 860, 900)], "and@19.56 a@19.64 post@19.72 baby@19.92 body@20.19 bounce@20.43 back@20.67 most@20.99 of@21.13 us@21.21 moms@21.35 can@21.65 only@21.77 dream@21.93 of@22.11", [b(19.7, 21.0, 'body bounce back', T, 'jen', 33.3, (540, 840, 900), (540, 860, 760)), b(21.0, 22.35, 'us moms', WA, 'jen', 4.5, (800, 860, 760), (780, 800, 620), free=True)]),
    clip('jen', 18.1, 21.9, [(18.1, 480, 900, 1000), (21.9, 540, 900, 820)], "upon@18.13 arrival@18.45 you'll@18.93 remove@19.17 your@19.49 baby@19.65 simply@20.13 by@20.45 pulling@20.69 her@21.01 dress@21.17 up@21.57"),
    clip('jen', 31.36, 32.82, [(560, 900, 900), (560, 900, 760)], "and@31.39 you@31.79 have@31.95 your@32.19 baby@32.35"),
    clip('jen', 36.84, 39.5, [(540, 860, 1000), (540, 860, 900)], "rinse@36.88 your@37.15 baby@37.23 off@37.55 and@37.79 you're@37.87 ready@38.11 to@38.27 be@38.35 a@38.51 mom@38.59", [b(36.84, 37.75, 'rinse your baby off', T, 'tanja2', 46.0, (560, 1000, 1000), (560, 1000, 800)), b(38.1, 39.5, 'ready to be a mom', T, 'jen', 6.2, (840, 800, 760), (840, 780, 560), free=True)], voice_off=39.0)],
    events=[*good(1, 14.95, 'ding sfx.mp3', -5), *shock(2, 19.5, -3), *boom(3, 22.28, 0), *good(5, 32.62, 'correct sfx.mp3', -5, length=.6), dict(clip=6, at=38.98, flash='green', sfx='anime-wow-sound-effect.mp3', level=-2)])
V['d3'] = dict(title='This is NOT *AI 😭🙏', seed=163, opening_sfx='akward sfx.mp3', camera_flash=[], music=dict(file='one_piece_mother_sea_even.wav', start=0, level=-10), clips=[
    clip('coly2', 0.0, 5.02, [(0, 620, 560, 940), (1.5, 640, 560, 880), (3.0, 560, 800, 1080), (5.02, 640, 900, 900)], "if@0.04 you@0.23 like@0.55 so@0.71 many@0.87 other@1.11 people@1.27 thought@1.91 this@2.15 was@2.31 AI@2.47 I@3.03 am@3.11 here@3.27 to@3.35 tell@3.51 you@3.67 that@3.83 they@3.99 are@4.15 not@4.31 AI@4.55", [b(1.85, 3.0, 'thought this was AI', WA, 'chris', 5.0, (262, 950, 520), (262, 930, 420)), b(3.95, 5.02, 'not AI', T, 'kari', 3.0, (560, 900, 1000), (560, 940, 760))], cut_ok='AI is over at 5.00'),
    clip('coly2', 13.42, 16.16, [(640, 900, 1000), (700, 900, 760)], "the@13.46 mom@13.55 is@13.91 pregnant@14.07 in@14.55 case@14.63 you@14.79 haven't@14.87 seen@15.19 it@15.35 she's@15.59 pregnant@15.75", [b(13.95, 14.55, 'pregnant', T, 'kari', 15.0, (540, 900, 1000), (540, 960, 800)), b(15.5, 16.16, "she's pregnant", T, 'coly', 14.2, (540, 1000, 1080), (540, 1020, 860))], cut_ok='pregnant is over at 16.14'),
    clip('coly2', 21.06, 23.26, [(640, 900, 1000), (700, 900, 760)], "and@21.10 then@21.29 inside@21.53 a@22.09 squishy@22.25 baby@22.81", [b(21.5, 23.26, 'squishy baby inside', T, 'kari', 9.6, (560, 900, 900), (560, 860, 700))], cut_ok='baby is over at 23.24'),
    clip('coly2', 32.04, 33.42, [(560, 900, 1060), (640, 760, 800)], "we@32.08 have@32.29 brittany@32.53", cut_ok='the word before it ends at 32.02'),
    clip('coly2', 33.62, 34.72, [(600, 900, 1060), (720, 760, 800)], "we@33.66 have@33.89 nikki@34.13"),
    clip('coly2', 35.09, 39.82, [(35.09, 560, 900, 1080), (37.0, 640, 760, 900), (39.82, 680, 620, 620)], "and@35.13 then@35.33 of@35.57 course@35.73 my@35.97 favorite@36.13 because@36.61 they@36.77 were@36.93 inspired@37.09 by@37.65 me@37.89 we@38.37 have@38.53 maria@38.77", [b(37.6, 38.35, 'by me', WA, 'chris', 19.3, (262, 950, 520), (262, 930, 420), free=True)]),
    clip('coly2', 39.98, 42.2, [(600, 900, 1060), (700, 760, 760)], "I'm@40.05 just@40.27 kidding@40.45 they@40.93 were@41.09 not@41.33", [b(41.0, 42.2, '(her face)', WA, 'chris', 33.0, (262, 950, 520), (262, 930, 360), free=True)], voice_off=41.72)],
    events=[*boom(0, 4.9, 0), *good(1, 14.3, 'ding sfx.mp3', -6, length=.5), *shock(2, 23.2, -3), *good(5, 39.3, 'rizz sfx.mp3', -3), dict(clip=6, at=41.74, flash='red', sfx='fahhh sfx.mp3', level=-3), *boom(6, 41.7, 1)])
# ------------------------------------------------ MODO
O = lambda x, z=1400, y=720: (x, y, z); N = 'everybody screams on, no quiet moment: cut after the word, checked by ear model'
V['m4'] = dict(title='How to speak *CARD *RIP 😭🙏', seed=164, opening_sfx='ding sfx.mp3', camera_flash=[3], music=dict(file='say_goodbye_loop.wav', start=0, level=-10), gamma=1.15,
    ranking=dict(up=True, titles={'1': '^spin it', '2': '%here we go', '3': '~come on', '4': '*go go go', '5': 'AAAAAAH'}, clips=[.5, 1, 1, 2, 3, 4, 5, 99, 99, 99, 99, 99]), clips=[
    clip('modo', .92, 3.32, [(.92, 1000, 720, 1440), (1.4, 1100, 720, 1440), (1.87, 1800, 850, 1150), (2.35, 1600, 880, 1100), (2.82, 1850, 860, 1150), (3.32, 1500, 800, 1250)], 'spin@0.96 spin@1.60 spin@2.20 spin@2.82', gamma=1.45),
    clip('modo', 48.33, 48.98, [(1000, 700, 1400), (1050, 680, 1300)], 'spin@48.38 it@48.66', cut_ok=N),
    clip('modo', 49.56, 50.03, [(900, 640, 1100), (880, 620, 1000)], 'spin@49.64 it@49.84', cut_ok=N),
    clip('modo', 28.05, 29.75, [O(1650, 1300, 790), O(1650, 1200, 800)], 'here@28.31 we@28.47 go@28.63 here@29.03 we@29.27 go@29.43', gamma=1.3, cut_ok=N),
    clip('modo', 12.9, 14.36, [(1460, 760, 1400), (1460, 800, 1250)], 'come@12.95 on@13.25 come@13.78 on@14.05', cut_ok=N),
    clip('modo', 97.25, 99.58, [O(1010), O(670, 1300)], 'go@97.28 go@97.72 go@98.12 go@98.56 go@98.97 go@99.36', gamma=1.05, cut_ok=N),
    clip('modo', 34.6, 36.92, [(1450, 760, 1400), (1450, 760, 1200)], '', [b(34.6, 35.5, 'scream', T, 'modo', 84.85, (1560, 760, 1300), (1520, 800, 1150), free=True), b(35.5, 36.92, 'scream', T, 'modo', 87.95, (1230, 700, 1200), (1230, 640, 1000), free=True, speed=.65)], gamma=1.1),
    clip('modo', 49.56, 50.03, [(1640, 640, 900), (1640, 620, 800)], 'spin@49.64 it@49.84', cut_ok=N),
    clip('modo', 79.13, 80.03, [(1560, 740, 1400), (1500, 740, 1300)], 'here@79.21 we@79.43 go@79.67', cut_ok=N),
    clip('modo', 53.8, 54.5, [(1560, 760, 1400), (1560, 800, 1200)], 'come@53.85 on@54.10', cut_ok=N),
    clip('modo', 98.5, 99.3, [(700, 720, 1200), (660, 720, 1100)], 'go@98.56 go@98.97', gamma=1.05, cut_ok=N),
    clip('modo', 82.55, 84.25, [O(1480), O(1475, 1250)])],
    events=[*[dict(clip=c, at=t, sfx='pop-mouth-pop-bottle.mp3', level=-2) for c, t in ((3, 28.07), (4, 12.92), (5, 97.27))], dict(clip=1, at=48.72, flash='green', sfx='ding sfx.mp3', level=-5), dict(clip=6, at=34.66, flash='red'), dict(clip=6, at=34.64, sfx='vine-boom.mp3', level=4), dict(clip=11, at=82.97, flash='green', sfx='kaching-sound-fx.mp3', level=0, riser=2.4)])
V['m5'] = dict(title='Bro loses it at *EVERY card 😭🙏', seed=165, opening_sfx='akward sfx.mp3', camera_flash=[4, 5, 6], music=dict(file='dexter_loop.wav', start=0, level=-8), gamma=1.1, clips=[
    clip('modo', 4.98, 6.92, [(4.98, 1560, 620, 1240), (5.7, 1800, 560, 1000), (6.1, 1680, 500, 900), (6.92, 1680, 480, 800)], "oh@5.22 I'm@5.57 gonna@5.70 spin@6.00", cut_ok=N),
    clip('modo', 11.42, 14.36, [(1500, 720, 1440), (1440, 760, 1200)], 'spin@11.48 it@11.75 come@12.95 on@13.25 come@13.78 on@14.05', listen='/dev/shm/dl/modo/a.wav', cut_ok=N),
    clip('modo', 16.6, 18.2, [(1470, 760, 1400), (1480, 800, 1240)]),
    clip('modo', 19.03, 19.98, [(1800, 660, 1200), (1760, 740, 860)]),
    clip('modo', 34.6, 36.92, [(1450, 760, 1400), (1450, 760, 1200)], '', [b(34.6, 35.5, '(it lands)', RE, 'modo', 33.95, (1480, 820, 1200), (1480, 880, 960), free=True), b(35.5, 35.95, '(his face)', WA, 'modo', 37.05, (1240, 600, 960), (1290, 660, 960), free=True), b(35.95, 36.92, '(his face)', WA, 'modo', 37.92, (1480, 680, 1100), (1480, 680, 860), free=True)]),
    clip('modo', 82.5, 84.25, [O(1480), O(1475, 1300)], '', [b(83.35, 84.25, '(his face)', WA, 'modo', 86.85, (1460, 760, 1200), (1500, 680, 860), free=True)]),
    clip('modo', 113.1, 114.15, [(1300, 900, 1080), (1280, 900, 1000)], gamma=1.2),
    clip('modo', 115.42, 118.2, [(1290, 740, 1060), (1290, 700, 900)], "exactly@115.47 what@116.05 I@116.30 wanted@116.48 I@117.53 want@117.68 it@117.98", gamma=1.0, cut_ok=N),
    clip('modo', 105.88, 107.27, [(105.88, 1170, 700, 1150), (106.7, 1225, 690, 960), (106.86, 1300, 560, 1000), (107.06, 1270, 510, 1000), (107.27, 1270, 500, 1000)], "I'ma@105.95 lose@106.30 my@106.50 mind@106.72", cut_ok=N)],
    events=[dict(clip=2, at=17.05, flash='green', sfx='kaching-sound-fx.mp3', level=0, riser=2.2), *boom(3, 19.06, 4), dict(clip=4, at=35.53, flash='red'), dict(clip=4, at=35.53, sfx='vine-boom.mp3', level=5), *boom(5, 83.38, 5), dict(clip=7, at=117.68, flash='green', sfx='correct sfx.mp3', level=-5), dict(clip=8, at=107.05, flash='red'), dict(clip=8, at=107.03, sfx='vine-boom.mp3', level=5), dict(clip=8, at=107.07, sfx='fahhh sfx.mp3', level=0)])
V['m6'] = dict(title='Unc had *NO idea what this is 😭🙏', seed=166, opening_sfx='akward sfx.mp3', camera_flash=[4, 8], music=dict(file='The Legend of Zelda Ocarina of Time Title Theme 近藤浩治 [Koji Kondo].mp3', start=0, level=-8), gamma=1.1, clips=[
    clip('modo', 135.57, 137.05, [(135.57, 1120, 720, 1240), (135.95, 990, 660, 1240), (136.22, 720, 690, 1380), (136.44, 720, 690, 1380), (136.47, 1900, 640, 1060), (136.9, 1850, 660, 1060), (137.05, 1300, 700, 1200)], "and@135.60 I@135.73 don't@135.81 know@135.97 what@136.13 I'm@136.29 doing@136.53 here@136.85", cut_ok=N),
    clip('modo', 152.66, 154.8, [(152.66, 1380, 800, 1200), (153.6, 1400, 720, 1200), (154.1, 1290, 660, 1000), (154.8, 1300, 660, 860)], "I'm@152.72 the@152.96 black@153.18 ash@153.68 ketchum@154.08", cut_ok=N),
    clip('modo', 121.0, 123.0, [(1400, 720, 1440), (1420, 700, 1200)], '', [b(122.35, 123.0, '(unc looks at it)', WA, 'modo', 135.1, (1400, 640, 900), (1420, 620, 760), free=True, speed=.6)]),
    clip('modo', 93.02, 94.54, [(93.02, 1000, 740, 1200), (93.5, 1050, 760, 1100), (94.3, 1300, 760, 1100), (94.54, 1400, 760, 1100)], "let's@93.09 do@93.33 it@93.45 gang@93.68 gang@93.87 gang@94.10 gang@94.32", cut_ok=N),
    clip('modo', 56.7, 58.6, [(56.7, 1560, 800, 1300), (57.4, 1560, 800, 1240), (58.6, 1700, 880, 1080)]),
    clip('modo', 132.42, 133.95, [(1300, 720, 1300), (1420, 700, 1100)], "gotta@132.56 catch@132.88 em@133.14 all@133.40", cut_ok=N),
    clip('modo', 149.0, 151.34, [(149.0, 1480, 740, 1100), (150.2, 1400, 760, 1000), (150.25, 1250, 760, 1200), (151.34, 1030, 700, 1000)], "we@149.05 all@149.25 love@149.45 you@149.77 we@150.24 love@150.47 you@150.63 mew@150.90", cut_ok=N),
    clip('modo', 130.2, 131.88, [(1750, 720, 1440), (1700, 700, 900)]),
    clip('modo', 134.05, 136.1, [(134.05, 1150, 700, 1300), (134.3, 1300, 700, 1300), (134.55, 1650, 720, 1200), (135.28, 1400, 640, 1000), (135.6, 1200, 700, 1000), (136.1, 950, 640, 900)], 'I@134.33 love@134.57 the@134.84 USA@135.01', voice_off=135.57, cut_ok=N)],
    events=[*boom(0, 137.0, 3), dict(clip=2, at=121.1, flash='red'), dict(clip=2, at=121.1, sfx='vine-boom.mp3', level=5), dict(clip=2, at=121.16, sfx='fahhh sfx.mp3', level=0), dict(clip=4, at=57.37, flash='green', sfx='kaching-sound-fx.mp3', level=0, riser=2.0), dict(clip=8, at=135.56, flash='green', sfx='rizz sfx.mp3', level=-2)])
LISTEN = {n: f'/dev/shm/dl/voc/{n}.16.wav' for n in ('shop4686', 'brenda', 'tap8797', 'mama', 'kari', 'jen', 'jen2', 'coly2')}; LISTEN['modo'] = '/dev/shm/dl/modo/a.wav'

if __name__ == '__main__':
    import sys
    for n, v in V.items():
        if len(sys.argv) > 1 and n not in sys.argv[1:]: continue
        g = v.pop('gamma', None); os.makedirs(OUT + n, exist_ok=True)
        for c in v['clips']:
            k = 'modo' if 'modo/' in c['file'] else os.path.basename(c['file'])[:-4]
            if k in LISTEN: c.setdefault('listen', LISTEN[k])
            if g: c.setdefault('gamma', g); [x.setdefault('gamma', c['gamma']) for x in c['broll']]
        json.dump(dict(v, out=n + '.mp4', speed=1.05), open(OUT + n + '/s.json', 'w'), ensure_ascii=False)
        print(n, round(sum(round((c['out'] - c['in']) / 1.05 * 30) for c in v['clips']) / 30, 1), 's', end=' | ')
