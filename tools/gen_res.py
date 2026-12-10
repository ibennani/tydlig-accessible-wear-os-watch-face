# Generates the bitmap resources (bezel with shade, glow, sparkle, twinkle, weather icons)
# for the Tydlig watch face. Usage: python3 gen_res.py <output-directory>
# Requires Pillow and numpy. Output is written to watchface/res/drawable-nodpi/.
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
BLUE=(96,194,254)
def save(im,n): im.save(os.path.join(OUT,n+'.png'),optimize=True)
# ---- bezel + ticks overlay (900x900, design 450) ----
S=2; W=450*S
yy,xx=np.mgrid[0:W,0:W].astype(np.float32)
dx=(xx+0.5-W/2)/S; dy=(yy+0.5-W/2)/S; r=np.hypot(dx,dy); th=np.arctan2(dy,dx)
lt=np.cos(th-np.radians(-135)); V=np.zeros((W,W),np.float32)
def band(a,b): return (r>=a)&(r<b)
def sm(x): x=np.clip(x,0,1); return x*x*(3-2*x)
m=band(223.5,226); V[m]=-0.6
m=band(222,223.5); V[m]=(0.10+0.45*np.clip(lt,0,1))[m]
m=band(211,222); t=(r-211)/11; bul=np.sin(np.pi*t); V[m]=(0.10+0.30*lt*(0.6+0.4*bul)+0.06*bul)[m]
m=band(206,211); t=(211-r)/5; V[m]=(-0.38*lt-0.10*t)[m]
m=band(199.5,206); V[m]=(-0.55+0.08*np.cos(np.pi*(r-202.75)/6.5))[m]
m=band(196,199.5); V[m]=(-0.15+0.35*lt)[m]
m=band(140,196); t=sm((196-r)/(10+22*np.clip(lt,0,1))); V[m]=(np.where(lt>0,-0.55*lt,0.05*(-lt))*(1-t))[m]
A=np.clip(np.abs(V),0,1); rgb=np.where(V[...,None]>0,255,0).astype(np.uint8)*np.ones((1,1,3),np.uint8)
bz=Image.fromarray(np.dstack([rgb,(A*255).astype(np.uint8)]),'RGBA')
# soften band edges slightly
bz=bz.filter(ImageFilter.GaussianBlur(0.6))
tk=Image.new('RGBA',(W*2,W*2),(0,0,0,0)); d=ImageDraw.Draw(tk); c=W
for i in range(60):
    a=math.radians(i*6-90); big=i%5==0; r1=190*S*2; r0=r1-(12 if big else 7)*S*2
    d.line([c+r0*math.cos(a),c+r0*math.sin(a),c+r1*math.cos(a),c+r1*math.sin(a)],fill=(255,255,255,170) if big else (255,255,255,95),width=int((3.6 if big else 1.8)*S*2))
tk=tk.resize((W,W),Image.LANCZOS)
bezel=Image.alpha_composite(bz,tk)
# ---- vertical shade, baked into the bezel ----
# The shade used to be its own full-screen layer under the bezel. Both are static
# overlays on the background colour, so they are merged into one image (one full-screen
# layer less to draw each frame). The result is stored at 480 px, the largest round
# Wear OS screen, instead of 900 px: about a quarter of the texture memory, same look.
D=480
sh=Image.new('RGBA',(8,450))
for y in range(450):
    for x in range(8): sh.putpixel((x,y),(0,0,0,int(178*y/449)))
save(Image.alpha_composite(sh.resize((D,D),Image.BILINEAR),bezel.resize((D,D),Image.LANCZOS)),'bezel')
# ---- spark parts ----
def glow(n,col,a):
    s=n*4; im=Image.new('RGBA',(s,s),(0,0,0,0)); ImageDraw.Draw(im).ellipse([s*0.3,s*0.3,s*0.7,s*0.7],fill=col+(a,))
    return im.filter(ImageFilter.GaussianBlur(s*0.12)).resize((n,n),Image.LANCZOS)
save(glow(104,(255,214,120),220),'glow')
def star(n):
    s=n*4; im=Image.new('RGBA',(s,s),(0,0,0,0)); d=ImageDraw.Draw(im); c=s/2
    for k,rot in [(0.48,0),(0.26,45)]:
        for t in (0,90):
            r2=math.radians(rot+t); dx,dy=math.cos(r2)*s*k,math.sin(r2)*s*k
            d.polygon([(c-dx,c-dy),(c+dy*0.07,c-dx*0.07),(c+dx,c+dy),(c-dy*0.07,c+dx*0.07)],fill=(255,248,220,255))
    d.ellipse([c-s*0.07,c-s*0.07,c+s*0.07,c+s*0.07],fill=(255,255,255,255))
    return im.resize((n,n),Image.LANCZOS)
save(star(72),'star')
for n,col in [('dot_w',(255,255,255)),('dot_g',(255,210,110)),('dot_y',(255,232,150)),('dot_b',(200,235,255))]:
    s=64; im=Image.new('RGBA',(s,s),(0,0,0,0)); ImageDraw.Draw(im).ellipse([8,8,56,56],fill=col+(255,)); save(im.filter(ImageFilter.GaussianBlur(3)).resize((16,16),Image.LANCZOS),n)
tw=Image.new('RGBA',(128,128),(0,0,0,0)); d=ImageDraw.Draw(tw)
d.line([10,64,118,64],fill=(255,240,200,255),width=6); d.line([64,10,64,118],fill=(255,240,200,255),width=6); d.ellipse([52,52,76,76],fill=(255,255,255,255))
save(tw.resize((32,32),Image.LANCZOS),'twinkle')
# ---- weather icons (96 px) ----
def cloud(d,x,y,s,fill,shade):
    for (ddx,ddy,rr) in [(-0.28,0.08,0.24),(0.02,-0.08,0.32),(0.3,0.08,0.24)]:
        d.ellipse([x+(ddx-rr)*s,y+(ddy-rr)*s,x+(ddx+rr)*s,y+(ddy+rr)*s],fill=fill)
    d.rounded_rectangle([x-0.52*s,y+0.02*s,x+0.54*s,y+0.32*s],radius=0.15*s,fill=fill)
    d.rounded_rectangle([x-0.45*s,y+0.22*s,x+0.47*s,y+0.32*s],radius=0.05*s,fill=shade)
def sun(d,x,y,s):
    for i in range(8):
        a=math.radians(i*45); d.line([x+math.cos(a)*0.36*s,y+math.sin(a)*0.36*s,x+math.cos(a)*0.48*s,y+math.sin(a)*0.48*s],fill=(255,170,60),width=int(0.08*s))
    d.ellipse([x-0.27*s,y-0.27*s,x+0.27*s,y+0.27*s],fill=(255,196,60)); d.ellipse([x-0.17*s,y-0.2*s,x+0.1*s,y+0.05*s],fill=(255,222,120))
def moon(d,c,s,sc=1.0,ox=0,oy=0):
    R=0.32*sc; cx,cy=c+ox*s,c+oy*s
    d.ellipse([cx-R*s,cy-R*s,cx+R*s,cy+R*s],fill=(255,226,140,255)); d.ellipse([cx-(R*0.5)*s,cy-(R*1.3)*s,cx+(R*1.3)*s,cy+(R*0.5)*s],fill=(0,0,0,0))
def icon(kind,size=96):
    s=size*4; im=Image.new('RGBA',(s,s),(0,0,0,0)); d=ImageDraw.Draw(im); c=s/2
    CW=(236,242,250); CS=(170,186,210); CD=(150,160,180); CDS=(110,120,140)
    if kind=='sun': sun(d,c,c,s*0.95)
    elif kind=='moon':
        moon(d,c,s)
        for (x,y,rr) in [(0.78,0.22,0.03),(0.7,0.62,0.02)]: d.ellipse([x*s-rr*s,y*s-rr*s,x*s+rr*s,y*s+rr*s],fill=(255,240,190))
    elif kind=='partly_cloudy': sun(d,c-0.14*s,c-0.14*s,s*0.7); cloud(d,c+0.08*s,c+0.08*s,s*0.72,CW,CS)
    elif kind=='partly_cloudy_night':
        mm=Image.new('RGBA',(s,s),(0,0,0,0)); moon(ImageDraw.Draw(mm),c,s,0.8,-0.14,-0.16); im.alpha_composite(mm); d=ImageDraw.Draw(im); cloud(d,c+0.08*s,c+0.1*s,s*0.72,(205,214,230),(150,164,188))
    elif kind=='cloudy': cloud(d,c+0.12*s,c-0.14*s,s*0.55,CD,CDS); cloud(d,c-0.04*s,c+0.04*s,s*0.8,CW,CS)
    elif kind in('rain','snow','thunder','sleet'):
        cloud(d,c,c-0.14*s,s*0.82,(200,210,226) if kind!='thunder' else (150,156,176),(150,164,188) if kind!='thunder' else (110,116,136))
        if kind in('rain','sleet'):
            for i,(x,y) in enumerate([(0.3,0.68),(0.5,0.75),(0.7,0.68)]):
                if kind=='sleet' and i==1: continue
                d.ellipse([x*s-0.045*s,y*s-0.02*s,x*s+0.045*s,y*s+0.08*s],fill=BLUE); d.polygon([(x*s-0.04*s,y*s+0.02*s),(x*s+0.04*s,y*s+0.02*s),(x*s,y*s-0.07*s)],fill=BLUE)
        if kind in('snow','sleet'):
            pts=[(0.3,0.72),(0.5,0.8),(0.7,0.72)] if kind=='snow' else [(0.5,0.76)]
            for (x,y) in pts:
                for a in (0,60,120): rr=math.radians(a); d.line([x*s-math.cos(rr)*0.06*s,y*s-math.sin(rr)*0.06*s,x*s+math.cos(rr)*0.06*s,y*s+math.sin(rr)*0.06*s],fill=(255,255,255),width=int(0.025*s))
        if kind=='thunder': d.polygon([(0.52*s,0.52*s),(0.38*s,0.74*s),(0.5*s,0.74*s),(0.42*s,0.95*s),(0.66*s,0.66*s),(0.53*s,0.66*s),(0.62*s,0.52*s)],fill=(255,206,64))
    elif kind=='fog':
        cloud(d,c,c-0.18*s,s*0.7,(200,210,226),(160,172,194))
        for i,y in enumerate((0.62,0.74,0.86)): d.rounded_rectangle([(0.14+0.06*i)*s,y*s,(0.86-0.04*i)*s,(y+0.06)*s],radius=0.03*s,fill=(190,200,216))
    return im.resize((size,size),Image.LANCZOS)
for k in ['sun','moon','partly_cloudy','partly_cloudy_night','cloudy','rain','snow','sleet','thunder','fog']:
    save(icon(k),'w_'+k)
print('klart')
