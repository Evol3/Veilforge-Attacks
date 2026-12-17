
from plib import *
VIO=[hex2rgb(h) for h in ('#fffbe0','#c9b8ff','#7a6cf0','#3b2f9a')]
def runs(row):
    a=row[...,3]>0; out=[]; x=0; W=len(a)
    while x<W:
        if a[x]:
            s=x
            while x<W and a[x]: x+=1
            out.append((s,x))
        else: x+=1
    return out
def extend(cell,E,mode,seed=0):
    H,W=cell.shape[:2]
    new=np.zeros((H+E,W,4),np.uint8); new[E:]=cell
    row0=cell[0]
    g=np.random.default_rng(seed)
    for (s,e) in runs(row0):
        w=e-s; cx=(s+e-1)/2
        if mode=='bolt':
            if w<1: continue
            off=0.0; d=g.choice([-1,1]); seg=g.integers(2,5); cnt=0
            for r in range(1,E+1):
                t=r/E; y=E-r
                cnt+=1
                if cnt>=seg: d=-d; seg=g.integers(2,5); cnt=0
                off+=d*g.choice([0,1,1])
                ww=max(1,int(round(w*(1-t*0.8))))
                drop=t**1.6
                if g.random()<drop*0.7 and t>0.45: continue
                xs=int(round(cx+off-ww/2+0.5))
                for k in range(ww):
                    srcx=int(round(s+(k+0.5)*w/ww-0.5)); col=row0[min(e-1,max(s,srcx)),:3]
                    st=int(t*3.4)+(0 if k==ww//2 else 1)
                    c=VIO[min(3,st)]
                    if 0<=xs+k<W: new[y,xs+k,:3]=c; new[y,xs+k,3]=255
                # occasional fork
                if 0.2<t<0.6 and g.random()<0.12:
                    fd=g.choice([-1,1])
                    for q in range(1,4): px(new,cx+off+fd*q,y-q+1,VIO[min(3,1+q//2)])
        else:  # pillar / beam column
            for r in range(1,E+1):
                t=r/E; y=E-r; sc=1-0.55*t
                for x in range(W):
                    u=(x-cx)/sc+cx
                    if not (s-0.5<=u<=e-0.5): continue
                    srcx=int(round(min(e-1,max(s,u))))
                    col=row0[srcx,:3]
                    st=int(t*3.0)+(1 if abs(u-cx)>w*0.38 and t>0.3 else 0)
                    if t>0.6 and (x+y)%2: continue
                    if t>0.78 and (x+y)%4: continue
                    c=step(col,-st)
                    new[y,x,:3]=c; new[y,x,3]=255
    return new
for d,E,mode,newcl in (('magic/lightning-strike',28,'bolt','The bolt top now continues 28 art px higher and tapers to a 1 px dark thread that breaks up and fades before the cell top (cell 68x82 -> 68x110 art, anchor y +56). Frames, fps and sync unchanged.'),
                       ('magic/holy-pillar',30,'pillar','The pillar now extends 30 art px higher, narrows and steps down the light ramp into a dithered fade before the cell top (cell 74x94 -> 74x124 art, anchor y +60). Frames, fps and sync unchanged.')):
    cells,m=load(d)
    TOP=3; thr=2 if mode=='bolt' else 4
    tops=[i for i,c in enumerate(cells) if (c[TOP,:,3]>0).sum()>=thr and not c[:TOP,:,3].any()]
    out=[]
    for i,c in enumerate(cells):
        if i in tops: out.append(extend(c[TOP:],E+TOP,mode,seed=i+3))
        else: out.append(np.pad(c,((E,0),(0,0),(0,0))))
    # extended top rows must not touch the new cell edge
    for i,c in enumerate(out):
        c[0,:,3]=0; c[0,:,:3]=0
    ax,ay=m['anchor']['x']//2,m['anchor']['y']//2+E
    edges=[i for i,c in enumerate(out) if edge_count(c)]
    print(d,'frames touching old top:',tops,'edges now:',edges)
    notes=m['notes']+' Rev 2: the top now tapers and fades inside a taller cell (no flat cut).'
    save(d,out,(ax,ay),newcl,notes=notes)
