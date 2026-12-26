# Drawn "old photo" of the Kaaba, traced to the user's reference photo (kaabah_rujukan.jpg, 540x360 coords). Ornament only, no lettering.
import numpy as np,cv2
K=2.163*2;W,H=1800,2240;OX,OY=62,-112
im=np.zeros((H,W,3),np.float32)
T=lambda p:((p[0]-OX)*K,(p[1]-OY)*K)
def poly(pts,c):cv2.fillPoly(im,[np.int32(np.array([T(p) for p in pts])*16)],c,cv2.LINE_AA,4)
def line(a,b,c,w=2):cv2.line(im,tuple(np.int32(np.array(T(a))*16)),tuple(np.int32(np.array(T(b))*16)),c,w,cv2.LINE_AA,4)
def ell(p,r,c,a0=0,a1=360,th=-1):cv2.ellipse(im,tuple(np.int32(T(p))),(int(r[0]*K),int(r[1]*K)),0,a0,a1,c,th,cv2.LINE_AA)
G=(72,150,196);Gd=(44,96,132);Gl=(130,200,232)
yy=np.linspace(0,1,H)[:,None,None];im[:]=np.array([58,36,28])*(1-yy)+np.array([92,62,44])*yy
def minaret(x):
    poly([(x-10,170),(x+10,170),(x+8,125),(x-8,125)],(120,150,140));poly([(x-7,125),(x+7,125),(x+6,72),(x-6,72)],(110,186,208))
    for y in(72,122):poly([(x-12,y-3),(x+12,y-3),(x+9,y+4),(x-9,y+4)],(150,176,150))
    poly([(x-5,70),(x+5,70),(x+4,40),(x-4,40)],(120,196,214));poly([(x-7,38),(x+7,38),(x+5,43),(x-5,43)],(150,176,150));ell((x,33),(4,6),(96,170,200));line((x,28),(x,14),(90,170,205),5)
minaret(87);minaret(453)
# mosque: white upper arcade, golden lower arcade, on both sides
for s in(-1,1):
    X=lambda d:278+s*d
    poly([(X(125),182),(X(240),150),(X(240),232),(X(125),218)],(176,184,190));poly([(X(125),216),(X(240),200),(X(240),306),(X(125),302)],(70,140,184))
    line((X(125),182),(X(240),150),(214,220,224),6);line((X(125),217),(X(240),201),(120,190,220),6)
    for k in range(5):
        d=142+k*23;t=(d-125)/115;top=190-t*18
        ell((X(d),top+15),(8,11),(70,74,80),180,360);poly([(X(d-8),top+14),(X(d+8),top+14),(X(d+8),top+22),(X(d-8),top+22)],(70,74,80))
    for k in range(7):
        d=134+k*16;t=(d-125)/115;top=236-t*8
        ell((X(d),top+10),(5.6,9),(46,84,116),180,360);poly([(X(d-5.6),top+9),(X(d+5.6),top+9),(X(d+5.6),300),(X(d-5.6),300)],(46,84,116))
r=np.random.default_rng(5)
floor=T((0,303))[1];im[int(floor):]=np.array([176,170,164])+(np.linspace(0,1,H-int(floor))[:,None,None])*np.array([26,24,22])
for x in np.r_[np.arange(64,142,3.6),np.arange(416,478,3.6)]:                      # distant worshippers in white
    h=16+r.uniform(-2,2);c=(196,200,204) if r.random()<.82 else (60,56,56);ell((x,303-h+1),(1.2,1.6),(70,100,130));poly([(x-1.7,303-h+2.6),(x+1.7,303-h+2.6),(x+2.3,304),(x-2.3,304)],c)
nT,nB,lT,lB,rT,rB=(288,41),(290,306),(152,93),(142,305),(406,108),(415,303)
f=lambda a,b,t:(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
# soft mirror on the marble
poly([lB,nB,rB,(408,345),(290,352),(150,345)],(112,106,102));m=int(floor)+6;im[m:]=cv2.GaussianBlur(im[m:],(0,0),26)
for x in range(-400,1000,46):line((290+(x-290)*.55,306),(x,420),(158,154,150),2)
for y in(312,322,337,358,386):line((62,y),(480,y),(158,154,150),2)
def Q(side,u0,u1,yl,yr,c):                                                          # quad on a face: u from near corner, y pairs at near/far edges
    F=(lT,lB) if side<0 else (rT,rB)
    def pt(u,yy):
        x=f(nT,F[0],u)[0]+(f(nB,F[1],u)[0]-f(nT,F[0],u)[0])*((yy-41)/265);return(x,yy)
    g=lambda u,p:p[0]+(p[1]-p[0])*u
    q=[pt(u0,g(u0,yl)),pt(u1,g(u1,yl)),pt(u1,g(u1,yr)),pt(u0,g(u0,yr))];poly(q,c);return q
E_={-1:93,1:108}
for s,c in((-1,(30,26,25)),(1,(38,33,31))):
    far=E_[s];Q(s,0,1,(41,far),(306,304),c)
    b0,b1=((94,132),(121,152)) if s<0 else ((94,143),(121,164))
    for k in range(1,9):Q(s,k/9-.0015,k/9+.0015,(41,far),(263,268),(24,21,20))
    Q(s,0,1,b0,b1,G if s>0 else (62,132,176));lo=lambda p,d:(p[0]+d,p[1]+d*.8)
    for p in(b0,lo(b1,-1.6)):Q(s,0,1,p,lo(p,1.6),Gl)
    Q(s,0,1,lo(b0,4),lo(b0,5),Gd);Q(s,0,1,lo(b1,-5.4),lo(b1,-4.4),Gd)
    for k in range(18):                                                               # abstract interlace, not writing
        u=(k+.5)/18;g=lambda p:p[0]+(p[1]-p[0])*u;m_=(g(b0)+g(b1))/2;h=(g(b1)-g(b0))*.24
        x=f(nT,(lT if s<0 else rT),u)[0]+(f(nB,(lB if s<0 else rB),u)[0]-f(nT,(lT if s<0 else rT),u)[0])*((m_-41)/265);w=2.9
        poly([(x-w,m_),(x,m_-h),(x+w,m_),(x,m_+h)],Gd);poly([(x-w*.45,m_),(x,m_-h*.45),(x+w*.45,m_),(x,m_+h*.45)],Gl)
    for u0,u1 in((.24,.50),(.62,.86)):                                                # hanging panels
        a=lo(b1,8);z=lo(b1,25);Q(s,u0,u1,a,z,G);Q(s,u0+.018,u1-.018,lo(a,2.4),lo(z,-2.4),(36,56,72));Q(s,u0+.05,u1-.05,lo(a,6),lo(z,-6),G)
    for u in(.15,.56,.93):Q(s,u-.022,u+.022,lo(b1,8),lo(b1,20),G);Q(s,u-.009,u+.009,lo(b1,20),lo(b1,24),G)
    Q(s,0,1,(263,268),(306,304),(36,42,46));                                           # dark brick base with gold joints
    for j in range(6):
        y0=lambda t:(263+t*43,268+t*36);Q(s,0,1,y0(j/5.5-.012),y0(j/5.5+.02),(58,104,132))
        for k in range(15):
            u=(k+(j%2)*.5+.2)/15
            if u<.99 and j<5:Q(s,u-.002,u+.002,y0(j/5.5),y0((j+1)/5.5),(52,92,118))
    Q(s,0,1,(261,266.4),(264,269),Gl)
poly([(281,126),(297,126),(298,262),(282,262)],G);poly([(284,130),(294,130),(295,258),(285,258)],(40,72,96))   # vertical belt on the corner
for k in range(9):y=138+k*14;poly([(285.5,y),(289.5,y-6),(293.5,y),(289.5,y+6)],Gl)
line(nT,(289,126),(16,13,12),4);line((290,263),nB,(20,18,18),4);line(lT,nT,(66,58,54),3);line(nT,rT,(78,68,62),3)
cv2.imwrite('kaabah_clean.png',np.clip(cv2.GaussianBlur(cv2.resize(im,(900,1120),interpolation=cv2.INTER_AREA),(0,0),.6),0,255).astype(np.uint8))
