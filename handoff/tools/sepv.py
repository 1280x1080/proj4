# voice / rest with the UVR model of the clip editor skill (44.1 kHz stereo). sepv.py IN OUTPREFIX
import sys; sys.path.insert(0,'/home/user/proj4/.claude/skills/campaign-clip-editor/scripts'); import cce,numpy as np,soundfile as sf,subprocess
so=cce._sherpa(); M=so.OfflineSourceSeparation(so.OfflineSourceSeparationConfig(model=so.OfflineSourceSeparationModelConfig(uvr=so.OfflineSourceSeparationUvrModelConfig(model=cce.model('UVR_MDXNET_9482.onnx')),num_threads=2)))
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-vn','-ac','2','-ar','44100','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2)
v=np.array(M.process(sample_rate=44100,samples=np.ascontiguousarray(x.T)).stems[0].data,np.float32).T; n=min(len(v),len(x)); sf.write(sys.argv[2]+'_voc.wav',v[:n],44100); sf.write(sys.argv[2]+'_bg.wav',x[:n]-v[:n],44100)
db=lambda y:[round(20*np.log10(np.sqrt((y[i:i+22050]**2).mean())+1e-6)) for i in range(0,len(y)-22050,22050)]
print(sys.argv[1].split('/')[-2],'voice',db(v[:n])); print('rest ',db(x[:n]-v[:n]))
