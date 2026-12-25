import json,subprocess,numpy as np,sys
SR=16000
for t in sys.argv[1:]:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'azlan_t{t}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
    print('take',t)
    for n,a,b,txt in json.load(open(f'azlan_t{t}.json')):
        s=x[int((a-.03)*SR):int((b+.1)*SR)];e=np.sqrt((s[:len(s)//160*160].reshape(-1,160)**2).mean(1));q=e<e.max()*.03;act=np.where(e>e.max()*.05)[0];g=[];k=None
        for i in range(act[0],act[-1]+1):
            if q[i] and k is None:k=i
            if not q[i] and k is not None:
                if i-k>=6:g.append((round((k-act[0])/100,2),(i-k)*10))
                k=None
        print(f'  {n} {(act[-1]-act[0])/100:.2f}s pauses(ms) {g} {txt}')
