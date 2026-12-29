"""doormark.py OUT "1 g" : the door shot of i1s9 (3.42-6.66 s) seen closer, slowed, with a pencil height mark and the grams being written on the right stile."""
import sys,cv2,numpy as np,subprocess
from PIL import Image,ImageDraw,ImageFont
out,txt=sys.argv[1:3];W,H=1080,1920
c=cv2.VideoCapture('i1s9.mp4');F=[]
while 1:
    ok,f=c.read()
    if not ok:break
    F.append(f)
F=F[83:159];h,w=F[0].shape[:2];s=w/500;N=132
def ease(x):x=min(1,max(0,x));return x*x*(3-2*x)
rng=np.random.RandomState(3)
xs=np.linspace(655,886,60);ys=905+np.cumsum(rng.randn(60))*.35-np.linspace(0,5,60)
L=Image.new('L',(W,H),0);_f=ImageFont.truetype('../14_gram/fonts/PatrickHand.ttf',96);ImageDraw.Draw(L).text((770,965),txt,font=_f,fill=255,anchor='mm');T=np.array(L,np.float32)/255
grain=cv2.GaussianBlur(rng.rand(H,W).astype(np.float32),(0,0),1.1);grain=np.clip((grain-grain.mean())/grain.std()*.16+.86,.45,1)
ink=np.array([62,58,60.],np.float32)
P=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 24 -i pipe:0 -f lavfi -i anullsrc=r=48000:cl=stereo -shortest -c:v libx264 -crf 12 -preset fast -pix_fmt yuv420p -c:a aac {out}.mp4'.split(),stdin=subprocess.PIPE)
for k in range(N):
    q=k*(len(F)-1)/(N-1);i=int(q);a=q-i;f=F[i].astype(np.float32)*(1-a)+F[min(i+1,len(F)-1)]*a
    y0,x0=int(105*s),int(196*s);cw=int(300*s);ch=int(cw*16/9);im=cv2.resize(f[y0:y0+ch,x0:x0+cw],(W,H),interpolation=cv2.INTER_LANCZOS4)
    m=np.zeros((H,W),np.float32);p=ease((k-14)/20);n=int(p*59)
    if n>1:cv2.polylines(m,[np.stack([xs[:n+1],ys[:n+1]],1).astype(np.int32)],False,1.,8,cv2.LINE_AA)
    e=640+260*ease((k-44)/26) if k>44 else 0
    m=np.maximum(m,T*np.clip((e-np.arange(W))/12,0,1));m=cv2.GaussianBlur(m,(0,0),1.)*grain*.88
    P.stdin.write((im*(1-m[...,None])+ink*m[...,None]).clip(0,255).astype(np.uint8).tobytes())
P.stdin.close();P.wait()
