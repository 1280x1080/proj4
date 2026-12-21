import sys,json,re
from tl import timeline
for n in sys.argv[1:]:
    old=timeline(f'v3old/{n}.py'); cr=json.load(open(f'{n}_crops.json'))
    sp={};exec(open(f'specs/{n}.py').read(),sp)
    p=f'specs/{n}.py'; lines=open(p).read().split('\n'); si=-1; out=[]; new=[]
    for ln in lines:
        if ln.strip().startswith('dict(s0=r('):
            si+=1; g=sp['SEGS'][si]; cams=[]
            for ci,c in enumerate(cr[si]):
                t1=cr[si][ci+1]['t0'] if ci+1<len(cr[si]) else g['s1']
                mid=(c['t0']+t1)/2; cam=None
                for a,b,oc in old:
                    if a<=mid<b: cam=oc
                if cam is None: cam=[c['cx'],c['cy'],c['s']]; new.append((si,ci,round(c['t0'],2),round(t1,2),cam))
                cams.append(f"({c['t0']:.3f}, ({cam[0]}, {cam[1]}, {cam[2]}), 0)")
            ln=re.sub(r"cams=\[.*\]\)","cams=["+', '.join(cams)+"])",ln)
        out.append(ln)
    open(p,'w').write('\n'.join(out)); print(n,'NEW:',new)
