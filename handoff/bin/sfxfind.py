import sys, glob, subprocess, numpy as np, os
SR=8000
def load(p, maxd=None):
    cmd=['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR)]+(['-t',str(maxd)] if maxd else [])+['-f','f32le','-']
    return np.frombuffer(subprocess.run(cmd,capture_output=True).stdout,np.float32).astype(np.float64)
refs=sys.argv[2:]; sfxdir=sys.argv[1]
R={r:load(r) for r in refs}
for f in sorted(glob.glob(sfxdir+'/*')):
    s=load(f,1.2)
    if len(s)<800: continue
    s=s[:int(SR*1.2)]; s=s-s.mean(); ns=np.linalg.norm(s)
    if ns<1e-6: continue
    for r,a in R.items():
        n=len(a)+len(s); N=1<<int(np.ceil(np.log2(n)))
        c=np.fft.irfft(np.fft.rfft(a,N)*np.conj(np.fft.rfft(s,N)),N)[:len(a)-len(s)]
        e=np.sqrt(np.convolve(a*a,np.ones(len(s)),'valid')[:len(c)])+1e-9
        nc=c/(e*ns)
        idx=np.where(nc>0.28)[0]
        hits=[]
        for i in idx[np.argsort(-nc[idx])]:
            if all(abs(i-h)>SR*0.5 for h,_ in hits): hits.append((i,nc[i]))
        for i,v in sorted(hits)[:8]:
            print('%s  %s  %.2fs  %.2f'%(os.path.basename(r),os.path.basename(f),i/SR,v))
