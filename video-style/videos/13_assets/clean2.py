# remove the garbled decal from the red bicycle in e1s2 (static shot 4.0-7.9s)
import cv2,numpy as np,subprocess
W,H=768,1344
def tube(f,p0,p1,half,clean0,clean1):
    """repaint tube p0->p1 (centre line) using its own cross-section just outside the decal"""
    p0,p1=np.array(p0,float),np.array(p1,float);L=np.hypot(*(p1-p0));u=(p1-p0)/L;n=np.array([-u[1],u[0]])
    lo=np.floor(np.minimum(p0,p1)-half-2).astype(int);hi=np.ceil(np.maximum(p0,p1)+half+2).astype(int)
    X,Y=np.meshgrid(np.arange(lo[0],hi[0]),np.arange(lo[1],hi[1]));dx,dy=X-p0[0],Y-p0[1];s=dx*u[0]+dy*u[1];v=dx*n[0]+dy*n[1]
    F=f.astype(np.float32)
    def prof(c):   # average cross-section around distance c along the tube
        acc=0
        for k in range(-3,4):
            q=c+k;acc=acc+cv2.remap(F,(p0[0]+q*u[0]+v*n[0]).astype(np.float32),(p0[1]+q*u[1]+v*n[1]).astype(np.float32),cv2.INTER_LINEAR)
        return acc/7
    w=np.clip(s/L,0,1)[...,None];new=prof(clean0)*(1-w)+prof(L+clean1)*w
    al=(np.clip((half-np.abs(v))/1.5,0,1)*np.clip(s/3,0,1)*np.clip((L-s)/3,0,1))[...,None]
    r=f[lo[1]:hi[1],lo[0]:hi[0]];r[:]=(r*(1-al)+new*al).astype(np.uint8)
r=subprocess.Popen(['ffmpeg','-v','error','-i','e1s2.mp4','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
w=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-i','e1s2.mp4','-map','0:v','-map','1:a','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p','-c:a','copy','e1s2c.mp4'],stdin=subprocess.PIPE)
i=0;x0,x1,y0,y1=290,670,1020,1220
while True:
    b=r.stdout.read(W*H*3)
    if len(b)<W*H*3:break
    f=np.frombuffer(b,np.uint8).reshape(H,W,3).copy()
    if 96<=i<=190:
        tube(f,(498,1183),(642,1050),12.5,-6,6)
        tube(f,(328,1096),(344,1172),9,-5,5)
    w.stdin.write(f.tobytes());i+=1
w.stdin.close();w.wait();print(i)
