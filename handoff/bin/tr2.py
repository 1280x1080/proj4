import sys, json, subprocess, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=4, download_root='/tmp/claude-0/s/873993270388/scratchpad/fw')
src, out = sys.argv[1], sys.argv[2]
a = subprocess.run(['ffmpeg','-v','error','-i',src,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
audio = np.frombuffer(a, np.int16).astype(np.float32)/32768
segs,_ = m.transcribe(audio, word_timestamps=True, beam_size=5, condition_on_previous_text=False, vad_filter=True,
                      vad_parameters=dict(min_silence_duration_ms=250), initial_prompt='Fortnite stream. Caedrel and OhnePixel.')
W=[[round(w.start,2), round(w.end,2), w.word.strip()] for s in segs for w in s.words]
json.dump([dict(w=W)], open(out,'w')); print(' '.join(f'{x[2]}@{x[0]}' for x in W))
