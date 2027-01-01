"""Set 13, 2027-01-01: 5 XSHOT (x8 to x12, MOVING BLACK BARS), 3 My Mini Pregnant Doll (d7 to d9), 1 Modo Rips (m10), Black Bars MEME Style.  python3 build.py -> /dev/shm/n13/<name>/s.json
Sources in /dev/shm/dl/k = keyed copies of the user's own Drive copies, modo/m.mp4 = the campaign film (2560x1440). Words checked with two speech models. Times = seconds of the source."""
import json, os
OUT = '/dev/shm/n13/'; D = '/dev/shm/dl/'; S = lambda f: D + ('modo/m.mp4' if f == 'modo' else f'k/{f}.mp4')
T, F, SW, IR, WA, RE = 'show the word', 'flashback', 'show what is meant', 'irony', 'who is watching', 'result'
def b(at, to, word, job, f, i, crop, end=None, **k): return dict(at=at, to=to, word=word, job=job, file=S(f), **{'in': i}, crop=list(crop), crop_end=list(end or (crop[0], crop[1], round(crop[2] * .94))), **k)
def clip(f, i, o, keys, words='', br=(), **k):
    W = [(float(x.rsplit('@', 1)[1]), x.rsplit('@', 1)[0]) for x in words.split()]; keys = keys if isinstance(keys, list) else [keys]
    K = [[i, *keys[0]], [o, *keys[-1]]] if all(len(c) == 3 for c in keys) else [list(c) for c in keys]
    return dict(file=S(f), **{'in': i, 'out': o}, crop_keys=K, words=[[t, round(min(W[n + 1][0] if n + 1 < len(W) else 1e9, t + .7, o), 3), w] for n, (t, w) in enumerate(W)], broll=list(br), **k)
def hit(c, t, boom=1, fah=-3, late=0): return [dict(clip=c, at=t, flash='red'), dict(clip=c, at=t + late, sfx='vine-boom.mp3', level=boom), dict(clip=c, at=t + late + .06, sfx='fahhh sfx.mp3', level=fah)]
def good(c, t, sfx='ding sfx.mp3', level=-3, **k): return [dict(clip=c, at=t, flash='green', sfx=sfx, level=level, **k)]
boom = lambda c, t, level=1: [dict(clip=c, at=t, sfx='vine-boom.mp3', level=level)]
X = dict(caption_keep=['XSHOT', '2.0', "don't", "it's", "they're", "I'm", "that's", "you're", "can't", "where's", "what's", "let's", "mine's", "she's", "there's", "I'd", "wasn't", "isn't", "I've"], banned=['gun', 'guns', 'bullet', 'bullets', 'shoot', 'shoots', 'shooting'], must=['XSHOT'], tag='^XSHOT')
V = {}
# ------------------------------------------------ XSHOT
V['x8'] = dict(X, title="Rules don't apply to *grandma 😭🙏", seed=131, opening_sfx='akward sfx.mp3', camera_flash=[4], music=dict(file='Subway Surfers.mp3', start=0, level=-11), clips=[
    clip('hold2', 32.15, 34.42, [(500, 860, 1060), (500, 820, 900)], "yeah@32.20 you@32.45 like@32.61 to@32.69 blast@32.77 a@33.09 lot@33.17 of@33.25 darts@33.41 at@33.73 me@33.81 for@33.97 some@34.05 reason@34.21", [b(33.05, 33.75, 'a lot of darts', T, 'storm', 1.3, (540, 1000, 1080))]),
    clip('hold2', 34.56, 35.08, [(760, 760, 640), (780, 740, 540)], "I@34.60 really@34.69 do@34.85"),
    clip('hold2', 39.24, 42.1, [(540, 1040, 1080), (560, 1000, 960)], "hey@39.28 there's@39.60 some@39.76 darts@39.93 over@40.38 there@40.53 could@40.80 you@40.97 mind@41.13 picking@41.37 those@41.73 up@41.89"),
    clip('hold2', 42.2, 43.1, [(540, 860, 760), (540, 840, 640)], "yeah@42.27 I@42.51 can@42.59 do@42.75 that@42.83"),
    clip('hold2', 44.05, 47.0, [(600, 1280, 920), (600, 1330, 720)], "I'm@44.13 gonna@44.53 get@44.77 her@44.93 back@45.09 since@45.33 she's@45.57 always@45.81 blasting@45.97 me@46.60"),
    clip('hold2', 47.55, 49.3, [(640, 1160, 1060), (700, 1120, 860)]),
    clip('hold2', 50.37, 52.85, [(480, 1000, 1080), (560, 980, 960)], "you@50.37 really@50.69 blasted@50.93 me@51.49 while@51.73 picking@52.05 these@52.37 up@52.61"),
    clip('hold2', 53.02, 54.22, [(520, 860, 940), (520, 860, 880)], "I@53.07 mean@53.17 you@53.33 always@53.49 do@53.70 it@53.80 to@53.93 me@54.03"),
    clip('hold2', 54.24, 54.95, [(700, 930, 620), (700, 920, 520)], "I'm@54.27 your@54.45 grandma@54.61"),
    clip('hold2', 55.38, 56.5, [(520, 880, 920), (520, 880, 880)], "and@55.43 I'm@55.66 your@55.90 grandson@56.06"),
    clip('hold2', 56.56, 57.35, [(520, 880, 880), (520, 880, 840)], "what's@56.62 the@56.78 difference@56.94"),
    clip('hold2', 57.56, 59.1, [(700, 930, 560), (700, 920, 420)], "big@57.63 difference@57.95", [b(58.5, 59.1, '(her face)', WA, 'hold2', 51.9, (700, 920, 400), (700, 915, 370), free=True)], voice_off=58.45)],
    events=[*hit(5, 47.72), dict(clip=8, at=54.62, flash='green'), dict(clip=8, at=54.86, sfx='ding sfx.mp3', level=-8, length=.45), *hit(11, 58.3, 2, -5)])
V['x9'] = dict(X, title='Maybe ^later means *NOW to grandma 😭🙏', seed=132, opening_sfx='akward sfx.mp3', camera_flash=[2], music=dict(file='@mistfulplays “sus” EXTENDED version ｜ start from 0.00.mp3', start=0, level=-11), clips=[
    clip('holdv2', 8.15, 10.45, [(640, 840, 1080), (700, 760, 860)], "I@8.23 am@8.55 really@8.95 going@9.27 to@9.43 have@9.59 fun@9.75 with@9.91 this@10.07"),
    clip('holdv2', 10.52, 11.8, [(560, 860, 1080), (600, 820, 960)], "oh@10.55 I@10.79 know@10.87 you@11.03 will@11.11 grandma@11.43"),
    clip('holdv2', 25.85, 27.5, [(520, 1040, 1080), (600, 1060, 940)], "I@25.89 am@26.29 so@26.45 proud@26.69 of@27.01 you@27.17"),
    clip('holdv2', 30.4, 32.62, [(520, 1080, 1060), (460, 1060, 900)], "now@30.43 I'd@30.69 like@31.01 to@31.13 try@31.29 target@31.72 practice@32.25"),
    clip('holdv2', 32.66, 34.4, [(560, 1020, 1080), (620, 960, 980)], "nah@32.69 maybe@33.13 later@33.40 grandma@33.64 okay@34.12"),
    clip('holdv2', 34.75, 37.3, [(640, 940, 1040), (760, 860, 800)]),
    clip('holdv2', 39.95, 41.15, [(780, 760, 860), (800, 700, 640)], "I@40.03 said@40.27 maybe@40.59 later@40.83"),
    clip('holdv2', 41.3, 41.86, [(420, 1120, 1000), (400, 1120, 960)], "I'm@41.35 sorry@41.53"),
    clip('holdv2', 41.88, 43.45, [(400, 1120, 960), (760, 760, 860)], "I@41.93 just@42.17 had@42.33 to@42.49 try@42.65 that@43.00")],
    events=[*hit(5, 34.98), *boom(6, 41.0, 1), dict(clip=8, at=43.02, flash='green', sfx='ding sfx.mp3', level=-2)])
V['x10'] = dict(X, title='Bro thought he had a *chance 😭🙏', seed=133, opening_sfx='ding sfx.mp3', camera_flash=[5], music=dict(file='joyful - chess (slowed).mp3', start=2.0, level=-11), clips=[
    clip('mm2', 0.0, 3.86, [(0, 540, 880, 1080), (1.3, 560, 860, 1000), (2.0, 420, 900, 760), (3.0, 420, 900, 740), (3.86, 560, 860, 1000)], "hey@0.03 grandma@0.31 are@0.71 you@0.87 excited@0.95 I@1.35 got@1.43 the@1.59 XSHOT@1.69 Insanity@2.15 Manic@2.63 we're@3.11 about@3.27 to@3.40 battle@3.51"),
    clip('mm2', 3.95, 6.35, [(480, 940, 1080), (460, 900, 760)], "well@3.99 you@4.15 know@4.23 that's@4.47 really@4.71 cute@4.87 but@5.17 could@5.31 you@5.47 give@5.55 me@5.63 just@5.79 a@5.95 second@6.03"),
    clip('mm2', 9.34, 10.5, [(520, 760, 1040), (480, 760, 940)], "tell@9.39 me@9.55 when@9.65 you're@9.76 ready@9.90 okay@10.34"),
    clip('mm2', 13.75, 15.75, [(560, 1000, 1080), (480, 1060, 820)], "she's@13.81 going@14.37 down@14.69 this@15.09 time@15.41"),
    clip('mm2', 16.95, 17.95, [(520, 900, 1080), (600, 880, 960)], "come@17.12 on@17.42"),
    clip('mm2', 18.2, 20.0, [(600, 960, 1060), (720, 820, 760)], "grandma@19.20"),
    clip('mm2', 21.33, 22.6, [(640, 880, 860), (660, 840, 660)], "I@21.39 wasn't@21.63 ready@22.11"),
    clip('mm2', 22.93, 24.3, [(480, 1000, 1080), (520, 980, 980)], "that@22.99 is@23.27 not@23.47 my@23.67 fault@23.95"),
    clip('mm2', 24.35, 26.5, [(660, 820, 800), (640, 1000, 960)], "the@24.37 XSHOT@24.60 Insanity@24.98 Rage@25.63 Fire@25.96"),
    clip('mm2', 26.68, 27.35, [(600, 940, 1080), (600, 940, 1020)], "I@26.75 do@27.10"),
    clip('mm2', 27.85, 29.85, [(760, 680, 760), (820, 560, 560)], "I@27.91 got@28.22 the@28.47 small@28.68 one@29.01 the@29.22 Manic@29.41"),
    clip('mm2', 30.24, 31.95, [(480, 1000, 1000), (480, 1000, 900)], "that's@30.29 too@30.53 bad@30.69 isn't@30.93 it@31.14", [b(30.24, 31.95, "that's too bad", WA, 'mm2', 16.3, (640, 820, 860), (720, 760, 660), free=True)], voice_off=31.34)],
    events=[*hit(5, 18.36), *good(7, 23.97, 'ding sfx.mp3', -6, length=.5), *boom(9, 27.12, 2), *hit(11, 31.28, 2, -4)])
V['x11'] = dict(X, title='Never *flex on ^grandma 😭🙏', seed=134, opening_sfx='ding sfx.mp3', camera_flash=[], music=dict(file='kai_loop.wav', start=0, level=-10), clips=[
    clip('g0', 0.2, 1.3, [(520, 900, 1080), (480, 900, 1000)], "hey@0.31 granny@0.68"),
    clip('g0', 4.35, 5.62, [(480, 940, 1060), (480, 900, 860)], "look@4.43 what@4.75 I@4.97 have@5.17"),
    clip('g0', 5.76, 7.2, [(560, 1000, 1080), (560, 1000, 940)], "I@5.83 think@5.99 mine's@6.23 bigger@6.63"),
    clip('g0', 8.14, 9.24, [(480, 900, 1080), (460, 860, 960)]),
    clip('g0', 11.45, 12.72, [(600, 960, 1080), (560, 920, 1000)], "still@11.52 not@11.85 backing@12.05 down@12.41"),
    clip('g0', 12.72, 13.45, [(520, 900, 1000), (600, 900, 900)], "oh@12.76 really@13.05", [b(12.72, 13.45, 'oh really', WA, 'g0', 13.55, (640, 1000, 1000), (660, 940, 860), free=True)]),
    clip('g0', 16.58, 17.52, [(600, 1060, 1080), (620, 1040, 1000)]),
    clip('g0', 17.98, 19.1, [(460, 820, 1000), (420, 760, 720)], "all@18.06 right@18.25 you@18.55 win@18.75", [b(17.98, 18.3, '(his face)', WA, 'g0', 18.3, (400, 820, 960), (400, 820, 940), free=True)]),
    clip('g0', 19.42, 21.05, [(620, 820, 960), (720, 700, 700)], "that's@19.47 more@19.79 like@20.03 it@20.33", [b(20.45, 21.05, '(the winner)', RE, 'g0', 10.1, (640, 900, 1000), (680, 860, 880), free=True)], voice_off=20.48)],
    events=[*boom(2, 6.9, 2), *hit(3, 8.3), *hit(6, 16.75), *good(8, 20.42, 'ding sfx.mp3', 0)])
V['x12'] = dict(X, title='Grandma is the *STRICTEST coach 😭🙏', seed=135, opening_sfx='ding sfx.mp3', camera_flash=[], music=dict(file='The Legend of Zelda Ocarina of Time Title Theme 近藤浩治 [Koji Kondo].mp3', start=0, level=-11), clips=[
    clip('mm1', 5.15, 6.35, [(540, 820, 1080), (500, 760, 1000)], "are@5.19 you@5.40 ready@5.51 to@5.75 battle@5.91", [b(5.15, 5.75, '(the blaster)', SW, 'mm1', .4, (540, 800, 1080), free=True)]),
    clip('mm1', 6.84, 10.15, [(500, 760, 1000), (500, 660, 720)], "we@6.89 better@7.40 have@7.67 some@7.84 target@8.01 practice@8.50 first@8.95 don't@9.29 you@9.53 think@9.75"),
    clip('mm1', 10.25, 12.35, [(540, 980, 1080), (500, 960, 900)]),
    clip('mm1', 12.65, 14.0, [(600, 820, 1040), (660, 700, 760)], "it's@12.73 your@13.10 turn@13.29 Holden@13.61"),
    clip('mm1', 14.35, 15.15, [(480, 620, 1080), (480, 600, 1000)], "I@14.41 got@14.63 this@14.87"),
    clip('mm1', 17.85, 18.75, [(480, 720, 1080), (460, 700, 1000)]),
    clip('mm1', 19.15, 20.22, [(460, 700, 1000), (440, 660, 820)], "try@19.21 again@19.80"),
    clip('mm1', 22.6, 24.0, [(560, 860, 1040), (560, 780, 860)], "would@22.65 you@22.89 like@23.05 to@23.21 try@23.35 another@23.57 one@23.81"),
    clip('mm1', 24.0, 25.3, [(600, 780, 860), (620, 740, 660)], "you@24.03 need@24.19 more@24.41 training@24.59"),
    clip('mm1', 25.66, 26.85, [(420, 640, 1000), (400, 560, 760)], "I'm@25.71 trying@26.01 grandma@26.47"),
    clip('mm1', 27.1, 28.1, [(420, 640, 1000), (420, 640, 920)], "I@27.15 got@27.31 some@27.47 down@27.77"),
    clip('mm1', 33.93, 34.72, [(520, 820, 1000), (500, 760, 860)], "you@33.98 made@34.15 the@34.30 team@34.40"),
    clip('mm1', 34.78, 35.45, [(440, 700, 1000), (440, 680, 920)], "I@34.83 made@34.95 the@35.11 team@35.20"),
    clip('mm1', 36.1, 37.05, [(520, 700, 960), (520, 660, 800)], "what@36.16 team@36.32 is@36.60 that@36.76"),
    clip('mm1', 37.27, 38.85, [(540, 800, 960), (520, 720, 640)], "the@37.32 granny@37.48 team@37.95", voice_off=38.18)],
    events=[*good(2, 10.42, 'correct sfx.mp3', -3), *hit(6, 19.82, 1, -4, late=.15), *hit(8, 24.94, 1, -4), *good(11, 34.42, 'ding sfx.mp3', -3), *good(14, 38.1, 'rizz sfx.mp3', 0)])
# ------------------------------------------------ DOLL
V['d7'] = dict(title='His doll thinks she can *change him 😭🥀', seed=136, opening_sfx='akward sfx.mp3', camera_flash=[], music=dict(file='ts_pmo_loop.wav', start=0, level=-14), clips=[
    clip('tap1886', 13.6, 14.95, [(540, 1000, 1080), (420, 940, 880)], "my@13.63 doll@13.78 chose@14.02 a@14.26 nice@14.45 guy@14.69"),
    clip('tap1886', 16.08, 18.15, [(640, 1040, 1000), (760, 980, 700)], "my@16.13 doll@16.37 thinks@16.61 she@16.85 can@16.93 change@17.08 him@17.35", [b(17.6, 18.15, '(his doll)', IR, 'tap1886', 15.45, (800, 1000, 760), (840, 980, 640), free=True)], voice_off=17.6),
    clip('tap1886', 17.6, 19.05, [(540, 1000, 1080), (420, 960, 860)], "your@17.63 doll's@17.79 literally@18.11 about@18.35 to@18.51 give@18.59 birth@18.75", [b(18.5, 19.05, 'give birth', T, 'coly', 14.5, (540, 1000, 1060))]),
    clip('tap1886', 19.1, 21.6, [(460, 980, 1000), (420, 960, 860)], "my@19.15 doll@19.31 is@19.55 not@19.71 only@19.87 a@20.03 doll@20.19 but@20.67 she's@20.83 a@21.04 doctor@21.25"),
    clip('tap1886', 21.66, 23.8, [(460, 1000, 1000), (420, 1040, 800)], "because@21.71 she@21.97 can@22.27 deliver@22.43 her@22.90 own@23.07 baby@23.37", [b(22.38, 23.5, 'deliver her own baby', T, 'coly', 16.45, (560, 1000, 1060))]),
    clip('tap1886', 24.52, 26.95, [(480, 980, 1060), (440, 960, 880)], "and@24.57 look@24.81 look@25.13 now@25.53 she@25.69 can@25.85 be@26.01 skinny@26.17 again@26.57"),
    clip('tap1886', 27.07, 27.85, [(760, 940, 800), (800, 920, 620)], "skinny@27.13 again@27.50"),
    clip('tap1886', 27.87, 28.28, [(480, 980, 1000), (480, 980, 960)], "yeah@27.95"),
    clip('tap1886', 28.3, 29.25, [(760, 940, 800), (820, 900, 600)], "is@28.35 that@28.51 how@28.67 it@28.83 works@28.91"),
    clip('tap1886', 29.52, 31.75, [(700, 960, 900), (820, 900, 560)], "there's@29.57 no@29.79 there's@30.13 no@30.37 baby@30.53 weight@30.93", voice_off=31.2)],
    events=[*hit(1, 17.58, 1, -4), *good(3, 21.27, 'correct sfx.mp3', -5), *good(5, 26.19, 'ding sfx.mp3', -5), *hit(9, 31.14, 2, -4)])
V['d8'] = dict(title='Girls day was just an *EXCUSE 😭🙏', seed=137, opening_sfx='ding sfx.mp3', camera_flash=[1], music=dict(file='Fairy Spring - The Legend of Zelda The Wind Waker OST.mp3', start=0, level=-11), clips=[
    clip('savan', 5.38, 7.12, [(540, 760, 1080), (540, 700, 960)], "so@5.41 we@5.52 headed@5.65 out@5.97 for@6.07 a@6.21 girls@6.31 day@6.69 out@6.91", [b(5.95, 7.12, 'girls day', SW, 'savan', 8.3, (540, 760, 1080))]),
    clip('savan', 7.2, 9.05, [(540, 560, 1080), (540, 560, 960)], "and@7.25 of@7.41 course@7.57 we@7.81 had@7.97 to@8.05 pop@8.13 into@8.37 Kmart@8.61", [b(7.2, 8.3, '(walking)', SW, 'savan', 6.0, (700, 1260, 1000), (700, 1300, 900), free=True), b(8.3, 9.05, 'into Kmart', T, 'savan', 7.75, (540, 540, 1080), (540, 480, 800))]),
    clip('savan', 9.12, 12.5, [(9.12, 540, 700, 1080), (9.5, 540, 700, 1040), (9.7, 560, 640, 1080), (11.4, 620, 620, 860), (11.9, 540, 900, 1080), (12.5, 540, 860, 900)], "we@9.17 saw@9.33 the@9.55 toy@9.73 sign@10.04 so@10.44 we@10.54 made@10.63 a@10.76 beeline@10.90 straight@11.56 to@11.72 the@11.80 toys@11.96 area@12.36"),
    clip('savan', 12.5, 14.12, [(540, 900, 1080), (540, 820, 940)], "we@12.53 finally@12.81 found@13.05 what@13.30 we@13.46 were@13.62 looking@13.78 for@14.00", [b(13.0, 14.12, 'found', RE, 'savan', 19.6, (540, 1100, 1080), (560, 1060, 900))]),
    clip('savan', 15.66, 17.38, [(540, 640, 1080), (540, 560, 940)], "and@15.71 you@15.95 know@16.11 we@16.35 just@16.51 have@16.67 to@16.83 have@16.97 it@17.13", [b(15.66, 16.3, '(they want it)', SW, 'savan', 17.9, (540, 620, 1080), free=True)]),
    clip('savan', 21.5, 23.62, [(540, 1100, 1080), (600, 1060, 940)], "the@21.55 dolls@21.67 are@21.95 pregnant@22.11 with@22.43 a@22.59 baby@22.67 in@22.99 their@23.07 tummy@23.23", [b(22.08, 23.0, 'pregnant', T, 'coly', 14.4, (540, 1000, 1080)), b(23.0, 23.62, 'in their tummy', T, 'coly', 16.6, (560, 1000, 1060))]),
    clip('savan', 23.66, 25.35, [(540, 820, 1080), (540, 800, 980)], "and@23.71 they@23.87 come@23.95 with@24.11 the@24.19 cutest@24.35 accessories@24.91", [b(24.3, 25.35, 'cutest accessories', T, 'coly', 48.0, (560, 1000, 1060))]),
    clip('savan', 17.42, 19.45, [(540, 600, 1080), (560, 560, 940)], "and@17.47 honestly@17.63 how@18.11 cool@18.27 are@18.59 these@18.75 dolls@18.91", [b(18.7, 19.45, 'these dolls', T, 'savan', 20.1, (540, 1100, 1080))]),
    clip('savan', 19.5, 21.3, [(540, 1100, 1040), (560, 1060, 900)], "definitely@19.55 made@19.87 me@20.19 feel@20.35 like@20.51 a@20.67 kid@20.83 again@21.13", [b(19.5, 21.3, 'like a kid again', RE, 'savan', 22.7, (540, 860, 1080), (480, 760, 860))])],
    events=[dict(clip=3, at=13.07, flash='green', sfx='kaching-sound-fx.mp3', level=1, riser=1.7), *good(4, 16.69, 'correct sfx.mp3', -4), *good(8, 20.85, 'rizz sfx.mp3', 0)])
V['d9'] = dict(title='Dad still has *FLASHBACKS 😭🥀', seed=138, opening_sfx='akward sfx.mp3', camera_flash=[2], music=dict(file='one_piece_mother_sea_even.wav', start=0, level=-10), clips=[
    clip('tap3662', 0.0, 1.86, [(535, 1000, 1060), (600, 900, 930)], "I@0.03 was@0.15 there@0.47 when@0.71 our@0.95 children@1.11 were@1.43 born@1.59"),
    clip('tap3662', 1.95, 3.74, [(688, 790, 760), (714, 762, 700)], "you@1.99 don't@2.15 remember@2.31 but@2.79 I'm@2.87 going@3.11 to@3.21 tell@3.29 you@3.45", [b(2.9, 3.3, '(flashback)', F, 'latina', 23.2, (580, 760, 900))]),
    clip('tap3662', 6.08, 8.5, [(540, 1000, 1080), (480, 980, 940)], "I@6.37 have@6.45 to@6.55 stop@6.63 and@6.93 get@7.07 a@7.25 gift@7.41 bag@7.71 for@7.97 this@8.13"),
    clip('tap3662', 11.85, 13.72, [(740, 940, 1000), (800, 860, 800)], "what@11.90 wait@12.37 no@12.54 no@12.72 no@12.93 no@13.09 no@13.22 no@13.33 what@13.50"),
    clip('tap3662', 16.55, 18.15, [(540, 900, 1080), (560, 900, 960)], "it's@16.59 a@16.75 pregnant@16.83 doll@17.15 she's@17.55 pregnant@17.79"),
    clip('tap3662', 18.78, 20.5, [(420, 900, 1000), (380, 860, 760)], "and@18.83 then@18.99 she@19.17 can@19.33 give@19.47 birth@19.65 to@19.95 a@20.11 baby@20.20", [b(19.45, 20.4, 'give birth', T, 'latina', 24.6, (480, 860, 1080))]),
    clip('tap3662', 33.27, 34.2, [(420, 760, 900), (380, 700, 700)], "she's@33.33 gonna@33.56 love@33.77 it@33.93"),
    clip('tap3662', 34.24, 34.8, [(800, 900, 1000), (800, 880, 860)], "no@34.32"),
    clip('tap3662', 38.8, 41.4, [(38.8, 420, 860, 1000), (39.45, 400, 840, 900), (39.5, 760, 860, 860), (41.4, 800, 800, 640)], "you're@38.85 a@39.02 man@39.10 no@39.60 no@39.85 no@40.10 no@40.35 no@40.60 no@40.85 no@41.10"),
    clip('tap3662', 46.5, 47.75, [(420, 860, 960), (380, 820, 760)], "trust@46.56 me@46.77 it's@47.10 amazing@47.32", [b(47.1, 47.75, 'amazing', IR, 'latina', 43.4, (540, 760, 1000))]),
    clip('tap3662', 3.8, 5.7, [(640, 980, 960), (800, 880, 760)], "it@3.84 was@3.99 not@4.23 for@4.47 children@4.77", [b(5.15, 5.7, '(his face)', WA, 'tap3662', 22.45, (540, 620, 900), (560, 600, 760), free=True)], voice_off=5.14)],
    events=[*boom(1, 3.5, 0), dict(clip=4, at=17.81, flash='red', sfx='fahhh sfx.mp3', level=-4), *good(6, 33.79, 'rizz sfx.mp3', -5, length=.5), *boom(7, 34.62, 1), *good(9, 47.34, 'ding sfx.mp3', -4), *hit(10, 5.1, 2, -4)])
# ------------------------------------------------ MODO
O = lambda x, z=1400, y=720: (x, y, z)
V['m10'] = dict(title='5 people at *EVERY card rip 😭🙏', seed=139, opening_sfx='ding sfx.mp3', camera_flash=[2, 3, 4, 5, 6], music=dict(file='wtf_loop.wav', start=0, level=-8), gamma=1.25,
    ranking=dict(titles={'1': 'popcorn *guy', '2': 'the ^hype man', '3': 'card %lover', '4': 'the *lost guy', '5': 'the ~singer'}, clips=[6, 6, 5, 4, 3, 2, 1]), clips=[
    clip('modo', 28.0, 29.75, [O(1650, 1300, 790), O(1650, 1200, 800)], 'here@28.31 we@28.47 go@28.63 here@29.03 we@29.27 go@29.43'),
    clip('modo', 82.35, 83.75, [O(1480), O(1475, 1300)]),
    clip('modo', 40.35, 42.85, [O(1250, 1380), O(1300, 1150, 680)], 'I@40.38 wanna@40.66 be@41.02 the@41.62 very@42.10 best@42.50', gamma=1.05),
    clip('modo', 135.66, 137.05, [O(1150, 1300), O(1400, 1440)], "I@135.71 don't@135.79 know@135.95 what@136.11 I'm@136.27 doing@136.51 here@136.83", [b(136.72, 137.05, 'here', WA, 'modo', 135.75, O(1160, 1280), free=True)], gamma=1.1),
    clip('modo', 149.0, 151.1, [(149.0, 1480, 740, 1100), (150.2, 1400, 760, 1000), (150.25, 1350, 760, 1200), (151.1, 1117, 700, 1200)], "we@149.05 all@149.25 love@149.45 you@149.77 we@150.24 love@150.47 you@150.63 mew@150.90", gamma=1.05),
    clip('modo', 97.25, 99.55, [O(1450), O(1250)], 'go@97.28 go@97.72 go@98.12 go@98.56 go@98.97 go@99.36', gamma=1.05),
    clip('modo', 118.9, 123.4, [(118.9, 1450, 760, 1360), (120.7, 1450, 740, 1200), (121.0, 1450, 720, 1440), (122.6, 1480, 700, 1200), (123.4, 1400, 680, 1150)], 'I@118.99 love@119.39 this@119.87 game@120.27')],
    events=[dict(clip=1, at=82.95, flash='green', sfx='kaching-sound-fx.mp3', level=-1, riser=1.9), dict(clip=6, at=121.1, flash='red'), dict(clip=6, at=121.1, sfx='vine-boom.mp3', level=5), dict(clip=6, at=121.16, sfx='fahhh sfx.mp3', level=-1)])

if __name__ == '__main__':
    for n, v in V.items():
        g = v.pop('gamma', None); os.makedirs(OUT + n, exist_ok=True)
        for c in v['clips']:
            if g: c.setdefault('gamma', g); [x.setdefault('gamma', c['gamma']) for x in c['broll']]
        json.dump(dict(v, out=n + '.mp4', speed=1.05), open(OUT + n + '/s.json', 'w'), ensure_ascii=False)
        print(n, round(sum(round((c['out'] - c['in']) / 1.05 * 30) for c in v['clips']) / 30, 1), 's', end=' | ')
