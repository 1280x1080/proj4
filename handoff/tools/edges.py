# every cut of a finished video, frame by frame (8 before, 4 after): finds one wrong frame at a cut.  edges.py camp|byb|half SPEC VIDEO OUT.jpg
import sys,json,cv2,numpy as np
r,spec,VID_,OUT_=sys.argv[1:5]
if r=='half':
    j=json.load(open(spec+'/spec.json')); c=0; C=[]
    for q in j['segments']: c+=q[1]-q[0]; C.append(c/j.get('speed',1.05))
    C=C[:-1]
else:
    src=open('/tmp/claude-0/s/873993270388/scratchpad/bin/'+r+'.py').read().split('def seg_at')[0]; sys.argv=['x',spec,'x']; exec(compile(src,'c','exec')); C=[e/SPD for e in E[1:len(SEGS)]]
import cv2,numpy as np
v=cv2.VideoCapture(VID_); R=[]
W=sorted(int(round(c*30))+k for c in C for k in range(-8,4)); n=0; G={}
while n<=W[-1]:   # read once from the start, seeking in the finished video is slow
    if not v.grab(): break
    if n in W: ok,m=v.retrieve(); m=m[400:1520] if r!='half' else m; m=cv2.resize(m,(200,int(200*m.shape[0]/m.shape[1]))); cv2.putText(m,str(n),(3,15),0,.5,(0,255,255),1); G[n]=m
    n+=1
for w in W: R.append(G[w])
cv2.imwrite(OUT_,np.vstack([np.hstack(R[i:i+12]) for i in range(0,len(R),12)]))
