import json,sys
W=json.load(open(sys.argv[1]))[0]['w']; a0,a1=float(sys.argv[2]),float(sys.argv[3]); out=''; last=-9
for a,b,t in W:
    if a0<=a<=a1:
        if a-last>0.6: out+='\n'
        out+=f'{t}@{a:.2f} '; last=b
print(out)
