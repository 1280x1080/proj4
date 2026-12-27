# how loud is every sfx in the mix, before the render? sfxlev.py camp|byb SPEC  -> per sound: its own level (loudest 100 ms), voice + song at that moment, the difference. Aim: 4 to 12 dB under the voice where somebody talks (camera flash louder)
import sys,os,subprocess,numpy as np   # the wav has the process number in its name, so several can run at once
r_,spec_=sys.argv[1:3]; out_=f'/tmp/sfxlev_{os.getpid()}.wav'; src=open('/tmp/claude-0/s/873993270388/scratchpad/bin/'+r_+'.py').read().split("if __name__ == '__main__':")[0]; sys.argv=['x',spec_,'x.mp4']; exec(compile(src,r_,'exec')); _cu.hold(SRC,SEGS); build_audio(out_)
L=lambda p: np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
a=L(out_); E0=list(EV); EV[:]=[e for e in EV if e['k']=='mup']; build_audio(out_); v=L(out_); n=min(len(a),len(v)); a,v=a[:n],v[:n]; w=np.ones(n,bool)   # the same mix without sfx
for _ in range(6): g=(a[w]*v[w]).sum()/(v[w]**2).sum(); r=a-g*v; e=np.convolve(r**2,np.ones(1600)/1600,'same'); w=e<=np.percentile(e,45)
pk=lambda x,t,d=.7: max([20*np.log10(np.sqrt((x[i:i+1600]**2).mean())+1e-6) for i in range(max(0,int((t-.05)*16000)),min(n-1600,int((t+d)*16000)),400)] or [-99])
R=[]
for e in E0:
    f=e.get('f') or e.get('sfx') or {'cflash':'camera flash'}.get(e['k']); t=e.get('t')
    if f and t is not None: R.append((t/SPD,f,e['k']))
for t,f,k in sorted(R): s,b=pk(r,t),pk(v*g,t); print('%6.2f %-34s sfx %6.1f  voice+song %6.1f  diff %+5.1f'%(t,f[:34],s,b,s-b))
print('gain %.2f'%g)
