
# Forge FX batch 3 toolkit: procedural pixel FX on an art-pixel grid (pixel_scale 2).
import sys, json, math, os
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0,'/workspace/fx-work')
from fxpipe import PAL, hex2rgb, write_effect
# extra ramps for batch 3 (documented in study/element-palettes.md)
PAL.update({
 'nova':  ['#0a2a30','#13706e','#3ec6c2','#9ff0e6','#f0fffc'],
 'rift':  ['#2a0610','#7a1424','#e23d4a','#ff8a7a','#ffe0d8','#ffffff'],
 'pearl': ['#2a1f48','#6a5aa8','#b9a6e8','#e6dcff','#f3ecff','#ffffff'],
 'silver':['#2a3040','#5a6478','#c5cedb','#f0f4fa'],
 'ash':   ['#2a2630','#4a4450','#7a7480','#a8a2ac'],
})
R={k:[hex2rgb(h) for h in v] for k,v in PAL.items()}
REPO='/workspace/Veilforge-Attacks'
TAU=2*np.pi

def blank(h,w): return np.zeros((h,w,4),np.uint8)
def px(img,x,y,c):
    x=int(round(x)); y=int(round(y))
    if 0<=y<img.shape[0] and 0<=x<img.shape[1]:
        img[y,x,:3]=c; img[y,x,3]=255
def paint(img,F,ramp,thr=None,mask=None):
    """quantise field F (0..1) into ramp steps; thr = lower bounds for each step"""
    n=len(ramp)
    if thr is None: thr=[0.08+i*(0.9/n) for i in range(n)]
    lv=np.digitize(F,thr)
    for L in range(1,n+1):
        m=lv==L
        if mask is not None: m&=mask
        img[m,:3]=ramp[L-1]; img[m,3]=255
    return img
def grid(h,w):
    yy,xx=np.mgrid[0:h,0:w].astype(float); return yy,xx
def ring_field(yy,xx,cx,cy,r,w,sq=1.0):
    d=np.sqrt((xx-cx)**2+((yy-cy)/sq)**2)
    return np.clip(1-np.abs(d-r)/max(w,0.5),0,1)
def disc_field(yy,xx,cx,cy,r,sq=1.0):
    d=np.sqrt((xx-cx)**2+((yy-cy)/sq)**2)
    return np.clip(1-d/max(r,0.5),0,1)
def rays_field(yy,xx,cx,cy,n,r0,r1,width,rot=0.0,taper=True):
    dx=xx-cx; dy=yy-cy; d=np.sqrt(dx*dx+dy*dy)+1e-6
    a=np.arctan2(dy,dx)-rot
    seg=TAU/n; da=np.abs(((a+seg/2)%seg)-seg/2)
    perp=da*d
    u=np.clip((d-r0)/max(r1-r0,1),0,1)
    wid=width*(1-u if taper else 1)+0.4
    inside=(d>=r0)&(d<=r1)
    return np.where(inside,np.clip(1-perp/wid,0,1)*(1-0.5*u),0)
def sparkle(img,x,y,s,ramp):
    """4-point star: white core, arms fade through the ramp. s = arm length"""
    x=int(round(x)); y=int(round(y)); n=len(ramp)
    for k in range(1,s+1):
        c=ramp[max(0,n-1-int(k*(n-1)/max(s,1)))] if s>1 else ramp[-2]
        for dx,dy in ((k,0),(-k,0),(0,k),(0,-k)): px(img,x+dx,y+dy,c)
    if s>=3:
        for dx,dy in ((1,1),(-1,1),(1,-1),(-1,-1)): px(img,x+dx,y+dy,ramp[-3])
    px(img,x,y,ramp[-1])
def poly_mask(h,w,pts):
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).polygon([tuple(p) for p in pts],fill=255)
    return np.asarray(m)>0
def erode(m):
    e=m.copy()
    e[1:]&=m[:-1]; e[:-1]&=m[1:]; e[:,1:]&=m[:,:-1]; e[:,:-1]&=m[:,1:]
    e[0]=False; e[-1]=False; e[:,0]=False; e[:,-1]=False
    return e
def bevel(img,mask,ramp,order=None):
    """fill a mask: outer pixel = darkest step, then step inward (lighter toward the middle)"""
    order=order or list(range(len(ramp)))
    m=mask.copy(); i=0
    while m.any():
        c=ramp[order[min(i,len(order)-1)]]
        ring=m&~erode(m)
        img[ring,:3]=c; img[ring,3]=255
        m=erode(m); i+=1
    return img
def star_pts(cx,cy,r,ri,rot,n=5):
    pts=[]
    for i in range(2*n):
        a=rot-np.pi/2+i*np.pi/n; rr=r if i%2==0 else ri
        pts.append((cx+rr*np.cos(a),cy+rr*np.sin(a)))
    return pts
def clean_isolated(img,keep_bright=True):
    a=img[...,3]>0
    nb=np.zeros_like(a,dtype=int)
    for dy in (-1,0,1):
        for dx in (-1,0,1):
            if dx or dy: nb+=np.roll(np.roll(a,dy,0),dx,1)
    return img
def edge_count(c):
    a=c[...,3]>0; return int(a[0].sum()+a[-1].sum()+a[:,0].sum()+a[:,-1].sum())
def finish(spec,cells,anchor,outdir,extra):
    m=write_effect(spec,cells,anchor,outdir,k=2)
    m.update(extra)
    order=['id','skill_name','chant','category','layer','element','palette','sheet','sheet_1x','layout','frames','cell','cell_1x','pixel_scale','fps','duration_ms','loop','loop_start','anchor','sync','tile','edge_ok','emitter','sfx_hint','facing','flip_x_for_left','blend','game_hooks','fits','source','notes']
    out={k:m[k] for k in order if k in m}
    for k in m:
        if k not in out: out[k]=m[k]
    json.dump(out,open(outdir+'/meta.json','w'),indent=2)
    return out
# battle backdrop replica (src/components/veil/battle.tsx l.289-295), art-pixel scale
def battle_bg(w,h):
    yy,xx=grid(h,w)
    base=np.array([0x12,0x10,0x0e],float)
    glow=np.array([0x3a,0x2a,0x18],float)
    g=np.clip(1-np.sqrt(((xx-w/2)/(w*0.6))**2+(yy/(h*0.58))**2),0,1)
    img=base+(glow-base)*g[...,None]
    img[yy>h*0.78]=[0x2a,0x24,0x1c]
    img[(yy>h*0.775)&(yy<h*0.78+1)]=[0xe6,0xd3,0xae]
    ridge=h*0.70-8*np.abs(np.sin(xx/13.0))-5*np.abs(np.sin(xx/7.3+1))
    img[(yy>ridge)&(yy<=h*0.775)]=[0x1a,0x16,0x12]
    d=np.sqrt((xx-w*0.85)**2+(yy-h*0.12)**2)
    img[d<5]=img[d<5]*0.75+np.array([0xe8,0xc5,0x6b])*0.25
    return Image.fromarray(img.astype(np.uint8),'RGB')
def overlay_gif(cells,bg,fps,path,k=2,tiles=(1,1)):
    ims=[]
    W,H=bg.size
    for c in cells:
        ch,cw=c.shape[:2]
        layer=Image.new('RGBA',(W,H),(0,0,0,0))
        t=Image.fromarray(c,'RGBA')
        for ty in range(0,H,ch):
            for tx in range(0,W,cw): layer.paste(t,(tx,ty))
        f=bg.convert('RGBA'); f.alpha_composite(layer)
        ims.append(f.resize((W*k,H*k),Image.NEAREST).convert('RGB').convert('P',palette=Image.ADAPTIVE,colors=255))
    ims[0].save(path,save_all=True,append_images=ims[1:],duration=int(round(1000/fps)),loop=0,disposal=1)
