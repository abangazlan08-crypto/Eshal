"""compare the new line and its neighbours with approved take 5: pitch, timbre, level, pace"""
import json,subprocess,numpy as np
SR=16000
def load(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
def f0(x):
    o=[]
    for i in range(0,len(x)-800,160):
        s=x[i:i+800]*np.hanning(800)
        if np.sqrt((s**2).mean())<.012:continue
        a=np.correlate(s,s,'full')[799:];lo,hi=SR//260,SR//60;k=lo+a[lo:hi].argmax()
        if a[k]>.5*a[0]:o.append(SR/k)
    return np.array(o)
def spec(x):
    n=len(x)//1024;p=(np.abs(np.fft.rfft(x[:n*1024].reshape(n,1024)*np.hanning(1024)))**2).mean(0);fr=np.fft.rfftfreq(1024,1/SR);b=np.geomspace(100,7500,19)
    v=np.array([10*np.log10(p[(fr>=b[i])&(fr<b[i+1])].mean()+1e-12) if ((fr>=b[i])&(fr<b[i+1])).any() else np.nan for i in range(18)]);return v-np.nanmean(v)
R=None
for t in (5,21,22,23,24):
    f=f'osman_t{t}'
    try:J=json.load(open(f+'.json'))
    except Exception:continue
    x=load(f+'.mp3');g=lambda k:x[int(min(a for n,a,b,_ in J if n[:-1]==k)*SR):int(max(b for n,a,b,_ in J if n[:-1]==k)*SR)]
    L=[f'osman_{k}' for k in ('4a','5a','5c')];nb=np.concatenate([g(k) for k in L]);c=g('osman_4c')
    if R is None:R=spec(np.concatenate([nb,c]))
    p=f0(c);q=f0(nb);rms=lambda y:20*np.log10(np.sqrt((y[np.abs(y)>.01]**2).mean()))
    print(t,'4c',round(len(c)/SR,2),'s pitch',np.round(np.percentile(p,[10,50,90])),'neighbours',np.round(np.percentile(q,[10,50,90])),'timbre diff',round(float(np.nanmean(np.abs(spec(c)-R))),2),'level',round(rms(c),1),'nb',round(rms(nb),1),[(n[-2:],round(a,2),round(b,2)) for n,a,b,_ in J if '4c' in n])
