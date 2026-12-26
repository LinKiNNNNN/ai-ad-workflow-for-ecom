"""Cut a presenter out of a plain-wall clip, with real hair strands and whole arms.

  python cutout.py host.mp4 host.mov
  python cutout.py closeup.mp4 closeup.mov --body wide.mp4@2.2      fill arms the frame cut off, from a wider clip of the same person and pose
  add --start 0.2 --length 4.3 to use part of a clip, --workers 6 to use more of the computer

Writes a see-through ProRes 4444 .mov at 1120x1280: the 720x1280 clip with 200 px of room on each side for the arms.
In CapCut keep the same position and multiply the old scale by 1120/720. Input is scaled to 720x1280 at 30 fps.
Made for a pale, plain, evenly lit wall and coloured clothes. Grey or white clothes at the sides can be taken for wall.
Allow about 1 to 3 minutes for 100 frames. Needs ffmpeg, numpy, scipy and opencv-python.
"""
import argparse, os, subprocess, sys, tempfile, time
from concurrent.futures import ProcessPoolExecutor

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import cv2
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sl
from scipy import ndimage as nd

P = 200
W = 720 + 2 * P
G = np.dstack(np.meshgrid(np.arange(W), np.arange(1280))).astype(np.float32)
G0 = np.dstack(np.meshgrid(np.arange(720), np.arange(1280))).astype(np.float32)
gray = lambda x: cv2.cvtColor(np.clip(x, 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY)
dis = lambda: cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
up = lambda q: cv2.resize(q.astype(np.float32), (W, 1280), interpolation=cv2.INTER_CUBIC)
sift = lambda im, m: cv2.SIFT_create(3000, contrastThreshold=.015).detectAndCompute(gray(im), m)


def matte(im):
    h,w=im.shape[:2]; sm=cv2.resize(im,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); H,W=sm.shape[:2]
    lab=cv2.cvtColor(sm,cv2.COLOR_BGR2LAB).astype(np.float32); sat=np.hypot(lab[...,1]-128,lab[...,2]-128)
    Y,X=np.mgrid[0:H,0:W].astype(np.float32); x=X/W; y=Y/H
    warm=(sat>20); body=cv2.dilate(warm.astype(np.uint8),np.ones((9,9),np.uint8))>0
    g=cv2.GaussianBlur(np.abs(cv2.Laplacian(lab[...,0],cv2.CV_32F)),(0,0),4)
    b=(sat<12)&(lab[...,0]>115)&~body&(g<2.2)&((x<.3)|(x>.7)|(y<.1))
    A=np.stack([np.ones_like(x),x,y,x*x,y*y,x*y],-1); keep=b.copy(); d=np.zeros((H,W),np.float32)
    for it in range(3):
        P=[np.linalg.lstsq(A[keep][::7],lab[...,c][keep][::7],rcond=None)[0] for c in range(3)]
        d=np.sqrt(sum(((lab[...,c]-A@P[c])*k)**2 for c,k in ((0,.7),(1,1.8),(2,1.8)))); keep=b&(d<14)
    m=np.full((H,W),cv2.GC_PR_BGD,np.uint8); m[d>15]=cv2.GC_PR_FGD; m[sat>24]=cv2.GC_FGD; m[b&(d<14)]=cv2.GC_BGD; m[:int(H*.05)]=cv2.GC_BGD
    cv2.grabCut(sm,m,None,np.zeros((1,65)),np.zeros((1,65)),3,cv2.GC_INIT_WITH_MASK)
    f=((m==1)|(m==3)).astype(np.uint8); f=cv2.morphologyEx(f,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    n,l,st,_=cv2.connectedComponentsWithStats(f); f=(l==1+np.argmax(st[1:,4])).astype(np.uint8)
    n,l,st,_=cv2.connectedComponentsWithStats(1-f)
    for i in range(1,n):
        if st[i,1]>0 and st[i,1]+st[i,3]<H and st[i,0]>0 and st[i,0]+st[i,2]<W: f[l==i]=1
    # head: rows from hair top to the ears keep their full rounded shape
    skin=(lab[...,1]>137)&(lab[...,2]>137)&(np.abs(x-.5)<.25)&(y<.52); ys=np.where(skin.sum(1)>25)[0]
    if len(ys):
        top=np.where(f.any(1))[0][0]; ear=int(ys[0]+(ys[-1]-ys[0])*.42); c=np.argwhere(f[top:ear])[:,::-1].astype(np.int32)
        hull=cv2.convexHull(c+[0,top]); hm=np.zeros_like(f); cv2.fillConvexPoly(hm,hull,1); f|=hm&((d>11)|(sat>12)).astype(np.uint8)
        hd=f[top:ear]; f[top:ear]=cv2.morphologyEx(hd,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13)))
    side=(sat<13)&(lab[...,0]>135)&((x<.2)|(x>.8))&(cv2.erode((sat>18).astype(np.uint8),np.ones((3,3),np.uint8))==0); f[side]=0; f=cv2.morphologyEx(f,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(f); f=(l==1+np.argmax(st[1:,4])).astype(np.uint8); g2=cv2.morphologyEx(cv2.copyMakeBorder(f,20,20,20,20,cv2.BORDER_REPLICATE),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11)))[20:-20,20:-20]; f=g2
    n,l,st,_=cv2.connectedComponentsWithStats(1-f)
    for i in range(1,n):
        if st[i,4]<2500 and st[i,1]>0 and st[i,1]+st[i,3]<H and st[i,0]>0 and st[i,0]+st[i,2]<W: f[l==i]=1
    return cv2.resize(f.astype(np.float32),(w,h),interpolation=cv2.INTER_LINEAR)


def fill(img,mask,sigs=(6,14,30,70,160)):
    # wall colour everywhere, carried in smoothly from pixels that are surely wall
    m=mask.astype(np.float32); k=cv2.resize(m,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA); c=cv2.resize(img*m[...,None],None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA).astype(np.float32); out=np.zeros_like(c); got=np.zeros_like(k)
    for s in sigs:
        w=cv2.GaussianBlur(k,(0,0),s/4); v=cv2.GaussianBlur(c,(0,0),s/4)/np.maximum(w,1e-6)[...,None]; t=np.clip(w/.12,0,1)*(1-got); out+=v*t[...,None]; got+=t
    return cv2.resize(out/np.maximum(got,1e-6)[...,None],m.shape[::-1],interpolation=cv2.INTER_LINEAR)


def closed_form(I,known,val,eps=2e-6,lam=60.):
    # Levin's closed-form matting, only on windows that touch an unknown pixel
    h,w=known.shape; unk=~known; act=nd.binary_dilation(unk,np.ones((3,3))); act[[0,-1]]=0; act[:,[0,-1]]=0
    use=nd.binary_dilation(act,np.ones((3,3))); idx=-np.ones((h,w),np.int64); idx[use]=np.arange(use.sum()); ys,xs=np.where(act)
    oy,ox=np.mgrid[-1:2,-1:2]; Y=ys[:,None]+oy.ravel(); X=xs[:,None]+ox.ravel(); P=I[Y,X]; mu=P.mean(1,keepdims=True); D=P-mu
    cov=np.einsum("nki,nkj->nij",D,D)/9+np.eye(3)*eps/9; V=np.einsum("nki,nij,nlj->nkl",D,np.linalg.inv(cov),D); W=(1+V)/9
    id_=idx[Y,X]; r=np.repeat(id_,9,1).ravel(); c=np.tile(id_,(1,9)).ravel(); N=int(use.sum()); A=sp.coo_matrix((W.ravel(),(r,c)),(N,N)).tocsr(); L=sp.diags(np.asarray(A.sum(1)).ravel())-A
    k=known[use].astype(float); a=val[use]; u=np.where(k==0)[0]; q=np.where(k>0)[0]; Lu=L[u]; x=sl.spsolve((Lu[:,u]+1e-7*sp.eye(len(u))).tocsc(),-(Lu[:,q]@a[q]))
    o=val.copy(); t=a.copy(); t[u]=np.clip(x,0,1); o[use]=t; return o


def cut(im,rough=None):
    H,W=im.shape[:2]; f=im.astype(np.float32); m0=(matte(im) if rough is None else rough)>.5
    d0=cv2.dilate(m0.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(45,45)))>0; B=fill(f,~d0)
    fs=cv2.GaussianBlur(f,(0,0),.8); dist=lambda B:np.sqrt((((fs-B)*np.array([1.1,.9,1.1]))**2).sum(2)); d=dist(B)
    near=cv2.dilate(m0.astype(np.uint8),np.ones((9,9)))>0; B=fill(f,~near&(d<9),(4,10,25,70,160)); d=dist(B)
    ys=np.where(m0.any(1))[0]; top=ys[0]; row=m0.sum(1); neck=top+int(np.argmin(row[top+int(.13*H):top+int(.32*H)]))+int(.13*H); hw=np.median(row[top+40:top+120])
    head=np.zeros((H,W),bool); head[:top+int(hw*.95)]=1                      # hair and ears; below this it is skin and cloth
    s=(d>26)|(cv2.GaussianBlur(np.ptp(f,axis=2),(0,0),1)>34); s&=cv2.dilate(m0.astype(np.uint8),np.ones((31,31)))>0
    X_=np.arange(W)[None]; cx_=float(np.where(m0[top+40:top+120])[1].mean()); side=(np.arange(H)[:,None]>neck+15)&(np.abs(X_-cx_)>hw*.62); grey=side&(cv2.GaussianBlur(np.ptp(f,axis=2),(0,0),1.2)<26); s&=~grey; s=cv2.morphologyEx(s.astype(np.uint8),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))); s=np.pad(s,((0,1),(0,0)),constant_values=1); s=nd.binary_fill_holes(s)[:-1]; s=nd.binary_opening(s,np.ones((5,5))); l,n=nd.label(s); s=l==1+np.argmax(nd.sum(s,l,range(1,n+1)))
    dt=cv2.distanceTransform(cv2.copyMakeBorder(s.astype(np.uint8),0,40,40,40,cv2.BORDER_REPLICATE),cv2.DIST_L2,5)[:-40,40:-40]; out=cv2.distanceTransform((~s).astype(np.uint8),cv2.DIST_L2,5)
    hair=head&(np.arange(H)[:,None]<top+hw*.55); fg=np.where(hair,dt>13,np.where(head,dt>7,dt>4)); wisps=cv2.dilate((d>8).astype(np.uint8),np.ones((5,5)))>0
    bg=np.where(hair,(out>26)|((out>6)&~wisps),out>4); sm=cv2.GaussianBlur(d,(0,0),1.0); hi=hair&(np.arange(H)[:,None]<top+hw*.32); pk=hi&(sm<15)&(dt<30); fg&=~(cv2.dilate(pk.astype(np.uint8),np.ones((9,9)))>0); bg|=hi&(dt<30)&(cv2.erode((sm<8).astype(np.uint8),np.ones((3,3)))>0); known=fg|bg; a=closed_form(f/255.,known,fg.astype(float)).astype(np.float32)
    a=np.where(hair,np.clip((a-.05)/.9,0,1),np.clip((cv2.GaussianBlur(a,(0,0),.7)-.32)/.6,0,1)).astype(np.float32); a[bg&(out>8)]=0; e_=np.clip((np.sqrt((((cv2.GaussianBlur(f,(0,0),.6)-B)*np.array([1.1,.9,1.1]))**2).sum(2))-5)/24,0,1); wt=np.clip((21-dt)/8,0,1)*(np.arange(H)[:,None]<top+hw*.45); a=np.where(hair,a*(1-wt)+np.minimum(a,e_)*wt,a).astype(np.float32); a=np.where(hair,cv2.GaussianBlur(a,(0,0),.6),a)
    # true colour of the edge: take the wall out, and lean on the nearest solid colour where he is nearly transparent
    F=(f-(1-a[...,None])*B)/np.maximum(a,.12)[...,None]; near_=fill(f,fg,(3,7,16,40,120)); lo,hi=near_-70,near_+45; F=np.clip(F,lo,hi); t=np.clip((a-.25)/.5,0,1)[...,None]; F=np.where(a[...,None]>.985,f,F*t+near_*(1-t)); return np.clip(F,0,255),a,dict(top=int(top),neck=int(neck),hw=float(hw))


def mend(a,F,neck,f):
    # shirt in deep shadow beside the waist: close short gaps up and down, and take the real colour from the clip
    H=a.shape[0]; y=neck+330 if neck<560 else neck+430; z=a[y:].copy()
    pad=np.zeros((60,z.shape[1]),np.float32); q=np.vstack([a[y-60:y],z,z[-1:].repeat(1,0),pad]); c=cv2.morphologyEx(q,cv2.MORPH_CLOSE,np.ones((57,1)))[60:60+len(z)]
    teal=cv2.GaussianBlur(f[y:].astype(np.float32),(0,0),1.0); dark=np.clip((150-teal.max(2))/25,0,1); add=np.clip(c-z,0,1)*dark; add[add<.05]=0; n=np.maximum(z,cv2.GaussianBlur(z+add,(0,0),.8)*(add>0)); out=a.copy(); out[y:]=np.clip(n,0,1); G=F.copy(); m=add>.1; G[y:][m]=f[y:][m]; return out,G


def align(don,im,yd,yi):
    # scale and place the full-body frame on this clip, using only his chest and arms
    md=np.zeros(don.shape[:2],np.uint8); md[yd:]=255; mi=np.zeros(im.shape[:2],np.uint8); mi[yi:]=255
    k1,d1=sift(don,md); k2,d2=sift(im,mi); g=[a for a,b in cv2.BFMatcher().knnMatch(d1,d2,k=2) if a.distance<.78*b.distance]
    M,inl=cv2.estimateAffinePartial2D(np.float32([k1[a.queryIdx].pt for a in g]),np.float32([k2[a.trainIdx].pt for a in g]),method=cv2.RANSAC,ransacReprojThreshold=6,maxIters=5000); return M,int(inl.sum()),len(g)


def smooth(fl,w):
    # kept at 1/8 size: the bend is smooth, and it carries on outside the frame
    k=cv2.resize(w,None,fx=.125,fy=.125,interpolation=cv2.INTER_AREA); f=cv2.resize(fl*w[...,None],None,fx=.125,fy=.125,interpolation=cv2.INTER_AREA); out=np.zeros_like(f); got=np.zeros_like(k)
    for s in(4,9,20,50):
        q=cv2.GaussianBlur(k,(0,0),s); v=cv2.GaussianBlur(f,(0,0),s)/np.maximum(q,1e-6)[...,None]; t=np.clip(q/.15,0,1)*(1-got); out+=v*t[...,None]; got+=t
    return out/np.maximum(got,1e-3)[...,None]


def runs(col,neck):
    q=np.where(col[neck+20:]>.5)[0]; return (np.nan,np.nan) if len(q)<30 else (q[0]+neck+20.,q[-1]+neck+20.)


def ends(As,D,fls,neck):
    # where his outline meets each side of the frame, in the real clip and in the fill, steadied over time
    E=[]
    for a,fl in zip(As,fls):
        x=G+up(fl); d=cv2.remap(D[...,3],x[...,0],x[...,1],1); E.append([runs(a[:,3:8].mean(1),neck)+runs(d[:,P+3:P+8].mean(1),neck),runs(a[:,712:717].mean(1),neck)+runs(d[:,P+712:P+717].mean(1),neck)])
    E=np.array(E,float); ok=~np.isnan(E).any(2)
    for s in(0,1):
        if ok[:,s].mean()>.5:
            i=np.arange(len(E))
            for c in range(4): E[:,s,c]=nd.gaussian_filter1d(nd.median_filter(np.interp(i,i[ok[:,s]],E[ok[:,s],s,c]),5,mode="nearest"),1.5,mode="nearest")
        else: E[:,s]=np.nan
    return E


def flows(fr,A,neck,body):
    im,Fd,Ad,nk=body; mid=len(fr)//2; M,n,tot=align(im,fr[mid],nk+20,neck+20); M=M.copy(); M[0,2]+=P
    D=cv2.warpAffine(np.dstack([Fd*Ad[...,None],Ad]).astype(np.float32),M,(W,1280),flags=cv2.INTER_CUBIC); wall=np.array([200,205,205.]); gd=gray(D[...,:3]+wall*(1-D[...,3:])); out=[]; d=dis(); gs=cv2.resize(gd,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
    for f,a in zip(fr,A):
        g=np.full((1280,W),204,np.uint8); g[:,P:P+720]=gray(f*a[...,None]+wall*(1-a[...,None])); fl=2*cv2.resize(d.calc(cv2.resize(g,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),gs,None),(W,1280),interpolation=cv2.INTER_LINEAR)
        w=np.zeros((1280,W),np.float32); x=G+fl; da=cv2.remap(D[...,3],x[...,0],x[...,1],1); w[neck+10:,P+6:P+714]=((a>.9)[neck+10:,6:714]&(da[neck+10:,P+6:P+714]>.9)&(np.abs(fl).max(2)[neck+10:,P+6:P+714]<45))
        out.append(smooth(fl,w))
    return D,nd.gaussian_filter1d(np.stack(out),2,axis=0,mode="nearest"),(n,tot)


def join(F,a,D,fl,neck,E):
    fl=up(fl).copy(); yy=np.arange(1280.)
    for side in(0,1):
        y0,y1,u0,u1=E[side]
        if np.isnan(y0) or y1-y0<30: continue
        if y1>1274 and u1>1274: dy=np.interp(yy,[y0,y0+400],[u0-y0,0])
        else: dy=np.interp(yy,[y0,y1],[u0-y0,u1-y1])
        e=(np.arange(W)-P) if side==0 else (P+719-np.arange(W)); fl[...,1]+=(np.clip(dy,-60,60)[:,None]*np.clip(1-e/70,0,1)[None]).astype(np.float32)
    x=G+fl; d=cv2.remap(D,x[...,0],x[...,1],cv2.INTER_CUBIC); d[...,3]=np.clip(d[...,3],0,1); da=d[...,3]; dc=d[...,:3]/np.maximum(da,.05)[...,None]
    C=np.zeros((1280,W,4),np.float32); C[:,P:P+720]=np.dstack([F,a]); ed=np.minimum(np.arange(W)-P,P+719-np.arange(W)); inn=ed>=0
    # match light near each side of the frame, then blend the colour only, so his real outline is kept
    body=np.arange(1280)[:,None]>neck+30; ok=(C[...,3]>.98)&(da>.98)&body
    for side in(0,1):
        half=(np.arange(W)<W//2) if side==0 else (np.arange(W)>=W//2); m=ok&half&(ed<90)&(ed>=2)
        if m.sum()<800: dc[:,half]=dc[:,half]; da=np.where(half&~inn,0,da); continue
        k=m.astype(np.float32); q4=lambda z:cv2.resize(z.astype(np.float32),None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA); off=cv2.GaussianBlur(q4((C[...,:3]-dc)*k[...,None]),(0,0),8.75)/np.maximum(cv2.GaussianBlur(q4(k),(0,0),8.75),.01)[...,None]; off=cv2.resize(off,(W,1280),interpolation=cv2.INTER_LINEAR); dc=np.where(half[None,:,None],dc+np.clip(off,-40,40),dc)
        # where his real outline has already ended at the frame edge, add nothing outside it
        col=C[:,P+2:P+8,3].mean(1) if side==0 else C[:,P+712:P+718,3].mean(1); gate=nd.maximum_filter1d((col>.4).astype(np.float32),9); gate=nd.gaussian_filter1d(gate,1.5)
        da=np.where((half&~inn)[None],da*gate[:,None],da)
    t=np.clip((ed+1)/40,0,1); t=(t*t*(3-2*t))[None]*np.ones((1280,1)); t=np.where(da>.98,t,1.)*inn[None]
    col=C[...,:3]*t[...,None]+dc*(1-t[...,None]); al=np.where(inn[None],C[...,3],da); return np.dstack([np.clip(col,0,255),al]).astype(np.float32)


def frames(path, start=0., length=None, n=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(start), "-i", path] + (["-t", str(length)] if length else []) + ["-vf", "scale=720:1280,fps=30"] + (["-frames:v", str(n)] if n else []) + ["-f", "rawvideo", "-pix_fmt", "bgr24", "-"]
    r = subprocess.run(cmd, capture_output=True); v = np.frombuffer(r.stdout, np.uint8).reshape(-1, 1280, 720, 3)
    if not len(v): sys.exit(f"No frames read from {path}: {r.stderr.decode(errors='replace')[:300]}")
    return v


def one(q):
    k, f, tmp = q; cv2.setNumThreads(1); F, a, g = cut(f); a, F = mend(a, F.astype(np.uint8), g["neck"], f)
    np.savez(os.path.join(tmp, f"{k:05d}.npz"), F=F, a=(a * 65535).astype(np.uint16), neck=g["neck"])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument("clip"); ap.add_argument("out"); ap.add_argument("--start", type=float, default=0.); ap.add_argument("--length", type=float); ap.add_argument("--body", help="wide.mp4@seconds"); ap.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 4) // 2)); o = ap.parse_args(); t = time.time()
    fr = frames(o.clip, o.start, o.length); n = len(fr); body = None
    if o.body:
        p, _, at = o.body.rpartition("@"); im = frames(p, float(at), n=1)[0]; F, a, g = cut(im); a, F = mend(a, F.astype(np.uint8), g["neck"], im); body = (im, F.astype(np.float32), a, g["neck"])
    with tempfile.TemporaryDirectory() as tmp:
        with ProcessPoolExecutor(o.workers) as ex: list(ex.map(one, ((k, f, tmp) for k, f in enumerate(fr)), chunksize=2))
        Z = [np.load(os.path.join(tmp, f"{k:05d}.npz")) for k in range(n)]; F = [z["F"] for z in Z]; A = [z["a"].astype(np.float32) / 65535 for z in Z]; neck = int(np.median([z["neck"] for z in Z])); [z.close() for z in Z]
    print(f"{n} frames cut out in {time.time() - t:.0f} s", flush=True)
    d = dis(); g = [cv2.resize(gray(f), (360, 640), interpolation=cv2.INTER_AREA) for f in fr]; B = []
    for k in range(n):                       # follow the movement and average with the neighbours, so edges don't shimmer
        q = [A[k]] * 2
        for m in (k - 1, k + 1):
            if 0 <= m < n: x = G0 + 2 * cv2.resize(d.calc(g[k], g[m], None), (720, 1280)); q.append(cv2.remap(A[m], x[..., 0], x[..., 1], 1))
            else: q.append(A[k])
        B.append(sum(q) / 4)
    if body: D, fl, note = flows(fr, B, neck, body); E = ends(B, D, fl, neck); print(f"arms lined up on {note[0]} of {note[1]} points" + ("" if note[0] > 60 else ": too few, so check the arms closely"))
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x1280", "-r", "30", "-i", "-", "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", "-alpha_bits", "16", "-qscale:v", "7", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", o.out], stdin=subprocess.PIPE); ar = []
    for k in range(n):
        if body: C = join(F[k].astype(np.float32), B[k], D, fl[k], neck, E[k])
        else: C = np.zeros((1280, W, 4), np.float32); C[:, P:P + 720] = np.dstack([F[k], B[k]])
        ar.append(float(C[..., 3].sum())); C[..., 3] *= 255; p.stdin.write(np.clip(C + .5, 0, 255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait(); j = 100 * np.abs(np.diff(ar)).max() / np.mean(ar) if n > 1 else 0
    print(f"{o.out}: {n} frames, biggest change in outline {j:.2f}% (good clips stay under 0.5%), {time.time() - t:.0f} s"); return p.returncode


if __name__ == "__main__":
    sys.exit(main())
