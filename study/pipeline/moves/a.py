from mlib import *
import sys
OUT={}
def ease_out(t): return 1-(1-t)**2.2
# ---------------- snip-flash (Renka) ----------------
def snip_flash():
    W,H=104,80; n=8; px0,py0=28,40; cells=[]
    ru=R['ruby']; mg=R['magenta']; r=rng(3)
    petals=[(r.uniform(0,TAU),r.uniform(20,44),r.uniform(-0.4,0.4)) for _ in range(14)]
    def blade(img,ang,L,wd,ramp):
        ca,sa=np.cos(ang),np.sin(ang)
        tip=(px0+ca*L,py0+sa*L); b1=(px0-sa*wd,py0+ca*wd); b2=(px0+sa*wd*0.2,py0-ca*wd*0.2)
        bevel(img,poly_mask(H,W,[b1,tip,b2,(px0-ca*4,py0-sa*4)]),ramp,order=[1,2,3,4])
    for f in range(n):
        c=blank(H,W)
        if f<=2:
            op=[0.62,0.32,0.08][f]; L=[58,64,68][f]
            if f>=1:   # smear wedge between the closing blades
                prev=[0.62,0.32][f-1]
                for s in (-1,1):
                    a1=op+(prev-op)*0.55
                    pts=[(px0+4*np.cos(s*op),py0+4*np.sin(s*op))]+[(px0+np.cos(s*a)*L*0.97,py0+np.sin(s*a)*L*0.97) for a in np.linspace(op,a1,6)]
                    m=poly_mask(H,W,pts); bevel(c,m,mg,order=[1,2,3,4])
            blade(c,-op,L,3,ru); blade(c,op,L,3,ru)
            if f==0:
                sparkle(c,px0+np.cos(-op)*L,py0+np.sin(-op)*L,3,ru); sparkle(c,px0+np.cos(op)*L,py0+np.sin(op)*L,3,ru)
            if f==2:
                sparkle(c,px0+52,py0,5,mg); sparkle(c,px0+30,py0,3,ru)
            disc(c,px0,py0,3,R['gold'],order=[1,3,4])
        if f==3:   # PEAK: closing snip, white-hot horizontal cut
            burst(c,66,40,10,4,30,3.2,mg,rot=0.3)
            spike_star(c,66,40,8,14,4,ru,rot=0.2,order=[2,3,4,5])
            m=line_mask(H,W,[(6,40),(98,40)],5); put_mask(c,m,ru[2])
            put_mask(c,line_mask(H,W,[(8,40),(96,40)],3),ru[4]); put_mask(c,line_mask(H,W,[(12,40),(92,40)],1),ru[5])
            disc(c,66,40,4,ru,order=[4,5,5])
        if f>=4:
            t=(f-4)/3.0
            rr=10+t*14; m=ring_mask(H,W,66,40,rr,rr*0.75,2 if f<6 else 1); put_mask(c,dither(m,1-0.3*(f-4)) if f>4 else m,(mg[3] if f<6 else mg[2]))
            if f<=5:   # cut line splitting into two thin threads drifting apart
                g=1+f-4
                for s in (-1,1):
                    put_mask(c,dither(line_mask(H,W,[(10+8*t,40+s*g),(94-8*t,40+s*g)],1),1-0.35*(f-4)),ru[4] if f==4 else ru[3])
            else:
                for k in range(6):
                    x0=14+k*14+(f-6)*3; put_mask(c,line_mask(H,W,[(x0,40),(x0+5-2*(f-6),40)],1),ru[3])
            for i,(a,d,sp) in enumerate(petals):
                dd=d*ease_out(min(1,(t+0.25)))*0.9; x=66+np.cos(a)*dd; y=40+np.sin(a)*dd*0.7+t*t*10
                if f==7 and i%2: continue
                col=mg[4] if (i+f)%3==0 else mg[3]
                px(c,x,y,col); px(c,x+1,y,mg[2]); px(c,x,y+1,mg[2])
            if f==4: sparkle(c,66,40,6,ru)
            if f==5: sparkle(c,72,34,3,mg)
        cells.append(c)
    spec=dict(id='snip-flash',skill_name='Thread Cutter: Snip',chant='One thread, one cut.',element='fire',pals=['ruby','magenta','gold'],fps=20,loop=False,
              anchor='center',attach='target hit point (centre of the cut line)',sync={'anticipation':1,'peak':3,'end':7,'hits':[3]},
              fits=['Renka Kuro (renka): Thread Cutter closing snip, basic snips','scissor blades / shears users'],
              sfx_hint='Metallic scissor shing on f0-2 rising, a hard bright SNIP on f3, then a soft ruby shimmer tail.',
              notes='Blades converge on a pivot at the left (f0-2), white-hot horizontal snip on f3, threads split and petal sparks fall f4-7. Ruby/magenta to match ruby-lotus-severance.')
    return spec,cells,(66,40),'impacts',dict(layer='front',character_id='renka',moves_ref='MOVES.md renka-kuro (gap) snip flash')
# ---------------- paw-print-hit-spark (Tamao / mikan) ----------------
def paw_print():
    W,H=72,72; n=7; cx,cy=36,36; cells=[]; go=R['gold']; li=R['lightning']
    def paw(c,s,ramp,order,t=1.0,dy=0):
        m=ellipse_mask(H,W,cx,cy+6*s+dy,8.5*s,6.8*s)
        for (tx,ty) in ((-10.5,-4.5),(-4.2,-10.5),(4.2,-10.5),(10.5,-4.5)):
            m|=ellipse_mask(H,W,cx+tx*s,cy+ty*s+dy,3.6*s,4.2*s)
        if t<1: m=dither(m,t)
        bevel(c,m,ramp,order=order)
        if t>=1:
            px(c,cx-3*s,cy+3*s+dy,ramp[-1]); px(c,cx-2*s,cy+3*s+dy,ramp[-1])
    for f in range(n):
        c=blank(H,W)
        if f==0:
            sparkle(c,cx,cy,5,li); burst(c,cx,cy,4,2,10,1.2,go,rot=0.78)
        if f==1:
            burst(c,cx,cy,8,4,32,3.0,go,rot=0.2); spike_star(c,cx,cy,8,16,6,li,order=[3,4,5,5])
            paw(c,0.7,go,[2,3,4,4])
            disc(c,cx,cy,5,li,order=[4,5,5])
        if f==2:
            burst(c,cx,cy,8,18,34,2.2,go,rot=0.2)
            ring(c,cx,cy,20,20,2,go[3]); paw(c,1.15,go,[0,2,3,3,4])
        if f==3:
            ring(c,cx,cy,26,26,1,go[2]); paw(c,1.05,go,[0,1,2,3,3])
            for a in range(6): sparkle(c,cx+np.cos(a*1.05+0.3)*27,cy+np.sin(a*1.05+0.3)*27,2,li)
        if f==4:
            paw(c,1.0,go,[0,1,2,2],t=0.75,dy=1)
            for a in range(6): px(c,cx+np.cos(a*1.05+0.5)*30,cy+np.sin(a*1.05+0.5)*30,li[4])
        if f==5: paw(c,0.98,go,[0,1,1],t=0.4,dy=2)
        if f==6:
            paw(c,0.96,go,[0,1],t=0.15,dy=3); sparkle(c,cx+12,cy-14,2,go)
        cells.append(c)
    spec=dict(id='paw-print-hit-spark',skill_name='Nine Lives: Paw Strike',chant=None,element='storm',pals=['gold','lightning'],fps=20,loop=False,
              anchor='center',attach='target hit point',sync={'anticipation':0,'peak':1,'end':6,'hits':[1]},
              fits=['Tamao Zarpa (game id mikan, storm): dash-slash and dagger hits (Raf-approved paw-print tweak)','cat-themed fighters, cute crit marker'],
              sfx_hint='Bright tick on f0, a punchy pop with a tiny bell chime on f1, then a soft fade.',
              notes='Hit spark that stamps a gold paw print (4 toe beans + pad) on the target. Element follows the game (mikan is storm); MOVES.md lists Tamao as flame, so for a fire tint swap lightning -> fire.')
    return spec,cells,(cx,cy),'impacts',dict(layer='front',character_id='mikan',moves_ref='MOVES.md tamao-zarpa (gap) paw-print hit spark')
# ---------------- gold-feather-burst (Suzume) ----------------
def gold_feather():
    W,H=136,120; n=10; cx,cy=68,56; cells=[]; go=R['gold']; li=R['lightning']; r=rng(11)
    fe=[(i*TAU/12+r.uniform(-0.2,0.2),r.uniform(30,48),r.uniform(13,18),r.uniform(-1,1),r.uniform(0,TAU)) for i in range(12)]
    for f in range(n):
        c=blank(H,W)
        if f==0:
            sparkle(c,cx,cy,6,go)
            for a in range(8): put_mask(c,line_mask(H,W,[(cx+np.cos(a*0.785)*14,cy+np.sin(a*0.785)*14),(cx+np.cos(a*0.785)*8,cy+np.sin(a*0.785)*8)],1),go[3])
        if f==1:
            burst(c,cx,cy,12,4,44,3.0,go,rot=0.1); spike_star(c,cx,cy,12,20,7,go,order=[2,3,4,4]); disc(c,cx,cy,6,li,order=[4,5,5])
            for (a,d,L,sp,ph) in fe: draw_feather(c,cx+np.cos(a)*10,cy+np.sin(a)*10,a,L*0.7,3.4,go,order=[2,3,4])
        if f>=2:
            t=(f-1)/8.0
            if f<=3: ring(c,cx,cy,22+12*(f-2),20+10*(f-2),2 if f==2 else 1,go[3] if f==2 else go[2])
            for i,(a,d,L,sp,ph) in enumerate(fe):
                dd=10+d*ease_out(min(1,t*1.6)); fall=max(0,t-0.3)**1.5*34
                x=cx+np.cos(a)*dd+np.sin(ph+f*0.9)*3*min(1,t*2); y=cy+np.sin(a)*dd*0.85+fall
                ang=a*(1-min(1,t*1.4))+(np.pi/2+0.6*np.sin(ph+f*0.8))*min(1,t*1.4)   # tumbling, then hangs quill-up
                if f>=8 and (i+f)%3==0: continue
                ramp=go if f<7 else go[:4]
                if f==9: ramp=go[:3]
                draw_feather(c,x,y,ang+np.pi,L*(1-0.15*t),3.8,ramp,spine=go[4] if f<8 else go[3],order=[1,2,3,3][:len(ramp)] if f<7 else [1,2,2])
            if f<=6:
                for k in range(4):
                    a=k*1.57+f*0.6; sparkle(c,cx+np.cos(a)*(18+f*5),cy+np.sin(a)*(14+f*4),2,li)
        cells.append(c)
    spec=dict(id='gold-feather-burst',skill_name='Gold Sparrow Storm: Feather Burst',chant='Fly, little thunder.',element='storm',pals=['gold','lightning'],fps=18,loop=False,
              anchor='center',attach='target hit point (or Suzume for the ult charge)',sync={'anticipation':0,'peak':1,'end':9,'hits':[1]},
              fits=['Suzume Kogane (suzume): Sparrow Flurry hits, Gold Sparrow Storm charge and finisher','feather / bird themed fighters'],
              sfx_hint='Wind snap and spark on f1, then a soft flutter of feathers (paper flaps) fading to f9.',
              notes='Twelve gold feathers burst out on f1, tumble outward, then hang quill-up and drift down with a sway. Small lightning sparks for the storm element.')
    return spec,cells,(cx,cy),'impacts',dict(layer='front',character_id='suzume',moves_ref='MOVES.md suzume-kogane (gap) gold feather burst')
# ---------------- raven-feather-burst (Shiden / rook) ----------------
def raven_feather():
    W,H=152,128; n=12; cx,cy=76,62; cells=[]; rv=R['raven']; li=R['lightning']; r=rng(21)
    fe=[(i*TAU/12+r.uniform(-.2,.2),r.uniform(18,30),r.uniform(14,19),r.uniform(0,TAU)) for i in range(12)]
    for f in range(n):
        c=blank(H,W)
        if f<=3:   # whirl: feathers spiral in tighter and faster
            spin=f*0.9; rad_k=1.2-0.15*f
            if f>=1: ring(c,cx,cy,24*rad_k+6,(24*rad_k+6)*0.6,1,R['hush'][3])
            for i,(a,d,L,ph) in enumerate(fe):
                aa=a+spin; dd=d*rad_k+4; x=cx+np.cos(aa)*dd*1.2; y=cy+np.sin(aa)*dd*0.6-f*1.5
                draw_feather(c,x,y,aa+np.pi/2,L*(0.7+0.1*f),4.0,rv,spine=R['hush'][4],order=[3,1,2,2,3])
            for k in range(2+f): sparkle(c,cx+np.cos(k*2.4+f)*26,cy+np.sin(k*2.4+f)*14,2 if f<3 else 3,li)
            if f==3: disc(c,cx,cy,5,li,order=[2,4,5])
        if f==4:   # PEAK: black-and-yellow storm burst, feathers thrown out
            burst(c,cx,cy,12,6,58,3.5,li,rot=0.2,thr=[0.08,0.2,0.34,0.5,0.68,0.85])
            spike_star(c,cx,cy,10,22,9,R['hush'],order=[1,2,3,4,5])
            disc(c,cx,cy,7,li,order=[3,4,5,5])
            for i,(a,d,L,ph) in enumerate(fe):
                draw_feather(c,cx+np.cos(a)*(d+14),cy+np.sin(a)*(d+14)*0.7,a,L,4.2,rv,spine=li[4],order=[3,1,2,2,3])
        if f>=5:
            t=(f-4)/7.0
            if f<=7: ring(c,cx,cy,30+14*(f-5),(30+14*(f-5))*0.65,2 if f==5 else 1,li[3] if f==5 else R['hush'][3])
            for i,(a,d,L,ph) in enumerate(fe):
                if i==0: continue
                dd=d+14+30*ease_out(min(1,t*1.5)); fall=max(0,t-0.2)*30
                x=cx+np.cos(a)*dd; y=cy+np.sin(a)*dd*0.7+fall
                if f>=9 and (i+f)%2==0: continue
                if f==11 and i%3: continue
                ang=a*(1-min(1,t*1.3))+(np.pi/2+0.5*np.sin(ph+f))*min(1,t*1.3)
                draw_feather(c,x,y,ang+np.pi,L*(1-0.2*t),4.0,rv,spine=R['hush'][4] if f<9 else rv[4],order=[3,1,2,2] if f<9 else [2,1,1])
            # the one black feather that settles (finisher beat)
            yy_=cy-34+t*44; xx_=cx+np.sin(f*0.9)*8
            draw_feather(c,xx_,yy_,np.pi/2+0.5*np.sin(f*0.9+1)+np.pi,20,5.0,rv,spine=li[4],order=[4,1,2,3,3])
            if f<=7: sparkle(c,cx+np.cos(f)*40,cy+np.sin(f)*22,2,li)
        cells.append(c)
    spec=dict(id='raven-feather-burst',skill_name='Last Feather',chant='Hold your breath. Even the wind waits.',element='storm',pals=['raven','hush','lightning'],fps=16,loop=False,
              anchor='center',attach='Shiden (ult charge, centred on his chest) or the target',sync={'anticipation':0,'peak':4,'end':11,'hits':[4]},
              fits=['Shiden (game id rook): Last Feather ult charge (feathers whirl), release burst and the single feather that lands','raven / crow themed fighters'],
              sfx_hint='Rising feather whoosh f0-3, a dark crack with an electric snap on f4, then rustle and one soft feather landing.',
              notes='Raven feathers whirl in (f0-3), burst out in a black-and-yellow storm flash (f4), then drift; one large feather settles through the cell (finisher beat). Black feathers get a light violet rim so they read on dark stages.')
    return spec,cells,(cx,cy),'abilities',dict(layer='front',character_id='rook',moves_ref='MOVES.md rook/Shiden (gap) raven feather burst')
# ---------------- glass-vial-pop (Seiran / ivyne) ----------------
def glass_vial():
    W,H=104,104; n=9; cx,cy=52,54; cells=[]; gl=R['glass']; se=R['serum']; r=rng(5)
    sh=[(r.uniform(0,TAU),r.uniform(26,42),r.uniform(2.5,4.5),r.uniform(0,TAU)) for _ in range(12)]
    dr=[(r.uniform(-np.pi,0),r.uniform(18,34),r.uniform(1.2,2.4)) for _ in range(12)]
    def shard(c,x,y,s,rot,ramp):
        pts=[(x+np.cos(rot)*s,y+np.sin(rot)*s),(x+np.cos(rot+2.3)*s*0.6,y+np.sin(rot+2.3)*s*0.6),(x+np.cos(rot+3.9)*s*0.8,y+np.sin(rot+3.9)*s*0.8)]
        m=poly_mask(H,W,pts)
        if m.sum()<2: px(c,x,y,ramp[-2]); return
        bevel(c,m,ramp,order=[1,3,4]); px(c,pts[0][0],pts[0][1],ramp[-1])
    for f in range(n):
        c=blank(H,W)
        if f==0:   # the vial cracking: glass ball with serum inside and crack lines
            disc(c,cx,cy,9,gl,order=[1,2,2,2])
            disc(c,cx,cy+2,6,se,order=[1,2,3,3])
            for a in (0.4,2.2,4.0): put_mask(c,line_mask(H,W,[(cx,cy),(cx+np.cos(a)*9,cy+np.sin(a)*9)],1),gl[4])
            px(c,cx-4,cy-5,gl[4]); px(c,cx-3,cy-5,gl[4]); sparkle(c,cx+6,cy-7,3,gl)
        if f==1:   # PEAK: shatter flash + serum crown
            burst(c,cx,cy,10,4,38,3,gl,rot=0.15)
            crown=[(cx-16,cy+4),(cx-12,cy-14),(cx-6,cy-4),(cx,cy-20),(cx+6,cy-4),(cx+12,cy-14),(cx+16,cy+4),(cx,cy+10)]
            bevel(c,poly_mask(H,W,crown),se,order=[1,2,3,4])
            spike_star(c,cx,cy,8,14,5,gl,order=[3,4,4]); disc(c,cx,cy,4,gl,order=[4,4])
            for (a,d,s,rot) in sh: shard(c,cx+np.cos(a)*12,cy+np.sin(a)*12,s,rot,gl)
        if f>=2:
            t=(f-1)/8.0
            if f<=4: ring(c,cx,cy,16+9*(f-2),16+9*(f-2),1,gl[3] if f<4 else gl[2])
            for i,(a,d,s,rot) in enumerate(sh):
                dd=12+d*ease_out(min(1,t*1.4)); x=cx+np.cos(a)*dd; y=cy+np.sin(a)*dd+t*t*26
                if f>=6 and (i+f)%2: continue
                if f==8 and i%3: continue
                shard(c,x,y,s*(1-0.3*t),rot+f*0.9,gl if f<6 else gl[:4])
            for i,(a,d,s) in enumerate(dr):   # serum droplets arc out and fall
                tt=min(1,t*1.3); x=cx+np.cos(a)*d*tt*1.2; y=cy-6+np.sin(a)*d*tt*1.1+ (t*1.3)**2*40
                if y>cy+30:   # landed: little splat
                    if f<=7: put_mask(c,line_mask(H,W,[(x-2,cy+31),(x+2,cy+31)],1),se[2 if f<7 else 1])
                    continue
                drop(c,x,y,s,se,ang=math.atan2(np.sin(a)*1.1+2.6*t,np.cos(a)*1.2))
            if f in (2,3):
                crown=[(cx-18,cy+6),(cx-14,cy-8+f*3),(cx-6,cy),(cx,cy-12+f*4),(cx+6,cy),(cx+14,cy-8+f*3),(cx+18,cy+6),(cx,cy+8)]
                m=poly_mask(H,W,crown); bevel(c,m if f==2 else dither(m,0.6),se,order=[1,2,3] if f==2 else [1,2])
            if f>=5: bevel(c,ellipse_mask(H,W,cx,cy+32,14-(f-5)*2.5,2),se,order=[1,2] if f<7 else [1])
        cells.append(c)
    spec=dict(id='glass-vial-pop',skill_name='Green Measure: Vial Pop',chant='One dose. Measured.',element='void',pals=['glass','serum'],fps=20,loop=False,
              anchor='center',attach='target hit point (where the syringe lance lands)',sync={'anticipation':0,'peak':1,'end':8,'hits':[1]},
              fits=['Seiran (game id ivyne): Green Measure injection pop, The Last Dose release','alchemist / potion / flask users'],
              sfx_hint='Thin glass creak on f0, a bright glass shatter with a wet splash on f1, tinkling shards and drips to f8.',
              notes='A glass vial cracks (f0), shatters with a serum-green crown splash (f1), shards and drops arc out and fall into a small puddle. This is an impact burst only, NOT a poison status: the game has no poison, and the serum green is just Seiran\'s colour.')
    return spec,cells,(cx,cy),'impacts',dict(layer='front',character_id='ivyne',moves_ref='MOVES.md ivyne/Seiran (gap) glass-shatter vial pop')
# ---------------- muzzle-flash (Shiden / rook) ----------------
def muzzle_flash():
    W,H=96,64; n=6; ax,ay=4,32; cells=[]; li=R['lightning']; sm=R['smoke']; ash=R['ash']; r=rng(9)
    puffs=[(r.uniform(6,34),r.uniform(-7,7),r.uniform(4.5,8)) for _ in range(7)]
    for f in range(n):
        c=blank(H,W)
        if f==0:   # PEAK: forward cone + side spikes, white core
            cone=[(ax,ay-7),(ax+20,ay-4),(ax+60,ay),(ax+20,ay+4),(ax,ay+7)]
            bevel(c,poly_mask(H,W,cone),li,order=[2,3,4,5])
            for a,L in ((-1.0,22),(1.0,22),(-0.45,34),(0.45,34),(-2.0,10),(2.0,10)):
                tip=(ax+4+np.cos(a)*L,ay+np.sin(a)*L)
                pts=[(ax+4-np.sin(a)*3,ay+np.cos(a)*3),tip,(ax+4+np.sin(a)*3,ay-np.cos(a)*3)]
                bevel(c,poly_mask(H,W,pts),li,order=[3,4,5])
            disc(c,ax+8,ay,7,li,order=[4,5,5,5]); put_mask(c,line_mask(H,W,[(ax+8,ay),(ax+80,ay)],1),li[5])
            ring(c,ax+10,ay,12,14,1,R['gold'][3])
        if f==1:
            cone=[(ax,ay-4),(ax+14,ay-2),(ax+36,ay),(ax+14,ay+2),(ax,ay+4)]
            bevel(c,poly_mask(H,W,cone),li,order=[2,4,5])
            ring(c,ax+12,ay,14,16,2,sm[2]); ring(c,ax+12,ay,13,15,1,sm[3])
            zz=[(ax+16,ay-10),(ax+22,ay-14),(ax+26,ay-9),(ax+32,ay-15)]; put_mask(c,line_mask(H,W,zz,1),li[4])
            zz=[(ax+16,ay+10),(ax+21,ay+15),(ax+27,ay+10),(ax+31,ay+16)]; put_mask(c,line_mask(H,W,zz,1),li[3])
            sparkle(c,ax+44,ay,3,li)
        if f>=2:
            t=(f-2)/3.0
            for i,(dx,dy,rr) in enumerate(puffs):
                x=ax+8+dx*(1+t*0.8); y=ay+dy-t*12-i*0.5; rad=rr*(1+0.5*t)
                m=ellipse_mask(H,W,x,y,rad,rad*0.85)
                if f>=4: m=dither(m,1-0.3*(f-3),block=2)
                bevel(c,m,sm,order=[1,2,3,3] if f<4 else ([1,2,2] if f==4 else [0,1]))
            if f==2:
                disc(c,ax+6,ay,3,li,order=[3,4]);
                for k in range(4): px(c,ax+20+k*7,ay-3+((k*5)%7),R['fire'][4])
            if f==3:
                for k in range(3): px(c,ax+30+k*8,ay-8-k*2,R['fire'][3])
        cells.append(c)
    spec=dict(id='muzzle-flash',skill_name='Standing Shot: Muzzle Flash',chant=None,element='storm',pals=['lightning','smoke','gold'],fps=24,loop=False,
              anchor='left',attach='rifle muzzle (barrel tip), art faces right',sync={'anticipation':0,'peak':0,'end':5,'hits':[0]},
              fits=['Shiden (game id rook): standing shot, Ash Line and Last Feather shots (layer it on the muzzle)','rifle / musket / pistol users'],
              sfx_hint='Instant crack-boom on f0 (the gunshot itself), a short electric tick on f1, soft smoke hiss f2-5.',
              notes='Muzzle-only layer: a big jagged star flash with a forward cone on f0, a smoke ring and lightning crackle on f1, then storm-grey smoke drifting up. It has no tracer, so stack it on weapons/rifle-shot (tracer + impact) or signature/shiden/ash-line; rifle-shot\'s own muzzle star is small and neutral.')
    return spec,cells,(ax,ay),'impacts',dict(layer='front',character_id='rook',moves_ref='MOVES.md rook/Shiden (gap) muzzle flash')
EFFECTS={'snip-flash':snip_flash,'paw-print-hit-spark':paw_print,'gold-feather-burst':gold_feather,'raven-feather-burst':raven_feather,'glass-vial-pop':glass_vial,'muzzle-flash':muzzle_flash}
if __name__=='__main__':
    for k in (sys.argv[1:] or EFFECTS):
        spec,cells,anc,cat,extra=EFFECTS[k]()
        m=make(spec,cells,anc,cat,extra); print('ok',cat+'/'+k,m['frames'],m['cell'])
