# QuarterJade + Masayoshi "John" (Streamer Half, two faces): "you ROBBED me?" -> 17 minutes earlier: "I'm broke, $100 please", "John's begging" -> "I upgraded your guy, so he's mine now, okay?" -> scream -> "uh, you gave it to me, actually"
# python3 qr.py OUTDIR -> top.mkv + bottom.mkv (keyed, in sync) + words.json + spec.json for the script in STREAMER_HALF.md
import sys, json, os, subprocess; D = '/home/user/proj4/campaigns/dec24_set4/specs/'; sys.path.insert(0, D); from flow import setup, PAD
SRC = '/tmp/claude-0/s/601448848441/scratchpad/dec24/'   # J1 = QuarterJade VOD 0:53:25.75, J2 = 1:10:30.5, M5 = Masayoshi VOD 0:34:30.4, M2 = 0:52:00.6 (1080p60)
OFF = dict(J1=('M5', -33.947), J2=('M2', -59.553))   # John's lips on his voice in QuarterJade's stream (his own voice = the lowest offset)
Z = [(0, (960, 540, 1080), 0)]
A = [(84.8, 'AHHHH!'), (86.1, 'You'), (86.24, 'ROBBED'), (86.52, 'me?')]
PIECES = [
 ('J2', 84.72, 87.36, 1.0, Z, A),
 ('J1', 79.56, 87.66, 1.0, Z, [(79.7, "I'm"), (79.82, 'BROKE,'), (80.04, '$100'), (80.54, 'please.'), (81.44, "John's"), (81.7, 'BEGGING!'), (82.4, "John's"), (82.66, 'BEGGING!'), (83.88, 'John'), (84.48, 'is'), (84.64, 'on'), (84.76, 'his'), (84.96, 'base'), (85.26, 'and'), (85.46, "he's"), (85.96, 'BEGGING.'), (86.5, "That's"), (86.62, 'what'), (86.74, "we've"), (86.92, 'come'), (87.1, 'to.')]),
 ('J2', 81.22, 87.36, 1.0, Z, [(81.34, 'John,'), (81.74, 'I'), (81.84, 'UPGRADED'), (82.22, 'your'), (82.44, 'guy,'), (82.7, 'so'), (82.86, "he's"), (83.1, 'MINE'), (83.3, 'now,'), (83.58, 'okay?')] + A),
 ('J2', 94.0, 99.0, 1.0, Z, [(94.1, 'So'), (94.24, 'you'), (94.38, 'ROBBED'), (94.62, 'me.'), (96.0, 'Uh,'), (96.72, 'you'), (96.88, 'GAVE'), (97.08, 'it'), (97.2, 'to'), (97.32, 'me,'), (97.58, 'ACTUALLY.')]),
]
BOOST = [('J2', 84.3, 87.4), ('J2', 93.9, 95.7)]   # John is quieter in her stream
T, SEGS = setup('qr', PIECES)
if __name__ == '__main__':
    o = sys.argv[1]; R = '/tmp/claude-0/s/873993270388/scratchpad/'; L = {'top': [], 'bottom': []}
    for i, p in enumerate(PIECES):
        n = round((p[2] - p[1] + 2 * PAD) * 30 + .499) / 30; s = p[1] - PAD; mf, off = OFF[p[0]]
        vol = '+'.join(f'between(t,{a - s:.3f},{b - s:.3f})' for f, a, b in BOOST if f == p[0]) or '0'
        E = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', '-g', '30', '-pix_fmt', 'yuv420p', '-c:a', 'pcm_s16le', '-ar', '48000', '-ac', '2', '-t', f'{n:.4f}']
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{s:.4f}', '-i', SRC + p[0] + '.mkv', '-vf', 'fps=60', '-af', f"aresample=async=1:first_pts=0,volume=6dB:enable='{vol}',alimiter=limit=0.8:level=0,apad=whole_dur={n:.4f}", *E, f'{o}/t{i}.mkv'], check=True)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{s + off:.4f}', '-i', SRC + mf + '.mkv', '-vf', 'fps=60,eq=gamma=1.18:saturation=1.08', '-af', f'aresample=async=1:first_pts=0,apad=whole_dur={n:.4f}', *E, f'{o}/b{i}.mkv'], check=True)
        L['top'].append(f"file 't{i}.mkv'"); L['bottom'].append(f"file 'b{i}.mkv'")
    for k, v in L.items(): open(f'{o}/{k}.txt', 'w').write('\n'.join(v)); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{o}/{k}.txt', '-c', 'copy', f'{o}/{k}.mkv'], check=True)
    W = []
    for i, p in enumerate(PIECES):
        for j, w in enumerate(p[5]): e = p[5][j + 1][0] if j + 1 < len(p[5]) else p[2]; W.append([T(i, w[0]), T(i, min(e, w[0] + .6)), w[1]])
    json.dump(W, open(o + '/words.json', 'w')); ev = lambda i, t, **k: dict(at=T(i, t), seg=i, **k); FACE, GAME = [75, 30, 270, 240], [470, 240, 731, 650]
    json.dump(dict(out='qr.mp4', assets=[R + 'res/fonts', R + 'res/sfx', R + 'res/songs', R + 'camp10/emoji', o], split=960,
        top=dict(file='top.mkv', crop=[22, 468, 378, 336]), bottom=dict(file='bottom.mkv', crop=FACE), segments=[[s['s0'], s['s1']] for s in SEGS],
        zooms=[{'half': 'bottom', 'from': T(1, 79.56), 'to': T(1, 81.2), 'crop': GAME}, {'half': 'bottom', 'from': T(2, 84.8), 'to': T(2, 87.36), 'crop': [98, 46, 216, 192]}, {'half': 'top', 'from': T(3, 96.6), 'to': T(3, 99.0), 'crop': [62, 480, 306, 272]}],
        words='words.json', title=['%QuarterJade *robbed her friend', 'after he was ^begging for $100 {1f62d}'], caption_y=835, seed=31,
        music=dict(file='Ts Pmo.mp3', start=0, level=-11), opening_sfx='awkward'.replace('awkward', 'akward sfx.mp3'),
        events=[ev(1, 81.72, flash='green', sfx='correct sfx.mp3', level=-6), ev(1, 87.42, sfx='bell-miss.mp3', level=-6), ev(2, 83.12, flash='green', sfx='kaching-sound-fx.mp3', level=-6), ev(2, 84.84, flash='red', sfx='fahhh sfx.mp3', level=3, length=1.2),
                ev(3, 98.2, sfx='akward sfx.mp3', level=-4)]), open(o + '/spec.json', 'w'), indent=1); print('length', sum(s['s1'] - s['s0'] for s in SEGS))
