#!/usr/bin/env python3
"""Measure every sound file in a folder. usage: sfx_index.py SFX_DIR [out.json]
start = first moment within 25 dB of the loudest part, hit = first strong hit (60 % of the peak), peak = loudest 10 ms, end = last such moment."""
import sys, os, glob, json, subprocess, numpy as np
SR = 44100
def load(f, sr=SR): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'quiet', '-i', f, '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
def measure(x):
    h = SR // 100; e = np.array([np.sqrt((x[i:i + h] ** 2).mean()) for i in range(0, len(x) - h, h)]) + 1e-7; d = 20 * np.log10(e); a = np.where(d > d.max() - 25)[0]
    y = x[a[0] * h:(a[-1] + 1) * h]; S = np.abs(np.fft.rfft(y * np.hanning(len(y)))) ** 2; f = np.fft.rfftfreq(len(y), 1 / SR); s = S.sum() + 1e-12
    return dict(length=round(len(x) / SR, 2), start=int(a[0]) / 100, hit=int(np.argmax(e >= 0.6 * e.max())) / 100, peak=int(e.argmax()) / 100, end=int(a[-1] + 1) / 100, loudness_db=round(float(20 * np.log10(np.sqrt((y ** 2).mean()) + 1e-9)), 1),
                low=round(float(S[f < 200].sum() / s), 2), mid=round(float(S[(f >= 200) & (f < 2000)].sum() / s), 2), high=round(float(S[f >= 2000].sum() / s), 2))
if __name__ == '__main__':
    R = {os.path.basename(f): measure(load(f)) for f in sorted(glob.glob(sys.argv[1] + '/*')) if f.lower().endswith(('.mp3', '.wav', '.m4a', '.ogg')) and not os.path.basename(f).startswith('_')}
    for k, v in R.items(): print(k, v)
    if len(sys.argv) > 2: json.dump(R, open(sys.argv[2], 'w'), indent=1)
