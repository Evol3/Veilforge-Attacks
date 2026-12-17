from mlib import *
import sys
def ease_out(t): return 1-(1-t)**2.2
# ---------------- golden-chain-arc (Tsubaki / akemi) ----------------
def golden_chain():
    W,H=224,172; n=8; cells=[]; go=R['gold']; ru=R['ruby']; ocx,ocy,rad=104,176,118
    a0,a1=-2.5,-0.42
    tx,ty=ocx+np.cos(-0.62)*rad,ocy+np.sin(-0.62)*rad
    def arcpts(u0,u1,rr=rad):
        A=np.linspace(a0+(a1-a0)*u0,a0+(a1-a0)*u1,max(3,int(60*(u1-u0))+2))
        return [(ocx+np.cos(a)*rr,ocy+np.sin(a)*rr) for a in A]
    def knife(c,x,y,a,big=False):
        L=12 if big else 10; ca,sa=np.cos(a),np.sin(a)
        pts=[(x-sa*3,y+ca*3),(x+ca*L,y+sa*L),(x+sa*3,y-ca*3),(x-ca*3,y-sa*3)]
        bevel(c,poly_mask(H,W,pts),go,order=[1,3,4]); px(c,x+ca*L,y+sa*L,go[4])
    for f in range(n):
        c=blank(H,W)
        u=[0.12,0.55,1.0,1.0,1.0,1.0,1.0,1.0][f]; us=[0,0,0,0.05,0.45,0.8,1,1][f]
        if f in (1,2,3):   # thin gold smear band riding inside the chain (thread glow, NOT a red crescent)
            sm=crescent_pts(ocx,ocy,rad+3,[6,9,6][f-1],a0+(a1-a0)*max(0,u-0.75),a0+(a1-a0)*u,head=0.8)
            bevel(c,poly_mask(H,W,sm),go,order=[1,2,3,4])
            put_mask(c,line_mask(H,W,arcpts(max(0,u-0.7),u,rad+1),1),ru[4] if f<3 else ru[3])
        if f<=5 and u>us:
            P=arcpts(us,u); chain_along(c,P,go,L=7,step=5)
            hx,hy=P[-1]; ha=math.atan2(P[-1][1]-P[-2][1],P[-1][0]-P[-2][0])
            if f<=3: knife(c,hx,hy,ha,big=f==2)
        if f==0:
            hx,hy=arcpts(0,0.12)[-1]; sparkle(c,hx,hy,7,go)
            for k in range(4): put_mask(c,line_mask(H,W,[(hx-26+k*3,hy+8+k*5),(hx-8+k*3,hy-2+k*5)],1),go[3-k%2])
        if f==2:   # PEAK impact on the target
            burst(c,tx,ty,10,4,36,3,go,rot=0.3); spike_star(c,tx,ty,8,14,5,ru,order=[2,3,4,5]); disc(c,tx,ty,4,go,order=[4,4])
        if f==3:
            ring(c,tx,ty,18,16,1,go[3])
            for k in range(6): sparkle(c,tx+np.cos(k)*22,ty+np.sin(k)*18,2,go)
        if f>=4:
            for k in range(8):
                q=arcpts(0,1)[k*8+(f%2)*3]
                if (k+f)%2 or f<6: px(c,q[0],q[1]-(f-4)*2,go[4] if f<6 else go[2]); px(c,q[0]+1,q[1]-(f-4)*2,go[3])
            if f==4: knife(c,*arcpts(0,us)[-1],a0+(a1-a0)*us-np.pi/2)
        cells.append(c)
    spec=dict(id='golden-chain-arc',skill_name='Three Knots: Golden Chain',chant='Hold still. This chain is a promise.',element='fire',pals=['gold','ruby'],fps=20,loop=False,
              anchor='center',attach='target hit point; the arc comes over from Tsubaki\'s side (left/top)',sync={'anticipation':0,'peak':2,'end':7,'hits':[2]},
              fits=['Tsubaki Catenata (game id akemi): chain-knife swings, Three Knots, Red Thread ult swings','chain-knife / kusarigama / rope-dart users'],
              sfx_hint='Chain jingle building f0-1, a bright metallic knife hit with a chime on f2, then the chain rattling back f4-5.',
              notes='A big readable gold chain arc with the knife at its head. The smear is a thin gold band with a ruby thread line, deliberately not a red crescent (the sprite review fix in MOVES.md). Element follows the game (akemi is fire); MOVES.md says void.')
    return spec,cells,(int(tx),int(ty)),'slashes',dict(layer='front',character_id='akemi',moves_ref='MOVES.md tsubaki-catenata (gap) golden chain arc')
# ---------------- steam-burst (Tetsu / puck) ----------------
def steam_burst():
    W,H=192,108; n=10; ax,ay=6,58; cells=[]; sm=R['steam']; fi=R['fire']; r=rng(31)
    puffs=[(r.uniform(30,130),r.uniform(-10,10),r.uniform(7,13),r.uniform(0.6,1.4)) for _ in range(10)]
    for f in range(n):
        c=blank(H,W)
        if f==0:
            jet=[(ax,ay-3),(ax+26,ay-6),(ax+34,ay),(ax+26,ay+6),(ax,ay+3)]
            bevel(c,poly_mask(H,W,jet),sm,order=[2,3,4]); sparkle(c,ax+4,ay,3,fi)
        if f==1:   # PEAK blast cone
            cone=[(ax,ay-5),(ax+60,ay-18),(ax+130,ay-22),(ax+140,ay),(ax+130,ay+20),(ax+60,ay+16),(ax,ay+5)]
            bevel(c,poly_mask(H,W,cone),sm,order=[1,2,3,3,4,4,4])
            for k in range(5): disc(c,ax+120+k*6,ay-14+k*7,9,sm,order=[1,2,3,4])
            put_mask(c,line_mask(H,W,[(ax+2,ay),(ax+120,ay)],2),(255,255,255))
            spike_star(c,ax+6,ay,6,10,3,fi,order=[3,4,5]); 
            for k in range(6): put_mask(c,line_mask(H,W,[(ax+40+k*18,ay-26+k%3*24),(ax+60+k*18,ay-26+k%3*24)],1),sm[3])
        if f>=2:
            t=(f-1)/8.0
            if f<=3:
                cone=[(ax,ay-3),(ax+40,ay-10),(ax+90-20*(f-2),ay),(ax+40,ay+10),(ax,ay+3)]
                bevel(c,poly_mask(H,W,cone),sm,order=[1,2,3,4])
            for i,(x0,y0,rr,sp) in enumerate(puffs):
                if f>=6 and i%4<(f-6): continue
                x=ax+x0+28*t*sp; y=ay+y0-22*t*sp; rad=rr*(1+0.7*t)*(1 if f<7 else 1-0.12*(f-6))
                m=ellipse_mask(H,W,x,y,rad,rad*0.82)
                if f>=7: m=ellipse_mask(H,W,x-rad*0.5,y,rad*0.42,rad*0.3)|ellipse_mask(H,W,x+rad*0.4,y-rad*0.3,rad*0.38,rad*0.28)|ellipse_mask(H,W,x+rad*0.1,y+rad*0.4,rad*0.3,rad*0.22)   # breaking into wisps
                order=[1,2,3,3,4] if f<4 else ([1,2,3,3] if f<6 else ([1,2,2] if f<8 else [0,1,1]))
                bevel(c,m,sm,order=order)
            if f<=4:
                for k in range(3): px(c,ax+8+k*5,ay-2+k,fi[4-k%2])
        cells.append(c)
    spec=dict(id='steam-burst',skill_name='Steam Hammer: Piston Blast',chant='Pressure up. Hold on to something!',element='fire',pals=['steam','fire'],fps=20,loop=False,
              anchor='left',attach='hammer vent / piston nozzle; the blast points right (behind the swing it propels, so flip it for the jet-behind look)',sync={'anticipation':0,'peak':1,'end':9,'hits':[1]},
              fits=['Tetsu (game id puck): Steam Hammer propulsion jet, Workshop Saint steam-rocket spin','steam / engine / pressure weapons'],
              sfx_hint='Valve hiss on f0, a huge PSSHHH-BOOM steam blast on f1, then a rolling hiss as the clouds billow and fade f2-9.',
              notes='A pressurised steam jet with a white core blasts 140 art px on f1, then breaks into billowing clouds that drift up-forward and thin out. A small fire spark at the nozzle shows the piston firing. The kit worker\'s signature/tetsu/steam-hammer is the hammer impact with geysers; this is the propulsion jet.')
    return spec,cells,(ax,ay),'impacts',dict(layer='behind',character_id='puck',moves_ref='MOVES.md puck/Tetsu (gap) steam burst')
# ---------------- vent-puff (Tetsu / puck) ----------------
def vent_puff():
    W,H=60,80; n=8; vx,vy=30,74; cells=[]; sm=R['steam']
    for f in range(n):
        c=blank(H,W)
        if f==0:
            jet=[(vx-2,vy),(vx-3,vy-10),(vx,vy-16),(vx+3,vy-10),(vx+2,vy)]
            bevel(c,poly_mask(H,W,jet),sm,order=[2,3,4])
        else:
            t=(f-1)/6.0
            for k,(dx,dy,rr) in enumerate([(0,0,7),(-5,-6,5),(5,-8,5),(0,-13,6)]):
                x=vx+dx*(1+t)+np.sin(f*0.9+k)*1.5; y=vy-16-dy*0-(28*t)+dy*(1+t*0.6); rad=rr*(1+0.9*t)
                if y-rad<2: continue
                m=ellipse_mask(H,W,x,y,rad,rad*0.85)
                if f>=5 and k>=(9-f): continue
                if f>=6: m=ellipse_mask(H,W,x-rad*0.45,y,rad*0.4,rad*0.3)|ellipse_mask(H,W,x+rad*0.4,y-rad*0.35,rad*0.36,rad*0.28)
                bevel(c,m,sm,order=[1,2,3,4] if f<3 else ([1,2,3] if f<5 else ([1,2,2] if f<7 else [0,1])))
            if f<=2:
                jet=[(vx-2,vy),(vx-3,vy-8),(vx,vy-12),(vx+3,vy-8),(vx+2,vy)]
                bevel(c,poly_mask(H,W,jet),sm,order=[2,3])
        cells.append(c)
    spec=dict(id='vent-puff',skill_name='Vent Puff',chant=None,element='fire',pals=['steam'],fps=14,loop=False,
              anchor='ground',attach='a hammer vent or valve (bottom of the puff = the vent opening)',sync={'anticipation':0,'peak':1,'end':7,'hits':[0]},
              fits=['Tetsu (game id puck): idle vent puffs, the finisher valve, Workshop Saint charge vents','steam hammers, engines, kettles'],
              sfx_hint='A short pfft hiss on f0, then a soft dissipating hiss.',
              notes='A small steam puff that rises and thins, for idle and finisher beats. Play it every few seconds in idle at random offsets.')
    return spec,cells,(vx,vy),'impacts',dict(layer='front',character_id='puck',moves_ref='MOVES.md puck/Tetsu (gap) vent puff')
# ---------------- golden-sound-rings-round (Rin Campana / suzuha) ----------------
def rings_round():
    W,H=176,144; n=12; cx,cy=88,72; cells=[]; go=R['gold']; li=R['light']
    tolls=[0,4,8]
    for f in range(n):
        c=blank(H,W)
        for j,t0 in enumerate(tolls):
            k=f-t0
            if k<0 or k>5: continue
            big=1+0.15*j
            rr=(8+k*12)*big
            if rr>min(cx,cy)*1.18: continue
            col=[go[4],go[3],go[3],go[2],go[2],go[1]][k]
            th=[3,3,2,2,1,1][k]
            ring(c,cx,cy,rr,rr*0.92,th,col)
            if k<=3: ring(c,cx,cy,rr-th-1.5,(rr-th-1.5)*0.92,1,go[2])
            if k<=2:   # bell-tone ticks on the ring (small chevrons)
                for q in range(8):
                    a=q*TAU/8+j*0.4; x=cx+np.cos(a)*rr; y=cy+np.sin(a)*rr*0.92
                    sparkle(c,x,y,2 if k else 3,li)
            if k==0:
                spike_star(c,cx,cy,8 if j<2 else 12,10+4*j,4,go,order=[2,3,4,4]); disc(c,cx,cy,4,li,order=[4,5])
                if j==2: burst(c,cx,cy,12,6,52,2.6,go,rot=0.13)
        if f in (2,3,6,7,10,11):
            disc(c,cx,cy,3,go,order=[2,3])
        cells.append(c)
    spec=dict(id='golden-sound-rings-round',skill_name='Golden Toll',chant='Ring once for courage, twice for steel, thrice for home.',element='light',pals=['gold','light'],fps=16,loop=False,
              anchor='center',attach='the bell on Rin\'s staff (for Golden Toll) or the enemy line centre (Thousand-Bell Shrine ripples)',sync={'anticipation':0,'peak':8,'end':11,'hits':[0,4,8]},
              fits=['Rin Campana (game id suzuha; NOT the game\'s rin, who is Otoha): Golden Toll three tolls, Thousand-Bell Shrine ripples','bell / chime / sound-magic buffers'],
              sfx_hint='Three bell tolls on f0, f4 and f8 (the third is the biggest), each ringing out as its ring expands.',
              notes='Round ripples: three tolls, each a bright double ring that expands and cools through the gold ramp with sparkles on the ring. The third toll is bigger with a ray burst. It shares its gold with golden-sound-rings-flat, but the shape differs as MOVES.md asks (round ripples for Rin, flat chord lines for Kotone). Game element for suzuha is water; the gold is the bell, and the light ramp is used for sparkles only.')
    return spec,cells,(cx,cy),'abilities',dict(layer='front',character_id='suzuha',moves_ref='MOVES.md rin-campana (gap) round golden sound rings')
# ---------------- golden-sound-rings-flat (Kotone) ----------------
def rings_flat():
    W,H=200,108; n=10; ax,ay=8,54; cells=[]; go=R['gold']; fi=R['fire']
    ys=[ay-20,ay-10,ay,ay+10,ay+20]; tx=176
    pulses=[1,4,7]
    for f in range(n):
        c=blank(H,W)
        amp_all=0
        for j,p in enumerate(pulses):
            k=f-p
            if 0<=k<=3:
                front=ax+18+(tx-ax-18)*min(1,(k+1)/3.0)   # flat wavefront travelling right
                for s_i,y in enumerate(ys):
                    xs=np.arange(ax+6,int(front))
                    amp=(3.0-k*0.7)*(1 if s_i%2==0 else -1)
                    pts=[(x,y+amp*np.sin((x-ax)/6.0+f)*np.exp(-((x-front)/30.0)**2)) for x in xs[::2]]
                    if len(pts)>1:
                        put_mask(c,line_mask(H,W,pts,2 if k<2 else 1),go[3] if k<2 else go[2])
                        put_mask(c,line_mask(H,W,pts[-12:],1),go[4])
                # flat chord bar at the wavefront: a tall flat stroke, not a ripple
                bar=[(front-3,ys[0]-6),(front+2,ys[0]-6),(front+3,ys[-1]+6),(front-2,ys[-1]+6)]
                bevel(c,poly_mask(H,W,bar),go,order=[2,3,4] if k<2 else [1,2])
                if k==0: sparkle(c,ax+10,ay,5,go)
                if j==2 and k>=1:   # last chord lands with the cut
                    spike_star(c,tx-6,ay,10,18-k*3,6,go,order=[2,3,4,4]); burst(c,tx-6,ay,10,6,34-k*4,2.4,fi,rot=0.2)
        if f==0:
            for y in ys: put_mask(c,line_mask(H,W,[(ax+6,y),(ax+40,y)],1),go[2])
            sparkle(c,ax+6,ay,4,go)
        if f in (3,6,9):
            for y in ys: put_mask(c,dither(line_mask(H,W,[(ax+6,y),(tx,y)],1),0.45,block=4),go[1])
        cells.append(c)
    spec=dict(id='golden-sound-rings-flat',skill_name='Koto Chord',chant='Thirteen strings, one song. Listen.',element='fire',pals=['gold','fire'],fps=18,loop=False,
              anchor='left',attach='Kotone\'s buckler (where the sword strikes it); the chords run right to the target',sync={'anticipation':0,'peak':7,'end':9,'hits':[1,4,7]},
              fits=['Kotone Kin (kotone): Koto Chord (buckler strike, chord pulses, the sword cut on the last chord), Thirteen Strings ult strings','koto / harp / string-sound attackers'],
              sfx_hint='Three plucked koto chords on f1, f4 and f7 (rising pitch), each with a metallic buckler ring; f7 adds the sword cut.',
              notes='Flat chord lines: five parallel gold strings vibrate, and a flat vertical chord bar travels down them to the target on each of three pulses. The last pulse bursts at the target with the sword cut. MOVES.md says the rings "stun the target"; this is only the hit visual, so pair it with a status effect if the kit applies one.')
    return spec,cells,(ax,ay),'abilities',dict(layer='front',character_id='kotone',moves_ref='MOVES.md kotone-kin (gap) golden sound rings (flat chord version)')
EFFECTS={'golden-chain-arc':golden_chain,'steam-burst':steam_burst,'vent-puff':vent_puff,'golden-sound-rings-round':rings_round,'golden-sound-rings-flat':rings_flat}
if __name__=='__main__':
    for k in (sys.argv[1:] or EFFECTS):
        spec,cells,anc,cat,extra=EFFECTS[k]()
        m=make(spec,cells,anc,cat,extra); print('ok',cat+'/'+k,m['frames'],m['cell'])
