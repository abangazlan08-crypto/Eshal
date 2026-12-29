"""softbg.py SRC DST a b SIGMA x,y x,y ... : soften a still background area (polygon on a 500x875 frame) between a and b seconds, to hide brand-like marks."""
import sys,cv2,numpy as np,subprocess
s,d,a,b,g=sys.argv[1],sys.argv[2],*map(float,sys.argv[3:6]);c=cv2.VideoCapture(s+'.mp4');w,h=int(c.get(3)),int(c.get(4));k=0
P=np.array([[float(v) for v in p.split(',')] for p in sys.argv[6:]])*[w/500,h/875];m=np.zeros((h,w),np.float32);cv2.fillPoly(m,[P.astype(np.int32)],1.)
m=cv2.GaussianBlur(cv2.erode(m,np.ones((9,9))),(0,0),7)[...,None]
q=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {w}x{h} -r 24 -i pipe:0 -i {s}.mp4 -map 0:v -map 1:a -c:v libx264 -crf 12 -preset fast -pix_fmt yuv420p -c:a copy {d}.mp4'.split(),stdin=subprocess.PIPE)
while 1:
    ok,f=c.read()
    if not ok:break
    if a<=k/24<b:f=(f*(1-m)+cv2.GaussianBlur(f,(0,0),g)*.9*m).clip(0,255).astype(np.uint8)
    q.stdin.write(f.tobytes());k+=1
q.stdin.close();q.wait()
