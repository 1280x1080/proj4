"""Streamer Half, set 11: python3 make.py fr OUTFOLDER -> spec.json + words.json
fr = "we're friends"  Sydeon VOD 1:36:28 to 1:36:58 (spec time = VOD - 5788.27 s). fr_s.mkv = Sydeon's facecam + sound, fr_b.mkv = Sydeon's game (floor breaks), QuarterJade's own recording while QuarterJade talks (shifted by 2.9 s, measured on the words)"""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from flow import piece
W = lambda s: [(float(x.split('@')[1]), x.split('@')[0]) for x in s.split()]
n = sys.argv[1]; o = os.path.abspath(sys.argv[2]); os.makedirs(o, exist_ok=True); p_ = lambda s, **k: piece(n, W(s), [(0, 0)], **k)
S = '/tmp/claude-0/s/873993270388/scratchpad'; A = '/home/user/proj4/'
SY = [8, 7, 350, 311]                                   # the whole facecam, 1080 x 960
if n == 'fr':
    P = [p_("should@3.43 I@3.67 SHOOT@3.83 them@4.07 or@4.23 just@4.31 shoot@4.47 the@4.63 HIGH@4.71 GROUND?@4.85 shoot@5.11 the@5.27 FLOOR,@5.35 shoot@5.59 the@5.91 FLOOR.@5.99 because@6.87 you@7.11 want@7.27 the@7.43 GLASS@7.83 underneath@8.23 them@8.63 to@8.79 BREAK.@8.95 but@9.83 DON'T@9.99 SHOOT@10.31 me@10.63 because@10.79 we're@11.03 FRIENDS,@11.27 okay?@11.75 you@12.95 SHOT!@13.11 she@13.59 LITERALLY@13.83 SHOT@14.39 ME!@14.71 no,@15.43 I@15.67 DIDN'T!@15.83 you@16.31 SHOT@16.47 my@16.79 FLOOR!@16.95", limit=17.62),
         p_("me?@18.95 no,@19.27 I@19.51 SHOOTED@19.59 the@19.91 GUY@19.99 ABOVE@20.15 you.@20.47", limit=20.9, mute=True),
         p_("and@25.11 I@25.35 did@25.51 NOT@25.67 shoot@25.83 you.@26.07", limit=26.38, s1=27.0)]
    X = dict(title=["%Sydeon said ^DON'T ^SHOOT ^ME", "because we're *FRIENDS {1f480}"], seed=83, music=dict(file='wtf_loop.wav', start=0, level=-11), opening_sfx='akward sfx.mp3', hook_flash=False, camera_flash=[], jumps=[1, 2],
        LOW=[(3.3, 5.05), (15.4, 16.2), (18.9, 20.7), (25.0, 26.4)], labels=[dict(seg=0, text='*Sydeon*', y=88, **{'from': 3.4, 'to': 4.9}), dict(seg=0, text='*QuarterJade*', y=1540, **{'from': 3.4, 'to': 5.1}), dict(seg=0, text='*1 second later: floor gone*', y=88, **{'from': 12.35, 'to': 13.95})],
        zooms=[dict(half='top', to=15.4, crop=[8, 14, 287, 255], **{'from': 14.3}), dict(half='bottom', to=27.0, crop=[66, 31, 886, 788], **{'from': 25.1})],
        events=[dict(at=9.99, seg=0, flash='green', sfx='ding sfx.mp3', level=-6), dict(at=14.39, seg=0, flash='red', sfx='fahhh sfx.mp3', level=-5, length=.9), dict(at=20.15, seg=1, flash='purple', sfx='bell-miss.mp3', level=-6), dict(at=26.3, seg=2, popup='an iq too high.jpeg', half='bottom', sfx='vine-boom.mp3', level=-6)])
words = []; seen = set()
for p in P:
    w = p[5]
    for i, x in enumerate(w):
        if x[0] in seen: continue
        seen.add(x[0]); words.append([round(x[0], 3), round(min(w[i + 1][0] if i + 1 < len(w) else p[2] - .3, x[0] + .6), 3), x[1]])
words = [w + ['low'] * any(a <= w[0] < b for a, b in X['LOW']) for w in words]; del X['LOW']   # who talks: the word stands in that half
words.sort(); json.dump(words, open(o + '/words.json', 'w'))
json.dump(dict(out=n + '.mp4', assets=[S + '/res/fonts', S + '/res/sfx', S + '/res/songs', S + '/camp10/emoji', S + '/ipop', A + 'anims/capcut_nightview_sharpen', A + 'anims/capcut_popup_punch', A + '.claude/skills/clean-cuts/scripts', o],
    split=960, caption_y=835, top=dict(file=n + '_s.mkv', crop=SY, light=1.25), bottom=dict(file=n + '_b.mkv', crop=[0, 0, 1080, 960], light=1.0), segments=[[p[1], p[2], p[6]] for p in P], words='words.json', **X), open(o + '/spec.json', 'w'), indent=1)
for p in P: print(p[1], p[2], p[6], ' '.join(x[1] for x in p[5]))
print('%.1f s' % (sum(p[2] - p[1] for p in P) / 1.05))
