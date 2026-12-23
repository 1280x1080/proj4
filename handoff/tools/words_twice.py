import sys,subprocess,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('medium.en',device='cpu',compute_type='int8',cpu_threads=2)
for a in sys.argv[1:]:
    f,s,e=a.rsplit(':',2);s,e=float(s),float(e)
    for af in ('highpass=100','highpass=100,dynaudnorm=f=150:g=7'):
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','quiet','-ss',str(s),'-i',f,'-t',str(e-s),'-vn','-af','aresample=async=1:first_pts=0,'+af,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
        q,_=m.transcribe(x,word_timestamps=True,condition_on_previous_text=False); print(a,'|',' '.join('%s(%.2f)'%(k.word.strip(),k.start+s) for z in q for k in z.words),flush=True)
    r=np.array([20*np.log10(np.sqrt((x[i:i+1600]**2).mean())+1e-6) for i in range(0,len(x)-1600,1600)]); print('   db',' '.join('%.1f:%d'%(s+i*.1,v) for i,v in enumerate(r)))
