"""Remove garbled AI lettering: shop sign in scene 1 (0-2.08s), number plate in scene 4 (3.2-6.55s)."""
import cv2,numpy as np,subprocess
W,H=768,1344
def run(src,dst,t0,t1,fn,ref):
    p=subprocess.Popen(['ffmpeg','-v','error','-i',src,'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
    q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-i',src,'-map','0:v','-map','1:a','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p','-c:a','copy',dst],stdin=subprocess.PIPE)
    n=0;st={}
    while True:
        b=p.stdout.read(W*H*3)
        if len(b)<W*H*3:break
        f=np.frombuffer(b,np.uint8).reshape(H,W,3).copy()
        if t0<=n/24<t1:f=fn(f,st)
        q.stdin.write(f.tobytes());n+=1
    q.stdin.close();q.wait()
def sign(f,st):
    x0,x1,y0,y1=207,476,405,458
    r=f[y0:y1,x0:x1].astype(np.float32)
    if not st:
        st['ref']=r.copy()
        top=f[y0-3:y0,x0:x1].mean(0);bot=f[y1:y1+2,x0:x1].mean(0)
        # smooth gold gradient left->right from the board's own clean edge rows
        k=lambda a:cv2.GaussianBlur(a[None].astype(np.float32),(0,0),25)[0]
        v=np.linspace(0,1,y1-y0)[:,None,None]
        st['fill']=k(top)[None]*(1-v)+k(bot)[None]*v
    d=cv2.GaussianBlur(np.abs(r-st['ref']).max(2),(0,0),2)
    m=np.clip((38-d)/14,0,1)
    m=cv2.GaussianBlur(cv2.erode(m,np.ones((5,5))),(0,0),1.2)
    e=np.zeros_like(m);e[3:-3,3:-3]=1;m=m*cv2.GaussianBlur(e,(0,0),1.5)
    f[y0:y1,x0:x1]=(r*(1-m[...,None])+st['fill']*m[...,None]).astype(np.uint8);return f
def plate(f,st):
    poly=np.array([[173,605],[314,619],[305,654],[160,641]],np.int32)
    M=np.zeros((H,W),np.uint8);cv2.fillPoly(M,[poly],255);M=cv2.erode(M,np.ones((3,3)))
    g=f.max(2);inn=g[M>0];thr=np.percentile(inn,70)-14
    ink=((g<thr)&(M>0)).astype(np.uint8);ink=cv2.dilate(ink,np.ones((5,5)))&(M>0)
    x,y,w,h=cv2.boundingRect(poly);s=np.s_[y-6:y+h+6,x-6:x+w+6]
    ok=((M>0)&(ink==0)).astype(np.float32)[s];c=f[s].astype(np.float32)
    B=lambda a:cv2.GaussianBlur(a,(0,0),9)
    fill=B(c*ok[...,None])/(B(ok)[...,None]+1e-4)
    a=cv2.GaussianBlur(cv2.erode((M>0).astype(np.uint8),np.ones((3,3))).astype(np.float32),(0,0),1)[s][...,None]
    f[s]=(c*(1-a)+fill*a).clip(0,255).astype(np.uint8);return f
import threading
a=threading.Thread(target=run,args=('s1.mp4','s1c.mp4',0,2.08,sign,0));b=threading.Thread(target=run,args=('s4.mp4','s4c.mp4',3.2,6.54,plate,0))
a.start();b.start();a.join();b.join()
