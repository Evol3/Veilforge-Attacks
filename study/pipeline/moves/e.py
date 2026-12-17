from mlib import *
import sys
def ease_out(t): return 1-(1-t)**2.2
# ---------------- constellation-lines (Ruri / reika) ----------------
def constellation():
    W,H=208,144; n=12; cx,cy=104,72; cells=[]; sa=R['sapphire']; pe=R['pearl']
    S=[(44,46),(92,22),(156,36),(170,96),(84,112)]   # five points touched in the air
    E=[(0,1),(1,2),(2,3),(3,4),(4,0)]
    def glow_line(c,p,q,w,inner):
        bevel(c,line_mask(H,W,[p,q],w),sa,order=inner)
    for f in range(n):
        c=blank(H,W)
        nst=min(5,f+1); nln=max(0,min(5,f-4))
        if f<=8:
            for i in range(nln): glow_line(c,S[E[i][0]],S[E[i][1]],4,[1,2,4,5])
            if 5<=f<=8:   # the line being drawn has a travelling spark
                i=f-5; p,q=S[E[i][0]],S[E[i][1]]; sparkle(c,q[0],q[1],5,pe)
            for i in range(nst):
                s=6 if i==f else 4
                spike_star(c,S[i][0],S[i][1],4,s+4,2.0,sa,order=[2,3,4,5],rot=0.0); spike_star(c,S[i][0],S[i][1],4,s,1.5,pe,order=[3,4,5],rot=0.785); disc(c,S[i][0],S[i][1],1.5,pe,order=[5])
                if i==f: ring(c,S[i][0],S[i][1],7,7,1,sa[3])
        if f==9:   # PEAK: the constellation lights and strikes
            for (a,b) in E: glow_line(c,S[a],S[b],5,[2,3,4,5,5])
            for (x,y) in S:
                burst(c,x,y,8,3,22,2.4,sa,rot=0.39); spike_star(c,x,y,4,12,3,pe,order=[3,4,5]); disc(c,x,y,3,pe,order=[5])
            spike_star(c,cx,cy+2,8,18,6,sa,order=[2,3,4,5]); disc(c,cx,cy+2,4,pe,order=[4,5])
        if f>=10:
            k=f-9
            for (a,b) in E:
                m=line_mask(H,W,[S[a],S[b]],3 if k==1 else 1); put_mask(c,dither(m,0.8 if k==1 else 0.45),sa[3 if k==1 else 2])
            for (x,y) in S:
                ring(c,x,y,8+6*k,8+6*k,1,sa[3] if k==1 else sa[2])
                for q in range(4): px(c,x+np.cos(q*1.57+0.6)*(6+5*k),y+np.sin(q*1.57+0.6)*(6+5*k)+3*k,pe[4])
        cells.append(c)
    spec=dict(id='constellation-lines',skill_name='Constellation Draw',chant='Five lights, one name. Shine on them.',element='water',pals=['sapphire','pearl'],fps=14,loop=False,
              anchor='center',attach='the centre of the enemy line (it spans the whole group)',sync={'anticipation':0,'peak':9,'end':11,'hits':[9]},
              fits=['Ruri Caelestis (game id reika): Constellation Draw skill; the star-chart layer for the Heavenfall Chart charge','astral / star mages'],
              sfx_hint='Five rising crystal pings on f0-4 (one per star), soft drawn-line shimmers f5-8, then a big chord + crystal crash on f9.',
              notes='Five stars appear one per frame, glowing sapphire lines join them one per frame (with a spark on the drawing end), and on f9 the whole figure flashes with rays from every star and hits all enemies. Rings and glitter afterwards. Also covers the roster-tracker note that the constellation is missing from her sprite (use it as a separate layer).')
    return spec,cells,(cx,cy),'magic',dict(layer='front',character_id='reika',moves_ref='MOVES.md ruri-caelestis (gap) constellation lines')
# ---------------- starfall (Ruri / reika) ----------------
def starfall():
    W,H=272,208; n=12; gy=194; cells=[]; sa=R['sapphire']; pe=R['pearl']; r=rng(71)
    stars=[(70,4,9),(150,6,11),(220,8,10)]   # (landing x, landing frame, size)
    ang=np.deg2rad(62); dx,dy=-np.cos(ang),-np.sin(ang)   # direction back up the trail
    small=[(r.uniform(20,250),r.uniform(0,n),r.uniform(0,1)) for _ in range(10)]
    for f in range(n):
        c=blank(H,W)
        for (x0,t0,u) in small:   # background shooting stars
            k=(f-t0)
            if 0<=k<3:
                hx=x0+k*14; hy=20+u*80+k*26
                put_mask(c,line_mask(H,W,[(hx+dx*18,hy+dy*18),(hx,hy)],1),sa[2]); px(c,hx,hy,pe[4])
        for j,(lx,lf,s) in enumerate(stars):
            k=f-lf
            if -3<=k<0:   # falling
                d=-k*58; hx=lx+dx*d*0.6; hy=gy-8+dy*d*0.6*1.25
                tail=[(hx+dx*60+dy*3,hy+dy*60-dx*3),(hx+dy*s*0.6,hy-dx*s*0.6),(hx-dy*s*0.6,hy+dx*s*0.6)]
                tail=[(hx+dx*70,hy+dy*70)]+[(hx-dy*s*0.55,hy+dx*s*0.55),(hx+dy*s*0.55,hy-dx*s*0.55)]
                bevel(c,poly_mask(H,W,tail),sa,order=[1,2,3,4])
                spike_star(c,hx,hy,5,s+2,s*0.45,pe,order=[1,2,3,4,5],rot=f*0.4); disc(c,hx,hy,s*0.3,pe,order=[5])
            if k==0:   # impact
                burst(c,lx,gy-10,12,4,60,3.4,sa,rot=0.2,sq=0.8)
                spike_star(c,lx,gy-10,8,s+12,s*0.6,pe,order=[2,3,4,5,5]); disc(c,lx,gy-10,5,pe,order=[4,5])
                bevel(c,ellipse_mask(H,W,lx,gy,34,6),sa,order=[1,2,3])
            if 1<=k<=4:
                ring(c,lx,gy-2,20+k*12,5+k*2.2,2 if k<3 else 1,sa[3] if k<3 else sa[2])
                for q in range(7):
                    a=-np.pi*(q+0.5)/7; d=10+k*9
                    x=lx+np.cos(a)*d; y=gy-10+np.sin(a)*d*0.9+k*k*2.5
                    if k==4 and q%2: continue
                    spike_star(c,x,y,4,3,1,sa,order=[3,4]) if k<3 else px(c,x,y,sa[4])
                if k==1: spike_star(c,lx,gy-10,6,s,3,sa,order=[2,3,4])
        if f==0:
            for q in range(6): sparkle(c,40+q*40,14+(q%3)*10,3,pe)
        cells.append(c)
    spec=dict(id='starfall',skill_name='Heavenfall Chart: Starfall',chant='The chart is drawn. Fall, heaven, on every name.',element='water',pals=['sapphire','pearl'],fps=16,loop=False,
              anchor='ground',attach='ground line under the middle of the enemy line (the three stars land at -62/+18/+88 art px from the anchor)',sync={'anticipation':1,'peak':8,'end':11,'hits':[4,6,8]},
              fits=['Ruri Caelestis (game id reika): Heavenfall Chart ult release, starfall sweep across all enemies','meteor / astral AoE ults'],
              sfx_hint='A rising whistle from f1, three crystal meteor booms on f4, f6 and f8 (the last the biggest), glittering debris after.',
              notes='Three sapphire stars streak down at 62 degrees with pearl cores and long tails, sweeping left to right: they land on f4, f6 and f8 with ray bursts, ground rings and star-shard debris. Background shooting stars fill the sky. Use it with constellation-lines as the chart charge. Replaces the "lightning-strike recoloured sapphire" stopgap.')
    return spec,cells,(136,gy),'magic',dict(layer='front',character_id='reika',moves_ref='MOVES.md ruri-caelestis (gap) starfall')
# ---------------- aurora-claw-trail (Saeka / ginka) ----------------
def aurora_claw():
    W,H=176,160; n=10; cx,cy=88,80; cells=[]
    ramps=[R['teal'],R['wind'],R['aurora_v']]
    swipes=[(1,(150,-60),(-1,1)),(4,(30,-60),(1,1)),(7,(40,130),(1,-1.2))]   # (peak frame, arc centre offset, dir)
    def claws(c,pk,k):
        _,(ox,oy),(sx,sy)=swipes[pk]
        # three parallel crescents swept about a far-away centre -> gentle curves
        ccx=cx+ox; ccy=cy+oy
        base=math.atan2(cy-ccy,cx-ccx)
        span=0.62; rad=np.hypot(cx-ccx,cy-ccy)
        prog=[0.45,1.0,1.0,1.0][k]; th=[3,5,4,2][k]
        for j in range(3):
            rr=rad+(j-1)*11
            a0=base-span*sx; a1=base+span*sx*(2*prog-1)
            if sx<0: a0,a1=a1,a0
            pts=crescent_pts(ccx,ccy,rr+th/2,th,min(a0,a1),max(a0,a1),head=0.75 if sx>0 else 0.25)
            m=poly_mask(H,W,pts)
            ramp=ramps[(j+pk)%3]
            if k==3: m=dither(m,0.5,block=2)
            order=[1,2,3,4,5][:max(2,5-k)] if k<3 else [1,2]
            bevel(c,m,ramp,order=[min(o,len(ramp)-1) for o in order])
            if k==1:
                e=crescent_pts(ccx,ccy,rr+th/2,1,min(a0,a1),max(a0,a1),head=0.5)
                put_mask(c,poly_mask(H,W,e),ramp[-1])
    for f in range(n):
        c=blank(H,W)
        for pk,(p,_,_) in enumerate(swipes):
            k=f-p+1
            if 0<=k<=3: claws(c,pk,k)
            elif k>3 and f<=8 and pk<2:   # faint crossing scars stay until the last swipe lands
                pass
        for pk,(p,_,_) in enumerate(swipes):
            if f==p:
                spike_star(c,cx,cy,8,13+pk*3,4,ramps[pk],order=[2,3,4,5]); disc(c,cx,cy,3,ramps[pk],order=[4,5])
                for q in range(6): sparkle(c,cx+np.cos(q*1.05+pk)*28,cy+np.sin(q*1.05+pk)*24,2,ramps[(q+pk)%3])
            if f==p+2:
                for q in range(8):
                    a=q*0.785+pk; px(c,cx+np.cos(a)*36,cy+np.sin(a)*30-4,ramps[q%3][-1]); px(c,cx+np.cos(a)*36,cy+np.sin(a)*30-5,ramps[q%3][3])
        if f==9:
            for q in range(10):
                a=q*0.63; px(c,cx+np.cos(a)*44,cy+np.sin(a)*36-10,ramps[q%3][3])
        cells.append(c)
    spec=dict(id='aurora-claw-trail',skill_name='Aurora Fang',chant='Run with me, northern lights.',element='lightning',pals=['teal','wind','aurora_v'],fps=20,loop=False,
              anchor='center',attach='target hit point',sync={'anticipation':0,'peak':7,'end':9,'hits':[1,4,7]},
              fits=['Saeka de Colmillo (game id ginka): triple swipe basic, Aurora Fang skill (crossing aurora trails), Northern Howl combo','claw / gauntlet brawlers'],
              sfx_hint='Three claw rips on f1, f4 and f7 (left, right, rising), each with a shimmering airy chime tail; f7 is the heaviest.',
              notes='Three claw combos (left, right, then a rising swipe), each three parallel crescents banded teal / green / violet like an aurora, with a hit star and colour glitter. Raf\'s approved tweak from MOVES.md. weapons/claw-rake is the neutral base; this is the aurora character version.')
    return spec,cells,(cx,cy),'slashes',dict(layer='front',character_id='ginka',moves_ref='MOVES.md saeka-de-colmillo (gap) aurora claw trail')
# ---------------- water-dome (Shizuku) ----------------
def water_dome():
    W,H=168,160; n=12; gx,gy=84,146; cells=[]; wa=R['water']; r=rng(81)
    RX,RY=56,64
    def dome(c,rx,ry,hl_a,flash=False):
        yy,xx=grid(H,W)
        d=np.sqrt(((xx-gx)/rx)**2+((yy-gy)/ry)**2)
        up=yy<=gy
        rim=up&(d<=1.0)&(d>=1-4.0/min(rx,ry))
        bevel(c,rim,wa,order=[1,2,3] if not flash else [2,3,4])
        inner=up&(d<1-4.0/min(rx,ry))&(d>0.15)
        put_mask(c,dither(inner&(d>0.82),0.35 if not flash else 0.6,block=2),wa[2])
        # highlight arc sweeping round the dome
        for da in np.linspace(-0.35,0.35,14):
            a=hl_a+da; x=gx+np.cos(a)*(rx-6); y=gy-abs(np.sin(a))*(ry-6)
            px(c,x,y,wa[4]); px(c,x+1,y,wa[3])
        bevel(c,ellipse_mask(H,W,gx,gy,rx+4,5),wa,order=[0,1,2])
    for f in range(n):
        c=blank(H,W)
        if f<=2:   # coil rises in a spiral
            prog=(f+1)/3
            th=np.linspace(0,TAU*2.5*prog,120)
            xs=gx+np.cos(th)*RX*0.85; ys=gy-th/(TAU*2.5)*RY*1.1+np.sin(th)*6
            dep=np.sin(th)
            for i in range(0,len(th)-4,4):
                put_mask(c,line_mask(H,W,[(xs[i],ys[i]),(xs[i+4],ys[i+4])],4 if dep[i]>0 else 2),wa[3] if dep[i]>0 else wa[1])
            sparkle(c,xs[-1],ys[-1],4,wa)
            bevel(c,ellipse_mask(H,W,gx,gy,RX*0.9,4),wa,order=[0,1])
        if f==3:
            dome(c,RX*0.96,RY*0.9,np.pi*0.25,flash=True)
            for q in range(10): drop(c,gx+np.cos(-q*0.33)*(RX+4),gy-8+np.sin(-q*0.33)*(RY+2),1.4,wa)
        if 4<=f<=7:   # hold: seamless 4-frame shimmer (highlight turns a quarter cycle per frame)
            a=np.pi*(0.2+0.6*((f-4)/4.0)); dome(c,RX,RY,a)
            for q in range(3):
                k=((f-4)+q*1.33)%4/4.0; y=gy-8-k*RY*0.9; x=gx+np.sin(q*2.1+k*TAU)*RX*0.5
                px(c,x,y,wa[4])
        if f==8:   # bulge before the burst
            dome(c,RX*1.06,RY*1.04,np.pi*0.5,flash=True); disc(c,gx,gy-RY*0.5,4,wa,order=[3,4])
        if f==9:   # PEAK burst outward
            burst(c,gx,gy-30,14,RY*0.4,RY*1.2,3.2,wa,rot=0.1,sq=0.9)
            ring(c,gx,gy-2,RX+14,12,3,wa[3]); ring(c,gx,gy-2,RX+8,9,1,wa[4])
            for q in range(14):
                a=-np.pi*q/13; drop(c,gx+np.cos(a)*(RX+8),gy-6+np.sin(a)*(RY+6),2.2,wa,ang=a)
        if f>=10:
            k=f-9
            ring(c,gx,gy-1,RX+14+k*10,12+k*2,1,wa[3] if k==1 else wa[2])
            for q in range(14):
                if k==2 and q%2: continue
                a=-np.pi*q/13; d=RX+8+k*14
                x=gx+np.cos(a)*d; y=gy-6+np.sin(a)*(RY+6+k*10)+k*k*10
                if y<gy and 3<x<W-4: drop(c,x,y,1.8 if k==1 else 1.3,wa,ang=a+0.6*k)
        cells.append(c)
    spec=dict(id='water-dome',skill_name='Stillwater Coil',chant='Still water, hold the line.',element='water',pals=['water'],fps=14,loop=False,
              anchor='ground',attach='ground under Shizuku (the dome surrounds her)',sync={'anticipation':0,'peak':9,'end':11,'hits':[9],'hold':[4,7]},
              fits=['Shizuku Rei (shizuku): Stillwater Coil barrier dome (taunt and guard) and its outward ring burst','water shields / barrier domes'],
              sfx_hint='Rising water swirl f0-2, a glassy water seal on f3, a soft held hum f4-7 (loopable), a swelling gulp on f8, then a big splash burst on f9.',
              notes='The coil spirals up (f0-2), seals into a water dome (f3), and holds with a sweeping highlight. Frames 4-7 loop seamlessly (sync.hold) for as long as the guard lasts; then it bulges (f8) and bursts outward in a ring of drops (f9). The dome interior is mostly empty, so Shizuku stays visible. Draw it in the front layer.')
    return spec,cells,(gx,gy),'abilities',dict(layer='front',character_id='shizuku',moves_ref='MOVES.md shizuku-rei (gap) water dome')
EFFECTS={'constellation-lines':constellation,'starfall':starfall,'aurora-claw-trail':aurora_claw,'water-dome':water_dome}
if __name__=='__main__':
    for k in (sys.argv[1:] or EFFECTS):
        spec,cells,anc,cat,extra=EFFECTS[k]()
        m=make(spec,cells,anc,cat,extra); print('ok',cat+'/'+k,m['frames'],m['cell'])
