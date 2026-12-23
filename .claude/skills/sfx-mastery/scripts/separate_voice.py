#!/usr/bin/env python3
"""Split a video into voice and everything else (needs: pip install demucs torch). usage: separate_voice.py VIDEO OUT_PREFIX -> OUT_PREFIX_voc.wav, OUT_PREFIX_bg.wav"""
import sys, subprocess, numpy as np, torch, soundfile as sf
from demucs.pretrained import get_model
from demucs.apply import apply_model
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'quiet', '-i', sys.argv[1], '-ac', '2', '-ar', '44100', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).reshape(-1, 2)
m = get_model('htdemucs'); m.eval(); t = torch.tensor(x.T.copy()); r = t.mean(0); mu, sd = r.mean(), r.std()
with torch.no_grad(): o = apply_model(m, ((t - mu) / sd)[None], overlap=.1, split=True)[0] * sd + mu
v = o[m.sources.index('vocals')]; sf.write(sys.argv[2] + '_voc.wav', v.T.numpy(), 44100); sf.write(sys.argv[2] + '_bg.wav', (t - v).T.numpy(), 44100)
