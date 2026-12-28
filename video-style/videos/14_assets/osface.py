# Osman face reference with a plain white shawl in place of the uniform collar
import cv2,numpy as np
a=cv2.imread('f9s.jpg');h,w=a.shape[:2]
face=np.zeros((h,w),np.uint8);cv2.ellipse(face,(332,270),(200,260),0,0,360,255,-1)
bg=np.full_like(a,(196,204,208));g=np.full((h,w),cv2.GC_PR_BGD,np.uint8);cv2.ellipse(g,(330,270),(196,250),0,0,360,cv2.GC_PR_FGD,-1);cv2.ellipse(g,(325,300),(125,190),0,0,360,cv2.GC_FGD,-1);g[430:,215:425]=cv2.GC_FGD;g[:20]=0;g[:, :120]=0;g[:,540:]=0
cv2.grabCut(a,g,None,np.zeros((1,65)),np.zeros((1,65)),5,cv2.GC_INIT_WITH_MASK)
m=((g==1)|(g==3)).astype(np.uint8);n,l,s,_=cv2.connectedComponentsWithStats(m);m=(l==1+np.argmax(s[1:,4])).astype(np.float32);m=cv2.GaussianBlur(m,(0,0),1)[...,None]
o=(a*m+bg*(1-m)).astype(np.uint8);W=(236,240,243);S=(196,200,206);L=(70,70,78)
def P(p,c):cv2.fillPoly(o,[np.int32(p)],c,cv2.LINE_AA)
l1=[(0,560),(110,490),(196,436),(222,520),(290,590),(330,640),(0,640)];r1=[(446,452),(500,500),(620,540),(768,610),(768,640),(320,640),(390,596),(428,530)]
for p in(l1,r1):P(p,W);cv2.polylines(o,[np.int32(p[:-1])],False,L,2,cv2.LINE_AA)
for p in([(60,640),(170,520),(200,560),(110,640)],[(520,640),(470,540),(520,560),(590,640)]):P(p,S)
cv2.imwrite('osface.png',o)
