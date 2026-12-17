
from plib import *
gd=R['gold']; rf=R['rift']; fr=R['fire']; cr=R['crimson']; vd=R['void']; WH=(255,255,255)
which=sys.argv[1:]
def chevron(img,x,y,w,h,th,ramp):
    H,W=img.shape[:2]
    pts=[(x-w,y+h),(x,y),(x+w,y+h),(x+w,y+h+th),(x,y+th),(x-w,y+h+th)]
    bevel(img,poly_mask(H,W,pts),ramp)
def star5(img,cx,cy,r,rot,ramp):
    H,W=img.shape[:2]; bevel(img,poly_mask(H,W,star_pts(cx,cy,r,r*0.45,rot)),ramp)
def ray(img,cx,cy,a,r0,r1,w,ramp):
    pts=[(cx+(r0)*np.cos(a)-w*np.sin(a),cy+r0*np.sin(a)+w*np.cos(a)),(cx+r1*np.cos(a),cy+r1*np.sin(a)),(cx+r0*np.cos(a)+w*np.sin(a),cy+r0*np.sin(a)-w*np.cos(a))]
    H,W=img.shape[:2]; bevel(img,poly_mask(H,W,pts),ramp)
if 'atk' in which:
    d='status/atk-up'; _,m=load(d)
    W,H,N=48,64,8; cells=[]; g=H-4
    for t in range(N):
        img=blank(H,W)
        # ground ring first (chevrons draw over it): clean 1 px ellipse, 4 bright dashes crawl a quarter turn per loop
        pts=ellipse_px(W/2,g-1,19,3)
        for (x,y) in pts:
            a=math.atan2((y-g+1)/3,(x-W/2)/19)
            ph=(a/(TAU/4)+t/N)%1.0
            front=y>=g-1
            c=cr[3] if ph<0.35 else (cr[2] if front else cr[1])
            if ph<0.12: c=fr[4]
            px(img,x,y,c)
        for col,xc in ((0,8),(1,W-9)):
            for k in range(2):
                s=((t+k*4+col*2)%N)/N
                y=g-10-s*44
                if s<0.85: chevron(img,xc,y,5,4,3 if s<0.6 else 2,[cr[1],cr[2],cr[3],cr[4]] if s<0.6 else [cr[1],cr[2],cr[3]])
        for k in range(6):
            s=((t+k*3)%N)/N; x=10+k*5.6; y=g-4-s*50
            px(img,x,y,fr[4] if s<0.5 else fr[2])
        cells.append(img)
    cells=pad(cells,4,4,4,4)
    save(d,cells,(W//2+4,g+4),'Ground ring redrawn as a clean 1 px pixel ellipse (no boxy dashes at 4x): dark back arc, crimson front arc and four bright dashes that crawl exactly a quarter turn per loop, so it stays seamless. Chevrons and embers unchanged. Frames, fps, sync, cell and anchor unchanged.',
         notes=m['notes']+' Rev 2: the ground ring is now a clean ellipse.')
if 'star' in which:
    d='status/star-up'; cells,m=load(d)
    S=cells[0].shape[0]; c=S/2   # cell is 80 art + any pad; anchor tells centre
    cx,cy=m['anchor']['x']/2,m['anchor']['y']/2
    f3=blank(*cells[3].shape[:2])
    star5(f3,cx,cy,12,0.6,[gd[0],gd[2],gd[3],gd[4]])
    for k in range(5):
        a=0.6+TAU*k/5-np.pi/2+0.5
        for q in range(4): px(f3,cx+(16+q)*np.cos(a),cy+(16+q)*np.sin(a),gd[3-q//2])
    sparkle(f3,cx,cy,2,gd)
    cells[3]=f3
    f4=blank(*cells[4].shape[:2])
    for k in range(10):
        ray(f4,cx,cy,TAU*k/10-np.pi/2,8,37 if k%2==0 else 27,1.6 if k%2==0 else 1.2,[gd[1],gd[2],gd[3],gd[4]])
    spikes(f4,cx,cy,5,24,10,0,[gd[0],gd[1],gd[2],gd[3],gd[4],(255,253,240),WH])
    for k in range(4):
        a=TAU*k/4+np.pi/4; sparkle(f4,cx+29*np.cos(a),cy+29*np.sin(a),3,gd)
    cells[4]=f4
    print('star edges',[edge_count(x) for x in cells])
    save(d,cells,(int(cx),int(cy)),'Frames 03-04 repainted crisp: frame 03 is a sharp spinning star with five speed ticks; the frame 04 flash is now a hard-edged five-point star (seven-step gold bevel to a white core) with ten thin beveled rays and four diagonal glints instead of the blobby burst. Frames, fps, sync and anchor unchanged.',
         notes=m['notes']+' Rev 2: the flash (frame 04) is now a crisp star burst.')
if 'rift' in which:
    d='stage/stage-entry-rift'; cells,m=load(d)
    H,W=cells[0].shape[:2]; cx,cy=m['anchor']['x']//2,m['anchor']['y']//2
    yy,xx=grid(H,W)
    g=np.random.default_rng(21)
    shard_dirs=[(g.uniform(0,TAU),g.uniform(0.8,1.2),k%2) for k in range(14)]
    f=blank(H,W)
    # outer burst: jagged 16-spike star, rift red under gold
    spikes(f,cx,cy,16,57,30,0.1,[rf[0],rf[1],rf[2],rf[2],rf[3]],jit=0.3,seed=3)
    spikes(f,cx,cy,12,50,24,0.35,[gd[0],gd[1],gd[2],gd[3],gd[4]],jit=0.3,seed=4)
    # the tear itself, blown wide: white-hot lens with a gold rim and jagged edge
    L=66; halfw=17
    v=np.abs(yy-cy)/L; wprof=halfw*np.clip(1-v**1.4,0,1)
    jag=1.8*np.sin(yy*0.9)+1.2*np.sin(yy*2.3)
    e=wprof-np.abs(xx-cx-jag)
    lens=(e>=0)&(v<1)
    bevel(f,lens,[gd[2],gd[3],gd[4],(255,248,230),WH])
    # shards thrown out of the tear
    for a,s,k in shard_dirs:
        r=40*s; shard(f,cx+r*np.cos(a),cy+r*1.1*np.sin(a),a,6 if k else 5,2.2,[rf[1],rf[2],rf[3]] if k else [gd[1],gd[3],gd[4]])
    for k in range(6):
        a=TAU*k/6+0.4; sparkle(f,cx+50*np.cos(a),cy+56*np.sin(a),3,gd)
    cells[7]=f
    for t in (8,9,10):
        q=t-7
        for a,s,k in shard_dirs:
            r=40*s+q*8
            x=cx+r*np.cos(a); y=cy+r*1.1*np.sin(a)
            if 5<x<W-6 and 5<y<H-6:
                shard(cells[t],x,y,a+q*0.5*(1 if k else -1),[5,4,3][q-1],[1.8,1.4,1.0][q-1],([rf[1],rf[2],rf[3]] if k else [gd[1],gd[3],gd[4]])[:3 if q<3 else 2])
    print('rift edges',[edge_count(x) for x in cells])
    save(d,cells,(cx,cy),'Frame 07 flash repainted as a rift-tear burst: a white-hot jagged lens (the tear blown wide) with a gold rim over a jagged 16-spike rift-red star and a 12-spike gold star, 14 beveled shards (gold and rift red) thrown outward and six glints. The shards keep flying and tumbling through frames 08-10 over the existing shockwave ring. Frames, fps, sync and anchor unchanged.',
         notes=m['notes']+' Rev 2: the frame 07 flash is a rift-tear burst with shards (it was a plain rayed disc).')
