"""Modo Rips, videos 03 and 04 (first two pulls). Same helpers as build.py, meme songs louder (-8) because the room screams all the time.  python3 build2.py"""
import json, build as B
B.OFF.update(sd=0, se=24); clip, ev, FULL, CARD, D = B.clip, B.ev, B.FULL, B.CARD, B.D
def say(t, s): return list(zip(t, s.split()))
SCENE = (1475, 720, 1440)          # only the theater, right of the app panel
V3 = dict(out='03.mp4', title='They dressed as %THIS ^card 😭', clips=[
    clip('sd', .45, 3.05, [(.45, (1000, 800, 1200)), (1, (900, 720, 1440)), (2, (1400, 800, 1250)), (3.1, (1300, 800, 1250))], []),
    clip('sd', 3.45, 5.45, [(3.45, (1700, 720, 1440)), (4, (1350, 720, 1440)), (4.6, (1450, 720, 1440)), (5.5, (1650, 720, 1440))], []),
    clip('sd', 9.75, 10.95, [(9.75, FULL), (9.94, FULL), (9.95, (378, 650, 740)), (10.5, (378, 645, 710)), (10.51, FULL), (11, FULL)], []),
    clip('sd', 12.85, 18.2, [(12.85, FULL), (17.05, FULL), (17.06, (378, 650, 800)), (17.7, CARD), (17.71, (1500, 720, 1440)), (18.3, (1500, 720, 1440))],
         say([12.91, 13.23, 13.71, 13.9], 'come on come on')),
    clip('sd', 18.5, 20.25, [(18.5, (378, 640, 780)), (19.25, (378, 625, 710)), (19.26, SCENE), (20.3, (1475, 740, 1400))], []),
    clip('sd', 20.3, 24.0, [(20.3, (1450, 720, 1440)), (20.8, (1430, 720, 1440)), (21.4, (1300, 720, 1440)), (22.0, (1150, 780, 1300)), (22.04, (1430, 800, 1250)), (22.8, (1600, 800, 1250)), (23.2, (1350, 780, 1250)), (23.6, (1100, 780, 1250)), (24, (1400, 800, 1250))], [])],
    speed=1.05, seed=51, opening_sfx='akward sfx.mp3', camera_flash=[2, 5],
    events=[ev('sd', 1, 3.75, flash='red', sfx='shock sfx.mp3', level=-6), ev('sd', 3, 17.07, flash='green', sfx='kaching-sound-fx.mp3', level=-4), ev('sd', 4, 18.62, sfx='ding sfx.mp3', level=-5)],
    music=dict(file='@mistfulplays “sus” EXTENDED version ｜ start from 0.00.mp3', start=0, level=-7))
V4 = dict(out='04.mp4', title='This theater is *NOT ~okay 😭', clips=[
    clip('se', 46.55, 47.78, [(46.55, (1400, 480, 900)), (46.8, (1480, 500, 900)), (47.2, (1480, 530, 900)), (47.8, (1470, 650, 900))], []),
    clip('se', 25.95, 27.4, [(25.95, (1400, 720, 1440)), (26.72, (1400, 720, 1440)), (26.73, FULL), (26.85, FULL), (26.86, (378, 650, 740)), (27.4, (378, 645, 710))], say([26.11, 26.69], 'spin it')),
    clip('se', 28.15, 29.85, [(28.15, FULL), (30, FULL)], say([28.27, 28.51, 28.62, 28.99, 29.23, 29.42], 'here we go here we go')),
    clip('se', 32.3, 34.95, [(32.3, FULL), (33.95, FULL), (33.96, (378, 650, 800)), (35, CARD)], []),
    clip('se', 35.42, 40.25, [(35.42, (378, 640, 780)), (36.35, (378, 625, 710)), (36.36, FULL), (37.0, FULL), (37.01, SCENE), (38.9, (1600, 720, 1440)), (39.6, (1650, 720, 1440)), (40.3, SCENE)], []),
    clip('se', 40.32, 44.55, [(40.32, (1100, 700, 1250)), (41.2, (1200, 700, 1200)), (42, (1030, 780, 1150)), (42.8, (1220, 740, 1200)), (43.6, (900, 740, 1250)), (44.6, (1050, 760, 1250))], [])],
    speed=1.05, seed=77, opening_sfx='ding sfx.mp3', camera_flash=[1, 5],
    events=[ev('se', 3, 33.97, flash='green', sfx='kaching-sound-fx.mp3', level=-4), ev('se', 4, 35.6, sfx='ding sfx.mp3', level=-5), ev('se', 4, 37.05, flash='red', sfx='fahhh sfx.mp3', level=-6)],
    music=dict(file='Subway Surfers.mp3', start=0, level=-8))
for v in (V3, V4):
    for c in v['clips']: c['gamma'] = 1.2
    n = v['out'][:2]; v['out'] = f'{D}r{n[1]}/{n}.mp4'; import os; os.makedirs(f'{D}r{n[1]}', exist_ok=True); json.dump(v, open(f'{D}r{n[1]}/s.json', 'w'), ensure_ascii=False); print(n, round(sum(c['out'] - c['in'] for c in v['clips']) / 1.05, 2))
