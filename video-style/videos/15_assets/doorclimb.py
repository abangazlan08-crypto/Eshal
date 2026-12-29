"""doorclimb.py OUT SECONDS FROM TO : the same door stile as doormark.py, camera climbing from mark FROM to mark TO (0-based). Marks after FROM are drawn as the camera reaches them.
One mark per birthday; height 8 px (500-px frame) per cm. Months missed are already taken out of the grams."""
import sys,cv2,numpy as np,subprocess
from PIL import Image,ImageDraw,ImageFont
out,D,A0,A1=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);W,H,N=1080,1920,round(float(sys.argv[2])*24)
CM=[60.5,75,86,95,102,109,115,121,126,132,138,144,150,155,160,165]          # 13, 14, then 18 years (she hardly grew in between, so no marks)
G=[1,12,24,36,48,60,72,84,86,98,110,122,134,144,155,200]                 # agrees with the 16 dashes in the notebook (book.py)
c=cv2.VideoCapture('i1s9.mp4');c.set(1,84);f=c.read()[1];s=f.shape[1]/500;Y=lambda v:int(v*s)
sh=float(__import__('os').environ.get('SH','.07'));f=cv2.warpAffine(f,np.float32([[1,0,0],[0+sh,1,-sh*Y(420)]]),(f.shape[1],f.shape[0]),borderMode=cv2.BORDER_REPLICATE)   # rails made level so the mirrored half meets them
w_=Y(46);f[0:Y(70),Y(322):Y(322)+w_]=f[0:Y(70),Y(322)-w_:Y(322)][:,::-1]          # handle shadow on the rail
x0,x1=Y(368),Y(470);f[0:Y(92),x0:x1]=f[Y(98):Y(190),x0:x1][:Y(92)]                       # handle and keyhole removed (a mark sits there)
up=f[Y(97):Y(800)][::-1];T=np.vstack([up,f]);base=len(up)                                             # upper half of the door = the lower one mirrored
z=W/(300*s);T=cv2.resize(T[:,Y(196):Y(196)+int(300*s)],None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC).astype(np.float32);k=s*z
yy=lambda cm:(base/s+840-cm*8)*k
T=T[:,:W];T*=np.array([1.16,1.30,1.40],np.float32)                                                      # evening warmth
rng=np.random.RandomState(3);F=ImageFont.truetype('../14_gram/fonts/PatrickHand.ttf',74)
g=cv2.GaussianBlur(rng.rand(H,W).astype(np.float32),(0,0),1.1);g=np.clip((g-g.mean())/g.std()*.16+.86,.45,1);ink=np.array([62,58,60.],np.float32)
def ease(x):x=min(1,max(0,x));return x*x*(3-2*x)
M=[]
for i in range(A1+1):
    r=np.random.RandomState(i+3);xs=np.linspace(650,862,60);ys=np.cumsum(r.randn(60))*.35-np.linspace(0,4+i%3,60)
    L=Image.new('L',(W,160),0);ImageDraw.Draw(L).text((750,58),f'{G[i]} gram',font=F if G[i]<100 else F.font_variant(size=64),fill=255,anchor='mm');M.append((xs,ys,np.array(L,np.float32)/255))
P=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 24 -i pipe:0 -f lavfi -i anullsrc=r=48000:cl=stereo -shortest -c:v libx264 -crf 12 -preset fast -pix_fmt yuv420p -c:a aac {out}.mp4'.split(),stdin=subprocess.PIPE)
a,b=yy(CM[A0]),yy(CM[A1]);hit={}
for n in range(N):
    t=n/24;cy=a+(b-a)*ease((t-.7)/(D-2.6));top=cy-905;im=cv2.getRectSubPix(T,(W,H),(W/2-.5,top+H/2-.5))
    m=np.zeros((H,W),np.float32)
    for i in range(A1+1):
        y=yy(CM[i])-top
        if i<=A0:q=9.
        else:
            if i not in hit and y>820:hit[i]=t
            q=(t-hit[i]) if i in hit else -1
        if q<0 or not -200<y<H+200:continue
        xs,ys,L=M[i];e=int(ease(q/.35)*59)
        if e>1:cv2.polylines(m,[np.stack([xs[:e+1],ys[:e+1]+y],1).astype(np.int32)],False,1.,8,cv2.LINE_AA)
        e=615+275*ease((q-.3)/.5) if q>.3 else 0;S=L*np.clip((e-np.arange(W))/12,0,1);y0=int(y)+4
        u0,u1=max(0,y0),min(H,y0+160)
        if u1>u0:m[u0:u1]=np.maximum(m[u0:u1],S[u0-y0:u1-y0])
    m=(cv2.GaussianBlur(m,(0,0),1.)*g*.88)[...,None];P.stdin.write((im*(1-m)+ink*m).clip(0,255).astype(np.uint8).tobytes())
P.stdin.close();P.wait();print({i:round(v,2) for i,v in hit.items()})
