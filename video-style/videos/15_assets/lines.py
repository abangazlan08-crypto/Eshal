"""Cut the chosen whole-series takes into WHOLE lines (never inside a line): vo/s_<who>_<line>.mp3. Run in work/15_iman.
Azlan and Eza are slowed evenly over the whole take (pitch kept) to the calm pace of Series 14."""
import json,subprocess,numpy as np
SR=44100
for who,t,sp in(('haziq',1,1),('nadia',1,1),('iman',1,1),('kecil',1,1),('azlan',4,.9),('eza',2,.93)):
    f=f'vs/{who}_t{t}';x=np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-i',f+'.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
    G={}
    for n,a,b,txt in json.load(open(f+'.json')):G.setdefault(n[:-1],[]).append((a,b,txt))
    K=list(G)
    for i,k in enumerate(K):
        a,b=G[k][0][0],G[k][-1][1];lo=G[K[i-1]][-1][1] if i else a-.05;hi=G[K[i+1]][0][0] if i+1<len(K) else b+.4
        s=x[int(max(lo,a-.05)*SR):int(min(hi,b+.35)*SR)];e=np.sqrt(np.convolve(s**2,np.ones(882)/882,'same'));act=np.where(e>max(.004,e.max()*.02))[0];o=max(0,act[0]-900)
        s=s[o:act[-1]+2200].copy();s[:300]*=np.linspace(0,1,300);s[-900:]*=np.linspace(1,0,900)
        af=['-af',f'rubberband=tempo={sp}:pitchq=quality'] if sp!=1 else []
        subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-',*af,'-c:a','libmp3lame','-b:a','192k',f'vo/s_{k}.mp3'],input=s.tobytes());print(k,round(len(s)/SR/sp,2),''.join(p[2]+' ' for p in G[k]))
