
from plib import *
import collections
def boundary(m):
    return m&~erode(np.pad(m,1)[1:-1,1:-1]) if False else m&~(np.roll(m,1,0)&np.roll(m,-1,0)&np.roll(m,1,1)&np.roll(m,-1,1))
def stepall(c,delta,mask=None):
    a=c[...,3]>0
    if mask is not None: a&=mask
    cache={}
    for y,x in zip(*np.where(a)):
        k=tuple(c[y,x,:3]); 
        if k not in cache: cache[k]=step(k,delta)
        c[y,x,:3]=cache[k]
    return c
def label(a):
    lab=np.zeros(a.shape,int); n=0; H,W=a.shape
    for y0,x0 in zip(*np.where(a)):
        if lab[y0,x0]: continue
        n+=1; st=[(y0,x0)]; lab[y0,x0]=n
        while st:
            y,x=st.pop()
            for dy in (-1,0,1):
                for dx in (-1,0,1):
                    yy,xx=y+dy,x+dx
                    if 0<=yy<H and 0<=xx<W and a[yy,xx] and not lab[yy,xx]: lab[yy,xx]=n; st.append((yy,xx))
    return lab,n
which=sys.argv[1:]
vd=R['void']
if 'curse' in which:
    d='abilities/debuff-curse'; cells,m=load(d)
    f=cells[0]; a=f[...,3]>0
    stepall(f,2)
    b=boundary(a); f[b,:3]=vd[4]
    # eye glints: brightest interior pixels -> white
    H,W=f.shape[:2]; cx,cy=m['anchor']['x']//2,m['anchor']['y']//2
    g=np.random.default_rng(4)
    for k in range(8):
        ang=TAU*k/8+0.2; rr=27
        sparkle(f,cx+rr*np.cos(ang),cy+rr*np.sin(ang),2 if k%2==0 else 1,vd[1:])
    for k in range(8):   # inward dashes (anticipation: the brand is being drawn in)
        ang=TAU*k/8+0.2+TAU/16
        for q in range(3): px(f,cx+(22+q)*np.cos(ang),cy+(22+q)*np.sin(ang),vd[4-q])
    f1=cells[1]; a1=f1[...,3]>0; stepall(f1,1); f1[boundary(a1)&a1,:3]=vd[3]
    print('curse edges',[edge_count(c) for c in cells])
    save(d,cells,(m['anchor']['x']//2,m['anchor']['y']//2),'Frame 00 brightened two ramp steps with a light-violet rim on the skull/ring, 8 converging sparkles and inward dashes as anticipation; frame 01 brightened one step with a rim. Frames, fps and sync unchanged.',
         notes=m['notes']+' Rev 2: frame 00 now has a bright rim and converging sparkles so it reads on dark backgrounds.')
if 'mute' in which:
    d='signature/kuroha/mute-hook'; cells,m=load(d)
    f=cells[0]; a=f[...,3]>0
    lum=f[...,:3].astype(int).sum(2)
    f[a,:3]=vd[3]; f[a&(lum>np.percentile(lum[a],60)),:3]=vd[4]
    cx,cy=m['anchor']['x']//2,m['anchor']['y']//2
    sparkle(f,cx,cy,2,vd[2:])
    print('mute edges',[edge_count(c) for c in cells])
    save(d,cells,(cx,cy),'Frame 00 silence rings brightened two ramp steps and given a small centre glint so the anticipation reads on dark backgrounds. Frames, fps and sync unchanged.',
         notes=m['notes']+' Rev 2: frame 00 brightened (it was nearly invisible).')
if 'firefly' in which:
    d='signature/hotaru-ame/firefly-rain'; cells,m=load(d)
    f5=cells[5]; f6=cells[6]; H,W=f6.shape[:2]
    a=f5[...,3]>0
    lab,n=label(a)
    g=np.random.default_rng(7); keep=g.permutation(np.arange(1,n+1))[:max(8,int(n*0.6))]
    for L in keep:
        ys,xs=np.where(lab==L)
        if len(ys)>12: continue
        y=int(ys.mean())+3; x=int(xs.mean())+1
        col=tuple(f5[ys[len(ys)//2],xs[len(xs)//2],:3]) if L%2 else step(tuple(f5[ys[0],xs[0],:3]),-1)
        if 2<y<H-3 and 2<x<W-3 and not f6[y,x,3]:
            px(f6,x,y,col)
            if len(ys)>3: px(f6,x+1,y,step(col,-1)); px(f6,x,y+1,step(col,-1))
    print('firefly edges',[edge_count(c) for c in cells])
    save(d,cells,(m['anchor']['x']//2,m['anchor']['y']//2),'Last frame (06) gets a sparse trail of dimmed fireflies drifting down from frame 05 so the fade-out no longer pops. Frames, fps and sync unchanged.',
         notes=m['notes']+' Rev 2: frame 06 fade-out filled in with drifting dim fireflies.')
if 'garan' in which:
    d='signature/garan/planet-bead'; cells,m=load(d)
    nat=[hex2rgb(h) for h in ('#0f2a14','#1f6a2a','#2f8a34','#4fb83f','#8fd84a','#b0e860','#f0ffc8')]
    gold=R['gold']; cnt=collections.Counter()
    for c in cells:
        a=c[...,3]>0
        rgb=c[...,:3].astype(float); lum=(0.3*rgb[...,0]+0.59*rgb[...,1]+0.11*rgb[...,2])/255
        mx=rgb.max(2); mn=rgb.min(2); sat=(mx-mn)/np.maximum(mx,1)
        warm=(rgb[...,0]>=rgb[...,1]-4)&(rgb[...,1]>rgb[...,2])   # gold / amber pixels
        # keep the brightest highlights (cores, glints) gold/white = accents
        acc=lum>0.80
        tgt=a&warm&~acc
        idx=np.clip((lum*1.25*len(nat)).astype(int),0,len(nat)-2)
        for i in range(len(nat)): 
            mm=tgt&(idx==i); c[mm,:3]=nat[i]
        # accents that are mid-bright gold -> pale gold
        c[a&warm&acc&(lum<0.9),:3]=gold[3]
    save(d,cells,(m['anchor']['x']//2,m['anchor']['y']//2),'Recoloured toward the bloom (nature) element: the body of every frame now uses the green ramp, with only the brightest highlights (bead glints, mandala core) kept gold/white as accents. Frames, fps and sync unchanged.',
         notes=m['notes']+' Rev 2: rebalanced from mostly gold to bloom green with gold accents.')
