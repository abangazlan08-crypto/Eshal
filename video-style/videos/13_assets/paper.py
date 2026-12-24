"""Ep 3: Adam's list, drawn here so the spelling is right (AI garbles writing). Makes e3p1 (title), e3p2 (crossed-out wishes), e3p3 (the last wish)."""
import numpy as np,random,math,subprocess
from PIL import Image,ImageDraw,ImageFont,ImageFilter
random.seed(7);np.random.seed(7);W,H=2160,3840;FT='/home/user/Eshal/video-style/assets/fonts/Gaegu-Bold.ttf'
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
base=np.ones((H,W,3),np.float32)*np.array([243,231,205],np.float32)
n=np.asarray(Image.fromarray((np.random.rand(H//6,W//6)*255).astype(np.uint8)).resize((W,H),Image.BICUBIC),np.float32)/255-.5
base+=n[...,None]*9
paper=Image.fromarray(base.clip(0,255).astype(np.uint8));d=ImageDraw.Draw(paper)
for y in range(760,H-150,255):d.line([(0,y+random.randint(-2,2)),(W,y+random.randint(-2,2))],fill=(176,196,214),width=5)
d.line([(250,0),(246,H)],fill=(226,150,146),width=5)
def write(x,y,t,size,col):
    f=ImageFont.truetype(FT,size)
    for ch in t:
        s=size+random.randint(-14,14);g=ImageFont.truetype(FT,s);w=int(g.getlength(ch))+60;im=Image.new('L',(w+60,s*2),0);ImageDraw.Draw(im).text((50,s//3),ch,font=g,fill=235,stroke_width=3,stroke_fill=235)
        im=im.rotate(random.uniform(-6,6),Image.BICUBIC)
        grain=np.asarray(im,np.float32)*(0.78+.22*np.random.rand(*im.size[::-1]));paper.paste(col,(int(x)-50,int(y+random.uniform(-14,14))),Image.fromarray(grain.astype(np.uint8)));x+=f.getlength(ch)+6
    return x
def crayon(pts,col,w):
    im=Image.new('L',(W,H),0);dd=ImageDraw.Draw(im);dd.line(pts,fill=255,width=w,joint='curve')
    a=np.asarray(im.filter(ImageFilter.GaussianBlur(2)),np.float32)*np.where(np.asarray(Image.fromarray((np.random.rand(H//5,W//5)*255).astype(np.uint8)).resize((W,H)),np.float32)>70,1,.35);paper.paste(col,(0,0),Image.fromarray(a.astype(np.uint8)))
INK=(52,62,104);RED=(206,44,40)
write(330,430,'Hadiah yang',250,INK);write(330,700,'saya mahu',250,INK);write(1130,985,'oleh Adam',180,INK)
def strike(x0,x1,y):
    for k in range(3):crayon([(x0+i*(x1-x0)/14+random.randint(-10,10),y+random.randint(-38,38)+k*22-22) for i in range(15)],(70,74,96),13)
e=write(330,1480,'1. Basikal',235,INK);strike(560,e+30,1480+215)
e=write(330,1990,'2. Bercuti',235,INK);strike(560,e+30,1990+215)
write(330,2640,'3. Kasut baru',235,INK);write(560,2910,'untuk ayah',235,INK)
crayon([(1110+960*math.cos(t)*(1+.02*math.sin(3*t)),2960+410*math.sin(t)+18*t) for t in np.linspace(-2.2,4.5,90)],RED,26)
def shoe(x,y,s):
    crayon([(x,y),(x,y-120*s),(x+90*s,y-130*s),(x+150*s,y-60*s),(x+290*s,y-40*s),(x+310*s,y),(x,y)],INK,12);crayon([(x-5,y+18*s),(x+315*s,y+18*s)],INK,12);[crayon([(x+(95+i*30)*s,y-(120-i*22)*s),(x+(125+i*30)*s,y-(85-i*18)*s)],INK,9) for i in range(3)]
shoe(760,3620,1.0);shoe(1180,3640,1.0)
a=np.asarray(paper,np.float32)          # creases + morning light, hard-edged like the anime
for c,ax in((H*.36,yy),(H*.69,yy),(W*.52,xx)):
    q=ax-c;a*=(1-.13*np.exp(-(q/10)**2)+.05*np.exp(-((q-22)/12)**2))[...,None];a*=np.where(q<0,1,.975)[...,None]
b=(xx*.75+yy)%2300;beam=((b>350)&(b<1500)).astype(np.float32);beam=np.asarray(Image.fromarray((beam*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(14)),np.float32)/255
a*=(np.array([.72,.77,.90])*(1-beam[...,None])+np.array([1.03,.99,.90])*beam[...,None])
P=Image.fromarray(a.clip(0,255).astype(np.uint8));P.resize((540,960)).save('paper.jpg')
FOLD=2590;S=np.asarray(P).copy()   # the last wish stays folded under until the reveal
g=np.asarray(Image.fromarray((np.random.rand(40,W//8)*255).astype(np.uint8)).resize((W,H),Image.BICUBIC),np.float32)/255
g2=np.asarray(Image.fromarray((np.random.rand(H//14,5)*255).astype(np.uint8)).resize((W,H),Image.BICUBIC),np.float32)/255
wood=np.array([104,66,40],np.float32)*(.78+.3*g2+.10*g)[...,None]
for k in range(3):wood[2680+k*520:2690+k*520]*=.45
wood*=(np.array([.72,.77,.90])*(1-beam[...,None])+np.array([1.15,1.05,.88])*beam[...,None]);wood=wood.clip(0,255).astype(np.uint8)
PAD=900;woodpad=wood[2680:2680+PAD].copy();woodpad[:90]=(woodpad[:90]*np.linspace(.35,1,90)[:,None,None]).astype(np.uint8)
def pad(im):return Image.fromarray(np.vstack([np.asarray(im),woodpad]))
def sheet(u):   # u 0 folded .. 1 open
    if u>=1:return OPEN
    o=wood.copy();h=int((H-FOLD)*math.sin(u*math.pi/2));o[:FOLD]=S[:FOLD]
    if h>4:o[FOLD:FOLD+h]=(np.asarray(Image.fromarray(S[FOLD:]).resize((W,h),Image.BICUBIC),np.float32)*(.62+.38*u)).astype(np.uint8)
    e=FOLD+max(h,0);n=min(90,H-e)
    if n>0:o[e:e+n]=(o[e:e+n]*np.linspace(.35,1,90)[:n,None,None]).astype(np.uint8)
    return pad(Image.fromarray(o))
OPEN=pad(P)
def clip(name,secs,keys,unfold=None):   # keys: (time, centre x, centre y, view width)
    q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','24','-i','-','-ss','2','-stream_loop','3','-t',str(secs),'-i','e3s1.mp4','-map','0:v','-map','1:a','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-t',str(secs),name+'.mp4'],stdin=subprocess.PIPE)
    for i in range(round(secs*24)):
        t=i/24;j=max(k for k in range(len(keys)) if keys[k][0]<=t);A=keys[j];Bk=keys[min(j+1,len(keys)-1)];u=0 if Bk[0]==A[0] else (t-A[0])/(Bk[0]-A[0]);u=u*u*(3-2*u);x,y,w=[A[k]+(Bk[k]-A[k])*u for k in(1,2,3)]
        x+=5*math.sin(t*1.7);y+=6*math.sin(t*1.3+1);h=w*16/9;pg=shut if not unfold else sheet(min(1,max(0,(t-unfold[0])/(unfold[1]-unfold[0]))));q.stdin.write(pg.resize((1080,1920),Image.BICUBIC,box=(max(0,x-w/2),max(0,y-h/2),min(W,x+w/2),min(H+PAD,y+h/2))).tobytes())
    q.stdin.close();q.wait()
shut=sheet(0)
clip('e3p1',5,[(0,1080,1750,1960),(5,1080,1750,1900)])
clip('e3p2',9,[(0,960,1830,1330),(3.6,960,1830,1300),(4.5,960,2010,1300),(9,960,2020,1250)])
clip('e3p3',7,[(0,1000,2100,1500),(1.6,1090,2700,1900),(7,1080,2770,1990)],(.3,1.5))
