# real Public Gold bar photo -> flat, clean, slightly drawn texture (weight and serial number removed)
import cv2,numpy as np,sys
im=cv2.imread(sys.argv[1]);k=1920/1500
q=np.float32([[541,456],[1036,480],[992,1622],[440,1588]])*k
W,H=880,2000
M=cv2.getPerspectiveTransform(q,np.float32([[0,0],[W,0],[W,H],[0,H]]));t=cv2.warpPerspective(im,M,(W,H))
cv2.imwrite('flat.png',t)
g=cv2.cvtColor(cv2.bilateralFilter(t,9,40,9),cv2.COLOR_BGR2GRAY).astype(np.float32)
d=g-cv2.GaussianBlur(g,(0,0),16);sd=np.sqrt(cv2.GaussianBlur(d*d,(0,0),60))+4;d=np.clip(d/sd,-2.2,2.2)
d=np.sign(d)*np.clip(np.abs(d)-.55,0,2)                       # drop scratches, keep the stamped lines
m=np.zeros((H,W),np.float32)
for x0,y0,x1,y1 in((255,215,805,330),(80,300,430,650),(400,330,730,462),(235,1025,640,1170),(255,1200,615,1345),(215,1415,655,1610)):m[y0:y1,x0:x1]=1   # logo, GOLD, 999.9, assay mark (1000g and serial left out)
m=cv2.GaussianBlur(m,(0,0),5);d=cv2.GaussianBlur(d,(0,0),1.6)*m
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);u=(xx/W*.55+yy/H)/1.55
b=.60+.16*np.cos(u*5.2-.4);b+=.16*np.exp(-((u-.40)/.05)**2)+.10*np.exp(-((u-.50)/.016)**2)
r=70;q=np.maximum(np.abs(xx-W/2)-(W/2-r),0)**2+np.maximum(np.abs(yy-H/2)-(H/2-r),0)**2
s=np.where((np.abs(xx-W/2)<W/2-r)|(np.abs(yy-H/2)<H/2-r),np.minimum(np.minimum(xx,W-xx),np.minimum(yy,H-yy)),r-np.sqrt(q))  # distance from edge
e=np.clip(1-np.abs(s-34)/16,0,1);side=np.where((xx/W+yy/H)<1,.25,-.16)
b=b+e*side;b=b+np.where(s<18,-.12,0)+d*.27
b=np.clip(b,0,1);X=[0,.25,.5,.72,.9,1];C=np.array([[10,30,62],[20,84,140],[36,150,214],[70,196,244],[150,232,255],[225,250,255]],np.float32)
o=np.stack([np.interp(b,X,C[:,i]) for i in range(3)],-1);o[s<7]=(14,40,78)
a=np.clip(s,0,2)/2*255;cv2.imwrite('bar.png',np.dstack([o,a]).astype(np.uint8))
