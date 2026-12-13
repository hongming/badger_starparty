import os
from pathlib import Path
HYG = os.environ.get("HYG_CSV", str(Path(__file__).resolve().parent / "data" / "hyg_monoceros.csv"))
OUT = Path(__file__).resolve().parent.parent / "output"
OUT.mkdir(parents=True, exist_ok=True)
BASE = Path(__file__).resolve().parent.parent / "badger_constellation"
ASSET = Path(__file__).resolve().parent / "assets" / "badger.svg.png"
import numpy as np, pandas as pd
from PIL import Image, ImageDraw, ImageFont

r0,d0=100.00,8.80; fov=5.2
df=pd.read_csv(HYG, usecols=['proper','bf','ra','dec','mag','con'])
df=df[(df['ra'].notna())&(df['mag']<9.0)&(df['ra']!=0)]
ra0,dec0=np.radians(r0),np.radians(d0)
E=np.array([-np.sin(ra0),np.cos(ra0),0.0]); N=np.array([-np.sin(dec0)*np.cos(ra0),-np.sin(dec0)*np.sin(ra0),np.cos(dec0)])
ra=np.radians(df['ra']*15); dec=np.radians(df['dec'])
v=np.column_stack([np.cos(dec)*np.cos(ra),np.cos(dec)*np.sin(ra),np.sin(dec)])
c=np.array([np.cos(dec0)*np.cos(ra0),np.cos(dec0)*np.sin(ra0),np.sin(dec0)])
ang=np.degrees(np.arccos(np.clip(v@c,-1,1)))
xe,yn=np.degrees(v@E),np.degrees(v@N)
sel=ang<fov*0.60
xe,yn,g=xe[sel],yn[sel],df['mag'].to_numpy()[sel]
S=1800; half=fov*0.52
def P(x,y): return (float(S/2 - x/half*S/2), float(S/2 - y/half*S/2))

A13=(-1.759,-1.463); A14=(-1.295,-1.225); A15=(0.241,1.096)
A16=(1.617,-0.209); A17=(1.814,-0.758)
A94=(0.567,-1.402); A724=(-0.450,-1.650); A787=(-0.300,-1.900); A996=(0.290,0.180)
pts={k:P(*v_) for k,v_ in [('13',A13),('14',A14),('16',A16),('17',A17),('94',A94),('724',A724),('787',A787),('996',A996)]}

img=Image.new("RGB",(S,S),(6,9,20)); d=ImageDraw.Draw(img)
F="/System/Library/Fonts/Supplemental/Arial Unicode.ttf"
font=ImageFont.truetype(F,34); mid=ImageFont.truetype(F,22); small=ImageFont.truetype(F,17); tiny=ImageFont.truetype(F,14)
for k in range(-3,4):
    d.line([P(k,-3.2),P(k,3.2)],fill=(17,23,37),width=1); d.line([P(-3.2,k),P(3.2,k)],fill=(17,23,37),width=1)
cpx,cpy=P(0,0); rr5=2.5/half*S/2
d.ellipse([cpx-rr5,cpy-rr5,cpx+rr5,cpy+rr5],outline=(52,66,100),width=2)
for x,y,m in zip(xe,yn,g):
    px,py=P(x,y); rad=max(1.4,(8.6-m)*3.1)
    d.ellipse([px-rad*2.4,py-rad*2.4,px+rad*2.4,py+rad*2.4],fill=(23,35,58))
    d.ellipse([px-rad,py-rad,px+rad,py+rad],fill=(240,246,255))

def chain(keys,col=(255,214,150),glow=(90,70,34),w=3):
    for a,b in zip(keys[:-1],keys[1:]):
        d.line([pts[a],pts[b]],fill=glow,width=w+5)
    for a,b in zip(keys[:-1],keys[1:]):
        d.line([pts[a],pts[b]],fill=col,width=w)
chain(['13','14','996','16','17'])          # spine / head / tail
chain(['14','724','787'],col=(150,220,255),glow=(30,60,80))  # right front leg
chain(['16','94'],col=(150,220,255),glow=(30,60,80))         # right hind leg
chain(['13','724'],col=(255,214,150),glow=(90,70,34),w=2)     # chest/neck

# anchor rings
for k in ['13','14','16','17']:
    px,py=pts[k]; d.ellipse([px-15,py-15,px+15,py+15],outline=(255,205,110),width=2)
for k in ['94','724','787','996']:
    px,py=pts[k]; d.ellipse([px-11,py-11,px+11,py+11],outline=(200,160,255),width=2)
# labels
labs=[("13 · 鼻尖",'13',(16,22),(255,220,160)),
      ("14 · 眼",'14',(-70,-34),(255,220,160)),
      ("HIP 31996 · 背",'996',(10,-24),(210,180,255)),
      ("16 · 臀/尾根",'16',(-96,-30),(255,220,160)),
      ("17 · 尾尖",'17',(-20,18),(255,220,160)),
      ("HIP 32094 · 右后脚尖",'94',(12,12),(210,180,255)),
      ("HIP 31724",'724',(-96,-8),(210,180,255)),
      ("HIP 31787",'787',(-96,12),(210,180,255))]
for t,k,off,col in labs:
    px,py=pts[k]; d.text((px+off[0],py+off[1]),t,fill=col,font=tiny)
# 1 deg circle
cx,cy=P(*A15); rr=.5/half*S/2
d.ellipse([cx-rr,cy-rr,cx+rr,cy+rr],outline=(85,200,255),width=2)
d.text((cx+rr*.7,cy-rr*1.2),"1° 望远镜视场",fill=(115,212,255),font=small)
d.text((cx-60,cy+rr+10),"NGC 2264 圣诞树星团 · 獾窝",fill=(115,212,255),font=small)
# titles
d.text((44,28),"独角兽座 · 八星獾骨架",fill=(240,245,255),font=font)
d.text((44,74),"The Badger in Eight Stars · Monoceros",fill=(170,185,215),font=mid)
d.text((44,106),"纯连线骨架：13→14→HIP31996→16→17（头/背/臀/尾）；13/14→HIP31724→HIP31787（胸/前腿）；16→HIP32094（后腿）",fill=(130,145,175),font=small)
d.text((44,S-40),"北极向上 · 东在左 · 金色：头/背/尾/胸 · 青色：腿 · 橙圈：四颗主锚点 · 紫圈：次级骨架星",fill=(110,125,155),font=tiny)
img.save(str(OUT) + '/badger_skeleton_final2.png')

# blind version: stars + lines only, no text/rings
B=1400; bh=3.0
def Q(x,y): return (float(B/2 - x/bh*B/2), float(B/2 - y/bh*B/2))
im2=Image.new("RGB",(B,B),(6,9,20)); d2=ImageDraw.Draw(im2)
for x,y,m in zip(xe,yn,g):
    if abs(x)>bh or abs(y)>bh: continue
    px,py=Q(x,y); rad=max(1.2,(8.8-m)*2.8)
    d2.ellipse([px-rad*2.2,py-rad*2.2,px+rad*2.2,py+rad*2.2],fill=(20,30,50))
    d2.ellipse([px-rad,py-rad,px+rad,py+rad],fill=(240,246,255))
qpts={k:Q(*v_) for k,v_ in [('13',A13),('14',A14),('16',A16),('17',A17),('94',A94),('724',A724),('787',A787),('996',A996)]}
def chain2(keys,col=(255,214,150),w=3):
    for a,b in zip(keys[:-1],keys[1:]): d2.line([qpts[a],qpts[b]],fill=col,width=w)
chain2(['13','14','996','16','17'])
chain2(['14','724','787'],(150,220,255))
chain2(['16','94'],(150,220,255))
im2.save(str(OUT) + '/badger_skeleton_blind_final2.png')
print('saved')
