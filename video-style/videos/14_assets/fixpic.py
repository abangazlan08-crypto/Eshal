# g1s1: swap the invented Kaaba print for our accurate drawing, tracked and relit frame by frame
import cv2,numpy as np,subprocess
c=cv2.VideoCapture('g1s1.mp4');fps=c.get(5);F=[]
while 1:
    ok,f=c.read()
    if not ok:break
    F.append(f)
print(len(F),fps)
cut=[i for i in range(1,len(F)) if cv2.absdiff(cv2.resize(F[i],(96,168)),cv2.resize(F[i-1],(96,168))).mean()>22];print('cuts',cut)
a,b=[x for x in cut if 100<x<240][0],[x for x in cut if 100<x<240][-1]
ref=F[b-1];H,W=ref.shape[:2];orb=cv2.SIFT_create(3000);bf=cv2.BFMatcher();g=lambda x:cv2.createCLAHE(4,(8,8)).apply(cv2.cvtColor(x,6))
kr,dr=orb.detectAndCompute(g(ref),None)
M=[]
for i in range(a,b):
    k,d=orb.detectAndCompute(g(F[i]),None);m=[p for p,q in bf.knnMatch(dr,d,k=2) if p.distance<.7*q.distance]
    A,inl=cv2.estimateAffinePartial2D(np.float32([kr[p.queryIdx].pt for p in m]),np.float32([k[p.trainIdx].pt for p in m]),ransacReprojThreshold=2);M.append(A)
    if i%25==0:print(i,len(m),int(inl.sum()),round(float(np.hypot(A[0,0],A[1,0])),3))
M=np.array(M);t=np.arange(len(M));S=np.stack([np.polyval(np.polyfit(t,M[:,r,q],5),t) for r in(0,1) for q in(0,1,2)],1).reshape(-1,2,3);print('max track residual px',abs(S-M)[:,:,2].max())
x0,y0,x1,y1=104,317,654,989
art=cv2.resize(cv2.imread('kaabah_clean.png'),(x1-x0,y1-y0),interpolation=cv2.INTER_AREA).astype(np.float32);gy=art.mean(2,keepdims=True)
art=((art*.68+gy*.32)*np.array([.80,.92,1.0]))*.76+np.array([22,32,40]);r=np.random.default_rng(1);h,w=art.shape[:2]
art*=1+cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),30)[...,None]*2.2
cr=np.zeros((h,w),np.float32)
for p in([(0,.5),(.33,.492),(.68,.507),(1,.497)],[(.497,0),(.505,.36),(.493,.72),(.502,1)]):cv2.polylines(cr,[np.int32([(u*w,v*h) for u,v in p])],False,1,2,cv2.LINE_AA)
art+=cr[...,None]*55-cv2.GaussianBlur(np.roll(cr,3,0),(0,0),3)[...,None]*60
L=np.zeros((H,W,3),np.float32);L[y0:y1,x0:x1]=art;al=np.zeros((H,W),np.float32);al[y0:y1,x0:x1]=1;al[y0:324,284:462]=0;al=cv2.GaussianBlur(al,(0,0),1.3)
# relight from the paper/wall ring around the print and the print itself, both blurred
bl=lambda x:cv2.GaussianBlur(x.astype(np.float32),(0,0),14)
rb=bl(ref)+4
out=list(F)
for n,i in enumerate(range(a,b)):
    cur=cv2.warpAffine(F[i],S[n],(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    ratio=np.clip((bl(cur)+4)/rb,0,1.3);lay=cv2.warpAffine(L*ratio,S[n],(W,H));m=cv2.warpAffine(al,S[n],(W,H))[...,None]
    out[i]=np.clip(F[i]*(1-m)+lay*1.0*np.where(m>.02,1,0)*m,0,255).astype(np.uint8)
np.save('/tmp/claude-0/s/857860150451/scratchpad/cutab.npy',[a,b])
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-i','g1s1.mp4','-map','0:v','-map','1:a','-c:v','libx264','-crf','12','-pix_fmt','yuv420p','-c:a','copy','g1s1b.mp4'],stdin=subprocess.PIPE)
for f in out:p.stdin.write(f.tobytes())
p.stdin.close();p.wait()
cv2.imwrite('fchk.jpg',cv2.resize(np.hstack([out[a],out[a+18],out[(a+b)//2],out[b-1]]),None,fx=.6,fy=.6))
cv2.imwrite('wide.jpg',np.hstack([cv2.resize(F[i][380:800,400:768],None,fx=2,fy=2) for i in(20,70,a-3)]))
