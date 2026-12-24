#!/usr/bin/env python3
"""CapCut typewriter text (letters fade in one after another) with fade out, 1:1 copy of the user's CapCut text "*Release Day*".
Measured letter by letter from a CapCut preview recording (two playbacks) against the original video.

usage
  python3 typewriter.py in.mp4 out.mp4 --text "*Release Day*" --at 0.37                 # same timing as the CapCut project
  python3 typewriter.py in.mp4 out.mp4 --text "*SEARCHING AGAIN*" --at 2 --type 1.6 --hold 0.8
  --type  seconds from the first to the finished last letter (1.07)     --hold  seconds fully visible (0.17)     --fade  fade out seconds (0.27)
  --x --y centre of the text, 0..1 (0.5 0.5)    --size letter size at 1080 px width (77.3)    --color ffffff    --font FILE.ttf    --sfx FILE|none    --sfx-db 0
python (own renderer):
  from typewriter import Typewriter;  tw = Typewriter("*Release Day*", 1080, 1920)
  frame = tw.draw(frame_rgb, t)      # t = seconds since the text starts; tw.total = whole length; tw.sfx_len = how long the typing sound runs

What CapCut does
  typing    every letter fades in on its own (nothing moves, a space takes a turn too). The typing starts fast and slows down, about 3 letters fade at once.
            letter k of n starts at 0.767 x (k/(n-1))^1.5 of the typing time; visible part = progress^1.6
  fade out  whole text at once: visible part = (1 - progress)^2
  sound     "typing 2 sfx.mp3" starts with the text, 0 dB, cut 0.04 s after the last letter. CapCut skips the first 0.05 s of the file, so the first key click is right on the text start
  look      CapCut Montserrat, white, 5.2 px black outline, small soft shadow, middle of the capital letters on the centre line
"""
import argparse, glob, json, math, os, subprocess, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); SFX = 'typing 2 sfx.mp3'; FONT = 'CapcutMontserrat.ttf'
TYPE, HOLD, FADE, SFX_TAIL, SFX_SKIP = 1.066, 0.173, 0.272, 0.04, 0.05
SIZE, STROKE, GROW, SPACE, SH_A, SH_B, CAP_DY = 77.3, 5.24, 0.35, -0.18, 0.43, 1.53, 0.67   # px at 1080 px width
# measured on 13 letters: start and end of every letter's fade, as part of the typing time
X13 = np.array([0, 1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12]) / 12
S13 = np.array([.011, .026, .059, .102, .149, .211, .270, .338, .491, .587, .678, .767]); E13 = np.array([.083, .160, .226, .287, .360, .421, .493, .572, .729, .821, .908, 1.0])

def seconds(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))

def find(name, sub):
    for d in (HERE, os.environ.get('SFX_DIR' if sub == 'sfx' else 'FONT_DIR', HERE), *glob.glob(f'/tmp/claude-0/*/*/scratchpad/res/{sub}')):
        if os.path.exists(os.path.join(d, name)): return os.path.join(d, name)

def windows(n):
    """start and end of every letter, 0..1 of the typing time. 13 letters = exactly the measured ones; other lengths keep about 3 letters fading at once"""
    x = np.arange(n) / max(1, n - 1); s, e = np.interp(x, X13, S13), np.interp(x, X13, E13); c = min(12 / max(1, n - 1), .5 / .233) if n > 1 else 1; ln = (e - s) * c
    if n == 1: return np.zeros(1), np.ones(1)
    s = s / S13[-1] * (1 - ln[-1]); return s, s + ln

class Typewriter:
    def __init__(self, text, w, h, type=TYPE, hold=HOLD, fade=FADE, x=.5, y=.5, size=SIZE, color=(255, 255, 255), font=None, stroke=STROKE):
        font = font or find(FONT, 'fonts')
        if not font: raise SystemExit(f'font {FONT} is missing: put it next to typewriter.py or give --font')
        self.type, self.hold, self.fade, self.color = type, hold, fade, np.array(color, np.float32); self.total = type + hold + fade; self.sfx_len = type + SFX_TAIL
        k = min(w, h) / 1080; Q = 4; lines = text.split('\n'); f0 = ImageFont.truetype(font, size * k * Q); widest = max(f0.getlength(l) for l in lines) / Q
        if widest > .92 * w: k *= .92 * w / widest   # long text: smaller letters instead of running out of the picture
        f = ImageFont.truetype(font, size * k * Q); pad = math.ceil((stroke + 4 * SH_B + 4) * k); lh = size * k * 1.2; W = min(w, math.ceil(max(f.getlength(l) for l in lines) / Q) + 2 * pad); H = math.ceil(lh * len(lines) + size * k * .5) + 2 * pad
        self.x0 = int(round(x * w - W / 2)); self.y0 = int(round(y * h - H / 2)); self.box = (W, H); self.fill = []; self.line = []
        for li, l in enumerate(lines):
            tot = f.getlength(l) + SPACE * k * Q * (len(l) - 1); lx = (x * w - self.x0) * Q - tot / 2; by = (y * h - self.y0 + CAP_DY * k + (li - (len(lines) - 1) / 2) * lh + .35 * size * k) * Q
            for i, c in enumerate(l):
                im = Image.new('L', (W * Q, H * Q)); ImageDraw.Draw(im).text((lx + f.getlength(l[:i + 1]) - f.getlength(c) + i * SPACE * k * Q, by), c, font=f, fill=255, anchor='ls'); a = np.asarray(im)
                if not a.any(): self.fill.append(None); self.line.append(None); continue
                out = cv2.distanceTransform((a < 128).astype(np.uint8), cv2.DIST_L2, 5); ins = cv2.distanceTransform((a >= 128).astype(np.uint8), cv2.DIST_L2, 5); d = np.where(a >= 128, .5 - ins, out - .5)
                dn = lambda r: cv2.resize(np.clip(r * k * Q - d + .5, 0, 1).astype(np.float32), (W, H), interpolation=cv2.INTER_AREA); self.fill.append(dn(GROW)); self.line.append(dn(stroke))
        self.s, self.e = windows(len(self.fill)); self.blur = SH_B * k; self.memo = {}
    def alphas(self, t):
        """visible part (0..1) of every letter, t seconds after the text start"""
        if t < 0 or t >= self.total: return np.zeros(len(self.fill))
        out = (1 - np.clip((t - self.type - self.hold) / max(self.fade, 1e-6), 0, 1)) ** 2
        return np.clip((t / max(self.type, 1e-6) - self.s) / (self.e - self.s), 0, 1) ** 1.6 * out
    def layer(self, t):
        """(keep, fill) for the text box: picture = picture * keep + colour * fill"""
        a = self.alphas(t).round(4); key = a.tobytes()
        if key not in self.memo:
            F = np.zeros(self.box[::-1], np.float32); L = F.copy()
            for q, fl, ln in zip(a, self.fill, self.line):
                if fl is not None and q > 0: F = np.maximum(F, fl * q); L = np.maximum(L, ln * q)
            self.memo = {key: ((1 - SH_A * cv2.GaussianBlur(L, (0, 0), self.blur)) * (1 - np.maximum(L, F)), F)}
        return self.memo[key]
    def rgba(self, t):
        """text box as straight-alpha RGBA uint8"""
        K, F = self.layer(t); A = 1 - K; c = F[..., None] * self.color / np.maximum(A, 1e-4)[..., None]; return np.dstack([np.clip(c, 0, 255), A * 255]).round().astype(np.uint8)
    def draw(self, frame, t):
        if t < 0 or t >= self.total: return frame
        K, F = self.layer(t); W, H = self.box; h, w = frame.shape[:2]; x0, y0, x1, y1 = max(0, self.x0), max(0, self.y0), min(w, self.x0 + W), min(h, self.y0 + H); s = (slice(y0 - self.y0, y1 - self.y0), slice(x0 - self.x0, x1 - self.x0))
        out = frame.copy(); p = frame[y0:y1, x0:x1].astype(np.float32); out[y0:y1, x0:x1] = np.clip(p * K[s][..., None] + F[s][..., None] * self.color, 0, 255).round().astype(frame.dtype); return out

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument('inp'); p.add_argument('out'); p.add_argument('--text', required=True); p.add_argument('--at', type=float, default=.37)
    for n, d in (('type', TYPE), ('hold', HOLD), ('fade', FADE), ('x', .5), ('y', .5), ('size', SIZE), ('sfx-db', 0.)): p.add_argument('--' + n, type=float, default=d)
    p.add_argument('--color', default='ffffff'); p.add_argument('--font'); p.add_argument('--sfx'); a = p.parse_args()
    st = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,width,height,r_frame_rate', '-of', 'json', a.inp]))['streams']; v = next(s for s in st if s['codec_type'] == 'video'); au = any(s['codec_type'] == 'audio' for s in st); n, d = map(int, v['r_frame_rate'].split('/')); fps = n / d
    tw = Typewriter(a.text.replace('\\n', '\n'), v['width'], v['height'], a.type, a.hold, a.fade, a.x, a.y, a.size, tuple(int(a.color.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4)), a.font); W, H = tw.box
    sfx = None if a.sfx == 'none' else a.sfx or find(SFX, 'sfx')
    if a.sfx != 'none' and not (sfx and os.path.exists(sfx)): print(f'!! SOUND MISSING: "{a.sfx or SFX}" was not found (EDITING RESOURCES V2 > SFX). Video is made WITHOUT the typing sound.', file=sys.stderr); sfx = None
    f0 = math.ceil(a.at * fps - 1e-6); f1 = math.ceil((a.at + tw.total) * fps); cmd = ['ffmpeg', '-v', 'error', '-y', '-i', a.inp, '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', f'{n}/{d}', '-i', '-']
    fc = f'[1:v]setpts=PTS+{f0 / fps:.6f}/TB,scale=out_color_matrix=bt709:out_range=tv,format=yuva420p[t];[0:v][t]overlay={tw.x0}:{tw.y0}:eof_action=pass,format=yuv420p[v]'; m = ['-map', '[v]']
    if sfx:
        cmd += ['-stream_loop', str(int((SFX_SKIP + tw.sfx_len) / seconds(sfx))), '-i', sfx]; fc += f";[2:a]atrim={SFX_SKIP}:{SFX_SKIP + tw.sfx_len:.4f},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,afade=t=out:st={tw.sfx_len - .008:.4f}:d=0.008,volume={a.sfx_db}dB,adelay={round(a.at * 1000)}:all=1[s]"
        fc += ';[0:a]aresample=48000,aformat=channel_layouts=stereo[a0];[a0][s]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.97:level=0[a]' if au else f';[s]apad=whole_dur={seconds(a.inp):.4f}[a]'; m += ['-map', '[a]', '-c:a', 'aac', '-b:a', '192k']
    elif au: m += ['-map', '0:a', '-c:a', 'copy']
    q = subprocess.Popen(cmd + ['-filter_complex', fc, *m, '-c:v', 'libx264', '-preset', 'fast', '-crf', '14', a.out], stdin=subprocess.PIPE)
    for i in range(f0, f1): q.stdin.write(tw.rgba(i / fps - a.at).tobytes())
    q.stdin.close(); sys.exit(q.wait() or print('done', a.out, f'text {a.at:.2f} to {a.at + tw.total:.2f} s', 'with typing sound' if sfx else 'without sound'))

if __name__ == '__main__': main()
