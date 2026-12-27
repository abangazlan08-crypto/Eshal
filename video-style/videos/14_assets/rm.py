"""Ep 3 s1: keep only the envelope closing (slowed), recolour the pile of green notes on the table to blue."""
import cv2,numpy as np,subprocess
c=cv2.VideoCapture('g3s1.mp4');F=[]
while 1:
    ok,f=c.read()
    if not ok:break
    F.append(f)
def fix(f):
    f=f.copy();r=f[750:810,75:210];h=cv2.cvtColor(r,cv2.COLOR_BGR2HSV).astype(int);m=(h[...,0]>32)&(h[...,0]<98)&(h[...,1]>25)
    m=cv2.GaussianBlur(cv2.dilate(m.astype('uint8'),np.ones((3,3)))*1.,(0,0),1)[...,None]
    g=cv2.cvtColor(r,cv2.COLOR_BGR2GRAY)[...,None]*1.;b=g*np.array([1.12,.98,.84]);f[750:810,75:210]=(r*(1-m)+b*m).clip(0,255);return f
A=[fix(F[int(2.2*24+k*.55)]) for k in range(72)]+[F[int(5.75*24+k*.55)] for k in range(72)]
h,w=F[0].shape[:2]
q=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {w}x{h} -r 24 -i - -f lavfi -i anullsrc=r=48000:cl=stereo -shortest -c:v libx264 -crf 12 -pix_fmt yuv420p -c:a aac g3s1m.mp4'.split(),stdin=subprocess.PIPE)
for f in A:q.stdin.write(f.tobytes())
q.stdin.close();q.wait();cv2.imwrite('m.jpg',np.hstack([A[0],A[40],A[71],A[72],A[110],A[143]])[::2,::2])
