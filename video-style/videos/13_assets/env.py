import subprocess,numpy as np,sys
def env(f,win=.25):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-vn','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    n=int(16000*win);r=x[:len(x)//n*n].reshape(-1,n);return 20*np.log10(np.sqrt((r**2).mean(1))+1e-6)
if __name__=='__main__':
    for f in sys.argv[1:]:
        d=env(f,.5);print(f);[print(f'{i/2:5.0f}',*[f'{int(v):4d}' for v in d[i:i+20]]) for i in range(0,len(d),20)]
