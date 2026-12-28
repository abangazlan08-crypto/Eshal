"""Exactly N one-gram pieces on the cloth of g5s5b, in rows of ten. The pieces are copies of the clip's own
gold; the moving hand stays in front. usage: grid.py N OUT.mp4 [HOLD seconds on the first frame]"""
import subprocess,numpy as np,cv2,sys
N=int(sys.argv[1]);dst=sys.argv[2];hold=float(sys.argv[3]) if len(sys.argv)>3 else 1.4
c=cv2.VideoCapture('g5s5b.mp4');W,H,F=int(c.get(3)),int(c.get(4)),c.get(5);s=W/500;V=[]
while 1:
    ok,f=c.read()
    if not ok:break
    V.append(f)
P=V[0].copy();g=P.astype(np.float32)
Y,X=np.mgrid[:H,:W].astype(np.float32);zone=(Y>205*s)&(Y<485*s)&(X<430*s)&~((X>280*s)&(Y>500*s))
sat=g[...,2]-g[...,0];gold=((sat>45)&zone).astype(np.uint8)
gold=cv2.morphologyEx(gold,cv2.MORPH_CLOSE,np.ones((3,3)))
n,L,S,Ce=cv2.connectedComponentsWithStats(gold);ids=[i for i in range(1,n) if S[i,4]>150]
print('pieces in clip',len(ids))
near=cv2.dilate(np.isin(L,ids).astype(np.uint8),np.ones((int(13*s)|1,)*2))
clean=cv2.inpaint(P,near,5,cv2.INPAINT_TELEA);clean=np.where(near[...,None]>0,cv2.GaussianBlur(clean,(0,0),5),clean)
rng=np.random.default_rng(4);clean=np.clip(clean+rng.normal(0,1,(H,W,1))*near[...,None],0,255).astype(np.uint8)
sp=[];med=np.median([S[i,4] for i in ids])
for i in ids:
    x,y,w,h,a=S[i]
    if h>w*1.15 and a>250 and a<1.4*med:
        m=5;b=(slice(y-m,y+h+m),slice(x-m,x+w+m));al=cv2.dilate((L[b]==i).astype(np.uint8),np.ones((5,5))).astype(np.float32)
        sp.append((P[b].astype(np.float32),cv2.GaussianBlur(al,(0,0),.9)))
print('sprites',len(sp))
k=.74;new=clean.astype(np.float32);A=np.zeros((H,W),np.float32)
for j in range(N):
    r,q=divmod(j,10);x=(26+8*r+36*q)*s;y=(238+37.5*r-9*q)*s
    im,al=sp[rng.integers(len(sp))];h,w=al.shape;M=np.float32([[k,0,x-k*w/2],[0,k,y-k*h/2]])
    a=cv2.warpAffine(al,M,(W,H),flags=cv2.INTER_AREA);t=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    d=np.hypot(x/s-250,y/s-60)/500;t=t*np.clip(1.12-.35*d,.7,1.1)
    sh=cv2.warpAffine(al,np.float32([[k,0,x-k*w/2+2],[0,k,y-k*h/2+4]]),(W,H));new*=(1-.45*cv2.GaussianBlur(sh,(0,0),2)*(1-a))[...,None]
    new=new*(1-a[...,None])+t*a[...,None];A=np.maximum(A,a)
area=cv2.GaussianBlur(np.maximum(near.astype(np.float32),cv2.dilate(A,np.ones((9,9)))),(0,0),1.5)[...,None]
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(F),'-i','-','-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-shortest','-c:v','libx264','-crf','12','-pix_fmt','yuv420p','-c:a','aac',dst],stdin=subprocess.PIPE)
pf=P.astype(np.float32);cl=cv2.GaussianBlur(clean.astype(np.float32),(0,0),4).mean(2)
for i,f in enumerate(V):
    f=f.astype(np.float32);df=np.abs(f-pf).max(2);v=f.max(2)
    q3=cv2.GaussianBlur(f,(0,0),1);r,gg,bb=q3[...,2]+1,q3[...,1],q3[...,0]     # skin and gold differ in colour, not in brightness
    hand=((r>78)&(r<215)&(gg/r<.745)&(bb/r>.33)&((gg/r>.5))&(Y>330*s)&((near==0)|(df>14))).astype(np.uint8)
    hand=cv2.morphologyEx(hand,cv2.MORPH_OPEN,np.ones((5,5)))
    n,L,S,_=cv2.connectedComponentsWithStats(hand)
    keep=[q for q in range(1,n) if S[q,4]>2500 and S[q,1]+S[q,3]>480*s];hand=np.isin(L,keep).astype(np.uint8)
    e=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(27,27));hand=cv2.copyMakeBorder(hand,40,40,40,40,cv2.BORDER_REPLICATE)
    hand=cv2.morphologyEx(hand,cv2.MORPH_CLOSE,e)[40:-40,40:-40]
    cs,_=cv2.findContours(hand,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);hand=cv2.drawContours(np.zeros_like(hand),cs,-1,1,-1)
    hand=cv2.morphologyEx(hand,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)));hand=cv2.dilate(hand,np.ones((5,5)))
    hm=cv2.GaussianBlur(hand.astype(np.float32),(0,0),1)[...,None]
    dark=np.where(near>0,cl,f.mean(2));sh=np.clip(cv2.GaussianBlur(dark,(0,0),5)/(cl+1),.55,1)[...,None]
    o=f*(1-area)+new*sh*area;o=o*(1-hm)+f*hm
    b=np.clip(o,0,255).astype(np.uint8).tobytes()
    for _ in range(int(hold*F) if i==0 else 1):p.stdin.write(b)
p.stdin.close();p.wait()
