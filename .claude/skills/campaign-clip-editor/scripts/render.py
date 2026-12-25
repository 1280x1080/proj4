"""Build the finished video from cuts.json + the look settings in the plan.

  python3 scripts/render.py cuts.json --out final.mp4 [--draft]     (--draft: half size, fast, for a first look)

Writes final.mp4, final.voice.wav (speech only, used by check.py), final.srt and final.timeline.json.
Every look setting is optional and explained in references/plan-format.md"""
import argparse, os, re, subprocess, sys
os.environ.setdefault('OPENCV_LOG_LEVEL', 'ERROR')
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cce, framing, textart as ta

AR = 48000
BAD = re.compile(r"\b(fuck\w*|motherfuck\w*|shit\w*|bullshit|bitch\w*|cunt\w*|nigg\w*|fag\w*|pussy|dick|asshole\w*)\b", re.I)


def censor(w):
    def f(m):
        s = m.group(0); v = next((i for i, c in enumerate(s) if c.lower() in 'aeiou' and i), 1); return s[:v] + '*' + s[v + 1:]
    return BAD.sub(f, w)


# ---------------------------------------------------------------- timeline lookups
class Clock:
    def __init__(self, C): self.C = C; self.segs = C['segs']

    def at(self, v):
        """seconds on the finished video. Accepts 3.2, "w58", "w58.end", "slug:w58", "slug@33.4" (source time), "beat", "beat.end", "end", each with +0.3 / -0.2"""
        if isinstance(v, (int, float)): return float(v)
        m = re.fullmatch(r'\s*(.+?)\s*([+-]\s*\d*\.?\d+)?\s*', str(v)); key, off = m.group(1), float((m.group(2) or '0').replace(' ', ''))
        if re.fullmatch(r'\d*\.?\d+', key): return float(key) + off
        if key == 'end': return self.C['duration'] + off
        if key == 'start': return off
        end = key.endswith('.end'); key = key[:-4] if end else key
        q = re.fullmatch(r'(?:(\w+):)?w(\d+)', key)
        if q:
            for s in self.segs:
                if q.group(1) and s['src'] != q.group(1): continue
                for w in s['words']:
                    if w['i'] == int(q.group(2)): return (w['e'] if end else w['s']) + off
            cce.die(f'"{v}": that word is not in the edit')
        q = re.fullmatch(r'(\w+)@(\d*\.?\d+)', key)
        if q:
            t = float(q.group(2))
            for s in self.segs:
                if s['src'] == q.group(1) and s['in'] - .02 <= t <= s['out'] + .02: return s['t0'] + (t - s['in']) / float(s['opt'].get('speed', 1)) + off
            cce.die(f'"{v}": that source moment is not in the edit')
        b = [s for s in self.segs if s['beat'] == key]
        if not b: cce.die(f'cannot place "{v}". Use a number, a word (w12), a beat name or source@seconds')
        return (b[-1]['t1'] if end else b[0]['t0']) + off


# ---------------------------------------------------------------- picture
def crop_to(f, cx, cy, cw, ch, W, H):
    h, w = f.shape[:2]; cw, ch = min(cw, w), min(ch, h); x0 = min(max(0.0, cx - cw / 2), w - cw); y0 = min(max(0.0, cy - ch / 2), h - ch)
    M = np.array([[W / cw, 0, -x0 * W / cw], [0, H / ch, -y0 * H / ch]], np.float32)
    big = cw > W * 1.6
    if big: xi, yi = int(round(x0)), int(round(y0)); return cv2.resize(f[yi:yi + int(ch), xi:xi + int(cw)], (W, H), interpolation=cv2.INTER_AREA)
    return cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_CUBIC if cw < W * .9 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


class View:
    """how one source range is framed for the whole time it is on screen"""
    def __init__(self, path, m, a, b, V, regions, opt, shots, talk, scale, S):
        self.m = m; self.a = a; self.V = V; self.scale = scale; self.rate = 8.0; self.opt = opt; w, h = m['w'], m['h']
        self.layout = opt.get('layout') or V.get('layout', 'auto'); reg = regions or {}
        if self.layout == 'auto':
            self.layout = 'split' if reg.get('cam') and reg.get('game') else 'fill' if (w <= h * 1.25 or m.get('layout', {}).get('faces', 0) > .3) else 'fit'
        self.reg = reg; W, H = S; self.W, self.H = W, H
        need = self.layout in ('fill', 'box') and not opt.get('focus'); self.X = self.Y = self.F = None
        rel = [s - a for s in shots if a < s < b]; self.cuts = rel; self.shot = 0; self.small = None; self.dif = []
        if need:
            rows = framing.faces(path, m, a, b, self.rate); self.X, self.Y, self.F, self.ok = framing.path_for(rows, self.rate, rel, talk, opt.get('prefer'))
        if self.layout in ('cam',) or (self.layout == 'split' and reg.get('cam')):
            rows = framing.faces(path, m, a, b, 4.0, box=reg['cam']); x, y, f, ok = framing.path_for(rows, 4.0, rel, talk); self.cam_face = (float(np.nanmedian(x)), float(np.nanmedian(y)), float(np.nanmedian(f))) if ok.any() else None
            c = reg['cam']; big = self.cam_face[2] / max(.01, c[3] - c[1]) if self.cam_face else 0; self.cam_card = big > .36 or H / max(1, (c[3] - c[1]) * h) > 4.4 * scale      # a full-screen crop would be all nose and pixels

    def head_box(self, box, asp):
        """the widest crop of this shape inside the facecam, with the head in it"""
        cw, ch = box[2] - box[0], box[3] - box[1]; pa = asp * self.m['h'] / self.m['w']; hh = min(ch, cw / pa); ww = hh * pa; fx, fy, _ = self.cam_face or ((box[0] + box[2]) / 2, (box[1] + box[3]) / 2, 0)
        x0 = min(max(box[0], fx - ww / 2), box[2] - ww); y0 = min(max(box[1], fy - hh * .45), box[3] - hh); return x0, y0, x0 + ww, y0 + hh

    def on_blur(self, src, g, H, W, y):
        """a picture on a blurred, darker copy of its surroundings (or a plain colour)"""
        bg = self.V.get('bg', 'blur'); bh, bw = g.shape[:2]
        if bg == 'blur': h, w = src.shape[:2]; s = self.panel(cv2.resize(src, (max(2, w // 6), max(2, h // 6)), interpolation=cv2.INTER_AREA), (0, 0, 1, 1), W // 6, H // 6, 0, 1.0, False); o = cv2.resize(cv2.GaussianBlur(s, (0, 0), 7), (W, H), interpolation=cv2.INTER_LINEAR); o = cv2.convertScaleAbs(o, alpha=.55)
        else: o = np.empty((H, W, 3), np.uint8); o[:] = ta.rgb(bg)
        y = min(max(0, int(H * y - bh / 2)), H - bh); x = (W - bw) // 2; o[y:y + bh, x:x + bw] = g; return o

    def face(self, t):
        if self.opt.get('focus'): return self.opt['focus'][0], self.opt['focus'][1], None
        if self.X is None or not len(self.X): return None
        n = len(self.X); e = [0] + [min(n - 1, int(round(c * self.rate))) for c in self.cuts] + [n]; lo, hi = e[self.shot], max(e[self.shot], e[self.shot + 1] - 1)      # only look at this shot's own path
        k = min(hi, max(lo, (t - self.a) * self.rate)); i = min(hi, int(k)); j = min(hi, i + 1); fr = k - i
        if not self.ok[i]: return None
        if not self.ok[j]: j = i
        return self.X[i] * (1 - fr) + self.X[j] * fr, self.Y[i] * (1 - fr) + self.Y[j] * fr, self.F[i]

    def watch(self, f, u, step):
        """the framing must change on exactly the frame where the source changes angle, not one frame later"""
        g = cv2.resize(f, (24, 24), interpolation=cv2.INTER_AREA).astype(np.int16); d = float(np.abs(g - self.small).mean()) if self.small is not None else 0.0; self.small = g
        while self.shot < len(self.cuts) and u >= self.cuts[self.shot] - 2.6 * step:
            if (d > 6 and d > 2.5 * (np.median(self.dif[-8:]) if self.dif else 0) + 2) or u >= self.cuts[self.shot] + 1.6 * step: self.shot += 1; d = 0.0
            else: break
        self.dif.append(d)

    def panel(self, f, box, W, H, t, z, follow):
        """crop region `box` of the frame to W x H, centred on the face when there is one"""
        h, w = f.shape[:2]; bx0, by0, bx1, by1 = box[0] * w, box[1] * h, box[2] * w, box[3] * h; bw, bh = bx1 - bx0, by1 - by0; asp = W / H
        cw, ch = (bh * asp, bh) if bw / bh > asp else (bw, bw / asp); fc = self.face(t) if follow else None
        cw, ch = cw / z, ch / z; cx, cy = (bx0 + bx1) / 2, (by0 + by1) / 2
        if fc is not None:
            cx = fc[0] * w; cy = (fc[1] * h + (0 if self.opt.get('focus') else ch * (.5 - self.V.get('head_y', .40)))) if ch < bh * .995 else cy
        cx = min(max(cx, bx0 + cw / 2), bx1 - cw / 2); cy = min(max(cy, by0 + ch / 2), by1 - ch / 2); return crop_to(f, cx, cy, cw, ch, W, H)

    def draw(self, f, t, z):
        W, H = self.W, self.H; L = self.layout; full = (0, 0, 1, 1)
        if self.opt.get('mirror'): f = f[:, ::-1]
        if L == 'fill': return self.panel(f, self.reg.get('main', full), W, H, t, z, True)
        if L in ('cam', 'game'):
            box = self.reg.get(L) or cce.die(f'layout {L} needs regions.{L}')
            if L == 'game' or self.opt.get('focus'): return self.panel(f, box, W, H, t, z, bool(self.opt.get('focus')))
            if not self.cam_card: return self.panel(f, self.head_box(box, W / H), W, H, t, z, False)
            h, w = f.shape[:2]; asp = min(W / (H * .5), (box[2] - box[0]) * w / max(1, (box[3] - box[1]) * h) / 1.12); bh = min(int(W / asp), int(H * .72)); return self.on_blur(f[int(box[1] * h):int(box[3] * h), int(box[0] * w):int(box[2] * w)], self.panel(f, self.head_box(box, W / bh), W, bh, t, z, False), H, W, .42)
        if L == 'split':
            r = self.V.get('split', .5); bar = int(self.V.get('bar', 10) * self.scale); h1 = int(H * r - bar / 2); o = np.full((H, W, 3), 255, np.uint8); cam = self.reg['cam']
            if self.cam_face: cam = self.head_box(cam, W / h1)
            o[:h1] = self.panel(f, cam, W, h1, t, z, False); o[h1 + bar:] = self.panel(f, self.reg['game'], W, H - h1 - bar, t, 1.0, False); return o
        # fit / box: whole picture (or a square) on a blurred copy or a plain colour
        h, w = f.shape[:2]
        if L == 'box': bw = W; bh = int(W / float(self.V.get('box_aspect', 1.0))); g = self.panel(f, full, bw, bh, t, z, True)
        else:
            k = min(W / w, H / h) ; bw, bh = int(w * k) // 2 * 2, int(h * k) // 2 * 2; g = cv2.resize(f, (bw, bh), interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC)
        return self.on_blur(f, g, H, W, self.V.get('pic_y', .5))


def blend(F, P, x, y, op=1.0):
    h, w = P.shape[:2]; H, W = F.shape[:2]; x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0 or op <= 0: return
    p = P[y0 - y:y1 - y, x0 - x:x1 - x]; a = p[..., 3:4].astype(np.uint16)
    if op < 1: a = (a * op).astype(np.uint16)
    r = F[y0:y1, x0:x1]; r[:] = ((r.astype(np.uint16) * (255 - a) + p[..., :3].astype(np.uint16) * a + 127) // 255).astype(np.uint8)


def scaled(P, k):
    if abs(k - 1) < .004: return P
    return cv2.resize(P, (max(2, int(P.shape[1] * k)), max(2, int(P.shape[0] * k))), interpolation=cv2.INTER_LINEAR)


# ---------------------------------------------------------------- captions
def fixes(cap, C):
    fx = {}
    for k, v in (cap.get('fix') or {}).items(): fx[k if re.fullmatch(r'(\w+:)?w\d+', k) else cce.plain(k)] = v
    out = []
    for s in C['segs']:
        for w in s['words']:
            t = fx.get(f'{s["src"]}:w{w["i"]}', fx.get(f'w{w["i"]}', None))
            if t is None:
                t = fx.get(cce.plain(w['w'])); t = None if t is None else t + (re.search(r'[.,?!]*$', w['w']).group(0) if t else '')
            t = w['w'] if t is None else t
            if t.strip(): out.append(dict(w, text=t.strip(), beat=s['beat'], src=s['src']))
    for a in cap.get('add') or []:      # a line the recogniser never caught
        t = Clock(C).at(a['at']); tx = a['text'].split(); d = float(a.get('dur', .28 * len(tx))) / max(1, len(tx)); sg = next((q for q in C['segs'] if q['t0'] - .01 <= t < q['t1']), C['segs'][-1])
        out += [dict(i=-1, w=q, s=round(t + k * d, 3), e=round(t + (k + 1) * d - .02, 3), spk=a.get('spk'), lp=0, text=q, beat=sg['beat'], src=sg['src']) for k, q in enumerate(tx)]
    return sorted(out, key=lambda w: w['s'])


def cards(words, cap):
    """group words the way people read them: phrases end at punctuation, pauses and new speakers; long phrases are split evenly"""
    mw = int(cap.get('max_words', {'word': 2}.get(cap.get('style', 'bold'), 4))); mc = int(cap.get('max_chars', 14 if cap.get('style') == 'word' else 24)); P = []
    for w in words:
        p = P[-1][-1] if P else None
        brk = p is None or p['text'][-1:] in '.?!' or (p['text'][-1:] in ',;:' and len(P[-1]) >= 2) or w['s'] - p['e'] > .38 or p['beat'] != w['beat'] or (p.get('spk') != w.get('spk') and None not in (p.get('spk'), w.get('spk')))
        if brk: P.append([w])
        else: P[-1].append(w)
    out = []
    for ph in P:
        n = len(ph); L = [len(w['text']) for w in ph]; cost = [0.0] + [1e9] * n; prev = [0] * (n + 1); total = sum(L) + n - 1; k = max(1, int(np.ceil(n / mw)), int(np.ceil(total / mc))); ideal = total / k
        for j in range(1, n + 1):
            for i in range(max(0, j - mw - 1), j):
                c = sum(L[i:j]) + j - i - 1; over = max(0, c - mc) * 30 * (j - i > 1) + max(0, j - i - mw) * 60
                v = cost[i] + (c - ideal) ** 2 / 10 + over + 4 + (6 if j - i == 1 and n > 1 and c < 6 else 0)
                if v < cost[j]: cost[j] = v; prev[j] = i
        cut, j = [], n
        while j: cut.append((prev[j], j)); j = prev[j]
        out += [ph[i:j] for i, j in reversed(cut)]
    return out


def caption_layers(C, plan, W, H, scale, metas):
    cap = plan.get('captions', {}); cap = {'style': cap} if isinstance(cap, str) else cap; style = cap.get('style', 'bold')
    if style == 'off': return [], []
    words = fixes(cap, C); G = cards(words, cap); size = int(cap.get('size', 84 if style == 'word' else 72) * W / 1080); mark = {cce.plain(k): v for k, v in (cap.get('mark') or {}).items()}; up = cap.get('upper', True); L, srt = [], []
    y = float(cap.get('y', plan.get('video', {}).get('caption_y', .60))); spk = sorted({w.get('spk') for w in words if w.get('spk') is not None}); order = {s: k for k, s in enumerate(spk)}
    V = plan.get('video', {})
    def height(sg):
        """captions sit below the mouth: under the picture when it does not fill the screen"""
        lay = sg['opt'].get('layout', V.get('layout')) if sg else None; m = metas[sg['src']] if sg else None
        if lay == 'cam': return float(cap.get('cam_y', .735))
        if 'y' in cap or 'caption_y' in V: return y
        if lay == 'fit' or (lay in (None, 'auto') and m['w'] > m['h'] * 1.25 and not plan.get('regions', {}).get(sg['src']) and m.get('layout', {}).get('faces', 0) <= .3): return min(.74, V.get('pic_y', .5) + min(.5, W * m['h'] / m['w'] / H / 2) + .05) if m['w'] > m['h'] else y
        return y
    for gi, c in enumerate(G):
        tx = []
        for w in c:
            t = censor(w['text']) if cap.get('censor', True) else w['text']; t = re.sub(r'[.,;:]+$', '', t) if style != 'plain' else t; t = t.upper() if up else t
            base = ta.SPK[order.get(w.get('spk'), 0) % len(ta.SPK)] if cap.get('colors') == 'speaker' else cap.get('color', 'white'); tx.append((t, mark.get(cce.plain(w['text']), base)))
        path = cap.get('font'); f = ta.font(size, path); maxw = W * .86; lines, cur = [], []
        for t in tx:
            if cur and f.getlength(' '.join(q[0] for q in cur + [t])) > maxw: lines.append(cur); cur = [t]
            else: cur.append(t)
        lines.append(cur)
        if len(lines) == 1 and f.getlength(' '.join(q[0] for q in tx)) > maxw * .82 and len(tx) >= 3: k = max(range(1, len(tx)), key=lambda k: -abs(f.getlength(' '.join(q[0] for q in tx[:k])) - f.getlength(' '.join(q[0] for q in tx[k:])))); lines = [tx[:k], tx[k:]]
        sz = size
        while max(ta.font(sz, path).getlength(' '.join(q[0] for q in l)) for l in lines) > W * .92 and sz > 20: sz -= 4
        t_end = min(c[-1]['e'] + .28, c[-1]['s'] + 1.0 + .04 * len(c[-1]['text'])); nx = G[gi + 1][0]['s'] - .03 if gi + 1 < len(G) else C['duration']; t_end = min(t_end, nx)
        sg = next((q for q in C['segs'] if q['t0'] - .01 <= c[-1]['s'] < q['t1'] + .01), None)      # a caption never hangs over into the next picture
        if sg: t_end = min(t_end, max(c[-1]['e'], sg['t1']))
        cy_ = height(sg)
        act = cap.get('active', 'yellow' if cap.get('colors') != 'speaker' and not mark else None)
        for k, w in enumerate(c):
            t0 = w['s'] - (.03 if k == 0 else .02); t1 = c[k + 1]['s'] - .02 if k + 1 < len(c) else t_end; ll, n = [], 0
            for l in lines:
                r = []
                for t, col in l: r.append((t, act if (act and n == k and col == cap.get('color', 'white') and len(c) > 1) else col)); n += 1
                ll.append(r)
            im = ta.words_card(ll, sz, W, path, show=k + 1); L.append(dict(t0=t0, t1=max(t0 + .04, t1), im=im, cx=W // 2, cy=int(H * cy_), pop=.94 if k == 0 else 1.0, z=5))
        srt.append((c[0]['s'], t_end, ' '.join(t for t, _ in tx)))
    return L, srt


# ---------------------------------------------------------------- sound
def rms_db(x):
    e = cce.env_db(x.mean(1) if x.ndim > 1 else x, win=2400, hop=1200); e = e[e > -55]; return float(np.percentile(e, 80)) if len(e) else -60.0


def load(path):
    if not os.path.exists(path): cce.die(f'sound file not found: {path}')
    return cce.pcm(path, AR, 2)


def lead_trim(x):
    e = np.abs(x).max(1); pk = e.max() if len(e) else 0; i = np.flatnonzero(e > max(.004, pk * .06)); return x[max(0, i[0] - 24):] if len(i) else x


def voice_mix(C, metas):
    n = int(round(C['duration'] * AR)); out = np.zeros((n + AR, 2), np.float32); segs = C['segs']; gains = {}
    for s in segs:   # one level per source, so jumps between files don't change volume but a scream stays a scream
        if s['src'] not in gains and s['words'] and metas[s['src']]['audio']: gains[s['src']] = []
        for w in s['words']: gains[s['src']].append(w['i'])
    lv = {}
    for name, ids in gains.items():
        m = metas[name]; W = cce.jload(os.path.join(m['_dir'], 'words.json')); a = [W[i] for i in sorted(set(ids))]; x = cce.pcm(m['path'], cce.SR, 1, max(0, a[0]['s'] - .5), min(120, a[-1]['e'] - a[0]['s'] + 1)); o = max(0, a[0]['s'] - .5); e = cce.env_db(x, win=800)
        q = np.concatenate([e[int((w['s'] - o) / cce.HOP_S):int((w['e'] - o) / cce.HOP_S)] for w in a if w['e'] - o < 120] or [np.array([-25.0])]); lv[name] = float(np.percentile(q, 70)) if len(q) else -25.0
    for k, s in enumerate(segs):
        m = metas[s['src']]; sp = float(s['opt'].get('speed', 1)); a, d = s['in'], s['out'] - s['in']
        if not m['audio'] or s['opt'].get('mute'): continue
        j_in = next((j for j in C['joins'] if abs(j['t'] - s['t0']) < .0015), None); j_out = next((j for j in C['joins'] if abs(j['t'] - s['t1']) < .0015), None)
        def fade(j, grade, out):
            """(sound kept past the cut, fade inside it): a word cut mid-breath may ring out under the next line instead of stopping dead"""
            if j and j['kind'] == 'through': return .008, .008
            return (.010, .010) if j is None or grade == 'clean' else (.025, .004) if out else (.012, .004)
        (e0, i0), (e1, i1) = fade(j_in, s['grade'][0], False), fade(j_out, s['grade'][1], True); ss = max(0.0, a - e0 * sp); lead = (a - ss) / sp; x = cce.pcm(m['path'], AR, 2, ss, d + (lead + e1) * sp + .05); N = int(round((s['t1'] - s['t0'] + lead + e1) * AR))
        if sp != 1: t = np.arange(N) * sp; x = np.stack([np.interp(t, np.arange(len(x)), x[:, c]) for c in (0, 1)], 1).astype(np.float32)
        g = float(np.clip(-20.0 - lv.get(s['src'], -20.0), -14, 14)) + float(s['opt'].get('gain', 0)); x = x[:N]; r = np.ones(len(x), np.float32); q0, q1 = min(len(r), int((lead + i0) * AR)), min(len(r), int((e1 + i1) * AR))
        for j, q, side in ((j_in, q0, 0), (j_out, q1, 1)):
            u = np.linspace(0, 1, q, dtype=np.float32); f = u if (j and j['kind'] == 'through') else np.sin(u * np.pi / 2)
            if q and side == 0: r[:q] *= f
            elif q: r[-q:] *= f[::-1]
        x = x * (10 ** (g / 20)) * r[:, None]; i = int(round((s['t0'] - lead) * AR)); c = max(0, -i); i = max(0, i); e = min(len(out), i + len(x) - c); out[i:e] += x[c:c + e - i]
    return out[:n]


def soft_compress(x):
    """gentle levelling: quiet lines come up, shouts stay loud but don't clip"""
    e = cce.env_db(x.mean(1), win=2400, hop=480); th = -24.0; g = np.where(e > th, -(e - th) * .38, 0) + 3.0; g = np.convolve(np.pad(g, 6, mode='edge'), np.ones(13) / 13, 'valid'); t = np.arange(len(x)); return x * (10 ** (np.interp(t, np.arange(len(g)) * 480 + 240, g) / 20))[:, None].astype(np.float32)


def master(raw, out, target=-14.0):
    """to the target loudness with a true-peak safe ceiling"""
    def lufs(p):
        r = subprocess.run(['ffmpeg', '-nostdin', '-hide_banner', '-i', p, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True).stderr.decode(); m = re.findall(r'I:\s+(-?[\d.]+) LUFS', r); return float(m[-1]) if m else -70.0
    g = 0.0; cur = lufs(raw)
    for _ in range(3):
        g += float(np.clip(target - cur, -24, 24)); cce.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', raw, '-af', f'volume={g:.2f}dB,alimiter=limit=0.84:attack=3:release=60:level=false', '-ar', str(AR), out]); cur = lufs(out)
        if abs(cur - target) < .4: break
    return g


def save_wav(p, x):
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(AR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s16le', p], input=np.clip(x, -1, 1).astype(np.float32).tobytes(), check=True)


def mix(C, plan, metas, clk, base, tmp):
    v = soft_compress(voice_mix(C, metas)); vdb = rms_db(v); n = len(v); out = v.copy(); log = []
    P = lambda f: f if os.path.isabs(f) else os.path.join(base, f)
    mu = plan.get('music')
    if mu:
        x = load(P(mu['file'])); st = float(mu.get('start', 0)); at = 0.0
        if 'drop_at' in mu: st = float(mu['drop_in_song']) - clk.at(mu['drop_at'])
        if st < 0: at = -st; st = 0.0
        x = x[int(st * AR):]; at = int(at * AR)
        while len(x) < n - at: x = np.concatenate([x, load(P(mu['file']))])
        x = x[:n - at]; g = vdb + float(mu.get('gain', -17)) - rms_db(x); bed = np.zeros_like(out); bed[at:at + len(x)] = x * 10 ** (g / 20)
        if mu.get('duck', True):
            e = cce.env_db(v.mean(1), win=4800, hop=480); on = (e > vdb - 18).astype(float); k = np.exp(-np.arange(60) / 18); on = np.minimum(1, np.convolve(on, k / k.max(), 'full')[:len(on)]); on = np.convolve(np.pad(on, 5, mode='edge'), np.ones(11) / 11, 'valid'); bed *= (10 ** (-float(mu.get('duck_db', 5)) * np.interp(np.arange(n), np.arange(len(on)) * 480, on) / 20))[:, None]
        for sw in mu.get('swells', []): a, b = clk.at(sw['at']), clk.at(sw.get('to', 'end')); bed[int(a * AR):int(b * AR)] *= 10 ** (float(sw.get('db', 6)) / 20)
        out += bed; log.append(('music', at / AR, mu['file']))
    for s in plan.get('sfx', []):
        x = lead_trim(load(P(s['file']))); x = x[int(float(s.get('skip', 0)) * AR):]
        if s.get('dur'): x = x[:int(float(s['dur']) * AR)].copy(); f = min(len(x), int(.04 * AR)); x[-f:] *= np.linspace(1, 0, f)[:, None]
        t = clk.at(s['at']); e = cce.env_db(x.mean(1), win=2400, hop=600); g = vdb + float(s.get('gain', -5)) - float(e.max())
        if s.get('end_at_cue'): t -= len(x) / AR
        i = int(t * AR); c = max(0, -i); i = max(0, i); q = min(n, i + len(x) - c)
        if q > i: out[i:q] += x[c:c + q - i] * 10 ** (g / 20); log.append(('sfx', round(t, 2), s['file']))
    f = int(.012 * AR); out[-f:] *= np.linspace(1, 0, f)[:, None]; save_wav(tmp + '.raw.wav', out * .5); g = master(tmp + '.raw.wav', tmp + '.wav', float(plan.get('loudness', -14))); save_wav(tmp + '.voice.wav', v * .5); os.remove(tmp + '.raw.wav'); return log


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(); ap.add_argument('cuts'); ap.add_argument('--out', default='final.mp4'); ap.add_argument('--draft', action='store_true'); ap.add_argument('--plan'); a = ap.parse_args()
    C = cce.jload(a.cuts); pp = a.plan or C['plan']; plan = cce.jload(pp); base = os.path.dirname(os.path.abspath(pp)); work = plan.get('work', 'work'); work = work if os.path.isabs(work) else os.path.join(base, work)
    metas = {}
    for s in C['segs'] + plan.get('cutaways', []):
        if s['src'] not in metas: m = cce.jload(os.path.join(work, s['src'], 'meta.json')); m['_dir'] = os.path.join(work, s['src']); m['_shots'] = cce.jload(os.path.join(m['_dir'], 'pulse.json'))['shots']; metas[s['src']] = m
    V = plan.get('video', {}); fps = float(V.get('fps', C['fps'])); W, H = V.get('size', [1080, 1920]); scale = 1.0
    if a.draft: W, H, scale = W // 2 // 2 * 2, H // 2 // 2 * 2, .5
    clk = Clock(C); N = int(round(C['duration'] * fps)); segs = C['segs']; regs = plan.get('regions', {}); tmp = a.out[:-4] if a.out.endswith('.mp4') else a.out
    # The picture may change a little before or after the sound does (J and L cuts), but it must never leave a few frames of
    # another camera angle at an edge ("flash frames"): try small shifts until both sides are clean, else freeze the clean frame
    FL = .34; one = 1 / fps; spd = lambda s: float(s['opt'].get('speed', 1)); src_cut = lambda s, a, b: [c for c in metas[s['src']]['_shots'] if a < c < b]
    def slivers(p, s, d):
        """seconds of a stray angle left just before and just after a picture change that comes d seconds after the sound change"""
        po, si = (p['out'] + d * spd(p) if p else 0), (s['in'] + d * spd(s) if s else 0); a = src_cut(p, max(p['in'], po - FL * spd(p)), po - .012) if p else []; b = src_cut(s, si + .012, min(s['out'], si + FL * spd(s))) if s else []
        return (po - a[0]) / spd(p) if a else 0.0, (b[-1] - si) / spd(s) if b else 0.0
    B = [0.0]; hold = [[0.0, 0.0] for _ in segs]
    for k, s in enumerate(segs):
        if k:
            p = segs[k - 1]; want = float(s['opt'].get('sound_first', 0)) - float(s['opt'].get('picture_first', 0)); d = want
            lo, hi = B[-1] + min(FL, p['t1'] - p['t0']) - s['t0'], s['t1'] - min(FL, s['t1'] - s['t0']) - s['t0']; d = max(min(d, hi), lo) if lo < hi else 0.0      # every picture stays long enough to be seen
            fits = lambda d: lo <= d <= hi and (d <= 0 or p['out'] + d * spd(p) < metas[p['src']]['duration'] - .05) and (d >= 0 or s['in'] + d * spd(s) >= 0)
            if not any(abs(j['t'] - s['t0']) < .0015 and j['kind'] == 'through' for j in C['joins']) and any(slivers(p, s, d)):
                near = [(c - p['out']) / spd(p) - one for c in src_cut(p, p['out'] - 1, p['out'] + 1)] + [(c - s['in']) / spd(s) + one for c in src_cut(s, s['in'] - 1, s['in'] + 1)]
                was = d; d = next((q for q in sorted(near, key=lambda q: abs(q - want)) if abs(q - want) < FL + 2 * one and fits(q) and not any(slivers(p, s, q))), None)
                if d is None: d = was; hold[k - 1][1], hold[k][0] = [q + one if q else 0.0 for q in slivers(p, s, d)]
            B.append(min(max(s['t0'] + d, B[-1] + .1), s['t1'] - .1))
        else: q = slivers(None, s, 0)[1]; hold[k][0] = q + one if q else 0.0
        if k == len(segs) - 1: q = slivers(s, None, 0)[0]; hold[k][1] = q + one if q else 0.0
    B.append(C['duration']); shots = []
    for k, s in enumerate(segs):
        sp = spd(s); t0, t1 = B[k], B[k + 1]; shots.append(dict(s=s, t0=t0, t1=t1, src0=s['in'] + (t0 - s['t0']) * sp, sp=sp, h0=hold[k][0], h1=hold[k][1], kind=next((j['kind'] for j in C['joins'] if abs(j['t'] - s['t0']) < .0015), 'cut')))
    for c in plan.get('cutaways', []):   # picture from somewhere else while the sound carries on
        t0 = clk.at(c['at']); s0 = float(c['time'][0]); d = float(c.get('dur', c['time'][1] - s0)); q = next((q for q in shots if q['t0'] <= t0 < q['t1']), None); have = metas[c['src']]['duration'] - .05
        if q and 0 < t0 - q['t0'] < FL:      # a blink of the main picture before it: start the cutaway with that picture
            x = t0 - q['t0']; t0 = q['t0']; d += x; s0 -= x if s0 >= x and not src_cut(c, s0 - x, s0 + .012) else 0
        q = next((q for q in shots if q['t0'] <= t0 + d < q['t1']), None)
        if q and 0 < q['t1'] - t0 - d < FL: d = q['t1'] - t0      # or a blink after it: stay until the next picture
        if q:      # the main picture is about to change angle anyway: stay on the cutaway until then
            x = q['src0'] + (t0 + d - q['t0']) * q['sp']; e = [(v - x) / q['sp'] + one for v in src_cut(q['s'], x + .012, x + FL * q['sp'])]
            if e and not src_cut(c, s0 + d - .012, s0 + d + e[-1] + .02) and s0 + d + e[-1] < metas[c['src']]['duration'] - .05: d += e[-1]
        new = []
        for q in shots:
            if q['t1'] <= t0 or q['t0'] >= t0 + d: new.append(q); continue
            if q['t0'] < t0 - .5 * one: x = q['src0'] + (t0 - q['t0']) * q['sp']; e = src_cut(q['s'], x - FL * q['sp'], x - .012); new.append(dict(q, t1=t0, h1=(x - e[0]) / q['sp'] + one if e and (x - e[0]) / q['sp'] < t0 - q['t0'] - .1 else 0.0))
            if q['t1'] > t0 + d + .5 * one: x = q['src0'] + (t0 + d - q['t0']) * q['sp']; e = src_cut(q['s'], x + .012, x + FL * q['sp']); new.append(dict(q, t0=t0 + d, src0=x, h0=(e[-1] - x) / q['sp'] + one if e and (e[-1] - x) / q['sp'] < q['t1'] - t0 - d - .1 else 0.0, kind='cut'))
        e0, e1 = src_cut(c, s0 + .012, s0 + FL), src_cut(c, s0 + d - FL, s0 + d - .012)
        new.append(dict(s=dict(src=c['src'], path=metas[c['src']]['path'], opt=c, words=[], beat='cutaway', role='cutaway'), t0=t0, t1=min(C['duration'], t0 + d), src0=s0, sp=1.0, h0=e0[-1] - s0 + one if e0 else 0.0, h1=max(s0 + d - e1[0] + one if e1 else 0.0, s0 + d - have), kind='cut')); shots = sorted(new, key=lambda q: q['t0'])
    # hide jump cuts: every other piece of the same shot is a little closer
    zmode = V.get('zooms', 'auto'); zj = float(V.get('jump_zoom', 1.13)); level = 0
    for k, q in enumerate(shots):
        if q['kind'] == 'jump' and zmode == 'auto': level ^= int(min(q['t1'] - q['t0'], shots[k - 1]['t1'] - shots[k - 1]['t0']) > .45)      # no blinking on tiny pieces
        elif q['kind'] == 'cut': level = 0
        q['z'] = (zj if level else 1.0) * float(q['s']['opt'].get('zoom', 1)); q['jump'] = level
    punches = [dict(t=clk.at(p['at']), to=float(p.get('to', 1.18)), dur=float(p.get('dur', .5))) for p in plan.get('punch', [])]
    layers, srt = caption_layers(C, plan, W, H, scale, metas); em = V.get('emoji_dir'); em = em if not em or os.path.isabs(em) else os.path.join(base, em)
    ti = plan.get('title')
    if ti:
        ti = {'text': ti} if isinstance(ti, str) else ti; im = ta.title(ti['text'], int(ti.get('size', 54) * W / 1080), int(W * ti.get('width', .86)), ti.get('style', 'box'), ti.get('mark'), ti.get('font'), em)
        layers.append(dict(t0=clk.at(ti.get('at', 0)), t1=clk.at(ti.get('until', 'end')), im=im, cx=W // 2, cy=int(H * float(ti.get('y', .17))), pop=1.0, z=6))
    for t in plan.get('text', []):
        t0 = clk.at(t['at']); im = ta.title(t['text'], int(t.get('size', 66) * W / 1080), int(W * .9), t.get('style', 'plain'), t.get('mark') or ({w: t.get('color', 'yellow') for w in t['text'].split()} if t.get('style', 'plain') == 'plain' else None), t.get('font'), em); layers.append(dict(t0=t0, t1=t0 + float(t.get('dur', 1.3)), im=im, cx=int(W * float(t.get('x', .5))), cy=int(H * float(t.get('y', .36))), pop=.7, z=7))
    for g in plan.get('images', []):
        f = g['file'] if os.path.isabs(g['file']) else os.path.join(base, g['file']); im = cv2.imread(f, cv2.IMREAD_UNCHANGED)
        if im is None: cce.die(f'picture not found: {f}')
        im = cv2.cvtColor(im, cv2.COLOR_BGRA2RGBA if im.shape[2] == 4 else cv2.COLOR_BGR2RGBA); k = float(g.get('w', .45)) * W / im.shape[1]; im = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC); t0 = clk.at(g['at']); layers.append(dict(t0=t0, t1=t0 + float(g.get('dur', 1.5)), im=im, cx=int(W * float(g.get('x', .5))), cy=int(H * float(g.get('y', .34))), pop=.6, z=4))
    layers.sort(key=lambda l: l['z']); flashes = [dict(t=clk.at(f['at']), dur=float(f.get('dur', .22)), op=float(f.get('strength', .6)), col=ta.rgb(f.get('color', 'white'))) for f in plan.get('flash', [])]
    enc = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', f'{fps:g}', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast' if a.draft else 'medium', '-crf', '26' if a.draft else '18', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', tmp + '.video.mp4'], stdin=subprocess.PIPE)
    n = 0; frames_log = []
    for q in shots:
        s = q['s']; m = metas[s['src']]; n0, n1 = int(round(q['t0'] * fps)), min(N, int(round(q['t1'] * fps)))
        if n1 <= n: continue
        n0 = max(n, n0); cnt = n1 - n0; st = max(0.0, q['src0'] + (n0 / fps - q['t0']) * q['sp']); k0 = int(np.ceil(q['h0'] * fps - .2)) if q['h0'] else 0; k1 = cnt - (int(np.ceil(q['h1'] * fps + .2)) if q['h1'] else 0); st0 = st; st += (k0 / fps + .001) * q['sp'] if k0 else 0; L = max(1, cnt - k0) / fps * q['sp']; dw, dh = m['w'], m['h']; mx = 1920 if max(m['w'], m['h']) > 2200 else 0
        if mx and not regs.get(s['src']): k = mx / max(dw, dh); dw, dh = int(dw * k) // 2 * 2, int(dh * k) // 2 * 2
        talk = [any(w['s'] - .1 <= n0 / fps + k / 8.0 / q['sp'] <= w['e'] + .1 for w in s['words']) for k in range(int(L * 8) + 2)] if s['words'] else None
        view = View(m['path'], dict(m), st, st + L, V, regs.get(s['src']), s['opt'], m['_shots'], talk, scale, (W, H)); push = s['opt'].get('push'); z0 = q['z'] if (view.layout not in ('fill', 'box') or (view.X is not None and view.ok.any()) or s['opt'].get('focus')) else 1 + (q['z'] - 1) * .7
        cmd = ['ffmpeg', '-nostdin', '-v', 'fatal', '-ss', f'{st:.4f}', '-i', m['path'], '-t', f'{L + 1.0:.4f}', '-an', '-vf', f'fps={fps / q["sp"]:.6f},{cce.scaler(m, dw, dh)}', '-frames:v', str(cnt), '-pix_fmt', 'rgb24', '-f', 'rawvideo', '-']; p = subprocess.Popen(cmd, stdout=subprocess.PIPE, bufsize=dw * dh * 3 * 2); last = None
        frames_log.append(dict(t0=n0 / fps, t1=n1 / fps, src=s['src'], layout=view.layout, z=round(z0, 3), kind=q['kind'], beat=s['beat'], face=bool(view.X is not None and view.ok.any())))
        for k in range(cnt):
            still = (last is not None and k < k0 + 1 and k0) or k >= k1       # hold the clean frame at a flash-frame edge
            b = b'' if still else p.stdout.read(dw * dh * 3)
            if len(b) == dw * dh * 3 and not (s['opt'].get('freeze') and last is not None): last = np.frombuffer(b, np.uint8).reshape(dh, dw, 3)
            if last is None: last = np.zeros((dh, dw, 3), np.uint8); print(f'! no picture from {os.path.basename(m["path"])} at {st:.1f}s')
            t = (n0 + k) / fps; z = z0
            if zmode != 'off':
                if push: u = k / max(1, cnt - 1); z *= push[0] + (push[1] - push[0]) * (u * u * (3 - 2 * u))
                for pc in punches:
                    d = t - pc['t']
                    if 0 <= d < pc['dur']: z *= 1 + (pc['to'] - 1) * (min(1, (d + 1 / fps) / .07) if d < pc['dur'] - .16 else (pc['dur'] - d) / .16)
            else: z = 1.0
            if len(b): view.watch(last, max(0, k - k0) / fps * q['sp'], q['sp'] / fps)
            F = view.draw(last, st + min(max(0, k - k0), max(0, k1 - k0 - 1)) / fps * q['sp'], z); F = F if F.flags.writeable and F.flags.c_contiguous else F.copy()
            for l in layers:
                if l['t0'] - .5 / fps <= t < l['t1'] - .5 / fps:
                    d = t - l['t0']; e = l['pop'] + (1 - l['pop']) * min(1, (d + 1 / fps) / .09); im = scaled(l['im'], e); blend(F, im, l['cx'] - im.shape[1] // 2, l['cy'] - im.shape[0] // 2)
            for f in flashes:
                d = t - f['t']
                if 0 <= d < f['dur']: o = f['op'] * (1 - d / f['dur']); F = cv2.addWeighted(F, 1 - o, np.full_like(F, f['col']), o, 0)
            enc.stdin.write(F.tobytes())
        p.stdout.close(); p.terminate(); p.wait(); n = n1
    enc.stdin.close(); enc.wait()
    if n < N: print(f'! picture ended {N - n} frames early')
    log = mix(C, plan, metas, clk, base, tmp)
    cce.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', tmp + '.video.mp4', '-i', tmp + '.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', f'{N / fps:.4f}', '-movflags', '+faststart', a.out]); os.remove(tmp + '.video.mp4'); os.remove(tmp + '.wav')
    def st_(t): h, r = divmod(max(0, t), 3600); m_, s_ = divmod(r, 60); return f'{int(h):02d}:{int(m_):02d}:{int(s_):02d},{int(s_ % 1 * 1000):03d}'
    open(tmp + '.srt', 'w', encoding='utf8').write('\n'.join(f'{i + 1}\n{st_(x)} --> {st_(y)}\n{t}\n' for i, (x, y, t) in enumerate(srt)))
    cce.jdump(dict(draft=a.draft, effects=[p['t'] for p in punches] + [f['t'] for f in flashes], cuts=os.path.abspath(a.cuts), plan=os.path.abspath(pp), size=[W, H], fps=fps, frames=N, shots=frames_log, punch=punches, sound=log, title=[l for l in [dict(t0=clk.at(ti.get('at', 0)), t1=clk.at(ti.get('until', 'end')), text=ti['text'])]] if ti else [], captions=srt), tmp + '.timeline.json')
    print(f'{a.out}: {N / fps:.1f}s, {W}x{H} at {fps:g} fps')


if __name__ == '__main__': main()
