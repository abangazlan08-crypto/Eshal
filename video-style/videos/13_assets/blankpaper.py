"""Ep 3: wipe the AI's printed-letter lines off the falling sheet (closing thin dark marks inside the bright paper only)."""
import cv2,numpy as np,subprocess
c=cv2.VideoCapture('e3s1.mp4');w,h=768,1344
q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','768x1344','-r','24','-i','-','-i','e3s1.mp4','-map','0:v','-map','1:a','-c:v','libx264','-crf','12','-preset','veryfast','-pix_fmt','yuv420p','-c:a','copy','e3s1c.mp4'],stdin=subprocess.PIPE);i=0
while 1:
    ok,f=c.read()
    if not ok:break
    if 7.6<i/24<11.2:
        hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV);m=((hsv[...,1]<70)&(hsv[...,2]>135)).astype(np.uint8)
        m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((13,13)));m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((15,15)))
        n,l,st,_=cv2.connectedComponentsWithStats(m);k=np.zeros_like(m)
        for j in range(1,n):
            x,y,ww,hh,a=st[j]
            if a>1500 and x+ww/2>200 and x+ww/2<760 and y>200:k[l==j]=1
        k=cv2.erode(k,np.ones((5,5)));s=cv2.morphologyEx(f,cv2.MORPH_CLOSE,np.ones((9,9)));s=cv2.bilateralFilter(s,9,30,9);a=cv2.GaussianBlur(k.astype(np.float32),(5,5),0)[...,None]
        f=(f*(1-a)+s*a).astype(np.uint8)
    q.stdin.write(f.tobytes());i+=1
q.stdin.close();q.wait()
