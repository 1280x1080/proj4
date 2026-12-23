# Sydeon + QuarterJade (Streamer Half): a kid keeps stealing their eggs -> "I hope you get a bunch of chores" -> somebody leaves a giant egg at her base -> hatches it -> "we love Dorito Kid" -> "I said really mean things"
import sys, json, os; D = '/home/user/proj4/campaigns/dec23_set3/specs/'; sys.path.insert(0, D); from flow import setup
HQ = '/tmp/claude-0/s/601448848441/scratchpad/qj2/hq/'   # e1 = stream 2:01:00.6, e2 = 2:14:10.6 (1080p60)
Z = [(0, (960, 540, 1080), 0)]
PIECES = [
 ('e1', 62.36, 64.24, 1.03, Z, [(62.42, 'I'), (62.52, 'hope'), (62.68, 'your'), (62.84, 'winter'), (63.06, 'break'), (63.24, 'is'), (63.46, 'TERRIBLE'), (63.8, 'by'), (63.92, 'the'), (64.02, 'way.')]),
 ('e1', 47.24, 49.16, 1.03, Z, [(47.3, 'Oh,'), (47.46, 'he'), (47.58, 'thinks'), (47.78, "I'm"), (47.9, 'just'), (48.02, 'gonna'), (48.2, 'let'), (48.34, 'him'), (48.44, 'get'), (48.56, 'away'), (48.8, 'with'), (48.96, 'it?')]),
 ('e1', 49.44, 52.86, 1.03, Z, [(49.5, 'Yeah,'), (49.8, 'this'), (50.0, 'OG'), (50.56, 'Savage'), (51.3, 'guy'), (51.6, 'is'), (51.94, 'NOT'), (52.5, 'cool.')]),
 ('e1', 54.74, 57.66, 1.03, Z, [(54.8, 'Well,'), (55.58, 'take'), (55.76, 'solace'), (56.04, 'in'), (56.16, 'the'), (56.26, 'fact'), (56.4, 'that'), (56.52, "he's"), (56.8, 'probably'), (57.26, '12.')]),
 ('e1', 65.0, 69.42, 1.03, Z, [(65.06, 'Yeah,'), (65.36, 'guess'), (65.5, 'what?'), (65.66, 'I'), (65.76, 'hope'), (65.86, 'you'), (65.94, 'get'), (66.1, 'COAL'), (66.32, 'for'), (66.48, 'Christmas.'), (67.28, 'I'), (67.36, 'hope'), (67.46, 'you'), (67.54, 'get'), (67.62, 'a'), (67.86, 'bunch'), (68.1, 'of'), (68.3, 'CHORES.'), (68.72, "I'm"), (68.8, 'not'), (68.92, 'gonna'), (69.1, 'lie.')]),
 ('e2', 51.94, 53.38, 1.03, Z, [(52.0, 'Wait,'), (52.36, 'he'), (52.54, 'left'), (52.76, 'the'), (52.98, 'egg.')]),
 ('e2', 54.14, 55.34, 1.03, Z, [(54.2, 'He'), (54.32, 'left'), (54.5, 'the'), (54.64, 'egg'), (54.8, 'at'), (54.92, 'the'), (55.04, 'front.')]),
 ('e2', 56.42, 58.98, 1.03, Z, [(56.5, 'Maybe'), (56.7, 'he'), (56.84, "doesn't"), (57.06, 'need'), (57.22, 'it'), (57.36, 'anymore.'), (57.68, 'Oh,'), (58.06, "he's"), (58.4, 'DONATING?')]),
 ('e2', 70.42, 71.98, 1.03, Z, [(70.5, '18'), (70.8, 'minutes?')]),
 ('e2', 72.44, 76.42, 1.03, Z, [(72.5, 'Oh'), (72.66, 'wait,'), (73.0, 'that'), (73.3, 'means'), (73.48, "it's"), (73.6, 'gonna'), (73.74, 'be'), (73.82, 'the'), (73.92, 'BEST'), (74.08, 'egg'), (74.26, 'ever.'), (74.72, "It's"), (74.96, 'gonna'), (75.12, 'make'), (75.28, 'you'), (75.44, 'so'), (75.6, 'much'), (75.8, 'money.')]),
 ('e2', 96.52, 97.62, 1.03, Z, [(96.58, "I'm"), (96.72, 'gonna'), (96.98, 'HATCH'), (97.34, 'it.')]),
 ('e2', 99.36, 101.06, 1.03, Z, [(99.42, 'Wait,'), (99.54, "it's"), (99.64, 'ready.'), (100.2, 'OH'), (100.36, 'MY'), (100.5, 'GOD!'), (100.68, 'What'), (100.8, 'is'), (100.9, 'it?')]),
 ('e2', 113.92, 117.44, 1.03, Z, [(113.98, '320K?'), (114.92, '320K'), (115.52, 'a'), (115.66, 'SECOND?'), (116.05, 'OH'), (116.4, 'MY'), (116.65, 'GOD!')]),
 ('e2', 118.66, 122.1, 1.03, Z, [(118.76, 'Silver'), (119.14, 'IGUANA!'), (119.76, 'Yo'), (120.24, 'shout'), (120.48, 'out'), (121.02, 'DORITO'), (121.54, 'KID!')]),
 ('e2', 123.42, 124.74, 1.03, Z, [(123.5, 'Wait,'), (123.76, 'we'), (123.98, 'LOVE'), (124.2, 'Dorito'), (124.46, 'Kid.')]),
 ('e2', 234.36, 237.42, 1.03, Z, [(234.42, 'Wait,'), (234.68, 'I'), (234.84, 'said'), (235.0, 'really'), (235.3, 'MEAN'), (235.64, 'things'), (235.92, 'about'), (236.2, 'Dorito'), (236.62, 'Kid.')]),
]
T, SEGS = setup('eg', PIECES)
if __name__ == '__main__':   # python3 eg.py OUTDIR -> spec.json + words.json for the script in STREAMER_HALF.md
    R = '/tmp/claude-0/s/873993270388/scratchpad/'; o = sys.argv[1]
    json.dump(json.load(open(D + 'eg.json'))['words'], open(o + '/words.json', 'w'))
    ev = lambda i, t, **k: dict(at=T(i, t), seg=i, **k)
    json.dump(dict(out='eg.mp4', assets=[R + 'res/fonts', R + 'res/sfx', R + 'res/songs', R + 'camp10/emoji', '/dev/shm/k'], split=800,
        top=dict(file='eg.mkv', crop=[0, 768, 419, 310]), bottom=dict(file='eg.mkv', crop=[447, 130, 906, 940]), segments=[[s['s0'], s['s1']] for s in SEGS],
        words='words.json', title=['%Sydeon was *MAD at kids until', 'one gave her the ^BEST ^EGG {1f62d}'], caption_y=1060, seed=23,
        music=dict(file='Ts Pmo.mp3', start=0, level=-11), opening_sfx='ding sfx.mp3',
        events=[ev(3, 57.5, sfx='akward sfx.mp3', level=-5), ev(4, 66.12, flash='red', sfx='fahhh sfx.mp3', level=-5), ev(7, 58.42, flash='green', sfx='correct sfx.mp3', level=-5),
                ev(9, 76.2, sfx='bell-miss.mp3', level=-5), ev(11, 100.22, flash='green', sfx='anime-wow-sound-effect.mp3', level=-6), ev(12, 114.96, flash='green', sfx='kaching-sound-fx.mp3', level=-5),
                ev(15, 236.84, flash='red', sfx='vine-boom.mp3', level=-2)]), open(o + '/spec.json', 'w'), indent=1)
