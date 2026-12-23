import subprocess,numpy as np,json,sys
from faster_whisper import WhisperModel
P={'c23':[(58,87),(667,696),(725,783),(1421,1450)],'sat':[(103,120),(172,180),(473,482),(533,542)],
   'veg2':[(249,272),(623,646),(1088,1099)],'c22':[(225,253),(1015,1044),(1552,1636)],'oop':[(340,367)]}
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=4)
out={}
for v,pk in P.items():
    W=[]
    for a,b in pk:
        a0=max(0,a-45); b0=b+45
        au=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-ss',str(a0),'-t',str(b0-a0),'-i',f'/dev/shm/ns/{v}.mp4','-ac','1','-ar','16000','-f','s16le','-']),np.int16).astype(np.float32)/32768
        segs,_=m.transcribe(au,beam_size=1,word_timestamps=True,vad_filter=True)
        W+= [[round(w.start+a0,2),round(w.end+a0,2),w.word.strip()] for s in segs for w in s.words]
    out[v]=W; print(v,len(W),flush=True)
json.dump(out,open('nico/mr/words.json','w'))
