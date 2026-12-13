import os
from pathlib import Path
HYG = os.environ.get("HYG_CSV", str(Path(__file__).resolve().parent / "data" / "hyg_monoceros.csv"))
OUT = Path(__file__).resolve().parent.parent / "output"
OUT.mkdir(parents=True, exist_ok=True)
BASE = Path(__file__).resolve().parent.parent / "badger_constellation"
ASSET = Path(__file__).resolve().parent / "assets" / "badger.svg.png"
import numpy as np, math
from PIL import Image, ImageDraw, ImageFilter

# source illustration (mirrored: nose right)
src=Image.open(ASSET).convert('RGB').transpose(Image.FLIP_LEFT_RIGHT)
a=np.array(src).astype(float)
# silhouette mask: non-white body, flood-fill background
nw=(a.min(axis=2)>245)
b=Image.fromarray(np.where(nw,255,0).astype(np.uint8),'L').copy(); b.load()
ImageDraw.floodfill(b,(0,0),128)
mask=(np.array(b)!=128).astype(float)

# sky anchors (deg east/north from field centre 100,8.8)
A13=np.array([-1.759,-1.463]); A14=np.array([-1.295,-1.225]); A15=np.array([0.241,1.096])
A16=np.array([1.617,-0.209]); A17=np.array([1.814,-0.758])
A94=np.array([0.567,-1.402]); A724=np.array([-0.450,-1.650]); A787=np.array([-0.300,-1.900]); A996=np.array([0.290,0.180])

# image layout: sky window, north up, east left (nose right)
XL,XR,YB,YT=-2.2,2.2,-2.3,0.9
W,H=640,464
def T(p):
    x,y=p
    return ((XR-x)/(XR-XL)*W, (YT-y)/(YT-YB)*H)

# source feature points (mirrored 1600)
srcpts=np.array([[1574,755],[1409,695],[9,920],[149,660],[668,1111],[975,930],[915,1045],[675,480]],float)
tgtpts=np.array([T(A13),T(A14),T(A17),T(A16),T(A94),T(A724),T(A787),T(A996)],float)

def tps_fit(srcp,dstp,lam=1e-4):
    n=len(srcp); K=np.zeros((n,n))
    for i in range(n):
        for j in range(n):
            r2=np.sum((srcp[i]-srcp[j])**2)
            K[i,j]=0.5*r2*math.log(r2+1e-12) if r2>0 else 0.0
    Pm=np.column_stack([np.ones(n),srcp])
    L=np.zeros((n+3,n+3)); L[:n,:n]=K+lam*np.eye(n); L[:n,n:]=Pm; L[n:,:n]=Pm.T
    Y=np.zeros((n+3,2)); Y[:n]=dstp
    return np.linalg.solve(L,Y), srcp
Wt,ctrl=tps_fit(tgtpts,srcpts)
def tps_eval(W,ctrl,pts):
    n=len(ctrl); w=W[:n]; aa=W[n:]
    out=aa[0]+pts[:,0:1]*aa[1]+pts[:,1:2]*aa[2]
    for i in range(n):
        d2=(pts[:,0]-ctrl[i,0])**2+(pts[:,1]-ctrl[i,1])**2
        U=0.5*d2*np.log(d2+1e-12)
        out=out+U[:,None]*w[i]
    return out

yy,xx=np.mgrid[0:H,0:W]
grid=np.stack([xx.ravel(),yy.ravel()],1).astype(float)
srcc=tps_eval(Wt,ctrl,grid).reshape(H,W,2)
sx,sy=srcc[...,0],srcc[...,1]
inside=(sx>=0)&(sx<a.shape[1]-1)&(sy>=0)&(sy<a.shape[0]-1)
sx0=np.clip(np.floor(sx).astype(int),0,a.shape[1]-2); sy0=np.clip(np.floor(sy).astype(int),0,a.shape[0]-2)
fx=np.clip(sx-sx0,0,1); fy=np.clip(sy-sy0,0,1)
def samp(ch):
    return (ch[sy0,sx0]*(1-fx)*(1-fy)+ch[sy0,sx0+1]*fx*(1-fy)
            +ch[sy0+1,sx0]*(1-fx)*fy+ch[sy0+1,sx0+1]*fx*fy)
rgb=np.stack([samp(a[...,i]) for i in range(3)],-1)
mw=samp(mask)
mw=np.where(inside,mw,0.0)
mw=np.clip(mw,0,1)
rgb=np.where(mw[...,None]>0.2,rgb,0)
rgb=np.array(Image.fromarray(rgb.astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.0))).astype(float)

# stylize: grayscale, lifted midtones, no outline
lum=0.299*rgb[...,0]+0.587*rgb[...,1]+0.114*rgb[...,2]
g=np.clip((lum-8)*1.08+18,0,255)
g=g+16*(1-yy/H)*mw
rgb_out=np.stack([g,g,g],-1).astype(np.uint8)
alpha=(mw*255).astype(np.uint8)
out=Image.fromarray(np.dstack([rgb_out,alpha]),'RGBA')
out.save(str(BASE / 'badger.png'))

# preview on dark sky
bg=Image.new('RGBA',(W,H),(6,9,20,255)); bg.alpha_composite(out)
bg.convert('RGB').save(str(BASE / 'badger_art_preview.png'))
print('anchors:')
for name,p in [('13',A13),('16',A16),('32094',A94)]:
    print(name, [round(v,1) for v in T(p)])
print('saved',W,H)
