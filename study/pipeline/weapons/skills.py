# Forge FX: named skill / ultimate FX for the 18 other revamped characters (2026-12-17)
# Each skill paints on up to three layers per frame: A = character ramp, B = accent ramp, C = extra ramp (drawn in that order).
import sys
sys.path.insert(0,'/workspace/Veilforge-Attacks/study/pipeline/weapons')
from wlib import *
P=np.pi
def L(w,h,n,k=3): return [[Canvas(w,h) for _ in range(n)] for _ in range(k)]

def bez(p0,p1,p2,n=40):
    t=np.linspace(0,1,n)[:,None]; p0,p1,p2=map(np.array,(p0,p1,p2))
    return (1-t)**2*p0+2*(1-t)*t*p1+t*t*p2
def tentacle(cv,p0,p1,p2,w0,imax=4,prog=1.0,suckers=True):
    pts=bez(p0,p1,p2,60); m=int(len(pts)*prog)
    for k in range(m):
        t=k/len(pts); r=max(0.6,w0*(1-t)); x,y=pts[k]
        disc(cv,x,y,r,3)
    for k in range(0,m,3):                       # bright ridge on the upper edge
        t=k/len(pts); r=max(0.6,w0*(1-t)); x,y=pts[k]; cv.put(x,y-r+1,imax)
        if suckers and k%9==0 and r>2.5: cv.put(x,y+r*0.4,1)
def bolt(cv,x0,y0,x1,y1,seed=0,imax=4,jag=4,w=1,branch=0):
    g=np.random.default_rng(seed); n=max(3,int(np.hypot(x1-x0,y1-y0)/6)); pts=[(x0,y0)]
    for k in range(1,n):
        t=k/n; pts.append((x0+(x1-x0)*t+g.uniform(-jag,jag),y0+(y1-y0)*t+g.uniform(-jag*0.4,jag*0.4)))
    pts.append((x1,y1))
    for a,b in zip(pts[:-1],pts[1:]):
        line(cv,a[0],a[1],b[0],b[1],imax-1,w+1); line(cv,a[0],a[1],b[0],b[1],imax,w)
    for k in range(branch):
        a=pts[g.integers(1,len(pts)-1)]; ang=g.uniform(0,TAU); l=g.uniform(5,10)
        line(cv,a[0],a[1],a[0]+np.cos(ang)*l,a[1]+np.sin(ang)*l,imax-1)
    return pts
def petal(cv,x,y,a,s=4,imax=4):
    ca,sa=np.cos(a),np.sin(a)
    poly(cv,[(x-ca*s,y-sa*s),(x-sa*s*0.5,y+ca*s*0.5),(x+ca*s,y+sa*s),(x+sa*s*0.5,y-ca*s*0.5)],imax)
def feather(cv,x,y,a,s=6,imax=3):
    ca,sa=np.cos(a),np.sin(a)
    poly(cv,[(x-ca*s,y-sa*s),(x-sa*2,y+ca*2),(x+ca*s,y+sa*s),(x+sa*1.5,y-ca*1.5)],imax); line(cv,x-ca*s,y-sa*s,x+ca*s,y+sa*s,max(0,imax-2))
def spike(cv,x,y,a,L_,w,imax=4):
    ca,sa=np.cos(a),np.sin(a)
    poly(cv,[(x-sa*w,y+ca*w),(x+ca*L_,y+sa*L_),(x+sa*w,y-ca*w)],imax)
def rays(cv,cx,cy,n,r0,r1,w,rot=0,imax=4):
    for k in range(n):
        a=rot+TAU*k/n; poly(cv,[(cx+np.cos(a-w)*r0,cy+np.sin(a-w)*r0),(cx+np.cos(a)*r1,cy+np.sin(a)*r1),(cx+np.cos(a+w)*r0,cy+np.sin(a+w)*r0)],imax)
def hexshield(cv,cx,cy,r,imax=3,sq=1.2):
    pts=[(cx+r*np.cos(a),cy+r*np.sin(a)*sq) for a in np.arange(6)*TAU/6+P/6]
    for a,b in zip(pts,pts[1:]+pts[:1]): line(cv,a[0],a[1],b[0],b[1],imax,2); line(cv,a[0],a[1],b[0],b[1],min(4,imax+1),1)
def enemies(cx,spread=46):       # three enemy positions across an AoE cell
    return [cx-spread,cx,cx+spread]

S={}
def reg(f): S[f.__name__]=f; return f

# ---------- R (single target, compact) ----------
@reg
def aoi_ren():
    w,h=104,96; n=8; A,B,C=L(w,h,n); cx,cy=52,50
    sparkle(A[0],30,30,3,4); line(B[0],20,60,34,56,3)
    smear(A[1],cx-6,cy,30,8,2.6,-0.5,prog=1); line(B[1],18,70,40,60,3,2)
    smear(A[2],cx-6,cy,30,5,2.6,-0.5,prog=1,fade=0.6); smear(A[2],cx+4,cy,30,8,-2.5,0.6,prog=1); star(A[2],cx+18,cy+6,4,8,3,0.3,4)
    for i,k in ((3,0),(4,1)):
        line(A[i],cx-30,cy-22,cx+30,cy+22,4 if i==3 else 3,2); line(A[i],cx-30,cy+22,cx+30,cy-22,4 if i==3 else 3,2)
    star(A[3],cx,cy,5,22,9,0,4); disc(A[3],cx,cy,6,4); star(B[3],cx,cy,5,13,6,0,4)
    ring(A[4],cx,cy,24,1.2,3); star(B[4],cx,cy,5,18,8,0.2,3); sparks(A[4],cx,cy,10,18,30,1,4)
    ring(A[5],cx,cy,30,1,2); star(B[5],cx,cy,5,10,5,0.4,2); sparks(A[5],cx,cy,8,26,36,2,3)
    motes(A[6],cx,cy,6,30,24,3,3); motes(B[6],cx,cy,3,20,20,4,3)
    motes(A[7],cx,cy-6,4,34,26,5,2)
    return [A,B,C],(cx,cy),dict(name='Academy Form',src='game',chant='First form, first breath. Watch closely, sensei!',peak=3,hits=[1,2,3],fps=14,
        at='center',attach='target centre (one enemy, R ultimate: one target)',sfx='two quick katana cuts (f1, f2) then a bright crest clang on f3',
        notes='Two cuts form an X and the academy five-point crest flashes on f3 (red steel, indigo crest). R tier: one target, compact cell.')

@reg
def tsubame():
    w,h=120,108; n=8; A,B,C=L(w,h,n); tx,ty=80,74
    feather(B[0],20,14,0.6,6,3); sparkle(A[0],16,12,3,4)
    def hawk(cv,x,y,sc,imax=4):
        # diving hawk: head forward (down-right), wings swept back, tail fan
        pts=[(x,y),(x-10*sc,y-3*sc),(x-22*sc,y-14*sc),(x-12*sc,y-8*sc),(x-20*sc,y-20*sc),(x-8*sc,y-8*sc),(x-14*sc,y-2*sc),(x-6*sc,y-1*sc)]
        poly(cv,pts,imax)
    for i,(x,y) in enumerate([(34,28),(54,46),(70,62)],start=1):
        pts=bez((4,2),(x-24,y-30),(x-8,y-8),40)
        for k,(px_,py_) in enumerate(pts):
            t=k/len(pts); r_=0.6+2.2*t
            disc(A[i],px_,py_,r_,2+int(2*t))
        hawk(A[i],x,y,0.9+0.15*i); feather(B[i],x-20,y-16,0.7,6,3); feather(B[i],x-26,y-8,0.5,5,3)
    star(A[4],tx,ty,6,20,7,0.4,4,jit=0.2,seed=1); disc(A[4],tx,ty,6,4); ring(A[4],tx,ty,12,1.2,3,sq=0.9)
    for k in range(8): feather(B[4],tx+np.cos(k*0.8)*16,ty+np.sin(k*0.8)*14,k*0.8,6,3)
    ring(A[5],tx,ty,20,1,2); ring(C[5],tx,ty,8,1,4)
    for k in range(7): feather(B[5],tx+np.cos(k*0.9+0.3)*24,ty+np.sin(k*0.9+0.3)*20+3,k*0.9,6,3)
    for i in (5,6):     # mark reticle
        ring(C[i],tx,ty,10,0.9,4 if i==5 else 3); line(C[i],tx-14,ty,tx-6,ty,4); line(C[i],tx+6,ty,tx+14,ty,4); line(C[i],tx,ty-14,tx,ty-6,4); line(C[i],tx,ty+6,tx,ty+14,4)
    for k in range(6): feather(B[6],tx+np.cos(k*1.1)*30,ty+np.sin(k*1.1)*22+8,k*1.1+1,5,2)
    for k in range(4): feather(B[7],tx+np.cos(k*1.5)*34,ty+np.sin(k*1.5)*24+14,k*1.5,5,2)
    return [A,B,C],(tx,ty),dict(name='Hawk Dive',src='game',chant='Up, up... and stoop! Errand delivered!',peak=4,hits=[4],fps=14,
        at='center',attach='target centre; the hawk dives in from the upper left',sfx='rising whistle f0-3, sharp stoop impact f4, feathers, small lock-on chime f5 (mark)',
        notes='Hawk silhouette dives along a curve (f1-3), feather burst on f4, mark reticle (red ramp) on f5-6 for the Mark status.',C=['#3a0a14','#8a1428','#d8283c','#ff6a5a','#ffffff'])

@reg
def toma_arata():
    w,h=128,88; n=8; A,B,C=L(w,h,n); tx,ty=92,48
    for i in range(0,6):
        L_=min(1,(i+1)/3)*(tx-8)
        for x in range(8,int(8+L_),6): line(B[i],x,ty+10-int(6*np.sin(x/18.0)),x+3,ty+10-int(6*np.sin((x+3)/18.0)),3 if i<4 else 2,1)
    for i,s in ((1,10),(2,16),(3,22),(4,24),(5,26)):
        a=0.3*i
        ring(A[i],tx,ty,s,0.9,3 if i<4 else 2); 
        poly(A[i],[(tx,ty-s+3),(tx+3,ty),(tx,ty+s-3),(tx-3,ty)],4 if i<5 else 3); poly(A[i],[(tx-s+3,ty),(tx,ty-3),(tx+s-3,ty),(tx,ty+3)],3)
        for k in range(8): A[i].put(tx+np.cos(k*P/4+a)*(s-2),ty+np.sin(k*P/4+a)*(s-2),4)
    star(A[3],tx,ty,4,12,4,P/4,4); disc(A[3],tx,ty,4,4)
    for i in (3,4):     # crack lines (Break) + slow arrows
        for a in (0.4,2.0,3.6,5.0): line(C[i],tx,ty,tx+np.cos(a)*18,ty+np.sin(a)*18,4 if i==3 else 3)
    poly(B[2],[(tx-3,ty-22),(tx+3,ty-22),(tx,ty-14)],4); disc(B[2],tx,ty-23,3,4)
    poly(B[3],[(tx-3,ty-20),(tx+3,ty-20),(tx,ty-12)],4); disc(B[3],tx,ty-21,3,4)
    motes(A[6],tx,ty,6,28,20,1,3); motes(B[6],tx-30,ty,5,30,10,2,3); motes(A[7],tx,ty,4,30,22,3,2)
    return [A,B,C],(tx,ty),dict(name='Mapped Step',src='game',chant='North by the tear, two steps east. Found you!',peak=3,hits=[3],fps=14,
        at='center',attach='target centre; the ochre route line runs in from the left (from Toma)',sfx='pen scratch along the route f0-2, compass stamp + crack f3, paper flutter',
        notes='The route is drawn to the target, a cobalt compass rose stamps on f3 with ochre pin and white crack lines (Break / Chill).',C=['#2a3040','#5a6478','#c5cedb','#f0f4fa','#ffffff'])

@reg
def hinata_ori():
    w,h=112,104; n=8; A,B,C=L(w,h,n); cx,cy=60,54
    poly(A[0],[(14,34),(24,34),(24,80),(14,80)],3)
    poly(A[1],[(18,26),(34,26),(34,86),(18,86)],4); 
    for k in range(5): petal(B[1],40+k*4,30+k*12,k,4,3)
    smear(A[2],10,cy,48,12,-1.1,1.1,prog=1,sq=1.2); 
    for k in range(10): petal(B[2],cx-14+np.cos(k)*18,cy+np.sin(k*1.3)*30,k*0.7,4,4)
    smear(A[3],14,cy,50,14,-1.1,1.1,prog=1,sq=1.2); star(A[3],cx+10,cy,8,20,8,0.2,4,jit=0.2,seed=2); disc(A[3],cx+10,cy,6,4)
    for k in range(12): a=k*TAU/12; petal(B[3],cx+10+np.cos(a)*14,cy+np.sin(a)*14,a,5,4)
    for a in (0.5,2.2,4.0,5.5): line(C[3],cx+10,cy,cx+10+np.cos(a)*22,cy+np.sin(a)*22,4)
    ring(A[4],cx+10,cy,20,1.4,3); 
    for k in range(12): a=k*TAU/12+0.2; petal(B[4],cx+10+np.cos(a)*22,cy+np.sin(a)*22,a,5,3)
    for a in (0.5,2.2,4.0,5.5): line(C[4],cx+10,cy,cx+10+np.cos(a)*26,cy+np.sin(a)*26,3)
    for i,k in ((5,0),(6,1),(7,2)):
        for j in range(9-k*2):
            a=j*0.7+i; petal(B[i],cx+10+np.cos(a)*(26+k*6),cy+np.sin(a)*(22+k*4)+k*8,a,4,3-k//2)
    return [A,B,C],(cx+10,cy),dict(name='Autumn Stand',src='game',chant='Roots down, shield up. The orchard does not move!',peak=3,hits=[3],fps=14,
        at='center',attach='target centre (one enemy); the shield-front crescent pushes in from the left',sfx='armour set f0-1, heavy shield bash + crack f3, leaves rustle',
        notes='Bronze shield-front bash, a ring of olive-and-gold autumn leaves and white crack lines (Break) on f3-4.',C=['#2a3040','#5a6478','#c5cedb','#f0f4fa','#ffffff'])

@reg
def sumire_hai():
    w,h=112,112; n=8; A,B,C=L(w,h,n); cx,gy=56,100
    for i in range(n):
        g=np.random.default_rng(i)
        cnt=[6,16,26,32,32,24,14,6][i]
        for k in range(cnt):
            x=cx+g.uniform(-40,40); y=g.uniform(6,gy-8)
            if k%2==0: petal(A[i],x,y,g.uniform(0,TAU),4,4)
            else: line(B[i],x,y,x-1,y+5,4,1); B[i].put(x,y,4)
    for i,r_ in ((2,18),(3,30),(4,38),(5,44)):
        ring(A[i],cx,gy-6,r_,1.2,3 if i<5 else 2,sq=0.3)
    glyph_circle(A[3],cx,gy-6,26,1.0,4,ticks=10,sq=0.3)
    for i,r_ in ((3,10),(4,14),(5,10)): disc(A[i],cx,gy-8,r_,3,sq=0.35)
    for i in (3,4,5): rays(C[i],cx,gy-8,8,4,10+i,0.12,i*0.2,3)
    for i in (3,4,5):
        for k in range(4): x=cx-30+k*20; y=gy-20-(i-3)*10-(k%2)*6; line(C[i],x-2,y,x+2,y,4); line(C[i],x,y-2,x,y+2,4)
    smear(A[2],cx,40,30,6,-2.6,-0.4,prog=1,sq=0.8)
    return [A,B,C],(cx,gy),dict(name='Wisteria Ash Rain',src='invented',chant='Ash to rain, rain to wisteria. Rest now.',peak=3,hits=[],heal=[3,4],fps=12,
        at='ground',attach='ground under the ally group (heal field); for one ally, put it at their feet',sfx='soft scythe swish f2, gentle rain + chime f3, heal sparkles',
        notes='Not in the live game (no unit for Sumire in veilforge-game). Violet petals and ash-silver rain fall into a ripple circle; white plus signs on f3-5 (heal).',C=['#1e3a2a','#3a8a5a','#7fe0a0','#d0ffe0','#ffffff'])

# ---------- SR (all enemies, wide) ----------
@reg
def kairi():
    w,h=176,112; n=10; A,B,C=L(w,h,n); gx,gy=88,104
    for i in range(n):
        lv=[2,4,6,8,8,7,6,4,3,1][i]
        for x in range(4,w-4,2): A[i].put(x,gy-lv*0.5+np.sin(x/7.0+i)*1.5,2 if x%6 else 3)
    roots=[(gx-58,gy),(gx-20,gy),(gx+22,gy),(gx+60,gy)]
    tips=[(gx-70,18),(gx-30,8),(gx+30,12),(gx+66,22)]
    prog=[0,0.25,0.55,0.85,1,1,0.9,0.6,0.3,0]
    for i in range(1,9):
        for k,((rx,ry),(tx,ty)) in enumerate(zip(roots,tips)):
            pr=prog[i]
            if pr<=0: continue
            curl=(14 if k%2 else -14)*(1 if i<5 else -1)
            tentacle(A[i],(rx,ry),(rx+curl,(ry+ty)/2),(tx,ty+(1-pr)*60),6.5,4,prog=pr)
    for i in (4,5):
        for ex in enemies(gx,48): star(B[i],ex,60,6,16,6,0.3*i,4,jit=0.2,seed=i); disc(B[i],ex,60,4,4)
        ring(B[i],gx,gy-4,60+i*8,1.2,3,sq=0.2)
    for i in (5,6,7):
        g=np.random.default_rng(i)
        for k in range(14): disc(B[i],gx+g.uniform(-80,80),gy-10-g.uniform(0,40)-(i-5)*6,1.6,3)
    for i in (6,7):
        for ex in enemies(gx,48): ring(C[i],ex,60,10,0.9,3); line(C[i],ex-4,52,ex+4,68,3)
    motes(B[8],gx,gy-30,10,80,30,1,3); motes(B[9],gx,gy-36,6,80,30,2,2)
    return [A,B,C],(gx,gy),dict(name='Kraken Wake',src='game',chant='Rise from the black water. Wake, kraken, and drag them under!',peak=4,hits=[4],fps=14,
        at='ground',attach='ground centre of the enemy line (SR ultimate hits all enemies; the three bursts sit 96 game px apart)',sfx='deep sea rumble f0-2, tentacles burst out f3, crushing slap on f4, heavy splash, dripping',
        notes='Four glowing teal kraken tentacles rise from a swell, slap down on f4 (three hit bursts for three enemies), splash and drip. Grey rings on f6-7 hint Weaken.',C=['#2a2630','#5e5a64','#b59aa8','#e0d0d8','#ffffff'])

@reg
def seiran():
    w,h=176,112; n=10; A,B,C=L(w,h,n); gx,gy=88,100
    for i in range(4):
        x=8+i*42; lens(A[i],max(0,x-40),x+30,40,2.5); line(A[i],x+10,40,x+30,40,4)
        for k in range(0,int(x+30),10): line(C[i],k,48,k,51 if k%20 else 54,3)
    for i in range(3,9):
        g=np.random.default_rng(i); k=i-3
        for j in range(16):
            x=gx+g.uniform(-80,80); y=gy-8-g.uniform(0,20+k*8)
            puff(B[i],x,y,3+k*0.8,3,j,min(0.8,k*0.12))
        for j in range(6-k//2):
            x=gx+g.uniform(-70,70); y=gy-20-g.uniform(0,40)-k*4; ring(B[i],x,y,2+k*0.4,0.8,4)
    for i in (4,5):
        for ex in enemies(gx,48): star(A[i],ex,58,4,10,4,0.4,4); spike(A[i],ex,46,P/2,14,3,3)
    motes(B[9],gx,gy-40,10,80,20,9,3); motes(A[9],gx,gy-50,4,70,20,10,2)
    for i in (5,6,7):
        for k in range(3): x=gx-60+k*60; y=gy-50-(i-5)*8; line(C[i],x-3,y,x+3,y,4); line(C[i],x,y-3,x,y+3,4)
    return [A,B,C],(gx,gy),dict(name='Green Measure',src='game',chant='One measure for you, one for the rift. The last dose is mine to give.',peak=4,hits=[4],heal=[5,6],fps=14,
        at='ground',attach='ground centre of the enemy line (all enemies poisoned); the white plus signs on f5-7 are the ally heal and can be cut out or mirrored over allies',sfx='glass clink + needle hiss along the ruler f0-3, toxic hiss and bubbling f4-8, soft chime on f5 (heal)',
        notes='A needle line with ruler ticks crosses the field (Green Measure), then plum-green poison fog with bubbles rises on every enemy (poison x3). Heal crosses on f5-7.',C=['#2a3040','#5a6478','#c5cedb','#f0f4fa','#ffffff'])

@reg
def tetsu():
    w,h=176,128; n=10; A,B,C=L(w,h,n); gx,gy=88,120
    for i,(x,y) in enumerate([(gx-40,24),(gx-20,38),(gx,62)]):
        if i>0: smear(A[i],gx-70,y+60,90,14,-1.6,-1.6+0.5*i,prog=1)
        line(A[i],x,y,x-30,y-34,1,4); line(A[i],x,y,x-30,y-34,2,2)
        poly(A[i],[(x-16,y-12),(x+14,y-12),(x+14,y+10),(x-16,y+10)],3+(i>0))
        poly(A[i],[(x-20,y-8),(x-16,y-8),(x-16,y+6),(x-20,y+6)],2); poly(A[i],[(x+14,y-8),(x+18,y-8),(x+18,y+6),(x+14,y+6)],2)
        puff(B[i],x-20,y-14,6,3,i); puff(B[i],x+20,y-14,5,3,i+5)
    star(A[3],gx,gy-10,10,36,12,0.1,4,jit=0.3,seed=1,sq=0.6); ring(A[3],gx,gy-4,40,1.6,4,sq=0.22)
    for i in (3,4,5,6):         # gear-tooth shockwave ring
        r_=30+(i-3)*16; ring(A[i],gx,gy-4,r_,1.4,4-max(0,i-4),sq=0.24)
        for k in range(16):
            a=k*TAU/16+i*0.1; x=gx+np.cos(a)*r_; y=gy-4+np.sin(a)*r_*0.24; poly(A[i],[(x-2,y-2),(x+2,y-2),(x+2,y+1),(x-2,y+1)],3)
    for i in (4,5,6,7,8,9):
        k=i-4; g=np.random.default_rng(i)
        for ex in enemies(gx,52):
            for j in range(3): puff(B[i],ex+g.uniform(-10,10),gy-14-k*12-j*9,7+k*1.2,3,j+i,min(0.9,max(0,k-2)*0.25))
    for i in (4,5):
        for ex in enemies(gx,52):
            star(A[i],ex,gy-30,6,14,5,0.2,4,jit=0.3,seed=i); 
            for a in (0.6,2.4,4.2): line(C[i],ex,gy-30,ex+np.cos(a)*14,gy-30+np.sin(a)*14,4)
        sparks(A[i],gx,gy-20,14,30,60,i,4,arc=(-P,0))
    return [A,B,C],(gx,gy),dict(name='Steam Hammer',src='game',chant='Pressure up, valves open. Workshop blessing, delivered!',peak=3,hits=[3,4],fps=14,
        at='ground',attach='ground centre of the enemy line (SR ultimate, all enemies)',sfx='pipe hiss + gear clatter f0-2, colossal hammer SLAM f3, crack bursts f4, steam geyser roar f4-9',
        notes='The hammer drops on f3, a gear-toothed shockwave spreads, white crack lines (Break) mark each enemy on f4-5, and steam geysers billow over all three.',B=['#2a2630','#5e5a64','#9a96a0','#d8d4dc','#f4f0f8'],C=['#2a3040','#5a6478','#c5cedb','#f0f4fa','#ffffff'])

@reg
def akari():
    w,h=176,128; n=10; A,B,C=L(w,h,n); cx,cy=88,40; gy=120
    for i in range(n):
        r_=[3,6,9,12,12,11,10,8,6,4][i]; yy=cy+[30,22,12,4,0,0,0,0,0,0][i]
        disc(A[i],cx,yy,r_,4)
        if i>=2: rays(A[i],cx,yy,12,r_+2,r_+8+(i%2)*3,0.08,i*0.1,3)
        if 3<=i<=7: ring(A[i],cx,yy,r_+14+(i-3)*8,1.2,3-(i>5))
    for i in range(3,n):
        g=np.random.default_rng(i)
        for k in range(16):
            x=cx+g.uniform(-80,80); y=cy+10+((g.uniform(0,90)+(i-3)*10)%90)
            petal(B[i],x,y,g.uniform(0,TAU),4,4 if k%2==0 else 3)
    for i in (4,5,6,7):
        for k in range(4):
            x=cx-60+k*40; y=gy-20-(i-4)*8; line(C[i],x-3,y,x+3,y,4); line(C[i],x,y-3,x,y+3,4)
    for i in (4,5): sparks(A[i],cx,cy,12,20,40,i,4)
    return [A,B,C],(cx,gy),dict(name='Living Cut',src='game',chant='Lantern, keep the gate. Close what the rift has cut.',peak=4,hits=[4],heal=[4,5,6],fps=12,
        at='ground',attach='ground centre of the field; the lantern rises over the middle. SR ultimate: hits all enemies and heals all allies, so play it over the enemy line and reuse the heal crosses over allies',sfx='paper lantern whoomp f0-2, warm bell bloom f3-4, petal rustle, heal chime f4-6',
        notes='Paper-lantern sun rises and blooms with rays and rings (f4 peak), green-gold petals drift down across the field, white heal crosses on f4-7 (heal + cleanse).',C=['#1e3a2a','#3a8a5a','#7fe0a0','#d0ffe0','#ffffff'])

@reg
def fuyuka():
    w,h=176,112; n=10; A,B,C=L(w,h,n); gx,gy=88,100
    def arrow(cv,x,y,a,i=4):
        ca,sa=np.cos(a),np.sin(a); line(cv,x-ca*16,y-sa*16,x,y,i-1,2); poly(cv,[(x+ca*5,y+sa*5),(x-sa*4-ca*2,y+ca*4-sa*2),(x+sa*4-ca*2,y-ca*4-sa*2)],i)
    sparkle(A[0],10,20,4,4); ring(A[1],10,20,6,1,4,sq=1.5)
    for i in (1,2,3):
        for k,ex in enumerate(enemies(gx,48)):
            t=i/4; x=10+(ex-10)*t; y=20+(gy-30-20)*t*t; arrow(A[i],x,y,np.arctan2((gy-30-20)*2*t,(ex-10)),4)
            lens(B[i],max(0,x-30),x-10,y,1,imax=3) if False else motes(B[i],x-10,y-4,3,10,3,i+k,4)
    for i in (4,5,6,7):
        k=i-4
        for ex in enemies(gx,48):
            for a in (-P/2,-P/2-0.6,-P/2+0.6,-P/2-1.1,-P/2+1.1):
                L_=[10,22,26,24][k]*(1 if abs(a+P/2)<0.1 else 0.75)
                x1=ex+np.cos(a)*L_; y1=gy-6+np.sin(a)*L_
                spike(A[i],ex,gy-6,a,L_,3.2 if k<3 else 2,4 if k<2 else 3)
                if L_>14: spike(A[i],(ex+x1)/2,(gy-6+y1)/2,a+(0.7 if a<-P/2 else -0.7),L_*0.35,1.6,3)
            if k==0: star(B[i],ex,gy-30,5,12,4,0.2,4)
        ring(B[i],gx,gy-4,40+k*14,1.2,3-min(2,k//2),sq=0.22)
    for i in (8,9):
        g=np.random.default_rng(i)
        for k in range(18): A[i].put(gx+g.uniform(-80,80),gy-g.uniform(0,60),3 if i==8 else 2)
    return [A,B,C],(gx,gy),dict(name='Antler Shot',src='game',chant='Winter hunts with antlers of ice. Freeze where you stand!',peak=4,hits=[4],fps=14,
        at='ground',attach='ground centre of the enemy line; arrows launch from the upper-left corner (Fuyuka side). All enemies, Chill',sfx='bow creak + release f0-1, three arrow whistles f1-3, ice antlers crack up f4, frost tinkle after',
        notes='Three frost arrows arc onto the three enemies, then antler-shaped ice bursts grow from the ground (f4 peak) with a frost ring (Chill).')

@reg
def gin_nekomata():
    w,h=128,112; n=10; A,B,C=L(w,h,n); cx,cy=70,56
    for i in (0,1):
        for ex in (cx-14,cx+14): poly(B[i],[(ex-6,cy-34),(ex,cy-38),(ex+6,cy-34),(ex,cy-31)],4); B[i].put(ex,cy-35,0)
    for i,(prog,th,fade) in enumerate([(0.5,4,0),(1,6,0),(1,5,0.5)],start=1):
        for o in (-10,0,10): smear(A[i],cx-18+o,cy-18+o,40,th,1.9,-0.3,prog=prog,fade=fade)
    for i,(prog,th,fade) in enumerate([(0.5,4,0),(1,6,0),(1,5,0.5)],start=3):
        for o in (-10,0,10): smear(A[i],cx+18+o,cy-18-o,40,th,1.25,3.45,prog=prog,fade=fade)
    smear(A[5],cx-20,cy-6,48,16,-1.9,1.0,prog=1,sq=1.1); line(A[5],cx+6,cy-44,cx+6,cy+50,4,2)
    star(B[5],cx+6,cy+12,8,24,9,0.2,4,jit=0.3,seed=3); disc(B[5],cx+6,cy+12,7,4)
    star(A[6],cx+6,cy+12,8,18,7,0.4,3,jit=0.3,seed=4); ring(B[6],cx+6,cy+12,24,1.2,3)
    for k in range(9): a=k*TAU/9; disc(C[6],cx+6+np.cos(a)*30,cy+12+np.sin(a)*30,1.6,4)
    ring(B[7],cx+6,cy+12,32,1,2); 
    for k in range(9): a=k*TAU/9+0.2; disc(C[7],cx+6+np.cos(a)*36,cy+12+np.sin(a)*36,1.3,3)
    motes(B[8],cx+6,cy+12,6,36,30,1,3); motes(B[9],cx+6,cy+12,4,40,32,2,2)
    return [A,B,C],(cx+6,cy+12),dict(name='Nine Lives Rend',src='invented',chant='Eight lives spent, one left to take... yours.',peak=5,hits=[2,4,5],fps=16,
        at='center',attach='target centre',sfx='cat hiss + eye glint f0, claw rake f2, back-rake f4, cleaver THUNK f5, nine soft bells',
        notes='Not in the live game (no unit for Gin in veilforge-game). Violet cat eyes, two claw rakes, then the grey cleaver chop on f5; nine violet orbs (nine lives) ring out f6-7.',C=['#0e0618','#5a1f8a','#9a4fe0','#d0a0ff','#f4e8ff'])

@reg
def himari_rosa():
    w,h=176,128; n=10; A,B,C=L(w,h,n); gx,gy=88,120
    for i in range(0,6):
        k=min(1,(i+1)/4)
        for x0 in (gx-70,gx-24,gx+24,gx+70):
            pts=bez((x0,gy),(x0+(18 if x0<gx else -18),gy-40*k),(x0+(6 if x0<gx else -6),gy-80*k),24)
            for j,(px_,py_) in enumerate(pts):
                A[i].put(px_,py_,2); A[i].put(px_+1,py_,1)
                if j%5==2: spike(A[i],px_,py_,(-P/4 if j%10==2 else -3*P/4),4,1.2,3)
    for i in (3,4,5,6):
        for k,(x,y) in enumerate([(gx-58,gy-70),(gx-12,gy-84),(gx+30,gy-78),(gx+62,gy-64)]):
            s=[3,6,8,7][i-3]
            for j in range(5): a=j*TAU/5+k; petal(B[i],x+np.cos(a)*s*0.7,y+np.sin(a)*s*0.7,a,s*0.6+1,4 if i<6 else 3)
            disc(B[i],x,y,2,4)
    for i in (4,5):
        for ex in enemies(gx,50): star(A[i],ex,gy-36,5,12,4,0.2,4)
    for i in range(5,n):
        g=np.random.default_rng(i)
        for k in range(14): petal(B[i],gx+g.uniform(-84,84),gy-20-g.uniform(0,80)+(i-5)*6,g.uniform(0,TAU),3,3)
    for i in (5,6,7):
        for k in range(3): x=gx-60+k*60; y=gy-28-(i-5)*10; line(C[i],x-3,y,x+3,y,4); line(C[i],x,y-3,x,y+3,4)
    return [A,B,C],(gx,gy),dict(name='Briar Hymn',src='game',chant='Sing, ruined shrine. Roses for my friends, thorns for the rest!',peak=4,hits=[4],heal=[5,6,7],fps=12,
        at='ground',attach='ground centre of the field. All enemies (poison) + all allies (heal): play over the enemy line and reuse the heal crosses over allies',sfx='hymn hum f0-2, thorny vines creak up, rose bloom chime f4, petal swirl, heal sparkles f5-7',
        notes='Thorny briars climb (f0-5), roses bloom at the tops (f3-6), thorn bursts on enemies f4-5, rose petals drift with white heal crosses f5-7.',A=['#1a2410','#3a5a20','#7a9a3a','#c0d880','#f4ffe0'],B=['#3a0a24','#a83a6a','#f080b0','#ffd0e4','#fffaf6'],C=['#1e3a2a','#3a8a5a','#7fe0a0','#d0ffe0','#ffffff'])

@reg
def kotone_kin():
    w,h=176,120; n=10; A,B,C=L(w,h,n); cx,cy=88,90
    sparkle(A[0],20,90,4,4)
    for i,(prog,fade) in enumerate([(0.35,0),(0.7,0),(1,0),(1,0.3),(1,0.6),(1,0.85)],start=1):
        smear(A[i],cx,cy+20,78,14,P,2*P,prog=prog,fade=fade,sq=0.85)
    for i in (2,3,4):
        g=np.random.default_rng(i)
        for k in range(12):
            a=g.uniform(P,P*(1+min(1,i/3))); r_=g.uniform(60,84); petal(C[i],cx+np.cos(a)*r_,cy+20+np.sin(a)*r_*0.85,a,3,4)
    for i in (3,4):
        for ex in enemies(cx,50): bolt(B[i],ex+g.uniform(-4,4),4,ex,cy-24,seed=i*7+ex,imax=4,jag=4,branch=2); star(A[i],ex,cy-24,5,12,4,0.3,4)
    for i in (5,6):
        for ex in enemies(cx,50):
            ring(B[i],ex,cy-24,9,0.9,4 if i==5 else 3); line(B[i],ex-13,cy-24,ex-6,cy-24,4); line(B[i],ex+6,cy-24,ex+13,cy-24,4)
    motes(C[7],cx,cy-20,10,80,30,1,3); motes(C[8],cx,cy-20,6,80,30,2,2); motes(A[9],cx,cy-20,4,80,30,3,2)
    return [A,B,C],(cx,cy),dict(name='Sunlit Arc',src='game',chant='Gold leaf on the wind, find your mark!',peak=3,hits=[3],fps=14,
        at='center',attach='centre of the enemy line (the arc spans all three enemies, 96 game px apart)',sfx='blade ring f0, rising golden swoosh f1-3, three thunder snaps f3-4, mark chime f5',
        notes='A huge golden arc sweeps over the enemy line, gold-leaf flecks peel off it, lightning drops on each enemy on f3-4 and mark reticles show on f5-6 (Mark). Live game element is storm.',C=['#5a3410','#b8741c','#f0b030','#ffe070','#fffbe0'])

@reg
def shizuku_rei():
    w,h=176,120; n=10; A,B,C=L(w,h,n); gx,gy=88,112
    for i in range(0,4):
        L_=(i+1)/4*160
        pts=[(8+x,gy-30+10*np.sin(x/16.0+i)) for x in np.arange(0,L_,1.0)]
        for x,y in pts: A[i].put(x,y,4); A[i].put(x,y+1,3); A[i].put(x,y-1,2)
        motes(B[i],8+L_/2,gy-30,4,L_/2,6,i,4)
    for i in range(3,n):
        k=i-3; hgt=[16,34,44,46,44,36,24][k]
        for j,x in enumerate(range(16,166,12)):
            hh=hgt*(0.7+0.3*np.sin(j*1.7))
            spike(A[i],x,gy,-P/2+(j%3-1)*0.12,hh,5,4 if k<3 else 3)
        if k in (1,2):
            for ex in enemies(gx,50): star(B[i],ex,gy-24,6,12,4,0.2,4)
    for i in (5,6,7):
        for k in range(4): hexshield(C[i],22+k*44,30,9+(i-5)*2,3 if i<7 else 2,1.0)
    for i in (8,9):
        g=np.random.default_rng(i)
        for k in range(16): A[i].put(gx+g.uniform(-80,80),gy-g.uniform(0,50),2)
    return [A,B,C],(gx,gy),dict(name='Glacier Line',src='game',chant='One cold drop, and the river becomes a wall.',peak=4,hits=[4],shield=[5,6,7],fps=14,
        at='ground',attach='ground centre of the enemy line (ice wall rises under all enemies). The hex shields on f5-7 (top row) are the squad shield and can be moved over allies',sfx='water whip lash across f0-3, ice wall cracks up f3-4 (peak), glassy shimmer f5 (shield), frost settles',
        notes='The water whip draws a line across the field, a jagged ice wall erupts along it (f4 peak, Chill), and pale hex shields shimmer at the top (squad shield).',C=['#10234a','#1f5fa8','#3fa8e8','#9fe6ff','#e8fcff'])

@reg
def sora_ao():
    w,h=176,136; n=10; A,B,C=L(w,h,n); gx,gy=88,128
    for i in (0,1,2):
        ring(A[i],gx,14,8+i*10,1.2,3,sq=0.35); sparkle(A[i],gx,14,3+i,4)
    lens_y=0
    for i in (2,3):
        poly(A[i],[(gx-5,10),(gx+5,10),(gx+2,gy-8),(gx,gy),(gx-2,gy-8)],4)
    for i in (3,4,5):
        for ex in enemies(gx,50):
            bolt(B[i],gx,20,ex,gy-10,seed=i*11+ex,imax=4,jag=6,branch=3)
        star(A[i],gx,gy-6,10,30-(i-3)*4,10,0.2*i,4,jit=0.3,seed=i,sq=0.6); ring(A[i],gx,gy-4,30+(i-3)*16,1.4,4-(i-3),sq=0.24)
    for i in (5,6,7):
        for ex in enemies(gx,50):
            for k in range(3): a=-P/2+k*TAU/3+i; sparkle(B[i],ex+np.cos(a)*8,gy-34+np.sin(a)*5,2,4)
    for i in (6,7,8):
        g=np.random.default_rng(i)
        for k in range(6): x=gx+g.uniform(-80,80); bolt(B[i],x,gy-g.uniform(10,40),x+g.uniform(-8,8),gy,seed=k+i,imax=3,jag=3)
    motes(A[9],gx,gy-30,6,80,30,1,2)
    return [A,B,C],(gx,gy),dict(name='Skybreak',src='game',chant='Heaven, lend me your spear. Skybreak!',peak=3,hits=[3,4],fps=14,
        at='ground',attach='ground centre of the enemy line; the sky ring sits above at the top of the cell. All enemies, Stun',sfx='thunder build f0-2, lance drop + huge thunderclap f3, branching crackle f4-5, stun tweets f5-7',
        notes='A sky ring charges, the cobalt lance drops on f2-3 and splits into lightning onto each enemy, then spins of stun sparkles (Stun).')

@reg
def suzume_kogane():
    w,h=176,136; n=10; A,B,C=L(w,h,n); gx,gy=88,128
    for i,yy in enumerate([8,24,52,84]):
        if i<3:
            poly(A[i],[(gx-40,yy),(gx+40,yy),(gx+40,yy+18),(gx-40,yy+18)],3)
            for k in range(1,8):
                x=int(gx-40+k*10); A[i].a[yy+2:yy+17,x]=1; A[i].a[yy+2:yy+17,x+1]=2
            A[i].a[yy+8:yy+10,gx-38:gx+39]=1
            for k in range(1,8): A[i].a[yy+8:yy+10,int(gx-40+k*10)]=4
        if i>0 and i<3: speed_lines(B[i],gx-38,gx+38,yy-12,6,6,i,3) if False else [line(B[i],gx-36+j*12,yy-14,gx-36+j*12,yy-2,3) for j in range(7)]
    poly(A[3],[(gx-44,gy-22),(gx+44,gy-22),(gx+44,gy-4),(gx-44,gy-4)],3)
    for k in range(1,9): A[3].a[gy-20:gy-5,int(gx-44+k*10)]=1
    star(B[3],gx,gy-10,10,40,14,0.1,4,jit=0.3,seed=1,sq=0.5); ring(B[3],gx,gy-4,44,1.6,4,sq=0.2)
    for i in (4,5,6,7):
        k=i-4; ring(B[i],gx,gy-4,52+k*12,1.4,4-k,sq=0.2)
        for ex in (gx-76,gx+76):
            puff(B[i],ex+(k*6 if ex>gx else -k*6),gy-10-k*6,7+k,3,i+ex,min(0.9,max(0,k-1)*0.3))
        for x in range(gx-72,gx+73,16): spike(B[i],x,gy-2,-P/2,[22,14,8,4][k],3,4-min(3,k))
    for i in (4,5):
        poly(A[i],[(gx-44,gy-22),(gx+44,gy-22),(gx+44,gy-4),(gx-44,gy-4)],3 if i==4 else 2)
    for i in (5,6,7,8):
        for k in range(4): hexshield(C[i],22+k*44,20,8+(i-5),3 if i<8 else 2,1.0)
    motes(B[9],gx,gy-30,8,80,30,1,2)
    return [A,B,C],(gx,gy),dict(name='Gatefall',src='game',chant='This road stays shut. Gate, fall!',peak=3,hits=[3],shield=[5,6,7,8],fps=14,
        at='ground',attach='ground centre of the enemy line (a slab gate drops on them). Squad shield hexes at the top on f5-8 can be moved over allies',sfx='chains rattle + iron groan f0-2, slab SLAM with flame burst f3, rumbling shockwave f4-7, shield hum f5',
        notes='A copper iron gate-slab falls (f0-3), slams with a flame starburst, fire spikes ripple out across the line, then hex shields shimmer (squad shield). Live game: fire Bulwark with the "West Road Slab".',B=['#3b0f1a','#8e2a1c','#e0461c','#ffd23f','#fff8e0'],C=['#5a3410','#b8741c','#f0b030','#ffe070','#fffbe0'])

@reg
def yoru_shiro():
    w,h=176,128; n=10; A,B,C=L(w,h,n); cx,cy=88,64
    for i in range(0,7):
        ring(A[i],cx,cy,40,1.2,3 if i<5 else 2); ring(A[i],cx,cy,34,0.8,2)
        for k in range(12):
            a=k*TAU/12-P/2; r0=34 if k%3 else 30
            line(A[i],cx+np.cos(a)*r0,cy+np.sin(a)*r0,cx+np.cos(a)*38,cy+np.sin(a)*38,4 if k%3==0 else 3)
        ha=-P/2+min(i,4)*TAU/4*0.25; line(A[i],cx,cy,cx+np.cos(ha)*28,cy+np.sin(ha)*28,4,2)
    for i,(prog,fade) in enumerate([(0.5,0),(1,0),(1,0.4),(1,0.75)],start=3):
        smear(A[i],cx,cy,58,16,-P/2-0.3,P*1.5-0.3,prog=prog,fade=fade)
    for i in (4,5):
        for ex in enemies(cx,50): star(B[i],ex,cy+30,5,12,4,0.2,4)
    ring(A[4],cx,cy-60+60,0,0,0) if False else None
    for i in (5,6,7,8):
        for ex in enemies(cx,50):
            for k in range(3): B[i].put(ex-6+k*6,cy+44+(i-5)*3,3); line(B[i],ex-6+k*6,cy+44+(i-5)*3,ex-6+k*6,cy+48+(i-5)*3,3)
    for i in (2,3,4): rays(C[i],cx,cy-48,8,3,8+i,0.15,0.2,4); ring(C[i],cx,cy-48,5,1,4)
    motes(A[9],cx,cy,6,60,40,1,2)
    return [A,B,C],(cx,cy),dict(name='White Hour',src='game',chant='Midnight rings once. Every shadow answers to me.',peak=4,hits=[4],fps=14,
        at='center',attach='centre of the enemy line (the clock face spans all enemies). All enemies, Weaken',sfx='clock ticks f0-2, single deep midnight bell f3, full-circle silver slash f4, falling violet weakness after',
        notes='A silver clock face sweeps its hand to midnight with a moon flare at 12, a full-circle silver slash cuts through on f3-6, violet drips under each enemy f5-8 (Weaken). Live game element is void.',B=['#0e0618','#5a1f8a','#9a4fe0','#d0a0ff','#f4e8ff'],C=['#2a1f48','#6a5aa8','#b9a6e8','#e6dcff','#ffffff'])

# ---------- Kaien (SSR): skill + ultimate ----------
@reg
def kaien():
    w,h=144,104; n=10; A,B,C=L(w,h,n); tx,ty=92,56
    sparkle(A[0],8,20,4,4); sparkle(B[0],8,92,2,3)
    for i,(sx,sy,ex,ey) in enumerate([(4,20,140,92),(4,92,140,20),(4,56,140,56)]):
        f=1+i*2
        lens(A[f],0,0,0,0)
        line(A[f],sx,sy,ex,ey,3,2); line(A[f],sx,sy,ex,ey,4,1)
        chain(B[f],[(sx,sy),(sx+(ex-sx)*0.7,sy+(ey-sy)*0.7)],5,3)
        line(A[f+1],sx+(ex-sx)*0.3,sy+(ey-sy)*0.3,ex,ey,2); chain(B[f+1],[(sx,sy),(ex,ey)],5,2)
        star(A[f],tx,ty,4,8+i*2,3,0.3*i,4)
    for i in range(6,10):
        for (sx,sy,ex,ey) in [(4,20,140,92),(4,92,140,20),(4,56,140,56)]: chain(B[i],[(sx+(ex-sx)*0.25,sy+(ey-sy)*0.25),(sx+(ex-sx)*0.75,sy+(ey-sy)*0.75)],5,3 if i<8 else 2)
    star(A[6],tx,ty,8,22,8,0.2,4,jit=0.2,seed=1); disc(A[6],tx,ty,7,4); ring(A[6],tx,ty,16,1.4,4)
    ring(A[7],tx,ty,22,1.2,3)
    for k in range(6): a=k*TAU/6; sparkle(C[7],tx+np.cos(a)*12,ty-20+np.sin(a)*4,2,4)
    for k in range(6): a=k*TAU/6+0.5; sparkle(C[8],tx+np.cos(a)*12,ty-20+np.sin(a)*4,2,3)
    motes(A[9],tx,ty,6,30,24,1,2)
    return [A,B,C],(tx,ty),dict(name='Chain Pin',src='game',chant='Stitch, and stay stitched.',peak=6,hits=[1,3,5,6],fps=16,
        at='center',attach='target centre (one enemy); three needle passes cross the target, chains stay pinned',sfx='three needle zips with chain rattle f1, f3, f5, heavy pin clank f6, stun tweets f7-8',
        notes='Three harpoon-needle passes stitch through the target (f1, f3, f5), chains stay pinned, pin burst on f6 and stun sparkles f7-8 (Stun). SSR: the first of his two skills (the other is Split Current).',C=['#1a1240','#3b2f9a','#7a6cf0','#ffe14a','#fffbe0'])

@reg
def kaien_ult():
    w,h=208,140; n=12; A,B,C=L(w,h,n); gx,gy=104,128
    for i in range(0,7):
        k=min(1,i/4.0); rr=18+40*k
        for side in (-1,1):
            cxw=gx+side*(28+30*k)
            if side<0: smear(A[i],cxw,gy,rr,10+8*k,P*0.05,-P*0.95,prog=min(1,0.4+k),fade=max(0,(i-4)*0.35))
            else: smear(A[i],cxw,gy,rr,10+8*k,P*0.95,P*2.05,prog=min(1,0.4+k),fade=max(0,(i-4)*0.35))
        motes(C[i],gx,gy-rr,8,90,10,i,4)
    for i in range(3,10):
        k=i-3; pts=[(4,12),(204,12),(4,gy-20),(204,gy-20)]
        for (sx,sy) in pts:
            pr=min(1,(k+1)/3)
            ex,ey=gx,gy-40; x=sx+(ex-sx)*pr; y=sy+(ey-sy)*pr
            chain(B[i],[(sx,sy),(x,y)],6,3 if k<5 else 2)
            if k<3: poly(B[i],[(x-4,y-4),(x+4,y),(x-4,y+4)],4)
    for i in (5,6):
        star(A[i],gx,gy-40,12,46-(i-5)*8,16,0.15*i,4,jit=0.3,seed=i); disc(A[i],gx,gy-40,10,4); ring(A[i],gx,gy-40,40+(i-5)*14,1.6,4)
        for ex in (gx-64,gx,gx+64): star(C[i],ex,gy-24,6,14,5,0.3,4)
    for i in range(6,11):
        k=i-6
        ring(A[i],gx,gy-6,40+k*18,1.4,3-min(2,k//2),sq=0.25)
        g=np.random.default_rng(i)
        for j in range(20): disc(A[i],gx+g.uniform(-96,96),gy-10-g.uniform(0,60)+k*4,1.6,3)
        for ex in (gx-64,gx,gx+64):
            for a in (0.5,2.1,3.7,5.2): line(C[i],ex,gy-24,ex+np.cos(a)*(10+k*2),gy-24+np.sin(a)*(10+k*2),4 if k<2 else 3)
            if k<3:
                for q in range(3): a=q*TAU/3+i; sparkle(C[i],ex+np.cos(a)*8,gy-46+np.sin(a)*4,2,4)
    motes(A[11],gx,gy-30,10,96,40,1,2)
    return [A,B,C],(gx,gy),dict(name='Green Chain',src='game',chant='The current splits, the chains converge. Nobody moves until I say!',peak=5,hits=[5,6],fps=12,
        at='ground',attach='ground centre of the enemy line (SSR ultimate: full scene, all enemies; bursts 128 game px apart). Stun + Break',sfx='tide splits with a roar f0-4, four chains whip in f3-5, massive converging CLANG f5, crack bursts f6-8, rushing water after',
        notes='The tide splits in two walls, four chain harpoons converge from the corners onto the enemy line, a sea-green starburst on f5 (peak), crack lines (Break) and stun sparkles on each enemy, spray settles. Bigger and longer (12f, 1 s) than the SR ultimates, as an SSR.',A=['#082a2a','#146a5a','#2fae90','#9cf0d0','#f0fff8'],C=['#2a3040','#5a6478','#c5cedb','#f0f4fa','#ffffff'])
