import subprocess,numpy as np,sys
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar','16000','-af','highpass=200,lowpass=3500','-f','f32le','-'],capture_output=True).stdout,np.float32)
r=20*np.log10(np.sqrt((x[:len(x)//800*800].reshape(-1,800)**2).mean(1))+1e-6);on=r>-34;s=None
for i,v in enumerate(list(on)+[0]*5):
    if v and s is None:s=i
    if s is not None and not any((list(on)+[0]*9)[i:i+4]):print(f'{s*.05:.2f}-{i*.05:.2f}',end='  ');s=None
print()
