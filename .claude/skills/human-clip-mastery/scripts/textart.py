"""Caption, title and callout pictures (RGBA). Montserrat by default; any .ttf/.otf can be given."""
import glob, os, re
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import cce

COL = {'white': '#ffffff', 'yellow': '#ffd91a', 'red': '#ff3b3b', 'green': '#3dff6e', 'cyan': '#46e3ff', 'pink': '#ff63d0', 'orange': '#ff9a1f', 'black': '#111111', 'blue': '#4d8dff'}
SPK = ['white', 'yellow', 'cyan', 'pink', 'green', 'orange']
EMOJI = re.compile('([\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF][\uFE0F\u200D\U0001F3FB-\U0001F3FF\U0001F000-\U0001FAFF\u2640\u2642\u2764]*)')
_F = {}


def rgb(c):
    c = COL.get(c, c).lstrip('#'); return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def font(size, path=None):
    k = (size, path)
    if k not in _F: _F[k] = ImageFont.truetype(path or os.path.join(cce.ASSETS, 'Montserrat-ExtraBold.ttf'), size)
    return _F[k]


def emoji(ch, px, folder=None):
    """picture for one emoji: from the project's own PNG pack when given (named by code, e.g. 1f62d.png), else Noto"""
    code = '-'.join(f'{ord(c):x}' for c in ch if ord(c) not in (0xfe0f,))
    for d in [folder] if folder else []:
        for f in glob.glob(os.path.join(d, '**', code + '.png'), recursive=True) + glob.glob(os.path.join(d, '**', ch + '.png'), recursive=True): return Image.open(f).convert('RGBA').resize((px, px), Image.LANCZOS)
    for f in ('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', '/usr/share/fonts/noto/NotoColorEmoji.ttf'):
        if os.path.exists(f):
            im = Image.new('RGBA', (160, 160)); ImageDraw.Draw(im).text((10, 10), ch, font=ImageFont.truetype(f, 109), embedded_color=True); b = im.getbbox()
            if b: return im.crop(b).resize((px, px), Image.LANCZOS)
    return None


def shadow(im, blur, dy, op):
    a = im.getchannel('A'); s = Image.new('RGBA', im.size); s.putalpha(a.point(lambda v: int(v * op))); s = s.filter(ImageFilter.GaussianBlur(blur)); o = Image.new('RGBA', im.size); o.paste(s, (0, dy)); o.alpha_composite(im); return o


def words_card(lines, size, width, path=None, stroke=None, show=None, lift=None):
    """lines = [[(text, colour)]]. show = how many words are visible yet (the rest keep their place but stay hidden, so a
    punchline is never on screen before it is said). -> RGBA array, tight around the full card."""
    f = font(size, path); st = stroke if stroke is not None else max(4, size // 9); gap = f.getlength(' ') * 1.05; lh = int(size * 1.16); W = width; H = lh * len(lines) + 2 * st + size // 2
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im); k = 0
    for r, ln in enumerate(lines):
        w = sum(f.getlength(t) for t, _ in ln) + gap * (len(ln) - 1); x = (W - w) / 2; y = st + r * lh + size // 8
        for t, c in ln:
            if show is None or k < show: d.text((x, y), t, font=f, fill=rgb(c) + (255,), stroke_width=st, stroke_fill=(0, 0, 0, 255))
            x += f.getlength(t) + gap; k += 1
    return np.array(shadow(im, size // 10, size // 14, .55))


def wrap(text, f, width):
    out, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if f.getlength(EMOJI.sub('MM', t)) > width and cur: out.append(cur); cur = w
        else: cur = t
    return out + [cur] if cur else out


def title(text, size, width, style='box', mark=None, path=None, emoji_dir=None, fill='white', ink='black'):
    """hook title: 'box' = rounded white label with black text, 'plain' = big stroked text"""
    f = font(size, path); pad = int(size * .55); inner = width - 2 * pad; lines = []
    for part in text.split('\n'): lines += wrap(part, f, inner)
    if len(lines) == 2 and '\n' not in text:       # balance two lines
        ws = text.split(); best = min(range(1, len(ws)), key=lambda k: max(f.getlength(' '.join(ws[:k])), f.getlength(' '.join(ws[k:])))); c = [' '.join(ws[:best]), ' '.join(ws[best:])]
        if max(f.getlength(EMOJI.sub('MM', q)) for q in c) <= inner: lines = c
    lh = int(size * 1.22); em = int(size * 1.05); mark = {cce.plain(k): v for k, v in (mark or {}).items()}
    def width_of(l): return sum(em + size * .12 if EMOJI.fullmatch(p) else f.getlength(p) for p in EMOJI.split(l) if p)
    w = int(max(width_of(l) for l in lines)); st = 0 if style == 'box' else max(5, size // 9); W, H = w + 2 * pad, lh * len(lines) + int(pad * 1.15)
    im = Image.new('RGBA', (W + 24, H + 24)); d = ImageDraw.Draw(im)
    if style == 'box': d.rounded_rectangle((12, 12, 12 + W, 12 + H), radius=int(size * .38), fill=rgb(fill) + (255,))
    base = ink if style == 'box' else 'white'
    for r, l in enumerate(lines):
        x = 12 + (W - width_of(l)) / 2; y = 12 + pad * .5 + r * lh
        for p in EMOJI.split(l):
            if not p: continue
            if EMOJI.fullmatch(p):
                e = emoji(p, em, emoji_dir)
                if e is not None: im.alpha_composite(e, (int(x + size * .06), int(y + size * .10)))
                x += em + size * .12; continue
            for tok in re.findall(r'\s+|\S+', p):
                c = mark.get(cce.plain(tok), base); d.text((x, y), tok, font=f, fill=rgb(c) + (255,), stroke_width=st, stroke_fill=(0, 0, 0, 255)); x += f.getlength(tok)
    return np.array(shadow(im, size // 7, size // 16, .35 if style == 'box' else .55))
