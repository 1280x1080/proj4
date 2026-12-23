import subprocess,numpy as np,json,sys,os
from faster_whisper import WhisperModel
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=4)
for v in sys.argv[1:]:
    out=f'nico/mr/{v}_full.json'
    if os.path.exists(out): continue
    au=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f'/dev/shm/ns/{v}.mp4','-ac','1','-ar','16000','-f','s16le','-']),np.int16).astype(np.float32)/32768
    segs,_=m.transcribe(au,beam_size=1,word_timestamps=True,vad_filter=True,condition_on_previous_text=False)
    W=[[round(w.start,2),round(w.end,2),w.word.strip()] for s in segs for w in s.words]
    json.dump(W,open(out,'w')); print(v,len(W),flush=True)
