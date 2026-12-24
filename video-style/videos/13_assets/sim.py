# speaker consistency: cosine similarity of every line to the character's mean voice, plus pitch per line
import json,glob,sys,os,numpy as np,subprocess,warnings;warnings.filterwarnings('ignore')
import torch;_l=torch.load
torch.load=lambda *a,**k:_l(*a,**{**k,'weights_only':False})   # model file ships inside the resemblyzer package (old torch format)
from resemblyzer import VoiceEncoder
E=VoiceEncoder('cpu',verbose=False)
def pcm(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
def emb(x):
    x=x*(.05/np.sqrt((x**2).mean()+1e-9))
    if len(x)<26000:x=np.tile(x,int(np.ceil(26000/len(x))))
    return E.embed_utterance(x)
def pitch(x):
    P=[]
    for i in range(0,len(x)-1024,320):
        w=x[i:i+1024];w=w-w.mean()
        if (w**2).mean()<3e-4:continue
        a=np.correlate(w,w,'full')[1023:];k=np.argmax(a[32:230])+32
        if a[k]>.5*a[0]:P.append(16000/k)
    return round(float(np.median(P))) if P else 0
def rep(name,xs):
    e=np.array([emb(x) for x in xs]);m=e.mean(0);m/=np.linalg.norm(m);s=e@m;p=[pitch(x) for x in xs]
    print(f'{name:24s} min {s.min():.2f} mean {s.mean():.2f} pitch',p)
if __name__=='__main__':
    os.chdir('/home/user/Eshal/work/13_kotak')
    print('CURRENT (separate takes)')
    rep('hakim now',[pcm(f'vo/{f}.mp3') for f in('2_hakim_imran','3_hakim_imran','5_hakim_imran','e2_1_hakim','e2_5_hakim')])
    rep('lina now',[pcm(f'vo/{f}.mp3') for f in('6_lina_shazrina','e2_2_lina','e2_3_lina','e2_4_lina')])
    rep('adam now',[pcm(f'vo/{f}.mp3') for f in('4k_athira','e2_6k_adam')])
    print('ONE TAKE')
    for j in sorted(glob.glob('vt/*.json')):
        x=pcm(j[:-4]+'mp3');rep(j[3:-5],[x[int(a*16000):int(b*16000)+1600] for a,b,_ in json.load(open(j))['cuts']])
