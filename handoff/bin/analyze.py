# Full analysis of one reference video: every frame scanned.
# Output JSON: duration, fps, cuts (frame-diff based, every frame), per-frame motion/zoom estimate,
# word-level transcript, silences, loudness. Usage: python3 analyze.py in.mp4 out.json
import sys, json, subprocess, numpy as np, cv2
from faster_whisper import WhisperModel

src, out = sys.argv[1], sys.argv[2]
cap = cv2.VideoCapture(src)
fps = cap.get(cv2.CAP_PROP_FPS); n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
prev = None; diffs = []; flows = []; means = []
i = 0
while True:
    ok, fr = cap.read()
    if not ok: break
    small = cv2.resize(fr, (180, 320))
    g = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)
    hsv = cv2.cvtColor(small, cv2.COLOR_BGR2HSV)
    means.append([float(x) for x in small.reshape(-1, 3).mean(0)])  # BGR mean (flash detection)
    if prev is not None:
        # histogram distance (cut detection)
        h1 = cv2.calcHist([prev[1]], [0, 1], None, [32, 32], [0, 180, 0, 256]); h2 = cv2.calcHist([hsv], [0, 1], None, [32, 32], [0, 180, 0, 256])
        cv2.normalize(h1, h1); cv2.normalize(h2, h2)
        hd = cv2.compareHist(h1, h2, cv2.HISTCMP_BHATTACHARYYA)
        pd = float(np.abs(g.astype(int) - prev[0].astype(int)).mean())
        # global motion: affine estimate between frames (scale + translation) on middle band
        p0 = cv2.goodFeaturesToTrack(prev[0], 150, 0.01, 6)
        sc, tx, ty = 1.0, 0.0, 0.0
        if p0 is not None and len(p0) > 10:
            p1, st, _ = cv2.calcOpticalFlowPyrLK(prev[0], g, p0, None)
            good = st.ravel() == 1
            if good.sum() > 8:
                M, _ = cv2.estimateAffinePartial2D(p0[good], p1[good])
                if M is not None:
                    sc = float(np.hypot(M[0, 0], M[1, 0])); tx = float(M[0, 2]); ty = float(M[1, 2])
        diffs.append([i, round(hd, 3), round(pd, 2)]); flows.append([i, round(sc, 4), round(tx, 2), round(ty, 2)])
    prev = (g, hsv); i += 1
cap.release()
hd = np.array([d[1] for d in diffs]); pdv = np.array([d[2] for d in diffs])
cuts = []
for k, (fi, h, p) in enumerate(diffs):
    loc = hd[max(0, k - 5):k + 6]
    if h > 0.35 and h >= loc.max() - 1e-9 and p > 12:
        cuts.append(round(fi / fps, 3))
# audio + transcript
wav = out + '.wav'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-ac', '1', '-ar', '16000', '-f', 's16le', wav], check=True)
audio = np.frombuffer(open(wav, 'rb').read(), np.int16).astype(np.float32) / 32768
m = WhisperModel('small.en', device='cpu', compute_type='int8', download_root='/tmp/claude-0/s/873993270388/scratchpad/fw')
segs, _ = m.transcribe(audio, word_timestamps=True, vad_filter=False, beam_size=5)
words = []
for s in segs:
    for w in s.words: words.append([round(w.start, 2), round(w.end, 2), w.word.strip()])
# rms per 50 ms
hop = 800; rms = [float(np.sqrt((audio[j:j + hop] ** 2).mean() + 1e-12)) for j in range(0, len(audio), hop)]
json.dump(dict(src=src, fps=fps, frames=i, dur=round(i / fps, 3), cuts=cuts, diffs=diffs, flows=flows, means=means,
               words=words, rms_db=[round(20 * np.log10(r), 1) for r in rms]), open(out, 'w'))
print(src, 'dur', round(i / fps, 2), 'fps', fps, 'cuts', cuts, 'words', len(words))
