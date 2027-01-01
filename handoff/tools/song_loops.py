#!/usr/bin/env python3
"""song_loops.py [SONG_DIR]: makes the loop files of the MEME BGSONGS that are missing (the songs are short or only 0:00 to 0:15 is allowed). The end fades over the start, so there is no hole.
SONG_DIR = scratchpad res/songs (default). The made files are never committed."""
import sys, os, glob, subprocess, numpy as np
D = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/873993270388/scratchpad/res/songs'; SR = 48000
ALL = {'dexter_loop.wav': ('james doakes*', 0, 10.4), 'melodica_loop.wav': ('Let Me Know on Melodica*', 0, 12.9), 'say_goodbye_loop.wav': ('Say Goodbye*', 0, 15.4), 'ts_pmo_loop.wav': ('Ts Pmo*', 0, 15), 'kai_loop.wav': ('kai-cenat-suspense.mp3', 0, 13.6)}
for out, (pat, s, e) in ALL.items():
    o = f'{D}/{out}'; f = glob.glob(f'{D}/{pat}')
    if os.path.exists(o) or not f: print('there' if os.path.exists(o) else 'song missing', out); continue
    a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(s), '-t', str(e - s), '-i', f[0], '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).reshape(-1, 2); n = int(.6 * SR); w = np.linspace(0, 1, n)[:, None] * np.pi / 2; r = a.copy()
    while len(r) < 32 * SR: r = np.concatenate([r[:-n], r[-n:] * np.cos(w) + a[:n] * np.sin(w), a[n:]])
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', o], input=r[:32 * SR].astype(np.float32).tobytes(), check=True); print('made', out)
