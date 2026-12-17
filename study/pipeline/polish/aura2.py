
from plib import *
gd=R['gold']; WHITE=(255,253,240)
W,H=96,140; cx=48; FY=130; N=8
yy,xx=grid(H,W)
def pnoise(seed,cellx,celly,period,shift_y):
    """value noise, periodic in y with 'period' px, sampled at (x, y+shift_y)"""
    g=np.random.default_rng(seed)
    gy=period//celly; gx=W//cellx+3
    G=g.random((gy,gx))
    Y=(yy+shift_y)%period/celly; X=xx/cellx
    y0=np.floor(Y).astype(int); x0=np.floor(X).astype(int)
    fy=Y-y0; fx=X-x0
    sy=fy*fy*(3-2*fy); sx=fx*fx*(3-2*fx)
    y1=(y0+1)%gy; y0=y0%gy
    a=G[y0,x0]; b=G[y0,x0+1]; c=G[y1,x0]; d=G[y1,x0+1]
    return (a*(1-sx)+b*sx)*(1-sy)+(c*(1-sx)+d*sx)*sy
def layers(mask,maxn=14):
    L=np.full(mask.shape,-1); m=mask.copy(); i=0
    while m.any() and i<maxn:
        e=erode(m); L[m&~e]=i; m=e; i+=1
    L[m]=maxn
    return L
def frame(t):
    img=blank(H,W); ph=t/N
    pulse=1+0.07*np.cos(TAU*(t-4)/N)
    u=np.clip((FY-yy)/(FY-6),0,1.2)
    HC=64; RY=34
    Rx=np.where(yy<HC,42,42-(yy-HC)/(FY-HC)*10)*pulse
    vy=np.where(yy<HC,(yy-HC)/RY,0)
    r=np.sqrt(((xx-cx)/Rx)**2+vy**2)
    n1=pnoise(1,4,18,70,70*ph)        # tall tongues, rise 70 px per loop
    n2=pnoise(2,3,7,35,70*ph)         # fine flicker, 2 periods per loop
    n3=pnoise(3,5,10,70,70*ph)
    up=np.clip((HC+6-yy)/40,0,1)      # tongue weight: strong on the crown
    F=(1-r)*38+np.clip(n1-0.36,0,1)**1.8*(16+110*up)+(n2-0.5)*5-1
    F=np.where(yy>FY, F-(yy-FY)*3.5, F)
    M=(F>0)
    M[:3]=False; M[-3:]=False; M[:,:3]=False; M[:,-3:]=False
    for _ in range(2):
        M&=(np.roll(M,1,1)|np.roll(M,-1,1))          # no 1 px wide slivers
        M&=(np.roll(M,1,0)|np.roll(M,-1,0))
    L=layers(M)
    col={0:gd[0],1:gd[1],2:gd[2],3:gd[2],4:gd[3],5:gd[3],6:gd[4],7:gd[4]}
    for l,c in col.items():
        mm=(L==l); img[mm,:3]=c; img[mm,3]=255
    inner=M&(L>=8)
    img[inner,:3]=WHITE; img[inner,3]=255
    # hollow body window (keeps the chibi readable): inner dome, ragged edge
    rim=0.17+0.06*(n3-0.5)*2
    hollow=M&(r<1-rim+(n2-0.5)*0.05)&(yy<FY-1)
    img[hollow,3]=0; img[hollow,:3]=0
    hed=hollow&~erode(hollow)
    img[hed,:3]=WHITE; img[hed,3]=255
    hed2=hollow&~hed&~erode(hollow&~hed)
    img[hed2,:3]=gd[3]; img[hed2,3]=255
    hed3=hollow&~hed&~hed2&~erode(hollow&~hed&~hed2)
    # interior rising streaks (periodic): 10 streaks, rise 70 px per loop
    g=np.random.default_rng(11)
    for k in range(12):
        x=cx+g.uniform(-26,26); y0=g.uniform(0,70); ln=g.integers(3,7)
        for rep in (0,70):
            yb=FY-((y0+70*ph)%70)-rep*0.0 - (rep)
            for q in range(ln):
                y=yb-q
                if 30<y<FY-2 and img[int(y),int(x),3]==0:
                    px(img,x,y,gd[3] if q<ln-2 else gd[2])
    # ground ring: clean ellipse, 2 px band, bright front arc pulses
    for (a,b,c) in ((34*pulse,6,gd[1]),(33*pulse,5,gd[2])):
        for (x,y) in ellipse_px(cx,FY,a,b):
            if img[y,x,3]==0 or c==gd[2]: px(img,x,y,c)
    for k,(x,y) in enumerate(ellipse_px(cx,FY,33*pulse,5)):
        ang=math.atan2(y-FY,x-cx)
        if ang>0 and math.sin(ang*3+TAU*ph)>0.4: px(img,x,y,gd[4])
    # rising sparks outside the rim (each lives part of the loop -> periodic)
    g=np.random.default_rng(5)
    for k in range(18):
        p0=g.integers(0,N); life=g.integers(3,6); side_=g.choice([-1,1])
        x0=cx+side_*g.uniform(18,40); y0=g.uniform(40,FY-6); vy=g.uniform(5,8); sway=g.uniform(-1,1)
        age=(t-p0)%N
        if age<life:
            x=x0+sway*age+side_*age*0.6; y=y0-vy*age
            if 4<y<H-4 and 4<x<W-4:
                if age==0: sparkle(img,x,y,2,gd)
                elif age<life-1: px(img,x,y,gd[4]); px(img,x,y+1,gd[3]); px(img,x,y+2,gd[2])
                else: px(img,x,y,gd[2])
    return img
cells=[frame(t) for t in range(N)]
assert (frame(N)==cells[0]).all(), 'not seamless'
print('edges',[edge_count(c) for c in cells])
if len(sys.argv)>1 and sys.argv[1]=='save':
    save('auras/battle-aura-gold',cells,(cx,FY),'Repainted as a hand-tuned procedural loop: layered flame envelope with tongues that rise exactly one noise period per loop, five-step gold bevel (dark outline -> white inner edge), solid white-hot tip, ragged hollow interior with rising streaks, a clean pulsing ground ellipse and 18 rising sparks with lifetimes inside the loop. Seamless (frame 8 == frame 0 verified). Same cell, frames, fps, anchor and sync (pulse on frame 4).',
      notes='Sovereign Flame Aura rev 2. Seamless 8-frame loop at 10 fps, draw BEHIND the character with the anchor on the feet. Breathes out on frame 4 (sync.pulse). The interior is hollow so the character stays readable; the white-hot tip and inner edge carry the glow. Procedural so the loop is exact.',
      source='Procedural, hand-tuned (fx-work/polish/aura2.py, copy in study/pipeline/polish/)')
