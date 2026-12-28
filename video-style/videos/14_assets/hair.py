"""Whiten Osman's hair/moustache in g5s3 (first shot) to match the older Osman of g5s1/g5s2.
Soft key: neutral grey pixels inside a head ellipse that follows the push-in."""
import subprocess,numpy as np,cv2,sys
src,dst=sys.argv[1:3]; gain=float(sys.argv[3]) if len(sys.argv)>3 else 1.27
c=cv2.VideoCapture(src);W,H,F=int(c.get(3)),int(c.get(4)),c.get(5);s=W/500
K=np.array([0,24,60,110,119]);B=np.array([[175,310,170,352],[170,315,170,357],[160,325,148,362],[148,332,116,352],[146,334,112,350]],float)*s
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(F),'-i','-','-i',src,'-map','0:v','-map','1:a?','-c:v','libx264','-crf','12','-pix_fmt','yuv420p','-c:a','copy',dst],stdin=subprocess.PIPE)
Y,X=np.mgrid[:H,:W].astype(np.float32);n=0
while 1:
    ok,f=c.read()
    if not ok:break
    if n<119:
        x0,x1,y0,y1=[np.interp(n,K,B[:,i]) for i in range(4)]
        e=((X-(x0+x1)/2)/((x1-x0)/2+4*s))**2+((Y-(y0+y1)/2)/((y1-y0)/2+4*s))**2
        g=f.astype(np.float32);b=cv2.GaussianBlur(g,(0,0),1.2);sat=b.max(2)-b.min(2);v=b.mean(2)
        m=np.clip((34-sat)/12,0,1)*np.clip((v-62)/22,0,1)*np.clip((1.06-e)/.08,0,1)
        m=cv2.GaussianBlur(m,(0,0),.8)[...,None]
        f=np.clip(g*(1+(gain-1)*m)+8*m,0,250).astype(np.uint8)
    p.stdin.write(f.tobytes());n+=1
p.stdin.close();p.wait();print(n)
