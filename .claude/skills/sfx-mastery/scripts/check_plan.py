#!/usr/bin/env python3
"""Check an exported edit against the SFX plan. usage: check_plan.py VIDEO PLAN.json SFX_DIR [--bg voicefree.wav] [--voice voice.wav]
PLAN.json = [{"t": 2.40, "sfx": "akward sfx.mp3", "why": "punch word"}, ...]   t = the moment the viewer must HEAR it (output seconds)
Reports: found or not, gap in ms, late sounds, same sound twice in a row, two sounds under 0.5 s apart, sounds per 10 s."""
import sys, os, json, argparse, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from find_sfx import load, library, find, SR
p = argparse.ArgumentParser(); p.add_argument('video'); p.add_argument('plan'); p.add_argument('sfx'); p.add_argument('--bg'); p.add_argument('--voice'); a = p.parse_args()
P = sorted(json.load(open(a.plan)), key=lambda x: x['t']); mix = load(a.video, SR).astype(float); R = find(mix, load(a.bg, SR).astype(float) if a.bg else None, library(a.sfx), .3); bad = 0
for q in P:
    c = [r for r in R if r['sfx'] == q['sfx'] and abs(r['sound_at'] - q['t']) < .4]
    if not c: print(f"{q['t']:6.2f} {q['sfx']:36s} NOT FOUND (missing, too quiet or covered: check the stems)"); bad += 1; continue
    r = min(c, key=lambda z: abs(z['sound_at'] - q['t'])); g = (r['sound_at'] - q['t']) * 1000; k = (r['loud_at'] - q['t']) * 1000; late = g > 67 or k < -67; bad += late   # the visual must sit between the start and the first strong hit of the sound
    print(f"{q['t']:6.2f} {q['sfx']:36s} starts {g:+.0f} ms, first strong hit {k:+.0f} ms, score {r['score']} {'<-- FIX TIMING' if late else 'ok'}")
for x, y in zip(P, P[1:]):
    if y['t'] - x['t'] < .5 and not ('typing' in x['sfx'] + y['sfx'] or 'riser' in x['sfx'] + y['sfx']): print(f"close together: {x['t']} {x['sfx']} / {y['t']} {y['sfx']}")
    if x['sfx'] == y['sfx'] and 'typing' not in x['sfx']: print(f"same sound twice in a row: {x['t']} and {y['t']} {x['sfx']}")
print(f"{len(P)} sounds, {len(P) / (len(mix) / SR) * 10:.1f} per 10 s (references: 2 to 3, calm talk 1, fights 4 to 5), problems: {bad}")
