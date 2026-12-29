# g.mkv: the car drives into the shade (face black) and the vlog fades out at the end -> same face brightness on every frame
import cv2,numpy as np,subprocess
f='hq/g.mkv'; v=cv2.VideoCapture(f); D=cv2.FaceDetectorYN.create('/home/user/proj4/.claude/skills/human-clip-mastery/assets/yunet.onnx','',(960,540),.4); L=[]; X=[]; last=(355,240)
while True:
    ok,m=v.read()
    if not ok: break
    s=cv2.resize(m,(960,540))
    if len(L)%3==0:
        _,F=D.detect(s)
        if F is not None: x=max(F,key=lambda q:q[3]); last=(int(x[8]),int(x[9]))
    a,b=last; p=s[max(0,b-45):b+45,max(0,a-35):a+35]; L.append(max(3,p.mean())); X.append(np.percentile(s,99))
L=np.array(L); X=np.array(X); fade=np.ones(len(L)); n=int(27.0*30); fade[n:]=np.clip(217/X[n:],1,1.7)
Ls=L*fade; k=np.hanning(13); k/=k.sum(); Ls=np.convolve(np.pad(Ls,6,'edge'),k,'valid'); T=92.
g=np.clip(np.log(T/255)/np.log(Ls/255),.56,1.02)   # exponent
print('face',L[::30].round(),'exp',g[::30].round(2))
v=cv2.VideoCapture(f); w=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','2560x1440','-r','30','-i','-','-i',f,'-map','0:v','-map','1:a','-vf','hqdn3d=3:3:5:5','-c:v','libx264','-preset','veryfast','-crf','14','-g','30','-pix_fmt','yuv420p','-c:a','copy','hq/gl.mkv'],stdin=subprocess.PIPE)
for i in range(len(L)):
    ok,m=v.read(); 
    if not ok: break
    x=np.arange(256)/255.; y=np.clip(x*fade[i],0,1); y=y**g[i]; q=cv2.LUT(m,(y*255).astype(np.uint8))
    k_=max(0,min(1,(.85-g[i])/.25))   # dark frames: smooth the colour blocks, a bit less colour, light stays sharp
    if k_>0: z=cv2.cvtColor(q,cv2.COLOR_BGR2YCrCb).astype(np.float32); c=cv2.GaussianBlur(z[:,:,1:],(0,0),14); z[:,:,1:]=z[:,:,1:]*(1-k_)+(128+(c-128)*.85)*k_; z[:,:,0]=z[:,:,0]*(1-.6*k_)+cv2.bilateralFilter(z[:,:,0],7,14,5)*.6*k_; q=cv2.cvtColor(np.clip(z,0,255).astype(np.uint8),cv2.COLOR_YCrCb2BGR)
    w.stdin.write(q.tobytes())
w.stdin.close(); w.wait()
