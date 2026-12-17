# Forge FX kits v2: procedural drawing engine for weapon-synced basic attacks (art-pixel grid, hard alpha)
import numpy as np, math, sys
sys.path.insert(0,'/workspace/Veilforge-Attacks/study/pipeline')
import fxpipe
from fxpipe import hex2rgb
RAMPS=dict(fxpipe.PAL)
RAMPS.update({
 'moon':['#0e0820','#2a1850','#5a3aa0','#9a7ae0','#cfc0ff','#f0ecff','#ffffff'],
 'lav':['#1a1030','#4a2a7a','#8a5ad0','#c8a8f0','#efe4ff','#ffffff'],
 'hush':['#0a0610','#24142e','#4a2a5e','#7a5a96','#b8a8c8','#f4f0ff'],
 'ruby':['#2e0610','#7a0e22','#c81830','#ff4050','#ff9a9a','#fff0f0'],
 'magenta':['#2e0828','#7a1460','#c8289a','#ff5ac8','#ffb0ec','#fff0fc'],
 'jade':['#0a2a1e','#14664a','#22a870','#5ae8a0','#c0ffe0','#f4fff8'],
 'amber':['#3a1a06','#8a4a0c','#d8861a','#ffc040','#ffe890','#fffbe8'],
 'teal':['#06242a','#0c5a66','#14a0a8','#4ae0d8','#b0fff4','#f0fffe'],
 'rain':['#1a2a4a','#3a5a8a','#8ab0d8','#d8ecff'],
 'iron':['#1c1c24','#34343e','#6a6a78','#a8a8b8','#e0e0ea'],
 'sage':['#1e2a18','#3e5a34','#7aa070','#c0d8a8','#f0f4e0'],
 'champ':['#4a3410','#9a7020','#d8b048','#f4dc90','#fff8e0','#ffffff'],
 'coral':['#4a1420','#c04a5a','#ff8a8a','#ffd0c8'],
 'bead':['#0a2a12','#1a6a2a','#3ac04a','#8af07a','#e0ffd0','#ffffff'],
 'stone':['#2a2a2e','#55555c','#8a8a90','#c0c0c4'],
 'storm':['#0a1030','#1a3a8a','#2a7ae0','#6ad0ff','#c8f4ff','#ffffff'],
 'volt':['#2a2408','#7a6a10','#e0c020','#fff060','#fffbe0','#ffffff'],
 'feather':['#08080c','#1c1c26','#3a3a4a'],
})
W,H=210,120   # 1x cell; body cell (298x201 screen) sits at OFF (1x)
OFF=(10,12)
YY,XX=np.mgrid[0:H,0:W].astype(float)
def P(x,y): return (x/2+OFF[0], y/2+OFF[1])
BAYER=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.0
BAY=np.tile(BAYER,(H//4+1,W//4+1))[:H,:W]
class Frame:
    def __init__(s): s.c=np.zeros((H,W,4),np.uint8); s.ol=np.zeros((H,W),bool); s.olc={}
    def paint(s,mask,I,ramp,outline=True,keep=1.0):
        if keep<1.0: mask=mask&(BAY<keep)
        if not mask.any(): return
        R=RAMPS[ramp]; n=len(R)
        idx=np.clip((np.clip(I,0,1)*n).astype(int),0,n-1)
        cols=np.array([hex2rgb(h) for h in R],np.uint8)
        s.c[mask,:3]=cols[idx[mask]]; s.c[mask,3]=255
        if outline: s.ol|=mask; s.olc[ramp]=s.olc.get(ramp,0)+int(mask.sum())
    def finish(s,olramp=None):
        a=s.c[...,3]>0
        if s.ol.any():
            m=s.ol; nb=np.zeros_like(m)
            nb[1:]|=m[:-1]; nb[:-1]|=m[1:]; nb[:,1:]|=m[:,:-1]; nb[:,:-1]|=m[:,1:]
            edge=nb&~a
            r=olramp or max(s.olc,key=s.olc.get)
            s.c[edge,:3]=hex2rgb(RAMPS[r][0]); s.c[edge,3]=255
        # clear 1px border so nothing touches the cell edge
        s.c[0]=0; s.c[-1]=0; s.c[:,0]=0; s.c[:,-1]=0
        return s.c
def polar(cx,cy,squash=1.0,rot=0.0):
    dx=XX-cx; dy=(YY-cy)
    cr,sr=math.cos(rot),math.sin(rot)
    x=dx*cr+dy*sr; y=(-dx*sr+dy*cr)/squash
    return np.hypot(x,y), np.degrees(np.arctan2(y,x))
def angdiff(a,b): return (a-b+180)%360-180
def crescent(f,cx,cy,R,thick,a0,a1,ramp,squash=1.0,rot=0.0,keep=1.0,core=True,lead=1.0,wobble=None,outline=True,boost=0.0):
    r,ang=polar(cx,cy,squash,rot)
    span=a1-a0
    u=((ang-a0)%360)/span if span>0 else ((a0-ang)%360)/(-span)
    ok=(u>=0)&(u<=1)
    w=thick*np.clip(np.sin(np.pi*np.clip(u,0,1)**lead),0,1)**0.7
    Rr=R+(wobble(u) if wobble else 0)
    inner=Rr-w
    m=ok&(r<=Rr)&(r>=inner)&(w>0.6)
    I=(r-inner)/np.maximum(w,1e-3)
    I=I*(0.55+0.45*np.clip(u,0,1))+boost
    if core: I=np.where(r>Rr-1.2,1.0,I)
    f.paint(m,I,ramp,outline,keep)
def star(f,cx,cy,n,ro,ri,ramp,rot=0.0,keep=1.0,outline=True,squash=1.0):
    dx=XX-cx; dy=(YY-cy)/squash
    r=np.hypot(dx,dy); ang=np.arctan2(dy,dx)-rot
    t=(ang*n/(2*np.pi))%1.0
    edge=ri+(ro-ri)*np.abs(1-2*t)**1.6
    m=r<=edge
    I=1-r/np.maximum(edge,1e-3)*0.85
    f.paint(m,I,ramp,outline,keep)
def disc(f,cx,cy,rad,ramp,keep=1.0,outline=True,light=(-0.4,-0.5)):
    dx=XX-cx; dy=YY-cy; r=np.hypot(dx,dy); m=r<=rad
    I=0.55+0.45*(-(dx*light[0]+dy*light[1]))/max(rad,1)*-1
    I=0.35+0.65*np.clip(1-np.hypot(dx-light[0]*rad,dy-light[1]*rad)/(rad*1.6),0,1)
    f.paint(m,I,ramp,outline,keep)
def ring(f,cx,cy,rx,ry,w,ramp,I=0.8,keep=1.0,outline=False):
    d=np.hypot((XX-cx)/max(rx,0.1),(YY-cy)/max(ry,0.1))
    m=np.abs(d-1)*min(rx,ry)<=w/2
    f.paint(m,np.full((H,W),I),ramp,outline,keep)
def line(f,x0,y0,x1,y1,w0,w1,ramp,I0=0.6,I1=1.0,keep=1.0,outline=True,core=True):
    vx,vy=x1-x0,y1-y0; L=max(math.hypot(vx,vy),1e-3)
    t=np.clip(((XX-x0)*vx+(YY-y0)*vy)/L**2,0,1)
    px=x0+t*vx; py=y0+t*vy; d=np.hypot(XX-px,YY-py)
    w=(w0+(w1-w0)*t)/2
    m=d<=w
    I=I0+(I1-I0)*t
    I=I*(0.7+0.3*(1-d/np.maximum(w,1e-3)))
    if core: I=np.where(d<=np.maximum(w-1.5,0.3),np.maximum(I,0.95),I)
    f.paint(m,I,ramp,outline,keep)
def bolt(f,x0,y0,x1,y1,ramp,rng,segs=6,jag=4,w=1.6,I=0.95,outline=True):
    pts=[(x0,y0)]
    for k in range(1,segs):
        t=k/segs; nx,ny=-(y1-y0),(x1-x0); L=max(math.hypot(nx,ny),1)
        o=rng.uniform(-jag,jag)
        pts.append((x0+(x1-x0)*t+nx/L*o, y0+(y1-y0)*t+ny/L*o))
    pts.append((x1,y1))
    for a,b in zip(pts[:-1],pts[1:]): line(f,a[0],a[1],b[0],b[1],w,w,ramp,I,I,outline=outline)
def ellipse_sprite(f,cx,cy,a,b,rot,ramp,I=0.7,outline=True,keep=1.0):
    dx=XX-cx; dy=YY-cy; c,s=math.cos(rot),math.sin(rot)
    x=dx*c+dy*s; y=-dx*s+dy*c
    d=(x/a)**2+(y/b)**2; m=d<=1
    Iv=I*(0.75+0.35*(1-d))+0.15*np.clip(-y/b,0,1)
    f.paint(m,Iv,ramp,outline,keep)
def dot(f,x,y,ramp,I=1.0,size=1):
    xi,yi=int(round(x)),int(round(y))
    m=np.zeros((H,W),bool)
    m[max(0,yi):min(H,yi+size),max(0,xi):min(W,xi+size)]=True
    f.paint(m,np.full((H,W),I),ramp,False)
def sparkle(f,x,y,ramp,r=2,I=1.0):
    xi,yi=int(round(x)),int(round(y)); m=np.zeros((H,W),bool)
    for k in range(-r,r+1):
        if 0<=yi<H and 0<=xi+k<W: m[yi,xi+k]=True
        if 0<=yi+k<H and 0<=xi<W: m[yi+k,xi]=True
    f.paint(m,np.full((H,W),I),ramp,False)
class Particles:
    def __init__(s,rng): s.p=[]; s.rng=rng
    def burst(s,x,y,n,frame,speed=(2,5),ang=(0,360),life=(2,4),g=0.0,ramp='gold',kind='dot',size=(1,2),drag=0.85):
        for _ in range(n):
            a=math.radians(s.rng.uniform(*ang)); v=s.rng.uniform(*speed)
            s.p.append(dict(x=x,y=y,vx=v*math.cos(a),vy=v*math.sin(a),f0=frame,life=s.rng.randint(*life),g=g,ramp=ramp,kind=kind,size=s.rng.randint(*size),rot=s.rng.uniform(0,6.28),drag=drag))
    def draw(s,f,fi):
        for q in s.p:
            age=fi-q['f0']
            if age<0 or age>=q['life']: continue
            x,y,vx,vy=q['x'],q['y'],q['vx'],q['vy']
            for _ in range(age): x+=vx; y+=vy; vy+=q['g']; vx*=q['drag']; vy*=q['drag']
            I=1.0-0.6*age/max(q['life'],1)
            k=q['kind']
            if k=='dot': dot(f,x,y,q['ramp'],I,q['size'])
            elif k=='spark': sparkle(f,x,y,q['ramp'],q['size'],I)
            elif k=='streak': line(f,x-vx*1.2,y-vy*1.2,x,y,1,1.4,q['ramp'],I*0.5,I,outline=False,core=False)
            elif k=='leaf': ellipse_sprite(f,x,y,2.8,1.2,q['rot']+age*0.7,q['ramp'],I)
            elif k=='petal': ellipse_sprite(f,x,y,2.0,1.1,q['rot']+age*0.9,q['ramp'],I)
            elif k=='feather': ellipse_sprite(f,x,y,3.2,1.0,q['rot']+age*0.4,q['ramp'],0.9)
            elif k=='shard':
                c,sn=math.cos(q['rot']+age),math.sin(q['rot']+age)
                line(f,x-2*c,y-2*sn,x+2*c,y+2*sn,2.2,0.4,q['ramp'],0.7,1.0,outline=True,core=False)
            elif k=='drop': ellipse_sprite(f,x,y,1.4,1.8,0,q['ramp'],I)
            elif k=='flame':
                h=3+q['size']; line(f,x,y+h*0.6,x,y-h,2.6,0.4,q['ramp'],0.5,1.0,outline=False)
