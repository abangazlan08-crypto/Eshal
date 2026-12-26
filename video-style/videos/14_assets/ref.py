import sys,json;sys.path.insert(0,'/home/user/Eshal/work/13_kotak')
from sim import *
for w,a in(('osman','osman_5'),('zainab','zainab_7')):
    x=pcm(f'vt/{a}.mp3');r=emb(x);n=len(x)//3;print(w,'approved pitch thirds',[pitch(x[i*n:(i+1)*n]) for i in range(3)])
    for t in range(1,7):
        y=pcm(f'vs/{w}_t{t}.mp3');P=json.load(open(f'vs/{w}_t{t}.json'));g={}
        for k,b,c,_ in P:g.setdefault(k[:-1],[]).append((b,c))
        s=[float(emb(y[int(v[0][0]*16000):int(v[-1][1]*16000)+1600])@r) for v in g.values()];print(' t',t,'mean %.3f min %.2f'%(np.mean(s),min(s)),'worst',list(g)[int(np.argmin(s))])
