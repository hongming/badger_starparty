import os
from pathlib import Path
HYG = os.environ.get("HYG_CSV", str(Path(__file__).resolve().parent / "data" / "hyg_monoceros.csv"))
OUT = Path(__file__).resolve().parent.parent / "output"
OUT.mkdir(parents=True, exist_ok=True)
BASE = Path(__file__).resolve().parent.parent / "badger_constellation"
ASSET = Path(__file__).resolve().parent / "assets" / "badger.svg.png"
import numpy as np, pandas as pd, math, json
from PIL import Image, ImageDraw, ImageFont

r0,d0=100.00,8.80; fov=5.2
df=pd.read_csv(HYG, usecols=['proper','bf','ra','dec','mag','con'])
df=df[(df['ra'].notna())&(df['mag']<9.0)&(df['ra']!=0)]
ra0,dec0=np.radians(r0),np.radians(d0)
E=np.array([-np.sin(ra0),np.cos(ra0),0.0])
Nv=np.array([-np.sin(dec0)*np.cos(ra0),-np.sin(dec0)*np.sin(ra0),np.cos(dec0)])
c=np.array([np.cos(dec0)*np.cos(ra0),np.cos(dec0)*np.sin(ra0),np.sin(dec0)])
ra=np.radians(df['ra']*15); dec=np.radians(df['dec'])
v=np.column_stack([np.cos(dec)*np.cos(ra),np.cos(dec)*np.sin(ra),np.sin(dec)])
ang=np.degrees(np.arccos(np.clip(v@c,-1,1)))
xe,yn=np.degrees(v@E),np.degrees(v@Nv)
sel=ang<fov*0.60
xe,yn,g=xe[sel],yn[sel],df['mag'].to_numpy()[sel]
S=1800; half=fov*0.52
def P(x,y): return (float(S/2 - x/half*S/2), float(S/2 - y/half*S/2))

A13=np.array([-1.759,-1.463]); A14=np.array([-1.295,-1.225]); A15=np.array([0.241,1.096])
A16=np.array([1.617,-0.209]); A17=np.array([1.814,-0.758])
A94=np.array([0.567,-1.402]); A724=np.array([-0.450,-1.650]); A787=np.array([-0.300,-1.900]); A996=np.array([0.290,0.180])

# ---- load illustration + its 3 anchors ----
art=Image.open(BASE / 'badger.png').convert('RGBA')
src=np.asarray(art,dtype=float)/255.0
H,W=src.shape[:2]
meta=json.load(open(BASE / 'badger.json'))
coords=json.load(open(BASE / 'badger-stars.json'))
st={s['hip']:s for s in coords['stars']}
anchors=meta['image']['anchors']
pix=np.array([a['pos'] for a in anchors],dtype=float)
radec=np.array([[st[a['hip']]['ra'],st[a['hip']]['dec']] for a in anchors])
def dirs(ra_deg,dec_deg):
    ra_,dec_=np.deg2rad(ra_deg),np.deg2rad(dec_deg)
    return np.stack((np.cos(dec_)*np.cos(ra_),np.cos(dec_)*np.sin(ra_),np.sin(dec_)),axis=-1)
coef=np.linalg.solve(np.column_stack([pix,np.ones(3)]),dirs(radec[:,0],radec[:,1]))
origin=coef[2]; basis=coef[:2].T; inv_basis=np.linalg.pinv(basis)
normal=np.cross(*coef[:2]); distance=normal@origin

# starplot-art shader: brightness -> alpha, optional tint, group opacity later
rgb=src[...,:3]
lum=rgb.max(axis=-1,keepdims=True)
alpha=lum*src[...,3:4]
tex_nat=np.concatenate([rgb*src[...,3:4],alpha],axis=-1)         # color=None
tint=np.array([0xe4,0xbd,0x7b])/255.0
tex_warm=np.concatenate([alpha*tint,alpha],axis=-1)             # color="#e4bd7b"

# footprint of the illustration on the chart
corn=np.array([[0,0],[W-1,0],[W-1,H-1],[0,H-1]],dtype=float)
cd=corn@coef[:2]+origin; cd/=np.linalg.norm(cd,axis=-1,keepdims=True)
xc,yc=np.degrees(cd@E),np.degrees(cd@Nv)
pc=np.array([P(x,y) for x,y in zip(xc,yc)])
bx0=max(0,int(math.floor(pc[:,0].min()))-6); bx1=min(S,int(math.ceil(pc[:,0].max()))+6)
by0=max(0,int(math.floor(pc[:,1].min()))-6); by1=min(S,int(math.ceil(pc[:,1].max()))+6)
yy,xx=np.mgrid[by0:by1,bx0:bx1]
xs=(1-2*xx/S)*half; ys=(1-2*yy/S)*half
sx=np.sin(np.radians(xs)); sy=np.sin(np.radians(ys))
cz=np.sqrt(np.clip(1-sx*sx-sy*sy,0,1))
rays=sx[...,None]*E+sy[...,None]*Nv+cz[...,None]*c
rays/=np.linalg.norm(rays,axis=-1,keepdims=True)
scale=distance/(rays@normal)
points=rays*scale[...,None]
pxy=(points-origin)@inv_basis.T
valid=np.isfinite(scale)&(scale>0)

def bilinear(tex,p,valid):
    h,w=tex.shape[:2]; x,y=p[...,0],p[...,1]
    valid=valid&np.isfinite(x)&np.isfinite(y)&(x>=0)&(x<=w-1)&(y>=0)&(y<=h-1)
    x=np.where(valid,x,0); y=np.where(valid,y,0)
    ix=np.floor(x).astype(int); iy=np.floor(y).astype(int)
    jx=np.minimum(ix+1,w-1); jy=np.minimum(iy+1,h-1)
    fx=(x-ix)[...,None]; fy=(y-iy)[...,None]
    out=((1-fy)*((1-fx)*tex[iy,ix]+fx*tex[iy,jx])
         +fy*((1-fx)*tex[jy,ix]+fx*tex[jy,jx]))
    return np.where(valid[...,None],out,0)

def composite(base,tex,opacity):
    arr=np.asarray(base.convert('RGB'),dtype=float)/255.0
    s=bilinear(tex,pxy,valid)
    a=s[...,3:4]*opacity
    out=s[...,:3]*opacity+arr[by0:by1,bx0:bx1]*(1-a)
    arr[by0:by1,bx0:bx1]=np.clip(out,0,1)
    return Image.fromarray(np.rint(arr*255).astype(np.uint8),'RGB')

F="/System/Library/Fonts/Supplemental/Arial Unicode.ttf"
font=ImageFont.truetype(F,34); mid=ImageFont.truetype(F,22); small=ImageFont.truetype(F,17); tiny=ImageFont.truetype(F,14)

def build(tex,opacity,path,title):
    img=Image.new("RGBA",(S,S),(6,9,20,255))
    d=ImageDraw.Draw(img)
    for k in range(-3,4):
        d.line([P(k,-3.2),P(k,3.2)],fill=(17,23,37),width=1)
        d.line([P(-3.2,k),P(3.2,k)],fill=(17,23,37),width=1)
    img=composite(img,tex,opacity).convert("RGBA")
    d=ImageDraw.Draw(img)
    cpx,cpy=P(0,0); rr5=2.5/half*S/2
    d.ellipse([cpx-rr5,cpy-rr5,cpx+rr5,cpy+rr5],outline=(52,66,100),width=2)
    for x,y,mag in zip(xe,yn,g):
        px,py=P(x,y); rad=max(1.4,(8.6-mag)*3.1)
        d.ellipse([px-rad*2.4,py-rad*2.4,px+rad*2.4,py+rad*2.4],fill=(23,35,58,255))
        d.ellipse([px-rad,py-rad,px+rad,py+rad],fill=(240,246,255,255))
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
    d.text((44,26),title,fill=(240,245,255,255),font=font)
    d.text((44,72),"The Badger Beneath the Christmas Tree · Monoceros",fill=(170,185,215,255),font=mid)
    d.text((44,104),"锚点：13 鼻尖 · 14 眼 · 16 臀/尾根 · 17 尾尖；HIP 31724/31787 右前腿 · HIP 32094 右后脚尖 · HIP 31996 背",fill=(130,145,175,255),font=small)
    d.text((44,S-38),"北极向上 · 东在左 · 插画：DBCLS, CC BY 4.0 · 按 starplot-art 亮度→透明度 + 三锚点仿射合成",fill=(110,125,155,255),font=tiny)
    img.convert("RGB").save(path)
    print('saved',path)

build(tex_nat,0.55,str(BASE / 'badger_5deg_art.png'),'独角兽座 · 圣诞树下的獾（新插画 · 55%）')
build(tex_nat,0.92,str(BASE / 'badger_5deg_art_strong.png'),'独角兽座 · 圣诞树下的獾（新插画 · 92%）')
build(tex_warm,0.55,str(BASE / 'badger_5deg_art_warm.png'),'独角兽座 · 圣诞树下的獾（暖色版 · 55%）')

# side-by-side: v6 / 55% / 92%
a=Image.open(str(BASE / 'badger_5deg_v6.png')).convert('RGB')
b=Image.open(str(BASE / 'badger_5deg_art.png')).convert('RGB')
c=Image.open(str(BASE / 'badger_5deg_art_strong.png')).convert('RGB')
gap=24; lab=44
cmp=Image.new('RGB',(S*3+gap*2,S+lab),(6,9,20))
cmp.paste(a,(0,lab)); cmp.paste(b,(S+gap,lab)); cmp.paste(c,(S*2+gap*2,lab))
dc=ImageDraw.Draw(cmp)
dc.text((18,10),"v6：TPS 幽灵轮廓",fill=(240,245,255),font=mid)
dc.text((S+gap+18,10),"新插画 · 55% 不透明度",fill=(240,245,255),font=mid)
dc.text((S*2+gap*2+18,10),"新插画 · 92%（旧合成）",fill=(240,245,255),font=mid)
cmp.save(str(BASE / 'compare_v6_art.png')); print('saved', BASE / 'compare_v6_art.png')
