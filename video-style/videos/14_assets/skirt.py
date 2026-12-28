# Mecca wide shot (g6s6 4.375-9.04 s): Zainab's rose skirt -> plain white cloth, frame closer so that no footwear shows
import cv2,numpy as np,subprocess as sp
c=cv2.VideoCapture('g6s6.mp4');fps=c.get(5);f=[]
while 1:
    ok,a=c.read()
    if not ok:break
    f.append(a)
s,e=round(4.42*fps),round(9.0*fps);H,W=f[0].shape[:2]
p=sp.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {fps} -i - -vf crop=700:1225:26:0,scale=1080:1890:flags=lanczos,unsharp=5:5:0.5,scale=768:1344:flags=lanczos,setsar=1 -an -c:v libx264 -crf 12 -pix_fmt yuv420p g6kaa.mp4'.split(),stdin=sp.PIPE)
for i in range(s,e):
    lab=cv2.cvtColor(f[i].astype(np.float32)/255,cv2.COLOR_BGR2LAB);Lc,A,B_=[lab[...,k].copy() for k in range(3)]   # smooth Lab weights: no blocky edges
    box=np.zeros((H,W),np.float32);box[790:,385:632]=1;box=cv2.GaussianBlur(box,(0,0),3)
    As=cv2.bilateralFilter(cv2.GaussianBlur(A,(0,0),1.2),9,12,5);Bs=cv2.GaussianBlur(B_,(0,0),1.2);st=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
    low=np.zeros((H,W),np.float32);low[960:,390:625]=1;low=cv2.GaussianBlur(low,(0,0),2)
    k=cv2.morphologyEx(((As>13)&(low>.5)).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((13,13)));n,l,q,_=cv2.connectedComponentsWithStats(k);k=(l==1+np.argmax(q[1:,4])).astype(np.uint8)
    hu=np.zeros((H,W),np.uint8);cv2.fillConvexPoly(hu,cv2.convexHull(cv2.findNonZero(k)),1);sh=hu*(1-st(cv2.GaussianBlur(Lc,(0,0),1),36,43))*st(As,1,4)      # skirt in the shade under the lace
    k=np.maximum(cv2.GaussianBlur(sh.astype(np.float32),(0,0),1.2),0)+0*Lc+cv2.GaussianBlur(cv2.dilate(k,np.ones((3,3))).astype(np.float32),(0,0),1.4);k=np.clip(k,0,1)
    Lq=cv2.bilateralFilter(Lc,9,9,5);La=np.clip(44+Lq*.80,0,88)*st(Lq,8,26)+Lq*(1-st(Lq,8,26))
    Lc=Lc+0*box*st(cv2.GaussianBlur(As,(0,0),2.5),1.5,4.5)*(1-st(Bs,6,12))*(1-k)*st(Lc,18,40)*(1-st(Lc,66,84))
    Lc=Lc*(1-k)+La*k;d=box*st(As,.2,2.5)*(1-st(Bs,9,16));d=np.maximum(cv2.GaussianBlur(d,(0,0),1.5),k)
    lab[...,0]=Lc;lab[...,1]=A*(1-d)+2.2*d;lab[...,2]=B_*(1-d)-4.5*d;a=np.clip(cv2.cvtColor(lab,cv2.COLOR_LAB2BGR)*255,0,255).astype(np.uint8)
    p.stdin.write(a.tobytes())
p.stdin.close();p.wait();print(e-s)
