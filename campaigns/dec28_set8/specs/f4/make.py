"""Streamer Half "Alt F4": python3 make.py OUTFOLDER -> spec.json + words.json (cut points measured with flow.piece, times = Sydeon's recording)"""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from flow import piece
W = lambda s: [(float(x.split('@')[1]), x.split('@')[0].replace('_', ' ')) for x in s.split()]
f = 'f4s'   # qj2.mkv = qj.mkv with the facecam of the 2nd part (from 29 s) moved from y 143 to y 468: ffmpeg split, crop=420:345:0:138, overlay=0:463:enable='gte(t,29)'
P = [piece(f, W("PRESS@37.08 ALT@37.45 F4@37.68 and@38.05 you@38.2 get@38.32 a@38.45 BONUS.@38.55"), [(0, 0)], limit=39.24),
     piece(f, W("How@1.9 do@2.06 I@2.16 pick@2.24 up@2.42 my@2.56 PETS?@2.72"), [(0, 0)], limit=5.0),
     piece(f, W("I@5.68 don't@5.78 know.@5.9 Maybe@6.28 you@6.46 have@6.64 to@6.78 CLICK@6.96 the@7.3 F4.@7.88"), [(0, 0)], limit=9.7),
     piece(f, W("F4?@10.08 Yeah,@11.38 ALT@11.56 F4.@11.72 Just@12.28 KIDDING.@12.48 No,@12.95 but@13.68 LITERALLY@13.85 F4.@14.3"), [(0, 0)], limit=15.2),
     piece(f, W("I@16.4 don't@16.52 TRUST@16.78 you.@17.0"), [(0, 0)], limit=17.5),
     piece(f, W("Wow,@32.2 that's@32.4 CRAZY,@32.58 you@32.76 weren't@32.98 KIDDING@33.26 when@33.6 you@33.82 said@34.1 F4.@34.26 I@34.6 thought@34.72 that@35.14 was@35.34 a...@35.54 I@36.45 know,@36.6 but@36.88 press@37.08 ALT@37.45 F4@37.68 and@38.05 you@38.2 get@38.32 a@38.45 BONUS.@38.55 OH!@39.28"), [(0, 0)], limit=40.9),
     piece(f, W("WAIT.@41.0 We@43.55 get@43.7 a@43.85 BONUS?@43.95"), [(0, 0)], limit=47.3)]
words = []; seen = set()
for p in P:
    w = p[5]
    for i, x in enumerate(w):
        if x[0] in seen: continue   # the hook line comes again at the end: every word only once in the list
        seen.add(x[0]); words.append([round(x[0], 3), round(min(w[i + 1][0] if i + 1 < len(w) else p[2] - .3, x[0] + .6), 3), x[1]])
S = '/tmp/claude-0/s/873993270388/scratchpad'; o = os.path.abspath(sys.argv[1])
json.dump(words, open(o + '/words.json', 'w'))
json.dump(dict(out='f4.mp4', assets=[S + '/res/fonts', S + '/res/sfx', S + '/res/songs', S + '/camp10/emoji', S + '/ipop', '/home/user/proj4/anims/capcut_nightview_sharpen', '/home/user/proj4/anims/capcut_popup_punch', '/home/user/proj4/.claude/skills/clean-cuts/scripts', o],
    split=960, audio='bottom', top=dict(file='qj2.mkv', crop=[22, 468, 378, 336], light=1.1, mirror=[2, 5]), bottom=dict(file='syd.mkv', crop=[40, 766, 353, 314], light=1.1, mirror=[1, 4]),
    segments=[[p[1], p[2], p[6]] for p in P], zooms=[dict(half='bottom', to=P[4][2], crop=[72, 790, 290, 258], **{'from': P[4][1]}), dict(half='top', to=39.2, crop=[55, 490, 312, 277], **{'from': 36.4}), dict(half='bottom', to=P[6][2], crop=[72, 790, 290, 258], **{'from': 42.0})],
    words='words.json', title=['%QuarterJade told Sydeon', 'to press *ALT *F4 {1f62d}'], caption_y=835, seed=55,
    music=dict(file='Subway Surfers.mp3', start=0, level=-11), opening_sfx='ding sfx.mp3', camera_flash=[1, 5], jumps=[2, 3, 4, 6],
    events=[dict(at=7.88, seg=2, flash='green', sfx='correct sfx.mp3', level=-4), dict(at=11.56, seg=3, sfx='windows-error-sound_9PcNR0C.mp3', level=-2), dict(at=17.1, seg=4, flash='purple', sfx='bell-miss.mp3', level=-2),
        dict(at=35.72, seg=5, popup='speed try not to laugh.jpeg', half='top', sfx='shock sfx.mp3', level=-4), dict(at=37.45, seg=5, flash='green', sfx='kaching-sound-fx.mp3', level=-4), dict(at=43.97, seg=6, flash='red', sfx='fahhh sfx.mp3', level=0, length=1.0)]), open(o + '/spec.json', 'w'), indent=1)
for p in P: print(p[1], p[2], p[6], ' '.join(x[1] for x in p[5]))
print(sum(p[2] - p[1] for p in P) / 1.05)
