# sound only (to set the music level before the render): aud.py SPEC OUT.wav -> also OUT.wav.dlg.wav / .bgm.wav; prints voice / music level per second while somebody talks
import sys,subprocess,numpy as np
spec_,out_=sys.argv[1:3]; src=open('/tmp/claude-0/s/873993270388/scratchpad/bin/camp.py').read().split("if __name__ == '__main__':")[0]; sys.argv=['x',spec_,'x.mp4']; exec(compile(src,'camp','exec')); _cu.hold(SRC,SEGS); build_audio(out_)
import copy; EV[:]=[e for e in EV if e['k']=='mup']; build_audio(out_+'.m.wav'); L=lambda p: np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
v=L(out_+'.m.wav.dlg.wav'); m=L(out_+'.m.wav.bgm.wav'); db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-6); n=1600
D=[(db(v[i:i+n]),db(m[i:i+n])) for i in range(0,min(len(v),len(m))-n,n)]; talk=[(a,b) for a,b in D if a>-28]
print(spec_[-5:],'voice %.1f dB, music %.1f dB, music under the voice by %.1f dB'%(np.median([a for a,_ in talk]),np.median([b for _,b in talk]),np.median([a-b for a,b in talk]))); print('per second (voice/music):',' '.join('%d/%d'%(db(v[i:i+16000]),db(m[i:i+16000])) for i in range(0,len(m)-8000,16000)))
