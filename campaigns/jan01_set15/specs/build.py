"""Set 15, 2027-01-01: 3 My Mini Pregnant Doll (d1 to d3) + 3 Modo Rips (m4 to m6), XSHOT is paused (user). Black Bars MEME Style.  python3 build.py -> /dev/shm/n15/<name>/s.json
Sources in /dev/shm/dl/k: new creator talks of the campaign folder (daddoesdeals, lizaleigh, mamadollboss, christinahoffman: under 10 MB, they come through the user's Drive connector), *_v = own music of the source taken out,
liza_f = flipped back (the source was mirrored, the box can be read now), card_* = card and price of the app panel moved to the right (ranking list stands on the left). Words checked with two speech models, word ends measured."""
import json, os
OUT = '/dev/shm/n15/'; D = '/dev/shm/dl/'; S = lambda f: D + ('modo/m.mp4' if f == 'modo' else f'k/{f}.mp4')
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
# ------------------------------------------------ DOLL
shock = lambda c, t, level=-1, **k: [dict(clip=c, at=t, flash='red', sfx='shock sfx.mp3', level=level, length=.85, **k)]
V['d1'] = dict(title='Bro is *beefing with a ^DOLL 😭🙏', seed=151, opening_sfx='akward sfx.mp3', camera_flash=[], music=dict(file='kai_loop.wav', start=0, level=-11), clips=[
    clip('daddo', 0.0, 3.02, [(0, 430, 500, 640), (.95, 440, 500, 620), (3.02, 440, 500, 620)], "what@0.05 world@0.23 are@0.39 we@0.55 living@0.63 in@0.87 that@1.03 they're@1.19 now@1.43 doing@1.59 pregnant@1.91 dolls@2.55", [b(.95, 3.02, 'pregnant dolls', T, 'tanja1', 11.0, (560, 800, 1080), (560, 900, 800))]),
    clip('daddo', 3.02, 4.91, [(460, 560, 900), (440, 520, 640)], "I@3.12 mean@3.24 how@3.48 offensive@3.75 is@4.43 that@4.61"),
    clip('daddo', 14.31, 17.72, [(14.31, 640, 560, 1000), (15.4, 760, 560, 900), (16.0, 760, 560, 900), (17.72, 800, 560, 760)], "what@14.39 really@14.63 appalls@14.79 me@15.27 is@15.43 they@15.67 make@15.83 her@15.99 look@16.15 like@16.39 a@16.55 supermodel@16.71 and@17.50", [b(16.5, 17.48, 'supermodel', T, 'dollboss', 51.0, (540, 560, 900), (540, 440, 620))]),
    clip('daddo', 17.72, 19.74, [(680, 560, 860), (700, 540, 700)], "I@17.89 don't@18.05 know@18.29 about@18.45 you@18.69 I@19.01 love@19.09 my@19.25 wife@19.41"),
    clip('daddo', 19.74, 24.55, [(700, 560, 900), (760, 540, 640)], "but@19.80 she@20.05 was@20.29 just@20.45 trying@20.61 to@20.77 be@20.85 comfortable@20.93 kick@21.41 her@21.65 feet@21.73 up@21.89 and@22.05 wear@22.13 sweats@22.37 in@22.77 that@22.93 last@23.09 final@23.33 day@23.57 before@23.89 our@24.05 baby@24.21"),
    clip('daddo', 24.55, 25.6, [(24.55, 760, 560, 800), (24.95, 760, 560, 800), (25.0, 540, 900, 1080), (25.6, 480, 900, 900)], "this@24.60 come@25.05 on@25.25"),
    clip('daddo', 25.64, 27.05, [(460, 560, 900), (460, 540, 760)], "now@25.69 I@25.93 think@26.01 this@26.17 is@26.25 a@26.41 great@26.49 idea@26.65"),
    clip('daddo', 32.62, 38.2, [(32.62, 400, 560, 800), (35.0, 420, 560, 780), (38.2, 440, 520, 560)], "but@32.73 please@32.89 if@33.13 your@33.21 wife@33.29 or@33.53 partner@33.69 doesn't@34.01 look@34.25 like@34.41 this@34.49 or@34.81 if@34.97 you@35.05 think@35.21 you're@35.37 gonna@35.53 look@35.69 like@35.85 this@35.93 when@36.09 you're@36.25 in@36.41 your@36.49 ninth@36.57 month@36.81 you@37.13 got@37.29 another@37.45 thing@37.61 coming@37.85", [b(34.25, 34.8, 'look like this', T, 'dollboss', 22.0, (540, 800, 900), (540, 760, 700)), b(36.3, 37.1, 'ninth month', T, 'coly', 14.4, (540, 1000, 1080))])],
    events=[dict(clip=1, at=3.8, flash='red'), dict(clip=1, at=4.72, sfx='vine-boom.mp3', level=0), *good(2, 17.0, 'rizz sfx.mp3', -3, length=.9), *boom(5, 25.5, 0), *good(6, 26.75, 'correct sfx.mp3', -5, length=.5), dict(clip=7, at=37.9, flash='red', sfx='fahhh sfx.mp3', level=-4)])
V['d2'] = dict(title='Nobody was ready for this *UNBOXING 😭🙏', seed=152, opening_sfx='akward sfx.mp3', camera_flash=[], music=dict(file='melodica_loop.wav', start=0, level=-11), clips=[
    clip('dollboss_v', 0.16, 2.56, [(540, 700, 900), (540, 700, 800)], "I@0.23 was@0.47 not@0.71 expecting@0.95 this@1.51 from@1.75 zuru@1.91", [b(.16, 1.0, '(her face)', WA, 'chris', 5.0, (262, 960, 520), free=True), b(1.0, 1.75, 'expecting this', T, 'tanja2', 0.3, (540, 900, 1000)), b(1.75, 2.56, '(her face)', WA, 'chris', 16.0, (262, 950, 500), (262, 930, 420), free=True)]),
    clip('chris', 2.02, 3.12, [(262, 950, 520), (262, 930, 400)], "oh@2.07 wow@2.55"),
    clip('dollboss_v', 25.86, 28.5, [(540, 800, 1080), (540, 800, 1000)], "the@25.91 unboxing@26.23 experience@27.19", [b(25.86, 27.15, 'unboxing', T, 'dollboss', 8.0, (540, 820, 1080), (540, 820, 1000)), b(27.15, 28.5, 'experience', T, 'coly', 16.3, (560, 1000, 1060), (560, 1000, 900))]),
    clip('dollboss_v', 28.52, 29.82, [(540, 800, 1000), (540, 800, 800)], "it@28.55 is@28.87 something@29.35", [b(28.52, 29.3, 'it is', WA, 'chris', 19.3, (262, 950, 520), (262, 930, 440), free=True), b(29.3, 29.82, 'something', T, 'tanja1', 21.0, (540, 900, 900))]),
    clip('dollboss_v', 30.9, 32.5, [(540, 900, 1000), (540, 900, 800)], "it@30.95 is@31.19 definitely@31.43 something@31.91", [b(30.9, 31.85, 'definitely something', T, 'tanja1', 29.0, (540, 900, 1000), (540, 880, 800)), b(31.85, 32.5, '(her face)', WA, 'chris', 32.0, (262, 950, 480), (262, 930, 400), free=True)]),
    clip('dollboss_v', 11.7, 15.55, [(540, 860, 1080), (540, 860, 900)], "I@11.79 want@11.95 to@12.11 get@12.27 my@12.43 hands@12.59 on@12.91 these@13.07 dolls@13.31 because@14.19 they@14.43 are@14.67 really@14.91 cute@15.15", [b(13.05, 14.15, 'these dolls', T, 'coly2', 60.5, (540, 1000, 1080), (540, 1000, 960)), b(14.15, 15.55, 'really cute', T, 'dollboss', 51.0, (540, 640, 900), (480, 560, 640))]),
    clip('dollboss_v', 15.55, 17.62, [(540, 860, 1080), (540, 860, 900)], "they@15.63 have@15.79 some@16.03 great@16.27 accessories@16.81", [b(16.3, 17.62, 'great accessories', T, 'coly', 48.0, (560, 1000, 1060), (560, 1000, 900))]),
    clip('dollboss_v', 43.71, 46.4, [(540, 800, 1000), (540, 760, 800)], "are@43.83 you@44.07 in@44.31 or@44.87 are@45.11 you@45.35 out@45.59", [b(44.8, 46.4, 'are you out', WA, 'chris', 33.0, (262, 950, 520), (262, 930, 380), free=True)], voice_off=45.87, cut_ok='out is over at 45.86, then she says on')],
    events=[*boom(1, 3.02, 0), *shock(3, 29.75), *shock(4, 32.3, level=-2), *good(5, 15.3, 'ding sfx.mp3', -4), *boom(7, 45.9, 2)])
V['d3'] = dict(title="Sure it's for your ^DAUGHTER 😭🙏", seed=153, opening_sfx='ding sfx.mp3', camera_flash=[], music=dict(file='The Legend of Zelda Ocarina of Time Title Theme 近藤浩治 [Koji Kondo].mp3', start=0, level=-10), clips=[
    clip('liza_f', 0.02, 1.84, [(600, 860, 1000), (760, 780, 780)], "they@0.15 finally@0.63 did@1.19 it@1.43"),
    clip('liza_f', 5.5, 7.07, [(540, 1000, 1080), (540, 1000, 900)], "are@5.58 you@5.82 freaking@5.98 kidding@6.45 me@6.85", [b(5.5, 7.07, 'are you kidding me', WA, 'liza_f', 1.95, (790, 750, 660), (830, 740, 500), free=True, speed=.5)]),
    clip('liza_f', 7.1, 8.68, [(540, 1000, 1080), (540, 1000, 960)], "it's@7.15 called@7.33 my@7.49 mini@7.81 baby@8.13"),
    clip('liza_f', 13.5, 15.06, [(13.5, 790, 770, 760), (14.2, 830, 780, 640), (14.5, 640, 900, 1000), (15.06, 620, 900, 960)], "oh@13.60 my@13.95 gosh@14.35"),
    clip('liza_f', 15.1, 18.08, [(540, 1000, 1080), (540, 1000, 960)], "the@15.20 belly@15.35 literally@15.87 opens@16.67 up@17.07 and@17.47 the@17.71", [b(16.6, 18.08, 'belly opens up', T, 'coly', 16.2, (560, 1000, 1060), (560, 1000, 900))]),
    clip('liza_f', 18.08, 20.72, [(540, 1000, 1080), (540, 1000, 960)], "squishy@18.20 baby@18.95 is@19.70 born@20.10", [b(18.08, 19.6, 'squishy baby', T, 'tanja2', 46.0, (560, 1000, 1000), (560, 1000, 800))]),
    clip('liza_f', 20.92, 21.5, [(760, 860, 700), (760, 840, 600)], "oh@20.97", [b(20.92, 21.5, 'oh', WA, 'liza_f', 30.0, (640, 760, 640), (640, 740, 560), free=True)]),
    clip('liza_f', 21.52, 23.08, [(700, 900, 900), (740, 860, 640)], "I@21.55 would@21.75 have@21.99 freaked@22.30", [b(21.52, 23.08, 'I would have freaked', WA, 'liza_f', 34.4, (800, 760, 700), (840, 740, 480), free=True)]),
    clip('liza_f', 23.46, 24.6, [(700, 900, 1000), (700, 900, 900)], "when@23.48 I@23.67 was@23.75 a@23.91 little@24.07 girl@24.23", [b(23.9, 24.6, 'little girl', T, 'savan', 25.6, (600, 840, 1000), (620, 800, 900))]),
    clip('liza_f', 24.6, 29.1, [(24.6, 640, 860, 980), (27.3, 760, 820, 800), (28.5, 640, 760, 640), (29.1, 640, 740, 500)], "and@24.64 I@24.79 know@24.87 my@25.03 daughter@25.19 is@25.51 gonna@25.67 freak@25.91 when@26.23 I@26.35 give@26.45 this@26.60 to@26.76 her@26.92 for@27.48 christmas@27.62", [b(25.15, 25.9, 'my daughter', T, 'savan', 26.4, (600, 840, 1000), (620, 800, 900))], voice_off=28.62)],
    events=[*good(0, 1.5, 'correct sfx.mp3', -5), *boom(3, 14.95, 0), *shock(5, 20.55), *good(7, 22.6, 'anime-wow-sound-effect.mp3', -6, length=.9), dict(clip=9, at=28.64, flash='red'), *boom(9, 28.64, 1)])
# ------------------------------------------------ MODO
O = lambda x, z=1400, y=720: (x, y, z); N = 'everybody screams on, no quiet moment: cut after the word, checked by ear model'
# card_<name>.mp4 (k/): ffmpeg -ss T -t L -i modo.mp4 (4K) -vf "crop=900:1080:0:495,pad=1080:1080:180:0:0x00001a,fps=30"; T = 18.35 pik, 84.3 gen, 114.85 mew, 58.55 ala, 35.1 hau
card = lambda a, z, w, n, i: dict(b(a, z, w, T, f'card_{n}', i, (540, 540, 1080), (560, 540, 980)), gamma=1.0)
V['m4'] = dict(title='Ranking every card by ~PRICE 😭🔥', seed=154, opening_sfx='ding sfx.mp3', camera_flash=[1, 2, 3, 5, 6], music=dict(file='say_goodbye_loop.wav', start=0, level=-10), gamma=1.2,
    ranking=dict(titles={'1': '^$2,337', '2': '%$1,697', '3': '~$1,299', '4': '*$1,286', '5': '$1,260'}, clips=[6, 5, 4, 3, 3, 2, 1.5, 1]), clips=[
    clip('modo', 1.54, 3.92, [(1.54, 1700, 780, 1300), (2.6, 1400, 800, 1280), (3.2, 1500, 800, 1280), (3.92, 1500, 700, 1200)], 'spin@1.60 spin@2.20 spin@2.82 spin@3.46'),
    clip('modo', 16.6, 18.9, [(1470, 760, 1400), (1450, 760, 1300)], '', [card(17.6, 18.9, 'the card', 'pik', .36)]),
    clip('modo', 82.35, 84.25, [O(1480), O(1475, 1300)], '', [card(83.1, 84.25, 'the card', 'gen', .75)]),
    clip('modo', 113.1, 114.15, [(1250, 900, 1000), (1200, 900, 960)]),
    clip('modo', 115.42, 118.2, [(1290, 740, 1060), (1290, 700, 1000)], 'exactly@115.47 what@116.05 I@116.30 wanted@116.48 I@117.53 want@117.68 it@117.98', [card(115.42, 116.5, 'exactly what I wanted', 'mew', .9)], gamma=1.0, cut_ok=N),
    clip('modo', 56.8, 59.4, [(56.8, 1560, 800, 1300), (57.5, 1560, 800, 1240), (58.3, 1560, 860, 1200)], '', [card(58.1, 59.4, 'the card', 'ala', 1.0)]),
    clip('modo', 53.8, 55.75, [(1500, 760, 1400), (1500, 800, 1200)], 'come@53.85 on@54.10 come@54.55 on@54.73 come@55.23 on@55.45', [b(54.9, 55.75, '(the crowd before the last one)', WA, 'modo', 32.9, (1480, 800, 1300), (1480, 860, 1100), free=True)], cut_ok=N),
    clip('modo', 34.6, 37.95, [(34.6, 1450, 760, 1400), (37.1, 1150, 760, 1300), (37.95, 1120, 760, 1200)], '', [b(34.6, 35.4, '(it lands)', RE, 'modo', 34.0, (1420, 860, 1100), (1420, 900, 900), free=True), card(35.4, 37.0, 'the card', 'hau', 1.1), b(37.0, 37.95, '(he cannot believe it)', WA, 'modo', 37.95, (1480, 760, 1250), (1240, 760, 960), free=True)], voice_off=36.9)],
    events=[dict(clip=1, at=17.05, flash='green', sfx='kaching-sound-fx.mp3', level=-1, riser=1.6), dict(clip=4, at=117.7, flash='green', sfx='correct sfx.mp3', level=-1), dict(clip=7, at=34.66, flash='green', sfx='kaching-sound-fx.mp3', level=1, riser=2.0), dict(clip=7, at=36.95, sfx='vine-boom.mp3', level=3)])
V['m5'] = dict(title='Bro got the *WRONG card and still lost it 😭🙏', seed=155, opening_sfx='akward sfx.mp3', camera_flash=[1, 2, 4], music=dict(file='dexter_loop.wav', start=0, level=-8), gamma=1.1, clips=[
    clip('modo', 103.62, 107.26, [(103.62, 1350, 720, 1400), (104.6, 1250, 700, 1200), (105.6, 1250, 700, 1150), (107.26, 1400, 640, 900)], "spin@103.87 if@104.55 it's@104.72 a@104.90 pikachu@105.05 I'ma@105.95 lose@106.30 my@106.50 mind@106.72", [dict(b(105.0, 105.85, 'pikachu', T, 'card_pik', .7, (700, 480, 760), (740, 440, 560)), gamma=1.0)], cut_ok=N),
    clip('modo', 97.25, 99.58, [O(1350), O(1100, 1300)], 'go@97.28 go@97.72 go@98.12 go@98.56 go@98.97 go@99.36', gamma=1.05, cut_ok=N),
    clip('modo', 110.2, 114.15, [(110.2, 1500, 900, 1080), (113.5, 1300, 900, 960), (114.15, 1200, 880, 900)], gamma=1.25),
    clip('modo', 115.42, 118.2, [(1290, 740, 1060), (1290, 700, 900)], 'exactly@115.47 what@116.05 I@116.30 wanted@116.48 I@117.53 want@117.68 it@117.98', [dict(b(115.42, 116.45, 'exactly what I wanted', IR, 'card_mew', .9, (700, 480, 760), (740, 440, 560)), gamma=1.0)], gamma=1.0, cut_ok=N),
    clip('modo', 149.0, 152.3, [(149.0, 1480, 740, 1100), (150.2, 1400, 760, 1000), (150.25, 1250, 760, 1200), (151.3, 1020, 700, 1200), (152.3, 1000, 680, 820)], "we@149.05 all@149.25 love@149.45 you@149.77 we@150.24 love@150.47 you@150.63 mew@150.90 I@151.47 love@151.61 you@151.77 mew@152.01", gamma=1.05)],
    events=[dict(clip=2, at=113.6, flash='red', riser=2.2), dict(clip=2, at=113.6, sfx='vine-boom.mp3', level=5), dict(clip=2, at=113.66, sfx='fahhh sfx.mp3', level=0), dict(clip=3, at=117.7, flash='green', sfx='correct sfx.mp3', level=0), dict(clip=4, at=152.05, flash='green', sfx='rizz sfx.mp3', level=1)])
V['m6'] = dict(title='Bro was calm for *3 *SECONDS 😭🙏', seed=156, opening_sfx='akward sfx.mp3', camera_flash=[5], music=dict(file='ts_pmo_loop.wav', start=0, level=-8), gamma=1.1, clips=[
    clip('modo', 47.75, 48.98, [(900, 720, 1400), (1100, 720, 1400)], 'spin@48.38 it@48.66', cut_ok=N),
    clip('modo', 49.0, 50.02, [(49.0, 1700, 640, 900), (49.55, 1700, 620, 760), (50.02, 1650, 620, 800)], 'spin@49.64 it@49.84', cut_ok=N),
    clip('modo', 50.02, 52.55, [(50.02, 1650, 800, 1300), (51.0, 1560, 860, 1240), (52.55, 1650, 860, 1200)], "let's@50.18 go@50.36 let's@50.72 see@51.02 there@51.86 we@52.02 go@52.20", [b(51.05, 51.75, '(still calm)', WA, 'modo', 48.95, (1700, 620, 760), (1700, 600, 620), free=True)], cut_ok=N),
    clip('modo', 53.8, 55.75, [(1560, 760, 1400), (1560, 820, 1200)], 'come@53.85 on@54.10 come@54.55 on@54.73 come@55.23 on@55.45', cut_ok=N),
    clip('modo', 55.75, 59.3, [(55.75, 1560, 760, 1300), (57.35, 1560, 800, 1250), (58.4, 1700, 900, 1080), (59.3, 1400, 900, 1080)]),
    clip('modo', 16.95, 19.95, [(16.95, 1345, 860, 1150), (18.1, 1345, 860, 1150), (19.0, 1800, 660, 1200), (19.95, 1760, 760, 1000)], '', [b(18.05, 19.03, '(him again)', WA, 'modo', 84.85, (1700, 760, 1200), (1650, 800, 1000), free=True)]),
    clip('modo', 93.02, 94.54, [(93.02, 1000, 740, 1200), (93.5, 1050, 760, 1100), (94.3, 1300, 760, 1100), (94.54, 1400, 760, 1100)], "let's@93.09 do@93.33 it@93.45 gang@93.68 gang@93.87 gang@94.10 gang@94.32", cut_ok=N),
    clip('modo', 49.0, 50.0, [(1700, 620, 700), (1700, 600, 520)], '', voice_off=49.0)],
    events=[*boom(1, 49.05, 3), dict(clip=4, at=57.37, flash='green', sfx='kaching-sound-fx.mp3', level=0, riser=2.4), dict(clip=5, at=18.08, flash='red'), dict(clip=5, at=18.08, sfx='vine-boom.mp3', level=5), dict(clip=5, at=18.14, sfx='fahhh sfx.mp3', level=0), *boom(7, 49.04, 3)])
LISTEN = {n: f'/dev/shm/dl/voc/{f}' for n, f in dict(daddo='daddo.16.wav', liza_f='liza.16.wav', dollboss_v='dollboss_voc.wav', chris='chris.16.wav', modo='../modo/a.wav').items()}

if __name__ == '__main__':
    import sys
    for n, v in V.items():
        if len(sys.argv) > 1 and n not in sys.argv[1:]: continue
        g = v.pop('gamma', None); os.makedirs(OUT + n, exist_ok=True)
        for c in v['clips']:
            k = 'modo' if 'modo/' in c['file'] else os.path.basename(c['file'])[:-4]
            if k in LISTEN: c['listen'] = LISTEN[k]
            if g: c.setdefault('gamma', g); [x.setdefault('gamma', c['gamma']) for x in c['broll']]
        json.dump(dict(v, out=n + '.mp4', speed=1.05), open(OUT + n + '/s.json', 'w'), ensure_ascii=False)
        print(n, round(sum(round((c['out'] - c['in']) / 1.05 * 30) for c in v['clips']) / 30, 1), 's', end=' | ')
