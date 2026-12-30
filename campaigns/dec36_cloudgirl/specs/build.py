"""Cloud Girl set (Profile Post). Makes 1080 x 1080 pieces (full square or split: top / bottom panel 1080 x 540) from the campaign files and the two spec files.  python3 build.py
Night View is OFF: on zoomed phone footage it looks painted, and this campaign rejects AI looking edits. No music, no sfx, no voiceover: only the sound of the campaign files."""
import json, subprocess, numpy as np, cv2
D = '/dev/shm/dl/cg/'; F = 30
def frames(f, a, n):
    if a < 0: return frames(f, -a, 1) * n                                   # negative start = a still of that second
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{a:.3f}', '-i', D + f + '.mp4', '-vf', f'fps={F}' + (',hqdn3d=2:2:4:3' if f != 'u2' else ''), '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True).stdout
    x = np.frombuffer(r, np.uint8).reshape(-1, 1080, 1920, 3); return [x[min(i, len(x) - 1)] for i in range(n)]          # too short: the last frame stays
def cut(m, keys, t, w, h):
    K = np.array(keys, float); cx, cy, z = [np.interp(t, K[:, 0], K[:, j]) for j in (1, 2, 3)]; z = min(z, 1080 * w / h); cx = np.clip(cx, z / 2, 1920 - z / 2); cy = np.clip(cy, z * h / w / 2, 1080 - z * h / w / 2); g = w / z                 # key = [second in the source, centre x, centre y, width of the crop]
    return cv2.warpAffine(m, np.float32([[g, 0, w / 2 - g * cx], [0, g, h / 2 - g * cy]]), (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
def piece(name, panels, snd, gain=0, fade=0):
    """panels = [(file, start, keys)] x 1 (square) or x 2 (top, bottom). snd = (file, start, end)"""
    n = round((snd[2] - snd[1]) * F); h = 1080 // len(panels); P = [frames(f, a, n) for f, a, _ in panels]
    au = f'volume={gain}dB,alimiter=limit=0.8:level=0' + (f',afade=t=out:st={n / F - fade}:d={fade}' if fade else '')
    q = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1080', '-r', str(F), '-i', '-', '-ss', str(snd[1]), '-t', f'{n / F:.4f}', '-i', D + snd[0] + '.mp4', '-map', '0:v', '-map', '1:a', '-af', au, '-ar', '48000', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', '-g', '30', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', D + name + '.mp4'], stdin=subprocess.PIPE)
    for i in range(n): q.stdin.write(np.vstack([cut(P[k][i], keys, a + i / F, 1080, h) for k, (f, a, keys) in enumerate(panels)]).tobytes())
    q.stdin.close(); q.wait(); return n / F
def words(a, W, end): return [[round(t - a, 3), round(min(W[i + 1][0] if i + 1 < len(W) else end, t + .9) - a, 3), w] for i, (t, w) in enumerate(W)]
def say(times, text): return list(zip(times, text.split()))
CARD = [(0, 960, 540, 1620)]
V = {'01': dict(title='The director asked her for ONE more take 👀', speed=1.05, seed=31, P=[
    ('a1', [('u1', 17.0, [(17.0, 1230, 700, 640), (18.5, 1190, 730, 620), (19.9, 1140, 690, 600)])], ('u1', 17.0, 20.05), 0, say([17.05, 17.53, 17.93, 18.41, 19.1, 19.48], 'oh no no please not that')),
    ('a2', [('u1', 31.28, [(31.28, 540, 540, 1080), (31.7, 560, 540, 1080), (32.6, 780, 540, 1080), (34.4, 800, 540, 1080)])], ('u1', 31.28, 34.38), 0, say([31.37, 31.86, 32.26, 32.74, 33.42, 33.9], 'oh no no please not that')),
    ('a3', [('u1', 36.0, [(36.0, 800, 540, 1080), (37.4, 1000, 540, 1080), (38.6, 1200, 540, 1080)])], ('u1', 36.0, 38.62), 14, say([36.03, 36.43, 36.67, 37.21, 37.52, 37.69, 37.84, 38.04, 38.28], 'that was great lets do it one more time')),
    ('a4', [('u1', 41.72, [(41.72, 1530, 680, 760), (42.5, 1470, 690, 760), (44, 1230, 660, 700), (46, 1290, 650, 660), (47, 1290, 650, 640)])], ('u1', 41.72, 46.9), 14, say([41.85, 42.0, 42.26, 42.5, 43.05, 43.22, 43.62, 43.78, 44.1, 44.82, 44.98, 45.3, 45.46, 45.78, 46.1, 46.26, 46.5], 'we want those rhythm that rhythm to sound artificial it sounds like someone reading from a play')),
    ('a5', [('u1', 56.6, [(56.6, 1430, 630, 600), (60, 1470, 630, 580)]), ('u1', 56.6, [(56.6, 480, 530, 800), (60, 480, 520, 800)])], ('u1', 56.6, 59.85), 0, say([56.69, 57.17, 57.65, 58.21, 58.85, 59.2], 'oh no no please not that')),
    ('a6', [('u1', 62.1, [(62.1, 1400, 690, 760), (63, 1420, 690, 700)])], ('u1', 62.1, 63.0), 18, say([62.23], 'fantastic')),
    ('a7', [('u2', 76.05, CARD), ('u2', 87.5, CARD)], ('u2', 87.2, 89.6), -3, [])]),
  '02': dict(title='Her voice makes the movie character FLY 🤯', speed=1.0, seed=44, P=[
    ('b1', [('f2', .45, [(.45, 1590, 510, 640), (1.5, 1640, 620, 640), (3, 1690, 670, 520), (4.5, 1640, 705, 520), (6, 1650, 725, 520), (8, 1680, 705, 520), (10.5, 1710, 695, 520), (12.2, 1730, 695, 520)]),
            ('f2', .45, [(.45, 330, 230, 640), (1.5, 390, 260, 760), (3, 400, 290, 780), (4.5, 385, 300, 740), (6, 375, 320, 720), (8, 395, 330, 760), (10.5, 410, 330, 780), (12.2, 410, 330, 780)])], ('f2', .45, 12.15), 0,
        say([.55, 1.0, 1.35, 1.75, 1.99, 2.39, 2.95, 3.3, 3.59, 3.91, 5.03, 5.59, 5.91, 6.71, 7.3, 7.53, 7.97, 8.13, 8.35, 8.5, 8.7, 8.86, 9.45, 9.85, 10.17, 10.45], 'never ever thought i would fly up in the clouds fleeing from storms above the crowds im swift and fast and low just like an arrow')),
    ('b2', [('u2', 34.95, [(0, 1000, 540, 1620)]), ('u2', -78.2, CARD)], ('u2', 34.95, 36.85), -4, say([35.03, 35.99, 36.31], 'providence can fly')),
    ('b3', [('u2', -78.2, CARD), ('u2', 87.5, CARD)], ('u2', 87.2, 89.6), -4, [])])}
if __name__ == '__main__':
    for v, q in V.items():
        C = []
        for name, panels, snd, gain, W in q['P']:
            d = piece(name, panels, snd, gain, .3 if snd[0] == 'u2' and not W else 0); C.append({'file': D + name + '.mp4', 'in': 0, 'out': round(d, 3), 'crop': [540, 540, 1080], 'words': words(snd[1], W, snd[2] - .05)})
        json.dump(dict(out=v + '.mp4', title=q['title'], name='My Display Name', username='@MYUSERNAME', pfp='default_pfp.png', caption='color bounce shadow + stroke', clips=C, speed=q['speed'], nightview=False, seed=q['seed'], sfx=[]), open(D + v + '.json', 'w'), ensure_ascii=False)
        print(v, round(sum(c['out'] for c in C) / q['speed'], 2), 's')
