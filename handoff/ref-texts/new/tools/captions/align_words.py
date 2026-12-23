"""Word timings for the 'stretch pop' captions (1 word on screen at a time).
Whisper word times drift up to ~0.3 s, so every word start is snapped to the real
sound: the energy dip between two words, or the onset after a pause.
Usage: python3 align_words.py in.wav out.json [--offset 0] [--dur 0]
Out: [{"w": "move", "s": 1.48, "e": 1.80}, ...]  (s = show time, e = next word / hold end)
"""
import json, sys, subprocess, os
import numpy as np

LEAD = 0.04      # after a pause the caption appears 40 ms before the first sound (matches the reference)
HOLD_END = 0.30  # last word of the clip stays 0.3 s after it ends
GAP_BLANK = 1.2  # a pause longer than this hides the caption (reference never blanks on normal pauses)

def load(path, off=0.0, dur=0.0):
    cmd = ['ffmpeg', '-v', 'error', '-ss', str(off)] + (['-t', str(dur)] if dur else []) + \
          ['-i', path, '-ac', '1', '-ar', '16000', '-f', 's16le', '-']
    return np.frombuffer(subprocess.check_output(cmd), np.int16).astype(np.float32) / 32768

def env_db(x, hop=160):  # 10 ms frames
    n = len(x) // hop
    r = np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1))
    return 20 * np.log10(r + 1e-6)

def snap(db, ws, prev_end, prev_t, floor, hop_s=0.01):
    """Show time of a word, CapCut rule:
    - short gap before the word (< 0.30 s): the word shows the moment the previous word's sound stops
    - long pause / first word: the word shows LEAD before its first sound."""
    thr = max(floor + 12, -75)
    if prev_t is None:
        i0 = int(max(0.0, ws - 0.40) / hop_s); i1 = min(len(db) - 1, int((ws + 0.45) / hop_s))
        on = np.nonzero(db[i0:i1 + 1] > thr)[0]
        return ((i0 + on[0]) * hop_s if len(on) else ws) - LEAD
    lo_t = max(ws - 0.30, prev_t + 0.08)
    # start the search after the previous word's loudest point, so its own fade-in is never taken as the gap
    pi, wi = int(prev_t / hop_s), int(ws / hop_s)
    if wi > pi + 1: lo_t = max(lo_t, (pi + int(np.argmax(db[pi:wi]))) * hop_s)
    i0 = int(lo_t / hop_s); i1 = min(len(db) - 1, int((ws + 0.15) / hop_s))
    seg = db[i0:i1 + 1]
    if len(seg) < 3 or seg.max() - seg.min() < 4:
        return max(ws, lo_t)                     # no gap between the words: whisper boundary
    k = int(np.argmin(seg)); m = seg[k]
    j0 = k
    while j0 > 0 and seg[j0 - 1] <= m + 6: j0 -= 1
    j1 = k
    while j1 < len(seg) - 1 and seg[j1 + 1] <= m + 6: j1 += 1
    if (j1 - j0) * hop_s >= 0.30:                # real pause: wait for the next sound
        return (i0 + j1 + 1) * hop_s - LEAD
    return (i0 + j0) * hop_s

def align(path, off=0.0, dur=0.0, model='small.en'):
    from faster_whisper import WhisperModel
    x = load(path, off, dur)
    m = WhisperModel(model, compute_type='int8')
    segs, _ = m.transcribe(x, word_timestamps=True)
    W = [(w.start, w.end, w.word.strip()) for s in segs for w in s.words]
    db = env_db(x)
    live = db[db > -100]
    floor = np.percentile(db, 5)
    out, prev_end, prev_t = [], None, None
    for s, e, w in W:
        t = snap(db, s, prev_end, prev_t, floor)
        out.append({'w': w.strip(' ,.?!'), 'raw': w, 's': max(0.0, t), 'end': max(e, t + 0.05)})
        prev_end, prev_t = max(e, t + 0.05), t
    for i, o in enumerate(out):  # stays until the next word appears
        nxt = out[i + 1]['s'] if i + 1 < len(out) else o['end'] + HOLD_END
        o['e'] = nxt if nxt - o['end'] < GAP_BLANK else o['end'] + HOLD_END
        o['s'] = round(o['s'], 3); o['e'] = round(o['e'], 3); del o['end']
    return out

if __name__ == '__main__':
    a = sys.argv
    off = float(a[a.index('--offset') + 1]) if '--offset' in a else 0.0
    dur = float(a[a.index('--dur') + 1]) if '--dur' in a else 0.0
    json.dump(align(a[1], off, dur), open(a[2], 'w'), indent=1)
