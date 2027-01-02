"""Set 17, 2027-01-02: 3 My Mini Pregnant Doll (d1 to d3) + 3 Modo Rips (m4 to m6) + 4 BYB with Trevor Lawrence (b7 to b10). Black Bars MEME Style, songs = the 4 of MEME BGSONGS.  python3 build.py -> /dev/shm/n17/<name>/s.json
Sources in /dev/shm/dl/k (creator talks, 8 of them flipped back because their logo was mirrored; BYB: king, mills, goat, redeem, rig), Modo film = modo/m.mp4, app panel close-ups = k/p_hau, p_gen, p_ala (crop=900:1080:0:495 of the 4K film, moved 180 px to the right)."""
import json, os
OUT = '/dev/shm/n17/'; D = '/dev/shm/dl/'; S = lambda f: D + ('modo/m.mp4' if f == 'modo' else f'k/{f}.mp4')
T, F, SW, IR, WA, RE = 'show the word', 'flashback', 'show what is meant', 'irony', 'who is watching', 'result'
def b(at, to, word, job, f, i, crop, end=None, **k): return dict(at=at, to=to, word=word, job=job, file=S(f), **{'in': i}, crop=list(crop), crop_end=list(end or (crop[0], crop[1], round(crop[2] * .94))), **k)
def clip(f, i, o, keys, words='', br=(), **k):
    W = [(float(x.rsplit('@', 1)[1]), x.rsplit('@', 1)[0]) for x in words.split()]; keys = keys if isinstance(keys, list) else [keys]
    K = [[i, *keys[0]], [o, *keys[-1]]] if all(len(c) == 3 for c in keys) else [list(c) for c in keys]
    return dict(file=S(f), **{'in': i, 'out': o}, crop_keys=K, words=[[t, round(min(W[n + 1][0] if n + 1 < len(W) else 1e9, t + (1.5 if w[0].isdigit() else .7), o), 3), w] for n, (t, w) in enumerate(W)], broll=list(br), **k)
def hit(c, t, boom=1, fah=-3, late=0): return [dict(clip=c, at=t, flash='red'), dict(clip=c, at=t + late, sfx='vine-boom.mp3', level=boom), dict(clip=c, at=t + late + .06, sfx='fahhh sfx.mp3', level=fah)]
def good(c, t, sfx='ding sfx.mp3', level=-3, **k): return [dict(clip=c, at=t, flash='green', sfx=sfx, level=level, **k)]
boom = lambda c, t, level=1: [dict(clip=c, at=t, sfx='vine-boom.mp3', level=level)]
V = {}
shock = lambda c, t, level=-1, **k: [dict(clip=c, at=t, flash='red', sfx='shock sfx.mp3', level=level, length=.85, **k)]
O = lambda x, z=1400, y=720: (x, y, z); N = 'everybody screams on, no quiet moment: cut after the word, checked by ear model'
CH = lambda at, to, i, z=520: b(at, to, '(her face)', WA, 'chris', i, (262, 950, z), (262, 930, round(z * .78)), free=True)
# ------------------------------------------------ DOLL
V['d1'] = dict(title='Said this WAY too *CASUALLY 😭🙏', seed=171, opening_sfx='akward sfx.mp3', camera_flash=[], music=dict(file='say_goodbye_loop.wav', start=0, level=-12), clips=[
    clip('jenna', 0.0, 4.5, [(0, 620, 940, 1060), (2.4, 640, 900, 900), (2.45, 600, 940, 1060), (4.5, 660, 860, 860)], "the@0.02 baby@0.31 is@0.87 actually@1.11 in@1.35 the@1.43 amniotic@1.59 sack@2.47 in@2.87 the@3.03 mama@3.19 pregnancy@3.67 doll@4.15", [CH(1.6, 2.85, 1.3)]),
    clip('jenna', 4.55, 6.8, [(620, 940, 1060), (700, 840, 800)], "I'd@4.63 love@4.87 an@5.03 educational@5.27 toy@5.75 don't@6.15 you@6.47"),
    clip('jenna2', 7.25, 11.07, [(640, 460, 880), (700, 480, 800)], "so@7.29 it's@7.45 a@7.61 bit@7.69 of@7.77 an@7.85 educational@7.93 toy@8.41 if@8.73 you@8.81 want@8.89 to@9.05 have@9.13 some@9.21 conversations@9.37 around@9.93 how@10.25 babies@10.41 are@10.73 made@10.89", [CH(10.2, 11.07, 24.2)], cut_ok='made is over at 11.06, the next word starts at 11.09'),
    clip('jenna', 9.1, 14.93, [(9.1, 600, 940, 1060), (11.4, 640, 900, 900), (11.45, 560, 940, 1060), (14.93, 640, 860, 840)], "so@9.15 when@9.47 the@9.71 mama@9.87 gives@10.35 birth@10.67 the@11.47 kids@11.63 actually@12.03 need@12.19 to@12.35 burst@12.51 a@12.83 little@12.91 amniotic@13.07 sack@13.71 to@13.95 get@14.03 the@14.19 baby@14.27 out@14.59", [b(9.75, 11.0, 'mama gives birth', T, 'coly', 14.2, (540, 1000, 1080), (540, 1020, 860)), b(12.4, 13.9, 'burst a little sack', T, 'tanja1', 29.0, (540, 900, 1000), (540, 880, 800)), CH(14.2, 14.93, 27.0)]),
    clip('jenna', 14.93, 17.04, [(560, 940, 1060), (700, 800, 700)], "how@14.99 cute@15.31 is@15.79 that@15.95 it's@16.27 so@16.51 cheap@16.67", cut_ok='P of cheap is over at 17.04, the next word starts at 17.05')],
    events=[*shock(0, 2.86, -3), *good(1, 5.3, 'ding sfx.mp3', -6, length=.5), *boom(2, 10.95, 1), *shock(3, 14.86, -3), dict(clip=4, at=16.68, flash='green', sfx='kaching-sound-fx.mp3', level=-4)])
V['d2'] = dict(title='How to give BIRTH in *5 *STEPS 😭🙏', seed=172, opening_sfx='ding sfx.mp3', camera_flash=[], music=dict(file='ts_pmo_loop.wav', start=0, level=-13),
    ranking=dict(up=True, titles={'1': '^get pregnant', '2': '%open it up', '3': '~bust it', '4': '*clean her off', '5': '^be skinny'}, clips=[1, 1, 2, 3, 4, 5, 99, 99]), clips=[
    clip('mary1', 0.0, 1.17, [(560, 740, 1060), (600, 760, 900)], "she's@0.03 literally@0.31 pregnant@0.71", cut_ok='pregnant is over at 1.17, the next word starts at 1.19'),
    clip('lauren', 15.57, 18.29, [(540, 560, 840), (540, 560, 700)], "and@15.62 you@15.99 help@16.39 birth@16.79 her@17.43 baby@17.67", [b(15.57, 16.7, 'you help', T, 'coly', 14.5, (560, 1000, 1060), (560, 1040, 860), free=True), b(16.7, 18.29, 'birth her baby', T, 'coly', 16.6, (560, 950, 1060), (560, 950, 860), free=True)], cut_ok='baby is over at 18.27'),
    clip('brenda', 8.26, 9.97, [(440, 1000, 1060), (480, 980, 900)], "and@8.30 yes@8.41 you@8.73 have@8.89 to@8.97 open@9.13 it@9.45 up@9.61", [b(8.95, 9.97, 'open it up', T, 'kari', .1, (500, 860, 1000), (520, 860, 760))]),
    clip('mary2', 8.48, 10.1, [(460, 800, 1060), (480, 760, 900)], "you@8.53 bust@8.69 the@9.01 sack@9.17 open@9.57", [b(8.68, 10.1, 'bust the sack open', T, 'tanja1', 29.0, (440, 900, 1000), (440, 880, 800))]),
    clip('brenda', 13.5, 15.45, [(440, 1000, 1060), (480, 960, 900)], "and@13.53 you@13.69 have@13.85 to@14.01 like@14.17 clean@14.41 her@14.81 off@14.97", [b(14.3, 15.45, 'clean her off', T, 'tanja2', 46.0, (440, 1000, 1000), (440, 1000, 800))]),
    clip('shop4686', 15.12, 19.75, [(15.12, 480, 900, 1060), (17.0, 560, 860, 900), (17.9, 560, 900, 1060), (19.75, 640, 820, 860)], "and@15.19 then@15.35 her@15.51 belly@15.67 flips@16.15 inside@16.95 and@17.91 she@18.15 goes@18.31 back@18.63 to@18.79 being@18.95 skinny@19.19"),
    clip('shop4686', 21.95, 24.1, [(560, 800, 1060), (700, 680, 760)], "not@21.99 sure@22.47 which@22.71 way@22.95 I'm@23.19 going@23.51 on@23.67 this@23.83"),
    clip('jenna', 14.93, 16.25, [(560, 940, 1060), (660, 820, 760)], "how@14.99 cute@15.31 is@15.79 that@15.95")],
    events=[*shock(0, 1.1, -4), *[dict(clip=c, at=t, sfx='pop-mouth-pop-bottle.mp3', level=-5) for c, t in ((2, 9.9), (4, 15.35))], *boom(3, 10.0, 1), *good(5, 19.66, 'correct sfx.mp3', -4), dict(clip=7, at=16.2, flash='green', sfx='anime-wow-sound-effect.mp3', level=-3)])
V['d3'] = dict(title='Moms when ONE doll *RESTOCKS 😭🙏', seed=173, opening_sfx='akward sfx.mp3', camera_flash=[], music=dict(file='kai_loop.wav', start=0, level=-9), clips=[
    clip('shop4686', 24.1, 29.47, [(24.1, 600, 800, 1060), (26.4, 660, 700, 820), (26.45, 600, 800, 1060), (29.47, 640, 680, 760)], "apparently@24.15 she@24.63 is@24.79 selling@24.95 like@25.35 freaking@25.51 crazy@25.99 because@26.47 my@26.63 FOMO@26.79 just@27.43 immediately@27.59 went@28.23 up@28.47 and@28.63 I@28.79 had@28.95 to@29.03 buy@29.11 it@29.35", cut_ok='it is over at 29.46, the S of the next word starts at 29.48'),
    clip('brenda', 17.35, 21.75, [(17.35, 540, 1000, 1080), (20.3, 640, 960, 860), (20.35, 540, 1000, 1080), (21.75, 660, 940, 760)], "574@17.40 people@18.99 put@19.27 this@19.51 in@19.67 their@19.83 cart@19.99 yesterday@20.47 alone@21.11"),
    clip('shop8838', 41.98, 44.3, [(460, 900, 1060), (460, 860, 860)], "3500@42.03 of@42.83 you@42.91 have@43.15 it@43.23 in@43.39 your@43.47 freakin@43.55 cart@43.87"),
    clip('mama', 22.6, 25.45, [(540, 780, 1060), (440, 640, 760)], "so@22.63 they@22.79 keep@22.87 selling@23.03 out@23.27 they@23.43 just@23.59 restocked@23.67 a@24.15 very@24.31 very@24.55 limited@24.71 quantity@25.11"),
    clip('liza', 30.18, 32.82, [(540, 830, 1060), (400, 760, 800)], "I@30.21 would@30.37 run@30.53 and@30.69 grab@30.85 one@31.17 before@31.49 they@31.73 are@31.97 all@32.13 gone@32.37"),
    clip('liza', 34.72, 36.45, [(560, 830, 1060), (760, 700, 620)], "run@34.77 before@35.33 they@35.57 are@35.81 gone@35.97", cut_ok='end of the file, gone is complete')],
    events=[*shock(0, 29.38, -3), *good(1, 21.66, 'kaching-sound-fx.mp3', -4), dict(clip=2, at=44.22, flash='red'), *boom(2, 44.2, 3), *good(3, 24.1, 'ding sfx.mp3', -5, length=.5), dict(clip=5, at=36.3, flash='red'), dict(clip=5, at=36.3, sfx='fahhh sfx.mp3', level=-2), *boom(5, 36.28, 2)])
# ------------------------------------------------ MODO
P = lambda at, to, n, i, word, z=1080, e=900: b(at, to, word, RE, 'p_' + n, i, (540, 560, z), (600, 640, e), free=True)
V['m4'] = dict(title='1 card away from *DISASTER 😭🙏', seed=174, opening_sfx='akward sfx.mp3', camera_flash=[], music=dict(file='one_piece_mother_sea_even.wav', start=0, level=-8), gamma=1.1,
    ranking=dict(up=True, titles={'1': '*230$', '2': '*79$', '3': '*72$'}, clips=[1, 1, 1, 2, 2, 2, 2, 3, 3, 3]), clips=[
    clip('modo', 28.05, 29.78, [O(1650, 1300, 790), O(1650, 1200, 800)], 'here@28.31 we@28.47 go@28.63 here@29.03 we@29.27 go@29.43', [P(28.95, 29.78, 'hau', 2.0, '(230$ card on the line)')], gamma=1.35, cut_ok=N),
    clip('modo', 34.6, 36.92, [(1450, 760, 1400), (1450, 760, 1200)], '', [P(34.6, 35.75, 'hau', 2.95, '(it jumps one card)'), b(35.75, 36.2, '(his face)', WA, 'modo', 37.05, (1240, 600, 960), (1290, 660, 960), free=True), b(36.2, 36.92, '(his face)', WA, 'modo', 37.95, (1480, 680, 1100), (1480, 680, 900), free=True)]),
    clip('modo', 11.42, 12.35, [(1500, 720, 1440), (1480, 740, 1340)], 'spin@11.48 it@11.75', cut_ok=N),
    clip('modo', 79.13, 80.03, [(1560, 740, 1400), (1500, 740, 1300)], 'here@79.21 we@79.43 go@79.67', cut_ok=N),
    clip('modo', 12.9, 14.36, [(1460, 760, 1400), (1460, 800, 1250)], 'come@12.95 on@13.25 come@13.78 on@14.05', cut_ok=N),
    clip('modo', 80.85, 81.72, [O(1480), O(1475, 1300)], 'there@80.90 we@81.20 go@81.44', [P(80.85, 81.72, 'gen', .4, '(79$ card on the line)')], cut_ok=N),
    clip('modo', 82.1, 84.25, [O(1480), O(1475, 1250)], '', [P(82.1, 83.55, 'gen', 2.1, '(on the 79$ card, then one more)'), b(83.55, 84.25, '(he jumps)', WA, 'modo', 84.95, (1700, 760, 1240), (1650, 760, 1100), free=True)]),
    clip('modo', 53.8, 55.72, [(1560, 760, 1400), (1700, 760, 1300)], 'come@53.85 on@54.10 come@54.55 on@54.73 come@55.23 on@55.45', cut_ok=N),
    clip('modo', 56.3, 58.25, [(1560, 800, 1300), (1560, 800, 1240)], '', [P(56.3, 58.25, 'ala', 2.3, '(72$ card, then one more)')]),
    clip('modo', 58.25, 59.95, [(58.25, 1800, 800, 1200), (58.6, 1800, 800, 1200), (58.95, 1300, 760, 1060), (59.95, 1300, 740, 1060)], '', [b(59.42, 59.95, '(hands on the head)', WA, 'modo', 61.15, (1290, 640, 1060), (1290, 720, 1000), free=True, gamma=.7)])],
    events=[dict(clip=1, at=34.7, flash='green', sfx='ding sfx.mp3', level=0, riser=1.2), dict(clip=6, at=82.95, flash='green', sfx='correct sfx.mp3', level=1, riser=1.9), dict(clip=8, at=57.35, flash='green', sfx='kaching-sound-fx.mp3', level=0, riser=2.4), *boom(9, 58.95, 3)])
V['m5'] = dict(title='Who gave the orange guy *COFFEE 😭🙏', seed=175, opening_sfx='ding sfx.mp3', camera_flash=[3, 6], music=dict(file='ts_pmo_loop.wav', start=0, level=-9), gamma=1.1, clips=[
    clip('modo', 97.25, 99.58, [(97.25, 1230, 820, 1160), (97.6, 1270, 820, 1160), (98.0, 1230, 700, 1160), (98.4, 1230, 700, 1160), (98.8, 1140, 640, 1100), (99.2, 980, 620, 1000), (99.58, 1220, 620, 1000)], 'go@97.28 go@97.72 go@98.12 go@98.56 go@98.97 go@99.36', gamma=1.05, cut_ok=N),
    clip('modo', 11.42, 12.35, [(1500, 720, 1440), (1480, 740, 1340)], 'spin@11.48 it@11.75', [b(11.42, 12.35, '(he dances)', WA, 'modo', 23.15, (1180, 660, 1320), (1100, 720, 1200), free=True)], cut_ok=N),
    clip('modo', 53.8, 55.72, [(1560, 760, 1400), (1700, 760, 1300)], 'come@53.85 on@54.10 come@54.55 on@54.73 come@55.23 on@55.45', cut_ok=N),
    clip('modo', 56.4, 59.85, [(56.4, 1840, 820, 1240), (57.5, 1840, 820, 1240), (58.25, 1900, 840, 1160), (58.6, 1800, 800, 1160), (58.95, 1260, 760, 1000), (59.3, 1240, 720, 960), (59.85, 1230, 720, 940)], ''),
    clip('modo', 22.15, 22.76, [(1480, 640, 1100), (1560, 700, 900)], 'did@22.21 you@22.37 see@22.45 that@22.61', cut_ok=N),
    clip('modo', 79.13, 80.03, [(1560, 740, 1400), (1500, 740, 1300)], 'here@79.21 we@79.43 go@79.67', [b(79.5, 80.03, '(he dances)', WA, 'modo', 99.7, (1230, 640, 1100), (1230, 640, 1000), free=True)], cut_ok=N),
    clip('modo', 82.2, 84.25, [(1700, 720, 1400), (1760, 760, 1300)], '', [b(83.45, 84.25, '(orange guy jumps)', WA, 'modo', 84.3, (1800, 800, 1300), (1400, 800, 1260), free=True)]),
    clip('modo', 15.72, 18.2, [(15.72, 1700, 740, 1400), (17.0, 1700, 760, 1400), (18.2, 1500, 800, 1240)], 'come@15.82 on@15.98', [b(17.5, 18.2, '(he celebrates)', WA, 'modo', 65.7, (1450, 700, 1240), (1340, 700, 1100), free=True)], cut_ok=N),
    clip('modo', 144.95, 146.0, [(144.95, 1520, 760, 1100), (145.2, 1340, 740, 1000), (145.5, 1530, 760, 1000), (146.0, 1440, 800, 900)], '')],
    events=[dict(clip=3, at=57.35, flash='green', sfx='kaching-sound-fx.mp3', level=0, riser=2.3), *boom(4, 22.7, 3), dict(clip=6, at=82.97, flash='green', sfx='ding sfx.mp3', level=0, riser=1.6), dict(clip=7, at=17.05, flash='green', sfx='correct sfx.mp3', level=0, riser=.9), dict(clip=8, at=145.5, flash='red'), dict(clip=8, at=145.48, sfx='vine-boom.mp3', level=5)])
V['m6'] = dict(title='Give the interviewer a *RAISE 😭🙏', seed=176, opening_sfx='akward sfx.mp3', camera_flash=[8], music=dict(file='say_goodbye_loop.wav', start=0, level=-10), gamma=1.15, clips=[
    clip('modo', 48.2, 48.98, [(560, 680, 1120), (520, 620, 960)], 'spin@48.38 it@48.66', cut_ok=N),
    clip('modo', 49.56, 50.03, [(1100, 680, 1360), (1100, 660, 1240)], 'spin@49.64 it@49.84', cut_ok=N),
    clip('modo', 50.1, 50.66, [(1700, 720, 1400), (1700, 720, 1300)], "let's@50.18 go@50.36", cut_ok=N),
    clip('modo', 92.9, 94.54, [(92.9, 1230, 740, 1000), (93.15, 1230, 740, 1000), (93.2, 1500, 740, 1300), (94.0, 1500, 760, 1300), (94.54, 1380, 800, 1200)], "let's@93.09 do@93.33 it@93.45 gang@93.68 gang@93.87 gang@94.10 gang@94.32", cut_ok=N),
    clip('modo', 73.85, 75.66, [(1240, 700, 1400), (1080, 620, 1000)], "if@73.90 we@74.01 hit@74.09 another@74.33 one@74.57 what@74.81 are@74.97 you@75.05 gonna@75.13 do@75.40", cut_ok='the answer starts right after do'),
    clip('modo', 75.66, 77.01, [(1500, 660, 1300), (1700, 620, 1000)], "burn@75.74 down@76.13 the@76.37 city@76.48", cut_ok='city is over at 77.0, then the other one talks'),
    clip('modo', 79.13, 80.03, [(1560, 740, 1400), (1500, 740, 1300)], 'here@79.21 we@79.43 go@79.67', cut_ok=N),
    clip('modo', 12.9, 14.36, [(1460, 760, 1400), (1460, 800, 1250)], 'come@12.95 on@13.25 come@13.78 on@14.05', cut_ok=N),
    clip('modo', 82.0, 84.25, [O(1480), O(1475, 1250)], '', [b(83.3, 84.25, '(host and she scream)', WA, 'modo', 88.15, (1100, 720, 1440), (1150, 700, 1240), free=True)]),
    clip('modo', 152.66, 154.8, [(152.66, 1100, 760, 1400), (153.6, 1300, 720, 1300), (154.1, 1290, 660, 1000), (154.8, 1300, 660, 860)], "I'm@152.72 the@152.96 black@153.18 ash@153.68 ketchum@154.08", cut_ok=N),
    clip('modo', 134.2, 135.57, [(134.2, 1300, 700, 1300), (134.55, 1650, 720, 1200), (135.28, 1400, 640, 1000), (135.57, 1250, 700, 1100)], 'I@134.33 love@134.57 the@134.84 USA@135.01', cut_ok=N),
    clip('modo', 135.57, 137.05, [(135.57, 1120, 720, 1240), (135.95, 990, 660, 1240), (136.1, 990, 660, 1240), (136.13, 2000, 640, 1100), (136.5, 1900, 640, 1060), (136.9, 1850, 660, 1060), (137.05, 1300, 700, 1200)], "and@135.60 I@135.73 don't@135.81 know@135.97 what@136.13 I'm@136.29 doing@136.53 here@136.85", cut_ok=N)],
    events=[*boom(2, 50.6, 3), dict(clip=3, at=94.35, flash='green', sfx='ding sfx.mp3', level=-3), dict(clip=5, at=76.95, flash='red'), dict(clip=5, at=76.93, sfx='fahhh sfx.mp3', level=-1), dict(clip=8, at=82.97, flash='green', sfx='kaching-sound-fx.mp3', level=0), *boom(9, 154.72, 3), dict(clip=11, at=137.0, flash='red'), dict(clip=11, at=136.98, sfx='vine-boom.mp3', level=4)])
# ------------------------------------------------ BYB, Trevor Lawrence
TC, TM, WI = (990, 550, 640), (990, 570, 820), (960, 540, 1080)
V['b7'] = dict(title='Davis Mills caught a *STRAY 😭🙏', seed=177, opening_sfx='akward sfx.mp3', camera_flash=[], music=dict(file='ts_pmo_loop.wav', start=0, level=-14), clips=[
    clip('king', 5.12, 7.0, [(960, 440, 860), (980, 400, 700)], 'all@5.19 hail@5.67 the@6.07 king@6.39'),
    clip('redeem', 30.15, 33.06, [(30.15, 690, 560, 960), (31.6, 760, 560, 860), (31.65, 975, 520, 820), (33.06, 975, 500, 620)], 'this@30.21 product@30.37 we@30.69 just@30.85 ripped@31.01 had@31.41 your@31.57 most@31.73 expensive@31.97 sale@32.53 ever@32.85', cut_ok='ever is over at 33.05, then the next question'),
    clip('mills', 0.0, 1.22, [(780, 520, 1000), (760, 500, 900)], 'that@0.02 is@0.23 crazy@0.55 though@0.90'),
    clip('mills', 1.86, 2.97, [(560, 430, 860), (560, 420, 760)], 'all@1.91 right@2.07 here@2.31 we@2.47 go@2.63'),
    clip('mills', 3.15, 4.02, [(560, 430, 860), (580, 440, 800)], 'red@3.19 wave@3.59'),
    clip('mills', 4.32, 5.1, [(700, 480, 900), (700, 480, 820)], 'nashon@4.34'),
    clip('mills', 5.1, 6.68, [(5.1, 560, 400, 760), (5.6, 560, 380, 640), (6.68, 560, 380, 560)], 'adam@5.12 davis@5.67 mills@6.23'),
    clip('mills', 7.04, 8.28, [(960, 330, 640), (960, 320, 440)], 'ew@7.10'),
    clip('mills', 8.92, 11.12, [(8.92, 560, 380, 640), (10.3, 560, 380, 600), (10.35, 900, 560, 820), (11.12, 900, 540, 700)], "he's@8.97 got@9.37 a@9.53 longer@9.69 neck@10.01 than@10.17 mike@10.33 glennon@10.57"),
    clip('mills', 11.15, 14.1, [(11.15, 780, 520, 1000), (11.6, 900, 560, 820), (13.1, 900, 540, 640), (14.1, 900, 520, 520)], 'you@11.21 know@11.29 it@11.45 trevor@11.69', voice_off=13.9)],
    events=[*good(1, 32.9, 'kaching-sound-fx.mp3', -4), dict(clip=6, at=6.6, flash='red'), dict(clip=6, at=6.58, sfx='vine-boom.mp3', level=2), dict(clip=9, at=12.25, flash='red'), dict(clip=9, at=12.23, sfx='vine-boom.mp3', level=2), dict(clip=9, at=12.28, sfx='fahhh sfx.mp3', level=-1), dict(clip=9, at=13.85, flash='green', sfx='rizz sfx.mp3', level=-3)])
V['b8'] = dict(title='Trevor found out who to *BLAME 😭🙏', seed=178, opening_sfx='akward sfx.mp3', camera_flash=[], music=dict(file='one_piece_mother_sea_even.wav', start=0, level=-10), clips=[
    clip('redeem', 0.08, 2.36, [(0.08, 690, 455, 900), (1.3, 700, 455, 800), (1.35, 975, 520, 820), (2.36, 975, 500, 640)], 'this@0.15 card@0.31 I@0.71 promise@0.79 you@1.03 20000$@1.19 yeah@2.07', cut_ok='yeah is over, the question starts'),
    clip('redeem', 2.36, 3.2, [(975, 520, 820), (975, 500, 700)], 'what@2.39 is@2.47 it@2.55 now@2.79'),
    clip('redeem', 3.68, 4.4, [(700, 530, 860), (700, 530, 780)], '200$@3.75'),
    clip('redeem', 4.65, 6.1, [(960, 520, 1060), (1100, 480, 860)], '500@4.71 bucks@5.30 maybe@5.75'),
    clip('redeem', 8.12, 9.84, [(975, 520, 820), (975, 480, 620)], 'why@8.15 do@8.23 you@8.39 have@8.55 to@8.63 redeem@8.71 it@9.11 and@9.19 get@9.27 it@9.35 here@9.51', cut_ok='here is over, because comes right after'),
    clip('redeem', 9.84, 13.45, [(9.84, 1400, 580, 820), (11.4, 1400, 560, 720), (11.45, 1180, 520, 860), (13.45, 1100, 500, 760)], 'because@9.87 sometimes@10.11 the@10.75 players@10.91 if@11.47 you@11.55 know@11.63 do@11.95 you@12.11 sign@12.27 like@12.67 on@12.83 time@13.07'),
    clip('redeem', 13.8, 14.8, [(975, 480, 620), (975, 470, 440)], 'I@13.87 see@14.09', voice_off=14.47, cut_ok='see is over at 14.47, then he laughs'),
    clip('redeem', 24.07, 26.56, [(24.07, 430, 600, 820), (25.5, 560, 560, 860), (25.55, 700, 530, 860), (26.56, 740, 524, 800)], 'so@24.11 then@24.27 people@24.59 actually@25.07 very@25.39 much@25.63 dislike@25.95 that@26.43', cut_ok='goes on in the next clip'),
    clip('redeem', 26.56, 27.13, [(740, 524, 800), (760, 520, 760)], 'in@26.59 the@26.72 hobby@26.84', gain=14, cut_ok='hobby is over at 27.12, said very quiet: louder'),
    clip('redeem', 27.13, 28.6, [(975, 480, 620), (975, 460, 400)], 'oh@27.20 really@27.47', voice_off=27.86)],
    events=[*good(0, 1.5, 'kaching-sound-fx.mp3', -4), dict(clip=3, at=5.0, flash='red'), dict(clip=3, at=5.0, sfx='fahhh sfx.mp3', level=-4, length=.9), *boom(6, 14.45, 3), dict(clip=6, at=14.47, flash='red'), dict(clip=9, at=27.88, popup='crying reading golden paper.jpeg', sfx='vine-boom.mp3', level=2)])
V['b9'] = dict(title="Trevor's jersey costs HOW *MUCH 😭🙏", seed=179, opening_sfx='ding sfx.mp3', camera_flash=[], music=dict(file='kai_loop.wav', start=0, level=-9),
    ranking=dict(up=True, titles={'1': '%Burrow', '2': '~Allen', '3': '*Lamar', '4': '^Trevor'}, clips=[.5, .5, .5, 1, 2, 3, 3, 3, 3, 4, 4]), clips=[
    clip('rig', 44.48, 46.98, [(360, 640, 720), (360, 660, 640)], 'number@44.55 one@44.87 pick@45.11 duval@45.51 inscribed@46.23', [b(44.5, 45.9, 'number one pick inscribed', T, 'rig', 42.45, (360, 640, 720), (360, 640, 620), free=True)]),
    clip('rig', 47.3, 50.2, [(47.3, 360, 620, 720), (49.4, 360, 640, 720), (50.2, 360, 620, 600)], 'the@47.35 325@47.59 dollar@49.2 jersey@49.59'),
    clip('rig', 50.64, 52.33, [(360, 660, 720), (340, 620, 600)], "you@50.71 know@50.95 it@51.19 doesn't@51.35 sound@51.59 like@51.83 that@51.99", cut_ok='that is over, the name starts'),
    clip('rig', 52.33, 53.35, [(360, 660, 720), (340, 620, 600)], 'burrow@52.39'),
    clip('rig', 53.75, 54.75, [(360, 660, 720), (340, 620, 600)], 'allen@53.83'),
    clip('rig', 55.2, 56.45, [(360, 660, 720), (360, 620, 600)], 'lamar@55.27'),
    clip('rig', 56.5, 57.9, [(360, 640, 720), (360, 600, 600)], 'I@56.63 saw@56.79 their@57.03 jersey@57.27'),
    clip('rig', 57.93, 59.1, [(360, 660, 720), (340, 640, 620)], 'it@57.99 was@58.15 at@58.31 lids@58.47'),
    clip('rig', 59.36, 60.85, [(360, 660, 720), (330, 640, 560)], '99@59.43 bucks@60.23'),
    clip('rig', 60.96, 63.2, [(360, 640, 720), (360, 620, 620)], 'trevor@61.03 325@61.91'),
    clip('rig', 64.2, 65.1, [(360, 680, 720), (360, 660, 600)], 'oh@64.31 my@64.55 god@64.71')],
    events=[*good(0, 46.3, 'ding sfx.mp3', -5, length=.5), *[dict(clip=c, at=t, sfx='pop-mouth-pop-bottle.mp3', level=-5) for c, t in ((3, 53.2), (4, 54.6), (5, 56.3))], dict(clip=8, at=60.75, flash='red'), *boom(8, 60.73, 2), dict(clip=9, at=62.3, popup='legendary golden scar.jpeg', sfx='kaching-sound-fx.mp3', level=-2)])
V['b10'] = dict(title='When the RICH friend tells *ONE *JOKE 😭🙏', seed=180, opening_sfx='akward sfx.mp3', camera_flash=[2], music=dict(file='say_goodbye_loop.wav', start=0, level=-14), clips=[
    clip('king', 0.15, 2.1, [(980, 440, 820), (980, 400, 680)], 'all@0.23 hail@0.87 the@1.27 king@1.51'),
    clip('king', 2.9, 4.65, [(980, 400, 680), (980, 360, 560)], 'all@2.95 hail@3.35 the@3.75 king@3.99'),
    clip('king', 7.6, 10.7, [(7.6, 1400, 540, 1040), (8.9, 1190, 540, 1080), (9.7, 1100, 540, 1000), (10.7, 1050, 600, 860)], ''),
    clip('king', 12.05, 13.74, [(12.05, 1100, 510, 1000), (12.8, 1120, 510, 960), (13.74, 1370, 400, 760)], 'boys@12.11 here@12.75 you@12.91 go@12.99 here@13.15 you@13.31 go@13.39'),
    clip('goat', 0.34, 1.98, [(430, 580, 860), (430, 560, 720)], 'but@0.39 I@0.47 want@0.55 to@0.63 ask@0.71 you@0.87 the@1.03 question@1.19 before@1.51'),
    clip('goat', 2.1, 3.9, [(2.1, 960, 540, 1080), (2.9, 960, 540, 1000), (2.95, 990, 570, 820), (3.9, 990, 550, 640)], 'who@2.15 is@2.39 your@2.63 NBA@2.79 goat@3.43'),
    clip('goat', 13.22, 15.0, [(990, 550, 640), (990, 540, 460)], 'gotta@13.29 be@13.69 matthew@13.77 dellavedova@14.17', gain=12, cut_ok='dellavedova is over, they scream'),
    clip('goat', 15.0, 17.3, [(15.0, 960, 540, 1080), (15.9, 960, 540, 1080), (15.93, 420, 480, 760), (16.6, 420, 480, 700), (16.63, 1560, 500, 800), (17.3, 1560, 500, 720)], ''),
    clip('goat', 17.3, 18.79, [(990, 570, 820), (990, 540, 560)], 'I@17.37 can@17.53 feel@17.77 the@18.01 tension@18.17')],
    events=[*boom(1, 4.55, 2), dict(clip=2, at=9.9, flash='green', sfx='anime-wow-sound-effect.mp3', level=0), *good(4, 1.85, 'ding sfx.mp3', -6, length=.5), dict(clip=7, at=15.02, popup='bg_delly.jpg', sfx='vine-boom.mp3', level=3), dict(clip=7, at=16.1, flash='red', sfx='fahhh sfx.mp3', level=0), dict(clip=8, at=18.3, flash='green', sfx='rizz sfx.mp3', level=-8)])
LISTEN = {'modo': '/dev/shm/dl/modo/a.wav'}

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
