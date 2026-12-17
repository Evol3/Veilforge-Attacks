from mlib import *
import sys
def ease_out(t): return 1-(1-t)**2.2
# ---------------- wind-boomerang-trail (Tsubame / pell) ----------------
def wind_trail():
    W,H=176,68; n=8; bx,by=154,34; cells=[]; wi=R['wind']; li=R['lightning']; r=rng(41)
    streaks=[(r.uniform(0,140),r.uniform(-14,14),r.uniform(8,18)) for _ in range(9)]
    leaves=[(r.uniform(0,140),r.uniform(0,TAU)) for _ in range(5)]
    for f in range(n):
        c=blank(H,W); ph=f*TAU/n
        xs=np.arange(14,bx-6)
        for s,col_i in ((0,(2,3)),(np.pi,(1,2))):
            u=(bx-xs)/(bx-14)               # 0 at blade, 1 at tail
            amp=13*np.sqrt(u)*(1-u*0.35)
            ys=by+amp*np.sin(xs/9.0+ph*1+s)
            depth=np.cos(xs/9.0+ph+s)
            pts=list(zip(xs,ys))
            for i in range(0,len(pts)-3,3):
                th=3 if depth[i]>0 else 2
                if u[i]>0.85 and (i//3+f)%2: continue
                m=line_mask(H,W,[pts[i],pts[i+3]],th if u[i]<0.6 else th-1)
                put_mask(c,m,wi[col_i[1]] if depth[i]>0 else wi[col_i[0]])
                if depth[i]>0.6 and u[i]<0.7: put_mask(c,line_mask(H,W,[pts[i],pts[i+3]],1),wi[4])
        L=140.0
        for (x0,dy,ln) in streaks:   # speed streaks scroll left exactly one period per loop
            x=bx-8-((x0+f*L/n)%L); 
            if x-ln<6: continue
            put_mask(c,line_mask(H,W,[(x-ln,by+dy),(x,by+dy)],1),wi[3] if abs(dy)<8 else wi[2])
        for (x0,a0) in leaves:
            x=bx-10-((x0+f*L/n*0.5*2)%L); y=by+np.sin(a0+ph)*16
            if 8<x<bx-14:
                draw_feather(c,x,y,np.pi+np.sin(a0+ph)*0.6,6,2.2,wi,order=[1,2,3],notch=False)
        # spinning glint where the blade is (4 arms turn 90 degrees per loop = seamless)
        rot=ph/4
        for k in range(4):
            a=rot+k*np.pi/2
            put_mask(c,line_mask(H,W,[(bx,by),(bx+np.cos(a)*10,by+np.sin(a)*10)],2),wi[3])
        disc(c,bx,by,4,wi,order=[2,3,4]); px(c,bx,by,(255,255,255))
        if f%4==0: sparkle(c,bx+2,by-2,4,li)
        cells.append(c)
    spec=dict(id='wind-boomerang-trail',skill_name='Errand of the Wind: Wind Trail',chant=None,element='wind',pals=['wind','lightning'],fps=16,loop=True,loop_start=0,
              anchor='center',attach='the flying boomerang blade (the bright glint at the right end); the trail streams behind it, so rotate the sheet to the flight direction',
              sync={'anticipation':0,'peak':0,'end':7,'hits':[],'loop_start':0,'pulse':[0,4]},
              fits=['Tsubame (game id pell): boomerang flight in basics, Hawk Dive and Errand of the Wind loops; layer on weapons/boomerang-blade-throw','thrown chakram / wind shuriken'],
              sfx_hint='Looping whirr / whoosh, with a brighter swish on f0 and f4 (pulse).',
              notes='A looping twin-ribbon wind spiral (front strands bright, back strands dim), speed streaks and leaves that scroll exactly one period per loop, and a spinning 4-arm glint at the blade. Seamless (frame 8 == frame 0). Replaces the "spirit-arrow loop" stopgap.')
    return spec,cells,(bx,by),'projectiles',dict(layer='behind',character_id='pell',moves_ref='MOVES.md pell/Tsubame (gap) wind boomerang trail')
# ---------------- frozen-rain-drops (Jin) ----------------
def frozen_rain():
    W,H=208,132; n=8; cells=[]; ra=R['ice']; wa=R['water']; ru=R['crimson']; r=rng(51)
    drops=[]
    for gy in range(0,5):
        for gx in range(0,9):
            x=14+gx*22+r.uniform(-6,6)+(gy%2)*11; y=16+gy*24+r.uniform(-5,5)
            if 6<x<W-8: drops.append((x,y,r.integers(0,n),r.uniform(1.2,2.0)))
    for f in range(n):
        c=blank(H,W)
        for i,(x,y,ph,s) in enumerate(drops):
            # the frozen motion streak above each drop (rain stopped mid-fall)
            put_mask(c,line_mask(H,W,[(x+1.2,y-9),(x+0.3,y-3)],1),wa[1])
            k=(f-ph)%n
            drop(c,x,y,s,wa,ang=np.pi/2+0.12)
            if k==0: sparkle(c,x-1,y-1,3,ra)
            elif k==1: px(c,x-1,y-1,ra[4]); px(c,x-1,y-2,ra[3]); px(c,x-2,y-1,ra[3])
        # a slow sweeping time-freeze shimmer band (moves one full width per loop)
        bx_=(f*W/n)%W
        for i,(x,y,ph,s) in enumerate(drops):
            if abs(x-bx_)<8: px(c,x,y+2,(255,255,255))
        cells.append(c)
    spec=dict(id='frozen-rain-drops',skill_name='Gate in the Rain: Frozen Rain',chant='Rain, wait for me.',element='water',pals=['water','ice'],fps=10,loop=True,loop_start=0,
              anchor='center',attach='the stage area between Jin and the enemies (it is a field, not a hit)',
              sync={'anticipation':0,'peak':0,'end':7,'hits':[],'loop_start':0,'pulse':[0]},
              fits=['Jin Kurogane (jin): Gate in the Rain ult charge (rain freezes mid-air) and release (he walks through, cutting drops)','time-stop / suspended weather moments'],
              sfx_hint='A held, eerie high shimmer (time stopped), with soft glass ticks as glints pass; a subtle swell on f0.',
              notes='About 40 raindrops hang still, each with a short frozen fall streak. Glints travel across them on staggered phases, and a shimmer sweeps once per loop. Seamless. It is time-stopped rain, not ice: the drops stay water-blue, and nothing is frozen in the status sense. For the cut beat, play signature/jin-kurogane/rain-cut over it and fade this out; MOVES.md\'s "red line on the target" is the rain-cut hit.')
    return spec,cells,(W//2,H//2),'abilities',dict(layer='front',character_id='jin',moves_ref='MOVES.md jin (gap) frozen rain drops')
# ---------------- fire-orb-projectile (Hiiro / kagari) ----------------
def fire_orb():
    W,H=112,60; n=6; ox,oy=84,30; cells=[]; fi=R['fire']; am=R['amber']; yy,xx=grid(H,W)
    for f in range(n):
        c=blank(H,W); ph=f*TAU/n
        # flame tail: tongues scroll back exactly one wavelength per loop
        u=np.clip((ox-xx)/70.0,0,1.0)
        wob=np.sin((xx+f*24/n*1.0)/4.0*1.0)*0+np.sin(xx/6.0+ph)*2.2+np.sin(xx/3.5-2*ph)*1.2
        half=(11*(1-u)**0.9+1)*(1+0.12*np.sin(xx/5.0+ph))
        F=np.clip(1-np.abs(yy-oy-wob*u)/np.maximum(half,0.5),0,1)*(1-u)*(xx<ox+2)*(xx>ox-69)
        paint(c,F,fi[1:],thr=[0.05,0.25,0.45,0.65,0.85])
        # burning page scraps orbiting (one revolution per loop)
        for k in range(3):
            a=ph+k*TAU/3; x=ox+np.cos(a)*15; y=oy+np.sin(a)*8
            if np.sin(a)<0: continue
            pts=[(x-2,y-2),(x+2,y-1),(x+2,y+2),(x-2,y+1)]
            bevel(c,poly_mask(H,W,pts),am,order=[3,4]); px(c,x+2,y-1,fi[3])
        rr=10+np.sin(ph)*0.8
        disc(c,ox,oy,rr,fi,order=[2,3,4,4,5])
        disc(c,ox+1,oy-1,4+np.sin(ph),fi,order=[5])
        for k in range(3):
            a=ph+k*TAU/3; x=ox+np.cos(a)*15; y=oy+np.sin(a)*8
            if np.sin(a)>=0: continue
            pts=[(x-2,y-2),(x+2,y-1),(x+2,y+2),(x-2,y+1)]
            bevel(c,poly_mask(H,W,pts),am,order=[2,3]); 
        for k in range(5):   # embers falling behind (period = loop)
            L=60.0; x=ox-14-((k*12+f*L/n)%L); y=oy+np.sin(k*1.7)*9+((k*12+f*L/n)%L)*0.08
            px(c,x,y,fi[4] if k%2 else am[4])
        if f%3==0: sparkle(c,ox+3,oy-4,3,am)
        cells.append(c)
    spec=dict(id='fire-orb-projectile',skill_name='Burn the Last Page: Page-Fire Orb',chant='Read this, and burn.',element='fire',pals=['fire','amber'],fps=16,loop=True,loop_start=0,
              anchor='center',attach='the orb centre; travels right towards the target (rotate for arcs). On contact play magic/fire-burst',
              sync={'anticipation':0,'peak':0,'end':5,'hits':[],'loop_start':0,'pulse':[0,3]},
              fits=['Hiiro Favilla (game id kagari): grimoire fire-orb shots, Burn the Last Page volleys','fire mages, fireballs'],
              sfx_hint='A looping roaring flame flutter, with a page-crackle pop on f0 and f3.',
              notes='A looping fireball with a white-gold core, a flame tail whose tongues scroll back seamlessly, three burning page scraps orbiting it (passing behind and in front), and trailing embers. Orange-gold only, as the casting rule says (no purple, no Seraphine ink). Seamless at 6 frames.')
    return spec,cells,(ox,oy),'projectiles',dict(layer='front',character_id='kagari',moves_ref='MOVES.md hiiro-favilla (gap) fire orb projectile')
# ---------------- splitting-thorn-arrow (Wakaba / iori) ----------------
def thorn_arrow():
    W,H=312,120; n=10; ax,ay=8,60; cells=[]; na=R['nature']; pe=R['petal']; r=rng(61)
    SPL=150; ends=[(284,28),(292,60),(284,92)]
    def arrow(c,x,y,a,L=34):
        ca,sa=np.cos(a),np.sin(a)
        # glowing vine smear behind the arrow
        sm=[(x-ca*4,y-3),(x-ca*70,y-1),(x-ca*78,y),(x-ca*70,y+1),(x-ca*4,y+3)]
        bevel(c,poly_mask(H,W,sm),na,order=[1,2,2])
        put_mask(c,line_mask(H,W,[(x-ca*L,y-sa*L),(x,y)],3),na[1]); put_mask(c,line_mask(H,W,[(x-ca*L,y-sa*L-0.5),(x,y-0.5)],1),na[3])
        head=[(x+ca*14,y+sa*14),(x-sa*6,y+ca*6),(x-ca*3,y-sa*3),(x+sa*6,y-ca*6)]
        bevel(c,poly_mask(H,W,head),na,order=[1,2,3,4]); px(c,x+ca*14,y+sa*14,na[4])
        for k in (-1,1): draw_feather(c,x-ca*(L-3),y-sa*(L-3),a+np.pi+k*0.55,10,3,na,order=[1,2,3],notch=False)
    def thorn(c,x,y,a,L=24):
        ca,sa=np.cos(a),np.sin(a)
        pts=[(x+ca*9,y+sa*9),(x-ca*L-sa*5,y-sa*L+ca*5),(x-ca*(L-5),y-sa*(L-5)),(x-ca*L+sa*5,y-sa*L-ca*5)]
        bevel(c,poly_mask(H,W,pts),na,order=[1,2,3,4]); px(c,x+ca*6,y+sa*6,na[4])
        for k in (0.4,0.7):   # barbs
            bx_=x-ca*L*k; by_=y-sa*L*k
            put_mask(c,line_mask(H,W,[(bx_-sa*3,by_+ca*3),(bx_-sa*6-ca*4,by_+ca*6-sa*4)],1),na[3])
            put_mask(c,line_mask(H,W,[(bx_+sa*3,by_-ca*3),(bx_+sa*6-ca*4,by_-ca*6-sa*4)],1),na[3])
    for f in range(n):
        c=blank(H,W)
        if f<=2:
            x=[ax+30,ax+82,ax+132][f]
            for k in range(4): put_mask(c,line_mask(H,W,[(x-70+k*8,ay-4+k*3%8),(x-34,ay-4+k*3%8)],1),na[2 if k%2 else 3])
            arrow(c,x,ay,0)
            if f==0:
                spike_star(c,ax+4,ay,6,10,3,na,order=[2,3,4]); ring(c,ax+4,ay,7,10,1,na[3])
        if f==3:   # SPLIT
            burst(c,SPL,ay,10,4,40,3.2,na,rot=0.4); spike_star(c,SPL,ay,8,18,6,pe,order=[1,2,3,3]); disc(c,SPL,ay,5,na,order=[3,4,4])
            for (ex,ey) in ends:
                a=math.atan2(ey-ay,ex-SPL); thorn(c,SPL+np.cos(a)*14,ay+np.sin(a)*14,a)
        if 4<=f<=6:
            t=(f-3)/3.0
            for (ex,ey) in ends:
                a=math.atan2(ey-ay,ex-SPL); x=SPL+(ex-SPL)*t; y=ay+(ey-ay)*t
                bevel(c,line_mask(H,W,[(SPL+(x-SPL)*0.3,ay+(y-ay)*0.3),(x-20*np.cos(a),y-np.sin(a)*20)],3),na,order=[1,2])
                thorn(c,x,y,a)
            if f==4: sparkle(c,SPL,ay,3,pe)
        if f==7:   # three hits
            for (ex,ey) in ends:
                ex-=12
                burst(c,ex,ey,8,3,24,2.6,na,rot=0.2); spike_star(c,ex,ey,8,13,5,pe,order=[1,2,3,3]); disc(c,ex,ey,3,na,order=[3,4])
                for k in range(5): thorn(c,ex+np.cos(k*1.26)*12,ey+np.sin(k*1.26)*12,k*1.26,L=10)
        if f>=8:
            t=(f-7)/2
            for (ex,ey) in ends:
                ex-=12
                for k in range(5):
                    a=k*1.25+ey; d=8+10*t
                    x=ex+np.cos(a)*d; y=ey+np.sin(a)*d+6*t
                    if f==9 and k%2: continue
                    px(c,x,y,pe[2]); px(c,x+1,y,pe[1]); px(c,x,y-1,na[3])
                if f==8: ring(c,ex,ey,13,13,1,na[3])
        cells.append(c)
    spec=dict(id='splitting-thorn-arrow',skill_name='Thorn Volley',chant='Split, and find them all.',element='nature',pals=['nature','petal'],fps=20,loop=False,
              anchor='left',attach='the bow string / arrow nock; the lane runs right to about 290 art px (580 px game scale)',
              sync={'anticipation':0,'peak':3,'end':9,'hits':[7],'release':0,'split':3},
              fits=['Wakaba Espina (game id iori): Splitting thorn basic (B), Thorn Volley skill','vine / nature archers'],
              sfx_hint='Bow twang on f0, an arrow whistle f1-2, a crisp splitting crack on f3, three thin whistles, then three thorn thunks on f7 (one transient or three stacked).',
              notes='A living-vine arrow flies, splits into three barbed thorns on f3 (peak) and fans out to hit three points on f7, then petal and leaf bits scatter. Replaces the "spirit-arrow recoloured green" stopgap. The hit points are fixed (y offsets of -32/0/+32 art px); for one target, all three land on it.')
    return spec,cells,(ax,ay),'projectiles',dict(layer='front',character_id='iori',moves_ref='MOVES.md wakaba-espina (gap) splitting thorn arrow')
EFFECTS={'wind-boomerang-trail':wind_trail,'frozen-rain-drops':frozen_rain,'fire-orb-projectile':fire_orb,'splitting-thorn-arrow':thorn_arrow}
if __name__=='__main__':
    for k in (sys.argv[1:] or EFFECTS):
        spec,cells,anc,cat,extra=EFFECTS[k]()
        m=make(spec,cells,anc,cat,extra); print('ok',cat+'/'+k,m['frames'],m['cell'])
