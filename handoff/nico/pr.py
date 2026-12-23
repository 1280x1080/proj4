import json,sys
W=json.load(open(sys.argv[1]))['words']; O=float(sys.argv[2]); a,b=float(sys.argv[3]),float(sys.argv[4])
out='';last=-9
for s,e,w in W:
    s+=O;e+=O
    if s<a or s>b: continue
    if s-last>0.6 or len(out.split('\n')[-1])>110: out+='\n[%.2f] '%s
    out+=w+'(%.2f) '%e if w[-1] in '.?!,' else w+' '
    last=e
print(out)
