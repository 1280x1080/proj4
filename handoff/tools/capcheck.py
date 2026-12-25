# caption timing: is every caption word on the voice? capcheck.py kind spec voice.wav   (output seconds; offsets over 0.25 s are printed)
import sys,json,os,difflib,re,subprocess,numpy as np
r,spec,wav=sys.argv[1:4]; NAME=os.path.basename(spec); norm=lambda w: re.sub(r'[^a-z0-9]','',w.lower())
S='/tmp/claude-0/s/873993270388/scratchpad'; L=[]
if r=='half':
    j=json.load(open(spec+'/spec.json')); W=json.load(open(spec+'/words.json')); c=0
    for q in j['segments']:
        a,b=q[:2]; v=(q+[None])[2] or b; L+=[((c+w[0]-a)/1.05,w[2]) for w in W if a-.02<=w[0]<v-.02]; c+=b-a
else:
    src=open(S+'/bin/'+r+'.py').read().split('def seg_at')[0]; sys.argv=['x',spec,'x']; exec(compile(src,'c','exec'))
    L=[]; r0=None
    for i,s in enumerate(SEGS): L+=[((E[i]+w[0]-s['s0'])/SPD,w[2]) for w in WORDS if s['s0']-.02<=w[0]<(s.get('vend') or s['s1'])-.02]
os.environ.update(HF_HUB_OFFLINE='1',HF_HOME=S+'/fw',HF_HUB_CACHE=S+'/fw')
from faster_whisper import WhisperModel
x=np.frombuffer(subprocess.run(['ffmpeg','-v','quiet','-i',wav,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
H=[(w.start,w.word) for s in WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=3).transcribe(x,language='en',word_timestamps=True,condition_on_previous_text=False)[0] for w in s.words]
a=[norm(w) for _,w in L]; b=[norm(w) for _,w in H]; n=0
for m in difflib.SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks():
    for k in range(m.size):
        d=L[m.a+k][0]-H[m.b+k][0]; n+=1
        if abs(d)>.25: print('  %.2f "%s": caption %+.2f s against the voice'%(L[m.a+k][0],L[m.a+k][1],d))
print(NAME,len(L),'captions,',n,'compared'); print('  heard:',' '.join(w.strip() for _,w in H))
