"""Set 14, 2027-01-01 = set 13 after the user's comments, 3 per campaign: XSHOT (x1 to x3, MOVING BLACK BARS), My Mini Pregnant Doll (d4 to d6), Modo Rips (m7 to m9), Black Bars MEME Style.  python3 build.py -> /dev/shm/n14/<name>/s.json
Sources in /dev/shm/dl/k = keyed copies of the user's own Drive copies, modo/m.mp4 = the campaign film (2560x1440). Words checked with two speech models. Times = seconds of the source.
Ends of clips: measured, the last word is over before the cut (black_bars_meme.py cuts). Two clips with the same border run on without a hole.
listen = clean voice track (handoff/tools/sepv.py), only for measuring. savan_v = savan with its own music taken out (voice track only)."""
import json, os
OUT = '/dev/shm/n14/'; D = '/dev/shm/dl/'; S = lambda f: D + ('modo/m.mp4' if f == 'modo' else f'k/{f}.mp4')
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
V['x1'] = dict(X, title='Did Grandma *deserve that? 😭🙏', seed=131, opening_sfx='akward sfx.mp3', camera_flash=[2], music=dict(file='dexter_loop.wav', start=0, level=-11), clips=[
    clip('hold2', 39.24, 42.27, [(540, 1040, 1080), (560, 1000, 960)], "hey@39.28 there's@39.60 some@39.76 darts@39.93 over@40.38 there@40.53 could@40.80 you@40.97 mind@41.13 picking@41.37 those@41.73 up@41.89"),
    clip('hold2', 42.27, 43.2, [(540, 860, 760), (540, 840, 640)], "yeah@42.30 I@42.51 can@42.59 do@42.75 that@42.83"),
    clip('hold2', 44.05, 46.95, [(600, 1280, 920), (600, 1330, 720)], "I'm@44.13 gonna@44.53 get@44.77 her@44.93 back@45.09 since@45.33 she's@45.57 always@45.81 blasting@45.97 me@46.60", [b(45.33, 46.95, "she's always blasting me", T, 'g4', 26.9, (560, 1000, 1080), (620, 980, 980))]),
    clip('hold2', 47.55, 49.3, [(640, 1160, 1060), (700, 1120, 860)]),
    clip('hold2', 50.02, 53.02, [(480, 1000, 1080), (560, 980, 960)], cut_ok='blaster noise before the first word', words="you@50.24 really@50.69 blasted@50.93 me@51.49 while@51.73 picking@52.05 these@52.37 up@52.61"),
    clip('hold2', 53.02, 54.34, [(520, 860, 940), (520, 860, 880)], "I@53.07 mean@53.17 you@53.33 always@53.49 do@53.70 it@53.80 to@53.93 me@54.03", [b(53.33, 54.34, 'you always do it to me', T, 'g3', 16.1, (560, 1060, 1080), (600, 1040, 980))]),
    clip('hold2', 54.34, 55.22, [(700, 930, 620), (700, 920, 520)], "I'm@54.36 your@54.45 grandma@54.61"),
    clip('hold2', 55.36, 56.6, [(520, 880, 920), (520, 880, 880)], "and@55.43 I'm@55.66 your@55.90 grandson@56.06"),
    clip('hold2', 56.6, 57.55, [(520, 880, 880), (520, 880, 840)], "what's@56.62 the@56.78 difference@56.94"),
    clip('hold2', 57.55, 59.35, [(700, 930, 560), (700, 920, 420)], "big@57.63 difference@57.95", [b(58.62, 59.35, '(her face)', WA, 'hold2', 51.9, (700, 920, 400), (700, 915, 370), free=True)], voice_off=58.6)],
    events=[*hit(3, 47.72), dict(clip=6, at=54.62, flash='green'), dict(clip=6, at=55.02, sfx='ding sfx.mp3', level=-6, length=.45), *hit(9, 58.58, 2, -5)])
V['x2'] = dict(X, title='^Grandma needs to *chill 😭🙏', seed=132, opening_sfx='akward sfx.mp3', camera_flash=[2], music=dict(file='melodica_loop.wav', start=0, level=-10), clips=[
    clip('holdv2', 8.15, 10.48, [(640, 840, 1080), (700, 760, 860)], "I@8.23 am@8.55 really@8.95 going@9.27 to@9.43 have@9.59 fun@9.75 with@9.91 this@10.07"),
    clip('holdv2', 10.48, 12.02, [(560, 860, 1080), (600, 820, 960)], "oh@10.55 I@10.79 know@10.87 you@11.03 will@11.11 grandma@11.43"),
    clip('holdv2', 25.74, 27.56, [(520, 1040, 1080), (600, 1060, 940)], "I@25.80 am@26.29 so@26.45 proud@26.69 of@27.01 you@27.17"),
    clip('holdv2', 30.4, 32.62, [(520, 1080, 1060), (460, 1060, 900)], "now@30.43 I'd@30.69 like@31.01 to@31.13 try@31.29 target@31.72 practice@32.25"),
    clip('holdv2', 32.62, 34.42, [(560, 1020, 1080), (620, 960, 980)], "nah@32.69 maybe@33.13 later@33.40 grandma@33.64 okay@34.12"),
    clip('holdv2', 34.75, 37.3, [(640, 940, 1040), (760, 860, 800)]),
    clip('holdv2', 39.9, 41.27, [(780, 760, 860), (800, 700, 640)], "I@40.03 said@40.27 maybe@40.59 later@40.83"),
    clip('holdv2', 41.27, 41.91, [(420, 1120, 1000), (400, 1120, 960)], "I'm@41.35 sorry@41.53"),
    clip('holdv2', 41.91, 43.5, [(400, 1120, 960), (760, 760, 860)], "I@41.93 just@42.17 had@42.33 to@42.49 try@42.65 that@43.00")],
    events=[*hit(5, 34.98), *boom(6, 41.02, 0), dict(clip=8, at=43.2, flash='green', sfx='ding sfx.mp3', level=-2)])
V['x3'] = dict(X, title='Bro *underestimated ^grandma so she pulled this 😭🙏', seed=133, opening_sfx='ding sfx.mp3', camera_flash=[5], music=dict(file='one_piece_mother_sea_even.wav', start=0, level=-10), clips=[
    clip('mm2', 0.0, 3.97, [(0, 540, 880, 1080), (1.3, 560, 860, 1000), (2.0, 420, 900, 760), (3.0, 420, 900, 740), (3.97, 560, 860, 1000)], "hey@0.03 grandma@0.31 are@0.71 you@0.87 excited@0.95 I@1.35 got@1.43 the@1.59 XSHOT@1.69 Insanity@2.15 Manic@2.63 we're@3.11 about@3.27 to@3.40 battle@3.51"),
    clip('mm2', 3.97, 6.42, [(480, 940, 1080), (460, 900, 760)], "well@4.0 you@4.15 know@4.23 that's@4.47 really@4.71 cute@4.87 but@5.17 could@5.31 you@5.47 give@5.55 me@5.63 just@5.79 a@5.95 second@6.03"),
    clip('mm2', 9.28, 10.86, [(520, 760, 1040), (480, 760, 940)], "tell@9.36 me@9.55 when@9.65 you're@9.76 ready@9.90 okay@10.34", cut_ok='okay is over, she goes on talking in the same breath'),
    clip('mm2', 13.75, 15.75, [(560, 1000, 1080), (480, 1060, 820)], "she's@13.81 going@14.37 down@14.69 this@15.09 time@15.41"),
    clip('mm2', 16.95, 18.0, [(520, 900, 1080), (600, 880, 960)], "come@17.12 on@17.42"),
    clip('mm2', 18.2, 20.2, [(600, 960, 1060), (720, 820, 760)], "grandma@19.20"),
    clip('mm2', 21.3, 22.84, [(640, 880, 860), (660, 840, 660)], "I@21.39 wasn't@21.63 ready@22.11"),
    clip('mm2', 22.84, 24.42, [(480, 1000, 1080), (520, 980, 980)], "that@22.95 is@23.27 not@23.47 my@23.67 fault@23.95"),
    clip('mm2', 24.42, 26.55, [(660, 820, 800), (640, 1000, 960)], "the@24.45 XSHOT@24.60 Insanity@24.98 Rage@25.63 Fire@25.96"),
    clip('mm2', 26.62, 27.46, [(600, 940, 1080), (600, 940, 1020)], "I@26.72 do@27.10"),
    clip('mm2', 27.85, 30.02, [(760, 680, 760), (820, 560, 560)], "I@27.91 got@28.22 the@28.47 small@28.68 one@29.01 the@29.22 Manic@29.41"),
    clip('mm2', 30.26, 32.0, [(480, 1000, 1000), (480, 1000, 900)], "that's@30.33 too@30.53 bad@30.69 isn't@30.93 it@31.14", [b(30.26, 32.0, "that's too bad", WA, 'mm2', 16.3, (640, 820, 860), (720, 760, 660), free=True)], voice_off=31.35)],
    events=[*good(0, 1.69, 'correct sfx.mp3', -4, length=.9), *hit(5, 18.36), *good(7, 24.22, 'ding sfx.mp3', -5, length=.5), *boom(9, 27.3, 1), *hit(11, 31.38, 2, -4)])
# ------------------------------------------------ DOLL
shock = lambda c, t, level=-1: [dict(clip=c, at=t, flash='red', sfx='shock sfx.mp3', level=level, length=.85)]      # starts when the word is over, never on it
V['d4'] = dict(title='She *delivered her ^OWN baby 😭🙏', seed=136, opening_sfx='akward sfx.mp3', camera_flash=[], music=dict(file='ts_pmo_loop.wav', start=0, level=-14), clips=[
    clip('tap1886', 17.42, 17.68, [(540, 1000, 1080), (540, 1000, 1080)], voice_off=17.42),      # 0.25 s for the opening sound alone, else it covers "your doll's"
    clip('tap1886', 17.68, 19.3, [(540, 1000, 1080), (420, 960, 860)], "your@17.70 doll's@17.79 literally@18.11 about@18.35 to@18.51 give@18.59 birth@18.75", [b(18.55, 19.3, 'give birth', T, 'coly', 14.5, (540, 1000, 1060))], voice_off=19.02),
    clip('tap1886', 19.02, 21.53, [(460, 980, 1000), (420, 960, 860)], "my@19.15 doll@19.31 is@19.55 not@19.71 only@19.87 a@20.03 doll@20.19 but@20.67 she's@20.83 a@21.04 doctor@21.25"),
    clip('tap1886', 21.53, 24.2, [(460, 1000, 1000), (420, 1040, 800)], "because@21.60 she@21.97 can@22.27 deliver@22.43 her@22.90 own@23.07 baby@23.37", [b(22.38, 24.2, 'deliver her own baby', T, 'coly', 16.45, (560, 1000, 1060))], voice_off=23.88),
    clip('tap1886', 24.5, 26.98, [(480, 980, 1060), (440, 960, 880)], "and@24.57 look@24.81 look@25.13 now@25.53 she@25.69 can@25.85 be@26.01 skinny@26.17 again@26.57"),
    clip('tap1886', 26.98, 27.86, [(760, 940, 800), (800, 920, 620)], "skinny@27.13 again@27.50"),
    clip('tap1886', 27.86, 28.34, [(480, 980, 1000), (480, 980, 960)], "yeah@27.95"),
    clip('tap1886', 29.36, 31.18, [(700, 960, 900), (760, 920, 700)], "there's@29.45 no@29.79 there's@30.13 no@30.37 baby@30.53 weight@30.93"),
    clip('tap1886', 31.24, 32.02, [(480, 980, 1000), (460, 960, 860)], "there's@31.29 no@31.45 baby@31.55 weight@31.77"),
    clip('tap1886', 32.25, 35.3, [(32.25, 760, 960, 860), (34.5, 480, 980, 900), (35.3, 400, 940, 640)], "you@32.32 just@32.49 went@32.65 to@32.85 that@32.95 doctor@33.17 around@33.92 the@34.19 corner@34.34", voice_off=34.71, cut_ok='paper noise before the first word')],
    events=[*shock(1, 18.95), *good(2, 21.27, 'correct sfx.mp3', -6, length=.5), *shock(3, 23.84), *good(4, 26.3, 'ding sfx.mp3', -5), *hit(9, 34.72, 2, -4)])
V['d5'] = dict(title='No way they have these at *stores 😭🥀', seed=137, opening_sfx='ding sfx.mp3', camera_flash=[1], music=dict(file='one_piece_mother_sea_even.wav', start=0, level=-9), clips=[
    clip('savan_v', 5.33, 7.1, [(540, 760, 1080), (540, 700, 960)], "so@5.38 we@5.52 headed@5.65 out@5.97 for@6.07 a@6.21 girls@6.31 day@6.69 out@6.91", [b(5.95, 7.1, 'girls day', SW, 'savan', 8.3, (540, 760, 1080))]),
    clip('savan_v', 7.1, 9.23, [(540, 560, 1080), (540, 560, 960)], "and@7.15 of@7.41 course@7.57 we@7.81 had@7.97 to@8.05 pop@8.13 into@8.37 Kmart@8.61", [b(7.1, 8.3, '(walking)', SW, 'savan', 6.0, (700, 1260, 1000), (700, 1300, 900), free=True), b(8.3, 9.23, 'into Kmart', T, 'savan', 7.75, (540, 540, 1080), (540, 480, 800))]),
    clip('savan_v', 9.23, 12.5, [(9.23, 540, 700, 1080), (9.5, 540, 700, 1040), (9.7, 560, 640, 1080), (11.4, 620, 620, 860), (11.9, 540, 900, 1080), (12.5, 540, 860, 900)], "we@9.24 saw@9.38 the@9.55 toy@9.73 sign@10.04 so@10.44 we@10.54 made@10.63 a@10.76 beeline@10.90 straight@11.56 to@11.72 the@11.80 toys@11.96 area@12.36"),
    clip('savan_v', 12.5, 14.09, [(540, 900, 1080), (540, 820, 940)], "we@12.60 finally@12.81 found@13.05 what@13.30 we@13.46 were@13.62 looking@13.78 for@14.00", [b(13.0, 14.09, 'found', RE, 'savan', 19.6, (540, 1100, 1080), (560, 1060, 900))], cut_ok='the next word starts at 14.12'),
    clip('savan_v', 15.64, 17.38, [(540, 640, 1080), (540, 560, 940)], "and@15.71 you@15.95 know@16.11 we@16.35 just@16.51 have@16.67 to@16.83 have@16.97 it@17.13", [b(15.64, 16.3, '(they want it)', SW, 'savan', 17.9, (540, 620, 1080), free=True)]),
    clip('savan_v', 21.56, 23.66, [(540, 1100, 1080), (600, 1060, 940)], "the@21.58 dolls@21.67 are@21.95 pregnant@22.11 with@22.43 a@22.59 baby@22.67 in@22.99 their@23.07 tummy@23.23", [b(22.08, 23.0, 'pregnant', T, 'coly', 14.4, (540, 1000, 1080)), b(23.0, 23.66, 'in their tummy', T, 'coly', 16.6, (560, 1000, 1060))]),
    clip('savan_v', 23.66, 25.57, [(540, 820, 1080), (540, 800, 980)], "and@23.71 they@23.87 come@23.95 with@24.11 the@24.19 cutest@24.35 accessories@24.91", [b(24.3, 25.57, 'cutest accessories', T, 'coly', 48.0, (560, 1000, 1060))]),
    clip('savan_v', 17.39, 19.32, [(540, 600, 1080), (560, 560, 940)], "and@17.47 honestly@17.63 how@18.11 cool@18.27 are@18.59 these@18.75 dolls@18.91", [b(18.7, 19.32, 'these dolls', T, 'savan', 20.1, (540, 1100, 1080))]),
    clip('savan_v', 19.48, 21.54, [(540, 1100, 1040), (560, 1060, 900)], "definitely@19.55 made@19.87 me@20.19 feel@20.35 like@20.51 a@20.67 kid@20.83 again@21.13", [b(19.48, 21.54, 'like a kid again', RE, 'savan', 22.7, (540, 860, 1080), (480, 760, 860))])],
    events=[dict(clip=3, at=13.07, flash='green', sfx='kaching-sound-fx.mp3', level=1, riser=1.7), *good(4, 16.69, 'correct sfx.mp3', -4), *good(8, 21.13, 'rizz sfx.mp3', -2)])
V['d6'] = dict(title='Dad still has *FLASHBACKS 😭🥀', seed=138, opening_sfx='akward sfx.mp3', camera_flash=[2], music=dict(file='The Legend of Zelda Ocarina of Time Title Theme 近藤浩治 [Koji Kondo].mp3', start=0, level=-10), clips=[
    clip('tap3662', 0.0, 1.94, [(535, 1000, 1060), (600, 900, 930)], "I@0.03 was@0.15 there@0.47 when@0.71 our@0.95 children@1.11 were@1.43 born@1.59", [b(.71, 1.94, 'when our children were born', T, 'savan', 25.55, (600, 860, 1080), (640, 800, 940))]),
    clip('tap3662', 1.94, 3.65, [(688, 790, 760), (714, 762, 700)], "you@1.99 don't@2.15 remember@2.31 but@2.79 I'm@2.87 going@3.11 to@3.21 tell@3.29 you@3.45", [b(2.9, 3.3, '(flashback)', F, 'latina', 23.2, (580, 760, 900))], cut_ok='the next sentence starts at 3.66'),
    clip('tap3662', 6.08, 8.48, [(540, 1000, 1080), (480, 980, 940)], "I@6.37 have@6.45 to@6.55 stop@6.63 and@6.93 get@7.07 a@7.25 gift@7.41 bag@7.71 for@7.97 this@8.13", cut_ok='car door noise behind it, the word is over at 8.40'),
    clip('tap3662', 12.53, 13.64, [(760, 920, 940), (800, 860, 800)], "no@12.56 no@12.73 no@12.89 no@13.05 no@13.21 no@13.33 what@13.47", cut_ok='starts on the first no, right after wait'),
    clip('tap3662', 14.48, 15.16, [(740, 940, 900), (780, 900, 760)], "what@14.55 is@14.85 this@15.01"),
    clip('tap3662', 15.58, 16.56, [(740, 940, 900), (780, 900, 780)], "what@15.62 is@15.76 this@15.91 explain@16.15 this@16.42"),
    clip('tap3662', 16.56, 18.3, [(540, 900, 1080), (560, 900, 960)], "it's@16.59 a@16.75 pregnant@16.83 doll@17.15 she's@17.55 pregnant@17.79", [b(16.68, 18.3, 'pregnant doll', T, 'coly', 13.6, (560, 900, 1080), (560, 1000, 900))]),
    clip('tap3662', 18.78, 20.68, [(420, 900, 1000), (380, 860, 760)], "and@18.95 then@19.02 she@19.17 can@19.33 give@19.47 birth@19.65 to@19.95 a@20.11 baby@20.20", [b(19.45, 20.5, 'give birth', T, 'latina', 24.6, (480, 860, 1080))], voice_off=20.47, cut_ok='baby is over at 20.45, then she says that is'),
    clip('tap3662', 33.27, 34.11, [(420, 760, 900), (380, 700, 700)], "she's@33.33 gonna@33.56 love@33.77 it@33.93"),
    clip('tap3662', 34.11, 35.2, [(800, 900, 1000), (800, 880, 800)], "no@34.16", voice_off=34.9, cut_ok='she talks right after his no'),
    clip('tap3662', 38.78, 41.74, [(38.78, 420, 860, 1000), (39.45, 400, 840, 900), (39.5, 760, 860, 860), (41.74, 800, 800, 640)], "you're@38.85 a@39.02 man@39.10 no@39.50 no@39.85 no@40.15 no@40.45 no@40.75 no@41.05 no@41.33", cut_ok='the last no ends at 41.72, then he says I mean'),
    clip('tap3662', 46.32, 47.73, [(420, 860, 960), (380, 820, 760)], "trust@46.38 me@46.69 it's@47.10 amazing@47.32", [b(47.1, 47.73, 'amazing', IR, 'latina', 43.4, (540, 760, 1000))], cut_ok='amazing ends at 47.72, and starts at 47.74'),
    clip('tap3662', 3.65, 6.0, [(640, 980, 960), (800, 880, 760)], "it@3.68 was@3.95 not@4.20 for@4.48 children@4.76", [b(5.4, 6.0, '(his face)', WA, 'tap3662', 22.45, (540, 620, 900), (560, 600, 760), free=True)], voice_off=5.36)],
    events=[*boom(1, 3.5, 0), dict(clip=6, at=17.81, flash='red', sfx='fahhh sfx.mp3', level=-5), *good(8, 33.95, 'rizz sfx.mp3', -7, length=.4), *boom(9, 34.92, 1), *good(11, 47.5, 'ding sfx.mp3', -5), *hit(12, 5.38, 2, -4)])
# ------------------------------------------------ MODO
O = lambda x, z=1400, y=720: (x, y, z); N = 'everybody screams on, no quiet moment: cut after the word, checked by ear model'
V['m7'] = dict(title='5 people at *EVERY card rip 😭🙏', seed=139, opening_sfx='ding sfx.mp3', camera_flash=[2, 3, 4, 5, 6], music=dict(file='say_goodbye_loop.wav', start=0, level=-10), gamma=1.25,
    ranking=dict(titles={'1': 'popcorn *guy', '2': 'the ^hype man', '3': 'card %fan', '4': 'the *lost guy', '5': 'the ~singer'}, clips=[6, 6, 5, 4, 3, 2, 1]), clips=[
    clip('modo', 28.0, 29.75, [O(1650, 1300, 790), O(1650, 1200, 800)], 'here@28.31 we@28.47 go@28.63 here@29.03 we@29.27 go@29.43', cut_ok=N),
    clip('modo', 82.35, 83.75, [O(1480), O(1475, 1300)]),
    clip('modo', 40.35, 43.84, [(40.35, 850, 720, 1380), (41.0, 850, 710, 1300), (43.84, 870, 680, 1000)], 'I@40.38 wanna@40.66 be@41.02 the@41.62 very@42.10 best@42.50', gamma=1.05, cut_ok=N),
    clip('modo', 135.66, 137.05, [(135.66, 700, 720, 1150), (136.3, 740, 720, 1200), (137.05, 890, 720, 1300)], "I@135.71 don't@135.79 know@135.95 what@136.11 I'm@136.27 doing@136.51 here@136.83", [b(136.72, 137.05, 'here', WA, 'modo', 135.75, O(720, 1150), free=True)], gamma=1.1, cut_ok=N),
    clip('modo', 149.0, 151.34, [(149.0, 1220, 740, 1100), (150.2, 1140, 760, 1000), (150.25, 960, 760, 1200), (151.34, 760, 700, 1200)], "we@149.05 all@149.25 love@149.45 you@149.77 we@150.24 love@150.47 you@150.63 mew@150.90", gamma=1.05, cut_ok=N),
    clip('modo', 97.25, 99.58, [O(1010), O(670, 1300)], 'go@97.28 go@97.72 go@98.12 go@98.56 go@98.97 go@99.36', gamma=1.05, cut_ok=N),
    clip('modo', 118.7, 124.72, [(118.7, 1080, 760, 1360), (120.7, 1080, 740, 1240), (121.0, 1110, 720, 1440), (122.6, 1150, 700, 1240), (124.72, 1080, 690, 1150)], 'I@118.76 love@119.39 this@119.87 game@120.27', cut_ok=N)],
    events=[dict(clip=1, at=82.95, flash='green', sfx='kaching-sound-fx.mp3', level=-1, riser=1.9), dict(clip=6, at=121.1, flash='red'), dict(clip=6, at=121.1, sfx='vine-boom.mp3', level=5), dict(clip=6, at=121.16, sfx='fahhh sfx.mp3', level=-1)])
V['m8'] = dict(title="Bro thinks he's *ASH ~KETCHUM 😭🙏", seed=140, opening_sfx='akward sfx.mp3', camera_flash=[1, 4], music=dict(file='melodica_loop.wav', start=0, level=-8), gamma=1.15, clips=[
    clip('modo', 152.66, 155.9, [(152.66, 1380, 800, 1200), (153.6, 1400, 720, 1200), (154.1, 1290, 660, 1000), (155.0, 1300, 660, 1050), (155.9, 1360, 640, 760)], "I'm@152.72 the@152.96 black@153.18 ash@153.68 ketchum@154.08", cut_ok=N),
    clip('modo', 11.42, 14.36, [(11.42, 1500, 720, 1440), (14.36, 1400, 760, 1200)], 'spin@11.48 it@11.75 come@12.95 on@13.25 come@13.78 on@14.05'),
    clip('modo', 15.72, 18.2, [(15.72, 1420, 740, 1400), (17.0, 1480, 760, 1360), (18.2, 1440, 800, 1200)], 'come@15.82 on@15.98'),
    clip('modo', 19.05, 19.98, [(1800, 660, 1200), (1760, 760, 900)]),
    clip('modo', 132.42, 133.95, [(1300, 720, 1300), (1420, 700, 1100)], "gotta@132.56 catch@132.88 em@133.14 all@133.40", cut_ok=N),
    clip('modo', 134.05, 135.28, [(134.05, 1150, 700, 1300), (134.3, 1300, 700, 1300), (134.55, 1650, 720, 1200), (135.28, 1390, 640, 1000)], 'I@134.35 love@134.59 this@134.83', cut_ok=N),
    clip('modo', 40.35, 43.84, [(40.35, 1250, 720, 1380), (41.0, 1300, 700, 1200), (43.84, 1230, 660, 960)], 'I@40.38 wanna@40.66 be@41.02 the@41.62 very@42.10 best@42.50', gamma=1.05, cut_ok=N)],
    events=[*boom(0, 154.72, 3), dict(clip=2, at=17.05, flash='green', sfx='kaching-sound-fx.mp3', level=0, riser=2.2), dict(clip=4, at=133.42, flash='green', sfx='correct sfx.mp3', level=0), dict(clip=6, at=42.52, flash='green', sfx='anime-wow-sound-effect.mp3', level=0)])
V['m9'] = dict(title='She said she would *BURN the city 😭🙏', seed=141, opening_sfx='ding sfx.mp3', camera_flash=[1], music=dict(file='dexter_loop.wav', start=0, level=-8), gamma=1.15, clips=[
    clip('modo', 73.85, 77.01, [(73.85, 1250, 720, 1440), (75.3, 1300, 700, 1300), (75.7, 1420, 640, 1000), (77.01, 1450, 610, 820)], "if@73.90 we@74.01 hit@74.09 another@74.33 one@74.57 what@74.81 are@74.97 you@75.05 gonna@75.13 do@75.40 burn@75.74 down@76.13 the@76.37 city@76.48", cut_ok='city is over at 77.0, then the other one talks'),
    clip('modo', 78.95, 84.28, [(78.95, 1560, 740, 1400), (79.7, 1560, 740, 1200), (79.75, 1480, 720, 1440), (82.3, 1480, 720, 1400), (82.95, 1440, 760, 1300), (84.28, 1440, 800, 1150)], 'here@79.21 we@79.43 go@79.67 there@80.90 we@81.20 go@81.44', cut_ok=N),
    clip('modo', 57.3, 60.6, [(57.3, 1700, 900, 1080), (58.6, 1750, 860, 1080), (59.3, 1500, 900, 1080), (60.6, 1500, 800, 1200)], '', [b(57.3, 58.2, '(he loses it)', WA, 'modo', 84.85, (1700, 760, 1200), (1650, 800, 1000), free=True), b(58.2, 59.0, '(everybody)', WA, 'modo', 87.0, (1450, 760, 1200), (1500, 700, 900), free=True)]),
    clip('modo', 129.85, 131.88, [(1750, 720, 1440), (1700, 700, 900)]),
    clip('modo', 75.56, 77.01, [(1700, 600, 900), (1700, 600, 800)], "burn@75.74 down@76.13 the@76.37 city@76.48", [b(75.56, 77.01, 'burn down the city', IR, 'modo', 87.95, (1400, 680, 1150), (1420, 620, 900), speed=.6)], cut_ok='city is over at 77.0'),
    clip('modo', 76.45, 77.0, [(1500, 600, 620), (1500, 600, 560)], '', voice_off=76.45)],
    events=[dict(clip=1, at=82.95, flash='green', sfx='kaching-sound-fx.mp3', level=0, riser=2.4), dict(clip=3, at=130.6, flash='red'), dict(clip=3, at=130.6, sfx='vine-boom.mp3', level=4), dict(clip=3, at=130.66, sfx='fahhh sfx.mp3', level=-1), *boom(5, 76.47, 3)])
LISTEN = {n: f'/dev/shm/dl/voc/{n.split("_")[0]}{v}.wav' for n, v in dict(hold2='', holdv2='', mm2='_voc', tap1886='_voc', tap3662='', savan_v='_voc', savan='_voc', modo='').items()}

if __name__ == '__main__':
    for n, v in V.items():
        g = v.pop('gamma', None); os.makedirs(OUT + n, exist_ok=True)
        for c in v['clips']:
            k = 'modo' if 'modo/' in c['file'] else os.path.basename(c['file'])[:-4]
            if os.path.exists(LISTEN.get(k, '')): c['listen'] = LISTEN[k]
            if n == 'm8': c['listen'] = '/dev/shm/dl/voc/modo_voc.wav'
            if g: c.setdefault('gamma', g); [x.setdefault('gamma', c['gamma']) for x in c['broll']]
        json.dump(dict(v, out=n + '.mp4', speed=1.05), open(OUT + n + '/s.json', 'w'), ensure_ascii=False)
        print(n, round(sum(round((c['out'] - c['in']) / 1.05 * 30) for c in v['clips']) / 30, 1), 's', end=' | ')
