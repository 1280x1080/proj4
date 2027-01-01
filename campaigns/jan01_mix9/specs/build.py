"""9 videos, 2027-01-01: 3 Modo Rips (m7 to m9), 3 My Mini Pregnant Doll (d4 to d6), both Black Bars MEME Style, 3 XSHOT (x5 to x7), MOVING BLACK BARS MEME STYLE.  python3 build.py -> /dev/shm/n9/<name>/s.json
Sources in /dev/shm/dl: modo/m.mp4 (2560x1440), mine/k/ = the user's doll folder, xs/k/ = the user's copy of the XSHOT pack. All 30 fps, keyframe every second. Times = seconds of the source."""
import json, os
OUT = '/dev/shm/n9/'; D = '/dev/shm/dl/'
S = lambda f: D + ('modo/m.mp4' if f == 'modo' else ('mine/k/' if f in 'tap5751 tap15141 i8008 i8008pp i6366 i6369 i6370 i6371 i6357 jen POVyourpregnan MyMini_MomBaby' else 'xs/k/') + f + '.mp4')
T, F, BA, SW, IR, OT, WA, RE = 'show the word', 'flashback', 'answer before the answer', 'show what is meant', 'irony', 'other faces', 'who is watching', 'result'
def b(at, to, word, job, f, i, crop, end=None, **k): return dict(at=at, to=to, word=word, job=job, file=S(f), **{'in': i}, crop=list(crop), crop_end=list(end or (crop[0], crop[1], round(crop[2] * .94))), **k)
def clip(f, i, o, keys, words='', br=(), **k):
    W = [(float(x.rsplit('@', 1)[1]), x.rsplit('@', 1)[0]) for x in words.split()]
    return dict(file=S(f), **{'in': i, 'out': o}, crop_keys=[[t, *c] for t, c in keys], words=[[t, round(min(W[n + 1][0] if n + 1 < len(W) else 1e9, t + k.get('hold', .7), o), 3), w] for n, (t, w) in enumerate(W)], broll=list(br), **{a: c for a, c in k.items() if a != 'hold'})
# i8008pp = second 1.55 to 2.5 of i8008, forwards and backwards, three times: real push-ups
def sil(f, i, dur, crop, end, speed=1.0, words=()):       # silent studio clip: dur = seconds in the finished video, speed = how fast the picture runs, words = (second in this clip, word)
    w = [[i + a * 1.05, i + (words[n + 1][0] if n + 1 < len(words) else dur) * 1.05, t] for n, (a, t) in enumerate(words)]
    return dict(file=S(f), **{'in': i, 'out': round(i + dur * 1.05, 3)}, crop=list(crop), crop_end=list(end), speed=speed, words=w, broll=[])
V = {}; FULL = (720, 720, 1440); CARD = (378, 640, 760); BIG = (378, 590, 720); R = lambda x, y=720, z=1440: (x, y, z)
kw = lambda t, *w: ' '.join(f'{x}@{t + .3 * n:.2f}' for n, x in enumerate(w))

# ------------------------------------------------ MODO: new formats, the film is the same one
V['m7'] = dict(title='Guess the ^card before it %LANDS 👀', seed=91, opening_sfx='ding sfx.mp3', camera_flash=[1, 2], music=dict(file='joyful - chess (slowed).mp3', start=2.0, level=-8), gamma=1.2, clips=[
    clip('modo', 14.0, 19.95, [(14.0, CARD), (15.3, (378, 660, 700)), (15.31, R(1650)), (17.9, R(1700)), (18.5, R(1750)), (18.55, BIG), (19.25, (378, 580, 640)), (19.26, (1250, 760, 1250)), (19.95, (1230, 760, 1050))], 'which@14.06 card@14.4 is@14.75 it@15.0 3@15.95 2@16.3 1@16.62'),
    clip('modo', 31.9, 37.0, [(31.9, CARD), (33.0, (378, 660, 700)), (33.01, R(1650, 900, 1080)), (34.5, R(1620, 900, 1000)), (34.55, CARD), (35.35, (378, 620, 700)), (35.45, BIG), (36.3, (378, 580, 640)), (36.31, R(1560)), (36.95, R(1500)), (37.0, R(1500))], 'harder@31.96 one@32.4 3@33.05 2@33.4 1@33.72'),
    clip('modo', 110.9, 117.25, [(110.9, CARD), (112.2, (378, 660, 700)), (112.21, R(1500, 860, 1160)), (114.2, R(1450, 860, 1080)), (114.25, CARD), (114.85, (378, 620, 720)), (114.95, BIG), (115.45, (378, 590, 640)), (115.46, (1440, 755, 1370)), (117.25, (1500, 740, 1150))], 'last@110.96 one@111.3 3@112.5 2@112.85 1@113.2 exactly@115.47 what@116.11 I@116.36 wanted@116.53')],
    events=[dict(clip=0, at=17.0, flash='green', sfx='ding sfx.mp3', level=-4), dict(clip=1, at=34.05, flash='green', sfx='correct sfx.mp3', level=-5), dict(clip=2, at=113.58, flash='green', sfx='kaching-sound-fx.mp3', level=-4)] + [dict(clip=c, at=t, sfx='pop_7e9Is8L.mp3', level=-7) for c, t in ((0, 15.95), (0, 16.3), (0, 16.62), (1, 33.05), (1, 33.4), (1, 33.72), (2, 112.5), (2, 112.85), (2, 113.2))])
# loudness of the first 3 s after the card lands (RMS, dB): Pikachu -10.0, Alakazam -8.1, Gengar -7.6, Mew -7.2, Haunter -6.0
V['m8'] = dict(title='Ranking the *LOUDEST card ^pulls 🔥', seed=92, opening_sfx='akward sfx.mp3', camera_flash=[1, 2, 3, 4], music=dict(file='MONTAGEM ALQUIMIA (SLOWED).mp3', start=0, level=-9), gamma=1.2, clips=[
    clip('modo', 16.45, 19.6, [(16.45, R(1700)), (18.5, R(1750)), (18.55, BIG), (19.1, (378, 580, 640)), (19.11, R(1500)), (19.6, (1250, 760, 1200))], '#5@16.5', hold=1.6),
    clip('modo', 56.75, 59.75, [(56.75, R(1700)), (57.9, R(1750)), (59.0, R(1550)), (59.75, R(1500))], '#4@56.8', hold=1.6),
    clip('modo', 82.35, 85.75, [(82.35, R(1650)), (83.8, R(1700)), (83.85, BIG), (84.4, BIG), (84.7, (378, 580, 660)), (84.71, R(1700)), (85.75, R(1650, 720, 1300))], '#3@82.4', hold=1.6),
    clip('modo', 112.95, 116.3, [(112.95, R(1450, 860, 1160)), (114.15, R(1450, 860, 1080)), (114.2, CARD), (114.85, (378, 620, 720)), (114.95, BIG), (115.45, (378, 590, 640)), (115.46, (1440, 755, 1370)), (116.3, (1480, 740, 1200))], '#2@113.0', hold=1.6),
    clip('modo', 33.35, 38.0, [(33.35, R(1650, 900, 1080)), (34.5, R(1620, 900, 1000)), (34.55, CARD), (35.35, (378, 620, 700)), (35.45, BIG), (36.25, (378, 580, 640)), (36.26, R(1560)), (36.95, R(1500)), (37.0, (1300, 720, 1440)), (38.0, (1350, 720, 1300))], '#1@33.4', hold=1.9)],
    events=[dict(clip=0, at=17.0, sfx='ding sfx.mp3', level=-5), dict(clip=1, at=57.35, flash='green', sfx='correct sfx.mp3', level=-5), dict(clip=3, at=113.58, flash='green', sfx='kaching-sound-fx.mp3', level=-5), dict(clip=4, at=34.05, flash='red', sfx='vine-boom.mp3', level=-3, length=1.2)])
V['m9'] = dict(title='Your ~popcorn is *NOT safe here 😭', seed=93, opening_sfx='akward sfx.mp3', camera_flash=[1, 5], music=dict(file='Let Me Know on Melodica - Meme Sound Effect [l-YqEViY_xE].mp3', start=0, level=-8), gamma=1.2, clips=[
    clip('modo', 121.0, 122.05, [(121.0, (1500, 720, 1440)), (122.05, (1480, 700, 1250))]),
    clip('modo', 15.2, 18.1, [(15.2, CARD), (15.95, (378, 660, 700)), (15.96, R(1650)), (17.0, R(1700)), (18.1, R(1600, 640, 1200))], 'watch@15.9 the@16.2 popcorn@16.4'),
    clip('modo', 70.1, 72.7, [(70.1, R(1400)), (71.4, R(1400)), (71.41, R(1750)), (72.7, R(1700, 720, 1300))], 'student@70.17 loans@70.49 right@70.81 after@70.97 me@71.21'),
    clip('modo', 97.45, 99.5, [(97.45, R(1450)), (99.5, R(1250))]),
    clip('modo', 129.85, 132.15, [(129.85, R(1450, 760, 1360)), (130.8, R(1800, 760, 1300)), (132.15, R(1750, 720, 1200))]),
    clip('modo', 118.9, 124.1, [(118.9, (1450, 760, 1360)), (120.7, (1450, 740, 1200)), (121.0, (1450, 720, 1440)), (122.6, (1480, 700, 1200)), (124.1, (1380, 660, 1150))], 'I@118.99 love@119.39 this@119.87 game@120.27')],
    events=[dict(clip=1, at=17.0, flash='green', sfx='kaching-sound-fx.mp3', level=-4), dict(clip=2, at=71.0, sfx='pop_7e9Is8L.mp3', level=-4), dict(clip=4, at=130.95, flash='purple', sfx='slap-sound-effect-funny-memes.mp3', level=-5), dict(clip=5, at=121.1, flash='red', sfx='fahhh sfx.mp3', level=-4)])

# ------------------------------------------------ DOLL
V['d4'] = dict(title="Mom says ^YAY, dad says *NAY 😭", seed=94, opening_sfx='akward sfx.mp3', camera_flash=[2, 4], music=dict(file='@mistfulplays “sus” EXTENDED version ｜ start from 0.00.mp3', start=0, level=-11), clips=[
    clip('tap15141', 43.1, 46.85, [(43.1, (560, 700, 1080)), (44.6, (560, 700, 1040)), (44.66, (330, 420, 700)), (45.25, (330, 410, 660)), (45.27, (720, 680, 860)), (46.85, (740, 660, 760))], "so@43.16 you@43.40 don't@43.48 want@43.64 to@43.80 give@43.88 this@43.96 to@44.12 her@44.28 no@44.76 I@45.32 think@45.48 she's@45.64 going@45.96 to@46.04 love@46.12 it@46.28",
         [b(43.9, 44.62, 'give this', SW, 'i6357', 10.1, (540, 900, 1040))]),
    clip('tap15141', 38.4, 43.1, [(38.4, (330, 520, 900)), (40.2, (330, 480, 800)), (42.05, (330, 440, 720)), (42.7, (330, 420, 640)), (43.1, (330, 420, 620))], "I@38.44 mean@38.60 the@38.92 only@39.00 part@39.16 that's@39.40 the@39.64 same@39.80 is@39.96 that@40.12 you@40.20 cut@40.36 the@40.60 sack@40.76 thing@41.16 open@41.40 and@41.72 there's@41.96 water@42.12 everywhere@42.44 that's@42.76 it@43.00",
         [b(40.34, 41.7, 'cut the sack open', T, 'jen', 25.6, (540, 1000, 960))]),
    clip('tap15141', 48.5, 50.35, [(48.5, (620, 760, 1080)), (50.35, (700, 720, 860))], "can@48.60 you@48.68 settle@49.32 this@49.64 debate@49.80"),
    clip('tap15141', 56.45, 59.2, [(56.45, (560, 700, 1080)), (57.4, (560, 700, 1000)), (59.2, (600, 660, 860))], "I@56.52 have@56.76 to@56.92 decide@57.00 by@57.32 tomorrow@57.48 whether@57.80 or@58.04 not@58.12 we're@58.20 going@58.30 to@58.38 give@58.44 it@58.56 to@58.66 her@58.84",
         [b(58.0, 58.84, 'give it to her', T, 'i6371', .2, (540, 960, 1080))]),
    clip('tap15141', 67.65, 72.1, [(67.65, (740, 660, 900)), (68.5, (760, 640, 760)), (68.56, (330, 420, 700)), (69.05, (330, 410, 640)), (69.07, (600, 700, 1040)), (70.6, (600, 700, 1000)), (72.1, (720, 660, 760))], "I@67.75 say@67.83 yay@68.07 no@68.63 he@69.11 says@69.27 nay@69.59 it's@70.87 up@71.11 to@71.27 you@71.35 folks@71.51")],
    events=[dict(clip=0, at=44.78, flash='red'), dict(clip=0, at=45.0, sfx='fahhh sfx.mp3', level=-10, length=.45), dict(clip=1, at=42.14, sfx='pop-mouth-pop-bottle.mp3', level=-7), dict(clip=4, at=68.09, flash='green', sfx='ding sfx.mp3', level=-8, length=.45), dict(clip=4, at=69.61, flash='red'), dict(clip=4, at=69.95, sfx='fahhh sfx.mp3', level=-5, length=.9)])
V['d5'] = dict(title='Dad ^FIXED the pregnant doll 😭', seed=95, opening_sfx='ding sfx.mp3', camera_flash=[2], music=dict(file='joyful - chess (slowed).mp3', start=2.0, level=-11), clips=[
    clip('tap5751', 37.85, 42.45, [(37.85, (600, 960, 960)), (39.2, (660, 900, 840)), (39.7, (480, 1160, 760)), (41.05, (480, 1180, 660)), (41.1, (600, 940, 960)), (42.45, (700, 860, 760))], "my@37.91 only@38.16 problem@38.40 is@38.72 that@38.88 she@39.12 gets@39.27 skinny@39.77 right@40.48 away@40.73 and@41.12 I@41.20 feel@41.28 like@41.45 that's@41.60 not@41.84 realistic@42.01"),
    clip('tap5751', 46.7, 48.68, [(46.7, (600, 940, 960)), (48.68, (700, 860, 800))], "and@46.73 nobody@46.88 goes@47.28 back@47.52 to@47.60 what@47.77 they@47.84 were@48.01 before@48.24", [b(47.25, 48.2, 'back to before', IR, 'i6371', 3.1, (540, 660, 1000))]),
    clip('tap5751', 48.69, 52.55, [(48.69, (540, 1000, 1080)), (49.4, (540, 990, 1060)), (51.1, (560, 960, 1000)), (51.7, (660, 880, 840)), (52.55, (680, 860, 780))], "can@48.73 you@48.88 take@48.97 the@49.12 baby@49.20 out@49.45 put@49.92 the@50.09 belly@50.16 back@50.56 on@50.80 yeah@51.77 you@52.16 can@52.24",
         [b(49.15, 49.9, 'baby out', T, 'i6369', 2.0, (560, 960, 1000)), b(50.1, 51.15, 'belly back on', T, 'i6366', 11.3, (560, 900, 1060))]),
    clip('tap5751', 55.15, 59.98, [(55.15, (540, 1000, 1080)), (56.4, (540, 990, 1000)), (57.6, (380, 960, 760)), (58.2, (380, 960, 740)), (58.9, (560, 980, 1040)), (59.98, (600, 940, 900))], "and@55.20 then@55.28 just@55.45 say@55.60 she's@55.77 you@56.24 know@56.41 she's@57.69 got@57.92 some@58.09 baby@58.24 weight@58.48 on@58.73 just@58.97 say@59.12 it@59.28 that@59.45 way@59.60",
         [b(58.22, 58.95, 'baby weight', IR, 'POVyourpregnan', 1.9, (560, 1200, 940))]),
    clip('tap5751', 60.3, 62.4, [(60.3, (640, 920, 900)), (62.4, (700, 860, 740))], "let@60.39 us@60.63 know@60.71 what@60.87 you@61.03 think@61.11 in@61.27 the@61.35 comments@61.43 we@61.75 can't@61.83 decide@62.07")],
    events=[dict(clip=0, at=39.79, flash='red', sfx='shock sfx.mp3', level=-7), dict(clip=2, at=50.18, flash='green', sfx='ding sfx.mp3', level=-6), dict(clip=3, at=58.26, flash='purple', sfx='slap-sound-effect-funny-memes.mp3', level=-6)])
V['d6'] = dict(title='She did ^push-ups at *9 *MONTHS 😭', seed=96, opening_sfx='akward sfx.mp3', camera_flash=[3, 6, 7], music=dict(file='aura_even.wav', start=0, level=-1), clips=[
    sil('i8008pp', 0.0, 2.9, (540, 1000, 1080), (560, 1020, 960), 1.3, [(.15, 'rep'), (.55, '1'), (1.55, 'rep'), (1.95, '2')]),
    sil('i8008', .2, 1.2, (690, 960, 560), (690, 980, 500), 1.0, [(0.05, '9'), (.35, 'months'), (.7, 'pregnant')]),
    sil('POVyourpregnan', 2.95, 1.1, (540, 1260, 1080), (540, 1260, 1000), 1.0, [(0.05, 'leg'), (.5, 'day')]),
    sil('i6366', .3, 2.0, (560, 880, 1000), (560, 860, 800), 1.3, [(.1, 'then'), (.6, 'her'), (1.0, 'belly'), (1.45, 'opens')]),
    sil('i6366', 5.6, 1.7, (560, 880, 900), (560, 860, 760), 1.3, [(.1, 'fastest'), (.75, 'birth'), (1.2, 'ever')]),
    sil('i6369', 2.0, 1.7, (560, 980, 1000), (560, 960, 840), 1.2, [(.1, 'hello'), (.7, 'baby')]),
    sil('i6369', 13.2, 2.4, (560, 900, 1080), (560, 920, 960), 6.0, [(.1, 'bunny'), (.8, 'towel'), (1.5, 'on')]),
    sil('i6371', 2.6, 2.3, (540, 700, 1080), (540, 760, 980), 1.0, [(.1, 'skinny'), (.8, 'again')]),
    sil('i8008pp', 0.0, 1.5, (560, 1000, 1000), (560, 1020, 940), 1.3, [(.1, 'back'), (.5, 'to'), (.8, 'training')])],
    events=[dict(clip=1, at=.3, sfx='rizz sfx.mp3', level=-5), dict(clip=4, at=6.75, flash='green', sfx='pop-mouth-pop-bottle.mp3', level=-3), dict(clip=5, at=2.75, sfx='ding sfx.mp3', level=-5), dict(clip=7, at=2.75, flash='purple', sfx='anime-wow-sound-effect.mp3', level=-5)])

# ------------------------------------------------ XSHOT
X = dict(caption_keep=['XSHOT', "don't", "it's", "they're", "I'm", "that's", "you're", "can't", "where's", "I've", "what's", "let's"], banned=['gun', 'guns', 'bullet', 'bullets', 'shoot', 'shoots', 'shooting'], must=['XSHOT'])
V['x5'] = dict(X, title="Grandma's ^XSHOT %phone trick 😭", seed=97, opening_sfx='akward sfx.mp3', camera_flash=[1], music=dict(file='kai_loop.wav', start=0, level=-10), clips=[
    clip('hv1', 12.05, 24.8, [(12.05, (540, 900, 1080)), (13.4, (600, 940, 900)), (14.2, (560, 900, 1040)), (15.2, (600, 940, 860)), (16.1, (540, 900, 1040)), (16.2, (540, 900, 1080)), (18.0, (620, 860, 920)), (19.5, (660, 840, 820)), (19.6, (540, 900, 1080)), (21.7, (540, 900, 1040)), (22.5, (700, 800, 780)), (23.6, (720, 790, 700)), (23.65, (420, 940, 840)), (24.8, (400, 940, 780))],
         "can@12.13 you@12.29 go@12.53 get@12.69 my@12.93 thing@13.49 first@13.89 what@14.29 do@14.45 you@14.53 want@14.61 me@14.69 to@14.77 get@14.93 my@15.25 phone@15.41 over@15.73 there@15.89 your@16.29 phone@16.53 yeah@17.09 where's@17.41 it@17.73 at@17.81 I@18.05 can't@18.13 find@18.53 it@18.85 that@21.81 was@21.97 a@22.21 trick@22.37 are@22.93 you@23.09 kidding@23.17 me@23.41 that@23.73 was@23.89 just@23.97 a@24.13 trick@24.29",
         [b(20.25, 21.25, '(blasting)', T, 'e7d', .35, (560, 980, 1040), (560, 1040, 900), free=True, gamma=1.3)]),
    clip('hv1', 25.35, 30.3, [(25.35, (620, 860, 940)), (27.5, (700, 800, 780)), (27.65, (420, 940, 900)), (28.9, (420, 940, 820)), (28.95, (700, 820, 860)), (30.3, (740, 800, 660))],
         "then@25.39 where's@25.95 your@26.19 phone@26.27 is@26.75 your@26.83 phone@26.91 on@27.15 you@27.31 I@27.71 want@27.79 to@28.03 show@28.11 you@28.19 how@28.35 it@28.51 works@28.59 yeah@28.99 I've@29.15 got@29.31 my@29.39 phone@29.55 in@29.71 my@29.87 pocket@29.95",
         [b(28.3, 28.95, 'how it works', SW, 'hv2', 6.0, (560, 940, 1040))]),
    clip('hv1', 42.5, 45.5, [(42.5, (420, 940, 920)), (44.5, (400, 940, 780)), (44.6, (620, 860, 960)), (45.5, (700, 820, 800))], "well@42.63 I@42.79 proved@42.95 that@43.19 it@43.35 worked@43.51 well@43.83 right@44.39 yeah@45.03", [b(42.95, 43.85, 'proved it worked', F, 'hv1', 19.85, (760, 760, 700), (740, 760, 620))])],
    events=[dict(clip=0, at=19.75, flash='purple', sfx='slap-sound-effect-funny-memes.mp3', level=-4), dict(clip=0, at=22.39, sfx='vine-boom.mp3', level=-7, length=1.0), dict(clip=1, at=29.97, flash='red', sfx='fahhh sfx.mp3', level=-6)])
V['x6'] = dict(X, title='Grandma is *TOO competitive with ^XSHOT 😭', seed=98, opening_sfx='ding sfx.mp3', camera_flash=[1, 2], music=dict(file='The Legend of Zelda Ocarina of Time Title Theme 近藤浩治 [Koji Kondo].mp3', start=0, level=-15), clips=[
    clip('rb53', 0.25, 2.3, [(0.25, (540, 1000, 1080)), (2.3, (480, 960, 860))], "I@0.39 love@0.55 the@0.71 Blitz@0.87 Hammer@1.43"),
    clip('rb53', 3.75, 9.5, [(3.75, (540, 980, 1080)), (5.6, (560, 960, 1040)), (6.5, (440, 900, 900)), (7.15, (500, 900, 860)), (7.4, (640, 820, 1000)), (8.5, (660, 780, 880)), (8.7, (540, 920, 1080)), (9.5, (420, 940, 840))], "what@5.67 are@5.83 you@5.99 doing@6.15 grandma@6.39 okay@7.99 come@8.23 on@8.39 please@8.79"),
    clip('rb53', 17.2, 20.4, [(17.2, (700, 900, 900)), (18.6, (700, 900, 900)), (18.9, (400, 900, 860)), (19.5, (420, 880, 760)), (19.7, (640, 880, 920)), (20.4, (740, 840, 760))], "okay@17.81 you@18.29 win@18.45 you@18.93 win@19.01 I@19.65 win@19.89"),
    clip('rb53', 22.45, 28.62, [(22.45, (400, 860, 860)), (23.4, (390, 840, 700)), (23.75, (760, 880, 860)), (25.9, (780, 840, 680)), (26.3, (400, 900, 940)), (27.2, (420, 900, 940)), (27.5, (700, 900, 960)), (28.62, (600, 900, 900))], "you're@22.53 too@22.77 competitive@23.01 if@24.29 you@24.37 want@24.45 to@24.53 win@24.61 you're@24.93 going@25.17 to@25.25 be@25.33 competitive@25.57 one@26.69 more@26.93 for@27.09 good@27.25 measure@27.41",
         [b(25.55, 26.5, 'competitive', T, 'rb0', 6.42, (560, 1130, 1060), (580, 1140, 920))])],
    events=[dict(clip=1, at=4.9, sfx='metal-gear-solid-alert-sound-effect.mp3', level=-8, length=.7), dict(clip=2, at=18.47, flash='green', sfx='ding sfx.mp3', level=-10, length=.4), dict(clip=3, at=23.5, sfx='shock sfx.mp3', level=-8, length=.7), dict(clip=3, at=27.44, flash='red'), dict(clip=3, at=27.85, sfx='fahhh sfx.mp3', level=-5)])
V['x7'] = dict(X, title='Fastest one ^KEEPS the %XSHOT blaster 👀', seed=99, opening_sfx='ding sfx.mp3', camera_flash=[1, 4, 6], music=dict(file='Subway Surfers.mp3', start=0, level=-11), clips=[
    clip('obst', 0.0, 4.65, [(0, (560, 960, 1040)), (1.4, (500, 940, 900)), (2.4, (500, 940, 860)), (4.65, (540, 900, 900))], "whoever@0.0 can@0.31 complete@0.47 the@0.71 obstacle@0.79 course@1.19 the@1.51 fastest@1.59 gets@2.15 to@2.39 keep@2.47 the@2.63 XSHOT@2.79 Pro@3.35 Motorized@3.59 Thrasher@4.07", [b(3.35, 4.62, 'Motorized Thrasher', T, 'cmq7dh', 8.5, (540, 720, 1040))]),
    clip('obst', 8.3, 9.75, [(8.3, (540, 1000, 1080)), (9.75, (560, 1000, 980))]),
    clip('obst', 12.1, 14.2, [(12.1, (560, 1100, 1060)), (14.2, (620, 1000, 960))], "under@12.27 under@12.59 under@12.99"),
    clip('obst', 17.2, 19.6, [(17.2, (560, 960, 1000)), (18.4, (600, 940, 860)), (19.3, (560, 1000, 900)), (19.6, (560, 1000, 900))], "let's@17.39 go@17.79", [b(18.5, 19.5, '9.48', RE, 'obst', 19.85, (400, 1240, 560), free=True)]),
    clip('obst', 31.2, 33.3, [(31.2, (560, 1000, 1080)), (33.3, (600, 1060, 960))]),
    clip('obst', 37.0, 41.5, [(37.0, (560, 1000, 1000)), (38.3, (620, 940, 1000)), (39.5, (660, 940, 900)), (39.6, (620, 860, 1000)), (41.5, (540, 860, 860))], "no@40.35 way@40.51", [b(38.75, 39.5, '9.94', RE, 'obst', 39.0, (340, 1290, 500), free=True)]),
    clip('obst', 41.72, 44.95, [(41.72, (540, 900, 1060)), (42.7, (560, 900, 940)), (43.1, (520, 920, 1000)), (44.95, (560, 940, 1000))], "alright@41.79 Dylan@42.11 you@42.59 win@42.67 psych@42.99")],
    events=[dict(clip=0, at=2.81, flash='green', sfx='ding sfx.mp3', level=-6), dict(clip=3, at=18.52, sfx='correct sfx.mp3', level=-6), dict(clip=5, at=38.8, flash='red', sfx='fahhh sfx.mp3', level=-5), dict(clip=6, at=43.02, flash='purple'), dict(clip=6, at=43.5, sfx='slap-sound-effect-funny-memes.mp3', level=-4)])

if __name__ == '__main__':
    for n, v in V.items():
        g = v.pop('gamma', None); os.makedirs(OUT + n, exist_ok=True)
        for c in v['clips']:
            if g: c['gamma'] = g; [x.setdefault('gamma', g) for x in c['broll']]
        json.dump(dict(v, out=n + '.mp4', speed=1.05), open(OUT + n + '/s.json', 'w'), ensure_ascii=False)
        print(n, round(sum(round((c['out'] - c['in']) / 1.05 * 30) for c in v['clips']) / 30, 1), 's')
