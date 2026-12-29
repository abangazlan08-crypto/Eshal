"""gold.py OUT SECONDS COLS ROWS BLOCK [T1 T2 ..] : open wooden box from above with exactly COLS x ROWS one-gram pieces on velvet.
Rows stand in blocks of BLOCK rows. At each time T the top block still there is taken out (piece by piece) and "Tahun n" is written in its place."""
import sys,cv2,numpy as np,subprocess
from PIL import Image,ImageDraw,ImageFilter
out,D,C,R,B=sys.argv[1],float(sys.argv[2]),*map(int,sys.argv[3:6]);TT=[float(x) for x in sys.argv[6:]]
W,H=1080,1920;rng=np.random.RandomState(3);small=C*R>60
DX,DY,GAP=(76,56,26) if small else (128,112,0);PW,PH=(54,37) if small else (90,62)
gw,gh=C*DX,R*DY+(R//B-1)*GAP;pad=46 if small else 70;iw,ih=gw+2*pad-(DX-PW),gh+2*pad-(DY-PH);fr=54;bw,bh=iw+2*fr,ih+2*fr
CW,CH=1700,3300;cx,cy=CW//2,1250
c=cv2.VideoCapture('i1s9.mp4');c.set(1,4);w=c.read()[1][:int(.24*1344)]
w=cv2.resize(w,(CW,1200),interpolation=cv2.INTER_CUBIC);bg=np.vstack([w,w[::-1],w])[:CH];bg=cv2.GaussianBlur(bg,(0,0),2.5).astype(np.float32)*.72
def rr(x0,y0,x1,y1,r,b=0):
    m=Image.new('L',(CW,CH),0);ImageDraw.Draw(m).rounded_rectangle([x0,y0,x1,y1],r,fill=255);m=np.array(m).astype(np.float32)/255
    return cv2.GaussianBlur(m,(0,0),b) if b else m
X0,Y0,X1,Y1=cx-bw//2,cy-bh//2,cx+bw//2,cy+bh//2
bg*=(1-.62*rr(X0+18,Y0+24,X1+30,Y1+40,24,24))[...,None]
# frame: own wood tone with grain along each side, mitred corners
g=cv2.GaussianBlur(rng.rand(CH,CW).astype(np.float32),(0,0),sigmaX=60,sigmaY=1.3);g=(g-g.mean())/g.std();gv=cv2.GaussianBlur(rng.rand(CH,CW).astype(np.float32),(0,0),sigmaX=1.3,sigmaY=60);gv=(gv-gv.mean())/gv.std()
yy,xx=np.mgrid[:CH,:CW].astype(np.float32);dl,dr,dt,db=xx-X0,X1-xx,yy-Y0,Y1-yy;side=np.argmin(np.stack([dl,dr,dt,db]),0);e=np.min(np.stack([dl,dr,dt,db]),0)
wood=np.array([44,82,140],np.float32)*(1+.07*np.where(side<2,gv,g))[...,None]*np.array([1.06,.80,1.12,.74],np.float32)[side][...,None]
wood*=(1-.45*np.exp(-((e-0)/3.)**2)-.45*np.exp(-((e-fr)/4.)**2)+.22*np.exp(-((e-9)/4.)**2))[...,None];mit=np.sort(np.stack([dl,dr,dt,db]),0);wood*=(1-.35*np.exp(-((mit[1]-mit[0])/2.)**2))[...,None]
m=rr(X0,Y0,X1,Y1,16,.8)[...,None];bg=bg*(1-m)+wood*m
vel=np.array([58,30,26],np.float32)*(1+.05*cv2.GaussianBlur(rng.randn(CH,CW).astype(np.float32),(0,0),1.)*3)[...,None]*(1.25-.5*np.clip((xx-X0+yy-Y0)/(bw+bh),0,1))[...,None]
inner=rr(X0+fr,Y0+fr,X1-fr,Y1-fr,8,.8);ish=1-.6*np.clip(rr(X0+fr,Y0+fr,X1-fr,Y1-fr,8)-cv2.GaussianBlur(np.roll(inner,(26,20),(0,1)),(0,0),16),0,1)
bg=bg*(1-inner[...,None])+vel*ish[...,None]*inner[...,None]
def piece(k):
    S=4;w,h=PW*S,PH*S;P=14*S;im=Image.new('RGBA',(w+2*P,h+2*P),(0,0,0,0));d=ImageDraw.Draw(im);r=7*S;t=int(PH*.10)*S;q=rng.uniform(.92,1.08)
    f=lambda *v:tuple(int(min(255,x*q)) for x in v)+(255,)
    d.rounded_rectangle([P-S,P-S,P+w+S,P+h+t+S],r,fill=(58,34,8,255));d.rounded_rectangle([P,P,P+w,P+h+t],r,fill=f(150,96,18));d.rounded_rectangle([P,P,P+w,P+h],r,fill=f(214,158,38))
    a=int(PH*.13)*S;d.rounded_rectangle([P+a,P+a,P+w-a,P+h-a],r-2*S,fill=f(228,178,56),outline=f(160,106,24),width=int(1.4*S))
    m=Image.new('L',im.size,0);ImageDraw.Draw(m).rounded_rectangle([P+a+S,P+a+S,P+w-a-S,P+h-a-S],r-2*S,fill=255);x=rng.uniform(.25,.6)*w;l=Image.new('L',im.size,0)
    ImageDraw.Draw(l).polygon([(P+x,P),(P+x+.26*w,P),(P+x+.26*w-.45*h,P+h),(P+x-.45*h,P+h)],fill=150);l=Image.fromarray((np.array(l).astype(np.float32)*np.array(m)/255).astype(np.uint8));im.paste((255,236,150,255),(0,0),l)
    ImageDraw.Draw(im).line([(P+r,P+S),(P+w-r,P+S)],fill=f(255,228,130),width=S)
    im=im.rotate(rng.uniform(-2.2,2.2),Image.BICUBIC).resize(((w+2*P)//S,(h+2*P)//S),Image.LANCZOS);a=np.array(im).astype(np.float32);return a[...,2::-1],a[...,3:]/255
L=[];n=0
for r in range(R):
    for q in range(C):
        x=cx-gw/2+q*DX+DX/2+rng.uniform(-1.5,1.5);y=cy-gh/2+r*DY+(r//B)*GAP+DY/2+rng.uniform(-1.5,1.5);L.append((int(x),int(y),r//B,rng.rand(),*piece(n)));n+=1
print('pieces',n,'box',bw,bh)
def draw(base,al):
    o=base.copy()
    for (x,y,b,u,im,a),k in zip(L,al):
        if k<=0:continue
        h,w=a.shape[:2];s=(slice(y-h//2,y-h//2+h),slice(x-w//2,x-w//2+w));z=(slice(s[0].start+7,s[0].stop+7),slice(s[1].start+5,s[1].stop+5))
        o[z]*=1-.55*k*cv2.GaussianBlur(a[...,0],(0,0),4)[...,None]
    for (x,y,b,u,im,a),k in zip(L,al):
        if k<=0:continue
        h,w=a.shape[:2];s=(slice(y-h//2,y-h//2+h),slice(x-w//2,x-w//2+w));o[s]=o[s]*(1-a*k)+im*a*k
    return o
from PIL import ImageFont
lab=[]
for i in range(len(TT)):
    m=Image.new('L',(CW,CH),0);ImageDraw.Draw(m).text((cx,cy-gh/2+(i*B+B/2)*DY+i*GAP),f'Tahun {i+1}',font=ImageFont.truetype('/home/user/Eshal/video-style/assets/fonts/Jost-SemiBold.ttf',84),fill=255,anchor='mm');lab.append(np.array(m).astype(np.float32)[...,None]/255)
light=(1.10-.30*np.clip((xx/CW+yy/CH)/2,0,1))[...,None]*np.array([.90,.985,1.05],np.float32)
gm=np.zeros((CH,CW),np.float32)
for x,y,b,u,im,a in L:h,w=a.shape[:2];gm[y-h//2:y-h//2+h,x-w//2:x-w//2+w]=np.maximum(gm[y-h//2:y-h//2+h,x-w//2:x-w//2+w],a[...,0])
p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 24 -i pipe:0 -f lavfi -i anullsrc=r=48000:cl=stereo -shortest -c:v libx264 -crf 12 -preset fast -pix_fmt yuv420p -c:a aac {out}.mp4'.split(),stdin=subprocess.PIPE)
nb=R//B;st=None;zz=min(1.0,(775 if small else 740)/bw)
for k in range(round(D*24)):
    t=k/24;al=[]
    for x,y,b,u,im,a in L:
        j=b;al.append(1. if j>=len(TT) else float(np.clip(1-(t-TT[j]-u*.45)/.3,0,1)))
    if al!=st:F=draw(bg,al)*light;st=al;A=np.zeros((CH,CW),np.float32) if min(al)<1 else gm
    sw=np.exp(-(((xx+yy*.6)-(-300+(CW+CH*.6+600)*((t%4.5)/4.5)))/90)**2)[...,None]*gm[...,None]*(F.mean(2,keepdims=True)>95)
    f=F*(1+.55*sw)
    for i,m in enumerate(lab):
        v=float(np.clip((t-TT[i]-.7)/.4,0,1))
        if v>0:f=f*(1-m*v)+np.array([160,228,247],np.float32)*m*v
    z=zz*(1+.05*t/D);M=np.float32([[z,0,W/2-15-z*cx],[0,z,745-z*cy]])
    p.stdin.write(cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_AREA).clip(0,255).astype(np.uint8).tobytes())
p.stdin.close();p.wait()
