
from plib import *
def inward(img,cx,cy,n,r,ramp,rot=0,s=1):
    for k in range(n):
        a=rot+TAU*k/n
        if s: sparkle(img,cx+r*np.cos(a),cy+r*np.sin(a),s,ramp)
        else: px(img,cx+r*np.cos(a),cy+r*np.sin(a),ramp[-2])
gd=R['gold']; rf=R['rift']; nv=R['nova']; pl=R['pearl']; vd=R['void']; ic=R['ice']; pt=R['petal']; WH=(255,255,255)
PRISM=[ic,pt,gd,nv,vd]
which=sys.argv[1:]
def ray(img,cx,cy,a,r0,r1,w,ramp):
    pts=[(cx+r0*np.cos(a)-w*np.sin(a),cy+r0*np.sin(a)+w*np.cos(a)),(cx+r1*np.cos(a),cy+r1*np.sin(a)),(cx+r0*np.cos(a)+w*np.sin(a),cy+r0*np.sin(a)-w*np.cos(a))]
    H,W=img.shape[:2]; m=poly_mask(H,W,pts); bevel(img,m,ramp)
def ring(img,cx,cy,r,w,ramp,sq=1.0,under=False):
    yy,xx=grid(*img.shape[:2]); f=ring_field(yy,xx,cx,cy,r,w,sq)
    n=len(ramp); thr=[0.05+i*0.9/n for i in range(n)]
    paint(img,f,ramp,thr=thr,mask=(img[...,3]==0) if under else None)
def disc(img,cx,cy,r,ramp,sq=1.0):
    yy,xx=grid(*img.shape[:2]); f=disc_field(yy,xx,cx,cy,r,sq)
    n=len(ramp); paint(img,f,ramp,thr=[0.02+i*0.85/n for i in range(n)])
def star5(img,cx,cy,r,rot,ramp):
    H,W=img.shape[:2]; bevel(img,poly_mask(H,W,star_pts(cx,cy,r,r*0.45,rot)),ramp)
def ticks(img,cx,cy,r,n,rot,ramp,ln=3):
    for k in range(n):
        a=rot+TAU*k/n
        for q in range(ln): px(img,cx+(r+q)*np.cos(a),cy+(r+q)*np.sin(a),ramp[min(len(ramp)-1,q if k%3 else q+1)])
def glitter(img,cx,cy,t0,t,n,rad,fall,ramp,seed):
    g=np.random.default_rng(seed)
    for k in range(n):
        a=g.uniform(0,TAU); r=g.uniform(0.5,1)*rad; ph=g.integers(0,3)
        age=t-t0
        x=cx+r*np.cos(a)*(1+0.08*age); y=cy+r*np.sin(a)*(1+0.08*age)+fall*age*age*0.5
        if not (4<=x<img.shape[1]-4 and 4<=y<img.shape[0]-4): continue
        if (age+ph)%3==0: sparkle(img,x,y,2 if age<4 else 1,ramp)
        else: px(img,x,y,ramp[-2] if age<3 else ramp[-3])
def shards_out(img,cx,cy,dirs,r,L,w,ramps,spin=0.0,lim=4):
    H,W=img.shape[:2]
    for i,(a,s) in enumerate(dirs):
        x=cx+r*s*np.cos(a); y=cy+r*s*np.sin(a)
        if lim+L<x<W-lim-L and lim+L<y<H-lim-L: shard(img,x,y,a+spin*(1 if i%2 else -1),L,w,ramps[i%len(ramps)])
def crack(img,cx,cy,L,o,t,yy,xx,rimc,inner,core,hot=False):
    hw=1+o*12
    v=np.abs(yy-cy)/max(L,1); e=hw*np.clip(1-v**1.6,0,1)-np.abs(xx-cx-1.2*np.sin(yy*0.8)-0.8*np.sin(yy*1.9))
    m=(e>=0)&(v<1)
    img[m,:3]=core; img[m,3]=255
    img[m&(e<hw*0.6),:3]=inner[0]; img[m&(e<hw*0.3),:3]=inner[1]
    rim=m&~erode(m); img[rim,:3]=rimc
    if hot: img[m,:3]=inner[2]
    return m
def dirs(n,seed,jit=0.25):
    g=np.random.default_rng(seed); return [(TAU*k/n+g.uniform(-jit,jit),g.uniform(0.8,1.15)) for k in range(n)]

def save_g(d,cells,c,cl,note):
    old=json.load(open(f'{REPO}/{d}/meta.json'))
    save(d,cells,(int(c),int(c)),cl,notes=old['notes']+' '+note,source='Procedural, repainted (fx-work/polish/fix_gacha.py on top of batch3/gacha.py)')

if 'sr' in which:
    S=96; c=S/2; cells=[]; D=dirs(6,1)
    for t in range(10):
        img=blank(S,S)
        if t==0:
            speedlines(img,c,c,6,22,34,nv[1:4],0.3,1); sparkle(img,c,c,4,nv)
        if t==1:
            speedlines(img,c,c,10,12,30,nv[1:4],0.1,2); disc(img,c,c,4,nv[2:]); sparkle(img,c,c,7,nv)
        if t==2:
            ring(img,c,c,12,1.4,nv[1:4]); disc(img,c,c,8,nv[1:]+[WH]); sparkle(img,c,c,13,nv)
        if t==3:
            for k in range(8): ray(img,c,c,TAU*k/8+np.pi/8,8,44 if k%2==0 else 32,2.6,nv[1:])
            ring(img,c,c,19,1.8,nv[1:4],under=True)
            spikes(img,c,c,8,24,9,0,nv+[WH],jit=0.15,seed=2)
            shards_out(img,c,c,D,27,4,1.8,[nv[1:4]])
        if t==4:
            for k in range(8): ray(img,c,c,TAU*k/8+np.pi/8+0.1,14,38 if k%2==0 else 28,1.8,nv[1:4])
            ring(img,c,c,26,1.6,nv[1:4]); spikes(img,c,c,8,10,4,0.2,nv[1:]+[WH],seed=3)
            shards_out(img,c,c,D,35,4,1.5,[nv[1:4]],0.5)
        if t==5:
            ring(img,c,c,32,1.1,nv[1:3]); inward(img,c,c,8,29,nv,np.pi/8,2); sparkle(img,c,c,4,nv)
            shards_out(img,c,c,D,41,3,1.1,[nv[1:3]],1.0)
        if t>=6:
            r=34+(t-6)*3; inward(img,c,c,8,r,nv,np.pi/8+0.05*(t-6),[2,1,1,0][t-6])
            if t<8: sparkle(img,c,c,[2,1][t-6],nv)
        cells.append(img)
    print('sr edges',[edge_count(x) for x in cells])
    save_g('gacha/reveal-sr',cells,c,'Repainted: converging speed lines and a growing glint from frame 00, a cross flare on 02, a crisp 8-spike nova star with 8 beveled rays, a ring and 6 shards on the peak (03), shards tumbling out on 04-05. Still 0.5 s and teal only so it stays the quickest, plainest tier. Frames, fps, sync, cell and anchor unchanged.','Rev 2: richer but still the simplest tier (crisp 8-spike star, rays, shards).')

if 'ssr' in which:
    S=128; c=S/2; cells=[]; D=dirs(10,4); yy,xx=grid(S,S)
    for t in range(14):
        img=blank(S,S)
        if t<=3:
            r=[54,40,26,14][t]
            # golden swirl: 3 arcs spiralling in
            for k in range(3):
                for q in range(14):
                    a=TAU*k/3+t*0.55+q*0.07; rr=r+8-q*0.9
                    px(img,c+rr*np.cos(a),c+rr*np.sin(a),gd[min(4,1+q//4)])
            inward(img,c,c,12,r,gd,t*0.15,2 if t>=1 else 1)
            if t>=1: disc(img,c,c,[0,4,7,10][t],gd[1:]+[WH])
            if t>=2: speedlines(img,c,c,12,18,44,gd[1:4],t*0.2,5+t)
            if t==3: sparkle(img,c,c,12,gd)
        if t==4:
            for k in range(12): ray(img,c,c,TAU*k/12,10,62 if k%2==0 else 46,3.2,gd)
            ring(img,c,c,28,2.2,gd[1:4],under=True)
            spikes(img,c,c,12,34,15,0.13,gd+[WH],jit=0.2,seed=6)
            shards_out(img,c,c,D,38,5,2.0,[gd[1:4],gd[2:]])
        if 5<=t<=9:
            q=t-5
            for k in range(12): ray(img,c,c,TAU*k/12+0.06*(q+1),16+q*3,(58 if k%2==0 else 42)-q*7,max(2.8-q*0.5,1),gd[:4] if q<2 else gd[:3])
            ring(img,c,c,28+q*7,max(2.2-q*0.3,0.9),gd[1:4]); 
            if q<3: ring(img,c,c,18+q*9,1.1,gd[2:4])
            ticks(img,c,c,34+q*4,24,q*0.08,[gd[1],gd[2],gd[3]],ln=2 if q<3 else 1)
            star5(img,c,c,[19,21,20,16,12][q],0.12*q,gd+[WH] if q<2 else gd)
            shards_out(img,c,c,D,46+q*7,[4,4,3,3,2][q],[1.8,1.6,1.3,1.0,0.8][q],[gd[1:4],gd[2:]],q*0.5)
        if t>=8: glitter(img,c,c,8,t,26,48,0.8,gd,3)
        cells.append(img)
    print('ssr edges',[edge_count(x) for x in cells])
    save_g('gacha/reveal-ssr',cells,c,'Repainted: a three-arm golden swirl and converging motes/speed lines charge the core (00-03), a crisp 12-spike gold star with 12 beveled rays, a ring and 10 shards on the peak (04), then double rings, a rotating 24-tick rune ring, a bigger five-point star and tumbling shards (05-09) before the glitter tail. Frames, fps, sync, cell and anchor unchanged.','Rev 2: swirl charge-up, crisp spiked flash, rune tick ring and shards.')

if 'ur' in which:
    S=144; c=S/2; cells=[]; D=dirs(12,7); yy,xx=grid(S,S)
    for t in range(16):
        img=blank(S,S)
        if t<=4:
            L=[16,36,52,56,58][t]; o=[0,0.1,0.35,0.7,1][t]
            if t>=3: speedlines(img,c,c,16,34,66,[rf[1],rf[2],gd[3]],t*0.1,9+t)
            crack(img,c,c,L,o,t,yy,xx,gd[3],[rf[2],rf[3],rf[4]],vd[0],hot=t<=1)
            if t>=2:
                g=np.random.default_rng(20+t)
                for k in range(6+t*2):
                    a=g.uniform(0,TAU); r=g.uniform(8,20+t*6)
                    x=c+r*np.cos(a)*0.6; y=c+r*np.sin(a)
                    if t>=3 and k%2==0: shard(img,x,y,a,3,1.2,[rf[1],rf[2],rf[3]])
                    else: px(img,x,y,gd[4] if k%3==0 else rf[3])
            if t>=3: inward(img,c,c,8,[0,0,0,46,32][t],rf,0,3)
        if t==5:
            for k in range(16): ray(img,c,c,TAU*k/16,10,70 if k%2==0 else 54,3.6,gd if k%2==0 else rf)
            spikes(img,c,c,16,46,22,0.1,[rf[0],rf[1],rf[2],rf[3]],jit=0.3,seed=8)
            spikes(img,c,c,10,34,14,0.3,gd+[WH],jit=0.25,seed=9)
            m=crack(img,c,c,40,1.0,t,yy,xx,gd[4],[WH,WH,WH],WH)
            ring(img,c,c,30,2.2,rf[1:4],under=True)
            shards_out(img,c,c,D,44,6,2.2,[[rf[1],rf[2],rf[3]],[gd[1],gd[3],gd[4]]])
        if 6<=t<=10:
            q=t-5
            for k in range(16): ray(img,c,c,TAU*k/16-0.07*q,16+q*3,(66 if k%2==0 else 50)-q*7,max(3.2-q*0.5,1),(gd if k%2==0 else rf)[:4])
            ring(img,c,c,24+q*8,max(2.4-q*0.3,0.9),rf[1:5]); ring(img,c,c,16+q*6,1.3,gd[1:4])
            ticks(img,c,c,38+q*4,16,-q*0.1,[rf[1],rf[2],gd[3]],ln=3 if q<3 else 2)
            if q<=3: disc(img,c,c,12-q*2,[rf[2],gd[3],gd[4]])
            star5(img,c,c,[22,21,18,14,9][q-1],-0.1*q,[vd[0],rf[1],rf[2],gd[2],gd[3],gd[4]])
            shards_out(img,c,c,D,52+q*7,[5,4,4,3,2][q-1],[2.0,1.7,1.4,1.0,0.8][q-1],[[rf[1],rf[2],rf[3]],[gd[1],gd[3],gd[4]]],q*0.6)
        if t>=9:
            glitter(img,c,c,9,t,20,56,0.9,gd,5); glitter(img,c,c,9,t,16,48,1.2,rf,6)
            g=np.random.default_rng(31)
            for k in range(10):     # rising embers
                x=c+g.uniform(-50,50); y=c+40-(t-9)*g.uniform(4,7)
                if 4<y<S-4: px(img,x,y,rf[3] if (k+t)%2 else gd[3])
            if t<=11:
                Lc=[30,16,6][t-9]; m=(np.abs(xx-c)<=0)&(np.abs(yy-c)<Lc); img[m,:3]=gd[3]; img[m,3]=255
        cells.append(img)
    print('ur edges',[edge_count(x) for x in cells])
    save_g('gacha/reveal-ur',cells,c,'Repainted: the rift crack spits sparks and shards as it tears (02-04) with red/gold speed lines converging, the peak (05) is a white-hot blown-open crack over a jagged 16-spike rift-red star and a 10-spike gold star, 16 rays and 12 shards, then shockwave rings, a rotating tick ring, a void-outlined red-gold star and tumbling shards (06-10), and a red/gold glitter tail with rising embers. Frames, fps, sync, cell and anchor unchanged.','Rev 2: sparking crack, blown-open white-hot peak, double spike stars, shards, embers.')

if 'lr' in which:
    S=176; c=S/2; cells=[]; D=dirs(16,11); yy,xx=grid(S,S)
    def corona(img,r,t,w=2.4):
        ring(img,c,c,r+3,w,pl[2:]+[WH])
        for k in range(12):   # corona streamers
            a=TAU*k/12+0.15*t
            ray(img,c,c,a,r+3,r+(10 if k%2==0 else 6)+t%2,1.6,[pl[1],pl[3],pl[4]])
        disc(img,c,c,r,[vd[0],vd[0]])
    for t in range(20):
        img=blank(S,S)
        if t<=6:
            r=[6,11,16,21,24,26,26][t]
            for k in range(24):
                a=TAU*k/24+0.05*t; r0=r+16+max(0,30-t*4); r1=min(84,r0+26-t*2)
                col=PRISM[k%5]
                for rr in np.arange(r1,r0,-1):
                    u=(rr-r0)/max(r1-r0,1)
                    if (k+t)%2==0 or u<0.6: px(img,c+rr*np.cos(a),c+rr*np.sin(a),col[min(len(col)-1,2+int((1-u)*3))])
            corona(img,r,t,2.0+0.15*t)
            for k in range(10):
                rr=[76,66,54,44,36,30,28][t]; a=TAU*k/10+0.12*t
                sparkle(img,c+rr*np.cos(a),c+rr*np.sin(a),2 if t<3 else 3,PRISM[k%5])
            a=-np.pi/4+0.5*max(0,t-4); bx=c+(r+3)*np.cos(a); by=c+(r+3)*np.sin(a)
            disc(img,bx,by,[2,2,3,3,4,5,7][t],[pl[2],pl[4],WH]); sparkle(img,bx,by,[10,10,11,11,12,14,16][t],pl)   # diamond-ring bead from frame 0
        if t==7:
            for k in range(24): ray(img,c,c,TAU*k/24,14,86 if k%2==0 else 70,5.5 if k%2==0 else 4.2,pl if k%2==0 else PRISM[k%5])
            spikes(img,c,c,24,58,26,0.13,[vd[1],pl[1],pl[2],pl[3],pl[4],WH],jit=0.25,seed=12)
            disc(img,c,c,22,[pl[4],WH,WH]); ring(img,c,c,46,3,pl[1:5],under=True)
            shards_out(img,c,c,D,58,7,2.6,[c_[1:4] for c_ in PRISM])
        if t==8:
            for k in range(24): ray(img,c,c,TAU*k/24+0.05,30,86 if k%2==0 else 72,5 if k%2==0 else 3.8,pl[:5] if k%2==0 else PRISM[k%5])
            disc(img,c,c,46,[pl[3],pl[4],WH])
            shards_out(img,c,c,D,68,6,2.2,[c_[1:4] for c_ in PRISM],0.5)
        if 9<=t<=13:
            q=t-8
            for k in range(24): ray(img,c,c,TAU*k/24+0.06*q,22+q*4,(84 if k%2==0 else 66)-q*8,max(4.6-q*0.6,1.2),(pl if k%2==0 else PRISM[k%5])[:4])
            ring(img,c,c,30+q*10,max(2.8-q*0.35,0.9),pl[1:5]); ring(img,c,c,22+q*7,1.5,gd[1:4]); ring(img,c,c,40+q*9,1.1,vd[2:5])
            ticks(img,c,c,50+q*5,24,q*0.07,[pl[2],pl[3],gd[3]],ln=2)
            R1=[23,25,25,23,21][q-1]
            m1=(xx-c)**2+(yy-c)**2<=R1*R1; m2=(xx-c-R1*0.45)**2+(yy-c+R1*0.25)**2<=(R1*0.85)**2
            cm=m1&~m2; bevel(img,cm,[vd[1],pl[1],pl[3],pl[4],WH])
            sparkle(img,c+R1*0.9,c-R1*0.6,[9,8,7,6,5][q-1],pl)
            shards_out(img,c,c,D,74+q*3,[5,5,4,3,3][q-1],[1.9,1.7,1.4,1.1,0.9][q-1],[c_[1:4] for c_ in PRISM],q*0.5,lim=5)
        if t>=12:
            glitter(img,c,c,12,t,34,72,0.7,pl,11); glitter(img,c,c,12,t,14,60,1.0,gd,12); glitter(img,c,c,12,t,12,66,0.85,vd,13)
            if t<=17:
                R1=[19,17,15,12,9,6][t-12]
                m1=(xx-c)**2+(yy-c)**2<=R1*R1; m2=(xx-c-R1*0.45)**2+(yy-c+R1*0.25)**2<=(R1*0.85)**2
                cm=m1&~m2; bevel(img,cm,[pl[1],pl[2],pl[3],pl[4]])
            if t in (14,16,18): sparkle(img,c+[30,-34,10][(t-14)//2],c+[-28,10,34][(t-14)//2],6,pl)
        cells.append(img)
    print('lr edges',[edge_count(x) for x in cells])
    save_g('gacha/reveal-lr',cells,c,'Repainted to read from frame 00: the eclipse now has a thick pearl corona with 12 rotating streamers, the diamond-ring bead and 24 prism speed lines converging from the first frame (00-06). The peak (07) has 24 THICK prism/pearl rays (half-width 4-5.5 art px, was 3-3.4), a 24-spike pearl starburst, a white bloom and 16 prism shards; 08 blooms white; 09-13 add a rotating tick ring and tumbling shards around the crescent. Frames, fps, sync, cell and anchor unchanged.','Rev 2: reads from frame 00 (corona, streamers, bead, prism speed lines); peak rays are thick and shards fly out.')
