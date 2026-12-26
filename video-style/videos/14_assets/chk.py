import glob,json,subprocess,numpy as np,concurrent.futures as cf
def pitch(p):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','16000','-af','lowpass=900','-f','f32le','-'],capture_output=True).stdout,np.float32);o=[]
    for i in range(0,len(x)-800,320):
        s=x[i:i+800]
        if np.sqrt((s**2).mean())<.02:continue
        s=s-s.mean();a=np.correlate(s,s,'full')[799:];k=np.argmax(a[45:266])+45
        if a[k]>.45*a[0]:o.append(16000/k)
    return round(float(np.median(o))),round(len(x)/16000,1)
def stt(p):
    r=subprocess.run(['curl','-sS','-m','90','https://api.elevenlabs.io/v1/speech-to-text','-F','model_id=scribe_v1','-F',f'file=@{p}'],capture_output=True,text=True).stdout
    try:d=json.loads(r);return d['language_code'],round(d['language_probability'],2),d['text'][:190]
    except Exception:return r[:150]
P=sorted(q for q in glob.glob('vt/*.mp3') if 'raw' not in q and 'farid' not in q)
with cf.ThreadPoolExecutor(4) as x:
    for p,a,b in zip(P,x.map(pitch,P),x.map(stt,P)):print(p[3:-4],a,b)
