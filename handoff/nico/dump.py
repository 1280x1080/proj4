import json,sys
W=json.load(open(sys.argv[1])); a0,a1=float(sys.argv[2]),float(sys.argv[3])
out='';last=-9
for a,b,w in W:
    if a<a0 or a>a1: continue
    if a-last>0.7: out+='\n[%.1f] '%a
    out+=w+' '; last=b
print(out)
