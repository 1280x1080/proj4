"""word_end.py FILE a-b ...: loudness low (<900 Hz) / high (>4500 Hz) every 20 ms. Finds the real end of a word when the next word starts without a gap: M, N, vowels = low stays loud; S, T, K = high jumps up; P, T closure = both drop"""
import subprocess,numpy as np,sys
def L(f,a,b,af):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',f,'-vn','-af',af,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    return [20*np.log10(np.sqrt((x[i:i+960]**2).mean())+1e-6) for i in range(0,len(x)-960,960)]
for r in sys.argv[2:]:
    a,b=map(float,r.split('-')); l=L(sys.argv[1],a,b,'lowpass=900'); h=L(sys.argv[1],a,b,'highpass=4500'); print(r,' '.join('%.2f:%d/%d'%(a+i*.02,l[i],h[i]) for i in range(min(len(l),len(h)))))
