"""Check the finished video against the story plan. Works for every renderer.

  python3 verify.py final.mp4 --story story.json [--voice voice_only.wav] [--size 1080x1920]

- listens to the video again and compares every planned word, above all the last word of each beat (chopped words)
- reports talking that is heard but not in the plan (somebody speaks under a reaction or a product shot: give it a caption or turn it off)
- finds the flashes that are really in the picture and compares them with the planned effects (2 frames)
- length, size, loudness, peak, black or frozen picture, one-frame flicker at a camera change, payoff and ending
- writes <video>.half.jpg (a picture every half second, green frame = planned effect): LOOK at it
FIX lines must be solved. LOOK lines need your eyes."""
import argparse, difflib, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
os.environ.setdefault('OPENCV_LOG_LEVEL', 'ERROR')
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cce, measure
from check import compare, loudness, norm, same


def spoken(beats):
    W = []
    for i, b in enumerate(beats):
        t = re.sub(r'\([^)]*\)|\[[^\]]*\]', ' ', str(b.get('words', ''))); q = [w for w in re.findall(r"[A-Za-z0-9$%']+", t.replace('’', "'")) if norm(w)]
        W += [dict(w=w, beat=i, last=k == len(q) - 1, first=k == 0, t0=b['t'][0], t1=b['t'][1]) for k, w in enumerate(q)]
    return W


def unplanned(want, heard):
    A, B = [norm(w['w']) for w in want], [norm(q['w']) for q in heard]; o = []
    for op, i, j, k, l in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
        if op in ('insert', 'replace') and (l - k) - (j - i) >= 3: o.append(f'talking that is not in the plan at {heard[k]["s"]:.1f} s: "{" ".join(q["w"] for q in heard[k:l])}". Caption it, turn it off, or cut elsewhere')
    return o


def fades(x, t1, n=.04):
    """does the voice get quiet by itself before t1? A chopped word stops from loud to nothing in one step"""
    a = max(0, int((t1 - 1.3) * cce.SR)); z = x[a:int((t1 + .3) * cce.SR)]; k = int(n * cce.SR); L = [20 * np.log10(np.sqrt((z[i:i + k] ** 2).mean()) + 1e-7) for i in range(0, len(z) - k, k)]
    if not L: return False
    L = np.array(L); c = int(round((t1 - a / cce.SR) / n)); j = max((i for i in range(min(c + 1, len(L))) if L[i] > L.max() - 10), default=0); q = 0
    while j + 1 + q < len(L) and L[j + 1 + q] > L.max() - 42: q += 1
    return q >= 2


def flicker(path, skip=()):
    """one or two frames of a wrong picture between two calm shots: the crop changed a frame before or after the picture did, or the recording itself has a scrap of another scene.
    Pictures are compared by correlation, so a colour flash is no cut. skip = seconds of planned flashes and pop-ups"""
    v = cv2.VideoCapture(path); fps = v.get(5) or 30; p = None; C = []; o = []
    while True:
        ok, f = v.read()
        if not ok: break
        g = cv2.resize(cv2.cvtColor(f[int(f.shape[0] * .22):int(f.shape[0] * .78)], cv2.COLOR_BGR2GRAY), (48, 48), interpolation=cv2.INTER_AREA).astype(np.float32); g = (g - g.mean()) / (g.std() + 1e-3)
        if p is not None: C.append(float((p * g).mean()))
        p = g
    for i in range(3, len(C) - 5):          # C[i] = how alike frame i and i + 1 are
        for n in (1, 2):
            if C[i] < .4 and C[i + n] < .4 and min(C[i - 2:i]) > .8 and min(C[i + n + 1:i + n + 3]) > .8 and (n == 1 or C[i + 1] > .8):
                t = (i + 1) / fps
                if min((abs(t - s) for s in skip), default=9) > .45 and not (o and t - o[-1] < .1): o.append(round(t, 2))
    return o


def words(video, voice, beats):
    want = spoken(beats)
    if not want: return [], [], [], '(no words planned)'
    src = voice or video; x = cce.pcm(src); heard = cce.transcribe(x); miss = dict(compare(want, heard))
    if miss:      # songs and sounds hide words: listen again without the music, and to the place itself
        y = x if voice else cce.vocals(src, 0, len(x) / cce.SR); h2 = cce.transcribe(y); miss = {i: v for i, v in miss.items() if i in dict(compare(want, h2))}
        for i in list(miss):
            w = want[i]; a, b = max(0, w['t0'] - .3), w['t1'] + .5; z = y[int(a * cce.SR):int(b * cce.SR)]; t = [norm(q['w']) for q in cce._decode(z, 'en')] + [norm(q) for q in cce.second_opinion(z).split()]
            if any(same(norm(w['w']), q) for q in t): miss.pop(i)
    FIX, LOOK, OK = [], unplanned(want, heard), []
    for i in sorted(miss):
        w = want[i]; line = f'"{w["w"]}" (beat {w["beat"]}, {w["t0"]:.1f} to {w["t1"]:.1f} s)'
        if w['last'] and voice and fades(x, w['t1']): LOOK.append(f'the last word of the beat is not understood: {line}, but its sound fades out by itself, so it is not chopped')
        elif w['last']: FIX.append(f'the last word of the beat is not heard: {line}. Chopped? Look at the sound there')
        elif w['first']: FIX.append(f'the first word of the beat is not heard: {line}')
        else: LOOK.append(f'word not understood: {line}')
    if len(miss) > .25 * len(want): FIX.append(f'{len(miss)} of {len(want)} planned words are not heard: is the song too loud?')
    OK.append(f'{len(want) - len(miss)} of {len(want)} planned words are heard'); return FIX, LOOK, OK, ' '.join(q['w'] for q in heard)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument('video'); ap.add_argument('--story', required=True); ap.add_argument('--voice'); ap.add_argument('--size', default='1080x1920'); a = ap.parse_args()
    d = cce.jload(a.story); m = cce.probe(a.video); dur = m['duration']; F, K, O = [], [], []; B = d['beats']; pt = float(d['payoff']['t'])
    big = [e['t'] for e in d.get('effects', []) if re.search('flash|pop-?up|swoosh', str(e.get('what', '')), re.I)]
    with ThreadPoolExecutor(4) as ex: w, P, L, G = ex.submit(words, a.video, a.voice, B), ex.submit(measure.picture, a.video, m['w'], m['h']), ex.submit(loudness, a.video), ex.submit(flicker, a.video, big)
    for t in G.result(): F.append(f'flicker at {t} s: one or two frames of a wrong picture. Move the camera change to the exact frame where the recording jumps')
    f, k, o, heard = w.result(); P = P.result(); I, TP = L.result(); F += f; K += k; O += o
    if f'{m["w"]}x{m["h"]}' != a.size: F.append(f'size {m["w"]}x{m["h"]}, should be {a.size}')
    lim = d.get('limits') or [15, 25]; plan = float(B[-1]['t'][1]); (O if lim[0] - .05 <= dur <= lim[1] + .05 or d.get('len_ok') else F).append(f'{dur:.1f} s long, {m["w"]}x{m["h"]}, {m["fps"]:g} fps')
    if abs(dur - plan) > .6: K.append(f'the plan says {plan:.1f} s, the video is {dur:.1f} s: update the plan or check what is missing')
    (O if -16 <= I <= -11.5 else F).append(f'loudness {I:.1f} LUFS'); (O if TP <= -.8 else F).append(f'peak {TP:.1f} dB' + ('' if TP <= -.8 else ', must stay under -1 dB'))
    ev = [(t, e) for t, e in P['events'] if 'flash' in e]; pl = [e for e in d.get('effects', []) if 'flash' in str(e.get('what', '')).lower()]
    for e in pl:
        g = min((abs(t - e['t']) for t, _ in ev), default=9); n = f'{e["what"]} planned at {e["t"]} s ({e.get("on")})'
        if g > .35: K.append(f'{n}: no flash found there, look at the picture')
        elif g > (.2 if 'camera' in str(e['what']) else .1): K.append(f'{n}: found {g * 1000:.0f} ms away, should be on the same frame')
        else: O.append(f'{n}: on time')
    for t, e in ev:
        if min((abs(t - q['t']) for q in d.get('effects', [])), default=9) > .4: K.append(f'{e} at {t} s is not in the plan (part of the footage, or an effect without a reason?)')
    r = subprocess.run(['ffmpeg', '-nostdin', '-hide_banner', '-i', a.video, '-vf', 'blackdetect=d=0.08:pix_th=0.06,freezedetect=n=0.0005:d=1.2', '-an', '-f', 'null', '-'], capture_output=True).stderr.decode(errors='ignore')
    for q in re.findall(r'black_start:([\d.]+) black_end:([\d.]+)', r): F.append(f'black picture {q[0]} to {q[1]} s')
    fz = re.findall(r'freeze_start: ([\d.]+)', r); [K.append(f'the picture stands still from {float(q):.1f} s: wanted?') for q in fz]
    if dur - pt > 6: F.append(f'{dur - pt:.1f} s after the payoff, that is too long')
    else: O.append(f'payoff at {pt:.1f} s ({pt / dur:.0%}), out {dur - pt:.1f} s later')
    out = os.path.splitext(a.video)[0] + '.half.jpg'; n = measure.sheet(a.video, out, dur, m['w'], m['h'], marks=[e['t'] for e in d.get('effects', [])])
    print(f'{"NOT READY" if F else "PASSED"}: {a.video}\n'); [print('FIX  ', x) for x in F]; [print('LOOK ', x) for x in K]; [print('ok   ', x) for x in O]; print(f'\nheard: {heard}\n\nNow look at {out} ({n} pictures): framing, captions off the face, effects on the right frame, last picture.'); sys.exit(1 if F else 0)


if __name__ == '__main__': main()
