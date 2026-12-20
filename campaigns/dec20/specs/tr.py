import sys,json,wave,numpy as np,os
os.environ.setdefault('HF_HUB_OFFLINE','1')
from faster_whisper import WhisperModel
m=WhisperModel(sys.argv[1],device='cpu',compute_type='int8',cpu_threads=8)
for f in sys.argv[2:]:
    w=wave.open(f); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
    segs,_=m.transcribe(a,word_timestamps=True,vad_filter=True)
    out=[dict(t=[s.start,s.end],text=s.text.strip(),w=[[x.start,x.end,x.word.strip()] for x in s.words]) for s in segs]
    json.dump(out,open(f[:-4]+'.words.json','w')); print('done',f,len(out),flush=True)
