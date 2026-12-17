from mlib import *
import sys
def ease_out(t): return 1-(1-t)**2.2
def bez(p0,p1,p2,p3,n=40):
    t=np.linspace(0,1,n)[:,None]; p0,p1,p2,p3=[np.array(p,float) for p in (p0,p1,p2,p3)]
    return (1-t)**3*p0+3*(1-t)**2*t*p1+3*(1-t)*t*t*p2+t**3*p3
def tube(img,pts,r0,r1,ramp,order,sucker=None):
    h,w=img.shape[:2]; m=np.zeros((h,w),bool); yy,xx=grid(h,w)
    n=len(pts)
    for i,(x,y) in enumerate(pts):
        r=r0+(r1-r0)*i/(n-1)
        m|=(xx-x)**2+(yy-y)**2<=r*r
    bevel(img,m,ramp,order=order)
    if sucker is not None:
        for i in range(2,n-3,3):
            x,y=pts[i]; dx,dy=pts[i+1]-pts[i-1]; L=np.hypot(dx,dy)+1e-6
            r=(r0+(r1-r0)*i/(n-1))*0.55
            px(img,x+dy/L*r,y-dx/L*r,sucker)
    return m
# ---------------- anchor-splash (Kairi / brine) ----------------
def anchor_splash():
    W,H=184,140; n=10; gx,gy=92,126; cells=[]; wa=R['water']; r=rng(4)
    drops=[(r.uniform(-2.6,-0.5),r.uniform(40,80),r.uniform(1.3,2.8)) for _ in range(16)]
    for f in range(n):
        c=blank(H,W)
        if f==0:
            for k in range(5): put_mask(c,line_mask(H,W,[(gx-10+k*5,gy-80+k%2*6),(gx-10+k*5,gy-40+k%2*6)],1),wa[3 if k%2 else 4])
            bevel(c,ellipse_mask(H,W,gx,gy,30,5),wa,order=[1,2,3]); ring(c,gx,gy,22,3.5,1,wa[4])
            sparkle(c,gx,gy-6,4,wa)
        if 1<=f<=5:
            ht=[0,86,100,70,40,18][f]; wd=[0,9,7,8,9,10][f]
            bevel(c,ellipse_mask(H,W,gx,gy,40+f*6,6),wa,order=[0,1,2,2])
            if ht:   # central jet
                col=[(gx-wd,gy),(gx-wd*0.6,gy-ht*0.6),(gx-2,gy-ht),(gx+2,gy-ht),(gx+wd*0.6,gy-ht*0.6),(gx+wd,gy)]
                bevel(c,poly_mask(H,W,col),wa,order=[1,2,2,3,4])
                if f<=2: put_mask(c,line_mask(H,W,[(gx,gy-4),(gx,gy-ht+6)],1),wa[4])
            for s in (-1,1):   # crown sheets
                sp=[0,1.0,1.25,1.1,0.8,0.5][f]
                pts=[(gx+s*6,gy),(gx+s*(20*sp+8),gy-30*sp),(gx+s*(40*sp+10),gy-38*sp-2),(gx+s*(34*sp+10),gy-26*sp),(gx+s*(24*sp+8),gy-6)]
                bevel(c,poly_mask(H,W,pts),wa,order=[1,2,2,3,3,4])
                for k in range(3): drop(c,gx+s*(40*sp+10)+s*k*5,gy-38*sp-4-k*4,1.6,wa)
            if f==1:
                spike_star(c,gx,gy-8,8,16,5,wa,order=[3,4,4]); disc(c,gx,gy-8,4,wa,order=[4,4])
        if f>=2:
            t=(f-1)/8.0
            for i,(a,v,s) in enumerate(drops):
                x=gx+np.cos(a)*v*t*1.1; y=gy-20+np.sin(a)*v*t*1.6+70*t*t
                if y>gy-1:
                    if f<=8: put_mask(c,line_mask(H,W,[(x-2,gy+1),(x+2,gy+1)],1),wa[2]); px(c,x,gy-1,wa[4])
                    continue
                if f>=8 and i%2: continue
                drop(c,x,y,s*(1-0.25*t),wa,ang=math.atan2(np.sin(a)*1.6+140*t/max(v,1),np.cos(a)*1.1))
            for k in range(2):   # ripples
                rr=30+(f-2)*12+k*16
                if rr<88 and f>=3: ring(c,gx,gy+1,rr,rr*0.13+2,1,wa[3] if f<6 else wa[2])
        cells.append(c)
    spec=dict(id='anchor-splash',skill_name='Drop Anchor: Breaking Wave',chant='Down to the seabed!',element='water',pals=['water'],fps=18,loop=False,
              anchor='ground',attach='ground contact under the target (where the anchor lands)',sync={'anticipation':0,'peak':1,'end':9,'hits':[1]},
              fits=['Kairi (game id brine): Drop Anchor contact, pendulum swing landing; layer over weapons/anchor-chain-slam','any heavy water slam'],
              sfx_hint='Falling whoosh on f0, a huge deep water SPLOOSH on f1, then spatter and drips landing f4-8.',
              notes='Water crown splash: a jet up to 100 art px tall on f1-2, crown sheets, 16 arcing drops and ripple rings. weapons/anchor-chain-slam is the rock/dust slam; this is the water layer.')
    return spec,cells,(gx,gy),'impacts',dict(layer='front',character_id='brine',moves_ref='MOVES.md brine/Kairi (gap) anchor splash')
# ---------------- ink-tentacle (Kairi / brine) ----------------
def ink_tentacle():
    W,H=192,156; n=10; bx,by=24,144; tx,ty=144,138; cells=[]; ik=R['inkteal']; r=rng(8)
    tips=[None,(36,96),(52,40),(96,22),(140,120),(142,124),(100,70),(60,110),None,None]
    for f in range(n):
        c=blank(H,W)
        bevel(c,ellipse_mask(H,W,bx+6,by,16 if f<7 else 10,4),ik,order=[0,1,2])
        if f==0:
            tube(c,bez((bx,by),(bx+2,by-6),(bx+6,by-14),(bx+8,by-18),12),8,2,ik,[1,2,3,4])
            for k in range(5): drop(c,bx+6+np.cos(-0.5-k*0.5)*14,by-4+np.sin(-0.5-k*0.5)*10,1.5,ik)
        if 1<=f<=7:
            tip=tips[f]; bend=[0,1,1,1,0.5,0.4,1,1][f]
            p1=(bx+4,by-50*bend-10); p2=(tip[0]-30*bend,tip[1]-20*bend)
            if f>=4: p1=(bx+30,by-80); p2=(tip[0]-30,tip[1]-60)
            pts=bez((bx+6,by),p1,p2,tip,46)
            if f==3:   # whip smear trailing behind
                sm=crescent_pts(70,96,72,16,-2.6,-1.2,sq=0.9,head=0.7)
                bevel(c,poly_mask(H,W,sm),ik,order=[1,2,3,4])
            if f==7: pts=pts[:28]
            tube(c,pts,13 if f<6 else 10,2.0,ik,[1,1,2,2,3,3,4],sucker=ik[5])
            if f in (4,5):   # impact
                burst(c,tx,ty-8,10,4,40,3,ik,rot=0.2)
                spike_star(c,tx,ty-8,8,15,5,ik,order=[2,4,5]); disc(c,tx,ty-8,4,ik,order=[4,5])
                bevel(c,ellipse_mask(H,W,tx,ty+2,28,4),ik,order=[0,1,2])
                if f==5:
                    for k in range(8): drop(c,tx+np.cos(-0.3-k*0.35)*30,ty-8+np.sin(-0.3-k*0.35)*26,1.8,ik)
                    ring(c,tx,ty-8,30,24,1,ik[3])
            if f>=6:   # snapping back, flicking ink
                for k in range(10):
                    q=pts[min(len(pts)-1,k*4)]; drop(c,q[0]+r.uniform(-8,8),q[1]+r.uniform(-8,8)+(f-6)*6,1.4,ik)
        if f>=8:
            t=(f-7)/2
            for k in range(12):
                x=bx+10+k*10+np.sin(k*2.1)*6; y=by-60+k*3+t*40*(0.6+0.4*np.sin(k))
                if y<by-2 and (f==8 or k%2): drop(c,x,y,1.6 if f==8 else 1.2,ik)
            bevel(c,ellipse_mask(H,W,tx,ty+2,18-6*(f-8),2.5),ik,order=[0,1])
        cells.append(c)
    spec=dict(id='ink-tentacle',skill_name='Kraken Wake',chant='Wake up, old thing. Eat.',element='water',pals=['inkteal'],fps=16,loop=False,
              anchor='ground',attach='ground under the target; the tentacle rises from Kairi\'s side of the cell (left) and slams on the anchor',sync={'anticipation':1,'peak':4,'end':9,'hits':[4]},
              fits=['Kairi (game id brine): Kraken Wake skill','sea-monster / ink summons'],
              sfx_hint='Wet ink gurgle f0-2, a whip crack on f3, a heavy wet SLAM on f4, then splatter and a slurp back f6-9.',
              notes='Teal-ink tentacle rises from Kairi\'s side, curls up high, whips over and slams the target on f4, then snaps back into ink drops. Replaces the "verdant-tide recoloured teal-ink" stopgap in MOVES.md. The cell is 384 px wide at game scale, so place it with the anchor on the target and let the base sit between the two fighters.')
    return spec,cells,(tx,ty+2),'abilities',dict(layer='front',character_id='brine',moves_ref='MOVES.md brine/Kairi (gap) ink tentacle')
# ---------------- ink-line-trail (Toma) ----------------
def ink_line():
    W,H=296,56; n=8; ax,ay=6,30; cells=[]; ik=R['ink']; go=R['gold']; li=R['lightning']; r=rng(12)
    xs=np.arange(ax,W-8)
    def wav(x): return ay+np.sin(x/23.0)*2.2+np.sin(x/9.0)*0.8
    for f in range(n):
        c=blank(H,W)
        end=[24,170,284,284,284,284,284,284][f]; start=[ax,ax,ax,ax,40,110,180,240][f]
        if f>=4: end=284
        pts=[(x,wav(x)) for x in range(start,end,4)]+[(end,wav(end))]
        th=[3,4,5,6,5,4,3,2][f]
        if len(pts)>=2:
            m=line_mask(H,W,pts,th)
            if f>=5: m=dither(m,1-0.22*(f-4),block=3)
            bevel(c,m,ik,order=[1,2,3])
            core=line_mask(H,W,pts,1)&m
            put_mask(c,core,(li[4] if f<=3 else go[3]) if f<6 else ik[4])
        if f<=3:   # map-route dashes either side and the head
            for k in range(start,end-6,12):
                for s in (-1,1):
                    put_mask(c,line_mask(H,W,[(k,wav(k)+s*(7+f)),(k+5,wav(k)+s*(7+f))],1),go[2 if f<3 else 3])
            hx=end; sparkle(c,hx,wav(hx),[4,6,7,5][f],li)
            if f==2:
                for k in range(3): sparkle(c,60+k*80,wav(60+k*80)-1,3,go)
        if f==3:   # smear speed lines
            for k in range(8): put_mask(c,line_mask(H,W,[(30+k*32,ay-12+k%3*10),(50+k*32,ay-12+k%3*10)],1),ik[3])
        if f>=4:   # flakes peel off and float up
            for k in range(14):
                x=start-10-k*12+r.uniform(-3,3)
                if x<ax: continue
                y=wav(x)-(f-3)*3-k%3*2
                px(c,x,y,ik[3]); px(c,x+1,y,ik[2]); px(c,x,y-1,go[2] if k%4==0 else ik[2])
            if f==4: sparkle(c,284,wav(284),3,go)
        cells.append(c)
    spec=dict(id='ink-line-trail',skill_name='Margin Run: Ink Line',chant='A line on the map is a road on the ground.',element='storm',pals=['ink','gold','lightning'],fps=20,loop=False,
              anchor='left',attach='Toma\'s start point at feet/blade height; the line runs right across the platform (engine dash)',sync={'anticipation':0,'peak':2,'end':7,'hits':[2]},
              fits=['Toma Arata (toma): Margin Run dash line, Ink Mile route','map / ink / cartographer dashes'],
              sfx_hint='Pen scratch on f0-1 accelerating, a sharp ink snap with an electric zip on f2, then soft paper flutter f4-7.',
              notes='An ink line draws itself across the lane with a lightning-yellow core, gold map-route dashes either side and a glint head. It fills the lane on f2 and peels into ink flakes from left to right. Pairs with weapons/compass-knife-and-map-glyph (the X stamp).')
    return spec,cells,(ax,ay),'slashes',dict(layer='behind',character_id='toma',moves_ref='MOVES.md toma (gap) ink line trail')
# ---------------- chain-stitch-line (Kaien / dren) ----------------
def chain_stitch():
    W,H=152,140; n=12; cx,cy=76,70; cells=[]; wa=R['water']; st=R['steel']; r=rng(14)
    Z=[(36,24),(116,46),(36,68),(116,92),(36,114)]
    def path_upto(k,frac):
        P=Z[:k+1]
        if k+1<len(Z) and frac>0: P=P+[(Z[k][0]+(Z[k+1][0]-Z[k][0])*frac,Z[k][1]+(Z[k+1][1]-Z[k][1])*frac)]
        return P
    for f in range(n):
        c=blank(H,W)
        if f==0:
            sparkle(c,*Z[0],6,st); ring(c,Z[0][0],Z[0][1],6,6,1,wa[3])
        if 1<=f<=8:
            k=(f-1)//2; frac=0.5 if f%2==1 else 1.0
            P=path_upto(k,frac)
            for i in range(len(P)-1): bevel(c,line_mask(H,W,[P[i],P[i+1]],7),wa,order=[1,2,2])
            chain_along(c,P,st,L=8,step=6)
            head=P[-1]
            seg=np.array(P[-1])-np.array(P[-2]); a=math.atan2(seg[1],seg[0])
            # needle
            tip=(head[0]+np.cos(a)*7,head[1]+np.sin(a)*7)
            put_mask(c,line_mask(H,W,[(head[0]-np.cos(a)*5,head[1]-np.sin(a)*5),tip],2),st[3]); px(c,*tip,st[4])
            if f%2==0:   # pass lands: pierce flash + water spray
                spike_star(c,head[0],head[1],6,10,3,wa,order=[3,4,4]); 
                for q in range(5): drop(c,head[0]+np.cos(q*1.2+f)*9,head[1]+np.sin(q*1.2+f)*7,1.3,wa)
            else:
                sparkle(c,*tip,3,st)
        if f==9:   # pull tight: zigzag amplitude collapses toward the centre line
            P=[(cx+(x-cx)*0.4,y) for (x,y) in Z]
            for i in range(4): bevel(c,line_mask(H,W,[P[i],P[i+1]],7),wa,order=[1,2,3])
            chain_along(c,P,st,L=8,step=6)
            for (x,y) in P: sparkle(c,x,y,2,wa)
        if f==10:   # PEAK water snap: stitches close into one bright seam
            burst(c,cx,cy,10,6,54,3,wa,rot=0.1,sq=1.0)
            put_mask(c,line_mask(H,W,[(cx,18),(cx,122)],7),wa[2]); put_mask(c,line_mask(H,W,[(cx,20),(cx,120)],5),wa[3]); put_mask(c,line_mask(H,W,[(cx,22),(cx,118)],2),wa[4])
            spike_star(c,cx,cy,8,18,6,wa,order=[2,3,4,4]); disc(c,cx,cy,4,wa,order=[4,4])
        if f==11:
            put_mask(c,dither(line_mask(H,W,[(cx,26),(cx,114)],3),0.7),wa[3])
            ring(c,cx,cy,34,40,1,wa[3])
            for q in range(12): drop(c,cx+np.cos(q*0.52)*40,cy+np.sin(q*0.52)*46+6,1.5,wa)
        cells.append(c)
    spec=dict(id='chain-stitch-line',skill_name='Split Current: Chain Stitch',chant='Stay. The current holds you.',element='water',pals=['steel','water'],fps=18,loop=False,
              anchor='center',attach='target centre (chest)',sync={'anticipation':0,'peak':10,'end':11,'hits':[2,4,6,8,10]},
              fits=['Kaien (game id dren; MOVES.md entry dren): Split Current ult zigzag stitch and closing snap, Chain Needle pin line','harpoon / chain-needle users'],
              sfx_hint='Four needle-pierce + chain rattle hits on f2, f4, f6 and f8, a tightening chain creak on f9, then a big water SNAP on f10.',
              notes='The needle stitches the target in a 4-pass zigzag of chain thread over water (one hit each), the thread pulls tight on f9, and it closes into a bright water seam on f10. Replaces the "ice-shard-burst recoloured sea-green" stopgap. dren is not in data.js ALL @ 13fd501, so character_id follows MOVES.md.')
    return spec,cells,(cx,cy),'abilities',dict(layer='front',character_id='dren',moves_ref='MOVES.md dren/Kaien (gap) chain stitch line')
# ---------------- chain-wrap-bind (Vorr) ----------------
def chain_wrap():
    W,H=136,176; n=10; cx,cy=68,92; cells=[]; st=R['steel']; li=R['lightning']; r=rng(15)
    y0,y1=146,40; turns=3.2
    def helix(prog,rad,phase=0.0):
        th=np.linspace(0,turns*TAU*prog,int(600*prog)+2)+phase
        ys=y0+(y1-y0)*th/(turns*TAU)
        return th,cx+np.cos(th)*rad,ys-0+np.sin(th)*rad*0.28,np.sin(th)
    def draw_coil(c,prog,rad,dim=False,phase=0.0,flash=False):
        th,xs,ys,dep=helix(prog,rad,phase)
        back=[]; front=[]
        # continuous strand under the links: back half thin and dark, front half thicker
        for i in range(0,len(th)-6,6):
            seg=[(xs[i],ys[i]),(xs[i+6],ys[i+6])]
            if dep[i]>0: bevel(c,line_mask(H,W,seg,3),(li if flash else st),order=[1,2])
            else: put_mask(c,line_mask(H,W,seg,2),R['iron'][0])
        for i in range(0,len(th)-1,5):
            (front if dep[i]>0 else back).append(i)
        for i in back:
            a=math.atan2(ys[i+1]-ys[i],xs[i+1]-xs[i]); chain_link(c,xs[i],ys[i],a,7,R['iron'],flat=(i//5)%2==1)
        for i in front:
            a=math.atan2(ys[i+1]-ys[i],xs[i+1]-xs[i]); chain_link(c,xs[i],ys[i],a,8,li[1:6] if flash else st[0:5],flat=(i//5)%2==1)
        return xs[-1],ys[-1]
    for f in range(n):
        c=blank(H,W)
        if f==0:   # flail head flying in from the left, chain trailing
            P=[(4,40),(30,60),(54,80)]; chain_along(c,P,st,L=8,step=6)
            disc(c,58,84,6,st,order=[0,1,2,3]); sparkle(c,60,82,3,li)
            for k in range(3): put_mask(c,line_mask(H,W,[(30+k*4,96+k*3),(50+k*4,96+k*3)],1),st[2])
        if 1<=f<=5:
            prog=[0,0.35,0.7,1.0,1.0,1.0][f]; rad=34-(f>=4)*2
            ex,ey=draw_coil(c,prog,rad)
            disc(c,ex,ey,5,st,order=[0,1,2,3])
            if f==3:
                spike_star(c,ex,ey,8,14,4,li,order=[3,4,5]); 
            for k in range(f):
                th=r.uniform(0,TAU); yy_=r.uniform(y1,y0)
                zz=[(cx+np.cos(th)*rad,yy_),(cx+np.cos(th)*rad+4,yy_-5),(cx+np.cos(th)*rad-1,yy_-9),(cx+np.cos(th)*rad+3,yy_-14)]
                put_mask(c,line_mask(H,W,zz,1),li[4])
        if f==6:   # PEAK: tighten with a lightning flash
            burst(c,cx,cy,12,8,64,3,li,rot=0.13,sq=1.3)
            draw_coil(c,1.0,24,flash=True)
            spike_star(c,cx,cy,10,20,7,li,order=[3,4,5,5])
        if f>=7:
            t=(f-6)/3
            draw_coil(c,1.0,22)
            if f==9:
                m=c[...,3]>0; keep=dither(m,0.55,block=3); c[m&~keep,3]=0
            for k in range(4-(f-7)):
                th=k*1.6+f; yy_=y1+10+k*26
                zz=[(cx+np.cos(th)*24,yy_),(cx+np.cos(th)*24+5,yy_-4),(cx+np.cos(th)*24+1,yy_-9)]
                put_mask(c,line_mask(H,W,zz,1),li[4] if f<9 else li[3])
        cells.append(c)
    spec=dict(id='chain-wrap-bind',skill_name='Bind the Name',chant='Your name. I have it now.',element='storm',pals=['steel','iron','lightning'],fps=16,loop=False,
              anchor='center',attach='target centre; the chain arrives from Vorr\'s side (left)',sync={'anticipation':0,'peak':6,'end':9,'hits':[3,6]},
              fits=['Vorr (vorr): Bind the Name skill (wrap, then the chain hauls him in)','chain / kusarigama binds'],
              sfx_hint='Chain whirr f0-2 with rattles, a clank as the wrap closes on f3, crackling links f4-5, a hard tightening crunch + thunder snap on f6, then fizzle.',
              notes='The flail head flies in and the chain coils up round the target in a 3-turn helix (links behind are darker), closing on f3 (hit 1). Lightning crawls along it, and it tightens with a flash on f6 (hit 2), then holds and fizzles. This is a bind, not a stun: no turn is skipped. Pair it with status/guard-break as MOVES.md says.')
    return spec,cells,(cx,cy),'abilities',dict(layer='front',character_id='vorr',moves_ref='MOVES.md vorr (gap) chain-wrap bind effect')
EFFECTS={'anchor-splash':anchor_splash,'ink-tentacle':ink_tentacle,'ink-line-trail':ink_line,'chain-stitch-line':chain_stitch,'chain-wrap-bind':chain_wrap}
if __name__=='__main__':
    for k in (sys.argv[1:] or EFFECTS):
        spec,cells,anc,cat,extra=EFFECTS[k]()
        m=make(spec,cells,anc,cat,extra); print('ok',cat+'/'+k,m['frames'],m['cell'])
