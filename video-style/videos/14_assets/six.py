"""Six one-gram pieces (cut from g5s5b) on the cloth in the open tin of g6s1; they follow the shot's tiny movement."""
import subprocess,numpy as np,cv2
P=cv2.VideoCapture('g5s5b.mp4').read()[1];H,W=P.shape[:2];s=W/500;g=P.astype(np.float32)
gold=((g[...,2]-g[...,0]>45)).astype(np.uint8);gold[:int(205*s)]=0;gold[int(485*s):]=0;gold[:,int(430*s):]=0
n,L,S,C=cv2.connectedComponentsWithStats(cv2.morphologyEx(gold,cv2.MORPH_CLOSE,np.ones((3,3))));sp=[]
for i in range(1,n):
    x,y,w,h,a=S[i]
    if 300<a<2200 and w>h*1.1:
        b=(slice(y-5,y+h+5),slice(x-5,x+w+5));z=((L[b]==i)&(g[b][...,2]>135)&(g[b][...,2]-g[b][...,0]>85)).astype(np.uint8);z=cv2.morphologyEx(z,cv2.MORPH_CLOSE,np.ones((7,7)));z=cv2.morphologyEx(z,cv2.MORPH_OPEN,np.ones((9,9)));cs,_=cv2.findContours(z,0,1);al=cv2.dilate(cv2.drawContours(z*0,[cv2.convexHull(max(cs,key=cv2.contourArea))],-1,1,-1),np.ones((3,3))).astype(np.float32);sp.append((g[b],cv2.GaussianBlur(al,(0,0),.7)))
ar=[q[1].sum() for q in sp];sp=[q for q,a in zip(sp,ar) if a>.8*max(ar)];print('sprites',len(sp))
c=cv2.VideoCapture('g6s1.mp4');F=c.get(5);V=[]
while len(V)<112:V.append(c.read()[1])
t=W/341;lay=np.zeros((H,W,3),np.float32);A=np.zeros((H,W),np.float32);SH=A.copy()
pos=[(128,337),(166,331),(204,325),(134,358),(174,352),(214,346)]
for j,(x,y) in enumerate(pos):
    im,al=sp[j%len(sp)];h,w=al.shape;k=44/w;M=np.float32([[k,0,x*t-k*w/2],[0,k*.9,y*t-k*.9*h/2]])
    a=cv2.warpAffine(al,M,(W,H),flags=cv2.INTER_AREA);q=cv2.warpAffine(im,M,(W,H),borderMode=cv2.BORDER_REPLICATE);lay=lay*(1-a[...,None])+q*a[...,None];A=np.maximum(A,a)
    M[:,2]+=(2,4);SH=np.maximum(SH,cv2.warpAffine(al,M,(W,H)))
SH=cv2.GaussianBlur(SH,(0,0),2)*.5
g0=cv2.cvtColor(V[0],cv2.COLOR_BGR2GRAY);m=np.zeros_like(g0);m[int(285*t):int(480*t),int(40*t):int(280*t)]=255
p0=cv2.goodFeaturesToTrack(g0,200,.01,8,mask=m);T=[]
for f in V:
    p1,st,_=cv2.calcOpticalFlowPyrLK(g0,cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),p0,None);T.append(cv2.estimateAffinePartial2D(p0[st==1],p1[st==1])[0])
T=np.array(T);K=np.ones(9)/9;T=np.stack([np.convolve(np.pad(T[:,i,j],4,'edge'),K,'valid') for i in range(2) for j in range(3)],1).reshape(-1,2,3);print(T[0].round(3).tolist(),T[-1].round(3).tolist())
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(F),'-i','-','-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-shortest','-c:v','libx264','-crf','12','-pix_fmt','yuv420p','-c:a','aac','g6six.mp4'],stdin=subprocess.PIPE)
for f,M in zip(V,T):
    w=lambda z:cv2.warpAffine(z,M,(W,H));a=w(A)[...,None];o=f*(1-w(SH)[...,None]*(1-a));o=o*(1-a)+w(lay)*a;p.stdin.write(np.clip(o,0,255).astype(np.uint8).tobytes())
p.stdin.close();p.wait()
