"""Shared listening / measuring helpers for the campaign clip editor.

Everything that decides WHERE a cut may land lives here, so analyze.py, cut.py, render.py and check.py agree.
Times are seconds in the source file, counted from the container start (ffmpeg -ss time)."""
import glob, hashlib, json, os, re, shutil, subprocess, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(os.path.dirname(HERE), 'assets')
MODELS = os.environ.get('CLIP_MODELS') or next((d for d in (os.path.expanduser('~/.cache/clip-editor/models'), '/opt/clip-editor/models') if os.path.isdir(d)), os.path.expanduser('~/.cache/clip-editor/models'))
SR = 16000
HOP = 80            # 5 ms envelope hop at 16 kHz
HOP_S = HOP / SR
THREADS = max(1, min(8, os.cpu_count() or 2))


def die(msg):
    print('ERROR: ' + msg, file=sys.stderr); sys.exit(2)


def jload(p):
    with open(p, encoding='utf8') as f: return json.load(f)


def jdump(o, p, indent=1):
    with open(p, 'w', encoding='utf8') as f: json.dump(o, f, ensure_ascii=False, indent=indent)


def run(cmd, **k):
    r = subprocess.run(cmd, capture_output=True, **k)
    if r.returncode: die(f"{cmd[0]} failed: {r.stderr.decode('utf8', 'replace')[-800:]}")
    return r


def model(pattern):
    hits = sorted(glob.glob(os.path.join(MODELS, pattern)))
    if not hits: die(f'model missing: {pattern} (looked in {MODELS}). Run scripts/setup.sh first.')
    return hits[0]


# ---------------------------------------------------------------- media
def probe(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_format', '-show_streams', '-of', 'json', path], capture_output=True)
    if r.returncode: return None
    d = json.loads(r.stdout or '{}'); out = dict(path=os.path.abspath(path), duration=float(d.get('format', {}).get('duration') or 0), video=False, audio=False)
    for s in d.get('streams', []):
        if s.get('codec_type') == 'video' and not s.get('disposition', {}).get('attached_pic') and not out['video']:
            def fr(x):
                a, b = (x or '0/1').split('/'); return float(a) / float(b) if float(b) else 0.0
            w, h = int(s.get('width', 0)), int(s.get('height', 0)); rot = 0
            for sd in s.get('side_data_list', []):
                if 'rotation' in sd: rot = int(sd['rotation'])
            rot = int(s.get('tags', {}).get('rotate', rot))
            if abs(rot) % 180 == 90: w, h = h, w
            a, _, b = (s.get('sample_aspect_ratio') or '1:1').partition(':')
            if a.isdigit() and b.isdigit() and int(a) and int(b) and a != b: w = int(round(w * int(a) / int(b) / 2)) * 2      # stretched pixels: use the size it is shown at
            out.update(video=True, w=w, h=h, fps=round(fr(s.get('avg_frame_rate')) or fr(s.get('r_frame_rate')) or 30.0, 3), codec=s.get('codec_name'),
                       hdr=s.get('color_transfer') in ('smpte2084', 'arib-std-b67'))
        elif s.get('codec_type') == 'audio' and not out['audio']:
            out.update(audio=True, asr=int(s.get('sample_rate', 48000)), ach=int(s.get('channels', 2)))
    return out


def scaler(m, w, h):
    """filter that brings a source to w x h. HDR phone video is brought back to normal colours, or it would look grey"""
    if not m.get('hdr'): return f'scale={w}:{h}'
    if 'z' not in _HDR: _HDR['z'] = b' zscale ' in subprocess.run(['ffmpeg', '-hide_banner', '-filters'], capture_output=True).stdout
    return f'zscale=w={w}:h={h}:t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:param=0.6:desat=0:peak=5,zscale=t=bt709:m=bt709:r=tv,format=yuv420p' if _HDR['z'] else f'scale={w}:{h},eq=contrast=1.15:saturation=1.35'


_HDR = {}


def pcm(path, sr=SR, ch=1, ss=None, t=None):
    """decoded audio, padded so sample 0 is container time `ss` even when the audio stream starts late or has gaps"""
    cmd = ['ffmpeg', '-nostdin', '-v', 'error']
    if ss: cmd += ['-ss', f'{ss:.6f}']
    if t is not None: cmd += ['-t', f'{t:.6f}']
    cmd += ['-i', path, '-vn', '-af', f'aresample={sr}:async=1:first_pts=0', '-ac', str(ch), '-ar', str(sr), '-f', 'f32le', '-']
    x = np.frombuffer(run(cmd).stdout, np.float32)
    return x.copy() if ch == 1 else x.reshape(-1, ch).copy()


def fhash(path):
    h = hashlib.sha1(); h.update(str(os.path.getsize(path)).encode())
    with open(path, 'rb') as f:
        h.update(f.read(1 << 20)); f.seek(max(0, os.path.getsize(path) - (1 << 20))); h.update(f.read(1 << 20))
    return h.hexdigest()[:12]


def slug(name):
    s = re.sub(r'\[[A-Za-z0-9_-]{11}\]', '', os.path.splitext(os.path.basename(name))[0]).lower()
    s = re.sub(r'[^a-z0-9]+', '_', s).strip('_')
    return s[:40] or 'clip'


def tc(t):
    t = max(0.0, t); h, r = divmod(t, 3600); m, s = divmod(r, 60)
    return (f'{int(h)}:' if h >= 1 else '') + f'{int(m):02d}:{s:04.1f}' if h >= 1 else f'{int(m)}:{s:04.1f}'


# ---------------------------------------------------------------- listening models (lazy, one instance each)
_M = {}
TIMED = ('en', 'eu')      # languages whose recogniser gives a time for every word


def _sherpa():
    try: import sherpa_onnx
    except ImportError: die('sherpa-onnx is not installed. Run scripts/setup.sh first.')
    return sherpa_onnx


def recognizer(lang='en'):
    k = 'asr_' + lang
    if k in _M: return _M[k]
    so = _sherpa()
    if lang in ('en', 'eu'):
        d = os.path.dirname(model('*parakeet-tdt-0.6b-v' + ('2' if lang == 'en' else '3') + '*/tokens.txt'))
        _M[k] = so.OfflineRecognizer.from_transducer(encoder=d + '/encoder.int8.onnx', decoder=d + '/decoder.int8.onnx', joiner=d + '/joiner.int8.onnx',
                                                     tokens=d + '/tokens.txt', num_threads=THREADS, model_type='nemo_transducer')
    else:
        d = os.path.dirname(model('sherpa-onnx-whisper-*/*tokens.txt'))
        enc = (sorted(glob.glob(d + '/*encoder.int8.onnx')) or sorted(glob.glob(d + '/*encoder.onnx')))[0]
        dec = (sorted(glob.glob(d + '/*decoder.int8.onnx')) or sorted(glob.glob(d + '/*decoder.onnx')))[0]
        _M[k] = so.OfflineRecognizer.from_whisper(encoder=enc, decoder=dec, tokens=glob.glob(d + '/*tokens.txt')[0], language={'auto': '', 'second-en': 'en', 'second-eu': ''}.get(lang, lang),
                                                  num_threads=THREADS)
    return _M[k]


def _decode(x, lang):
    r = recognizer(lang); s = r.create_stream()
    if lang not in TIMED and hasattr(s, 'set_option'): s.set_option('max_tokens_per_second', '20')       # fast talkers: the default stops after 6 word pieces a second
    s.accept_waveform(SR, np.concatenate([np.zeros(int(.25 * SR), np.float32), x.astype(np.float32), np.zeros(int(.5 * SR), np.float32)]))
    r.decode_stream(s); R = s.result
    toks, ts = list(R.tokens), [float(t) - .25 for t in R.timestamps]
    lp = list(getattr(R, 'ys_log_probs', []) or []) or [0.0] * len(toks)
    out = []
    if not ts and R.text.strip():   # engine without token times: spread the words evenly, flagged as unsure
        w = R.text.split(); d = len(x) / SR / max(1, len(w))
        return [dict(w=a, s=i * d, lp=-9.0) for i, a in enumerate(w)]
    for t, a, p in zip(toks, ts, lp):
        if (t[:1] in (' ', '\u2581')) or not out: out.append(dict(w=t.strip(' \u2581'), s=max(0.0, a), lp=float(p)))
        else: out[-1]['w'] += t; out[-1]['lp'] = min(out[-1]['lp'], float(p))
    return [w for w in out if w['w'].strip()]


def second_opinion(x, lang='en'):
    """what the other recogniser (Whisper) hears, or '' when it is not installed or stuck on a scream"""
    if not glob.glob(os.path.join(MODELS, 'sherpa-onnx-whisper-*/*tokens.txt')): return ''
    t = [w['w'] for w in _decode(x, 'second-' + lang if lang in TIMED else lang)]; s = ' '.join(t)
    return '' if not t or len(s) > 16 * len(x) / SR + 24 or max(len(w) for w in t) > 18 or _looped([plain(w) for w in t]) else s


def _looped(t):
    """the recogniser got stuck and repeats itself (people do say "no no no", so only phrases of 2+ words count)"""
    for n in range(2, 8):
        k = 1
        while n * (k + 1) <= len(t) and t[-n * (k + 1):-n * k] == t[-n:]: k += 1
        if k >= 4 and n * k > .5 * len(t): return True
    return False


def transcribe_phrases(x, lang, progress=None):
    """Whisper languages: text per spoken phrase. Phrase edges are exact, word times inside a phrase are estimates"""
    ed = Edges(denoise(x)); P = []
    for a, b in ed._runs(ed.active):
        s, e = a * HOP_S, b * HOP_S
        if P and s - P[-1][1] < (.28 if s - P[-1][0] < 1.2 else .12) and e - P[-1][0] < 9: P[-1][1] = e      # short phrases = more exact edges, but too short and the recogniser guesses
        else: P.append([s, e])
    out = []
    for k, (a, b) in enumerate(P):
        if b - a < .15: continue
        for pad in (.12, .35, .02):      # a slightly different window usually gets it unstuck
            tx = [w for w in (q['w'] for q in _decode(x[int(max(0, a - pad) * SR):int((b + pad + .03) * SR)], lang)) if re.search(r'\w', w)]
            if not tx or (len(tx) / (b - a) <= 8 and not _looped([plain(w) for w in tx])): break
        else: continue
        if progress: progress((k + 1) / len(P))
        L = np.cumsum([0] + [len(w) + 1.5 for w in tx]); L = L / L[-1] * (b - a)
        for q, (w, p) in enumerate(zip(tx, L)): out.append(dict(w=w, s=round(a + float(p), 3), lp=-.5, **({} if q else {'ph': [round(a, 3), round(b, 3)]})))
    return out


def phrase_only(words):
    """without real word times only the measured edges of a phrase can be trusted: treat everything inside it as one sound"""
    end = None
    for k, w in enumerate(words):
        if w.get('ph'): w['s'], end = w['ph']
        last = k + 1 == len(words) or words[k + 1].get('ph')
        if last and end is not None: w['e'] = max(w['s'] + .05, end)
        w['glue'] = not last; w['gap'] = round(max(0.0, words[k + 1]['ph'][0] - w['e']), 3) if last and k + 1 < len(words) else 0.0 if not last else w.get('gap', 0)
        if not last: w['e'] = min(w['e'], words[k + 1]['s']) if words[k + 1]['s'] > w['s'] else w['s'] + .05


def transcribe(x, lang='en', chunk=28.0, progress=None):
    """word list [{w, s, lp}] for any length. Long audio is split at its quietest moments so no word is halved."""
    if lang not in TIMED: return transcribe_phrases(x, lang, progress)
    n = len(x) / SR; words = []; a = 0.0
    e = env_db(x, win=1600)
    while a < n - 0.05:
        b = min(n, a + chunk)
        if n - b > 0.5:
            i0, i1 = int((a + chunk * .6) / HOP_S), int(b / HOP_S); seg = e[i0:i1]
            if len(seg): b = (i0 + int(np.argmin(np.convolve(seg, np.ones(40) / 40, 'same')))) * HOP_S
        else: b = n
        for w in _decode(x[int(a * SR):int(b * SR)], lang):
            w['s'] = round(min(b - .02, a + w['s']), 3); words.append(w)
        a = b
        if progress: progress(b / n)
    return [w for w in words if re.search(r'\w', w['w'])]


def denoise(x):
    """speech-only version for MEASURING word edges (never used in the final mix)"""
    so = _sherpa()
    if 'dn' not in _M:
        c = so.OfflineSpeechDenoiserConfig(model=so.OfflineSpeechDenoiserModelConfig(gtcrn=so.OfflineSpeechDenoiserGtcrnModelConfig(model=model('gtcrn_simple.onnx')), num_threads=THREADS))
        _M['dn'] = so.OfflineSpeechDenoiser(c)
    out = []
    for i in range(0, len(x), SR * 60):
        out.append(np.array(_M['dn'].run(x[i:i + SR * 60].astype(np.float32), SR).samples, np.float32))
    y = np.concatenate(out) if out else np.zeros(0, np.float32)
    return np.pad(y, (0, max(0, len(x) - len(y))))[:len(x)]


def vocals(path, ss, t):
    """vocal stem at 16 kHz for sources with music under the speech"""
    so = _sherpa()
    if 'sep' not in _M:
        _M['sep'] = so.OfflineSourceSeparation(so.OfflineSourceSeparationConfig(model=so.OfflineSourceSeparationModelConfig(
            uvr=so.OfflineSourceSeparationUvrModelConfig(model=model('UVR_MDXNET_9482.onnx')), num_threads=THREADS)))
    x = np.ascontiguousarray(pcm(path, 44100, 2, ss, t).T)
    if x.shape[1] < 4410: return np.zeros(int(t * SR), np.float32)
    v = np.array(_M['sep'].process(sample_rate=44100, samples=x).stems[0].data, np.float32).mean(0)
    k = np.arange(int(len(v) * SR / 44100)) * 44100 / SR
    v = np.convolve(v, np.ones(3) / 3, 'same')
    return np.interp(k, np.arange(len(v)), v).astype(np.float32)


GROUPS = {
    'laugh': ['Laughter', 'Snicker', 'Giggle', 'Belly laugh', 'Chuckle, chortle', 'Baby laughter'],
    'yell': ['Screaming', 'Yell', 'Shout', 'Bellow', 'Whoop', 'Battle cry', 'Children shouting'],
    'crowd': ['Crowd', 'Cheering', 'Applause', 'Clapping'],
    'impact': ['Slam', 'Bang', 'Breaking', 'Smash, crash', 'Crushing', 'Shatter', 'Glass', 'Thump, thud', 'Explosion', 'Slap, smack', 'Thunk', 'Gunshot, gunfire', 'Boom'],
    'gasp': ['Gasp', 'Sigh', 'Groan', 'Wail, moan', 'Crying, sobbing', 'Whimper'],
    'music': ['Music', 'Singing', 'Male singing', 'Female singing', 'Rapping', 'Musical instrument'],
    'speech': ['Speech', 'Male speech, man speaking', 'Female speech, woman speaking', 'Conversation', 'Narration, monologue'],
}
_INV = {n: g for g, ns in GROUPS.items() for n in ns}


def sound_events(x, win=1.6, hop=0.8):
    """per-window probability of laugh / yell / crowd / impact / gasp / music / speech"""
    so = _sherpa()
    if 'tag' not in _M:
        d = os.path.dirname(model('*audio-tagging*/class_labels_indices.csv'))
        m = d + '/model.int8.onnx'
        _M['tag'] = so.AudioTagging(so.AudioTaggingConfig(model=so.AudioTaggingModelConfig(ced=m, num_threads=THREADS), labels=d + '/class_labels_indices.csv', top_k=40))
    rows = []
    for a in np.arange(0, max(hop, len(x) / SR - win * .5), hop):
        c = x[int(a * SR):int((a + win) * SR)]
        if len(c) < SR * .5: break
        s = _M['tag'].create_stream(); s.accept_waveform(SR, c.astype(np.float32)); g = {}
        for e in _M['tag'].compute(s):
            k = _INV.get(e.name)
            if k: g[k] = max(g.get(k, 0.0), float(e.prob))
        rows.append((round(float(a), 2), {k: round(v, 2) for k, v in g.items() if v >= .05}))
    return rows


def speakers(x):
    """[(start, end, speaker index)]"""
    so = _sherpa()
    if 'dia' not in _M:
        _M['dia'] = so.OfflineSpeakerDiarization(so.OfflineSpeakerDiarizationConfig(
            segmentation=so.OfflineSpeakerSegmentationModelConfig(pyannote=so.OfflineSpeakerSegmentationPyannoteModelConfig(model=model('*pyannote-segmentation-3-0/model.onnx')), num_threads=THREADS),
            embedding=so.SpeakerEmbeddingExtractorConfig(model=model('wespeaker_en_voxceleb_CAM++.onnx'), num_threads=THREADS),
            clustering=so.FastClusteringConfig(num_clusters=-1, threshold=0.6), min_duration_on=0.2, min_duration_off=0.3))
    if len(x) < SR: return []
    return [(round(s.start, 2), round(s.end, 2), int(s.speaker)) for s in _M['dia'].process(x.astype(np.float32)).sort_by_start_time()]


# ---------------------------------------------------------------- word edges
def env_db(x, win=320, hop=HOP):
    """RMS in dB every 5 ms, window centred on the hop. Works in blocks, so hours of sound fit in memory"""
    if len(x) < win: return np.full(max(1, len(x) // hop), -90.0)
    n = len(x) // hop; out = np.empty(n, np.float32); step = 120000
    for i in range(0, n, step):
        j = min(n, i + step); a0 = max(0, i * hop + hop // 2 - win // 2); b0 = min(len(x), (j - 1) * hop + hop // 2 + win // 2)
        c = np.concatenate([[0.0], np.cumsum(x[a0:b0].astype(np.float64) ** 2)]); ctr = np.arange(i, j) * hop + hop // 2
        a = np.clip(ctr - win // 2, a0, b0) - a0; b = np.clip(ctr + win // 2, a0, b0) - a0
        out[i:j] = 10 * np.log10(np.maximum(0, c[b] - c[a]) / np.maximum(1, b - a) + 1e-9)
    return out.astype(np.float64)


def _roll(e, half, q):
    """rolling percentile on a coarse grid (cheap), back to full rate"""
    step = 40; idx = np.arange(0, len(e), step)
    v = np.array([np.percentile(e[max(0, i - half):i + half + 1], q) for i in idx])
    return np.interp(np.arange(len(e)), idx, v)


class Edges:
    """Real sound edges around words. Built on a de-noised voice track, so room noise doesn't hide the gaps.

    active[i] is True while the voice is sounding. Islands (runs of active) are what a cut must never slice,
    unless two words are spoken as one breath ('glued'), in which case the quietest valley is used and flagged."""

    def __init__(self, voice, t0=0.0):
        self.t0 = t0; self.e = env_db(voice)
        k = np.ones(3) / 3; self.es = np.convolve(self.e, k, 'same') if len(self.e) >= 3 else self.e
        loud = _roll(self.es, int(2.5 / HOP_S), 95); floor = _roll(self.es, int(4.0 / HOP_S), 5)
        self.loud = loud; self.thr = np.clip(np.maximum(floor + 9, loud - 36), -62, loud - 16)
        a = self.es > self.thr
        self.active = self._clean(a, fill=3, drop=2)

    @staticmethod
    def _runs(m):
        if not len(m): return []
        d = np.flatnonzero(np.diff(np.concatenate([[0], m.astype(np.int8), [0]])))
        return list(zip(d[0::2].tolist(), d[1::2].tolist()))

    def _clean(self, m, fill, drop):
        m = m.copy()
        for a, b in self._runs(~m):
            if b - a <= fill and a > 0 and b < len(m): m[a:b] = True
        for a, b in self._runs(m):
            if b - a <= drop: m[a:b] = False
        return m

    def i(self, t): return int(np.clip(round((t - self.t0) / HOP_S), 0, max(0, len(self.e) - 1)))
    def t(self, i): return self.t0 + i * HOP_S
    def level(self, t): return float(self.es[self.i(t)])
    def live(self, t): return bool(self.active[self.i(t)])

    def quiet_runs(self, a, b, pad=0.0):
        """[(start, end)] inactive stretches touching [a, b]; each run is returned whole, not clipped"""
        ia, ib = self.i(a - pad), self.i(b + pad); out = []
        lo = ia
        while lo > 0 and not self.active[lo] and not self.active[lo - 1]: lo -= 1
        hi = ib
        while hi < len(self.active) - 1 and not self.active[hi] and not self.active[hi + 1]: hi += 1
        for p, q in self._runs(~self.active[lo:hi + 1]):
            p += lo; q += lo
            if q > ia and p <= ib: out.append((self.t(p), self.t(q)))
        return out

    def valley(self, a, b, n, pull=14.0):
        """quietest point in [a, b], pulled gently toward the expected time n"""
        ia, ib = self.i(a), max(self.i(a) + 1, self.i(b)); seg = self.es[ia:ib]; ts = self.t0 + np.arange(ia, ib) * HOP_S
        k = int(np.argmin(seg + pull * np.abs(ts - n) / max(.05, (b - a) / 2))); return float(ts[k]), float(self.loud[ia + k] - seg[k])


HARD_END = re.compile(r"(t|k|p|d|g|b|ck|ch|tch|x|q|que)$")      # these end with a silence, then a small burst
SOFT_END = re.compile(r"(s|z|f|v|th|sh|ce|se|ze|ge|x|h)$")       # these end with a quiet hiss
SOFT_START = re.compile(r"^(h|f|s|sh|th|v|z|wh)")
HARD_START = re.compile(r"^(t|k|p|d|g|b|c|q|ch|j)")


def plain(w): return re.sub(r"[^a-z0-9']", '', w.lower())


def refine(words, ed, end):
    """Give every word its real start `s` and end `e`, plus `gap` (quiet time after it) and `glue`
    (True when it runs straight into the next word, so a cut there would be a compromise)."""
    n = len(words)
    if not n: return words
    nom = [w['s'] for w in words] + [end]
    bounds = [None] * (n + 1)   # bounds[i] = (end of word i-1, start of word i, glued, depth)
    for i in range(n + 1):
        c = nom[i]
        lo = (nom[i - 1] + 0.05) if i > 0 else ed.t0
        if i > 0 and bounds[i - 1] and bounds[i - 1][1] is not None: lo = max(lo, bounds[i - 1][1] + 0.05); c = max(c, lo + .01)
        hi = (nom[i + 1] - 0.03) if i + 1 <= n - 1 else (end if i < n else end)
        a, b = max(lo, c - 0.26), min(hi, c + 0.26)
        if i == n: a, b = max(nom[n - 1] + 0.08, lo, ed.t0), end
        if b <= a: b = a + 0.02
        runs = [r for r in ed.quiet_runs(a, b) if r[1] - r[0] >= 0.02 and r[1] > a and r[0] < b]
        if i == 0:
            on = [r for r in runs if r[1] <= b + .3]
            st = on[-1][1] if on else a if ed.live(a) and a > c - .05 else ed.valley(a, max(a + .02, c + .05), c)[0]
            bounds[0] = (None, min(st, max(c + .3, st)) if st <= c + .35 else c, False, 60.0); continue
        if i == n:
            # last word: walk to the first long quiet
            t = max(nom[n - 1] + 0.06, lo); e = None
            for r in ed.quiet_runs(t, end):
                if r[1] - r[0] >= 0.13 or r[1] >= end - .02: e = max(t, r[0]); break
            bounds[n] = (e if e is not None else end, None, e is None, 60.0); continue
        if runs:
            def off(r, t): return 0.0 if r[0] - .02 <= t <= r[1] + .02 else min(abs(r[0] - t), abs(r[1] - t))
            def score(r):
                d = off(r, c)
                if i + 1 < n and d > .06 and off(r, nom[i + 1]) < d - .02: return -9.0      # this silence belongs to the next word boundary
                return min(r[1] - r[0], .22) / .22 - d / .16
            r = max(runs, key=score)
            if score(r) > -0.55:
                e0, s1 = r
                # a tiny island next to the gap is usually the burst that finishes the previous word ("got", "back")
                for q in runs:
                    if q[0] > e0 and q is not r and 0.0 < q[0] - s1 <= 0.09 and q[1] - q[0] >= .03 and q[1] <= hi + .02:
                        pv, nx = plain(words[i - 1]['w']), plain(words[i]['w'])
                        if HARD_END.search(pv) and not (HARD_START.search(nx) and q[1] - q[0] < .05): e0, s1 = max(e0, q[0]), q[1]
                bounds[i] = (e0, s1, False, 60.0); continue
        v, depth = ed.valley(max(a, c - .13), min(b, c + .13), c)
        bounds[i] = (v, v, True, round(depth, 1))
    for i, w in enumerate(words):
        s = bounds[i][1]; e = bounds[i + 1][0]
        if s is None: s = w['s']
        if e is None or e <= s + .03: e = max(s + .05, min(nom[i + 1], s + .4))
        w['n'] = w['s']; w['s'], w['e'] = round(float(s), 3), round(float(e), 3)
    for i, w in enumerate(words):   # a word is over at its first long silence, even if stray noises follow it
        nx = words[i + 1]['s'] if i + 1 < n else end
        for q in ed.quiet_runs(w['s'] + .06, nx):
            if q[1] - q[0] >= 0.16 and w['s'] + .06 < q[0] < w['e']:
                w['e'] = round(q[0], 3)
                if i + 1 < n: bounds[i + 1] = (q[0], bounds[i + 1][1], False, 60.0)
                break
    for i, w in enumerate(words):
        if i + 1 < n:
            if words[i + 1]['s'] < w['e']: words[i + 1]['s'] = w['e']
            w['gap'] = round(words[i + 1]['s'] - w['e'], 3); w['glue'] = bool(bounds[i + 1][2]); w['depth'] = float(bounds[i + 1][3])
        else: w['gap'] = round(max(0.0, end - w['e']), 3); w['glue'] = False; w['depth'] = 60.0
    return words


def second_listen(words, x, ed, lang='en'):
    """The recogniser skips lines in noisy talk. Look for voice without words (and words that last far too long), decode
    just that spot again, and add what was missed. -> number of words gained"""
    n = len(words); end = len(x) / SR; spots = []
    if not n or lang not in TIMED: return 0
    for i, w in enumerate(words):
        nx = words[i + 1]['s'] if i + 1 < n else end; long = .55 + .09 * len(plain(w['w']))
        if w['e'] - w['s'] > long: spots.append((w['s'] + .3, nx))
        elif nx - w['e'] > .45 and ed.active[ed.i(w['e'] + .1):max(ed.i(w['e'] + .1) + 1, ed.i(nx - .05))].sum() * HOP_S > .35: spots.append((w['e'], nx))
    if words[0]['s'] > .6 and ed.active[ed.i(0):ed.i(words[0]['s'] - .1)].sum() * HOP_S > .35: spots.insert(0, (0.0, words[0]['s']))
    spots = sorted(spots, key=lambda q: q[0] - q[1])[:max(60, int(end / 20))]; gained = 0
    for a, b in spots:
        b = min(b, a + 14); best = []; voice = ed.active[ed.i(a):max(ed.i(a) + 1, ed.i(b))].sum() * HOP_S
        for pad in (.9, 1.8, .25):
            if len(best) >= max(1, 1.6 * voice): break      # enough words for that much voice
            lo, hi = max(0, a - pad), min(end, b + pad); got = [dict(q, s=round(lo + q['s'], 3)) for q in _decode(x[int(lo * SR):int(hi * SR)], lang) if re.search(r'\w', q['w'])]
            inside = [q for q in got if a + .02 <= q['s'] <= b - .10 and q['lp'] > -1.6]
            if len(inside) > len(best): best = inside
        old = [w for w in words if a <= w.get('n', w['s']) < b - .02]
        nb = [plain(w['w']) for w in words if w.get('n', w['s']) >= b - .02][:3]; pv = [plain(w['w']) for w in words if w.get('n', w['s']) < a][-2:]
        while best and best[-1:] and plain(best[-1]['w']) in nb[:1] and b - best[-1]['s'] < .35: best.pop()      # the next word, heard a little early
        while best and plain(best[0]['w']) in pv[-1:] and best[0]['s'] - a < .35: best.pop(0)
        if len(best) > len(old):
            for w in old: words.remove(w)
            words += [dict(w=q['w'], s=q['s'], lp=min(q['lp'], -.3)) for q in best]; words.sort(key=lambda w: w.get('n', w['s'])); gained += len(best) - len(old)
    return gained


def voice_track(path, ss, t, music=False):
    x = vocals(path, ss, t) if music else pcm(path, SR, 1, ss, t)
    return denoise(x)
