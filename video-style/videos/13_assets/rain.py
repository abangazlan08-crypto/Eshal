"""Ep 4: heavier drawn rain over the motorcycle shot (three depth layers of slanted streaks + road splashes)."""
import cv2,numpy as np,subprocess
r=np.random.default_rng(4);W,H=768,1344
L=[(260,26,34,1,.28),(130,52,52,2,.34),(40,110,80,3,.30)]   # count, length, speed px/frame, width, strength
D=[np.stack([r.uniform(-200,W+100,n),r.uniform(0,H+200,n)],1) for n,*_ in L]
c=cv2.VideoCapture('e4s2b.mp4');q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-i','e4s2b.mp4','-map','0:v','-map','1:a','-c:v','libx264','-crf','12','-preset','veryfast','-pix_fmt','yuv420p','-c:a','copy','e4s2r.mp4'],stdin=subprocess.PIPE);i=0
while 1:
    ok,f=c.read()
    if not ok:break
    m=np.zeros((H,W),np.float32)
    for (n,ln,sp,w,s),p in zip(L,D):
        k=np.zeros((H,W),np.uint8);y=(p[:,1]+sp*i)%(H+200)-100;x=(p[:,0]-sp*.28*i+200)%(W+300)-200
        for a,b in zip(x,y):cv2.line(k,(int(a),int(b)),(int(a-ln*.28),int(b+ln)),255,w,cv2.LINE_AA)
        m=np.maximum(m,cv2.GaussianBlur(k,(0,0),.5+w*.4).astype(np.float32)/255*s)
    k=np.zeros((H,W),np.uint8)
    for _ in range(45):
        x,y=int(r.uniform(0,W)),int(r.uniform(960,H));cv2.ellipse(k,(x,y),(int(3+(y-900)/50),2),0,0,360,255,1,cv2.LINE_AA)
    m=np.maximum(m,k/255*.45)[...,None];q.stdin.write((f*(1-m)+np.array([245,225,205])*m).astype(np.uint8).tobytes());i+=1
q.stdin.close();q.wait()
