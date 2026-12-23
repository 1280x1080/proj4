# Sydeon (QuarterJade campaign), style Streamer Half: steals a brainrot -> locks him out -> "I slammed the door in his face" -> he is still outside
import sys, json, os; D = '/home/user/proj4/campaigns/dec23_set2/specs/'; sys.path.insert(0, D); from flow import setup
HQ = '/tmp/claude-0/s/601448848441/scratchpad/qj2/hq/'   # sx = stream 0:44:25.4, sy = 0:48:18.5 (1080p60)
Z = [(0, (960, 540, 1080), 0)]
PIECES = [
 ('sy', 164.12, 166.35, 1.03, Z, [(164.2, 'I'), (164.32, 'slammed'), (164.74, 'the'), (164.92, 'door'), (165.04, 'in'), (165.18, 'his'), (165.32, 'face'), (165.46, 'and'), (165.64, 'PUNCHED'), (165.9, 'him.')]),
 ('sx', 30.22, 35.45, 1.03, Z, [(30.3, 'This'), (30.6, 'guy'), (30.74, 'is'), (30.88, 'trying'), (31.02, 'to'), (31.14, 'come'), (31.28, 'back'), (31.48, 'and'), (31.66, 'get'), (31.82, 'his'), (32.1, 'thing'), (32.38, 'but'), (32.56, 'he'), (32.72, "can't"), (32.98, 'have'), (33.18, 'it.'), (33.42, 'You'), (33.6, "can't"), (33.84, 'have'), (34.04, 'it.'), (34.2, 'You'), (34.38, "can't"), (34.62, 'have'), (34.76, 'it.'), (34.86, "It's"), (35.04, 'MINE!')]),
 ('sx', 38.76, 42.60, 1.03, Z, [(38.82, 'I'), (39.18, 'think'), (39.32, 'I'), (39.42, 'stole'), (39.68, 'his'), (39.88, 'big'), (40.06, 'money'), (40.34, 'low'), (40.64, 'key.'), (41.4, 'Oh'), (41.5, 'my'), (41.58, 'God'), (41.8, "I'm"), (41.97, 'RICH!')]),
 ('sy', 157.98, 166.35, 1.03, Z, [(158.0, 'I'), (158.1, 'think'), (158.2, 'I'), (158.3, 'actually'), (158.64, 'took'), (158.9, 'this'), (159.08, "guy's"), (159.48, 'big'), (159.66, 'kahuna'), (160.4, 'and'), (160.66, 'I'), (160.8, 'feel'), (160.96, 'kind'), (161.18, 'of'), (161.3, 'bad'), (161.56, 'because'), (162.14, 'every'), (162.36, 'time'), (162.5, 'he'), (162.64, 'tried'), (162.8, 'to'), (162.94, 'come'), (163.08, 'back'), (163.24, 'and'), (163.44, 'get'), (163.6, 'it,'), (164.2, 'I'), (164.32, 'slammed'), (164.74, 'the'), (164.92, 'door'), (165.04, 'in'), (165.18, 'his'), (165.32, 'face'), (165.46, 'and'), (165.64, 'PUNCHED'), (165.9, 'him.')]),
 ('sy', 168.88, 171.42, 1.03, Z, [(168.96, "I'm"), (169.34, 'starting'), (169.72, 'to'), (169.94, 'feel'), (170.14, 'a'), (170.34, 'little'), (170.68, 'bad'), (170.94, 'about'), (171.2, 'it.')]),
 ('sy', 218.38, 221.90, 1.03, Z, [(218.44, 'This'), (218.6, "guy's"), (218.82, 'camping'), (219.08, 'my'), (219.26, 'house.'), (220.02, 'GET'), (220.3, 'OUT!')]),
 ('sy', 222.30, 226.90, 1.03, Z, [(222.4, 'Yeah,'), (222.86, 'you'), (223.02, 'thought'), (223.18, 'you'), (223.36, 'could'), (223.54, 'come'), (223.78, 'inside,'), (224.46, 'huh?'), (225.38, 'You'), (225.6, 'thought'), (225.92, 'you'), (226.06, 'could'), (226.22, 'come'), (226.58, 'inside.')]),
 ('sy', 228.38, 229.20, 1.03, Z, [(228.46, 'But'), (228.54, 'you'), (228.64, "CAN'T.")]),
]
T, SEGS = setup('sd', PIECES)
if __name__ == '__main__':   # python3 sd.py OUTDIR -> spec.json + words.json for the script in STREAMER_HALF.md
    R = '/tmp/claude-0/s/873993270388/scratchpad/'; o = sys.argv[1]
    json.dump(json.load(open(D + 'sd.json'))['words'], open(o + '/words.json', 'w'))
    ev = lambda i, t, **k: dict(at=T(i, t), seg=i, **k)
    json.dump(dict(out='sd.mp4', assets=[R + 'res/fonts', R + 'res/sfx', R + 'res/songs', R + 'camp10/emoji', '/dev/shm/k'], split=800,
        top=dict(file='sd.mkv', crop=[0, 768, 419, 310]), bottom=dict(file='sd.mkv', crop=[447, 130, 906, 940]), segments=[[s['s0'], s['s1']] for s in SEGS],
        words='words.json', title=['%Sydeon *stole his brainrot and', 'slammed the ^door in his face {1f62d}'], caption_y=1060, seed=21,
        caption_colors={'PUNCHED': [255, 255, 255]}, music=dict(file='Ts Pmo.mp3', start=0, level=-11), opening_sfx='akward sfx.mp3',
        events=[ev(1, 35.06, flash='red', sfx='bell-miss.mp3', level=-6), ev(2, 41.99, flash='green', sfx='kaching-sound-fx.mp3', level=-6), ev(3, 165.68, flash='purple', sfx='slap-sound-effect-funny-memes.mp3', level=-2),
                ev(4, 171.36, sfx='akward sfx.mp3', level=-4), ev(5, 220.62, flash='red', sfx='tuco-get-out.mp3', level=-3), ev(7, 228.68, flash='red', sfx='vine-boom.mp3', level=-2)]), open(o + '/spec.json', 'w'), indent=1)
