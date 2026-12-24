# Sydeon (Streamer Half, facecam + game): "John, you have a gun. Why do you have a gun, John?" -> murder mystery, "find the murderer and survive" -> "how do I defend myself?" -> boogie bomb -> "I grabbed one off the ground" "you are the murderer!" -> "is it the dude with the sword?" -> "let's dance it out, we live!" VICTORY
# python3 md.py OUTDIR -> md.mkv + words.json + spec.json for the script in STREAMER_HALF.md
import sys, os, json, subprocess; D = '/home/user/proj4/campaigns/dec25_set5/specs/'; sys.path.insert(0, D); from flow import setup, piece, HQ, PAD   # sy = Sydeon VOD 1:33:36.3 to 1:35:46 (1080p60)
Z = [(0, (960, 540, 1080), 0)]; R = '/tmp/claude-0/s/873993270388/scratchpad/'
WHY = [(81.36, 'Why'), (81.56, 'do'), (81.64, 'you'), (81.74, 'have'), (81.88, 'a'), (82.0, 'GUN,'), (82.38, 'JOHN?')]
P = [
 piece('sy', [(80.14, 'Wait,'), (80.42, 'JOHN,'), (80.7, 'you'), (80.86, 'have'), (81.04, 'a'), (81.18, 'GUN.')] + WHY, Z, limit=83.62),
 piece('sy', [(16.94, 'Find'), (17.46, 'the'), (17.98, 'MURDERER'), (18.3, 'and'), (18.68, 'SURVIVE.')], Z, limit=20.34),
 piece('sy', [(52.56, 'How'), (52.62, 'do'), (52.72, 'I'), (52.78, 'DEFEND'), (53.12, 'myself?')], Z, limit=53.68),
 piece('sy', [(57.64, 'I'), (57.74, 'have'), (57.84, 'a'), (58.04, 'BOOGIE'), (58.24, 'BOMB.'), (59.06, 'Boogie'), (59.34, 'DOWN!')], Z, limit=60.42),
 piece('sy', WHY + [(83.62, 'Cause'), (83.74, 'I'), (83.94, 'GRABBED'), (84.22, 'one'), (84.36, 'off'), (84.46, 'the'), (84.58, 'GROUND.'), (84.84, 'I'), (84.94, "don't"), (85.06, 'know'), (85.16, "who's"), (85.38, 'BAD'), (85.64, 'though.'), (85.86, 'YOU'), (86.16, 'are'), (86.8, 'the'), (87.66, 'MURDERER!')], Z, limit=88.84),
 piece('sy', [(106.36, 'How'), (106.52, 'do'), (106.6, 'I'), (106.72, 'KNOW'), (106.86, 'who'), (107.0, 'the'), (107.2, 'MURDERER'), (107.42, 'is?'), (108.38, 'Oh'), (108.6, 'NO.'), (109.0, 'Is'), (109.06, 'it'), (109.2, 'the'), (109.32, 'dude'), (109.42, 'with'), (109.6, 'the'), (109.76, 'SWORD?')], Z, limit=111.02),
 piece('sy', [(113.68, 'Oh!'), (114.26, "It's"), (114.38, 'ME,'), (114.58, "it's"), (114.86, 'ME!'), (115.28, "Let's"), (115.54, 'DANCE'), (115.7, 'it'), (115.8, 'out!'), (116.04, 'We'), (116.1, 'LIVE,'), (116.24, 'we'), (116.4, 'LIVE!')], Z, limit=117.04),
]
T, SEGS = setup('md', P)
if __name__ == '__main__':
    o = sys.argv[1]; os.makedirs(o, exist_ok=True); L = []
    for i, p in enumerate(P):
        n = round((p[2] - p[1] + 2 * PAD) * 30 + .499) / 30; L.append(f"file 'm{i}.mkv'")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{p[1] - PAD:.4f}', '-i', HQ + 'sy.mkv', '-t', f'{n:.4f}', '-vf', 'fps=60', '-af', f'aresample=async=1:first_pts=0,apad=whole_dur={n:.4f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', '-g', '30', '-pix_fmt', 'yuv420p', '-c:a', 'pcm_s16le', '-ar', '48000', '-ac', '2', f'{o}/m{i}.mkv'], check=True)
    open(o + '/m.txt', 'w').write('\n'.join(L)); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', o + '/m.txt', '-c', 'copy', o + '/md.mkv'], check=True)
    W = [[T(i, w[0]), T(i, min(p[5][j + 1][0] if j + 1 < len(p[5]) else p[2], w[0] + .6)), w[1]] for i, p in enumerate(P) for j, w in enumerate(p[5])]; json.dump(W, open(o + '/words.json', 'w'))
    ev = lambda i, t, **k: dict(at=T(i, t), seg=i, **k)
    json.dump(dict(out='md.mp4', assets=[R + 'res/fonts', R + 'res/sfx', R + 'res/songs', R + 'camp10/emoji', R + 'ipop', '/home/user/proj4/anims/capcut_nightview_sharpen', '/home/user/proj4/anims/capcut_popup_punch', '/home/user/proj4/.claude/skills/clean-cuts/scripts', o], split=800,
        top=dict(file='md.mkv', crop=[0, 768, 419, 310], light=1.25), bottom=dict(file='md.mkv', crop=[450, 60, 900, 933], light=1.12), segments=[[s['s0'], s['s1'], s.get('vend')] for s in SEGS],
        words='words.json', title=['%Sydeon caught Masayoshi', 'with a *GUN in ^murder ^mystery {1f62d}'], caption_y=1060, seed=33, music=dict(file='Ts Pmo.mp3', start=0, level=-11), opening_sfx='akward sfx.mp3', camera_flash=[4, 5, 6], jumps=[2, 3],
        events=[ev(3, 58.28, flash='green', sfx='ding sfx.mp3', level=-5), ev(4, 82.44, sfx='metal-gear-solid-alert-sound-effect.mp3', level=-7), ev(4, 87.7, flash='red', sfx='fahhh sfx.mp3', level=0, length=1.1),
                ev(5, 110.32, popup='speed trying not to scream.jpeg', sfx='vine-boom.mp3', level=-4), ev(6, 115.02, flash='green', sfx='kaching-sound-fx.mp3', level=-4), ev(6, 116.5, popup='squid game celebration.jpeg', sfx='correct sfx.mp3', level=-6)]), open(o + '/spec.json', 'w'), indent=1); print('length', sum(s['s1'] - s['s0'] for s in SEGS) / 1.05)
