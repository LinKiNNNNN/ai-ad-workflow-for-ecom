import cv2,numpy as np,sys
from pathlib import Path
"""fixlabel.py target out x0 y0 x1 y1 ref rx0 ry0 rx1 ry1 : overlay the real label (ref box) on target box"""
a=sys.argv; T=cv2.imread(a[1]); x0,y0,x1,y1=map(int,a[3:7]); R=cv2.imread(a[7]); rx0,ry0,rx1,ry1=map(int,a[8:12])
r=R[ry0:ry1,rx0:rx1]; t=T[y0:y1,x0:x1]; s=4
tb=cv2.resize(t,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)
k=min(1,tb.shape[1]/r.shape[1]); rs=cv2.resize(r,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
g=lambda i:cv2.createCLAHE(2).apply(cv2.cvtColor(i,cv2.COLOR_BGR2GRAY))
sf=cv2.SIFT_create(6000,contrastThreshold=0.01); k1,d1=sf.detectAndCompute(g(rs),None); k2,d2=sf.detectAndCompute(cv2.GaussianBlur(g(tb),(0,0),1),None)
m=[p for p,q in cv2.BFMatcher().knnMatch(d1,d2,k=2) if p.distance<.8*q.distance]
P=np.float32([k1[i.queryIdx].pt for i in m]);Q=np.float32([k2[i.trainIdx].pt for i in m])
H,inl=cv2.findHomography(P,Q,cv2.USAC_MAGSAC,6.0,maxIters=20000); print("matches",len(m),"inliers",int(inl.sum())); print(np.round(H,4).tolist())
if len(a)>13:  # hand-placed points: ref x,y,target x,y repeated
    q=np.array([float(v) for v in a[13].split(',')]).reshape(-1,4); A,_=cv2.estimateAffine2D(np.float32(q[:,:2]*k),np.float32((q[:,2:]-[x0,y0])*s),method=cv2.LMEDS); H=np.vstack([A,[0,0,1]]); print('placed by points',np.round(A,3).tolist())
w=cv2.warpPerspective(rs,H,(tb.shape[1],tb.shape[0]),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
mk=np.zeros(rs.shape[:2],np.float32); b=int(.02*rs.shape[1])+2; mk[b:-b,b:-b]=1
M=cv2.warpPerspective(mk,H,(tb.shape[1],tb.shape[0])); 
if len(a)>12:
    vis=np.array([float(v) for v in a[12].split(',')]).reshape(-1,2)
W=cv2.resize(w,(t.shape[1],t.shape[0]),interpolation=cv2.INTER_AREA).astype(np.float32); M=cv2.resize(M,(t.shape[1],t.shape[0]),interpolation=cv2.INTER_AREA); M=cv2.GaussianBlur(cv2.erode(M,np.ones((3,3))),(0,0),1.2)[...,None]
if len(a)>12:
    v=np.zeros((t.shape[0]*4,t.shape[1]*4),np.uint8); cv2.fillPoly(v,[np.int32((vis-[x0,y0])*4)],255); v=cv2.GaussianBlur(cv2.resize(v,(t.shape[1],t.shape[0]),interpolation=cv2.INTER_AREA),(0,0),.8); M=M*(v[...,None]/255.)
sg=t.shape[1]/14; lo=lambda i:cv2.GaussianBlur(i,(0,0),sg)
gain=np.clip(lo(t.astype(np.float32))/np.maximum(lo(W),1),.4,1.8); W=np.clip(W*gain,0,255)
o=T.copy(); o[y0:y1,x0:x1]=(t*(1-M)+W*M).astype(np.uint8); cv2.imwrite(a[2],o,[cv2.IMWRITE_JPEG_QUALITY,96])
c=o[max(0,y0-60):y1+60,max(0,x0-60):x1+60]; cv2.imwrite(str(Path(a[2]).with_suffix(''))+"-zoom.png",cv2.resize(c,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC))


