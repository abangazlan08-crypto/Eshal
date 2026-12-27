"""warp.py SRC DST a0:b0 a1:b1 ...  : piecewise retime. Each pair says 'source time a must land at output time b'. Before the first pair speed is 1 (shifted), after the last pair speed is 1. Picture only, 24 fps, nearest frame; sound copied."""
import sys,subprocess,numpy as np,cv2
s,d=sys.argv[1:3];P=[tuple(map(float,p.split(':'))) for p in sys.argv[3:]]
c=cv2.VideoCapture(s+'.mp4');F=[]
while 1:
    ok,f=c.read()
    if not ok:break
    F.append(f)
A=np.array([p[0] for p in P]);B=np.array([p[1] for p in P]);D=len(F)/24;end=B[-1]+D-A[-1];off=B[0]-A[0]
h,w=F[0].shape[:2];q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r','24','-i','-','-i',s+'.mp4','-map','0:v','-map','1:a','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p','-c:a','copy',d+'.mp4'],stdin=subprocess.PIPE)
for k in range(int(end*24)):
    t=k/24;x=t-off if t<B[0] else t-B[-1]+A[-1] if t>B[-1] else np.interp(t,B,A);q.stdin.write(F[int(np.clip(round(x*24),0,len(F)-1))].tobytes())
q.stdin.close();q.wait();print(d,round(end,2),'speeds',[round((A[i+1]-A[i])/(B[i+1]-B[i]),2) for i in range(len(A)-1)])
