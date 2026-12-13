import os
from pathlib import Path
HYG = os.environ.get("HYG_CSV", str(Path(__file__).resolve().parent / "data" / "hyg_monoceros.csv"))
OUT = Path(__file__).resolve().parent.parent / "output"
OUT.mkdir(parents=True, exist_ok=True)
BASE = Path(__file__).resolve().parent.parent / "badger_constellation"
ASSET = Path(__file__).resolve().parent / "assets" / "badger.svg.png"
import numpy as np, pandas as pd, math
from PIL import Image, ImageDraw, ImageFont

df=pd.read_csv(HYG, usecols=['proper','bf','hd','hip','ra','dec','mag','con'])
df=df[(df['ra'].notna())&(df['mag']<9.2)&(df['ra']!=0)]
r0,d0=100.00,8.30
ra0,dec0=np.radians(r0),np.radians(d0)
E=np.array([-np.sin(ra0),np.cos(ra0),0.0]); N=np.array([-np.sin(dec0)*np.cos(ra0),-np.sin(dec0)*np.sin(ra0),np.cos(dec0)])
ra=np.radians(df['ra']*15); dec=np.radians(df['dec'])
v=np.column_stack([np.cos(dec)*np.cos(ra),np.cos(dec)*np.sin(ra),np.sin(dec)])
c=np.array([np.cos(dec0)*np.cos(ra0),np.cos(dec0)*np.sin(ra0),np.sin(dec0)])
ang=np.degrees(np.arccos(np.clip(v@c,-1,1)))
xe,yn=np.degrees(v@E),np.degrees(v@N)
sel=ang<3.05
xe,yn,g=xe[sel],yn[sel],df['mag'].to_numpy()[sel]
A13=np.array([-1.759, 7.337-8.30]); A14=np.array([-1.295, 7.575-8.30])
A15=np.array([ 0.241, 9.896-8.30]); A16=np.array([ 1.617, 8.591-8.30])
A17=np.array([ 1.814, 8.042-8.30])
A94=np.array([ 0.567, 7.398-8.30]); A724=np.array([-0.450, 7.150-8.30])
A787=np.array([-0.300, 6.900-8.30]); A996=np.array([ 0.290, 8.980-8.30])

W,H=2000,1414
BG=(255,255,255); PANEL=(255,255,255)
INK=(18,18,20); GRAY=(88,88,94); MID=(120,120,126); LIGHT=(196,196,200); HAIR=(228,228,231)
ACCENT=(150,32,32); LEG=(0,92,112); HIP=(104,64,144)
img=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(img)
F="/System/Library/Fonts/Supplemental/Arial Unicode.ttf"
def ft(sz): return ImageFont.truetype(F,sz)
f_title=ft(46); f_sub=ft(23); f_h=ft(27); f_body=ft(19); f_lab=ft(17); f_tiny=ft(14); f_badge=ft(22)

# main panel
PX,PY,PW=40,140,1240
cx,cy=PX+PW/2, PY+PW/2
half_deg=2.95; scale=(PW/2)/half_deg
def P(x,y): return (cx - x*scale, cy - y*scale)

def composite_art(img, strength, mode):
    art=Image.open(BASE / 'badger.png').convert('RGBA')
    src=np.asarray(art,dtype=float)/255.0
    h,w=src.shape[:2]
    anchors=[(575.9,342.6,A13),(84.8,160.8,A16),(237.5,333.8,A94)]
    M=np.linalg.solve(np.array([[u,v,1.0] for u,v,_ in anchors]),
                      np.array([[p[0],p[1]] for _,_,p in anchors]))
    corners=np.array([[0,0],[w-1,0],[w-1,h-1],[0,h-1]],dtype=float)
    sky=corners@M[:2]+M[2]
    pts=np.array([P(x,y) for x,y in sky])
    x0=max(0,int(np.floor(pts[:,0].min()))-2); x1=min(img.width,int(np.ceil(pts[:,0].max()))+2)
    y0=max(0,int(np.floor(pts[:,1].min()))-2); y1=min(img.height,int(np.ceil(pts[:,1].max()))+2)
    px,py=np.meshgrid(np.arange(x0,x1),np.arange(y0,y1))
    xs=(cx-px)/scale; ys=(cy-py)/scale
    uv=(np.stack([xs,ys],-1)-M[2])@np.linalg.inv(M[:2])
    u,v=uv[...,0],uv[...,1]
    valid=(u>=0)&(u<=w-1)&(v>=0)&(v<=h-1)
    u=np.where(valid,u,0); v=np.where(valid,v,0)
    iu=np.floor(u).astype(int); iv=np.floor(v).astype(int)
    ju=np.minimum(iu+1,w-1); jv=np.minimum(iv+1,h-1)
    fu=(u-iu)[...,None]; fv=(v-iv)[...,None]
    s=((1-fv)*((1-fu)*src[iv,iu]+fu*src[iv,ju])
       +fv*((1-fu)*src[jv,iu]+fu*src[jv,ju]))
    s=np.where(valid[...,None],s,0)
    arr=np.asarray(img.convert('RGB'),dtype=float)/255.0
    if mode=='light':
        lum=s[...,:3].mean(-1,keepdims=True)
        a=s[...,3:4]*strength
        out=a*lum+(1-a)*arr[y0:y1,x0:x1]
    else:
        rgb=s[...,:3]; a0=s[...,3:4]
        lum=rgb.max(-1,keepdims=True)
        alpha=lum*a0*strength
        out=rgb*a0*strength+arr[y0:y1,x0:x1]*(1-alpha)
    arr[y0:y1,x0:x1]=np.clip(out,0,1)
    return Image.fromarray(np.rint(arr*255).astype(np.uint8),'RGB')
d.rounded_rectangle([PX-2,PY-2,PX+PW+2,PY+PW+2],radius=18,fill=PANEL,outline=(210,210,214),width=2)
img=composite_art(img,0.22,'light')
d=ImageDraw.Draw(img)
for k in range(-2,3):
    if k==0: continue
    d.line([P(k,-2.5),P(k,2.5)],fill=HAIR,width=1)
    d.line([P(-2.5,k),P(2.5,k)],fill=HAIR,width=1)
r5=2.5*scale
d.ellipse([cx-r5,cy-r5,cx+r5,cy+r5],outline=(170,170,176),width=2)
d.text((cx-r5+6,cy-r5+8),"5° 双筒视场",fill=MID,font=f_tiny)
# stars: faint grey, anchors black later
for x,y,m in zip(xe,yn,g):
    px,py=P(x,y); rad=max(1.2,(9.6-m)*2.0)
    sh=int(min(172,max(88,70+(m-4)*15)))
    d.ellipse([px-rad,py-rad,px+rad,py+rad],fill=(sh,sh,sh+4))
# skeleton
def solid(keys,col,w):
    for a,b in zip(keys[:-1],keys[1:]):
        d.line([P(*a),P(*b)],fill=col,width=w)
def dashchain(keys,col,w,dash=11,gap=7):
    for a,b in zip(keys[:-1],keys[1:]):
        x1,y1=P(*a); x2,y2=P(*b); L=math.hypot(x2-x1,y2-y1)
        if L==0: continue
        ux,uy=(x2-x1)/L,(y2-y1)/L; t=0
        while t<L:
            e=min(t+dash,L)
            d.line([(x1+ux*t,y1+uy*t),(x1+ux*e,y1+uy*e)],fill=col,width=w)
            t=e+gap
solid([A13,A14,A996,A16,A17],INK,3)
solid([A13,A724],INK,2)
dashchain([A14,A724,A787],LEG,3)
dashchain([A16,A94],LEG,3)
# anchors
for p in [A13,A14,A16,A17]:
    px,py=P(*p)
    d.ellipse([px-16,py-16,px+16,py+16],fill=(255,255,255),outline=INK,width=2)
    d.ellipse([px-5,py-5,px+5,py+5],fill=INK)
px,py=P(*A15)
d.ellipse([px-16,py-16,px+16,py+16],fill=(255,255,255),outline=ACCENT,width=2)
d.ellipse([px-5,py-5,px+5,py+5],fill=ACCENT)
for p in [A94,A724,A787,A996]:
    px,py=P(*p)
    d.ellipse([px-11,py-11,px+11,py+11],fill=(255,255,255),outline=HIP,width=2)
    d.ellipse([px-3.5,py-3.5,px+3.5,py+3.5],fill=HIP)
# step 2 arrow
def arrow(p1,p2,fill,width=3,head=16,dash=11,gap=7):
    x1,y1=p1; x2,y2=p2; L=math.hypot(x2-x1,y2-y1)
    if L==0: return
    ux,uy=(x2-x1)/L,(y2-y1)/L
    t=0
    while t<L-head:
        e=min(t+dash,L-head)
        d.line([(x1+ux*t,y1+uy*t),(x1+ux*e,y1+uy*e)],fill=fill,width=width)
        t=e+gap
    bx,by=x2-ux*head,y2-uy*head; px,py=-uy,ux
    d.polygon([(x2,y2),(bx+px*head*0.55,by+py*head*0.55),(bx-px*head*0.55,by-py*head*0.55)],fill=fill)
pA=P(*A15); pB=P(*A13)
ux,uy=pB[0]-pA[0],pB[1]-pA[1]; L=math.hypot(ux,uy); ux,uy=ux/L,uy/L
arrow((pA[0]+ux*18,pA[1]+uy*18),(pB[0]-ux*20,pB[1]-uy*20),INK,width=3)
mx,my=(pA[0]+pB[0])/2,(pA[1]+pB[1])/2
d.text((mx+14,my-30),"② 西南 3.25°",fill=INK,font=f_lab)
# step 2 badge on the route
bx2,by2=pA[0]+ux*L*0.35,pA[1]+uy*L*0.35
d.ellipse([bx2-17,by2-17,bx2+17,by2+17],fill=INK)
d.text((bx2-7,by2-12),"2",fill=(255,255,255),font=f_badge)
# labels
for p,lab,off,col in [(A13,"13 Mon · 鼻尖",(18,22),INK),(A14,"14 Mon · 眼",(-84,-38),INK),
                      (A16,"16 Mon · 臀/尾根",(-112,-34),INK),(A17,"17 Mon · 尾尖",(-24,18),INK),
                      (A15,"S Mon / 15 · 树基",(26,-8),ACCENT)]:
    px,py=P(*p); d.text((px+off[0],py+off[1]),lab,fill=col,font=f_lab)
for p,lab,off in [(A996,"HIP 31996 · 背",(10,-26)),(A94,"HIP 32094 · 后脚尖",(12,14)),
                  (A724,"HIP 31724",(20,-16)),(A787,"HIP 31787",(20,10))]:
    px,py=P(*p); d.text((px+off[0],py+off[1]),lab,fill=HIP,font=f_tiny)
# 1 deg den circle
px,py=P(*A15); r1=0.5*scale
# dashed circle
for i in range(0,360,12):
    a0=math.radians(i); a1=math.radians(i+7)
    d.arc([px-r1,py-r1,px+r1,py+r1],math.degrees(a0),math.degrees(a1),fill=ACCENT,width=3)
d.text((px-r1+4,py+r1+6),"1° 獾窝 · NGC 2264",fill=ACCENT,font=f_tiny)
# step 1 badge
bx,by=px,py-r1-28
d.line([(bx,by+18),(px,py-r1-2)],fill=ACCENT,width=2)
d.ellipse([bx-19,by-19,bx+19,by+19],fill=INK)
d.text((bx-8,by-14),"1",fill=(255,255,255),font=f_badge)
# step 3 badge
bx3,by3=P(0.95,0.40)
d.ellipse([bx3-17,by3-17,bx3+17,by3+17],fill=INK)
d.text((bx3-7,by3-12),"3",fill=(255,255,255),font=f_badge)
# scale bar
sx,sy=PX+40,PY+PW-56
d.line([(sx,sy),(sx+scale,sy)],fill=MID,width=4)
d.text((sx+scale/2-14,sy-26),"1°",fill=MID,font=f_tiny)
d.text((cx-8,PY+10),"N",fill=MID,font=f_lab)
d.text((PX+10,cy-10),"E",fill=MID,font=f_lab)
d.text((PX+PW-24,cy-10),"W",fill=LIGHT,font=f_tiny)

# right panel
RX=1320
d.text((RX,36),"圣诞树下的獾",fill=INK,font=f_title)
d.text((RX,92),"3 步寻星卡 · 新插画 · 5° 双筒 / 1° 望远镜",fill=GRAY,font=f_sub)
d.text((RX,126),"The Badger in Eight Stars · 3-step finder · Monoceros",fill=MID,font=f_tiny)

# locator inset
IX,IY,IW,IH=RX,166,600,300
d.rounded_rectangle([IX,IY,IX+IW,IY+IH],radius=10,fill=(252,252,253),outline=(205,205,210),width=1)
ra_lo,ra_hi=70.0,120.0; dec_lo,dec_hi=-24.0,24.0
def Q(ra_deg,dec_deg):
    return (IX+(ra_hi-ra_deg)/(ra_hi-ra_lo)*IW, IY+(dec_hi-dec_deg)/(dec_hi-dec_lo)*IH)
loc=df[(df['ra']*15>ra_lo)&(df['ra']*15<ra_hi)&(df['dec']>dec_lo)&(df['dec']<dec_hi)&(df['mag']<3.2)]
for _,r in loc.iterrows():
    x,y=Q(r['ra']*15,r['dec']); m=r['mag']; rad=max(1.4,(3.4-m)*2.6)
    d.ellipse([x-rad,y-rad,x+rad,y+rad],fill=INK)
def hipxy(h):
    r=df[df.hip==h]
    return None if len(r)==0 else Q(r.ra.iloc[0]*15,r.dec.iloc[0])
hips={'Betelgeuse':27989,'Bellatrix':25336,'Alnitak':26727,'Alnilam':26311,'Mintaka':25930,'Rigel':24436,'Saiph':27366,
      'Sirius':32349,'Procyon':37279,'Gomeisa':36188,'Mirzam':30324}
Pts={k:hipxy(v) for k,v in hips.items()}
for a,b in [('Betelgeuse','Bellatrix'),('Betelgeuse','Alnitak'),('Bellatrix','Mintaka'),
            ('Alnitak','Alnilam'),('Alnilam','Mintaka'),('Alnitak','Saiph'),('Mintaka','Rigel'),
            ('Procyon','Gomeisa'),('Sirius','Mirzam')]:
    if Pts[a] and Pts[b]: d.line([Pts[a],Pts[b]],fill=(200,200,205),width=2)
bx0,by0=Q(102.75,11.05); bx1,by1=Q(97.25,5.55)
d.rectangle([bx0,by0,bx1,by1],outline=ACCENT,width=2)
d.line([((bx0+bx1)/2,by0),((bx0+bx1)/2,by0-22)],fill=ACCENT,width=1)
d.text(((bx0+bx1)/2-52,by0-42),"麒麟座 · 5° 场",fill=ACCENT,font=f_tiny)
if Pts['Alnilam']:
    # dashed hop
    x1,y1=Pts['Alnilam']; x2,y2=(bx0+bx1)/2,by1+6; L=math.hypot(x2-x1,y2-y1)
    ux,uy=(x2-x1)/L,(y2-y1)/L; t=0
    while t<L:
        e=min(t+6,L); d.line([(x1+ux*t,y1+uy*t),(x1+ux*e,y1+uy*e)],fill=ACCENT,width=1); t=e+5
    d.text((x1-72,y1-42),"≈17°",fill=ACCENT,font=f_tiny)
def L(t,p,dx=8,dy=-8,col=GRAY):
    if p: d.text((p[0]+dx,p[1]+dy),t,fill=col,font=f_tiny)
L("Betelgeuse",Pts['Betelgeuse'],8,-16,(120,60,60))
L("Rigel",Pts['Rigel'],8,4,INK)
L("Alnilam",Pts['Alnilam'],-52,10,INK)
L("Sirius",Pts['Sirius'],8,4,INK)
L("Procyon",Pts['Procyon'],8,-16,INK)
L("Orion",Pts['Alnilam'],-30,30,MID)
d.text((IX+8,IY+IH-22),"猎户腰带向东约 17° 到 13 Mon；先找 S Mon",fill=MID,font=f_tiny)

# steps
SY=IY+IH+30
def step(n,y,head,body1,body2=None):
    d.ellipse([RX,y,RX+38,y+38],fill=INK)
    d.text((RX+13,y+6),str(n),fill=(255,255,255),font=f_badge)
    d.text((RX+54,y+4),head,fill=INK,font=f_h)
    d.text((RX+54,y+40),body1,fill=GRAY,font=f_body)
    if body2: d.text((RX+54,y+66),body2,fill=GRAY,font=f_body)
step(1,SY,"找树：S Mon（4.66）",
     "先找圣诞树星团的树基 S Mon。它在参宿四以东约 11°、",
     "南河三西北约 15°；双筒里是一颗亮星带一小群星。")
step(2,SY+112,"向西南 3.25°：13 Mon（4.47）",
     "从 S Mon 往西南（PA 218°）扫 3.25°，落到 13 Mon——",
     "视场里最亮的星之一。这是獾的鼻尖。")
step(3,SY+224,"沿八星骨架向东 3.6°",
     "14 眼 → HIP 31996 背 → 16 臀 → 17 尾尖；",
     "前腿 HIP 31724/31787，后脚尖 HIP 32094。")

# reading notes
NY=SY+350
d.rounded_rectangle([RX,NY,RX+600,NY+150],radius=10,fill=(252,252,253),outline=(205,205,210),width=1)
d.text((RX+18,NY+12),"判读要点",fill=ACCENT,font=f_h)
d.text((RX+18,NY+50),"• 先认 13（4.47），再找 14（6.44）；14 是头部最暗的锚点。",fill=GRAY,font=f_body)
d.text((RX+18,NY+76),"• 16/17 在左侧成对；HIP 31996 在背顶，HIP 32094 在后脚尖。",fill=GRAY,font=f_body)
d.text((RX+18,NY+102),"• HIP 31724/31787（6.9–7.4 等）是前腿，光害下可能先消失。",fill=GRAY,font=f_body)

# footer
d.text((RX,H-120),"实线：头/背/尾/胸 · 虚线：腿 · 黑圈：主锚点 · 紫圈：次级骨架星",fill=MID,font=f_tiny)
d.text((RX,H-92),"星等 V · 北向上、东在左 · 5° 视场；青色虚线=腿（黑白打印为灰色虚线）",fill=MID,font=f_tiny)
d.text((RX,H-64),"星表 HYG v4.1 / Gaia DR3 · 插画 DBCLS CC BY 4.0 · 提案：Night Whisper Star Party",fill=MID,font=f_tiny)
d.text((RX,H-36),"冬季 1–2 月 20:00–23:00 · 先找树，再找獾 · A5 打印版",fill=MID,font=f_tiny)
img.save(str(BASE / 'finder_card_print.png'),dpi=(242,242))
img.save(str(BASE / 'finder_card_print.pdf'),'PDF',resolution=242.0)
img.save(str(OUT) + '/finder_card_print_art.png',dpi=(242,242))
img.save(str(OUT) + '/finder_card_print_art.pdf','PDF',resolution=242.0)
print('saved')
