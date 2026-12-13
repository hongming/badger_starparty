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

W,H=2000,1414
BG=(7,11,22); PANEL=(9,14,28); STAR=(235,242,255)
AMBER=(255,196,107); CYAN=(111,211,255); TEXT=(232,238,248); SUB=(150,166,196)
img=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(img)
F="/System/Library/Fonts/Supplemental/Arial Unicode.ttf"
def ft(sz): return ImageFont.truetype(F,sz)
f_title=ft(46); f_sub=ft(24); f_h=ft(27); f_body=ft(19); f_lab=ft(17); f_tiny=ft(14); f_badge=ft(22)

# main panel
PX,PY,PW=40,140,1240
cx,cy=PX+PW/2, PY+PW/2
half_deg=2.95; scale=(PW/2)/half_deg
def P(x,y): return (cx - x*scale, cy - y*scale)
d.rounded_rectangle([PX-2,PY-2,PX+PW+2,PY+PW+2],radius=18,fill=PANEL,outline=(28,38,60),width=2)
for k in range(-2,3):
    if k==0: continue
    d.line([P(k,-2.5),P(k,2.5)],fill=(18,26,44),width=1)
    d.line([P(-2.5,k),P(2.5,k)],fill=(18,26,44),width=1)
r5=2.5*scale
d.ellipse([cx-r5,cy-r5,cx+r5,cy+r5],outline=(58,78,112),width=2)
d.text((cx-r5+6,cy-r5+8),"5° 双筒视场",fill=(90,110,146),font=f_tiny)
for x,y,m in zip(xe,yn,g):
    px,py=P(x,y); rad=max(1.2,(9.6-m)*2.0)
    d.ellipse([px-rad*2.3,py-rad*2.3,px+rad*2.3,py+rad*2.3],fill=(18,26,44))
    d.ellipse([px-rad,py-rad,px+rad,py+rad],fill=STAR)

def dashed(p1,p2,fill,width=3,dash=12,gap=8):
    x1,y1=p1; x2,y2=p2; L=math.hypot(x2-x1,y2-y1)
    if L==0: return
    ux,uy=(x2-x1)/L,(y2-y1)/L; t=0
    while t<L:
        e=min(t+dash,L)
        d.line([(x1+ux*t,y1+uy*t),(x1+ux*e,y1+uy*e)],fill=fill,width=width)
        t=e+gap
def arrow(p1,p2,fill,width=3,head=16,dash=12,gap=8):
    x1,y1=p1; x2,y2=p2; L=math.hypot(x2-x1,y2-y1)
    if L==0: return
    ux,uy=(x2-x1)/L,(y2-y1)/L
    dashed((x1,y1),(x2-ux*head,y2-uy*head),fill,width,dash,gap)
    bx,by=x2-ux*head,y2-uy*head; px,py=-uy,ux
    d.polygon([(x2,y2),(bx+px*head*0.55,by+py*head*0.55),(bx-px*head*0.55,by-py*head*0.55)],fill=fill)

# step 2 arrow S Mon -> 13
pA=P(*A15); pB=P(*A13)
ux,uy=pB[0]-pA[0],pB[1]-pA[1]; L=math.hypot(ux,uy); ux,uy=ux/L,uy/L
arrow((pA[0]+ux*18,pA[1]+uy*18),(pB[0]-ux*20,pB[1]-uy*20),AMBER,width=3)
mx,my=(pA[0]+pB[0])/2,(pA[1]+pB[1])/2
d.text((mx+14,my-30),"② 西南 3.25°",fill=AMBER,font=f_lab)
# step 3 chain 13->14->16->17
p13,p14,p16,p17=P(*A13),P(*A14),P(*A16),P(*A17)
for a,b in [(p13,p14),(p14,p16),(p16,p17)]:
    dashed(a,b,AMBER,width=2,dash=8,gap=7)
# arrowhead at 17
ux,uy=p17[0]-p16[0],p17[1]-p16[1]; L=math.hypot(ux,uy); ux,uy=ux/L,uy/L
bx,by=p17[0]-ux*18,p17[1]-uy*18; px,py=-uy,ux
d.polygon([(p17[0]-ux*4,p17[1]-uy*4),(bx+px*9,by+py*9),(bx-px*9,by-py*9)],fill=AMBER)
mx,my=(p13[0]+p14[0])/2,(p13[1]+p14[1])/2
d.text((mx-30,my+18),"③ 3.6°",fill=AMBER,font=f_lab)
# rings + labels
for p,lab,off in [(A13,"13 Mon · 鼻尖",(18,26)),(A14,"14 Mon · 眼",(-92,-40)),(A16,"16 Mon · 臀",(-6,-44)),
                  (A17,"17 Mon · 尾",(-20,22)),(A15,"S Mon / 15 · 树基",(26,-8))]:
    px,py=P(*p); col=CYAN if p is A15 else AMBER
    d.ellipse([px-15,py-15,px+15,py+15],outline=col,width=2)
    d.text((px+off[0],py+off[1]),lab,fill=col,font=f_lab)
# 1 deg circle at S Mon
px,py=P(*A15); r1=0.5*scale
d.ellipse([px-r1,py-r1,px+r1,py+r1],outline=CYAN,width=2)
d.text((px-r1+4,py+r1+6),"1° 獾窝 · NGC 2264",fill=CYAN,font=f_tiny)
# step 1 badge above S Mon
bx,by=px,py-r1-28
d.line([(bx,by+18),(px,py-r1-2)],fill=AMBER,width=2)
d.ellipse([bx-19,by-19,bx+19,by+19],fill=AMBER)
d.text((bx-8,by-14),"1",fill=(20,26,40),font=f_badge)
# scale bar
sx,sy=PX+40,PY+PW-56
d.line([(sx,sy),(sx+scale,sy)],fill=(150,170,205),width=4)
d.text((sx+scale/2-14,sy-26),"1°",fill=(150,170,205),font=f_tiny)
d.text((cx-8,PY+10),"N",fill=(120,140,176),font=f_lab)
d.text((PX+10,cy-10),"E",fill=(120,140,176),font=f_lab)
d.text((PX+PW-24,cy-10),"W",fill=(90,106,136),font=f_tiny)

# right panel
RX=1320
d.text((RX,36),"圣诞树下的獾",fill=TEXT,font=f_title)
d.text((RX,92),"3 步寻星卡 · 5° 双筒 / 1° 望远镜",fill=SUB,font=f_sub)
d.text((RX,126),"The Badger Beneath the Christmas Tree · Monoceros",fill=(120,138,172),font=f_tiny)

# locator inset
IX,IY,IW,IH=RX,166,600,300
d.rounded_rectangle([IX,IY,IX+IW,IY+IH],radius=10,fill=(8,12,24),outline=(30,42,66),width=1)
ra_lo,ra_hi=70.0,120.0; dec_lo,dec_hi=-24.0,24.0
def Q(ra_deg,dec_deg):
    return (IX+(ra_hi-ra_deg)/(ra_hi-ra_lo)*IW, IY+(dec_hi-dec_deg)/(dec_hi-dec_lo)*IH)
loc=df[(df['ra']*15>ra_lo)&(df['ra']*15<ra_hi)&(df['dec']>dec_lo)&(df['dec']<dec_hi)&(df['mag']<3.2)]
for _,r in loc.iterrows():
    x,y=Q(r['ra']*15,r['dec']); m=r['mag']; rad=max(1.4,(3.4-m)*2.6)
    d.ellipse([x-rad,y-rad,x+rad,y+rad],fill=STAR)
def hipxy(h):
    r=df[df.hip==h]
    return None if len(r)==0 else Q(r.ra.iloc[0]*15,r.dec.iloc[0])
hips={'Betelgeuse':27989,'Bellatrix':25336,'Alnitak':26727,'Alnilam':26311,'Mintaka':25930,'Rigel':24436,'Saiph':27366,
      'Sirius':32349,'Procyon':37279,'Gomeisa':36188,'Mirzam':30324}
Pts={k:hipxy(v) for k,v in hips.items()}
for a,b in [('Betelgeuse','Bellatrix'),('Betelgeuse','Alnitak'),('Bellatrix','Mintaka'),
            ('Alnitak','Alnilam'),('Alnilam','Mintaka'),('Alnitak','Saiph'),('Mintaka','Rigel'),
            ('Procyon','Gomeisa'),('Sirius','Mirzam')]:
    if Pts[a] and Pts[b]: d.line([Pts[a],Pts[b]],fill=(44,62,94),width=2)
# target box and label
bx0,by0=Q(102.75,11.05); bx1,by1=Q(97.25,5.55)
d.rectangle([bx0,by0,bx1,by1],outline=(255,120,96),width=2)
d.line([((bx0+bx1)/2,by0),((bx0+bx1)/2,by0-22)],fill=(255,120,96),width=1)
d.text(((bx0+bx1)/2-52,by0-42),"麒麟座 · 5° 场",fill=(255,150,120),font=f_tiny)
# dashed hop from belt to target
if Pts['Alnilam']:
    dashed(Pts['Alnilam'],((bx0+bx1)/2,by1+6),(255,130,100),width=1,dash=5,gap=5)
    d.text((Pts['Alnilam'][0]-72,Pts['Alnilam'][1]-42),"≈17°",fill=(255,150,120),font=f_tiny)
def L(t,p,dx=8,dy=-8,col=(160,178,210)):
    if p: d.text((p[0]+dx,p[1]+dy),t,fill=col,font=f_tiny)
L("Betelgeuse",Pts['Betelgeuse'],8,-16,(255,200,150))
L("Rigel",Pts['Rigel'],8,4,(200,215,245))
L("Alnilam",Pts['Alnilam'],-52,10,(200,215,245))
L("Sirius",Pts['Sirius'],8,4,(200,215,245))
L("Procyon",Pts['Procyon'],8,-16,(200,215,245))
L("Orion",Pts['Alnilam'],-30,30,(120,140,176))
d.text((IX+8,IY+IH-22),"猎户腰带向东约 17° 到 13 Mon；先找 S Mon",fill=(110,128,160),font=f_tiny)

# steps
SY=IY+IH+30
def step(n,y,head,body1,body2=None):
    d.ellipse([RX,y,RX+38,y+38],fill=AMBER)
    d.text((RX+13,y+6),str(n),fill=(20,26,40),font=f_badge)
    d.text((RX+54,y+4),head,fill=TEXT,font=f_h)
    d.text((RX+54,y+40),body1,fill=SUB,font=f_body)
    if body2: d.text((RX+54,y+66),body2,fill=SUB,font=f_body)
step(1,SY,"找树：S Mon（4.66）",
     "先找圣诞树星团的树基 S Mon。它在参宿四以东约 11°、",
     "南河三西北约 15°；双筒里是一颗亮星带一小群星。")
step(2,SY+112,"向西南 3.25°：13 Mon（4.47）",
     "从 S Mon 往西南（PA 218°）扫 3.25°，落到 13 Mon——",
     "视场里最亮的星之一。这是獾的鼻尖。")
step(3,SY+224,"沿身体向东 3.6°：臀与尾",
     "14 Mon（6.44）在鼻后 0.5°，是眼睛；16 Mon（5.92）",
     "是上臀；17 Mon（4.77）是尾根。整只獾横跨约 3.6°。")

# reading notes box
NY=SY+350
d.rounded_rectangle([RX,NY,RX+600,NY+150],radius=10,fill=(9,14,28),outline=(30,42,66),width=1)
d.text((RX+18,NY+12),"判读要点",fill=CYAN,font=f_h)
d.text((RX+18,NY+52),"• 14 Mon 是全场最暗的锚点（6.44），先认 13，再找 14。",fill=SUB,font=f_body)
d.text((RX+18,NY+80),"• 16 在上、17 在下，相距 0.58°；它们成对出现在左侧。",fill=SUB,font=f_body)
d.text((RX+18,NY+108),"• 真实星场比卡片密；以亮星为锚，不要数暗星。",fill=SUB,font=f_body)

# footer
d.text((RX,H-92),"星等 V · 北向上、东在左 · 橙色圈：四颗锚点 · 青色圈：1° 獾窝",fill=(100,118,150),font=f_tiny)
d.text((RX,H-64),"星表 HYG v4.1 / Gaia DR3 · 星象提案：Night Whisper Star Party",fill=(100,118,150),font=f_tiny)
d.text((RX,H-36),"冬季 1–2 月 20:00–23:00 · 先找树，再找獾；本卡未使用动物插画",fill=(100,118,150),font=f_tiny)
img.save(str(OUT) + '/finder_card_final.png')
print('saved')
