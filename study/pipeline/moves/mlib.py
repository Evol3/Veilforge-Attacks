# Forge FX MOVES.md gap toolkit (2026-12-17). Procedural pixel FX on the art-pixel grid, pixel_scale 2.
import sys, json, math, os
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0,'/workspace/fx-work'); sys.path.insert(0,'/workspace/fx-work/batch3')
from b3lib import *          # PAL, R, blank, px, paint, grid, ring_field, disc_field, rays_field, sparkle, poly_mask, erode, bevel, star_pts, finish, battle_bg, overlay_gif
from fxpipe import hex2rgb
EXTRA={
 'ruby':    ['#2e0610','#7a0e22','#c81830','#ff4050','#ff9a9a','#fff0f0'],
 'magenta': ['#2e0828','#7a1460','#c8289a','#ff5ac8','#ffb0ec','#fff0fc'],
 'teal':    ['#06242a','#0c5a66','#14a0a8','#4ae0d8','#b0fff4','#f0fffe'],
 'ink':     ['#100c28','#2a2058','#4a3a8c','#8a78c8','#d0c8f0'],
 'amber':   ['#3a1a06','#8a4a0c','#d8861a','#ffc040','#ffe890','#fffbe8'],
 'iron':    ['#34343e','#6a6a78','#a8a8b8'],
 'hush':    ['#0a0610','#24142e','#4a2a5e','#7a5a96','#b8a8c8','#f4f0ff'],
 # new in this batch (documented in study/element-palettes.md)
 'sapphire':['#0a1240','#1a3aa0','#2f6fe8','#7fb8ff','#d8ecff','#ffffff'],
 'inkteal': ['#04161a','#0a3a40','#127078','#2fb8b0','#9ff0e6','#f0fffc'],
 'aurora_v':['#1a0e40','#4a2a9a','#8a5ae8','#d0b0ff'],
 'raven':   ['#08060c','#1c1824','#3a3448','#6a6280','#a8a0c0'],
 'steam':   ['#3a3842','#6e6c78','#a6a4ae','#d4d2da','#f4f4f8'],
 'glass':   ['#1a2a3a','#4a6a80','#9ac8dc','#e0f6ff','#ffffff'],
 'serum':   ['#0a2a10','#1f7a2a','#4fd83f','#b8ff70','#f0ffd0'],
}
for k,v in EXTRA.items():
    PAL[k]=v; R[k]=[hex2rgb(h) for h in v]
_bevel0=bevel
def bevel(img,mask,ramp,order=None):
    order=[min(o,len(ramp)-1) for o in (order or list(range(len(ramp))))]
    return _bevel0(img,mask,ramp,order=order)
REPO='/workspace/Veilforge-Attacks'
B4=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.0
def bayer(h,w,ox=0,oy=0):
    return np.tile(np.roll(np.roll(B4,oy,0),ox,1),(h//4+2,w//4+2))[:h,:w]
def put_mask(img,m,c):
    img[m,:3]=c; img[m,3]=255
_NZ={}
def dither(m,t,ox=0,oy=0,block=3):
    """break mask m up into chunky pieces, keeping ~fraction t (coarse block noise, not a checkerboard)"""
    h,w=m.shape; key=(h,w,ox,oy,block)
    if key not in _NZ:
        g=np.random.default_rng(1000+ox*31+oy*7).random((h//block+2,w//block+2))
        _NZ[key]=np.kron(g,np.ones((block,block)))[:h,:w]
    return m&(_NZ[key]<t)
def line_mask(h,w,pts,width):
    im=Image.new('L',(w,h),0); d=ImageDraw.Draw(im)
    pts=[tuple(map(float,p)) for p in pts]
    if width<=1: d.line(pts,fill=255,width=1)
    else:
        d.line(pts,fill=255,width=int(round(width)),joint='curve')
        r=width/2
        for p in (pts[0],pts[-1]): d.ellipse([p[0]-r+.5,p[1]-r+.5,p[0]+r-.5,p[1]+r-.5],fill=255)
    return np.asarray(im)>0
def ellipse_mask(h,w,cx,cy,rx,ry):
    yy,xx=grid(h,w); return ((xx-cx)/max(rx,.5))**2+((yy-cy)/max(ry,.5))**2<=1
def ring_mask(h,w,cx,cy,rx,ry,t=1.0):
    yy,xx=grid(h,w)
    d=np.sqrt(((xx-cx)/max(rx,.5))**2+((yy-cy)/max(ry,.5))**2)
    return np.abs(d-1)*min(rx,ry)<=t/2+0.35
def crescent_pts(cx,cy,rad,thick,a0,a1,n=40,sq=1.0,head=0.85,rot=0.0):
    """anime smear crescent: swept from a0 to a1 about (cx,cy); belly near 'head' fraction, sharp tips"""
    outer=[];inner=[]
    for i in range(n+1):
        u=i/n; a=a0+(a1-a0)*u
        tt=thick*(np.sin(np.pi*min(u/head,1)*0.5 if u<head else np.pi*0.5+np.pi*0.5*(u-head)/(1-head)+1e-9))**0.8
        if u>=head: tt=thick*np.cos(np.pi*0.5*(u-head)/(1-head))**0.7
        else: tt=thick*np.sin(np.pi*0.5*u/head)**0.9
        ro=rad; ri=rad-tt
        def P(r):
            x=r*np.cos(a); y=r*np.sin(a)*sq
            return (cx+x*np.cos(rot)-y*np.sin(rot), cy+x*np.sin(rot)+y*np.cos(rot))
        outer.append(P(ro)); inner.append(P(ri))
    return outer+inner[::-1]
def feather_pts(x,y,ang,L,W):
    """feather vane polygon from quill base (x,y) pointing at ang (radians)"""
    pts=[]; ca,sa=np.cos(ang),np.sin(ang)
    side=[]
    for i in range(9):
        u=i/8; wv=W*np.sin(np.pi*min(1,u*1.15))**0.8*(1-0.3*u)
        side.append((u*L,wv))
    for (u,wv) in side: pts.append((x+u*ca-wv*sa, y+u*sa+wv*ca))
    for (u,wv) in side[::-1]: pts.append((x+u*ca+wv*0.8*sa, y+u*sa-wv*0.8*ca))
    return pts
def draw_feather(img,x,y,ang,L,W,ramp,spine=None,notch=True,order=None):
    h,w=img.shape[:2]
    m=poly_mask(h,w,feather_pts(x,y,ang,L,W))
    if m.sum()==0: return
    bevel(img,m,ramp,order=order or [1,2,3,3,4][:len(ramp)])
    sp=line_mask(h,w,[(x-np.cos(ang)*2,y-np.sin(ang)*2),(x+np.cos(ang)*L*0.95,y+np.sin(ang)*L*0.95)],1)
    put_mask(img,sp,spine if spine is not None else ramp[-1])
    if notch and L>7:   # barb notch: a gap on one side
        u=0.55*L; nx=x+u*np.cos(ang)+np.sin(ang)*W*0.6; ny=y+u*np.sin(ang)-np.cos(ang)*W*0.6
        nm=line_mask(h,w,[(nx,ny),(nx-np.cos(ang)*2+np.sin(ang)*2,ny-np.sin(ang)*2-np.cos(ang)*2)],1)&m
        img[nm,3]=0
def drop(img,x,y,r,ramp,ang=None):
    """water droplet (teardrop pointing back along ang, or round)"""
    h,w=img.shape[:2]
    m=ellipse_mask(h,w,x,y,r,r)
    if ang is not None and r>=1.5:
        tail=[(x+np.cos(ang+1.57)*r,y+np.sin(ang+1.57)*r),(x-np.cos(ang)*r*2.6,y-np.sin(ang)*r*2.6),(x+np.cos(ang-1.57)*r,y+np.sin(ang-1.57)*r)]
        m|=poly_mask(h,w,tail)
    if r<1.2: px(img,x,y,ramp[-2]); return
    bevel(img,m,ramp,order=[1,2,3])
    px(img,x-r*0.35,y-r*0.35,ramp[-1])
def chain_link(img,x,y,ang,L,ramp,flat):
    """one chain link: an outlined oval (side-on) or a bar (flat-on)"""
    h,w=img.shape[:2]
    ca,sa=np.cos(ang),np.sin(ang)
    if flat:
        m=line_mask(h,w,[(x-ca*L/2,y-sa*L/2),(x+ca*L/2,y+sa*L/2)],2 if L<7 else 3)
        put_mask(img,m,ramp[1]); put_mask(img,line_mask(h,w,[(x-ca*L/2+0.5*sa,y-sa*L/2-0.5*ca),(x+ca*L/2+0.5*sa,y+sa*L/2-0.5*ca)],1)&m,ramp[-1])
    else:
        yy,xx=grid(h,w); dx=xx-x; dy=yy-y
        u=dx*ca+dy*sa; v=-dx*sa+dy*ca
        d=np.sqrt((u/(L/2+0.6))**2+(v/max(1.9,L*0.4))**2)
        ringm=(d<=1.0)&(d>=0.45)
        put_mask(img,ringm,ramp[0])
        put_mask(img,ringm&(v<0),ramp[-1])
        put_mask(img,ringm&(v>=0)&(d<0.8),ramp[len(ramp)//2])
def chain_along(img,pts,ramp,L=5,step=None,start=0):
    """links along a polyline, alternating side-on / flat-on"""
    step=step or L-1
    pts=np.array(pts,float); seg=np.sqrt(((pts[1:]-pts[:-1])**2).sum(1)); cum=np.r_[0,np.cumsum(seg)]
    tot=cum[-1]; s=start%(2*step); i=0
    while s<tot:
        j=min(np.searchsorted(cum,s,'right')-1,len(seg)-1); f=(s-cum[j])/max(seg[j],1e-6)
        p=pts[j]+(pts[j+1]-pts[j])*f; a=math.atan2(*(pts[j+1]-pts[j])[::-1])
        chain_link(img,p[0],p[1],a,L,ramp,flat=(int(round((s-start)/step))%2==1))
        s+=step
    return tot
def star4(img,x,y,s,ramp,diag=True):
    sparkle(img,x,y,s,ramp)
def burst(img,cx,cy,n,r0,r1,wid,ramp,rot=0.0,thr=None,sq=1.0):
    h,w=img.shape[:2]; yy,xx=grid(h,w)
    F=rays_field((yy-cy)/sq+cy,xx,cx,cy,n,r0,r1,wid,rot)
    paint(img,F,ramp,thr=thr)
def spike_star(img,cx,cy,n,r,ri,ramp,rot=0.0,order=None):
    h,w=img.shape[:2]
    m=poly_mask(h,w,star_pts(cx,cy,r,ri,rot,n))
    bevel(img,m,ramp,order=order)
def disc(img,cx,cy,r,ramp,order=None,sq=1.0):
    h,w=img.shape[:2]; m=ellipse_mask(h,w,cx,cy,r,r*sq)
    if m.any(): bevel(img,m,ramp,order=order)
def ring(img,cx,cy,rx,ry,t,c):
    h,w=img.shape[:2]; put_mask(img,ring_mask(h,w,cx,cy,rx,ry,t),c)
def erase_edges(c,b=1):
    c[:b,:,3]=0; c[-b:,:,3]=0; c[:,:b,3]=0; c[:,-b:,3]=0; return c
def clean(c):
    """drop isolated dim pixels (alpha) -- bright single pixels stay as sparkles"""
    a=c[...,3]>0; nb=np.zeros(a.shape,int)
    for dy in (-1,0,1):
        for dx in (-1,0,1):
            if dx or dy: nb+=np.roll(np.roll(a,dy,0),dx,1)
    lum=c[...,:3].astype(int).sum(-1)
    kill=a&(nb==0)&(lum<450)
    c[kill,3]=0; c[c[...,3]==0]=0; return c
def rng(seed): return np.random.default_rng(seed)
GAME_EL={'renka':'void','mikan':'storm','suzume':'fire','rook':'storm','ivyne':'void','brine':'water','toma':'storm','dren':'water','vorr':'storm',
 'akemi':'fire','puck':'fire','suzuha':'water','kotone':'storm','pell':'storm','jin':'fire','kagari':'fire','iori':'grass','reika':'water','ginka':'storm','shizuku':'water','hinata':'grass'}
SCHEMA_EL={'storm':'lightning','grass':'nature','tide':'water','flame':'fire','bloom':'nature'}
def make(spec,cells,anchor,cat,extra):
    spec['element']=SCHEMA_EL.get(spec['element'],spec['element'])
    if extra.get('character_id') in GAME_EL: extra['game_element']=GAME_EL[extra['character_id']]
    cells=[clean(erase_edges(c)) for c in cells]
    for c in cells: assert (c[...,3]>0).any(), spec['id']
    od=f"{REPO}/{cat}/{spec['id']}"
    spec.setdefault('category',cat)
    spec.setdefault('source','procedural pixel art in code (study/pipeline/moves/), MOVES.md gap list, Forge FX 2026-12-17')
    m=finish(spec,cells,anchor,od,extra)
    bg=battle_bg(max(160,cells[0].shape[1]+40),max(120,cells[0].shape[0]+30))
    return m
