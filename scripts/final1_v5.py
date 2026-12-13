import os
from pathlib import Path
HYG = os.environ.get("HYG_CSV", str(Path(__file__).resolve().parent / "data" / "hyg_monoceros.csv"))
OUT = Path(__file__).resolve().parent.parent / "output"
OUT.mkdir(parents=True, exist_ok=True)
BASE = Path(__file__).resolve().parent.parent / "badger_constellation"
ASSET = Path(__file__).resolve().parent / "assets" / "badger.svg.png"
import numpy as np, pandas as pd
from PIL import Image, ImageDraw, ImageFont
r0,d0=100.246,9.883; fov=1.05
df=pd.read_csv(str(OUT) + '/gaia_mon2264.csv')
ra0,dec0=np.radians(r0),np.radians(d0)
E=np.array([-np.sin(ra0),np.cos(ra0),0.0]); N=np.array([-np.sin(dec0)*np.cos(ra0),-np.sin(dec0)*np.sin(ra0),np.cos(dec0)])
ra=np.radians(df['ra'].to_numpy()); dec=np.radians(df['dec'].to_numpy())
v=np.column_stack([np.cos(dec)*np.cos(ra),np.cos(dec)*np.sin(ra),np.sin(dec)])
xe=np.degrees(v@E); yn=np.degrees(v@N)
c=np.array([np.cos(dec0)*np.cos(ra0),np.cos(dec0)*np.sin(ra0),np.sin(dec0)])
ang=np.degrees(np.arccos(np.clip(v@c,-1,1)))
sel=(ang<fov*0.56)&(df['phot_g_mean_mag'].to_numpy()<11.4)
xe,yn,g=xe[sel],yn[sel],df['phot_g_mean_mag'].to_numpy()[sel]
S=1600; half=fov*0.5
def P(x,y): return (S/2 - x/half*S/2, S/2 - y/half*S/2)
img=Image.new("RGB",(S,S),(6,9,20)); d=ImageDraw.Draw(img)
F="/System/Library/Fonts/Supplemental/Arial Unicode.ttf"
font=ImageFont.truetype(F,36); mid=ImageFont.truetype(F,23); small=ImageFont.truetype(F,18); tiny=ImageFont.truetype(F,15)
for k in np.arange(-0.5,0.51,0.25):
    d.line([P(k,-0.6),P(k,0.6)],fill=(17,23,37),width=1); d.line([P(-0.6,k),P(0.6,k)],fill=(17,23,37),width=1)
cpx,cpy=P(0,0); rr=.5/half*S/2
d.ellipse([cpx-rr,cpy-rr,cpx+rr,cpy+rr],outline=(85,200,255),width=3)
# cone nebula narrow
cone=[(0.10,-0.10),(0.24,-0.12),(0.17,-0.40)]
ov=Image.new("RGBA",(S,S),(0,0,0,0)); od=ImageDraw.Draw(ov)
od.polygon([P(x,y) for x,y in cone],fill=(90,25,35,105),outline=(210,100,100,190))
img=Image.alpha_composite(img.convert("RGBA"),ov); d=ImageDraw.Draw(img)
# stars
for x,y,m in zip(xe,yn,g):
    px,py=P(x,y); rad=max(1.2,(12.0-m)*2.4)
    d.ellipse([px-rad*2.4,py-rad*2.4,px+rad*2.4,py+rad*2.4],fill=(20,32,54))
    d.ellipse([px-rad,py-rad,px+rad,py+rad],fill=(238,244,255))
# thin christmas tree outline around cluster (apex = cone)
tree=[(-0.20,0.16),(0.20,0.13),(0.10,-0.10)]
ov2=Image.new("RGBA",(S,S),(0,0,0,0)); od2=ImageDraw.Draw(ov2)
od2.polygon([P(x,y) for x,y in tree],fill=(40,130,85,20),outline=(90,210,145,170))
img=Image.alpha_composite(img.convert("RGBA"),ov2); d=ImageDraw.Draw(img)
# labels
def lab(t,x,y,col=(160,230,190),ft=None,dx=10,dy=8):
    px,py=P(x,y); d.text((px+dx,py+dy),t,fill=col,font=ft or tiny)
lab("15 Mon",0.03,0.0,(255,220,150),small,16,-6)
lab("树顶最亮的星",0.03,0.0,(255,220,150),tiny,16,40)
lab("锥状星云 / Cone Nebula",0.16,-0.30,(255,160,160),tiny,-10,-6)
lab("圣诞树星团 / Christmas Tree Cluster",-0.02,0.16,(120,220,165),tiny,10,-40)
# icon
def icon(d,x0,y0,sc,col=(255,190,100)):
    pts=[(0,30),(8,18),(16,10),(26,16),(55,14),(85,16),(112,8),(108,18),(88,30),
         (80,34),(82,58),(74,58),(72,36),(58,36),(50,36),(50,58),(42,58),(40,36),
         (22,34),(20,58),(12,58),(14,34),(8,36),(0,36)]
    d.polygon([(x0+px*sc,y0+py*sc) for px,py in pts],fill=col)
icon(d,150,1320,1.0)
d.text((145,1430),"獾在南方约 2° → 见 5° 图",fill=(255,200,120),font=tiny)
# title
d.text((44,30),"NGC 2264 · 圣诞树下的獾窝",fill=(240,245,255),font=font)
d.text((44,78),"The Badger's Den · 1° telescope field · Monoceros",fill=(170,185,215),font=mid)
d.text((44,112),"青色圈：1° 视场   红色：锥状星云（洞口）   绿色：圣诞树   星等 G<11.4",fill=(130,145,175),font=small)
d.text((44,S-42),"北极向上 · 东在左 · 15 Mon 与圣诞树星团是獾背上的树；锥状星云是洞口",fill=(120,135,165),font=tiny)
img.convert("RGB").save(str(OUT) + '/badger_1deg_v4.png')
print('saved',int(sel.sum()))
