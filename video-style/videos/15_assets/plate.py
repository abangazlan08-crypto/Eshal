"""plate.py SRC DST TEND : wipe the number plate and helmet label of the rider who drives away from the camera (tracks the red tail light)."""
import sys,cv2,numpy as np,subprocess
s,d,T=sys.argv[1],sys.argv[2],float(sys.argv[3]);c=cv2.VideoCapture(s+'.mp4');fps=c.get(5);F=[]
while 1:
    ok,f=c.read()
    if not ok:break
    F.append(f)
n=int(T*fps);H,W=F[0].shape[:2];m=[];p=None
for f in F[:n]:                                                     # plate = bright grey blob nearest the previous one
    h=cv2.cvtColor(f,cv2.COLOR_BGR2HSV);w=((h[...,2]>135)&(h[...,1]<60)).astype(np.uint8);w[:int(.5*H)]=0;w[:,:int(.4*W)]=0;w[:,int(.58*W):]=0
    r=((h[...,2]>150)&(h[...,1]>170)&((h[...,0]<8)|(h[...,0]>172))).astype(np.uint8);r[:int(.45*H)]=0;r[int(.86*H):]=0;r[:,:int(.4*W)]=0;r[:,int(.6*W):]=0
    k,l,st,ce=cv2.connectedComponentsWithStats(cv2.dilate(r,np.ones((3,3),np.uint8)))
    if k<2:m.append((np.nan,)*3);continue
    i=1+st[1:,4].argmax();m.append((ce[i][0],ce[i][1],st[i][2]))
m=np.array(m);t=np.arange(n);P=[]
for j in range(3):
    g=~np.isnan(m[:,j]);v=np.interp(t,t[g],m[g,j]);v=np.array([np.median(v[max(0,i-4):i+5]) for i in t]);P.append(cv2.GaussianBlur(v.reshape(-1,1).astype(np.float32),(1,0+13),2.5,borderType=cv2.BORDER_REPLICATE)[:,0])
if '-v' in sys.argv:print([tuple(int(P[j][i]) for j in range(3)) for i in range(0,n,8)])
o=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {fps} -i pipe:0 -i {s}.mp4 -map 0:v -map 1:a -c:v libx264 -crf 12 -preset fast -pix_fmt yuv420p -c:a copy {d}.mp4'.split(),stdin=subprocess.PIPE)
for i,f in enumerate(F):
    if i<n:
        x,y,w=P[0][i],P[1][i],P[2][i];z=w/90.                       # 90 px wide lamp = scale 1
        for cx,cy,a,b in ((x-2*z,y+119*z,82*z,43*z),(x+7*z,y-612*z,30*z,17*z)):
            x0,x1,y0,y1=int(cx-a),int(cx+a)+1,int(cy-b),int(cy+b)+1
            R=f[max(0,y0):y1,x0:x1]
            if R.size==0:continue
            q=cv2.GaussianBlur(R,(0,0),max(1.2,b*.75)).astype(np.float32);M=np.zeros(R.shape[:2],np.float32);e=max(1,int(b*.14));M[e:-e,e:-e]=1;M=cv2.GaussianBlur(M,(0,0),max(.6,b*.1))[...,None]
            R[:]=(R*(1-M)+q*M).astype(np.uint8)
    o.stdin.write(f.tobytes())
o.stdin.close();o.wait()
