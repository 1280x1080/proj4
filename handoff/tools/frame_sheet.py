import cv2,sys,numpy as np
def sheet(f,o,step,w,n,t0=0,t1=None):
    v=cv2.VideoCapture(f);fps=v.get(5);N=v.get(7);t1=t1 or N/fps;c=[];ts=np.arange(t0,t1-.03,step);k=int(t0*fps);v.set(1,k)
    for t in ts:
        while k<int(t*fps): v.grab();k+=1
        ok,x=v.read();k+=1
        if not ok: break
        x=cv2.resize(x,(w,int(w*x.shape[0]/x.shape[1])),interpolation=cv2.INTER_AREA);cv2.putText(x,'%.1f'%t,(3,14),0,.45,(0,255,255),1);c.append(x)
    while len(c)%n:c.append(np.zeros_like(c[0]))
    cv2.imwrite(o,np.vstack([np.hstack(c[i:i+n]) for i in range(0,len(c),n)]),[1,80])
if __name__=='__main__': a=sys.argv; sheet(a[1],a[2],float(a[3]),int(a[4]),int(a[5]),*[float(z) for z in a[6:]])
