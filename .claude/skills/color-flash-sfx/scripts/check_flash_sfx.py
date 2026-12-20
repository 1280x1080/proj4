#!/usr/bin/env python3
"""QA an exported Short: finds whole-screen color flashes and loud SFX hits,
then compares them with the targets measured from the reference edits.

Usage: python3 check_flash_sfx.py edited_video.mp4
Needs: ffmpeg on PATH, numpy.
"""
import sys, subprocess, numpy as np
from numpy.lib.stride_tricks import sliding_window_view

W, H, SR, HOP = 18, 24, 16000, 80


def probe_fps(f):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=r_frame_rate',
                        '-of', 'default=nw=1:nk=1', f], capture_output=True, text=True).stdout.strip()
    a, b = r.split('/'); return float(a) / float(b)


def frames(f):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vf', f'scale={W}:{H}:flags=area', '-f', 'rawvideo',
                        '-pix_fmt', 'rgb24', '-'], capture_output=True)
    return np.frombuffer(p.stdout, np.uint8).reshape(-1, H, W, 3).astype(np.float32)


def color_name(s):
    r, g, b = s
    if min(s) > 40 and max(s) - min(s) < 45: return 'white'
    if max(s) < -30 and max(s) - min(s) < 30: return 'dark'
    if g > 40 and r < g * .5 and b < g * .5: return 'green'
    if r > 40 and g < r * .4 and b < r * .4: return 'red'
    if r > 40 and g > 40 and b < min(r, g) * .4: return 'yellow'
    if r > 40 and g < r * .75 and b < r * .5: return 'orange'
    if b > 40 and r < b * .6: return 'blue'
    if r > 40 and b > 40 and g < min(r, b) * .5: return 'purple'
    return 'mixed'


def find_flashes(f, fps):
    a = frames(f); n = len(a); m = a.mean(axis=(1, 2)); k = max(1, int(fps / 4))
    pad = np.pad(m, ((k, k), (0, 0)), mode='edge')
    base = np.stack([np.median(pad[i:i + 2 * k + 1], axis=0) for i in range(n)])
    mag = np.linalg.norm(m - base, axis=1)
    padf = np.pad(a, ((k, k), (0, 0), (0, 0), (0, 0)), mode='edge')
    hits = []
    for i in np.where(mag > 18)[0]:
        d = m[i] - base[i]; dv = d / (np.linalg.norm(d) + 1e-6)
        cb = np.median(padf[i:i + 2 * k + 1], axis=0)
        if (((a[i] - cb) * dv).sum(-1) > 8).mean() >= .6: hits.append(int(i))
    ev = []
    for i in hits:
        if ev and i - ev[-1][1] <= 3: ev[-1][1] = i
        else: ev.append([i, i])
    out = []
    g = lambda x: int(round(x * fps / 60))
    for s, t in ev:
        pre = m[max(0, s - g(14)):max(1, s - g(4))].mean(0); post = m[min(n - 1, t + g(4)):min(n, t + g(14))].mean(0)
        pk = m[s:t + 1]; peak = pk[np.argmax(np.linalg.norm(pk - pre, axis=1))] - pre
        amp = np.linalg.norm(peak); ret = np.linalg.norm(post - pre)
        if amp >= 100 and ret < amp * .45 and (t - s + 1) / fps >= .06:
            out.append({'t': s / fps, 'dur': (t - s + 1) / fps, 'color': color_name(peak), 'amp': amp})
    return out


def audio_hits(f):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True)
    x = np.frombuffer(p.stdout, np.float32); win = 512; n = (len(x) - win) // HOP
    if n <= 0: return [], None
    S = np.abs(np.fft.rfft(sliding_window_view(x, win)[::HOP][:n] * np.hanning(win), axis=1)) ** 2
    fq = np.fft.rfftfreq(win, 1 / SR)
    band = lambda a, b: 10 * np.log10(S[:, (fq >= a) & (fq < b)].sum(1) + 1e-9)
    sub, al = band(30, 160), band(30, 8000); fa = SR / HOP
    hits = []; k = 0
    while k < len(al) - 40:
        jump = al[k:k + 12].max() - np.median(al[max(0, k - 100):max(1, k)])
        sj = sub[k:k + 12].max() - np.median(sub[max(0, k - 100):max(1, k)])
        if (jump > 14 or sj > 14) or (k < 20 and al[k] > np.percentile(al, 60)):
            hits.append(k / fa); k += 60
        else: k += 1
    return hits, (sub, al, fa)


def main(f):
    fps = probe_fps(f)
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f],
                               capture_output=True, text=True).stdout)
    fl = find_flashes(f, fps); hits, bands = audio_hits(f)
    print(f'{f}: {dur:.1f}s, {fps:.0f}fps\n')
    print('FLASHES')
    for e in fl:
        synced = '-'
        if bands:
            sub, al, fa = bands; i = int(e['t'] * fa)
            rise = max(sub[i:i + 30].max() - np.median(sub[max(0, i - 50):max(1, i - 10)]),
                       al[i:i + 30].max() - np.median(al[max(0, i - 50):max(1, i - 10)]))
            synced = 'SFX hit' if rise >= 6 else 'NO SFX'
        print(f"  {e['t']:6.2f}s  {e['dur'] * 1000:4.0f}ms  {e['color']:<7} {synced}")
    issues = []
    t = [e['t'] for e in fl]
    rate = len(fl) / dur * 10 if dur else 0
    print(f'\nSFX/loud hits: {len(hits)} ({len(hits) / dur * 10:.1f} per 10s)')
    print(f'Flashes: {len(fl)} ({rate:.1f} per 10s)  target 1.0-2.0 per 10s, about one every 5s')
    if rate < .8: issues.append('too few flashes: add one on the next strongest keywords')
    if rate > 2.3: issues.append('too many flashes: keep only the strongest keywords and real scene jumps')
    if t and t[0] > 5.5: issues.append(f'first flash at {t[0]:.1f}s: the hook needs one in the first ~1.5-5s')
    if t and dur - t[-1] > 7 and not any(h > dur - 7 for h in hits):
        issues.append(f'nothing hits in the last 7s (last flash {dur - t[-1]:.1f}s before the end): put a flash or SFX on the payoff')
    close = [(a, b) for a, b in zip(t, t[1:]) if b - a < 1.0]
    if close: issues.append('flashes closer than 1s apart at ' + ', '.join(f'{a:.1f}/{b:.1f}s' for a, b in close))
    same = [(a['t'], b['t']) for a, b in zip(fl, fl[1:]) if a['color'] == b['color'] != 'white' and b['t'] - a['t'] < 3]
    if same: issues.append('same colored flash twice within 3s at ' + ', '.join(f'{a:.1f}/{b:.1f}s' for a, b in same))
    long_ = [e for e in fl if e['dur'] > .4]
    if long_: issues.append('flashes held too long (>0.4s) at ' + ', '.join(f"{e['t']:.1f}s" for e in long_))
    if fl:
        col = sum(e['color'] != 'white' for e in fl) / len(fl)
        if col < .25: issues.append('almost all flashes are white: use colored flashes on keywords, white for scene jumps')
    if bands and not any(h < .3 for h in hits): issues.append('no SFX at the very start (all references hit at 0.0s)')
    nosfx = sum(1 for e in fl if bands and (lambda i: max(bands[0][i:i + 30].max() - np.median(bands[0][max(0, i - 50):max(1, i - 10)]), bands[1][i:i + 30].max() - np.median(bands[1][max(0, i - 50):max(1, i - 10)])))(int(e['t'] * bands[2])) < 6)
    if fl and nosfx / len(fl) > .3: issues.append(f'{nosfx} of {len(fl)} flashes have no SFX hit (references: ~85% do)')
    print('\nISSUES' if issues else '\nNo issues against the reference targets.')
    for i in issues: print('  - ' + i)
    print('\nThis measures timing and counts only. Still check that each flash sits on a real keyword or scene jump.')


if __name__ == '__main__':
    main(sys.argv[1])
