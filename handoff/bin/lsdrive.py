import re,html,subprocess,sys
def ls(fid):
    s=subprocess.run(['curl','-sL',f'https://drive.google.com/embeddedfolderview?id={fid}'],capture_output=True,text=True).stdout
    out=[]
    for m in re.finditer(r'<a href="([^"]+)".*?flip-entry-title">([^<]+)<',s,re.S):
        u=m.group(1); n=html.unescape(m.group(2))
        i=re.search(r'folders/([\w-]+)',u) or re.search(r'/d/([\w-]+)',u) or re.search(r'id=([\w-]+)',u)
        out.append(('D' if 'folders' in u else 'F', i.group(1) if i else u, n))
    return out
def walk(fid,d=0,maxd=3):
    for t,i,n in ls(fid):
        print('  '*d+t,i,n)
        if t=='D' and d<maxd: walk(i,d+1,maxd)
walk(sys.argv[1],0,int(sys.argv[2]) if len(sys.argv)>2 else 0)
