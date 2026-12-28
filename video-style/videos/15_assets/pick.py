"""Compare whole takes: pitch spread between lines, longest pause inside a phrase, speech rate. Run in vs/."""
import json,sys,glob,numpy as np,librosa,concurrent.futures as cf
def go(f):
    y,s=librosa.load(f[:-5]+'.mp3',sr=16000);P=[];G=[];R=[]
    for n,a,b,t in json.load(open(f)):
        z=y[int(max(0,a-.03)*s):int((b+.08)*s)]
        if len(z)<3000:continue
        q,v,_=librosa.pyin(z,fmin=70,fmax=450,sr=s,hop_length=320);m=np.nanmedian(q) if v.any() else np.nan;P.append((m,n))
        e=librosa.effects.split(z,top_db=32,frame_length=512,hop_length=128);gap=max([(b2[0]-a2[1])/s for a2,b2 in zip(e,e[1:])],default=0)
        if gap>.22:G.append((n.split('_')[1],round(gap,2)))
        R.append(len(t)/(b-a))
    p=np.array([x for x,_ in P]);md=np.nanmedian(p);st=12*np.log2(p/md)
    return f[:-5],round(md),'sebaran st',round(float(np.nanstd(st)),2),'jauh',[(n.split('_')[1],round(float(x),1)) for x,(_,n) in zip(st,P) if abs(x)>3],'jeda',G,'laju',round(float(np.mean(R)),1)
if __name__=='__main__':
    with cf.ProcessPoolExecutor(4) as x:
        for r in x.map(go,sorted(glob.glob('*_t?.json'))):print(*r)
