import json,glob,numpy as np
tot=[];inword=0;atgap=0;shot=[];allc=0;flashes=[];sil=[]
out=open('cutstudy.txt','w')
for f in sorted(glob.glob('an/b*.json')):
    if f.endswith('.win.json'): continue
    d=json.load(open(f)); k=f.split('/')[-1][:-5]; W=d['words']; cuts=[c for c in d['cuts'] if c>0.3]
    m=np.array(d['means']); fps=d['fps']
    br=m.mean(1); g=m[:,1]-m[:,2]; r=m[:,2]-m[:,1]
    # flash frames: very bright (white) or strong green tint or strong red tint
    fl=[]
    for i in range(len(m)):
        b,gg,rr=m[i]
        t='W' if br[i]>200 else ('G' if gg-b>60 and gg>150 and rr>120 else ('R' if rr-gg>70 and rr>150 else None))
        if t and (not fl or i/fps-fl[-1][1]>0.15): fl.append([t,round(i/fps,2)])
    flashes.append((k,fl))
    lines=[]
    for c in cuts:
        allc+=1
        prev=[w for w in W if w[1]<=c+0.02]; nxt=[w for w in W if w[0]>=c-0.02]
        inside=[w for w in W if w[0]<c-0.04 and w[1]>c+0.04]
        if inside: inword+=1
        pw=prev[-1] if prev else None; nw=nxt[0] if nxt else None
        gap=(nw[0]-pw[1]) if pw and nw else None
        lines.append(f"  cut {c:6.2f}  prev='{pw[2] if pw else ''}'({pw[1] if pw else ''})  next='{nw[2] if nw else ''}'({nw[0] if nw else ''})  {'INSIDE '+inside[0][2] if inside else ''}")
    sc=np.diff([0]+cuts+[d['dur']]); shot+=list(sc)
    # silences >0.6s between words
    for a,b in zip(W,W[1:]):
        if b[0]-a[1]>0.6: sil.append(round(b[0]-a[1],2))
    out.write(f"{k} dur {d['dur']} cuts {len(cuts)} words {len(W)} wps {len(W)/d['dur']:.2f}\n  text: {' '.join(w[2] for w in W)}\n"+'\n'.join(lines)+f"\n  flashes: {fl}\n")
out.write(f"\nTOTAL cuts {allc}, cuts inside a word {inword}\nshot length mean {np.mean(shot):.2f} median {np.median(shot):.2f} p10 {np.percentile(shot,10):.2f} p90 {np.percentile(shot,90):.2f}\nsilences>0.6s count {len(sil)} values {sorted(sil)}\n")
fc={'W':0,'G':0,'R':0}
for k,fl in flashes:
    for t,_ in fl: fc[t]+=1
out.write(f"flash counts {fc} per video {sum(fc.values())/len(flashes):.1f}\n")
