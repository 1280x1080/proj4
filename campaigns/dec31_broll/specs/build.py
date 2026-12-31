"""6 videos made with the b-roll-mastery skill (3 Modo Rips, 3 My Mini Pregnant Doll), Black Bars MEME Style.  python3 build.py -> /dev/shm/br/<name>/s.json
All times = seconds of the source files. b(at, to, word, job, file, in, crop): the picture leaves at `at`, the voice of the clip runs on."""
import json, os
OUT = '/dev/shm/br/'; K = '/dev/shm/dl/mine/k/'; MODO = '/dev/shm/dl/modo/m.mp4'
S = lambda f: MODO if f == 'modo' else K + f + '.mp4'          # iPhone HDR files are used as they are: with +40 % saturation a tone mapped copy gets too pink
T, F, BA, SW, IR, OT, WA, CO, RE = 'show the word', 'flashback', 'answer before the answer', 'show what is meant', 'irony', 'other faces', 'who is watching', 'count it out', 'result'
def b(at, to, word, job, f, i, crop, end=None, **k): return dict(at=at, to=to, word=word, job=job, file=S(f), **{'in': i}, crop=list(crop), crop_end=list(end or (crop[0], crop[1], round(crop[2] * .94))), **k)
def clip(f, i, o, keys, words='', br=(), **k):
    W = [(float(x.rsplit('@', 1)[1]), x.rsplit('@', 1)[0]) for x in words.split()]
    return dict(file=S(f), **{'in': i, 'out': o}, crop_keys=[[t, *c] for t, c in keys], words=[[t, round(min(W[n + 1][0] if n + 1 < len(W) else 1e9, t + .7, o), 3), w] for n, (t, w) in enumerate(W)], broll=list(br), **k)
FULL, CARD = (720, 720, 1440), (378, 640, 760); V = {}

# ---------------------------------------------------------------- DOLL
V['d1'] = dict(title='Dad was *NOT ^ready for this 😭', seed=61, opening_sfx='akward sfx.mp3', camera_flash=[1, 4], music=dict(file='joyful - chess (slowed).mp3', start=2.0, level=-11), clips=[
    clip('tap6861', 0.0, 1.32, [(0, (700, 990, 740)), (1.4, (740, 1000, 660))], "I'm@0.02 sorry@0.15 it@0.47 does@0.63 what@0.87",
         [b(.63, 1.32, 'does what', BA, 'coly', 17.2, (500, 1060, 900))]),
    clip('tap6861', 2.02, 3.62, [(2.02, (540, 560, 1080)), (3.7, (540, 560, 1040))], "she's@2.07 pregnant@2.55 right@3.19",
         [b(2.05, 3.17, 'pregnant', T, 'coly', 14.3, (540, 920, 1040))]),
    clip('tap6861', 15.2, 19.95, [(15.2, (380, 420, 760)), (17, (380, 420, 760)), (17.9, (350, 400, 700)), (19.9, (350, 400, 640))], "so@15.27 it@15.43 opens@15.59 up@15.99 and@16.63 then@16.71 the@16.87 baby@17.03 comes@17.43 out@17.67 and@17.91 it's@18.07 in@18.23 like@18.39 a@18.55 little@18.63 gel@18.87 sack@19.35",
         [b(15.57, 16.62, 'opens up', T, 'coly', 16.05, (560, 900, 900)), b(17.03, 18.05, 'baby comes out', T, 'jen', 23.95, (500, 980, 860)), b(18.62, 19.95, 'little gel sack', T, 'coly', 18.12, (560, 920, 900))]),
    clip('tap6861', 24.24, 27.08, [(24.24, (330, 400, 700)), (27.1, (300, 380, 560))], "and@24.27 then@24.36 you@24.52 can@24.59 flip@24.75 her@25.16 stomach@25.32 over@25.71 and@25.95 she's@26.11 skinny@26.36 again@26.75",
         [b(24.72, 25.98, 'flip', T, 'jen', 33.9, (540, 920, 880))]),
    clip('tap6861', 30.12, 31.02, [(30.12, (420, 440, 780)), (31.1, (400, 430, 720))], "who@30.20 is@30.36 this@30.59 for@30.75"),
    clip('tap6861', 32.2, 33.22, [(32.2, (640, 640, 880)), (33.3, (660, 650, 820))], "this@32.27 is@32.35 for@32.52 children@32.76"),
    clip('tap6861', 33.58, 37.45, [(33.58, (540, 560, 1080)), (34.7, (540, 560, 1080)), (34.72, (400, 440, 760)), (35.9, (390, 430, 720)), (36.08, (540, 560, 1080)), (36.5, (540, 560, 1080)), (36.51, (320, 400, 600)), (37.5, (310, 390, 540))], "that's@33.63 not@33.88 how@34.03 it@34.20 works@34.27 I@34.76 was@34.91 there@35.16 none@36.12 of@36.35 that@36.52 happened@36.76")],
    events=[dict(clip=2, at=17.05, flash='green', sfx='ding sfx.mp3', level=-6), dict(clip=6, at=36.54, flash='red', sfx='fahhh sfx.mp3', level=-6)])
V['d2'] = dict(title='Her doll ^vs *HIS doll 😭', seed=62, opening_sfx='ding sfx.mp3', camera_flash=[3], music=dict(file='@mistfulplays “sus” EXTENDED version ｜ start from 0.00.mp3', start=0, level=-10), clips=[
    clip('tap8098', 10.24, 13.98, [(10.24, (540, 700, 1080)), (12.5, (600, 700, 960)), (14, (600, 700, 940))], "my@10.31 doll@10.55 is@10.95 married@11.11 with@11.67 three@11.91 kids@12.23 and@12.55 a@12.71 fourth@12.87 on@13.19 the@13.35 way@13.51",
         [b(11.11, 12.5, 'married', T, 'i6371', 2.35, (540, 820, 1080)), b(12.87, 13.98, 'fourth on the way', T, 'i6366', .3, (560, 1060, 960))]),
    clip('tap8098', 16.74, 18.75, [(16.74, (540, 700, 1080)), (18.8, (540, 700, 1000))], "yeah@16.79 she@17.11 can@17.35 deliver@17.59 a@18.15 baby@18.31",
         [b(17.59, 18.75, 'deliver', T, 'latina', 29.6, (500, 640, 760))]),
    clip('tap8098', 18.98, 24.02, [(18.98, (600, 760, 960)), (20.7, (600, 760, 860)), (21.6, (560, 760, 1000)), (23.2, (540, 740, 960)), (24.1, (540, 640, 860))], "look@19.03 at@19.27 this@19.43 her@19.99 belly@20.23 comes@20.71 off@21.11 and@21.61 there's@21.93 the@22.32 baby@22.48 in@23.20 the@23.45 sack@23.68",
         [b(20.69, 21.6, 'comes off', T, 'i6366', 6.62, (560, 1060, 960))]),
    clip('tap7344', 24.88, 29.32, [(24.88, (540, 950, 1080)), (26.9, (540, 950, 1000)), (26.99, (600, 900, 940)), (28.2, (620, 900, 860)), (28.3, (560, 920, 1000)), (29.4, (600, 920, 900))], "look@24.93 now@25.50 she@25.66 can@25.89 be@25.98 skinny@26.14 again@26.61 skinny@27.09 again@27.57 yeah@27.98 is@28.38 that@28.54 how@28.70 it@28.86 works@28.93",
         [b(26.12, 27.0, 'skinny', T, 'jen', 36.0, (540, 900, 940))]),
    clip('tap8098', 24.26, 26.78, [(24.26, (540, 700, 1080)), (24.85, (540, 700, 1080)), (24.87, (800, 560, 560)), (25.72, (800, 560, 520)), (25.74, (540, 700, 1080)), (26.8, (580, 680, 960))], "my@24.32 doll@24.57 doesn't@24.89 do@25.12 that@25.29 yeah@25.77 no@26.09 kidding@26.25")],
    events=[dict(clip=2, at=23.68, flash='green', sfx='ding sfx.mp3', level=-6), dict(clip=4, at=24.91, flash='red', sfx='fahhh sfx.mp3', level=-6)])
V['d3'] = dict(title='She bought it for her *KIDS 😭', seed=63, opening_sfx='akward sfx.mp3', camera_flash=[3], music=dict(file='Fairy Spring - The Legend of Zelda The Wind Waker OST.mp3', start=0, level=-11), clips=[
    clip('tam6340', 1.8, 4.62, [(1.8, (540, 950, 1080)), (4.6, (560, 950, 900))], "I@1.83 bought@1.91 the@2.23 my@2.39 mini@2.63 baby@3.03 doll@3.35 that@3.75 is@3.83 pregnant@3.99",
         [b(3.33, 3.99, 'doll', T, 'coly', 8.0, (500, 900, 1000)), b(3.99, 4.62, 'pregnant', T, 'latina', 20.3, (530, 640, 620))]),
    clip('tam6340', 4.78, 9.62, [(4.78, (640, 430, 840)), (9.6, (640, 430, 780))], "and@4.79 then@4.95 she@5.11 gives@5.27 birth@5.59 to@5.91 the@6.07 baby@6.23 and@6.95 it@7.11 comes@7.27 out@7.59 in@7.75 like@7.99 this@8.15 little@8.31 gel@8.55 sack@9.03",
         [b(5.25, 6.12, 'gives birth', T, 'latina', 22.9, (560, 820, 900)), b(6.12, 7.25, 'baby', T, 'latina', 24.9, (540, 960, 760)), b(7.25, 8.5, 'comes out', T, 'latina', .7, (560, 1180, 960)), b(8.5, 9.62, 'gel sack', T, 'latina', 2.15, (700, 1260, 760))]),
    clip('tam6340', 14.05, 15.5, [(14.05, (640, 480, 860)), (15.5, (640, 480, 800))], "now@14.23 she's@14.39 got@14.63 a@14.79 baby@14.87",
         [b(14.6, 15.5, 'got a baby', RE, 'coly', 53.9, (540, 860, 900))]),
    clip('tam6340', 30.74, 34.68, [(30.74, (540, 760, 1080)), (32.25, (560, 700, 860)), (33.2, (580, 640, 620)), (34.7, (580, 640, 600))], "it@30.77 is@30.93 taking@31.09 all@31.57 of@31.89 my@32.12 self-control@32.28 to@32.92 not@33.09 open@33.24 it@33.48 up@33.65 and@33.80 do@33.97 it@34.12 myself@34.28",
         [b(33.22, 33.96, 'open it up', T, 'coly', 3.78, (540, 900, 1080)), b(33.96, 34.68, 'do it myself', T, 'coly', 9.9, (540, 800, 1080))]),
    clip('tam6340', 34.68, 39.4, [(34.68, (560, 700, 1040)), (36.3, (560, 700, 1000)), (37.9, (560, 700, 860)), (39.4, (560, 700, 860))], "because@34.69 I@34.92 wanted@35.09 it@35.33 for@35.48 my@35.65 girls@35.73 but@36.12 I@36.28 don't@36.37 think@36.52 I@36.69 can@36.77 wait@36.84 guys@37.16 I@37.41 think@37.48 it's@37.65 getting@37.80 open@37.97 tonight@38.20",
         [b(35.46, 36.28, 'my girls', T, 'kmart', 22.5, (540, 960, 1060)), b(37.8, 38.52, 'getting open', T, 'coly', 5.5, (540, 960, 1080)), b(38.52, 39.4, '(she did it)', RE, 'coly', 7.1, (540, 860, 1040), free=True)], voice_off=38.5)],
    events=[dict(clip=4, at=38.55, flash='green', sfx='ding sfx.mp3', level=-5)])

# ---------------------------------------------------------------- MODO
V['m1'] = dict(title='Unc has *NO ^idea where he is 😭', seed=71, opening_sfx='akward sfx.mp3', camera_flash=[1, 5], music=dict(file='wtf_loop.wav', start=0, level=-12), gamma=1.2, clips=[
    clip('modo', 135.6, 137.02, [(135.6, (1150, 720, 1300)), (136.1, (1000, 720, 1400)), (137.1, (1400, 720, 1440))], "I@135.71 don't@135.79 know@135.95 what@136.11 I'm@136.27 doing@136.51 here@136.83",
         [b(136.11, 137.02, 'what im doing here', SW, 'modo', 1.75, (1500, 800, 1250))]),
    clip('modo', 93.15, 94.6, [(93.15, (1000, 760, 1300)), (93.9, (1150, 780, 1300)), (94.6, (1400, 800, 1200))], "let's@93.15 do@93.31 it@93.47"),
    clip('modo', 91.0, 92.1, [(91.0, (1000, 700, 1300)), (92.1, (900, 700, 1200))]),
    clip('modo', 95.35, 97.05, [(95.35, (1320, 700, 1100)), (97.05, (1500, 720, 1100))], '', [b(96.3, 97.05, '(scream)', OT, 'modo', 140.15, (1540, 840, 1150))]),
    clip('modo', 79.25, 88.0, [(79.25, FULL), (82.9, FULL), (82.91, (378, 650, 800)), (83.75, CARD), (83.76, FULL), (84.95, FULL), (84.96, (1500, 720, 1440)), (86.2, (1450, 720, 1440)), (86.21, (1380, 820, 1200)), (87.3, (1370, 820, 1200)), (88, (1310, 780, 1300))], '',
         [b(80.3, 81.35, '(waiting)', WA, 'modo', 137.75, (1170, 760, 1200)), b(85.95, 86.75, '(scream)', OT, 'modo', 131.2, (1500, 760, 1200))]),
    clip('modo', 134.95, 137.02, [(134.95, (1500, 720, 1100)), (135.6, (1300, 720, 1200)), (136.0, (1150, 720, 1300)), (136.35, (1500, 720, 1440)), (137.1, (1560, 720, 1440))], "I@135.71 don't@135.79 know@135.95 what@136.11 I'm@136.27 doing@136.51 here@136.83")],
    events=[dict(clip=4, at=82.92, flash='green', sfx='kaching-sound-fx.mp3', level=-4)])          # no sound on his last line: it was covered
V['m2'] = dict(title="He's in *LOVE with this ^card 😭", seed=72, opening_sfx='ding sfx.mp3', camera_flash=[1, 4], music=dict(file='one_piece_mother_sea_even.wav', start=0, level=-8), gamma=1.2, clips=[
    clip('modo', 150.22, 152.45, [(150.22, (1350, 760, 1200)), (150.8, (1117, 700, 1200)), (151.7, (916, 720, 1100)), (152.45, (700, 740, 1050))], "we@150.31 love@150.47 you@150.63 mew@150.87 I@151.59 love@151.67 you@151.83 mew@151.99",
         [b(150.87, 151.57, 'mew', SW, 'modo', 115.6, (378, 625, 740))]),
    clip('modo', 108.7, 118.25, [(108.7, FULL), (113.5, FULL), (113.51, (378, 650, 800)), (114.2, CARD), (114.21, FULL), (115.7, FULL), (115.71, (1440, 755, 1370)), (118.25, (1410, 765, 1310))], "exactly@115.38 what@116.1 I@116.36 wanted@116.53 I@117.55 wanted@117.79",
         [b(109.5, 110.5, '(waiting)', WA, 'modo', 48.75, (1080, 720, 1150), free=True), b(111.7, 112.6, '(waiting)', WA, 'modo', 104.75, (1080, 640, 1150), free=True), b(116.53, 117.5, 'wanted', OT, 'modo', 88.1, (1000, 720, 1400))]),
    clip('modo', 40.45, 42.5, [(40.45, (1100, 640, 1150)), (42.5, (1200, 640, 1100))]),
    clip('modo', 63.36, 64.4, [(63.36, (1230, 760, 1200)), (63.8, (1200, 720, 1400)), (64.4, (1200, 720, 1400))]),
    clip('modo', 148.98, 150.24, [(148.98, (1480, 740, 1100)), (150.24, (1400, 760, 1000))], "we@149.11 all@149.27 love@149.43 you@149.75")],
    events=[dict(clip=1, at=113.55, flash='green', sfx='kaching-sound-fx.mp3', level=-4), dict(clip=4, at=149.45, flash='purple', sfx='rizz sfx.mp3', level=-6)])
V['m3'] = dict(title='^Watch the ~orange ^guy 😭', seed=73, opening_sfx='akward sfx.mp3', camera_flash=[1, 3, 5], music=dict(file='ts_pmo_loop.wav', start=0, level=-9), gamma=1.2, clips=[
    clip('modo', 22.08, 22.86, [(22.08, (1800, 720, 1440)), (22.5, (1550, 720, 1440)), (22.9, (1450, 720, 1440))], "did@22.15 you@22.31 see@22.47 that@22.63"),
    clip('modo', 54.95, 60.55, [(54.95, FULL), (57.25, FULL), (57.26, (1750, 720, 1440)), (58.6, (1840, 720, 1440)), (58.61, FULL), (60.6, FULL)], '', [b(55.65, 56.65, '(waiting)', WA, 'modo', 90.0, (1240, 700, 1250))]),
    clip('modo', 63.36, 64.4, [(63.36, (1250, 800, 1000)), (63.8, (1200, 720, 1300)), (64.4, (1180, 700, 1200))]),
    clip('modo', 65.26, 67.08, [(65.26, (1560, 720, 1440)), (66.4, (1330, 720, 1400)), (67.1, (1330, 720, 1300))]),
    clip('modo', 81.5, 84.8, [(81.5, FULL), (82.85, FULL), (82.86, (378, 640, 780)), (84.05, CARD), (84.06, (1800, 720, 1440)), (84.8, (1760, 720, 1440))]),
    clip('modo', 97.1, 99.95, [(97.1, (1250, 720, 1440)), (98.4, (1250, 720, 1440)), (99.2, (1050, 720, 1400)), (99.95, (1050, 760, 1300))], '', [b(98.55, 99.3, '(cheering)', OT, 'modo', 85.1, (1500, 720, 1440))]),
    clip('modo', 145.3, 146.05, [(145.3, (1430, 740, 1400)), (146.05, (1460, 740, 1250))])],
    events=[dict(clip=1, at=57.3, flash='green', sfx='kaching-sound-fx.mp3', level=-4), dict(clip=4, at=82.92, flash='green', sfx='ding sfx.mp3', level=-4), dict(clip=6, at=145.35, flash='purple', sfx='slap-sound-effect-funny-memes.mp3', level=-6)])
if __name__ == '__main__':
    for n, v in V.items():
        g = v.pop('gamma', None); os.makedirs(OUT + n, exist_ok=True)
        for c in v['clips']:
            if g: c['gamma'] = g; [x.setdefault('gamma', g) for x in c['broll']]
        json.dump(dict(v, out=n + '.mp4', speed=1.05), open(OUT + n + '/s.json', 'w'), ensure_ascii=False)
