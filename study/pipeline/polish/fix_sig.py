
from plib import *
which=sys.argv[1:]
fi=R['fire']; sm=R['smoke']; gd=R['gold']; vd=R['void']; WH=(255,255,255)
if 'ash' in which:
    d='signature/shiden/ash-line'; cells,m=load(d)
    T,B_,RT=8,8,14
    LP=8; cells=pad(cells,top=T,bottom=B_,right=RT,left=LP)
    H,W=cells[0].shape[:2]; ax,ay=m["anchor"]["x"]//2+LP, m["anchor"]["y"]//2+T
    X1=152   # impact point (target end of the line)
    def beam(img,x0,x1,th):
        # th: half-thickness 0..2 ; rows: core white, then gold, then orange, dark-red rim
        cols=[WH,fi[5],fi[4],fi[3],fi[1]]
        for x in range(int(x0),int(x1)+1):
            u=(x-x0)/max(x1-x0,1)
            h=th
            for dy in range(-h-1,h+2):
                lv=abs(dy)
                c=cols[min(len(cols)-1,lv+ (1 if u>0.85 else 0))]
                if lv==h+1: c=fi[1]
                px(img,x,ay+dy,c)
    def flash(img,x,y,r,rot,ramp,n=8,seed=0):
        spikes(img,x,y,n,r,r*0.38,rot,ramp,jit=0.35,seed=seed)
    def ash_flecks(img,t,n,seed):
        g=np.random.default_rng(seed)
        for k in range(n):
            x=g.uniform(14,X1-6); y=ay+g.uniform(-5,5)-(t-3)*g.uniform(0.6,1.6)
            if (k+t)%4==0: continue
            px(img,x+(t-3)*g.uniform(0.5,2),y,sm[1+(k%3)] if t<6 else sm[1+(k%2)])
    # f0: muzzle glint (anticipation)
    sparkle(cells[0],ax+2,ay,4,fi[2:])
    # f1: muzzle flash + bolt leaving the barrel
    beam(cells[1],ax+4,X1-30,1)
    flash(cells[1],ax+3,ay,9,0.3,[fi[1],fi[3],fi[4],fi[5],WH],n=7,seed=2)
    # f2: PEAK - full line, big muzzle flash, impact starburst + shards
    beam(cells[2],ax+4,X1,2)
    flash(cells[2],ax+4,ay,11,0.1,[fi[1],fi[3],fi[4],fi[5],WH],n=8,seed=3)
    flash(cells[2],X1,ay,13,0.4,[fi[0],fi[2],fi[3],fi[4],fi[5],WH],n=10,seed=4)
    for k,a in enumerate((-2.4,-1.9,-0.9,0.6,1.2,2.2,2.7)):
        shard(cells[2],X1+np.cos(a)*11,ay+np.sin(a)*11,a,4,1.6,[fi[1],fi[3],fi[4]])
    # f3: line thins, impact blooms into a ring of embers, muzzle smoke starts
    beam(cells[3],ax+10,X1-4,1)
    flash(cells[3],X1-2,ay,10,0.9,[fi[0],fi[2],fi[3],fi[4],WH],n=8,seed=5)
    for k in range(10):
        a=TAU*k/10+0.2; r=14+(k%2)*2
        px(cells[3],X1-2+np.cos(a)*r,ay+np.sin(a)*r*0.8,fi[4] if k%2 else fi[3])
    sparkle(cells[3],ax+5,ay-2,2,sm+[WH])
    # f4: the shot line becomes a glowing ash trail (1 px ember core breaking up)
    for x in range(ax+12,X1-6):
        if hsh(x,4)<0.7: px(cells[4],x,ay,fi[3] if hsh(x,5)<0.5 else fi[2])
        if hsh(x,6)<0.25: px(cells[4],x,ay-1,fi[1])
    for k in range(8):
        a=TAU*k/8; r=17
        px(cells[4],X1-3+np.cos(a)*r,ay+np.sin(a)*r*0.8-1,fi[2])
    for t in (4,5,6,7): ash_flecks(cells[t],t,26-3*(t-4),10+t)
    for x in range(ax+20,X1-10,3):
        if hsh(x,9)<0.5: px(cells[5],x,ay+ (1 if hsh(x,2)<0.5 else -1),fi[1])
    out=cells
    print('ash edges',[edge_count(c) for c in out])
    save(d,out,(ax,ay),'Thickened and dressed up: 5-7 px fire-ramp tracer with a white core on frames 01-03, a jagged muzzle flash, a starburst impact with flying shards at the target end on the peak frame (02), an ember ring on 03 and a glowing ash trail breaking up into flecks on 04-07. Cell grew to 168x52 art (336x104), anchor (26, 52). Frames, fps and sync unchanged.',
         notes=m['notes']+' Rev 2: no longer a 1 px line; the shot reads at 1x with a muzzle flash, a thick tracer and an impact about 280 px (sheet scale) right of the anchor.')
if 'moon' in which:
    d='signature/nyxara-mikazuki/moonfall'; cells,m=load(d)
    T=60
    cells=pad(cells,top=T)
    H,W=cells[0].shape[:2]
    def shift(c,dy):
        o=np.zeros_like(c)
        if dy<0: o[:dy]=c[-dy:]
        else: o[dy:]=c[:H-dy]
        return o
    cells[0]=shift(cells[0],-58)
    f1=shift(cells[1],-52)
    a=f1[...,3]>0; ys=np.where(a.any(1))[0]; top=ys.min()
    # fade in: whole moon one step darker, top rows dithered away (entering from above)
    cache={}
    for y,x in zip(*np.where(a)):
        k=tuple(f1[y,x,:3]); cache.setdefault(k,step(k,-1)); f1[y,x,:3]=cache[k]
        if y<top+10 and (x+y)%2==0: f1[y,x,3]=0
        if y<top+5 and (x+y)%4!=1: f1[y,x,3]=0
    cells[1]=f1
    f2=shift(cells[2],-22)
    a=f2[...,3]>0; ys,xs=np.where(a); top2=ys.min()
    g=np.random.default_rng(8)
    x0,x1=xs.min()+6,xs.max()-6
    for k in range(16):
        x=int(g.uniform(x0,x1)); L=int(g.uniform(25,top2-6))
        colsx=np.where(a[:,x])[0]
        yb=colsx.min() if len(colsx) else top2
        for q in range(L):
            y=yb-1-q
            if y<4: break
            t=q/max(L,1)
            if t>0.6 and (q%3==0): continue
            c=vd[min(5,max(1,int(5-t*4.5)))]
            px(f2,x,y,c)
            if k%3==0 and t<0.4: px(f2,x+1,y,vd[max(1,int(4-t*4))])
    cells[2]=f2
    print('moon edges',[edge_count(c) for c in cells])
    save(d,cells,(m['anchor']['x']//2,m['anchor']['y']//2+T),'Taller drop: cell grew 60 art px upward (136x164 art = 272x328, anchor y 322). Frame 00 glint now starts near the top, the frame 01 moon enters from the cell top faded in (one ramp step darker, top rows dithered), the frame 02 moon dives with long speed streaks trailing to the top before the frame 03 crash. Frames, fps and sync unchanged, so the Moonfall v2 sound timing still holds; only the anchor moves.',
         notes=m['notes']+' Rev 3: the moon now enters from the cell top and falls the full 164 art px; still the largest attack effect in the library (272x328).')
