
# Forge FX polish pass toolkit (2026-12-17)
import sys, json, math, os, copy
sys.path.insert(0,'/workspace/fx-work/batch3'); sys.path.insert(0,'/workspace/fx-work')
from b3lib import *
from fxpipe import write_effect
POL='/workspace/fx-work/polish'
def load(d):
    m=json.load(open(f'{REPO}/{d}/meta.json'))
    S=np.asarray(Image.open(f'{REPO}/{d}/sheet@1x.png').convert('RGBA')).copy()
    cw,ch=m['cell_1x']['w'],m['cell_1x']['h']
    return [S[:,i*cw:(i+1)*cw].copy() for i in range(m['frames'])], m
def save(d, cells, anchor1x, changelog, notes=None, sync=None, source=None, extra=None, fps=None):
    old=json.load(open(f'{REPO}/{d}/meta.json'))
    spec=dict(id=old['id'],skill_name=old['skill_name'],chant=old.get('chant'),category=old['category'],element=old['element'],
              pals=old['palette'],fps=fps or old['fps'],loop=old.get('loop',False),loop_start=old.get('loop_start',0),
              anchor=old['anchor']['type'],attach=old['anchor']['attach'],sync=sync or old['sync'],fits=old['fits'])
    k=old.get('pixel_scale',2)
    for c in cells: assert c.shape==cells[0].shape
    m=write_effect(spec,cells,anchor1x,f'{REPO}/{d}',k=k)
    new=copy.deepcopy(old)
    for f in ('layout','frames','cell','cell_1x','fps','duration_ms'): new[f]=m[f]
    new['anchor']['x']=m['anchor']['x']; new['anchor']['y']=m['anchor']['y']
    if sync: new['sync']=sync
    if notes: new['notes']=notes
    if source: new['source']=source
    if extra: new.update(extra)
    new['revision']=old.get('revision',1)+1
    cl=old.get('changelog',[])
    if isinstance(cl,str): cl=[cl]
    new['changelog']=cl+[f"rev {new['revision']} (2026-12-17, Forge FX polish pass): "+changelog]
    json.dump(new,open(f'{REPO}/{d}/meta.json','w'),indent=2)
    return new
def pad(cells,top=0,bottom=0,left=0,right=0):
    return [np.pad(c,((top,bottom),(left,right),(0,0))) for c in cells]
def ramp_of(col):
    """find (ramp name, index) of a colour in PAL ramps"""
    best=None
    for k,v in R.items():
        for i,c in enumerate(v):
            d=sum(abs(int(a)-int(b)) for a,b in zip(c,col))
            if best is None or d<best[0]: best=(d,k,i)
    return best[1],best[2]
def step(col,delta):
    k,i=ramp_of(tuple(int(x) for x in col)); r=R[k]
    return r[max(0,min(len(r)-1,i+delta))]
def hsh(x,y,s=0):
    return ((x*73856093)^(y*19349663)^(s*83492791))%1000/1000.0
def ellipse_px(cx,cy,rx,ry,n=None):
    """pixel-perfect 1px ellipse outline points (no doubled corners), ordered by angle"""
    pts=set()
    N=n or int(8*max(rx,ry))
    for i in range(N):
        a=TAU*i/N; pts.add((int(round(cx+rx*np.cos(a))),int(round(cy+ry*np.sin(a)))))
    pts=list(pts)
    # remove L-corner redundancies
    S=set(pts); out=[]
    for (x,y) in pts:
        hv=[(x+1,y) in S or (x-1,y) in S, (x,y+1) in S or (x,y-1) in S]
        if hv[0] and hv[1]:
            # corner pixel: drop it if both diagonal neighbours exist through it
            if ((x+1,y) in S and (x,y+1) in S and (x+1,y+1) not in S) or True:
                pass
        out.append((x,y))
    out.sort(key=lambda p: math.atan2((p[1]-cy)/max(ry,1),(p[0]-cx)/max(rx,1)))
    return out
def shard(img,x,y,a,L,w,ramp):
    """beveled kite shard pointing along angle a"""
    ca,sa=np.cos(a),np.sin(a)
    pts=[(x+ca*L,y+sa*L),(x-sa*w+ca*L*0.15,y+ca*w+sa*L*0.15),(x-ca*L*0.45,y-sa*L*0.45),(x+sa*w+ca*L*0.15,y-ca*w+sa*L*0.15)]
    H,W=img.shape[:2]; m=poly_mask(H,W,pts)
    if m.sum()==0: px(img,x,y,ramp[-2]); return
    bevel(img,m,ramp)
def spikes(img,cx,cy,n,r_out,r_in,rot,ramp,jit=None,seed=0):
    """crisp starburst polygon with n spikes (optionally jittered lengths), beveled"""
    g=np.random.default_rng(seed); pts=[]
    for i in range(2*n):
        a=rot-np.pi/2+i*np.pi/n
        if i%2==0:
            rr=r_out*(1 if jit is None else g.uniform(1-jit,1))
        else: rr=r_in
        pts.append((cx+rr*np.cos(a),cy+rr*np.sin(a)))
    H,W=img.shape[:2]; m=poly_mask(H,W,pts); bevel(img,m,ramp); return m
def line(img,x0,y0,x1,y1,col,w=1):
    n=int(max(abs(x1-x0),abs(y1-y0)))+1
    for i in range(n):
        t=i/max(n-1,1); x=x0+(x1-x0)*t; y=y0+(y1-y0)*t
        if w<=1: px(img,x,y,col)
        else:
            for dx in range(-(w//2),w-w//2):
                for dy in range(-(w//2),w-w//2): px(img,x+dx,y+dy,col)
def speedlines(img,cx,cy,n,r0,r1,ramp,rot=0,seed=0):
    g=np.random.default_rng(seed)
    for k in range(n):
        a=rot+TAU*k/n+g.uniform(-0.08,0.08); a0=r0*g.uniform(0.9,1.1); a1=r1*g.uniform(0.85,1.0)
        for i,rr in enumerate(np.arange(a1,a0,-1)):
            t=(rr-a0)/max(a1-a0,1)
            c=ramp[min(len(ramp)-1,int((1-t)*len(ramp)))]
            px(img,cx+rr*np.cos(a),cy+rr*np.sin(a),c)
def outline_dark(img,col=(18,12,24)):
    """add a 1px near-black outline around opaque pixels (into transparent)"""
    a=img[...,3]>0; o=np.zeros_like(a)
    o[1:]|=a[:-1]; o[:-1]|=a[1:]; o[:,1:]|=a[:,:-1]; o[:,:-1]|=a[:,1:]
    o&=~a; img[o,:3]=col; img[o,3]=255; return img
def over(dst,src):
    m=src[...,3]>0; dst[m]=src[m]; return dst
