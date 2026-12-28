"""mouth.py CLIP a b x0 y0 x1 y1 : how much the mouth area (fractions of the frame) changes per 1/12 s; bigger number = moving lips."""
import cv2,sys,numpy as np
f,a,b,*r=sys.argv[1:];a,b=float(a),float(b);x0,y0,x1,y1=map(float,r);c=cv2.VideoCapture(f);k=0;p=None;o=[]
while 1:
    ok,m=c.read()
    if not ok:break
    t=k/24;k+=1
    if a<=t<=b and k%2:
        h,w=m.shape[:2];g=cv2.cvtColor(m[int(y0*h):int(y1*h),int(x0*w):int(x1*w)],6).astype(float)
        if p is not None:o.append((t,np.abs(g-p).mean()))
        p=g
print(' '.join(f'{t:.2f}:{v:.0f}' for t,v in o))
