import json,sys
from faster_whisper import WhisperModel
m=WhisperModel('base.en',device='cpu',compute_type='int8',cpu_threads=2)
import wave,numpy as np
w=wave.open(sys.argv[1]); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
segs,_=m.transcribe(a,word_timestamps=False,vad_filter=False)
out=[]
for s in segs:
    out.append([round(s.start,2),round(s.end,2),s.text.strip()]); print(out[-1],flush=True)
json.dump(out,open(sys.argv[2],'w'))
