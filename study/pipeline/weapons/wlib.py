# Forge FX weapons + cast toolkit (2026-12-17). Procedural pixel FX on an art-pixel grid, pixel_scale 2.
# Every weapon base paints ONLY with the 5 indexed colours of BASE (dark -> white) so a character tint is a
# straight palette swap (index i -> character ramp[i]). See weapons/README.md.
import sys, json, math, os
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0,'/workspace/Veilforge-Attacks/study/pipeline')
from fxpipe import write_effect, hex2rgb
REPO='/workspace/Veilforge-Attacks'
TAU=2*np.pi
BASE_HEX=['#262a36','#565e70','#9aa3b5','#d6dce8','#ffffff']
BASE=[hex2rgb(h) for h in BASE_HEX]
SHEET_MS=120   # cast-revamp attack.gif: 120 ms per sheet frame, 4 frames (wind-up, strike, impact, recover)

class Canvas:
    """index canvas: -1 = transparent, 0..4 = ramp index. Painting keeps the brighter index (max) so cores win."""
    def __init__(s,w,h): s.w=w; s.h=h; s.a=np.full((h,w),-1,np.int8)
    def put(s,x,y,i):
        x=int(round(x)); y=int(round(y))
        if 0<=x<s.w and 0<=y<s.h and i>s.a[y,x]: s.a[y,x]=i
    def field(s,F,thr=(0.06,0.28,0.5,0.72,0.9),mask=None):
        lv=np.digitize(F,thr)-1          # -1..4
        if mask is not None: lv=np.where(mask,lv,-1)
        s.a=np.maximum(s.a,lv.astype(np.int8))
    def mask(s,m,i):
        s.a=np.where(m&(s.a<i),np.int8(i),s.a)
    def render(s,ramp):
        out=np.zeros((s.h,s.w,4),np.uint8)
        for i in range(5):
            m=s.a==i; out[m,:3]=ramp[i]; out[m,3]=255
        return out
    def clear_edges(s,b=1):
        s.a[:b]=-1; s.a[-b:]=-1; s.a[:,:b]=-1; s.a[:,-b:]=-1

def grid(h,w):
    yy,xx=np.mgrid[0:h,0:w].astype(float); return yy,xx

def smear(cv,cx,cy,rad,thick,a0,a1,prog=1.0,head=1.0,sq=1.0,core=True,fade=0.0,rough=0.0,seed=0):
    """classic anime crescent swept from angle a0 to a1 (radians, screen coords, y down) about (cx,cy).
    Thickness swells from a point at the tail to a fat belly (~65% along) and tapers to a sharp head.
    prog: 0..1 how far the head has travelled; fade: 0..1 eats the band from the tail (breakup).
    The outer (leading) edge is the bright core; the inner edge steps down to the darkest index."""
    yy,xx=grid(cv.h,cv.w)
    dx=xx-cx; dy=(yy-cy)/sq
    r=np.sqrt(dx*dx+dy*dy)
    ang=np.arctan2(dy,dx)
    span=a1-a0; sgn=1 if span>=0 else -1
    t=((ang-a0)*sgn)%TAU/abs(span)
    head_t=prog; tail_t=max(0.0,fade)*head_t
    inside=(t<=head_t)&(t>=tail_t)
    u=np.clip(t/max(head_t,1e-3),0,1)              # position within the drawn sweep
    prof=np.sin(np.pi*np.clip(u,0,1)**0.62)**0.85      # belly near the head
    w=thick*prof*head
    if fade>0:                                         # breakup: thin the remaining band
        w=w*(1-0.55*fade)
    d=rad-r                                            # 0 at the outer edge, grows inward
    inb=inside&(d>=0)&(d<=w)&(w>0.6)
    if rough>0:
        g=np.random.default_rng(seed); n=g.random(r.shape)
        inb&=~((n<rough)&(d>w*0.5))
    q=np.clip(1-d/np.maximum(w,1e-3),0,1)               # 1 at outer edge
    bright=0.62+0.38*np.clip(u,0,1)
    F=np.where(inb,(0.2+0.8*q**0.75)*bright,0)
    # guarantee a crisp 1px core line on the outer edge in the bright half
    edge=inb&(d<1.2)&(u>0.35)
    F=np.where(edge,np.maximum(F,0.9 if core else 0.7),F)
    cv.field(F,thr=(0.01,0.2,0.4,0.6,0.82),mask=inb)

def line(cv,x0,y0,x1,y1,i,w=1):
    n=int(max(abs(x1-x0),abs(y1-y0)))+1
    for k in range(n):
        t=k/max(n-1,1); x=x0+(x1-x0)*t; y=y0+(y1-y0)*t
        for ox in range(-(w//2),w-w//2):
            for oy in range(-(w//2),w-w//2): cv.put(x+ox,y+oy,i)

def taper_line(cv,x0,y0,x1,y1,imax,w0=1,w1=3):
    """line whose width grows from w0 at (x0,y0) to w1 at (x1,y1), colour index rises toward the end"""
    n=int(max(abs(x1-x0),abs(y1-y0)))+1
    for k in range(n):
        t=k/max(n-1,1); x=x0+(x1-x0)*t; y=y0+(y1-y0)*t
        w=w0+(w1-w0)*t
        idx=max(0,min(4,int(round(imax*(0.4+0.6*t)))))
        r=w/2
        for ox in range(-int(r)-1,int(r)+2):
            for oy in range(-int(r)-1,int(r)+2):
                if ox*ox+oy*oy<=r*r+0.25: cv.put(x+ox,y+oy,idx if (ox*ox+oy*oy)>(r-1)**2 else min(4,idx+1))

def lens(cv,x0,x1,y,half,imax=4,taper_left=True,pt=0.25):
    """horizontal pointed lens/streak from x0 to x1 (point at x1), max half-height half"""
    yy,xx=grid(cv.h,cv.w)
    L=max(x1-x0,1); t=(xx-x0)/L
    prof=np.where(t<1-pt, (t/(1-pt))**(0.8 if taper_left else 0.0), (1-t)/pt)
    hh=half*np.clip(prof,0,1)
    inb=(t>=0)&(t<=1)&(np.abs(yy-y)<=hh+0.01)
    q=1-np.abs(yy-y)/np.maximum(hh,0.5)
    F=np.where(inb,0.2+0.8*q*np.clip(0.4+0.6*t,0,1),0)
    cv.field(F*(imax/4.0),thr=(0.02,0.25,0.45,0.66,0.86),mask=inb)

def star(cv,cx,cy,n,r_out,r_in,rot=0.0,imax=4,jit=0.0,seed=0,sq=1.0):
    g=np.random.default_rng(seed); pts=[]
    for k in range(2*n):
        a=rot-np.pi/2+k*np.pi/n
        rr=(r_out*(1-g.uniform(0,jit)) if k%2==0 else r_in)
        pts.append((cx+rr*np.cos(a),cy+rr*np.sin(a)*sq))
    m=Image.new('L',(cv.w,cv.h),0); ImageDraw.Draw(m).polygon(pts,fill=255)
    m=np.asarray(m)>0
    bevel(cv,m,imax)

def erode(m):
    e=m.copy(); e[1:]&=m[:-1]; e[:-1]&=m[1:]; e[:,1:]&=m[:,:-1]; e[:,:-1]&=m[:,1:]
    e[0]=False; e[-1]=False; e[:,0]=False; e[:,-1]=False; return e

def bevel(cv,m,imax=4,start=0):
    m=m.copy(); i=start
    while m.any():
        ring=m&~erode(m); cv.mask(ring,min(i,imax)); m=erode(m); i+=1

def poly(cv,pts,imax=4,start=0):
    m=Image.new('L',(cv.w,cv.h),0); ImageDraw.Draw(m).polygon([tuple(p) for p in pts],fill=255)
    bevel(cv,np.asarray(m)>0,imax,start)

def ring(cv,cx,cy,r,w,imax=3,sq=1.0,arc=None):
    yy,xx=grid(cv.h,cv.w)
    d=np.sqrt((xx-cx)**2+((yy-cy)/sq)**2)
    F=np.clip(1-np.abs(d-r)/max(w,0.5),0,1)
    if arc is not None:
        a=np.arctan2((yy-cy)/sq,xx-cx); lo,hi=arc
        F=np.where(((a-lo)%TAU)<=((hi-lo)%TAU),F,0)
    cv.field(F*(imax/4.0+0.05),thr=(0.05,0.3,0.55,0.75,0.95))

def disc(cv,cx,cy,r,imax=4,sq=1.0):
    yy,xx=grid(cv.h,cv.w)
    d=np.sqrt((xx-cx)**2+((yy-cy)/sq)**2)
    F=np.clip(1-d/max(r,0.5),0,1)
    cv.field(np.where(d<=r,0.05+F*(imax/4.0),0),thr=(0.02,0.22,0.45,0.65,0.85))

def sparkle(cv,x,y,s,imax=4):
    for k in range(1,s+1):
        i=max(0,imax-int(k*imax/(s+1)))
        for ox,oy in ((k,0),(-k,0),(0,k),(0,-k)): cv.put(x+ox,y+oy,i)
    if s>=3:
        for ox,oy in ((1,1),(-1,1),(1,-1),(-1,-1)): cv.put(x+ox,y+oy,max(0,imax-2))
    cv.put(x,y,imax)

def sparks(cv,cx,cy,n,r0,r1,seed=0,imax=4,arc=(0,TAU),length=5):
    g=np.random.default_rng(seed)
    for k in range(n):
        a=g.uniform(*arc); rr=g.uniform(r0,r1); L=max(1,int(length*g.uniform(0.6,1.2)))
        x=cx+rr*np.cos(a); y=cy+rr*np.sin(a)
        for j in range(L):
            cv.put(x-j*np.cos(a),y-j*np.sin(a),max(1,imax-j))

def motes(cv,cx,cy,n,rx,ry,seed=0,imax=3):
    g=np.random.default_rng(seed)
    for k in range(n):
        x=cx+g.uniform(-rx,rx); y=cy+g.uniform(-ry,ry)
        if g.random()<0.35: sparkle(cv,x,y,1,imax)
        else: cv.put(x,y,imax)

def puff(cv,cx,cy,r,imax=2,seed=0,holes=0.0):
    """dust/steam puff: 3 overlapping circles, dark rim, mid fill, lit cap up-left. imax caps brightness.
    holes (0..1) now means 'dissipating': the puff shrinks and a crescent bite is taken from the lower right
    (no random dither holes; they read as TV static)."""
    g=np.random.default_rng(seed)
    yy,xx=grid(cv.h,cv.w); m=np.zeros((cv.h,cv.w),bool)
    r=r*(1-0.35*holes)
    for k in range(3):
        ox=g.uniform(-r*0.6,r*0.6); oy=g.uniform(-r*0.4,r*0.3); rr=r*g.uniform(0.55,0.85)
        m|=(xx-cx-ox)**2+(yy-cy-oy)**2<=rr*rr
    if holes>0:
        m&=~((xx-cx-r*(0.9-holes*0.6))**2+(yy-cy-r*(0.5-holes*0.3))**2<=(r*0.9)**2)
    rim=m&~erode(m)
    lit=m&((xx-cx+r*0.3)**2+(yy-cy+r*0.35)**2<=(r*0.5)**2)
    cv.mask(m&~rim,max(0,imax-1)); cv.mask(lit&~rim,imax); cv.mask(rim,0)

def chain(cv,pts,link=4,imax=3,phase=0):
    """chain of alternating flat/edge links along a polyline"""
    P=np.array(pts,float); segs=[]
    L=0; acc=[0]
    for i in range(len(P)-1): L+=np.linalg.norm(P[i+1]-P[i]); acc.append(L)
    k=phase
    s=0.0
    while s<=L:
        j=max(0,min(len(P)-2,np.searchsorted(acc,s)-1))
        t=(s-acc[j])/max(acc[j+1]-acc[j],1e-6); p=P[j]+(P[j+1]-P[j])*t
        d=(P[j+1]-P[j])/max(np.linalg.norm(P[j+1]-P[j]),1e-6)
        if k%2==0:
            for a in np.linspace(0,TAU,14,endpoint=False):
                x=p[0]+d[0]*np.cos(a)*link*0.6-d[1]*np.sin(a)*link*0.35
                y=p[1]+d[1]*np.cos(a)*link*0.6+d[0]*np.sin(a)*link*0.35
                cv.put(x,y,imax if a<np.pi else imax-1)
        else:
            line(cv,p[0]-d[0]*link*0.5,p[1]-d[1]*link*0.5,p[0]+d[0]*link*0.5,p[1]+d[1]*link*0.5,imax-1)
            cv.put(p[0],p[1],imax)
        s+=link*0.8; k+=1

def glyph_circle(cv,cx,cy,r,prog=1.0,imax=3,ticks=12,rot=0.0,sq=1.0,inner=True):
    ring(cv,cx,cy,r,0.9,imax,sq=sq,arc=(-np.pi/2+rot,-np.pi/2+rot+TAU*min(prog,0.999)) if prog<1 else None)
    if inner and prog>=0.5:
        ring(cv,cx,cy,r*0.62,0.8,max(1,imax-1),sq=sq)
    for k in range(int(ticks*prog)):
        a=rot+TAU*k/ticks
        line(cv,cx+np.cos(a)*(r-2),cy+np.sin(a)*(r-2)*sq,cx+np.cos(a)*(r+2),cy+np.sin(a)*(r+2)*sq,imax)

def speed_lines(cv,x0,x1,y,n,spread,seed=0,imax=2):
    g=np.random.default_rng(seed)
    for k in range(n):
        yy=y+g.uniform(-spread,spread); a=x0+g.uniform(0,(x1-x0)*0.4); b=x1-g.uniform(0,(x1-x0)*0.3)
        line(cv,a,yy,b,yy,imax if g.random()<0.4 else max(1,imax-1))

def outline(cv,i=0):
    """1px darkest-index outline around everything (soft outline for light backgrounds)"""
    a=cv.a>=0; o=np.zeros_like(a)
    o[1:]|=a[:-1]; o[:-1]|=a[1:]; o[:,1:]|=a[:,:-1]; o[:,:-1]|=a[:,1:]
    o&=~a; cv.a[o]=i

def despeckle(cv):
    """remove isolated single pixels of index<=1 (stray dark dots)"""
    a=cv.a>=0; nb=np.zeros(a.shape,int)
    for oy in (-1,0,1):
        for ox in (-1,0,1):
            if ox or oy: nb+=np.roll(np.roll(a,oy,0),ox,1)
    kill=a&(nb==0)&(cv.a<=0); cv.a[kill]=-1

def frame_map(n,fps,peak):
    fms=1000.0/fps; groups=[[] for _ in range(4)]
    for i in range(n):
        s=min(3,int((i*fms+1e-6)//SHEET_MS)); groups[s].append(i)
    ps=min(3,int((peak*fms+1e-6)//SHEET_MS))
    return {'sheet_row':3,'sheet_row_index0':2,'sheet_frame_ms':SHEET_MS,'sheet_frames':['wind-up','strike','impact','recover'],
            'fx_frames_per_sheet_frame':groups,'peak_fx_frame':peak,'peak_on_sheet_frame':ps,
            'note':'Start the FX on the first frame of the attack row. FX frame i plays at i*1000/fps ms; the row plays 120 ms per frame. Peak lands on sheet frame %d (%s).'%(ps,['wind-up','strike','impact','recover'][ps])}

def palette_swap(cells_idx,ramp):
    return [c.render(ramp) for c in cells_idx]

def to_ramp(hexes):
    return [hex2rgb(h) for h in hexes]

def save_effect(outdir,cells,anchor,meta,k=2):
    os.makedirs(outdir,exist_ok=True)
    spec=dict(id=meta['id'],skill_name=meta['skill_name'],chant=meta.get('chant'),category=meta['category'],element=meta['element'],
              pals=meta['palette'],fps=meta['fps'],loop=False,anchor=meta['anchor_type'],attach=meta['attach'],sync=meta['sync'],fits=meta['fits'],
              sfx_hint=meta.get('sfx_hint',''),source=meta.get('source'),notes=meta.get('notes',''))
    m=write_effect(spec,cells,anchor,outdir,k=k)
    for key in ('anchor_type',): meta.pop(key,None)
    for key,v in meta.items():
        if key not in ('palette','attach'): m[key]=v
    m['palette']=meta['palette']
    order=['id','skill_name','chant','category','layer','element','palette','tint_hint','character','character_id','rarity','rarity_source','name_source','element_source',
           'sheet','sheet_1x','layout','frames','cell','cell_1x','pixel_scale','fps','duration_ms','loop','anchor','sync','frame_map','sync_to_sheet',
           'sfx_hint','facing','flip_x_for_left','blend','fits','built_from','source','notes']
    out={k2:m[k2] for k2 in order if k2 in m}
    for k2 in m:
        if k2 not in out: out[k2]=m[k2]
    json.dump(out,open(outdir+'/meta.json','w'),indent=2)
    return out
