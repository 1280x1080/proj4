# trw.py FILE OUT.json [threads] : small.en word times
import sys,json,subprocess,numpy as np
from faster_whisper import WhisperModel
f,o=sys.argv[1:3]
a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f,'-vn','-ac','1','-ar','16000','-f','s16le','-']),np.int16).astype(np.float32)/32768
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=2)
s,_=m.transcribe(a,beam_size=5,word_timestamps=True,condition_on_previous_text=False)
W=[[round(w.start,2),round(w.end,2),w.word.strip()] for x in s for w in x.words]
json.dump({'words':W},open(o,'w')); print(f,' '.join('%s@%.2f'%(w,a) for a,b,w in W))
