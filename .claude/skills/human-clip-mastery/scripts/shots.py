"""Find picture cuts (including jump cuts and punch-ins) and how much the picture moves."""
import subprocess, numpy as np

W, H = 96, 96


def frames(path, fps=None, ss=None, t=None):
    cmd = ['ffmpeg', '-nostdin', '-v', 'error']
    if ss: cmd += ['-ss', f'{ss:.3f}']
    if t: cmd += ['-t', f'{t:.3f}']
    vf = (f'fps={fps},' if fps else '') + f'scale={W}:{H}:flags=area'
    cmd += ['-i', path, '-an', '-vf', vf, '-pix_fmt', 'rgb24', '-f', 'rawvideo', '-']
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE); n = W * H * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n: break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)
    p.wait()


def measure(path, fps, ss=None, t=None):
    """per frame: how much the picture changed (0-100), how much its colours changed (0-1), and the change over two frames"""
    d, h, d2 = [0.0], [0.0], [0.0]; prev = ph = old = None
    for f in frames(path, fps, ss, t):
        g = f.astype(np.int16); q = (f >> 5).astype(np.int32); hist = np.bincount((q[..., 0] * 64 + q[..., 1] * 8 + q[..., 2]).ravel(), minlength=512) / (W * H)
        if prev is not None: d.append(float(np.abs(g - prev).mean())); h.append(float(np.abs(hist - ph).sum() / 2)); d2.append(float(np.abs(g - old).mean()) if old is not None else 0.0)
        old, prev, ph = prev, g, hist
    return np.array(d), np.array(h), np.array(d2)


def analyse(path, fps, ss=None, t=None):
    """-> (cut times, motion per frame 0-100, fps). A cut = a frame that differs far more than its neighbours do."""
    d, h, _ = measure(path, fps, ss, t); cuts = []; t0 = ss or 0.0
    for i in range(1, len(d)):
        nb = np.concatenate([d[max(1, i - 6):i], d[i + 1:i + 7]])
        base = np.median(nb) if len(nb) else 0.0; near = np.max(np.concatenate([d[max(1, i - 2):i], d[i + 1:i + 3], [0]]))
        if (d[i] > 9 and d[i] > 3.2 * base + 3 and d[i] > 1.6 * near) or (h[i] > .45 and d[i] > 14 and d[i] > 1.5 * near) or \
           (i > 3 and d[i] > 30 and d[i] > 4 * np.median(d[max(1, i - 6):i]) + 6 and np.max(d[max(1, i - 2):i]) < .45 * d[i]):
            if not cuts or i - cuts[-1] > 3: cuts.append(i)
    return [round(t0 + c / fps, 3) for c in cuts], np.round(d, 1), fps


def flashes(d, h, d2, fps, longest=.27):
    """stray pictures: two hard changes so close together that nobody can see what was between them"""
    big = [i for i in range(1, len(d)) if d[i] > max(17, 3.2 * float(np.median(d[max(1, i - 12):i + 13])))]; groups = []
    for i in big:
        if groups and i - groups[-1][-1] <= .2 * fps: groups[-1].append(i)
        else: groups.append([i])
    def stray(g):
        n = g[-1] - g[0]
        if n < 1 or n / fps > longest or h[g[0]] <= .18 or h[g[-1]] <= .18: return False      # a shaken camera keeps its colours, a different angle does not
        return n > 1 or d[g[0]] + d[g[-1]] > 1.5 * d2[g[-1]]                                    # one frame alone: a real stray, or just two shots blended together?
    return [(g[0] / fps, g[-1] / fps) for g in groups if stray(g)]
