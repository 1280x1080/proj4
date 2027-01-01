"""9 videos, 2027-01-01, VERSION 2 after the user's corrections: 3 Modo Rips (m7 to m9), 3 My Mini Pregnant Doll (d4 to d6), both Black Bars MEME Style, 3 XSHOT (x5 to x7), MOVING BLACK BARS MEME STYLE.  python3 build.py -> /dev/shm/n9/<name>/s.json
Rules of this version: captions only for words that are really said (two speech models), no typed words, no pauses, no purple, hit = red + vine-boom + fah.
Sources in /dev/shm/dl: modo/m.mp4 (2560x1440), mine/k/ = the user's doll folder, xs/k/ = the user's copy of the XSHOT pack. All 30 fps, keyframe every second. Times = seconds of the source."""
import json, os
OUT = '/dev/shm/n9/'; D = '/dev/shm/dl/'
S = lambda f: D + ('modo/m.mp4' if f == 'modo' else ('xs/k/' if f in 'hv1 rb53 obst cmq7dh'.split() else 'mine/k/') + f + '.mp4')
T, F, SW, IR, WA, RE = 'show the word', 'flashback', 'show what is meant', 'irony', 'who is watching', 'result'
def b(at, to, word, job, f, i, crop, end=None, **k): return dict(at=at, to=to, word=word, job=job, file=S(f), **{'in': i}, crop=list(crop), crop_end=list(end or (crop[0], crop[1], round(crop[2] * .94))), **k)
def clip(f, i, o, keys, words='', br=(), **k):
    W = [(float(x.rsplit('@', 1)[1]), x.rsplit('@', 1)[0]) for x in words.split()]
    return dict(file=S(f), **{'in': i, 'out': o}, crop_keys=[[t, *c] for t, c in keys], words=[[t, round(min(W[n + 1][0] if n + 1 < len(W) else 1e9, t + .7, o), 3), w] for n, (t, w) in enumerate(W)], broll=list(br), **k)
def hit(c, t, boom=0, fah=-4, **k): return [dict(clip=c, at=t, flash='red', **k), dict(clip=c, at=t, sfx='vine-boom.mp3', level=boom), dict(clip=c, at=t + .06, sfx='fahhh sfx.mp3', level=fah)]
V = {}; CARD = (378, 640, 760); BIG = (378, 590, 720); R = lambda x, y=720, z=1440: (x, y, z); O = lambda x, z=1400, y=720: (x, y, z)

# ------------------------------------------------ MODO. Only screaming, no words: 16.7 to 19.9, 33.85 to 36.9, 56.8 to 59.8, 82.3 to 84.25, 121.3 to 124.1, 129.8 to 132.3. Words nobody can make out (left out): 29.9 to 33.8, 36.9 to 39, 44.3 to 47.7, 84.3 to 88, 114.2 to 115.4
V['m7'] = dict(title='Guess the ^card before it %LANDS 👀', seed=91, opening_sfx='ding sfx.mp3', camera_flash=[3, 5], music=dict(file='joyful - chess (slowed).mp3', start=2.0, level=-8), gamma=1.25, clips=[
    clip('modo', 28.0, 29.75, [(28.0, O(1650, 1300, 790)), (29.75, O(1650, 1200, 800))], 'here@28.31 we@28.47 go@28.63 here@29.03 we@29.27 go@29.43'),
    clip('modo', 12.9, 14.2, [(12.9, CARD), (14.2, (378, 650, 700))], 'come@13.05 on@13.30 come@13.78 on@13.98'),
    clip('modo', 15.8, 19.95, [(15.8, O(1650)), (17.9, O(1700)), (18.5, O(1750)), (18.55, BIG), (19.25, (378, 580, 640)), (19.26, (1475, 760, 1250)), (19.95, (1475, 760, 1150))], 'come@15.82 on@15.98 come@16.45 on@16.62'),
    clip('modo', 10.6, 12.35, [(10.6, O(1750, 1420)), (12.35, O(1700, 1340))], 'spin@11.48 it@11.70'),
    clip('modo', 33.85, 36.95, [(33.85, O(1650, 1080, 900)), (34.5, O(1620, 1000, 900)), (34.55, CARD), (35.35, (378, 620, 700)), (35.45, BIG), (36.3, (378, 580, 640)), (36.95, (378, 580, 630))], '', [b(36.3, 36.95, '(how he looks)', RE, 'modo', 37.02, O(1475, 1440), O(1475, 1380), free=True)]),
    clip('modo', 111.9, 114.1, [(111.9, CARD), (112.75, (378, 660, 700)), (112.76, R(1500, 860, 1160)), (114.1, R(1480, 860, 1060))]),
    clip('modo', 115.42, 118.3, [(115.42, (1475, 700, 1440)), (118.3, (1420, 680, 1300))], 'exactly@115.47 what@116.11 I@116.36 wanted@116.53 I@117.55 wanted@117.75 that@118.05', [b(115.45, 116.1, 'exactly', RE, 'modo', 115.3, BIG, (378, 590, 650), free=True)])],
    events=[dict(clip=2, at=17.0, flash='green', sfx='ding sfx.mp3', level=-1), dict(clip=4, at=34.05, flash='green', sfx='correct sfx.mp3', level=-1), dict(clip=5, at=113.58, flash='green', sfx='kaching-sound-fx.mp3', level=-1)])
# loudness of the first 3 s after the card lands (RMS, dB): -10.0, -8.1, -7.6, -7.2, -6.0
V['m8'] = dict(title='Ranking the *LOUDEST card ^pulls 🔥', seed=92, opening_sfx='akward sfx.mp3', camera_flash=[1, 2, 3, 5], music=dict(file='MONTAGEM ALQUIMIA (SLOWED).mp3', start=0, level=-9), gamma=1.25,
    ranking=dict(titles={'1': 'graded ^10', '2': 'he got his *wish', '3': 'hands %up', '4': '~orange dancer', '5': '^popcorn rain'}, clips=[5, 4, 3, 2, 2, 1, 1]), clips=[
    clip('modo', 16.72, 19.6, [(16.72, O(1480)), (18.5, O(1500)), (18.55, O(900, 1440)), (19.1, O(1000, 1440)), (19.11, O(1600, 1440)), (19.6, O(1250, 1200, 760))]),
    clip('modo', 56.85, 59.75, [(56.85, O(1475)), (59.0, O(1475)), (59.75, O(1475))]),
    clip('modo', 82.35, 84.25, [(82.35, O(1480)), (84.25, O(1475, 1300))], '', [b(83.4, 84.25, '(hands up)', RE, 'modo', 84.72, O(1475, 1400), O(1460, 1340), free=True)]),
    clip('modo', 113.0, 114.1, [(113.0, R(1420, 860, 1160)), (114.1, R(1420, 860, 1080))]),
    clip('modo', 115.42, 118.3, [(115.42, (1475, 700, 1440)), (118.3, (1450, 690, 1330))], 'exactly@115.47 what@116.11 I@116.36 wanted@116.53 I@117.55 wanted@117.75 that@118.05'),
    clip('modo', 28.0, 29.75, [(28.0, O(1600, 1300, 790)), (29.75, O(1600, 1200, 800))], 'here@28.31 we@28.47 go@28.63 here@29.03 we@29.27 go@29.43'),
    clip('modo', 33.85, 36.95, [(33.85, O(1550, 1080, 900)), (34.6, O(1520, 1000, 900)), (35.4, O(1520, 1000, 900)), (35.45, (378, 640, 756)), (36.1, (378, 630, 700)), (36.95, (378, 630, 690))], '', [b(36.1, 36.95, '(how he looks)', RE, 'modo', 37.95, (1475, 720, 1440), (1480, 760, 1340), free=True)])],
    events=[dict(clip=0, at=17.0, flash='green', sfx='ding sfx.mp3', level=-1), dict(clip=1, at=57.35, flash='green', sfx='correct sfx.mp3', level=-1), dict(clip=3, at=113.58, flash='green', sfx='kaching-sound-fx.mp3', level=-1), dict(clip=6, at=34.05, flash='red'), dict(clip=6, at=34.05, sfx='vine-boom.mp3', level=5)])
V['m9'] = dict(title='Your ~popcorn is *NOT safe here 😭', seed=93, opening_sfx='ding sfx.mp3', camera_flash=[1, 3, 6], music=dict(file='ts_pmo_loop.wav', start=0, level=-8), gamma=1.25, clips=[
    clip('modo', 121.0, 122.05, [(121.0, (1500, 720, 1440)), (122.05, (1480, 700, 1250))]),
    clip('modo', 12.9, 14.2, [(12.9, O(1620)), (14.2, O(1650, 1300))], 'come@13.05 on@13.30 come@13.78 on@13.98'),
    clip('modo', 15.8, 18.05, [(15.8, O(1650)), (17.0, O(1700)), (18.05, O(1600, 1200, 680))], 'come@15.82 on@15.98 come@16.45 on@16.62'),
    clip('modo', 40.35, 43.7, [(40.35, (1250, 720, 1380)), (41.7, (1350, 700, 1200)), (42.5, (1300, 680, 1150)), (43.7, (1450, 700, 1080))], 'I@40.38 wanna@40.66 be@41.02 the@41.62 very@42.10 best@42.50', [b(42.78, 43.7, 'best', IR, 'modo', 44.95, (1450, 720, 1300), (1400, 740, 1150))]),
    clip('modo', 97.25, 99.55, [(97.25, O(1450)), (99.55, O(1250))], 'go@97.28 go@97.72 go@98.12 go@98.56 go@98.97 go@99.36'),
    clip('modo', 129.85, 132.15, [(129.85, O(1450, 1360, 760)), (130.8, O(1800, 1300, 760)), (132.15, O(1750, 1200))]),
    clip('modo', 118.9, 124.1, [(118.9, (1450, 760, 1360)), (120.7, (1450, 740, 1200)), (121.0, (1450, 720, 1440)), (122.6, (1480, 700, 1200)), (124.1, (1380, 660, 1150))], 'I@118.99 love@119.39 this@119.87 game@120.27')],
    events=[dict(clip=2, at=17.0, flash='green', sfx='kaching-sound-fx.mp3', level=-1, riser=1.9), *hit(5, 130.95, boom=5, fah=-20), *hit(6, 121.1, boom=5, fah=-1)])
V['m9']['events'] = [e for e in V['m9']['events'] if e.get('level') != -20]

# ------------------------------------------------ DOLL
V['d4'] = dict(title="Mom says ^YAY, dad says *NAY 😭", seed=94, opening_sfx='akward sfx.mp3', camera_flash=[1, 3], music=dict(file='@mistfulplays “sus” EXTENDED version ｜ start from 0.00.mp3', start=0, level=-11), clips=[
    clip('tap15141', 43.1, 46.72, [(43.1, (560, 700, 1080)), (44.6, (560, 700, 1040)), (44.66, (330, 420, 700)), (45.25, (330, 410, 660)), (45.27, (720, 680, 860)), (46.72, (740, 660, 760))], "so@43.16 you@43.40 don't@43.48 want@43.64 to@43.80 give@43.88 this@43.96 to@44.12 her@44.28 no@44.76 I@45.32 think@45.48 she's@45.64 going@45.96 to@46.04 love@46.12 it@46.28",
         [b(43.9, 44.62, 'give this', SW, 'i6357', 10.1, (540, 900, 1040)), b(45.5, 46.72, "she's going to love it", SW, 'savan', 26.35, (540, 960, 1000), (540, 940, 820))]),
    clip('tap15141', 38.4, 43.08, [(38.4, (330, 520, 900)), (40.2, (330, 480, 800)), (42.05, (330, 440, 720)), (42.7, (330, 420, 640)), (43.08, (330, 420, 620))], "I@38.44 mean@38.60 the@38.92 only@39.00 part@39.16 that's@39.40 the@39.64 same@39.80 is@39.96 that@40.12 you@40.20 cut@40.36 the@40.60 sack@40.76 thing@41.16 open@41.40 and@41.72 there's@41.96 water@42.12 everywhere@42.44 that's@42.76 it@43.00",
         [b(40.34, 41.7, 'cut the sack open', T, 'jen', 25.6, (540, 1000, 960))]),
    clip('tap15141', 48.5, 50.2, [(48.5, (620, 760, 1080)), (50.2, (700, 720, 860))], "can@48.60 you@48.68 settle@49.32 this@49.64 debate@49.80"),
    clip('tap15141', 56.48, 59.1, [(56.48, (560, 700, 1080)), (57.4, (560, 700, 1000)), (59.1, (600, 660, 860))], "I@56.52 have@56.76 to@56.92 decide@57.00 by@57.32 tomorrow@57.48 whether@57.80 or@58.04 not@58.12 we're@58.20 going@58.30 to@58.38 give@58.44 it@58.56 to@58.66 her@58.84",
         [b(56.76, 57.78, 'I have to decide', SW, 'i6371', .2, (540, 960, 1080)), b(58.28, 59.1, 'give it to her', SW, 'savan', 3.15, (540, 1000, 1080), (540, 980, 980))]),
    clip('tap15141', 67.68, 69.05, [(67.68, (740, 660, 900)), (68.5, (760, 640, 760)), (68.56, (330, 420, 700)), (69.05, (330, 410, 640))], "I@67.75 say@67.83 yay@68.07 no@68.63"),
    clip('tap15141', 69.07, 69.95, [(69.07, (600, 700, 1040)), (69.95, (600, 700, 960))], "he@69.11 says@69.27 nay@69.59"),
    clip('tap15141', 70.8, 72.05, [(70.8, (600, 700, 1000)), (72.05, (720, 660, 760))], "it's@70.87 up@71.11 to@71.27 you@71.35 folks@71.51")],
    events=[dict(clip=0, at=44.78, flash='red'), dict(clip=0, at=45.0, sfx='fahhh sfx.mp3', level=-10, length=.4), dict(clip=0, at=46.14, flash='green'), dict(clip=0, at=46.34, sfx='rizz sfx.mp3', level=-2), dict(clip=1, at=40.38, sfx='vine-boom.mp3', level=0),
            dict(clip=4, at=68.09, flash='green', sfx='ding sfx.mp3', level=-8, length=.45), dict(clip=5, at=69.61, flash='red'), dict(clip=5, at=69.8, sfx='fahhh sfx.mp3', level=-5, length=.9)])
V['d5'] = dict(title='Dad ^FIXED the pregnant doll 😭', seed=95, opening_sfx='ding sfx.mp3', camera_flash=[], music=dict(file='one_piece_mother_sea_even.wav', start=0, level=-10), clips=[
    clip('tap5751', 37.85, 42.42, [(37.85, (600, 960, 960)), (39.2, (660, 900, 840)), (39.7, (480, 1160, 760)), (41.05, (480, 1180, 660)), (41.1, (600, 940, 960)), (42.42, (700, 860, 760))], "my@37.91 only@38.16 problem@38.40 is@38.72 that@38.88 she@39.12 gets@39.27 skinny@39.77 right@40.48 away@40.73 and@41.12 I@41.20 feel@41.28 like@41.45 that's@41.60 not@41.84 realistic@42.01"),
    clip('tap5751', 46.7, 48.62, [(46.7, (600, 940, 960)), (48.62, (700, 860, 800))], "and@46.73 nobody@46.88 goes@47.28 back@47.52 to@47.60 what@47.77 they@47.84 were@48.01 before@48.24", [b(47.25, 48.2, 'back to before', IR, 'i6371', 3.1, (540, 660, 1000))]),
    clip('tap5751', 48.69, 51.0, [(48.69, (540, 1000, 1080)), (49.4, (540, 990, 1060)), (51.0, (560, 960, 1000))], "can@48.73 you@48.88 take@48.97 the@49.12 baby@49.20 out@49.45 put@49.92 the@50.09 belly@50.16 back@50.56 on@50.80",
         [b(49.15, 49.9, 'baby out', T, 'i6369', 2.0, (560, 960, 1000)), b(50.1, 51.0, 'belly back on', T, 'i6366', 11.3, (560, 900, 1060))]),
    clip('tap5751', 51.72, 52.5, [(51.72, (660, 880, 860)), (52.5, (680, 860, 780))], "yeah@51.77 you@52.16 can@52.24"),
    clip('tap5751', 55.15, 56.5, [(55.15, (540, 1000, 1080)), (56.5, (540, 990, 960))], "and@55.20 then@55.28 just@55.45 say@55.60 she's@55.77 you@56.24 know@56.38"),
    clip('tap5751', 57.68, 58.8, [(57.68, (380, 960, 760)), (58.8, (380, 960, 700))], "she's@57.70 got@57.92 some@58.05 baby@58.20 weight@58.42 on@58.64", [b(58.1, 58.8, 'baby weight', IR, 'pov', 1.9, (560, 1200, 940))]),
    clip('tap5751', 60.45, 61.74, [(60.45, (640, 920, 940)), (61.74, (700, 860, 740))], "let@60.47 us@60.63 know@60.71 what@60.87 you@61.03 think@61.11 in@61.27 the@61.35 comments@61.43")],
    events=[dict(clip=0, at=39.79, flash='red'), dict(clip=0, at=39.79, sfx='vine-boom.mp3', level=2), dict(clip=2, at=50.18, flash='green', sfx='ding sfx.mp3', level=-6), dict(clip=5, at=58.22, flash='green', sfx='rizz sfx.mp3', level=-4)])
V['d6'] = dict(title='His doll has *ZERO ^responsibility 😭', seed=96, opening_sfx='akward sfx.mp3', camera_flash=[2], music=dict(file='joyful - chess (slowed).mp3', start=2.0, level=-11), clips=[
    clip('tap8457', 26.72, 32.38, [(26.72, (640, 860, 1040)), (27.9, (780, 800, 860)), (28.2, (780, 800, 840)), (28.25, (400, 760, 800)), (29.1, (420, 760, 760)), (29.2, (560, 900, 1040)), (30.4, (440, 840, 860)), (32.38, (420, 820, 760))], "you@26.75 can@26.91 get@26.99 my@27.07 doll@27.31 anywhere@27.63 I@28.27 bet@28.43 you@28.59 can@28.75 my@29.23 doll@29.47 is@29.79 really@29.95 hard@30.11 to@30.27 find@30.43 right@30.59 now@30.75 because@30.91 so@31.15 many@31.39 people@31.63 want@31.87 it@32.11",
         [b(31.37, 32.38, 'so many people want it', T, 'savan', 20.9, (540, 1000, 1080), (560, 1000, 960))]),
    clip('tap4038', 36.08, 37.5, [(36.08, (540, 1020, 1060)), (37.5, (500, 960, 900))], "kids@36.11 actually@36.27 get@36.43 to@36.59 deliver@36.75 my@37.15 baby@37.31", [b(36.72, 37.5, 'deliver my baby', T, 'i6366', 5.9, (560, 880, 960))]),
    clip('tap4038', 43.28, 44.34, [(43.28, (760, 940, 900)), (44.34, (800, 920, 800))], "guess@43.31 what@43.47 she@43.63 doesn't@43.79 have@44.19"),
    clip('tap4038', 44.7, 46.48, [(44.7, (800, 920, 760)), (46.48, (820, 900, 640))], "responsibility@44.75"),
    clip('tap4038', 46.5, 48.5, [(46.5, (540, 980, 1060)), (48.5, (420, 940, 860))], "and@46.51 she@46.75 looks@46.99 just@47.55 like@47.87 it@48.27"),
    clip('tap4038', 48.97, 51.05, [(48.97, (700, 1180, 900)), (50.1, (720, 1240, 700)), (50.2, (600, 1000, 1040)), (51.05, (700, 960, 900))], "needs@48.99 her@49.39 other@49.55 shoe@49.79 though@50.03 where@50.27 did@50.43 the@50.51 shoe@50.67 go@50.91"),
    clip('tap4038', 51.12, 52.62, [(51.12, (560, 1000, 1060)), (52.62, (520, 960, 900))], "yeah@51.15 you@51.39 can't@51.47 even@51.63 keep@51.79 track@51.95 of@52.11 your@52.27 shoes@52.43"),
    clip('tap4038', 52.98, 55.34, [(52.98, (560, 1000, 1000)), (53.55, (560, 1000, 900)), (53.56, (440, 900, 1060)), (55.34, (420, 860, 840))], "here's@53.01 your@53.25 shoe@53.41 you@53.73 ain't@53.83 no@54.05 cinderella@54.19 girl@54.76", voice_off=55.02)],
    events=[dict(clip=0, at=28.77, flash='green', sfx='ding sfx.mp3', level=-8, length=.45), dict(clip=3, at=44.77, flash='red'), dict(clip=3, at=45.5, sfx='fahhh sfx.mp3', level=-6, length=.9), dict(clip=5, at=49.81, sfx='vine-boom.mp3', level=0), dict(clip=7, at=54.8, flash='red'), dict(clip=7, at=54.84, sfx='vine-boom.mp3', level=0)])

# ------------------------------------------------ XSHOT
X = dict(caption_keep=['XSHOT', '9.48', "don't", "it's", "they're", "I'm", "that's", "you're", "can't", "where's", "I've", "what's", "let's"], banned=['gun', 'guns', 'bullet', 'bullets', 'shoot', 'shoots', 'shooting'], must=['XSHOT'])
V['x5'] = dict(X, title="^Grandma gotta *chill 😭🙏", tag='^XSHOT', seed=97, opening_sfx='akward sfx.mp3', camera_flash=[3], music=dict(file='kai_loop.wav', start=0, level=-10), clips=[
    clip('hv1', 12.1, 13.22, [(12.1, (540, 900, 1080)), (13.22, (600, 940, 940))], "can@12.13 you@12.29 go@12.53 get@12.69 my@12.93"),
    clip('hv1', 13.47, 14.1, [(13.47, (600, 940, 860)), (14.1, (600, 940, 800))], "thing@13.49 first@13.85"),
    clip('hv1', 15.1, 16.12, [(15.1, (560, 920, 1040)), (16.12, (600, 940, 900))], "my@15.20 phone@15.41 over@15.73 there@15.89"),
    clip('hv1', 17.4, 19.2, [(17.4, (540, 900, 1080)), (19.2, (680, 840, 820))], "where's@17.43 it@17.73 at@17.81 I@18.05 can't@18.13 find@18.53 it@18.85"),
    clip('hv1', 19.55, 21.3, [(19.55, (540, 900, 1080)), (21.3, (620, 860, 900))]),
    clip('hv1', 22.95, 23.7, [(22.95, (700, 800, 800)), (23.7, (720, 790, 680))], "are@22.97 you@23.09 kidding@23.17 me@23.41"),
    clip('hv1', 42.6, 44.45, [(42.6, (420, 940, 920)), (43.7, (400, 940, 760))], "well@42.63 I@42.79 proved@42.95 that@43.19 it@43.35 works@43.48", [b(43.76, 44.45, '(it works)', F, 'hv1', 20.35, (700, 840, 760), (740, 820, 660))], voice_off=43.75)],
    events=[*hit(4, 19.68), dict(clip=6, at=43.78, flash='green'), dict(clip=6, at=43.78, sfx='vine-boom.mp3', level=5)])
V['x6'] = dict(X, title='Grandma wanted to *1v1 ^IRL 😭🙏', tag='^XSHOT', seed=98, opening_sfx='ding sfx.mp3', camera_flash=[1], music=dict(file='ts_pmo_loop.wav', start=0, level=-11), clips=[
    clip('rb53', 0.3, 2.05, [(0.3, (540, 1000, 1080)), (2.05, (480, 960, 860))], "I@0.39 love@0.55 the@0.71 Blitz@0.87 Hammer@1.43"),
    clip('rb53', 3.95, 6.87, [(3.95, (540, 980, 1080)), (5.6, (560, 900, 1040)), (6.3, (480, 860, 940)), (6.87, (480, 860, 760))], "what@5.67 are@5.83 you@5.99 doing@6.15 grandma@6.39"),
    clip('rb53', 7.93, 9.1, [(7.93, (680, 800, 960)), (8.6, (660, 800, 900)), (8.75, (540, 920, 1040)), (9.1, (440, 940, 900))], "okay@7.99 come@8.23 on@8.39 please@8.79"),
    clip('rb53', 17.86, 18.72, [(17.86, (700, 900, 900)), (18.45, (700, 900, 860)), (18.72, (560, 900, 900))], "okay@17.88 you@18.15 win@18.45"),
    clip('rb53', 19.5, 20.6, [(19.5, (680, 880, 920)), (20.2, (680, 880, 860))], "I@19.65 win@19.89", [b(19.84, 20.6, 'win', WA, 'rb53', 20.5, (700, 900, 900), (740, 880, 820), free=True)], voice_off=20.19, gain=8)],
    events=[dict(clip=1, at=6.62, flash='red'), dict(clip=1, at=6.8, sfx='vine-boom.mp3', level=2), dict(clip=4, at=20.16, flash='green', sfx='ding sfx.mp3', level=1)])
V['x7'] = dict(X, title='Watch who you call your *homie 😭🥀', seed=99, opening_sfx='ding sfx.mp3', camera_flash=[1, 4, 6], music=dict(file='one_piece_mother_sea_even.wav', start=0, level=-10), clips=[
    clip('obst', 0.0, 4.6, [(0, (560, 960, 1040)), (1.4, (500, 940, 900)), (2.4, (500, 940, 860)), (4.6, (540, 900, 900))], "whoever@0.0 can@0.31 complete@0.47 the@0.71 obstacle@0.79 course@1.19 the@1.51 fastest@1.59 gets@2.15 to@2.39 keep@2.47 the@2.63 XSHOT@2.79 Pro@3.35 Motorized@3.59 Thrasher@4.07", [b(3.35, 4.6, 'Motorized Thrasher', T, 'cmq7dh', 8.5, (540, 720, 1040))]),
    clip('obst', 8.0, 8.85, [(8.0, (540, 1000, 1080)), (8.85, (560, 1000, 980))], "here@8.12 he@8.31 goes@8.42"),
    clip('obst', 12.1, 13.5, [(12.1, (560, 1100, 1060)), (13.5, (620, 1020, 960))], "under@12.27 under@12.59 under@12.99"),
    clip('obst', 17.3, 19.45, [(17.3, (560, 960, 1000)), (18.4, (600, 940, 860)), (19.45, (560, 1000, 900))], "let's@17.39 go@17.79 9.48@18.51", [b(18.5, 19.45, '9.48', RE, 'obst', 19.85, (400, 1240, 560), free=True)]),
    clip('obst', 31.2, 33.0, [(31.2, (560, 1000, 1080)), (33.0, (600, 1060, 960))], "this@31.23 time@31.41 you@31.71 gotta@31.87 go@32.22"),
    clip('obst', 37.2, 41.25, [(37.2, (560, 1000, 1000)), (38.3, (620, 940, 1000)), (39.5, (660, 940, 900)), (39.6, (620, 860, 1000)), (41.25, (540, 860, 860))], "oh@37.35 oh@38.15 no@38.68 no@39.62 way@40.48", [b(38.75, 39.5, '9.94', RE, 'obst', 39.0, (340, 1290, 500), free=True)]),
    clip('obst', 41.75, 44.9, [(41.75, (540, 900, 1060)), (42.7, (560, 900, 940)), (43.1, (520, 920, 1000)), (44.9, (560, 940, 1000))], "alright@41.79 Dylan@42.11 you@42.59 win@42.67 psych@42.99")],
    events=[dict(clip=3, at=18.52, flash='green', sfx='correct sfx.mp3', level=-6), dict(clip=5, at=38.8, flash='red', sfx='fahhh sfx.mp3', level=-2), *hit(6, 43.42, boom=2, fah=-2)])

V['x6b'] = json.loads(json.dumps(V['x6'])); V['x6b']['music'] = dict(file='Fairy Spring - The Legend of Zelda The Wind Waker OST.mp3', start=0, level=-11)      # same video, song without phonk / brainrot: the campaign says 'no phonk/brainrot audios'
if __name__ == '__main__':
    for n, v in V.items():
        g = v.pop('gamma', None); os.makedirs(OUT + n, exist_ok=True)
        for c in v['clips']:
            if g: c['gamma'] = g; [x.setdefault('gamma', g) for x in c['broll']]
        json.dump(dict(v, out=n + '.mp4', speed=1.05), open(OUT + n + '/s.json', 'w'), ensure_ascii=False)
        print(n, round(sum(round((c['out'] - c['in']) / 1.05 * 30) for c in v['clips']) / 30, 1), 's', end=' | ')
