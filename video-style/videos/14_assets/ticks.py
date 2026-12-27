"""ticks.py N "36 gram" OUT [new]: notebook page with N ticks appearing (last `new` ticks drawn slower), then the total on the right page."""
import sys,cv2,numpy as np,subprocess
from PIL import Image,ImageDraw,ImageFont
N,txt,out=int(sys.argv[1]),sys.argv[2],sys.argv[3];rng=np.random.RandomState(7)
c=cv2.VideoCapture('g2s5.mp4');last=None
while 1:
    ok,f=c.read()
    if not ok:break
    last=f
h,w=last.shape[:2];m=np.zeros((h,w),'uint8');m[462:572,80:158]=255;base=cv2.inpaint(last,m,5,cv2.INPAINT_TELEA)
S=2;Hm=cv2.getPerspectiveTransform(np.float32([[0,0],[500*S,0],[500*S,750*S],[0,750*S]]),np.float32([[10,455],[430,352],[690,925],[222,1045]]))
def warp(im):return cv2.warpPerspective(np.array(im),Hm,(w,h),flags=cv2.INTER_AREA)[...,None]/255*.85
T=[]
for i in range(N):
    L=Image.new('L',(500*S,750*S),0);x=26+(i%12)*38+rng.randint(-2,3);y=62+(i//12)*78+rng.randint(-3,4)
    ImageDraw.Draw(L).line([(p[0]*S,p[1]*S) for p in [(x,y+18),(x+10,y+36),(x+27,y-10+rng.randint(-4,5))]],fill=255,width=4*S,joint='curve');T.append(warp(L))
L=Image.new('L',(500*S,750*S),0);ImageDraw.Draw(L).text((250*S,570*S),txt,font=ImageFont.truetype('fonts/PatrickHand.ttf',118*S),fill=255,anchor='mm');R=np.array(L)
def total(p):
    x=np.arange(R.shape[1]);x0,x1=np.where(R.any(0))[0][[0,-1]];e=x0+(x1-x0+16*S)*p
    return warp((R*np.clip((e-x)/(6*S),0,1)).astype('uint8'))
P=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {w}x{h} -r 24 -i - -f lavfi -i anullsrc=r=48000:cl=stereo -shortest -c:v libx264 -crf 12 -pix_fmt yuv420p -c:a aac {out}.mp4'.split(),stdin=subprocess.PIPE)
ink=np.array([35,45,58.]);step=62/N;cur=base.astype(float);k=0
for f in range(168):
    while k<N and f>=10+k*step:cur=cur*(1-T[k])+ink*T[k];k+=1
    im=cur
    if f>80:a=total(min(1,(f-80)/22));im=cur*(1-a)+ink*a
    P.stdin.write(im.clip(0,255).astype('uint8').tobytes())
P.stdin.close();P.wait();cv2.imwrite(out+'.jpg',im.astype('uint8'))
