import numpy as np, wave, sys
def rd(p):
    w=wave.open(p); return np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32), w.getframerate()
def lasers(p, t0=0, t1=1e9, thr=0.9):
    a,sr=rd(p); n=1024; hop=256
    fr=np.fft.rfftfreq(n,1/sr); W=np.hanning(n)
    idx=range(int(t0*sr)//hop, (min(int(t1*sr), len(a))-n)//hop)
    S=np.array([np.abs(np.fft.rfft(a[i*hop:i*hop+n]*W)) for i in idx])
    b1=(fr>1200)&(fr<4500)
    hi=np.log(S[:,b1].sum(1)+1); pf=fr[b1][S[:,b1].argmax(1)]
    hs=hi-np.convolve(hi,np.ones(60)/60,'same')
    out=[]
    for k in range(3,len(hs)-4):
        if hs[k]>thr and hs[k]==hs[k-3:k+4].max(): out.append((round(t0+k*hop/sr,2), round(float(hs[k]),2), int(pf[k])))
    return out
if __name__=='__main__':
    p=sys.argv[1]; t0=float(sys.argv[2]) if len(sys.argv)>2 else 0; t1=float(sys.argv[3]) if len(sys.argv)>3 else 1e9
    for x in lasers(p,t0,t1): print(*x)
