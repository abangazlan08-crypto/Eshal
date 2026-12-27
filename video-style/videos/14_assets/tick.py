"""Ep 2 notebook shot: g2s5 11.05-15.0 plus a 2.2 s hold in which '1 gram' is written next to the tick."""
import cv2,numpy as np,subprocess
from PIL import Image,ImageDraw,ImageFont
c=cv2.VideoCapture('g2s5.mp4');F=[]
while 1:
    ok,f=c.read()
    if not ok:break
    F.append(f)
F=F[266:];h,w=F[0].shape[:2];last=F[-1]
S=4;L=Image.new('L',(300*S,140*S),0);ImageDraw.Draw(L).text((10*S,20*S),'1 gram',font=ImageFont.truetype('fonts/PatrickHand.ttf',78*S),fill=255)
def layer(p):
    m=np.array(L);x=np.arange(m.shape[1]);x0,x1=np.where(m.any(0))[0][[0,-1]];e=x0+(x1-x0+30*S)*p;m=(m*np.clip((e-x)/(8*S),0,1)).astype('uint8')
    a=Image.fromarray(m).rotate(14,expand=True,resample=Image.BICUBIC);a=a.resize((a.width//S,a.height//S),Image.LANCZOS)
    o=Image.new('L',(w,h),0);o.paste(a,(165,395));return np.array(o)[...,None]/255*.85
q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r','24','-i','-','-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-shortest','-c:v','libx264','-crf','12','-pix_fmt','yuv420p','-c:a','aac','g2tick.mp4'],stdin=subprocess.PIPE)
for f in F:q.stdin.write(f.tobytes())
ink=np.array([35,45,58.])
for k in range(54):
    a=layer(min(1,k/20));q.stdin.write((last*(1-a)+ink*a).clip(0,255).astype('uint8').tobytes())
q.stdin.close();q.wait();cv2.imwrite('tick.jpg',(last*(1-a)+ink*a).astype('uint8'));print((len(F)+54)/24)
