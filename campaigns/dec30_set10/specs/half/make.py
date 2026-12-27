"""Streamer Half, set 10 (one generator for all three): python3 make.py f4|xm|si OUTFOLDER -> spec.json + words.json
f4 = "ALT + F4"      Sydeon VOD 2:03:24 to 2:03:43 and 2:22:43 to 2:22:57, bottom = Sydeon's game while she talks about it, QuarterJade, at the end Masayoshi (own recording)
xm = "his only one"  Sydeon VOD 0:48:29 to 0:48:34 and 0:51:24 to 0:51:52, bottom = Sydeon's game while she tells it, then QuarterJade ("dude, you bullied a kid": lips checked frame by frame)
si = "rich sister"   Sydeon VOD 1:26:04 to 1:26:38 and 1:30:52 to 1:31:29, bottom = Masayoshi (he asks, own recording), then QuarterJade
The two recordings are cut and synced once (sh/NAME/NAME_s.mkv = Sydeon + sound, NAME_b.mkv = the bottom half, always the person who talks or the game), so the offset in the spec is 0."""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from flow import piece
W = lambda s: [(float(x.split('@')[1]), x.split('@')[0]) for x in s.split()]
n = sys.argv[1]; o = os.path.abspath(sys.argv[2]); os.makedirs(o, exist_ok=True); p_ = lambda s, **k: piece(n, W(s), [(0, 0)], **k)
S = '/tmp/claude-0/s/873993270388/scratchpad'; A = '/home/user/proj4/'
SY = [8, 7, 350, 311]                                   # the whole facecam, 1080 x 960
if n == 'f4':
    P = [p_("how@1.41 do@1.47 I@1.74 pick@1.80 up@1.92 my@2.20 PETS?@2.30"),
         p_("I@5.25 don't@5.31 know.@5.37 maybe@5.77 you@6.01 have@6.30 to@6.47 click@6.57 the@6.81 F4?@7.71"),
         p_("yeah,@10.97 ALT@11.02 F4.@11.35 just@11.80 KIDDING.@11.91", limit=12.81),
         p_("I@15.92 DON'T@16.03 TRUST@16.45 you.@16.67", limit=17.45),
         p_("WOW,@23.52 that's@23.73 CRAZY.@24.03 you@24.45 weren't@24.50 KIDDING@24.71 when@25.34 you@25.56 said@25.62 F4.@25.96 I@26.52 thought@26.64 that@26.70 was@26.86 a...@27.04 oh,@28.05 I@28.11 KNOW.@28.17 but@28.41 press@28.88 ALT@29.03 F4@29.48 and@29.69 you@29.77 get@29.85 a@29.98 BONUS.@30.28 uh@30.82 huh.@31.0"),
         p_("wait,@35.10 we@35.21 get@35.28 a@35.45 BONUS?@35.53", s1=37.35)]
    X = dict(title=['%Sydeon asked for help', 'QuarterJade said ^ALT ^+ ^F4 {1f480}'], seed=71, music=dict(file='james doakes dexter meme [kIte0CuJZ5E] start from 0.00.mp3', start=0, level=-11), opening_sfx='akward sfx.mp3',
        hook_flash=False, camera_flash=[4], jumps=[1, 2, 3, 5],
        LOW=[(5.0, 14.5), (28.0, 30.7), (35.0, 36.2)], labels=[dict(seg=0, text='*Sydeon*', y=88, **{'from': 1.4, 'to': 3.0}), dict(seg=1, text='*QuarterJade*', y=1540, **{'from': 5.25, 'to': 7.0}), dict(seg=2, text='*ALT + F4 closes the game*', y=88, **{'from': 10.9, 'to': 12.6}), dict(seg=4, text='*19 minutes later*', y=88, **{'from': 23.0, 'to': 24.9}), dict(seg=5, text='*new victim unlocked*', y=1540, **{'from': 35.0, 'to': 37.3})],
        zooms=[dict(half='bottom', to=12.2, crop=[54, 6, 886, 788], **{'from': 10.95}), dict(half='top', to=17.1, crop=[6, 28, 287, 255], **{'from': 15.9}), dict(half='top', to=37.2, crop=[8, 14, 287, 255], **{'from': 35.5})],
        events=[dict(at=11.02, seg=2, flash='red', sfx='metal-gear-solid-alert-sound-effect.mp3', level=-3), dict(at=16.45, seg=3, flash='purple', sfx='bell-miss.mp3', level=-5),
                dict(at=30.45, seg=4, popup='speed try not to laugh.jpeg', half='bottom', sfx='kaching-sound-fx.mp3', level=-5)])
if n == 'xm':
    SY = [40, 7, 350, 311]
    P = [p_("I@1.51 STOLE@1.57 someone's@1.78 ONLY@2.07 BRAINROT.@2.48 now@3.05 he's@3.24 $0@3.43 a@4.03 SECOND.@4.21 I@4.93 feel@5.07 BAD.@5.29", limit=6.03),
         p_("wait,@10.46 I@10.98 STOLE@11.18 from@11.41 this@11.55 DUDE.@12.09 how...@12.23 OH,@12.90 he@13.07 LEFT@13.23 the@13.49 SERVER.@13.63 NO.@14.19 oh@15.77 my@16.11 GOD.@16.19 DUDE,@16.54 you@16.87 BULLIED@17.45 a@17.84 KID@17.99 out@18.31 of@18.39 BRAINROT!@18.45", limit=20.01),
         p_("WHY@21.18 would@21.34 he@21.47 ALL@21.55 IN@21.78 on@21.99 ONE?@22.11", limit=23.6),
         p_("I'm@23.78 SORRY.@24.02", limit=24.98),
         p_("oh@30.52 NO.@30.67 no@30.95 no@31.23 no.@31.71"),
         p_("I@35.28 RUINED@35.42 his@35.83 CHRISTMAS@35.88 BREAK.@36.47", s1=37.5)]
    X = dict(title=['%Sydeon stole a brainrot', 'it was his *ONLY *ONE {1f494}'], seed=72, music=dict(file='Say Goodbye - Lodoni.mp3', start=0, level=-12), opening_sfx='ding sfx.mp3', jumps=[2, 3, 4, 5],
        LOW=[(15.7, 19.3)], labels=[dict(seg=0, text='*Sydeon*', y=88, **{'from': 1.4, 'to': 2.95}), dict(seg=0, text='*brainrots make you money*', y=1540, **{'from': 2.3, 'to': 5.0}), dict(seg=1, text='*QuarterJade*', y=1540, **{'from': 15.65, 'to': 17.4}), dict(seg=1, text='*3 minutes later*', y=88, **{'from': 10.3, 'to': 12.2})],
        zooms=[dict(half='bottom', to=19.0, crop=[54, 20, 886, 788], **{'from': 16.5}), dict(half='top', to=37.5, crop=[72, 8, 287, 255], **{'from': 35.2})],
        events=[dict(at=4.21, seg=0, flash='red', sfx='bell-miss.mp3', level=-4), dict(at=13.23, seg=1, flash='red', sfx='windows-error-sound_9PcNR0C.mp3', level=-5), dict(at=17.45, seg=1, flash='purple', sfx='slap-sound-effect-funny-memes.mp3', level=-5),
                dict(at=30.95, seg=4, popup='speed trying not to scream.jpeg', half='bottom', sfx='pop_7e9Is8L.mp3', level=-4), dict(at=36.75, seg=5, sfx='studio-audience-awwww-sound-fx.mp3', level=-5, length=1.3)])
if n == 'si':
    P = [p_("wait,@1.34 how@1.53 much@1.68 does@1.84 your@1.97 SISTER@2.13 make@2.41 in@2.55 BRAINROT?@2.66", limit=3.52),
         p_("they@29.49 would@29.62 WAKE@29.91 UP@30.03 at@30.15 6@30.26 A.M.@30.46 to@30.90 IMMEDIATELY@31.36 hop@32.03 ON.@32.24 like@32.47 you@32.74 had@32.83 to@32.91 be@32.97 on@33.12 BRAINROT@33.39 at@34.03 6@34.09 A.M.@34.27", limit=34.65),
         p_("my@40.36 SISTER@40.58 just@41.05 LOGGED@41.23 IN@41.68 to@41.88 tell@41.95 me@42.15 how@42.31 much@42.46 MONEY@42.64 she@42.96 has.@43.29 I@44.29 have@44.45 a@44.61 hundred@44.85 and@45.25 twenty-six@45.33 point@46.21 seven@46.61", limit=47.5),
         p_("G?@48.05"),
         p_("I@52.51 think@52.70 that@52.87 was@53.04 past@53.15 BILLION.@54.16"),
         p_("OH,@73.88 it@74.62 might@74.74 be@74.93 QUINTILLIONS.@75.05", s1=76.5)]
    X = dict(title=["%Sydeon's *39 *YEAR *OLD sister", 'got ^RICH in ^BRAINROT {1f62d}'], seed=73, music=dict(file='kai_loop.wav', start=0, level=-11), opening_sfx='akward sfx.mp3', hook_flash=False, camera_flash=[2], jumps=[1, 3, 4, 5], LOW=[(1.0, 3.6), (52.4, 55.0)],
        labels=[dict(seg=0, text='*Masayoshi*', y=1540, **{'from': 1.35, 'to': 3.2}), dict(seg=1, text='*Sydeon*', y=88, **{'from': 29.5, 'to': 31.2}), dict(seg=2, text='*4 minutes later*', y=88, **{'from': 40.36, 'to': 41.95}), dict(seg=5, text='*1,000,000,000,000,000,000*', y=88, **{'from': 75.05, 'to': 76.6})],
        zooms=[dict(half='bottom', to=44.0, crop=[66, 31, 886, 788], **{'from': 42.7}), dict(half='top', to=75.6, crop=[8, 14, 287, 255], **{'from': 73.8})],
        events=[dict(at=30.26, seg=1, flash='red', sfx='metal-gear-solid-alert-sound-effect.mp3', level=-4), dict(at=41.68, seg=2, flash='green', sfx='ding sfx.mp3', level=-5), dict(at=46.85, seg=2, sfx='loading-meme.mp3', level=-9, length=.9),
                dict(at=54.16, seg=4, flash='green', sfx='kaching-sound-fx.mp3', level=-5), dict(at=75.62, seg=5, popup='feels the aura.jpeg', half='bottom', sfx='anime-wow-sound-effect.mp3', level=-6, length=1.0)])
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
