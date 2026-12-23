# old timeline: [(t0,t1,cam)] in clip time from a saved spec
import sys,json
def timeline(p):
    sp={};exec(open(p).read(),sp); out=[]
    for g in sp['SEGS']:
        ks=g['cams']
        for i,(t,c,_) in enumerate(ks):
            t1=ks[i+1][0] if i+1<len(ks) else g['s1']
            out.append((t,t1,list(c)))
    return out
