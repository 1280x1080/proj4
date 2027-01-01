"""XSHOT V4, set 1 (MOVING BLACK BARS MEME STYLE + b-roll-mastery).  python3 build.py -> /dev/shm/xs/<name>/s.json, then the script in styles/moving_black_bars_meme renders it.
Sources (k/ = 1080x1920, 30 fps, keyframe every second): hd1 = Holdie vid 1, rb1 = XSHOT_ROBOX_GRANNYHOLDEN1, rb4 = ..HOLDEN4, a_10sec = Aydon-Xshot-10sec-Raw, c1c65e = copy_1C65E8C5, e7d = e7d8oob8, c6ij4o = 6ij4o0bv, c44e58 = copy_44E587F4.
All times = seconds of the source. b(at, to, word, job, file, in, crop): the picture leaves at `at`, the voice runs on."""
import json, os
OUT = '/dev/shm/xs/'; S = lambda f: f'/dev/shm/dl/xs/k/{f}.mp4'
T, F, BA, SW, IR, RE = 'show the word', 'flashback', 'answer before the answer', 'show what is meant', 'irony', 'result'
def b(at, to, word, job, f, i, crop, end=None, **k): return dict(at=at, to=to, word=word, job=job, file=S(f), **{'in': i}, crop=list(crop), crop_end=list(end or (crop[0], crop[1], round(crop[2] * .94))), **k)
def clip(f, i, o, keys, words='', br=(), **k):
    W = [(float(x.rsplit('@', 1)[1]), x.rsplit('@', 1)[0]) for x in words.split()]
    return dict(file=S(f), **{'in': i, 'out': o}, crop_keys=[[t, *c] for t, c in keys], words=[[t, round(min(W[n + 1][0] if n + 1 < len(W) else 1e9, t + .7, o), 3), w] for n, (t, w) in enumerate(W)], broll=list(br), **k)
RULES = dict(speed=1.05, caption_keep=['XSHOT', "don't", "it's", "they're", "I'm", "that's", "you're", "can't", "you've"], banned=['gun', 'guns', 'bullet', 'bullets', 'shoot', 'shoots', 'shooting'], must=['XSHOT'])
V = {}

# 1 granny finds his fingerprints on her blaster
V['g1'] = dict(title="He *TOUCHED grandma's ^XSHOT 😭", seed=81, opening_sfx='akward sfx.mp3', camera_flash=[2], music=dict(file='joyful - chess (slowed).mp3', start=2.0, level=-11), clips=[
    clip('hd1', 4.55, 10.42, [(4.55, (540, 940, 1080)), (5.6, (540, 920, 1080)), (6.2, (600, 880, 960)), (7.2, (600, 880, 960)), (7.6, (540, 900, 1060)), (8.8, (440, 900, 860)), (9.6, (420, 890, 820)), (10.42, (420, 890, 800))],
         "did@5.05 you@5.33 just@5.55 touch@5.74 my@5.98 XSHOT@6.15 uh@7.18 yeah@7.38 I@7.62 touched@7.70 one@7.94 of@8.06 your@8.14 blasters@8.30 I@8.80 was@8.88 just@9.06 oh@9.58 my@9.78 word@10.02",
         [b(7.70, 8.76, 'touched', F, 'hd1', .05, (440, 1330, 860), (400, 1380, 760))]),
    clip('hd1', 14.54, 23.9, [(14.54, (560, 800, 1040)), (15.8, (560, 800, 980)), (15.84, (540, 960, 1080)), (16.9, (560, 1010, 900)), (18.4, (600, 1000, 860)), (18.7, (540, 900, 1080)), (20.15, (540, 860, 1080)), (20.6, (660, 900, 830)), (21.5, (680, 880, 760)), (21.9, (600, 900, 960)), (22.6, (600, 900, 940)), (23.3, (540, 900, 1000)), (23.9, (480, 900, 960))],
         "Holden@14.57 you@15.17 have@15.33 got@15.53 your@15.77 fingerprints@16.01 all@16.89 over@17.13 it@17.41 what@17.87 do@18.02 you@18.1 mean@18.2 they're@18.53 blasters@18.81 they're@19.51 just@19.83 I@20.21 know@20.33 what@20.49 they@20.65 are@20.89 okay@21.77 take@22.2 your@22.55 hands@22.68 off@23.04 of@23.24 them@23.4",
         [b(18.81, 20.08, 'blasters', SW, 'c6ij4o', 15.05, (540, 760, 1060), (560, 700, 980))]),
    clip('hd1', 42.97, 47.7, [(42.97, (560, 960, 1040)), (44.9, (640, 900, 880)), (45.1, (640, 900, 880)), (45.35, (560, 920, 1040)), (46.6, (560, 940, 1040)), (47.7, (560, 980, 1020))],
         "can@42.98 I@43.05 just@43.15 use@43.33 it@43.50 please@43.74 one@44.14 time@44.45",
         [b(46.15, 47.1, 'Dart Storm', T, 'rb4', 24.3, (600, 1000, 1000), (640, 1040, 860), free=True)]),
    clip('hd1', 49.54, 51.55, [(49.54, (560, 960, 1040)), (51.55, (590, 940, 900))], "that's@49.56 your@49.80 answer@49.95 Holden@50.52 right@50.91 there@51.16")],
    events=[dict(clip=0, at=7.72, flash='red', sfx='fahhh sfx.mp3', level=-6), dict(clip=1, at=16.05, sfx='shock sfx.mp3', level=-8), dict(clip=2, at=45.25, flash='purple', sfx='slap-sound-effect-funny-memes.mp3', level=-4)])

# 2 granny plays the XSHOT game, feels him behind her, answers with the real blaster
V['g2'] = dict(title="^Never sneak up on %XSHOT grandma 😭", seed=82, opening_sfx='akward sfx.mp3', camera_flash=[1], music=dict(file='kai_loop.wav', start=0, level=-10), clips=[
    clip('rb1', 3.45, 10.1, [(3.45, (540, 980, 1080)), (4.0, (580, 950, 980)), (4.5, (540, 940, 1060)), (5.3, (500, 900, 1000)), (6.3, (560, 840, 1040)), (6.9, (600, 660, 980)), (7.4, (620, 760, 920)), (7.95, (540, 900, 1080)), (7.97, (500, 860, 900)), (8.8, (520, 880, 820)), (10.1, (540, 880, 700))],
         "what@5.87 are@5.97 you@6.11 doing@6.25 I@6.61 felt@6.69 you@6.97 behind@7.12 me@7.53"),
    clip('rb1', 11.5, 28.0, [(11.5, (400, 860, 940)), (12.1, (480, 820, 860)), (13.4, (480, 800, 800)), (14.9, (500, 800, 720)), (16.03, (500, 800, 720)), (16.04, (620, 900, 920)), (16.7, (640, 900, 880)), (17.0, (540, 940, 1080)), (19.26, (540, 940, 1080)), (19.27, (450, 920, 900)), (20.5, (440, 900, 760)), (20.9, (540, 960, 1080)), (22.1, (540, 960, 1080)), (22.7, (660, 620, 840)), (23.7, (640, 660, 780)), (24.1, (540, 800, 1060)), (24.7, (420, 860, 840)), (26.5, (460, 840, 720)), (26.8, (540, 820, 1040)), (27.15, (600, 700, 940)), (28.0, (620, 690, 760))],
         "that@11.60 was@11.80 a@12.0 warning@12.12 Holden@12.52 what@13.52 do@13.68 you@13.80 mean@13.92 a@14.08 warning@14.16 you@14.56 already@14.68 blasted@14.96 me@15.64 alright@19.0 Holden@19.68 pick@20.24 them@20.48 up@20.80 why@22.16 do@22.40 I@22.60 have@22.80 to@22.96 pick@23.12 them@23.36 up@23.68 because@24.44 you're@24.72 the@25.0 reason@25.12 they're@25.44 down@25.72 there@25.88 pick@26.32 them@26.56 up@26.76 what@27.20",
         [b(14.96, 15.95, 'blasted', F, 'rb1', 9.1, (540, 900, 800), (540, 900, 700)), b(17.35, 18.55, '(blasting)', IR, 'rb4', 11.75, (640, 1000, 800), (640, 1000, 680), free=True), b(25.44, 26.25, 'down there', SW, 'rb1', 21.72, (540, 1150, 1080), (540, 1180, 980))])],
    events=[dict(clip=0, at=8.9, flash='purple', sfx='slap-sound-effect-funny-memes.mp3', level=-5), dict(clip=1, at=12.14, sfx='vine-boom.mp3', level=-7, length=1.0), dict(clip=1, at=17.05, flash='red', sfx='fahhh sfx.mp3', level=-5), dict(clip=1, at=23.75, sfx='bell-miss.mp3', level=-9, length=.7)])

# 3 whoever goes over 10 seconds loses
C = lambda x, y, z=430: (x, y + round(z * .2), z)          # clock close: it stands above the captions
V['g3'] = dict(title='%XSHOT challenge: go over ^10 ^seconds and you *LOSE 😭', seed=83, opening_sfx='ding sfx.mp3', camera_flash=[1, 3, 4], music=dict(file='Subway Surfers.mp3', start=0, level=-11), clips=[
    clip('a_10sec', 0.0, 5.95, [(0, (540, 900, 1080)), (1.2, (540, 960, 1080)), (1.7, (540, 1120, 1080)), (4.43, (540, 1120, 1060)), (4.44, (560, 820, 1040)), (5.56, (600, 780, 940)), (5.57, (540, 1120, 1080)), (5.95, (540, 1120, 1080))],
         "don't@0.05 go@0.50 over@0.71 10@0.95 seconds@1.34 you@4.28 gonna@4.55 tap@4.79 it@5.19", [b(4.79, 5.55, 'tap it', SW, 'a_10sec', 4.79, C(490, 1189))]),
    clip('a_10sec', 8.42, 9.86, [(8.42, (540, 1120, 1080)), (9.86, (540, 1120, 980))]),          # "am I good?" after it is left out: auto captions hear a banned word
    clip('a_10sec', 10.78, 12.95, [(10.78, (540, 820, 1060)), (12.95, (580, 800, 900))], "I@11.11 think@11.27 we@11.51 have@11.59 a@11.75 good@11.83 amount@12.07 of@12.39 time@12.55", [b(11.83, 12.58, 'good amount of time', SW, 'a_10sec', 10.3, C(412, 1310))]),
    clip('a_10sec', 13.6, 22.95, [(13.6, (540, 1120, 1080)), (15.06, (540, 1120, 1000)), (15.07, (540, 840, 1040)), (16.02, (540, 840, 960)), (16.03, (540, 1000, 900)), (17.16, (540, 960, 800)), (17.17, (540, 820, 1040)), (19.09, (540, 820, 940)), (19.1, (540, 840, 1060)), (20.86, (540, 820, 960)), (20.87, (540, 1120, 1080)), (22.32, (540, 1120, 1000)), (22.33, (540, 840, 1040)), (22.95, (500, 800, 860))],
         "that's@16.0 gotta@16.36 be@16.65 over@16.82 no@17.35 and@19.15 yes@19.38 it's@19.80 an@20.05 XSHOT@20.20", [b(15.25, 16.0, '8 seconds', RE, 'a_10sec', 15.1, C(480, 1176), free=True), b(20.20, 20.86, 'XSHOT', T, 'c44e58', 14.0, (520, 740, 1000)), b(22.34, 22.95, '9 seconds', RE, 'a_10sec', 22.36, C(440, 1189), free=True)]),
    clip('a_10sec', 24.61, 30.44, [(24.61, (540, 1120, 1080)), (26.2, (540, 1100, 940)), (27.69, (540, 1100, 900)), (27.7, (540, 840, 1060)), (29.0, (560, 800, 940)), (30.44, (580, 790, 820))],
         "you@29.10 lose@29.22 you@29.54 went@29.72 over@29.94", [b(26.95, 27.69, '11 seconds', RE, 'a_10sec', 27.72, C(500, 1149), free=True)])],
    events=[dict(clip=0, at=4.81, flash='red', sfx='shock sfx.mp3', level=-6), dict(clip=2, at=11.85, flash='green', sfx='ding sfx.mp3', level=-9), dict(clip=3, at=22.36, sfx='sudden-suspense-sound-effect.mp3', level=-7, length=1.1), dict(clip=4, at=26.97, flash='red', sfx='fahhh sfx.mp3', level=-4)])
# 4 granny does not share her Dart Storm, then she has to dance
V['g4'] = dict(title="Grandma won't *SHARE her ^XSHOT %Dart %Storm 😭", seed=84, opening_sfx='akward sfx.mp3', camera_flash=[1, 2], music=dict(file='Fairy Spring - The Legend of Zelda The Wind Waker OST.mp3', start=0, level=-11), clips=[
    clip('mm', 0.0, 11.1, [(0, (540, 1000, 1080)), (1.0, (540, 1020, 1060)), (1.9, (560, 1020, 1000)), (3.4, (440, 1000, 860)), (4.7, (420, 960, 760)), (5.25, (420, 950, 740)), (5.4, (600, 980, 940)), (7.3, (620, 980, 820)), (7.5, (540, 1020, 1060)), (9.0, (540, 1020, 1000)), (9.8, (420, 980, 820)), (11.1, (400, 940, 700))],
         "grandma@0.0 this@0.39 is@0.48 insanity@0.63 I@1.19 really@1.35 love@1.51 the@1.67 new@1.75 XSHOT@1.91 Dart@2.55 Storm@2.87 well@3.43 I@3.67 do@3.75 too@3.91 but@4.15 it's@4.31 really@4.63 mine@4.79 you@5.35 mean@5.59 it's@5.75 really@5.91 yours@6.07 you're@6.47 not@6.63 going@6.71 to@6.79 share@6.87 you've@7.51 got@7.67 like@7.83 40@7.99 rounds@8.23 you@8.63 can@8.79 share@8.87 with@9.03 the@9.15 darts@9.27 I'll@9.83 let@9.99 you@10.07 use@10.23 it@10.39 occasionally@10.63",
         [b(1.91, 2.55, 'XSHOT', T, 'c1c65e', 3.5, (560, 1340, 980)), b(2.55, 3.38, 'Dart Storm', T, 'c1c65e', 12.42, (540, 960, 1080), (540, 900, 1000)), b(8.9, 9.78, 'share the darts', T, 'c1c65e', .75, (540, 900, 1080))]),
    clip('mm', 19.02, 23.1, [(19.02, (540, 1000, 1080)), (20.9, (540, 1000, 1000)), (21.0, (540, 1000, 1080)), (21.7, (440, 1000, 900)), (23.1, (400, 980, 760))],
         "there@19.1 you@19.34 go@19.50 you're@19.82 getting@20.06 better@20.38 faster@20.95 I'm@21.75 trying@21.99 grandma@22.47", [b(20.95, 21.72, 'faster', SW, 'c1c65e', 5.05, (600, 1000, 1000))]),
    clip('mm', 29.5, 35.5, [(29.5, (540, 1080, 1080)), (30.9, (500, 1060, 1000)), (31.3, (330, 965, 660)), (33.3, (320, 960, 610)), (33.5, (540, 1080, 1080)), (35.5, (480, 1060, 960))], "dance@29.75 grandma@30.31")],
    events=[dict(clip=0, at=4.82, flash='red', sfx='fahhh sfx.mp3', level=-6), dict(clip=1, at=20.97, sfx='shock sfx.mp3', level=-8), dict(clip=2, at=29.85, flash='green', sfx='ding sfx.mp3', level=-5)])
if __name__ == '__main__':
    for n, v in V.items(): os.makedirs(OUT + n, exist_ok=True); json.dump(dict(v, **RULES, out=n + '.mp4'), open(OUT + n + '/s.json', 'w'), ensure_ascii=False)
