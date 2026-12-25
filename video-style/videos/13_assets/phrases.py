"""Cut the chosen whole-series takes into phrases (vo/s_*.mp3->wav), trimmed of silence. Adam: pitch x1.15, tempo 0.9 (the 'Adam 2' the user chose)."""
import json,subprocess,numpy as np
SR=44100
import sys
for who,t in [w for w in(('hakim',1),('lina',1),('adam',1),('danial',1),('aisyah',1),('mudah',1),('makg',1),('maks',1),('maka',1),('azlan',2),('eza',2)) if len(sys.argv)<2 or w[0] in sys.argv[1:]]:
    f=f'vs/{who}_t{t}'
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f+'.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
    P=json.load(open(f+'.json'))
    for i,(n,a,b,txt) in enumerate(P):
        lo=P[i-1][2] if i else a-.05;hi=P[i+1][1] if i+1<len(P) else b+.4
        s=x[int(max(lo,a-.04)*SR):int(min(hi,b+(.35 if who in('azlan','eza') else .12))*SR)];e=np.sqrt(np.convolve(s**2,np.ones(882)/882,'same'));act=np.where(e>max(.012,e.max()*.05))[0]
        if who in('azlan','eza'):act=np.append(act,max(act[-1],np.where(e>max(.004,e.max()*.02))[0][-1]))      # keep soft endings such as the s in 'emas'
        s=s[max(0,act[0]-900):act[-1]+2200].copy();k=300;s[:k]*=np.linspace(0,1,k);s[-900:]*=np.linspace(1,0,900)
        af=['-af','asetrate=44100*1.15,aresample=44100,atempo=0.9'] if who=='adam' else ['-af','asetrate=44100*1.09,aresample=44100,atempo=0.95'] if who=='mudah' else []
        subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-',*af,'-c:a','libmp3lame','-b:a','192k',f'vo/s_{n}.mp3'],input=s.astype(np.float32).tobytes())
        d=len(s)/SR/(1.15*.9 if who=='adam' else 1.09*.95 if who=='mudah' else 1)
        print(n,round(d,2),txt)
