"""book.py OUT SECONDS "0-83" "94" Y0 Y1 [T0 STEP] : the savings notebook, 18 rows (years) x 12 boxes (months).
First list = boxes already ticked, second = boxes ticked during the shot from T0 every STEP s (- for none). Env DASHOLD / DASH = missed months, already dashed / dashed during the shot (short pencil line, no tick). Y0->Y1 = row in the middle of the picture, start -> end."""
import sys,cv2,numpy as np,subprocess
from PIL import Image,ImageDraw,ImageFont,ImageFilter
out,D=sys.argv[1],float(sys.argv[2])
def rng(s):
    o=[]
    for p in ([] if s=='-' else s.split(',')):a,_,b=p.partition('-');o+=range(int(a),int(b or a)+1)
    return o
import os
old,new=rng(sys.argv[3]),rng(sys.argv[4]);dold,dnew=rng(os.environ.get('DASHOLD','-')),rng(os.environ.get('DASH','-'));DS=set(dold+dnew);new=new+dnew;r0,r1=float(sys.argv[5]),float(sys.argv[6]);T0=float(sys.argv[7]) if len(sys.argv)>7 else 1.2;ST=float(sys.argv[8]) if len(sys.argv)>8 else .5
W,H=1080,1920;FT='../14_gram/fonts/PatrickHand.ttf';R=np.random.RandomState(5);S=2
PW,RH,BW,X0,Y0=960,104,56,150,120;PH=Y0+18*RH+90
c=cv2.VideoCapture('i1s9.mp4');c.set(1,4);wood=c.read()[1][int(.0*1344):int(.24*1344)]          # table top of the gold shot
wood=cv2.resize(wood,(1500,1300),interpolation=cv2.INTER_CUBIC);wood=np.vstack([wood,wood[::-1],wood]);wood=cv2.GaussianBlur(wood,(0,0),2.2).astype(np.float32)*.86
pg=Image.new('RGB',(PW*S,PH*S),(243,234,214));d=ImageDraw.Draw(pg);f=ImageFont.truetype(FT,40*S)
def box(i):return X0+(i%12)*65+(3 if i%12>5 else 0),Y0+(i//12)*RH
pos=[]
for y in range(18):
    d.text(((X0-52)*S,(Y0+y*RH+29)*S),str(y+1),font=f,fill=(120,104,92),anchor='mm')
    d.line([(60*S,(Y0+y*RH+80)*S),((PW-36)*S,(Y0+y*RH+80)*S)],fill=(222,208,184),width=2*S)
for i in range(216):
    x,y=box(i);j=R.randint(-2,3,8);p=[(x+j[0],y+j[1]),(x+BW+j[2],y+j[3]),(x+BW+j[4],y+BW+j[5]),(x+j[6],y+BW+j[7])];d.line([(a*S,b*S) for a,b in p+p[:1]],fill=(96,88,92),width=int(3.2*S),joint='curve')
def tick(i,q=1.):
    r=np.random.RandomState(i);x,y=box(i);P=[(x+9+r.randint(-2,3),y+30+r.randint(-3,4)),(x+23+r.randint(-2,3),y+47),(x+58+r.randint(-3,5),y-6+r.randint(-5,5))]
    if i in DS:a=np.array([x+16.,y+30+r.randint(-2,3)]);b=np.array([x+41.,y+27+r.randint(-2,3)]);return [(u*S,v*S) for u,v in (a,a+(b-a)*max(q,.05))]
    L=[P[0]]
    if q<.35:L.append(tuple(np.array(P[0])+(np.array(P[1])-P[0])*q/.35))
    else:L+=[P[1],tuple(np.array(P[1])+(np.array(P[2])-P[1])*(q-.35)/.65)]
    return [(a*S,b*S) for a,b in L]
for i in old+dold:d.line(tick(i),fill=(52,58,92) if i not in DS else (128,112,108),width=(6 if i not in DS else 5)*S,joint='curve')
n=(cv2.GaussianBlur(R.rand(PH,PW).astype(np.float32),(0,0),1.2)-.5)*26
def comp(pg):
    a=np.array(pg.resize((PW,PH),Image.LANCZOS))[:,:,::-1].astype(np.float32)+n[...,None];return a
M=cv2.getRotationMatrix2D((PW/2,PH/2),2.2,1.);cw,ch=1500,len(wood);M[0,2]+=cw/2-PW/2-40;M[1,2]+=ch/2-PH/2
mask=cv2.warpAffine(np.ones((PH,PW),np.float32),M,(cw,ch),flags=cv2.INTER_LINEAR)[...,None];sh=cv2.GaussianBlur(np.roll(mask[...,0],(16,14),(0,1)),(0,0),16)[...,None];bg=wood[:ch]*(1-.5*sh)
gx,gy=np.meshgrid(np.arange(W),np.arange(H));light=1.04-.20*np.clip((gx+gy*.55)/(W+H*.55),0,1)
beam=cv2.GaussianBlur((np.abs(((gx*.9+gy*.5)%760)-380)<210).astype(np.float32),(0,0),38);light=(light+.10*beam)[...,None]*np.array([.90,.985,1.04],np.float32)   # window light, warm
def ease(x):x=min(1,max(0,x));return x*x*(3-2*x)
P=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 24 -i pipe:0 -f lavfi -i anullsrc=r=48000:cl=stereo -shortest -c:v libx264 -crf 12 -preset fast -pix_fmt yuv420p -c:a aac {out}.mp4'.split(),stdin=subprocess.PIPE)
full=None;st=None
for k in range(round(D*24)):
    t=k/24;q=[min(1,max(0,(t-T0-i*ST)/.35)) for i in range(len(new))]
    if q!=st:
        g=pg.copy();e=ImageDraw.Draw(g)
        for i,v in zip(new,q):
            if v>0:e.line(tick(i,v),fill=(52,58,92) if i not in DS else (128,112,108),width=(6 if i not in DS else 5)*S,joint='curve')
        full=bg*(1-mask)+cv2.warpAffine(comp(g),M,(cw,ch),flags=cv2.INTER_LINEAR)*mask;st=q
    r=r0+(r1-r0)*ease(t/D);py=Y0+r*RH+28;cx=cw/2-10;cy=M[1,0]*PW/2+M[1,1]*py+M[1,2];z=1.0+.05*t/D
    A=np.float32([[z,0,W/2-z*cx],[0,z,830-z*cy]]);im=cv2.warpAffine(full,A,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)*light
    P.stdin.write(im.clip(0,255).astype(np.uint8).tobytes())
P.stdin.close();P.wait()
