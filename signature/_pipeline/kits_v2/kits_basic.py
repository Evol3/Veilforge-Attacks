# Forge FX kits v2: basic-attack overlays synced to the cast-revamp attack row (row 3 of sheet.png)
import sys, json, os, math, numpy as np, random
sys.path.insert(0,'/workspace/fx-kits-v2-work')
from fxdraw import *
from PIL import Image
NF=8
FRAME_MAP={"0":0,"1":0,"2":1,"3":2,"4":2,"5":3,"6":3,"7":3}
def arcpt(c,R,sq,ang): return (c[0]+R*math.cos(math.radians(ang)), c[1]+R*sq*math.sin(math.radians(ang)))
def swing(F,i,c,R,sq,a0,sw,th,ramp,ramp2=None,rot=0.0,wob=None,second=True):
    # standard swing timeline: 0 glint,1 wind smear,2 partial,3 peak,4 thinning,5 fragments,6-7 motes
    if i==1: crescent(F,c[0],c[1],R,th*0.35,a0,a0+sw*0.25,ramp,sq,rot,keep=0.7,core=False,wobble=wob)
    if i==2: crescent(F,c[0],c[1],R,th*0.75,a0,a0+sw*0.7,ramp,sq,rot,lead=0.45,wobble=wob)
    if i==3:
        crescent(F,c[0],c[1],R,th,a0,a0+sw,ramp,sq,rot,lead=0.6,wobble=wob,boost=0.1)
        if second and ramp2: crescent(F,c[0],c[1],R-th*0.55,th*0.45,a0+sw*0.15,a0+sw*0.95,ramp2,sq,rot,core=False,outline=False,wobble=wob)
    if i==4:
        crescent(F,c[0],c[1],R+1,th*0.7,a0+sw*0.3,a0+sw,ramp,sq,rot,lead=0.8,keep=0.85,wobble=wob)
    if i==5: crescent(F,c[0],c[1],R+2,th*0.45,a0+sw*0.55,a0+sw,ramp,sq,rot,keep=0.45,core=False,wobble=wob)
    if i==6: crescent(F,c[0],c[1],R+3,th*0.3,a0+sw*0.75,a0+sw,ramp,sq,rot,keep=0.2,core=False,outline=False,wobble=wob)
def hit(F,i,x,y,ramp,size=1.0,n=8,ringramp=None):
    # rings are solid, dissolve by thinning
    if i==3: star(F,x,y,n,12*size,3*size,ramp,rot=0.2); star(F,x,y,4,6*size,1.5*size,'void' if False else ramp,rot=0.8,outline=False)
    if i==4: star(F,x,y,n,8*size,2.5*size,ramp,rot=0.5,keep=0.8); ring(F,x,y,10*size,7*size,1.5,ringramp or ramp,0.75)
    if i==5: ring(F,x,y,15*size,10*size,1.0,ringramp or ramp,0.55,keep=0.85)

def build(char):
    rng=random.Random(hash(char)%1000); P2=Particles(rng)
    frames=[Frame() for _ in range(NF)]
    C=CFG[char]; C['draw'](frames,P2,rng)
    out=[]
    for i,F in enumerate(frames):
        P2.draw(F,i); out.append(F.finish(C.get('olramp')))
    return out

# ---------------- recipes (art-pixel coords; body cell occupies x 10..159, y 12..112, feet y~110) -------------
def nyx(fr,P,rng):
    c=(98,68); R=60; sq=0.74; a0=-145; sw=220
    hx,hy=arcpt(c,R,sq,28)
    for i,F in enumerate(fr):
        if i==0:
            sparkle(F,140,96,'moon',3); sparkle(F,60,40,'lav',1,0.8); sparkle(F,150,40,'lav',1,0.8)
            ring(F,98,66,40,30,1,'moon',0.55,keep=0.5)
        if i==1:
            ring(F,98,66,26,20,1.2,'moon',0.7,keep=0.8); sparkle(F,140,96,'moon',4)
        if i in (3,4):  # moon afterimage + second crescent
            ring(F,c[0],c[1],R+6,(R+6)*sq,1.2,'lav',0.6,keep=0.55 if i==3 else 0.3)
            crescent(F,c[0]+6,c[1]+4,R-12,8 if i==3 else 5,a0+20,a0+sw-10,'lav',sq,keep=0.6,core=False,outline=False)
        swing(F,i,c,R,sq,a0,sw,16,'moon','lav')
        hit(F,i,hx,hy,'moon',1.35,12,'lav')
        if i==3:
            crescent(F,hx+12,hy-30,9,4,-60,170,'lav',1.0)  # small crescent moon glyph
            ring(F,120,110,34,4,1.4,'moon',0.7)
        if i==4: ring(F,120,110,48,5,1.2,'lav',0.6,keep=0.7)
    P.burst(hx,hy,16,3,speed=(2,5),life=(3,4),ramp='lav',kind='spark',size=(1,2))
    P.burst(hx,hy,12,3,speed=(1.5,4),life=(2,4),ramp='moon',kind='shard')
    for k in range(10): P.burst(rng.uniform(40,190),rng.uniform(20,100),1,rng.randint(3,5),speed=(0.2,0.6),ang=(-120,-60),life=(2,3),ramp='lav',kind='spark',size=(1,2))
def homura(fr,P,rng):
    c=(104,70); R=46; sq=1.0; a0=-125; sw=195
    hx,hy=arcpt(c,R,sq,35)
    for i,F in enumerate(fr):
        if i==0: sparkle(F,132,70,'fire',2); [dot(F,rng.uniform(80,140),rng.uniform(40,100),'fire',0.8) for _ in range(6)]
        swing(F,i,c,R,sq,a0,sw,13,'fire','gold')
        hit(F,i,hx,hy,'fire',1.1,10,'gold')
        if i==3: ring(F,hx,109,26,3.5,1.4,'fire',0.8)
    for k in range(14): P.burst(rng.uniform(115,175),108,1,rng.choice([3,3,4]),speed=(0.8,1.6),ang=(-100,-80),life=(2,3),ramp='fire',kind='flame',size=(2,6),drag=0.9)
    P.burst(hx,hy,14,3,speed=(2,4.5),ang=(-170,10),life=(3,4),g=0.25,ramp='fire',kind='dot',size=(1,2))
    P.burst(140,104,10,4,speed=(0.6,1.4),ang=(-110,-70),life=(3,4),ramp='gold',kind='dot',size=(1,1))
def bez(p0,p1,p2,p3,t):
    u=1-t; return (u**3*p0[0]+3*u*u*t*p1[0]+3*u*t*t*p2[0]+t**3*p3[0], u**3*p0[1]+3*u*u*t*p1[1]+3*u*t*t*p2[1]+t**3*p3[1])
def stroke(F,pts,t0,t1,w,ramp,keep=1.0,ol=True):
    n=48; ts=[t0+(t1-t0)*k/n for k in range(n+1)]; Q=[bez(*pts,t) for t in ts]
    best=np.full((H,W),1e9); bt=np.zeros((H,W))
    for k in range(n):
        (x0,y0),(x1,y1)=Q[k],Q[k+1]; vx,vy=x1-x0,y1-y0; L2=max(vx*vx+vy*vy,1e-6)
        t=np.clip(((XX-x0)*vx+(YY-y0)*vy)/L2,0,1); d=np.hypot(XX-(x0+t*vx),YY-(y0+t*vy))
        m=d<best; best=np.where(m,d,best); bt=np.where(m,(k+t)/n,bt)
    tt=t0+(t1-t0)*bt
    ww=w*np.sin(np.pi*np.clip(tt,0.03,0.97))**0.6/2
    m=best<=ww
    I=(0.5+0.45*tt)*(0.75+0.25*(1-best/np.maximum(ww,1e-3)))
    I=np.where(best<=np.maximum(ww-1.6,0.4),np.maximum(I,0.96),I)
    F.paint(m,I,ramp,ol,keep)
def seraphine(fr,P,rng):
    pts=[(132,34),(170,10),(150,96),(196,72)]; hx,hy=bez(*pts,0.8)
    for i,F in enumerate(fr):
        if i==0: sparkle(F,134,36,'champ',3); dot(F,134,36,'champ',1,2)
        if i==1: stroke(F,pts,0,0.2,5,'champ'); sparkle(F,134,36,'champ',2)
        if i==2: stroke(F,pts,0,0.6,10,'champ'); stroke(F,pts,0.05,0.55,4,'sage',ol=False)
        if i==3:
            stroke(F,pts,0,1,14,'champ'); stroke(F,pts,0.06,0.94,5,'sage',ol=False)
            for k in range(12):
                a=k*30; x,y=hx+16*math.cos(math.radians(a)),hy+16*0.8*math.sin(math.radians(a)); line(F,x,y,x+2*math.cos(math.radians(a)),y+2*math.sin(math.radians(a)),1.2,1.2,'champ',0.9,0.9,outline=False)
            ring(F,hx,hy,16,12.8,1.2,'champ',0.8)
            star(F,hx,hy,8,10,2.5,'champ',rot=0.3)
        if i==4:
            stroke(F,pts,0.35,1,10,'champ',keep=0.85); ring(F,hx,hy,19,15,1.2,'sage',0.85,keep=0.8); star(F,hx,hy,8,6,2,'champ',keep=0.8)
        if i==5: stroke(F,pts,0.6,1,4,'champ',keep=0.45); ring(F,hx,hy,22,17,1,'sage',0.7,keep=0.5)
    P.burst(hx,hy,12,3,speed=(1.5,3.5),life=(3,4),g=0.15,ramp='sage',kind='drop',size=(1,1))
    P.burst(hx,hy,10,3,speed=(1,3),life=(3,5),ramp='champ',kind='petal')
    P.burst(hx,hy,8,4,speed=(0.5,1.5),ang=(-150,-30),life=(3,4),ramp='champ',kind='spark',size=(1,1))
def vorr(fr,P,rng):
    c=(92,62); R=52; sq=0.8; a0=-165; sw=205
    hx,hy=arcpt(c,R,sq,40); prog={1:0.2,2:0.65,3:1.0,4:1.0,5:1.0}
    hand=(122,72)
    for i,F in enumerate(fr):
        if i==0: sparkle(F,124,70,'storm',2); bolt(F,118,66,128,76,'storm',rng,3,2,1.2)
        swing(F,i,c,R+4,sq,a0,sw,8,'storm','cyan',second=False)
        if i in prog and i<=3:
            ang=a0+sw*prog[i]; bx,by=arcpt(c,R,sq,ang)
            # chain links from hand to ball
            n=9
            for k in range(1,n):
                t=k/n; lx=hand[0]+(bx-hand[0])*t; ly=hand[1]+(by-hand[1])*t-6*math.sin(math.pi*t)
                ellipse_sprite(F,lx,ly,2.2,1.3,math.atan2(by-hand[1],bx-hand[0])+(k%2)*1.57,'iron',0.75)
            disc(F,bx,by,5.5,'iron'); 
            for k in range(6):
                a=k*60; star(F,bx+6*math.cos(math.radians(a)),by+6*math.sin(math.radians(a)),3,2.2,0.6,'iron',outline=False)
            bolt(F,bx-6,by-8,bx+8,by+6,'storm',rng,4,3,1.3,outline=False)
        hit(F,i,hx+2,hy+2,'storm',1.25,10,'cyan')
        if i in (3,4):
            for k in range(6 if i==3 else 3):
                a=math.radians(rng.uniform(0,360)); L=rng.uniform(14,26)
                bolt(F,hx,hy,hx+L*math.cos(a),hy+L*0.8*math.sin(a),'storm',rng,4,3,1.4)
            ring(F,hx,110,24 if i==3 else 34,3.5,1.3,'storm',0.8,keep=1 if i==3 else 0.6)
    P.burst(hx,hy,14,3,speed=(2,5),life=(2,4),ramp='cyan',kind='spark',size=(1,2))
    P.burst(hx,108,10,3,speed=(1,2.5),ang=(-160,-20),life=(3,4),g=0.25,ramp='stone',kind='dot',size=(1,2))
    P.burst(hx,hy,7,5,speed=(0.3,0.9),life=(3,3),ramp='cyan',kind='spark',size=(1,1))
def shirase(fr,P,rng):
    c=(102,14); R=108; sq=0.66; a0=152; sw=-124
    hx,hy=arcpt(c,R,sq,58)
    for i,F in enumerate(fr):
        if i==0: sparkle(F,150,88,'ruby',3)
        if i==1: line(F,40,74,150,86,1,1,'ruby',0.9,1.0,keep=0.8,core=False)
        swing(F,i,c,R,sq,a0,sw,9,'ruby','hush')
        if i==3:
            for k in range(5):
                x=rng.uniform(70,180); line(F,x,rng.uniform(66,82),x+rng.uniform(-6,6),rng.uniform(88,100),1.2,0.4,'hush',0.5,0.8,outline=False,core=False)
            line(F,20,60,200,52,1,1,'ruby',1,1,keep=0.6,outline=False,core=False)
        hit(F,i,hx,hy,'ruby',1.0,6,'hush')
    P.burst(hx,hy,16,3,speed=(1,3.5),ang=(-60,60),life=(3,5),g=0.05,ramp='ruby',kind='petal')
    P.burst(120,84,10,4,speed=(0.5,1.5),life=(3,4),ramp='hush',kind='spark',size=(1,1))
def renka(fr,P,rng):
    cx,cy=152,80; pv=(124,82); L=46
    for i,F in enumerate(fr):
        if i==0: sparkle(F,136,86,'magenta',2)
        op={1:1.0,2:0.5,3:0.06}.get(i)
        if op is not None:
            for s_ in (1,-1):
                a=math.radians(s_*(op*34+3))
                x1,y1=pv[0]+L*math.cos(a),pv[1]+L*math.sin(a)
                line(F,pv[0],pv[1],x1,y1,6.5,1,'iron',0.55,1.0)
                line(F,pv[0]+4,pv[1],x1,y1,2.2,0.4,'magenta',0.7,1.0,outline=False)
            disc(F,pv[0],pv[1],3,'iron')
            if i==2: crescent(F,pv[0],pv[1],L-2,6,-40,40,'magenta',keep=0.9,lead=0.5)
        if i==3:
            star(F,cx+4,cy,4,28,3.5,'magenta',rot=0.785); star(F,cx+4,cy,8,11,3,'magenta',rot=0.2)
            line(F,96,cy+3,200,cy-3,1.6,1.6,'ruby',0.95,0.95,outline=True)
        if i==4:
            star(F,cx+4,cy,4,15,2.5,'magenta',rot=0.785,keep=0.85); ring(F,cx+4,cy,16,14,1.6,'magenta',0.75)
            line(F,100,cy+3,140,cy+1,1.4,0.4,'ruby',0.8,0.6); line(F,164,cy-1,200,cy-3,0.4,1.4,'ruby',0.6,0.8)
        if i==5: ring(F,cx+4,cy,22,19,1.4,'magenta',0.6,keep=0.75)
    for k in range(16): P.burst(cx+rng.uniform(-30,30),cy+rng.uniform(-20,25),1,rng.choice([2,3,3,4]),speed=(0.6,1.3),ang=(-110,-70),life=(2,4),ramp='magenta',kind='flame',size=(2,5),drag=0.92)
    P.burst(cx,cy,10,3,speed=(1.5,4),life=(2,4),ramp='iron',kind='shard')
    P.burst(cx,cy,6,5,speed=(0.3,0.8),life=(3,3),ramp='magenta',kind='spark',size=(1,1))
def kuroha(fr,P,rng):
    c=(104,68); R=42; sq=0.95; a0=-105; sw=170
    ex,ey=arcpt(c,R,sq,a0+sw); hx,hy=arcpt(c,R,sq,20)
    for i,F in enumerate(fr):
        if i==0: ring(F,hx,hy,22,20,1.2,'hush',0.65); sparkle(F,134,82,'lav',2)
        if i==1: ring(F,hx,hy,12,11,1.4,'hush',0.8); ring(F,hx,hy,20,18,1,'hush',0.5,keep=0.5)
        swing(F,i,c,R,sq,a0,sw,11,'hush','lav')
        if i in (3,4): crescent(F,ex-7,ey-2,8,4 if i==3 else 3,10,240,'lav',keep=1 if i==3 else 0.7)
        if i==3: star(F,hx,hy,4,18,1.5,'lav',rot=0.785); star(F,hx,hy,4,9,1.2,'lav',rot=0,outline=False)
        if i==4: star(F,hx,hy,4,11,1.2,'lav',rot=0.785,keep=0.8)
    P.burst(hx,hy,8,3,speed=(0.8,2),ang=(-160,-20),life=(3,5),g=0.05,ramp='feather',kind='feather')
    P.burst(hx,hy,10,3,speed=(1,3),life=(2,4),ramp='lav',kind='spark',size=(1,1))
def emiri(fr,P,rng):
    c=(96,76); R=50; sq=0.85; a0=85; sw=-145
    hx,hy=arcpt(c,R,sq,10)
    for i,F in enumerate(fr):
        if i==0: sparkle(F,136,104,'jade',3)
        swing(F,i,c,R,sq,a0,sw,13,'jade','nature')
        hit(F,i,hx,hy,'jade',1.0,8)
        sp=[(130,9),(142,13),(154,17),(166,12),(176,8)]
        g={3:1.0,4:1.0,5:0.6}.get(i)
        if g:
            for k,(x,h) in enumerate(sp):
                hh=h*g*(0.7 if i==3 and k>2 else 1)
                line(F,x,110,x+(k-2)*1.2,110-hh,7,0.3,'jade',0.45,1.0,keep=1 if i<5 else 0.55)
    P.burst(150,104,14,4,speed=(1.5,3.5),ang=(-160,-20),life=(3,4),g=0.3,ramp='jade',kind='shard')
    P.burst(hx,hy,10,3,speed=(1,3),life=(2,4),ramp='jade',kind='spark',size=(1,1))
def mao(fr,P,rng):
    c=(100,60); R=52; sq=0.6; a0=165; sw=-160
    saw=lambda u: 3.0*((u*20)%1.0)
    hx,hy=arcpt(c,R,sq,40)
    for i,F in enumerate(fr):
        if i==0: [dot(F,rng.uniform(120,150),rng.uniform(78,92),'fire',0.9) for _ in range(5)]
        swing(F,i,c,R,sq,a0,sw,11,'magenta','fire',wob=saw)
        hit(F,i,hx,hy,'fire',1.0,10,'magenta')
    for f0 in (2,3,4):
        P.burst(hx,hy,12 if f0==3 else 6,f0,speed=(2.5,5.5),ang=(-150,-30),life=(3,4),g=0.55,ramp='fire',kind='streak',drag=0.95)
    P.burst(hx,hy,10,3,speed=(1,3),life=(3,4),g=0.3,ramp='gold',kind='dot',size=(1,2))
def hotaru(fr,P,rng):
    y=72
    for i,F in enumerate(fr):
        if i==0: [sparkle(F,rng.uniform(110,140),rng.uniform(60,85),'amber',1,0.9) for _ in range(4)]
        L={1:0,2:0.45,3:1.0,4:0.85,5:0.5}.get(i)
        if L:
            line(F,116,y+2,116+80*L,y,11 if i==3 else 8,0.5,'amber',0.45,1.0,keep=1 if i<5 else 0.5)
            if i in (2,3,4): line(F,116,y+2,116+80*L,y,3,0.3,'gold',0.95,1.0,outline=False)
        if i==3: ring(F,190,y,5,10,1.4,'amber',0.9); ring(F,176,y+1,4,8,1.2,'amber',0.75); star(F,195,y,8,8,2,'amber')
        if i==4: ring(F,190,y,7,14,1.2,'amber',0.7,keep=0.7)
    for k in range(22):
        f0=rng.choice([0,1,2,3,3,4]); P.burst(rng.uniform(120,190),rng.uniform(55,90),1,f0,speed=(0.3,1.2),life=(2,4),ramp='amber',kind='spark',size=(1,1))
    P.burst(192,y,10,3,speed=(1.5,3.5),ang=(-60,60),life=(2,4),ramp='gold',kind='dot',size=(1,2))
def mio(fr,P,rng):
    c=(102,86); R=56; sq=0.42; a0=178; sw=-205
    hx,hy=arcpt(c,R,sq,-10)
    for i,F in enumerate(fr):
        if i==0: sparkle(F,128,108,'teal',2)
        swing(F,i,c,R,sq,a0,sw,9,'teal','wind')
        hit(F,i,hx,hy,'teal',0.9,8)
    for f0 in (2,3,4):
        P.burst(hx-10,hy+4,8,f0,speed=(1,3),ang=(-170,-10),life=(3,4),g=0.05,ramp='teal',kind='leaf')
    P.burst(hx,hy,8,3,speed=(1,3),life=(2,4),ramp='jade',kind='leaf')
def beniko(fr,P,rng):
    c=(102,72); R=48; sq=1.0; a0=-110; sw=185
    wav=lambda u: 3.2*np.sin(u*np.pi*7)
    hx,hy=arcpt(c,R,sq,30)
    for i,F in enumerate(fr):
        if i==0: sparkle(F,136,74,'gold',2)
        swing(F,i,c,R,sq,a0,sw,13,'fire','crimson',wob=wav)
        hit(F,i,hx,hy,'fire',1.0,8,'crimson')
    P.burst(hx,hy,12,3,speed=(1,3),ang=(-120,40),life=(3,5),g=0.05,ramp='crimson',kind='petal')
    for k in range(8): P.burst(rng.uniform(120,170),rng.uniform(60,100),1,rng.choice([3,4,5]),speed=(0.6,1.2),ang=(-100,-80),life=(2,3),ramp='fire',kind='flame',size=(1,4))
def mizuki(fr,P,rng):
    base=(128,54)
    for i,F in enumerate(fr):
        if i==0: sparkle(F,136,46,'water',2)
        th={2:(-14,0.6,5),3:(-6,1.0,9),4:(-6,0.85,6)}.get(i)
        if i==1: line(F,base[0],base[1],base[0]+30,base[1]+4,3,0.3,'water',0.5,0.9,keep=0.7)
        if th:
            a=math.radians(th[0]); L=68*th[1]; ex,ey=base[0]+L*math.cos(a),base[1]+L*math.sin(a)
            line(F,base[0],base[1],ex,ey,th[2],0.4,'water',0.4,1.0,keep=1 if i<4 else 0.75)
            if i==3:
                ring(F,ex-6,ey+0.6,4,9,1.4,'water',0.9); ring(F,ex-16,ey+1.6,3,7,1.2,'water',0.75)
                star(F,ex,ey,6,8,2,'water'); [sparkle(F,ex+rng.uniform(-8,8),ey+rng.uniform(-8,8),'coral',1) for _ in range(4)]
            if i==2: line(F,base[0],base[1]+8,base[0]+40,base[1]+1,2,0.3,'water',0.4,0.9,keep=0.8)
        if i==5: ring(F,196,47,8,13,1.2,'water',0.6,keep=0.6)
    P.burst(194,47,14,3,speed=(1,3),ang=(-80,80),life=(3,4),g=0.2,ramp='water',kind='drop')
    P.burst(194,50,6,5,speed=(0.3,0.9),life=(3,3),ramp='water',kind='spark',size=(1,1))
    P.burst(194,47,8,3,speed=(1,2.5),life=(2,4),ramp='coral',kind='dot',size=(1,2))
def shiden(fr,P,rng):
    m1=(137,69); m2=(148,62)
    for i,F in enumerate(fr):
        if i==0: sparkle(F,150,92,'volt',2,0.9); sparkle(F,120,80,'volt',1,0.7)
        if i==1: sparkle(F,m1[0]-6,m1[1]+4,'volt',2); bolt(F,m1[0]-14,m1[1]+6,m1[0]-4,m1[1]+2,'volt',rng,3,2,1.1,outline=False)
        if i==2: star(F,*m1,6,6,2,'volt')
        if i==3:
            star(F,*m2,8,13,3,'volt',squash=0.7); line(F,m2[0],m2[1],204,m2[1]-2,4,2,'volt',0.8,1.0)
            star(F,203,m2[1]-2,6,7,2,'volt')
            for k in range(3): bolt(F,m2[0]+8,m2[1],m2[0]+20+k*12,m2[1]+rng.uniform(-10,10),'volt',rng,3,3,1.1,outline=False)
        if i==4: line(F,m2[0]+10,m2[1],204,m2[1]-2,2,1,'volt',0.6,0.9,keep=0.8); star(F,203,m2[1]-2,6,5,1.5,'volt',keep=0.8)
        if i in (4,5): 
            for k in range(3): disc(F,m2[0]+4+k*5,m2[1]-3-k*4-(i-4)*4,2.5+k*0.6,'smoke',keep=0.8 if i==4 else 0.5)
        if i==5: line(F,m2[0]+30,m2[1]-1,204,m2[1]-2,1,1,'volt',0.6,0.6,keep=0.4,outline=False,core=False)
    P.burst(203,m2[1]-2,12,3,speed=(1.5,4),life=(2,4),ramp='volt',kind='spark',size=(1,2))
    P.burst(m2[0],m2[1],6,3,speed=(0.5,1.5),ang=(-150,-30),life=(3,5),g=0.08,ramp='feather',kind='feather')
def fan(F,cx,cy,R,a0,sw,ramp,keep=1.0):
    r,ang=polar(cx,cy)
    u=((ang-a0)%360)/sw
    m=(u>=0)&(u<=1)&(r<=R)&(r>=3)
    rib=(np.abs(((u*9)%1)-0.5)<0.18)
    I=np.where(rib,0.95,0.55)*np.clip(r/R+0.3,0,1)
    I=np.where(r>R-1.5,1.0,I)
    F.paint(m,I,ramp,True,keep)
def kohaku(fr,P,rng):
    for i,F in enumerate(fr):
        if i==0: dot(F,124,40,'gold',1,2); dot(F,128,90,'gold',1,2)
        if i==1: fan(F,124,46,14,-80,60,'crimson',0.8)
        if i==2: fan(F,126,46,20,-70,110,'crimson'); crescent(F,126,46,24,4,-70,50,'amber',keep=0.85)
        if i==3:
            fan(F,128,46,22,-40,120,'crimson'); fan(F,132,82,22,-60,110,'crimson')
            crescent(F,128,46,27,5,-60,90,'amber'); crescent(F,132,82,27,5,-90,60,'amber')
            star(F,166,62,8,10,2.5,'amber')
        if i==4: crescent(F,132,64,30,4,-80,80,'amber',keep=0.75); star(F,166,62,8,7,2,'amber',keep=0.8)
        if i==5: ring(F,166,62,14,12,1.2,'crimson',0.7,keep=0.6)
    P.burst(166,62,14,3,speed=(1,3),life=(3,5),g=0.05,ramp='crimson',kind='petal')
    for k in range(8): P.burst(rng.uniform(140,180),rng.uniform(40,90),1,rng.choice([3,4,5]),speed=(0.5,1),ang=(-100,-80),life=(2,3),ramp='amber',kind='flame',size=(1,3))
    P.burst(166,62,6,3,speed=(1,2),life=(3,4),ramp='gold',kind='dot',size=(2,2))
def jin(fr,P,rng):
    cA=(110,60); cB=(112,74)
    hx,hy=150,68
    rain=[(rng.uniform(20,205),rng.uniform(0,120)) for _ in range(34)]
    for i,F in enumerate(fr):
        for (x,y) in rain:
            yy=(y+i*15)%118+1; xx=x-((y+i*15)//118)*0  
            if 2<xx<207: line(F,xx,yy,xx-1.5,yy+5,1,1,'rain',0.6,0.9,outline=False,core=False)
        if i==0: sparkle(F,124,40,'steel',2)
        if i in (2,3,4,5):
            kA={2:1,3:0.9,4:0.6,5:0.3}[i]
            crescent(F,cA[0],cA[1],40,8*kA+1,-125,45,'steel',keep=min(1,kA+0.2),lead=0.6)
            crescent(F,cA[0],cA[1],41,2,-110,40,'fire',keep=min(1,kA+0.2),core=False,outline=False)
        if i in (3,4,5):
            kB={3:1,4:0.7,5:0.35}[i]
            crescent(F,cB[0],cB[1],38,8*kB+1,125,-45,'steel',keep=min(1,kB+0.2),lead=0.6)
            crescent(F,cB[0],cB[1],39,2,110,-40,'fire',keep=min(1,kB+0.2),core=False,outline=False)
        hit(F,i,hx,hy,'fire',0.9,8,'steel')
    P.burst(hx,hy,12,3,speed=(1.5,3.5),life=(2,4),g=0.2,ramp='rain',kind='drop')
    P.burst(hx,hy,8,2,speed=(1.5,3),life=(2,3),ramp='fire',kind='spark',size=(1,1))
def garan(fr,P,rng):
    oc=(78,56); n=6; fist=(146,72)
    for i,F in enumerate(fr):
        for k in range(n):
            a=math.radians(k*360/n+i*24)
            ox,oy=oc[0]+42*math.cos(a),oc[1]+13*math.sin(a)
            pull={2:0.35,3:0.85,4:0.6}.get(i,0)*(1 if math.cos(a)>-0.2 else 0.3)
            x=ox+(fist[0]-ox)*pull; y=oy+(fist[1]-oy)*pull
            disc(F,x,y,4.2 if math.sin(a)>0 else 3.4,'bead',keep=1 if i<6 else 0.6)
            if pull>0.3: line(F,ox+(x-ox)*0.5,oy+(y-oy)*0.5,x,y,1.5,3,'bead',0.4,0.8,outline=False,core=False,keep=0.7)
        if i==3:
            star(F,*fist,12,16,4,'bead',rot=0.1); ring(F,*fist,18,15,1.6,'gold',0.85)
            for k in range(8): a=k*45+20; r1=20; line(F,fist[0]+8*math.cos(math.radians(a)),fist[1]+8*math.sin(math.radians(a)),fist[0]+r1*math.cos(math.radians(a)),fist[1]+r1*math.sin(math.radians(a)),1.4,0.4,'gold',0.8,1,outline=False)
        if i==4: star(F,*fist,12,10,3,'bead',keep=0.85); ring(F,*fist,24,20,1.3,'bead',0.75)
        if i==5: ring(F,*fist,30,25,1.1,'gold',0.6,keep=0.6)
    P.burst(fist[0],fist[1],12,3,speed=(1.5,4),ang=(-170,90),life=(3,4),g=0.3,ramp='stone',kind='shard')
    P.burst(fist[0],fist[1],10,3,speed=(1,2.5),life=(3,5),ramp='bead',kind='leaf')
CFG={'nyxara':dict(draw=nyx),'kael':dict(draw=homura),'seraphine':dict(draw=seraphine),'vorr':dict(draw=vorr),
 'shirase-kuren':dict(draw=shirase),'renka-kuro':dict(draw=renka),'sable':dict(draw=kuroha),'emiri-hisui':dict(draw=emiri),
 'mao-enka':dict(draw=mao),'hotaru-ame':dict(draw=hotaru),'mio-aoba':dict(draw=mio),'beniko-ran':dict(draw=beniko),
 'mira':dict(draw=mizuki),'rook':dict(draw=shiden),'lunette':dict(draw=kohaku),'jin':dict(draw=jin),'halden':dict(draw=garan)}
VREV='/workspace/Veilforgev2-ref/art/character-designs/cast-revamp/'
def body_frames(cid):
    S=Image.open(VREV+cid+'/sheet.png').convert('RGBA')
    return [S.crop((c*298,402,(c+1)*298,603)) for c in range(4)]
def on_sprite(cid,cells,path,bg=(20,18,28)):
    bf=body_frames(cid); fr=[]
    for i,c in enumerate(cells):
        cv=Image.new('RGBA',(W*2,H*2),bg+(255,))
        b=bf[FRAME_MAP[str(i)]]; cv.alpha_composite(b,(OFF[0]*2,OFF[1]*2))
        fx=Image.fromarray(c,'RGBA').resize((W*2,H*2),Image.NEAREST); cv.alpha_composite(fx)
        fr.append(cv.convert('RGB'))
    durs=[62]*len(fr); durs[-1]=62+400
    q=[f.convert('P',palette=Image.ADAPTIVE,colors=255) for f in fr]
    q[0].save(path,save_all=True,append_images=q[1:],duration=durs,loop=0)
    return fr
if __name__=='__main__':
    which=sys.argv[1:] or list(CFG)
    os.makedirs('/workspace/fx-kits-v2-work/basic',exist_ok=True)
    for cid in which:
        cells=build(cid)
        np.save('/workspace/fx-kits-v2-work/basic/%s.npy'%cid,np.stack(cells))
        fr=on_sprite(cid,cells,'/workspace/fx-kits-v2-work/basic/%s-on-sprite.gif'%cid)
        strip=Image.new('RGB',(W*2*4,H*2)); 
        for k,j in enumerate([1,2,3,4]): strip.paste(fr[j],(k*W*2,0))
        strip.save('/workspace/fx-kits-v2-work/basic/%s-strip.png'%cid)
        print(cid,'ok',[int((c[...,3]>0).sum()) for c in cells])
