#!/usr/bin/env python3
"""CapCut caption animation "Color Bounce" as a script: 3 presets, any font, exactly ONE word per frame, every word on the same height.
Measured frame by frame from the user's 3 CapCut recordings (CapCut 9.7, Montserrat, size 20, 28 words each).

usage
  python3 color_bounce.py in.mp4 out.mp4 words.json --preset stroke|shadow|shadow_stroke [--font FILE.ttf] [--size 64] [--x 0.5 --y 0.5] [--colors white,cyan,yellow,green] [--seed 7]
  python3 color_bounce.py --test            # self test: one word per frame, same height, stroke untouched
  words.json = [[start, end, "word"], ...] in seconds (or [{"start":, "end":, "word":}, ...]). Texts with more words are split, a word ends when the next one starts.
python (own renderer)
  from color_bounce import ColorBounce
  cb = ColorBounce('shadow_stroke', font='Capcut Montserrat.ttf', size=64, center=(540, 960)); cb.words([[0.0, 0.4, 'these'], [0.4, 0.7, 'six']])
  cb.draw(frame_rgb, t)                     # draws the one word of second t into the frame (uint8 RGB, bgr=True for OpenCV frames)

What CapCut does with every word
  stretch   only sideways, around the middle: 0.90 -> 1.092 (after 89 ms) -> 1.00 (after 185 ms). The height never changes, no fade.
  blur      only sideways, an even smear (box): 8.3 % of the word's width for the first 33 ms, nearly gone after 110 ms. A long word smears more than a short one.
  colour    random per word: white, cyan, yellow, green, never 3 times the same in a row
  height    the line of the font sits on the centre, not the word: "gym" and "tall" stand on the same baseline
"""
import argparse, bisect, glob, json, math, os, random, re, subprocess, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); FONT = 'CapcutMontserrat.ttf'
COLORS = dict(white=(255, 255, 255), cyan=(7, 255, 255), yellow=(255, 255, 28), green=(71, 255, 20))      # read from the recordings (bt709)
# motion: (value, value at the top, ms of the top, ms of the end, bezier up, bezier down)
S0, S1, T1, T2, UP, DOWN = .900, 1.092, 89.0, 184.5, (.496, .594), (.237, .603)
B0, BA, BB, BZ = .0826, 33.0, 145.0, (.17, .468)                      # blur: part of the word's width, holds until BA ms, 0 at BB ms
# presets: stroke yes / no, shadow = (how far it is fatter than the letters, width of its soft edge, darkness), room = extra width that counts for the blur. All in letter sizes (em)
PRESETS = dict(stroke=dict(stroke=True, shadow=None, room=.95),
               shadow=dict(stroke=False, shadow=(.118, .194, .81), room=1.43),
               shadow_stroke=dict(stroke=True, shadow=(.187, .251, .86), room=1.43))

def _ease(x, x1, x2):
    """CapCut / After Effects ease in-out: bezier (x1,0) (x2,1)"""
    if x <= 0: return 0.0
    if x >= 1: return 1.0
    lo, hi = 0.0, 1.0
    for _ in range(30):
        m = (lo + hi) / 2
        if 3 * (1 - m) ** 2 * m * x1 + 3 * (1 - m) * m * m * x2 + m ** 3 < x: lo = m
        else: hi = m
    return 3 * (1 - lo) * lo * lo + lo ** 3
def _box(b):
    """kernel of an even smear, b px wide (not only whole px)"""
    n = math.ceil((b - 1) / 2) if b > 1 else 1; k = np.clip(b / 2 + .5 - np.abs(np.arange(-n, n + 1)), 0, 1); return (k / k.sum()).astype(np.float32)
def stretch(ms): return S0 + (S1 - S0) * _ease(ms / T1, *UP) if ms < T1 else S1 + (1 - S1) * _ease((ms - T1) / (T2 - T1), *DOWN)
def smear(ms): return B0 * (1 - _ease((ms - BA) / (BB - BA), *BZ))

def find_font(name=FONT):
    for d in (HERE, os.environ.get('FONT_DIR', HERE), *glob.glob('/tmp/claude-0/*/*/scratchpad/res/fonts')):
        if os.path.exists(os.path.join(d, name)): return os.path.join(d, name)
    raise SystemExit(f'font {name} is missing: put it next to color_bounce.py or give --font')
KEEP = {}      # exact spelling a campaign demands, e.g. {'xshot': 'XSHOT', 'dont': "don't"}. Filled by keep(), empty = normal rule
def _plain(s): return re.sub(r"[^\w\s$%+@#&]", '', str(s).replace('-', ' ')).lower().strip()
def keep(names): KEEP.update({_plain(n): n for n in names})
def clean(s): return ' '.join(KEEP.get(w, w) for w in _plain(s).split())      # captions: lowercase, no punctuation (except KEEP)

class ColorBounce:
    def __init__(self, preset='shadow_stroke', font=None, size=64, center=(540, 960), colors=('white', 'cyan', 'yellow', 'green'), seed=7, max_width=1000, lower=True):
        if preset not in PRESETS: raise SystemExit(f'preset {preset}? there are: ' + ', '.join(PRESETS))
        self.preset, self.p, self.font, self.size, self.center, self.max_width, self.lower = preset, PRESETS[preset], font or find_font(), size, center, max_width, lower
        self.colors = [COLORS[c] if isinstance(c, str) else tuple(c) for c in colors]; self.rng = random.Random(seed); self.W, self.T, self.memo = [], [], {}
        a, d = ImageFont.truetype(self.font, 1000).getmetrics(); self.base = math.floor((a - d) / 2000 * size)      # baseline, px under the centre: only the FONT decides, never the word
    # ---- words: exactly one at a time
    def words(self, items, overlap='cut'):
        """[[start, end, text(, colour)]] -> self.W = [(from, to, word, colour, start of the bounce)], one word per entry, never two at once. Same input = same colours.
        overlap='cut': a word ends when the next one starts. 'hold' = what CapCut does: the old word stays until its own end, the next one shows up late and is already moving"""
        o = []
        for it in items:
            s, e, txt, col = (it['start'], it['end'], it.get('word', it.get('text')), it.get('color')) if isinstance(it, dict) else (list(it) + [None])[:4]
            ws = (clean(txt) if self.lower else str(txt)).split(); n = sum(len(w) + 1 for w in ws); q = float(s)
            for w in ws: z = q + (float(e) - float(s)) * (len(w) + 1) / n; o.append([q, z, w, col, q]); q = z      # several words in one entry: long words get more time
        o.sort(key=lambda w: w[0]); keep = []
        for w in o:
            if keep and w[0] < keep[-1][1]:
                if overlap == 'hold': w[0] = keep[-1][1]
                else: keep[-1][1] = w[0]
            if keep and keep[-1][1] - keep[-1][0] < 1e-6: keep.pop()                # started together with the next one: no time left for it
            if w[1] - w[0] > 1e-6: keep.append(w)
        last = []
        for w in keep:
            c = w[3]; free = [q for q in self.colors if len(self.colors) < 2 or not (len(last) > 1 and last[-1] == last[-2] == q)]       # never 3 times the same in a row
            w[3] = (COLORS[c] if isinstance(c, str) else tuple(c)) if c else self.rng.choice(free); last.append(w[3])
        self.W = [tuple(w) for w in keep]; self.T = [w[0] for w in self.W]; self.check(); return self.W
    def check(self):
        """stops the render if two words could ever be seen together"""
        for i, w in enumerate(self.W):
            if re.search(r'\s', w[2]): raise SystemExit(f'"{w[2]}" is more than one word')
            if i and self.W[i - 1][1] > w[0] + 1e-9: raise SystemExit(f'"{self.W[i - 1][2]}" and "{w[2]}" overlap at {w[0]:.2f} s')
    def at(self, t):
        """the ONE word of second t, or None"""
        i = bisect.bisect_right(self.T, t + 1e-6) - 1; return self.W[i] if i >= 0 and t < self.W[i][1] - 1e-6 else None
    # ---- picture of one word: letters + stroke + shadow, not moving yet
    def picture(self, txt, col):
        key = (txt, col)
        if key in self.memo: return self.memo[key]
        size = self.size; f = ImageFont.truetype(self.font, size); adv = f.getlength(txt)
        if adv * S1 > self.max_width: size = size * self.max_width / (adv * S1); f = ImageFont.truetype(self.font, size); adv = f.getlength(txt)      # too long word: smaller letters, never cut off
        r = size / 167.0; st = max(2, round(13 * r))                               # stroke of the current captions, not changed (user 2026-12-29)
        bw = B0 * (adv + self.p['room'] * size); sh = self.p['shadow']; pad = math.ceil(max(st, (sh[0] + sh[1]) * size if sh else 0) + bw / 2 + .12 * size + 4)
        half = math.ceil(.8 * self.size) + pad; w, h = 2 * (math.ceil(adv / 2) + pad), 2 * half            # middle of the picture = centre of the caption
        x, y = round(w / 2 - adv / 2), half + self.base - f.getmetrics()[0]                 # baseline = middle + self.base for EVERY word (before: every word was centred by its own box, so "gym" and "tall" were 12 px apart)
        txt_l = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        if self.p['stroke']: ImageDraw.Draw(txt_l).text((x, y), txt, font=f, fill=col + (255,), stroke_width=st, stroke_fill=(0, 0, 0, 255))
        else: ImageDraw.Draw(txt_l).text((x, y), txt, font=f, fill=col + (255,))
        a = np.asarray(txt_l).astype(np.float32) / 255; a[..., :3] *= a[..., 3:]      # premultiplied
        if sh:
            fat = Image.new('L', (w, h)); ImageDraw.Draw(fat).text((x, y), txt, font=f, fill=255, stroke_width=round(sh[0] * size), stroke_fill=255)
            k = np.convolve(_box(sh[1] * size), _box(sh[1] * size)); s = cv2.sepFilter2D(np.asarray(fat).astype(np.float32) / 255, -1, k, k) * sh[2]      # soft edge that really ends, like CapCut's
            a[..., 3] += s * (1 - a[..., 3])      # black behind the letters
        self.memo[key] = (a, bw); return self.memo[key]
    # ---- one frame
    def layer(self, txt, col, ms):
        """premultiplied RGBA (0..1) of a word that is ms old. The middle of this picture is the centre of the caption"""
        a, bw = self.picture(txt, col); sx = stretch(ms); b = bw * smear(ms) / B0
        if b > .3: a = cv2.filter2D(a, -1, _box(b)[None], borderType=cv2.BORDER_CONSTANT)
        if abs(sx - 1) > 2e-4:
            xc = a.shape[1] / 2; w = 2 * math.ceil(xc * max(sx, 1)); a = cv2.warpAffine(a, np.float32([[sx, 0, w / 2 - sx * xc + .5 * sx - .5], [0, 1, 0]]), (w, a.shape[0]), flags=cv2.INTER_LINEAR)
        return a
    def rgba(self, txt, col, ms):
        """the same as normal RGBA picture (uint8), for renderers that place pictures by their middle"""
        a = self.layer(txt, col, ms); o = a * 255; o[..., :3] /= np.maximum(a[..., 3:], 1e-4); return np.clip(o + .5, 0, 255).astype(np.uint8)
    def width(self, txt): return ImageFont.truetype(self.font, self.size).getlength(txt)
    def draw(self, frame, t, bgr=False, center=None):
        """draws the word of second t into the frame (uint8, h x w x 3), in place"""
        w = self.at(t)
        return frame if w is None else self.put(frame, w[2], w[3], (t - w[4]) * 1000, bgr, center)
    def put(self, frame, txt, col, ms, bgr=False, center=None):
        a = self.layer(txt, col, ms); cx, cy = center or self.center; x, y = int(round(cx)) - a.shape[1] // 2, int(round(cy)) - a.shape[0] // 2; H, W = frame.shape[:2]
        x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + a.shape[1]), min(H, y + a.shape[0])
        if x1 <= x0 or y1 <= y0: return frame
        a = a[y0 - y:y1 - y, x0 - x:x1 - x]; p = frame[y0:y1, x0:x1].astype(np.float32); c = a[..., 2::-1] if bgr else a[..., :3]
        frame[y0:y1, x0:x1] = np.clip(p * (1 - a[..., 3:]) + c * 255 + .5, 0, 255).astype(np.uint8); return frame

def test(font=None):
    """one word per frame, same height, for every preset"""
    say = 'these six people are all claiming to be teammates with lebron james but only one of them is telling the truth'
    for pr in PRESETS:
        cb = ColorBounce(pr, font, 64); W = cb.words([[i * .37, i * .37 + .6, ' '.join(say.split()[i:i + 2])] for i in range(0, 20, 2)])       # pairs of words that also overlap on purpose
        assert len(W) == 20 and all(' ' not in w[2] for w in W) and all(W[i][1] <= W[i + 1][0] + 1e-9 for i in range(19))
        for n in range(0, 300):
            t = n / 30; k = [w for w in W if w[0] <= t + 1e-6 and t < w[1] - 1e-6]; assert len(k) <= 1 and (k[0] if k else None) == cb.at(t)
        B = {}; e = 960 + cb.base
        for w in ('on', 'any', 'them', 'gym', 'pinned', 'human'):      # the flat feet of n and m stand on the baseline: last row of the letters there
            f = np.full((1920, 1080, 3), 128, np.uint8); cb.put(f, w, (255, 255, 28), 999); s = ((f[..., 0] > 200) & (f[..., 1] > 200) & (f[..., 2] < 90)).sum(1).astype(int); B[w] = int(np.argmax(s[e - 12:e + 12] - s[e - 11:e + 13])) + e - 12
        assert len(set(B.values())) == 1, B
        print(f'{pr:14s} one word per frame: ok | same baseline for every word: row', B)

def main():
    if '--test' in sys.argv: return test(sys.argv[sys.argv.index('--font') + 1] if '--font' in sys.argv else None)
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument('inp'); p.add_argument('out'); p.add_argument('words'); p.add_argument('--preset', default='shadow_stroke', choices=list(PRESETS))
    p.add_argument('--font'); p.add_argument('--size', type=float, default=64, help='letter size at 1080 px width'); p.add_argument('--x', type=float, default=.5); p.add_argument('--y', type=float, default=.5); p.add_argument('--colors', default='white,cyan,yellow,green'); p.add_argument('--seed', type=int, default=7); a = p.parse_args()
    v = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height,r_frame_rate', '-of', 'json', a.inp]))['streams'][0]; W, H = v['width'], v['height']; n, d = map(int, v['r_frame_rate'].split('/'))
    j = json.load(open(a.words)); cb = ColorBounce(a.preset, a.font, a.size * min(W, H) / 1080, (a.x * W, a.y * H), a.colors.split(','), a.seed, .92 * W); cb.words(j['words'] if isinstance(j, dict) else j)
    r = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', a.inp, '-vf', f'fps={n}/{d},scale=in_color_matrix=bt709:out_range=pc,format=rgb24', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
    q = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', f'{n}/{d}', '-i', '-', '-i', a.inp, '-map', '0:v', '-map', '1:a?', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                          '-c:v', 'libx264', '-preset', 'fast', '-crf', '14', '-c:a', 'copy', a.out], stdin=subprocess.PIPE); i = 0
    while True:
        b = r.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        q.stdin.write(cb.draw(np.frombuffer(b, np.uint8).reshape(H, W, 3).copy(), i * d / n).tobytes()); i += 1
    q.stdin.close(); r.wait(); sys.exit(q.wait() or print('done', a.out, f'{i} frames, {len(cb.W)} words, preset {a.preset}'))

if __name__ == '__main__': main()
