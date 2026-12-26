# g1s2 last shot: same print as scene 1 behind the drawn hand; the hand is lowered so it presses only the paper corner
import cv2,numpy as np,subprocess
def rd(f,a,b):
    c=cv2.VideoCapture(f);c.set(1,a);o=[]
    for _ in range(b-a):
        ok,x=c.read()
        if not ok:break
        o.append(x)
    return o
F=rd('g1s2.mp4',255,361);clean=F[0].astype(np.float32);print(len(F),'static drift',[round(float(np.abs(f[:500].astype(float)-clean[:500]).mean()),2) for f in F[::25]])
bg=rd('g1s1b.mp4',220,221)[0].astype(np.float32);H,W=bg.shape[:2];DX,DY=66,262
T=np.float32([[1,0,DX],[0,1,DY]]);out=[];K=np.ones((9,9),np.uint8)
for i,f in enumerate(F):
    f=f.astype(np.float32);d=np.abs(f-clean).max(2);lab=cv2.cvtColor(f.astype(np.uint8),cv2.COLOR_BGR2LAB).astype(int)
    L_,A_,B_=lab[...,0],lab[...,1]-128,lab[...,2]-128
    m=((A_>9)&(B_>12)&(L_>70)&((B_<1.95*A_+3)|(d>45))&(d>5)).astype(np.uint8);m[:620]=0;m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    n,l,s,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)));M=np.zeros_like(m)
    if n>1 and s[1:,4].max()>1500:
        M=(l==1+s[1:,4].argmax()).astype(np.uint8);M=cv2.morphologyEx(M,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(13,13)))
        dk=cv2.dilate(M,np.ones((5,5),np.uint8))&(L_<75).astype(np.uint8);M=M|dk                                  # ink outline around the skin
        c,hh=cv2.findContours(M,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
        for q,z_ in zip(c,hh[0]):
            if z_[3]>=0 and cv2.contourArea(q)<700:cv2.drawContours(M,[q],-1,1,-1)
        M=cv2.morphologyEx(M,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(5,5)))
    a=cv2.GaussianBlur(M.astype(np.float32),(0,0),1.1)
    A=cv2.warpAffine(a,T,(W,H))[...,None];h=cv2.warpAffine(f,T,(W,H))
    sh=cv2.GaussianBlur(cv2.warpAffine(a,T+np.float32([[0,0,16],[0,0,14]]),(W,H)),(0,0),12)[...,None]
    z=1+.05*i/len(F);b=bg*(1-.45*sh)*np.array([.86,.88,.90]);o=b*(1-A)+h*A
    o=cv2.warpAffine(o,np.float32([[z,0,384*(1-z)],[0,z,820*(1-z)]]),(W,H),flags=cv2.INTER_CUBIC);out.append(np.clip(o,0,255).astype(np.uint8))
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-ss','10.625','-i','g1s2.mp4','-map','0:v','-map','1:a','-shortest','-c:v','libx264','-crf','12','-pix_fmt','yuv420p','-c:a','aac','g1hand.mp4'],stdin=subprocess.PIPE)
for f in out:p.stdin.write(f.tobytes())
p.stdin.close();p.wait();cv2.imwrite('hchk.jpg',np.hstack([out[i][860:,250:] for i in(14,20,30,60)]))
