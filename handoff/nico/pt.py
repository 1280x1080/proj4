import json,sys
W=json.load(open(sys.argv[1]))[0]['w']; out=''; last=-9; ls=-99
for a,b,t in W:
    if a-last>0.9 or a-ls>14: out+='\n[%d:%02d] '%(a//60,a%60); ls=a
    out+=t+' '; last=b
print(out)
