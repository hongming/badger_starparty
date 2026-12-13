import os
from pathlib import Path
HYG = os.environ.get("HYG_CSV", str(Path(__file__).resolve().parent / "data" / "hyg_monoceros.csv"))
OUT = Path(__file__).resolve().parent.parent / "output"
OUT.mkdir(parents=True, exist_ok=True)
BASE = Path(__file__).resolve().parent.parent / "badger_constellation"
ASSET = Path(__file__).resolve().parent / "assets" / "badger.svg.png"
import numpy as np, pandas as pd, math
from PIL import Image, ImageDraw, ImageFont

r0,d0=100.00,8.80; fov=5.2
df=pd.read_csv(HYG, usecols=['proper','bf','ra','dec','mag','con'])
df=df[(df['ra'].notna())&(df['mag']<9.0)&(df['ra']!=0)]
ra0,dec0=np.radians(r0),np.radians(d0)
E=np.array([-np.sin(ra0),np.cos(ra0),0.0]); Nv=np.array([-np.sin(dec0)*np.cos(ra0),-np.sin(dec0)*np.sin(ra0),np.cos(dec0)])
ra=np.radians(df['ra']*15); dec=np.radians(df['dec'])
v=np.column_stack([np.cos(dec)*np.cos(ra),np.cos(dec)*np.sin(ra),np.sin(dec)])
c=np.array([np.cos(dec0)*np.cos(ra0),np.cos(dec0)*np.sin(ra0),np.sin(dec0)])
ang=np.degrees(np.arccos(np.clip(v@c,-1,1)))
xe,yn=np.degrees(v@E),np.degrees(v@Nv)
sel=ang<fov*0.60
xe,yn,g=xe[sel],yn[sel],df['mag'].to_numpy()[sel]
S=1800; half=fov*0.52; pxdeg=S/2/half
def P(x,y): return (float(S/2 - x/half*S/2), float(S/2 - y/half*S/2))

# sky anchors
A13=np.array([-1.759,-1.463]); A14=np.array([-1.295,-1.225]); A15=np.array([0.241,1.096])
A16=np.array([1.617,-0.209]); A17=np.array([1.814,-0.758])
A94=np.array([0.567,-1.402]); A724=np.array([-0.450,-1.650]); A787=np.array([-0.300,-1.900]); A996=np.array([0.290,0.180])

# TPS fit: target canvas points -> source image points
src=Image.open(ASSET).convert('L')
a=np.array(src); mask=(255.0-a)/255.0; mask=mask[:, ::-1]
H,W=mask.shape
srcpts=np.array([[1574,755],[1409,695],[9,920],[149,660],[668,1111],[975,930],[915,1045],[675,480]],float)
tgtpts=np.array([P(*A13),P(*A14),P(*A17),P(*A16),P(*A94),P(*A724),P(*A787),P(*A996)],float)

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

yy,xx=np.mgrid[0:S,0:S]
grid=np.stack([xx.ravel(),yy.ravel()],1).astype(float)
srcc=tps_eval(Wt,ctrl,grid).reshape(S,S,2)
sx,sy=srcc[...,0],srcc[...,1]
inside=(sx>=0)&(sx<W-1)&(sy>=0)&(sy<H-1)
sx0=np.clip(np.floor(sx).astype(int),0,W-2); sy0=np.clip(np.floor(sy).astype(int),0,H-2)
fx=np.clip(sx-sx0,0,1); fy=np.clip(sy-sy0,0,1)
m=(mask[sy0,sx0]*(1-fx)*(1-fy)+mask[sy0,sx0+1]*fx*(1-fy)
  +mask[sy0+1,sx0]*(1-fx)*fy+mask[sy0+1,sx0+1]*fx*fy)
m=np.where(inside,m,0.0)
R2=(xx-S/2)**2+(yy-S/2)**2
m=m*np.clip((2.5/half*S/2+6-np.sqrt(R2))/18.0,0,1)
ghost=np.zeros((S,S,4),dtype=np.uint8)
ghost[...,0]=255; ghost[...,1]=176; ghost[...,2]=84; ghost[...,3]=(m*0.30*255).astype(np.uint8)
ghost=Image.fromarray(ghost,'RGBA')

img=Image.new("RGBA",(S,S),(6,9,20,255)); img.alpha_composite(ghost)
d=ImageDraw.Draw(img)
F="/System/Library/Fonts/Supplemental/Arial Unicode.ttf"
font=ImageFont.truetype(F,34); mid=ImageFont.truetype(F,22); small=ImageFont.truetype(F,17); tiny=ImageFont.truetype(F,14)
for k in range(-3,4):
    d.line([P(k,-3.2),P(k,3.2)],fill=(17,23,37),width=1); d.line([P(-3.2,k),P(3.2,k)],fill=(17,23,37),width=1)
cpx,cpy=P(0,0); rr5=2.5/half*S/2
d.ellipse([cpx-rr5,cpy-rr5,cpx+rr5,cpy+rr5],outline=(52,66,100),width=2)
for x,y,mag in zip(xe,yn,g):
    px,py=P(x,y); rad=max(1.4,(8.6-mag)*3.1)
    d.ellipse([px-rad*2.4,py-rad*2.4,px+rad*2.4,py+rad*2.4],fill=(23,35,58,255))
    d.ellipse([px-rad,py-rad,px+rad,py+rad],fill=(240,246,255,255))
# rings: four Mon (amber), four HIP (violet)
for p in [A13,A14,A16,A17]:
    px,py=P(*p); d.ellipse([px-16,py-16,px+16,py+16],outline=(255,205,110,255),width=2)
for p in [A94,A724,A787,A996]:
    px,py=P(*p); d.ellipse([px-12,py-12,px+12,py+12],outline=(200,160,255,255),width=2)
labels=[("13 Mon",*A13,10,-26,(165,235,195)),("14 Mon",*A14,10,-24,(165,235,195)),
        ("15 Mon",*A15,12,10,(165,235,195)),("16 Mon",*A16,12,-22,(165,235,195)),
        ("17 Mon",*A17,10,14,(165,235,195)),
        ("HIP 32094",*A94,12,12,(205,170,255)),("HIP 31996",*A996,12,-18,(205,170,255)),
        ("HIP 31724",*A724,-92,0,(205,170,255)),("HIP 31787",*A787,-92,10,(205,170,255))]
for t,x,y,dx,dy,col in labels:
    px,py=P(x,y); d.text((px+dx,py+dy),t,fill=col,font=tiny)
cx,cy=P(*A15); rr=.5/half*S/2
d.ellipse([cx-rr,cy-rr,cx+rr,cy+rr],outline=(85,200,255,255),width=3)
d.text((cx+rr*0.70,cy-rr*1.15),"1° 望远镜视场",fill=(115,212,255,255),font=small)
d.text((cx-60,cy+rr+10),"NGC 2264 圣诞树星团 · 獾窝",fill=(115,212,255,255),font=small)
d.text((44,26),"独角兽座 · 圣诞树下的獾（v6）",fill=(240,245,255,255),font=font)
d.text((44,72),"The Badger Beneath the Christmas Tree · Monoceros",fill=(170,185,215,255),font=mid)
d.text((44,104),"锚点：13 鼻尖 · 14 眼 · 16 臀/尾根 · 17 尾尖；HIP 31724/31787 右前腿 · HIP 32094 右后脚尖 · HIP 31996 背",fill=(130,145,175,255),font=small)
d.text((44,S-38),"北极向上 · 东在左 · 橙色幽灵：獾的身体轮廓（插画：DBCLS, CC BY 4.0）· 紫圈：附加骨架星",fill=(110,125,155,255),font=tiny)
img.convert("RGB").save(str(OUT) + '/badger_5deg_v20.png')
print('saved')
