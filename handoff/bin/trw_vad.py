import json,sys,subprocess,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=int(sys.argv[3]) if len(sys.argv)>3 else 4)
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
segs,_=m.transcribe(a,word_timestamps=True,vad_filter=True,beam_size=5,condition_on_previous_text=False)
out=[]
for s in segs:
    out.append(dict(t=[round(s.start,2),round(s.end,2)],text=s.text.strip(),w=[[round(w.start,2),round(w.end,2),w.word.strip()] for w in s.words]))
    print(s.start, s.text, flush=True)
json.dump(out,open(sys.argv[2],'w'))
