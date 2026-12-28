"""Cut the chosen whole-series takes into WHOLE lines (never inside a line): vo/s_<who>_<line>.mp3"""
import json,subprocess,numpy as np
SR=44100
for who,t in(('osman',12),('osman',23),('osman',31),('osman',5),('zainab',9),('farid',3),('azlan',2),('eza',1)):
    f=f'vs/{who}_t{t}';x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f+'.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
    G={}
    for n,a,b,txt in json.load(open(f+'.json')):G.setdefault(n[:-1],[]).append((a,b,txt))
    K=list(G)
    for i,k in enumerate(K):
        if who=='osman' and {'osman_3c':12,'osman_4c':23,'osman_6a':31}.get(k,5)!=t:continue   # 3c and 4c: lines changed by the user, from whole takes 12 and 23; all others stay take 5
        a,b=G[k][0][0],G[k][-1][1];lo=G[K[i-1]][-1][1] if i else a-.05;hi=G[K[i+1]][0][0] if i+1<len(K) else b+.4
        s=x[int(max(lo,a-.05)*SR):int(min(hi,b+.35)*SR)];e=np.sqrt(np.convolve(s**2,np.ones(882)/882,'same'));act=np.where(e>max(.004,e.max()*.02))[0];o=max(0,act[0]-900)
        s=s[o:act[-1]+2200].copy();s[:300]*=np.linspace(0,1,300);s[-900:]*=np.linspace(1,0,900)
        subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-b:a','192k',f'vo/s_{k}.mp3'],input=s.tobytes());print(k,round(len(s)/SR,2),''.join(p[2]+' ' for p in G[k]))
