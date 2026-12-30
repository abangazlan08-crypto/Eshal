# Azlan & Eza ending: the picture is retimed to the recorded voices. ending.py SRC DST ; prints when each voice starts.
# Joins happen only while both mouths are closed in the locked-off shot (soft melt), so no word is cut.
import cv2,sys,subprocess,numpy as np
src,dst=sys.argv[1:3];F=24
c=cv2.VideoCapture(src);fr=[]
while 1:
    ok,f=c.read()
    if not ok:break
    fr.append(f)
fps=c.get(5);H,W=fr[0].shape[:2]
def at(t,sharp=0):
    x=min(max(t*fps,0),len(fr)-1.001);i=int(x);a=x-i
    return fr[round(x)] if sharp or a<.12 or a>.88 else cv2.addWeighted(fr[i],1-a,fr[i+1],a,0)
def seg(a,b,d):n=round(d*F);return [a+(b-a)*k/n for k in range(n)]
out=[]
G=lambda f:cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)
YY,XX=np.mgrid[0:H,0:W].astype(np.float32)
def flow(a,b):
    d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);return cv2.GaussianBlur(d.calc(G(a),G(b),None),(0,0),5)
def morph(a,b,w,fab,fba):   # move the head from pose a to pose b instead of fading, so there is no double image
    pull=lambda f,fl,k:cv2.remap(f,XX+fl[...,0]*k,YY+fl[...,1]*k,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    v=min(max((w-.35)/.3,0),1);return cv2.addWeighted(pull(a,fba,w),1-v,pull(b,fab,1-w),v,0)
def add(ts,melt=0):
    m=round(melt*F);n=len(out)
    fast=abs(ts[-1]-ts[0])*F>len(ts)*1.1;fs=[at(t,fast) for t in ts]
    if m:a,b=out[n-m],fs[m-1];fab,fba=flow(a,b),flow(b,a)
    for k in range(m):w=(k+1)/(m+1);out[n-m+k]=morph(a,b,w*w*(3-2*w),fab,fba)
    out.extend(fs[m:]);return (n-m)/F
add(seg(9.0,9.35,.8));add(seg(7.08,7.18,.25),.2);az=len(out)/F
add(seg(7.18,8.80,1.0));add(seg(8.80,9.42,.75))
add(seg(12.06,12.20,.30),.25);ez=len(out)/F
add(seg(12.20,14.55,1.6));add(seg(14.55,14.95,.7))
add(seg(8.86,9.42,1.3),.4);add(seg(9.42,8.86,1.3))
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(F),'-i','-','-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-shortest','-c:v','libx264','-crf','12','-pix_fmt','yuv420p','-c:a','aac',dst],stdin=subprocess.PIPE)
for f in out:p.stdin.write(f.tobytes())
p.stdin.close();p.wait();print('len',len(out)/F,'azlan',round(az,2),'eza',round(ez,2))
