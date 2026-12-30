"""Modo Rips set (Black Bars MEME Style). Times below are seconds of the campaign video, the builder turns them into seconds of the cut source files. python3 build.py -> 01.json 02.json in /dev/shm/dl/modo"""
import json
D = '/dev/shm/dl/modo/'; OFF = dict(sa=56, sb=69, sc=101.5)
FULL = (720, 720, 1440); CARD = (378, 650, 760)          # FULL = app panel + theater, CARD = only the card in the app panel
def clip(f, a, b, keys, words, **k):
    o = OFF[f]; W = [(t, w) for t, w in words]
    return dict(file=D + f + '.mp4', crop_keys=[[round(t - o, 3), *c] for t, c in keys], words=[[round(t - o, 3), round((W[i + 1][0] if i + 1 < len(W) and W[i + 1][0] - t < .75 else t + .5) - o, 3), w] for i, (t, w) in enumerate(W)], gamma=1.12, **{'in': round(a - o, 3), 'out': round(b - o, 3)}, **k)
def ev(f, c, at, **k): return dict(clip=c, at=round(at - OFF[f], 3), **k)
V1 = dict(out='01.mp4', title='He *LOST *IT over ^one ^card 😭', clips=[
    clip('sc', 101.75, 108.3, [(101.75, (1400, 720, 1440)), (102.2, (900, 720, 1400)), (102.6, (1200, 760, 1300)), (103.4, (1130, 750, 1250)), (104.6, (1090, 720, 1200)), (105.4, (1050, 760, 1150)), (106.0, (1180, 815, 1250)), (106.68, (1200, 805, 1270)), (106.69, FULL), (109, FULL)],
         [(101.77, "I'm"), (101.93, 'the'), (102.09, 'lucky'), (102.41, 'charm'), (103.81, 'spin'), (104.5, 'if'), (104.75, "it's"), (104.93, 'a'), (105.09, 'pikachu'), (105.97, "I'ma"), (106.33, 'lose'), (106.55, 'my'), (106.77, 'mind'), (107.69, 'spin')]),
    clip('sc', 111.3, 118.42, [(111.3, FULL), (113.5, FULL), (113.51, (378, 650, 800)), (114.2, CARD), (114.21, FULL), (115.7, FULL), (115.71, (1440, 755, 1370)), (118.42, (1410, 765, 1310))],
         [(115.38, 'exactly'), (116.1, 'what'), (116.36, 'i'), (116.53, 'wanted'), (117.55, 'i'), (117.79, 'wanted'), (118.2, 'that')]),
    clip('sc', 118.75, 123.05, [(118.75, (1500, 860, 1160)), (119.6, (1390, 870, 1140)), (120.5, (1340, 860, 1160)), (121, (1250, 700, 1350)), (123.1, (1250, 700, 1350))],
         [(118.9, 'i'), (119.33, 'love'), (119.85, 'this'), (120.23, 'game')])],
    speed=1.05, seed=11, opening_sfx='akward sfx.mp3', camera_flash=[2],
    events=[ev('sc', 0, 106.33, flash='red', sfx='shock sfx.mp3', level=-6), ev('sc', 1, 113.55, flash='green', sfx='kaching-sound-fx.mp3', level=-4), ev('sc', 2, 121.1, flash='purple', sfx='slap-sound-effect-funny-memes.mp3', level=-6)],
    music=dict(file='joyful - chess (slowed).mp3', start=2.0, level=-11))
V2 = dict(out='02.mp4', title='*NEVER let them rip ^cards 😭', clips=[
    clip('sa', 56.35, 61.85, [(56.35, FULL), (57.34, FULL), (57.35, (1600, 720, 1440)), (58.6, (1750, 720, 1440)), (58.61, FULL), (60.7, FULL), (60.71, (1550, 720, 1400)), (62, (1600, 720, 1350))], []),
    clip('sb', 69.3, 71.6, [(69.3, (1250, 740, 1400)), (70.2, (1330, 720, 1440)), (70.7, (1400, 720, 1440)), (71.1, (1000, 720, 1440)), (71.7, (990, 720, 1440))],
         [(69.31, "that's"), (69.67, 'paying'), (69.91, 'off'), (70.07, 'my'), (70.23, 'student'), (70.48, 'loans'), (70.8, 'right'), (71.03, 'after'), (71.27, 'this')]),
    clip('sb', 73.82, 77.12, [(73.8, (1330, 720, 1440)), (75.6, (1330, 720, 1400)), (77.2, (1280, 720, 1300))],
         [(73.88, 'if'), (74.0, 'we'), (74.13, 'hit'), (74.32, 'another'), (74.56, 'one'), (74.8, 'what'), (74.92, 'are'), (75.03, 'you'), (75.12, 'gonna'), (75.33, 'do'), (75.76, 'burn'), (76.15, 'down'), (76.4, 'the'), (76.56, 'city')]),
    clip('sb', 81.3, 88.0, [(81.3, FULL), (82.9, FULL), (82.91, (378, 650, 800)), (83.75, CARD), (83.76, FULL), (85.2, FULL), (85.21, (1500, 720, 1440)), (86.2, (1450, 720, 1440)), (86.21, (1380, 820, 1200)), (87.3, (1370, 820, 1200)), (88, (1310, 780, 1300))], [])],
    speed=1.05, seed=23, opening_sfx='ding sfx.mp3', camera_flash=[1, 3],
    events=[ev('sa', 0, 57.3, flash='green', sfx='kaching-sound-fx.mp3', level=-4), ev('sb', 2, 75.76, flash='red', sfx='fahhh sfx.mp3', level=-6), ev('sb', 3, 82.9, flash='green', sfx='ding sfx.mp3', level=-4)],
    music=dict(file='Ogryzek - AURA (PHONK).mp3', start=0, level=-11))
for v in (V1, V2):
    json.dump(v, open(D + v['out'][:2] + '.json', 'w'), ensure_ascii=False); print(v['out'], sum(c['out'] - c['in'] for c in v['clips']) / 1.05)
