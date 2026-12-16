
import sys; sys.path.insert(0,'/workspace/fx-work/batch3')
from b3lib import *
OUT=REPO+'/stage/'
def base(id_,name,el,pals,fps,loop,sync,fits,sfx,notes,attach,anchor,chant=None,src='Procedural (fx-work/batch3/stage2.py)'):
    return dict(id=id_,category='stage',skill_name=name,chant=chant,element=el,pals=pals,fps=fps,loop=loop,loop_start=0,anchor=anchor,attach=attach,sync=sync,fits=fits,sfx_hint=sfx,notes=notes,source=src)
rng=np.random.default_rng(7)

# 6 boss-aura-rift: seamless 8f loop behind boss. 96x140 art
W,H,N=96,140,8; cx=W/2; ground=H-8; top=10
yy,xx=grid(H,W); rf=R['rift']; vd=R['void']
def basew(y):
    u=(ground-y)/(ground-top)
    w=np.where(u<0.55,36+6*np.sin(np.clip(u/0.55,0,1)*np.pi/2),42*np.clip((1-u)/0.45,0,1)**0.8)
    return np.where((u>=0)&(u<=1),w,-1)
tongues=[(rng.uniform(-1,1),int(rng.integers(0,N)),rng.uniform(0.8,1.3)) for _ in range(18)]
sparks=[(rng.uniform(8,W-8),rng.uniform(30,H-12),int(rng.integers(0,N))) for _ in range(12)]
cracks=[(rng.uniform(-1,1),rng.uniform(0.2,0.8)) for _ in range(5)]
cells=[]
for t in range(N):
    ph=TAU*t/N
    sway=2.5*np.sin(ph)*np.clip((ground-yy)/(ground-top),0,1)**2
    w=basew(yy)*(1+0.06*np.sin(TAU*yy/28+ph)+0.025*np.sin(TAU*yy/15-2*ph))
    e=w-np.abs(xx-cx-sway)
    F=np.zeros((H,W))
    F=np.where((e>=0)&(e<1.5),0.15,F); F=np.where((e>=1.5)&(e<4),0.4,F); F=np.where((e>=4)&(e<7),0.6,F); F=np.where((e>=7)&(e<9.5),0.3,F); F=np.where((e>=9.5)&(e<11),0.15+0.15*(np.cos(ph-np.pi)>0.7),F)
    for side,p0,sc in tongues:
        s=((t+p0)%N)/N; yb=ground-36-(1-abs(side))*72
        xb=cx+np.sign(side)*max(basew(np.array([yb]))[0]-3,2)
        ty=yb-s*36*sc; tx=xb+side*5*s; h=9*(1-s)+3; wd=3.5*(1-0.5*s)+1
        above=np.clip((ty-yy)/h,0,1); dx=(xx-tx)/(wd*(1-0.85*above)+0.3); dy=(yy-ty)/h
        F=np.maximum(F,(1-(dx**2+dy**2))*(1.05-0.6*s))
    img=blank(H,W)
    # inner void haze: dark violet dithered band just inside the rim
    inner=(e>=11)&(e<15)&(((xx+yy+t)%2)==0)
    img[inner,:3]=vd[1]; img[inner,3]=255
    paint(img,F,rf[:5],thr=[0.1,0.28,0.5,0.72,0.93])
    # ground rune ring with rotating ticks (8-fold, rotates 45 deg per loop)
    d=np.sqrt(((xx-cx)/40)**2+((yy-ground)/6)**2)
    ring=np.abs(d-1)<0.09
    img[ring&(img[...,3]==0),:3]=rf[2]; img[ring&(img[...,3]==0),3]=255
    for k in range(8):
        a=TAU*k/8+ph/8
        x=cx+40*np.cos(a); y=ground+6*np.sin(a)
        px(img,x,y,rf[4]); px(img,x,y-1,rf[3])
    for sx,sy,p0 in sparks:
        s=((t+p0)%N)/N; y=sy-s*40
        px(img,sx,y,vd[4]); px(img,sx,y+1,vd[2])
    cells.append(np.pad(img,((4,4),(4,4),(0,0))))
finish(base('boss-aura-rift','Riftborn Dread','void',['rift','void'],10,True,dict(loop_start=0,pulse=4,end=7),
 ['any boss or elite enemy (engine Combatant.boss = true)','enemy-side ultimate-ready state','e.g. current placeholder bosses Kairi, Vorr, Homura, Nyxara, Kuroha'],
 'loop: deep ominous rumble with a heartbeat-like swell every loop',
 'Rift-red flame envelope with a dithered dark-violet inner haze and a rotating 8-tick rune ring at the feet; centre left clear so the boss stays readable. Same construction as auras/battle-aura-gold so the player and boss auras feel like a pair (gold vs rift red).','boss feet (bottom-centre); draw BEHIND the boss sprite','ground'),
 cells,(int(cx)+4,int(ground)+4),OUT+'boss-aura-rift',dict(layer='behind',game_hooks=['enemy with boss: true for the whole fight','pair with stage/stage-entry-rift on the boss intro']))

# 7 stage-entry-rift: one-shot 14f @16, 120x150
W,H=120,150; cx,cy=60,72; yy,xx=grid(H,W); gd=R['gold']
cells=[]
open_=[0,0,0,0.25,0.55,0.85,1.0,1.0,0.9,0.6,0.3,0.08,0,0]
length=[10,30,56,60,60,60,60,62,60,58,54,44,0,0]
for t in range(14):
    img=blank(H,W); L=length[t]; o=open_[t]
    if L>0:
        halfw=1+o*16
        v=np.abs(yy-cy)/max(L,1); wprof=halfw*np.clip(1-v**1.6,0,1)
        jag=1.5*np.sin(yy*0.9)+1.0*np.sin(yy*2.3)
        e=wprof-np.abs(xx-cx-jag*(0.4+o))
        F=np.where((e>=0)&(v<1),np.clip(e/max(halfw,1),0,1),0)
        mask=(e>=0)&(v<1)
        # gold rim, red interior, violet-black core
        rim=mask&~erode(erode(mask))
        img[mask,:3]=vd[1]; img[mask,3]=255
        mid=mask&(F<0.55); img[mid,:3]=rf[2]
        img[mask&(F<0.3),:3]=rf[3]
        img[rim,:3]=gd[3]
        img[mask&(F>0.75),:3]=vd[0]
        if t<=2: img[mask,:3]=gd[4]
    if t==7:
        f=disc_field(yy,xx,cx,cy,44,1.2)
        rr=rays_field(yy,xx,cx,cy,12,30,58,4,rot=0.13)
        paint(img,rr,[gd[1],gd[2],gd[3]],thr=[0.1,0.4,0.75])
        paint(img,f,[gd[2],gd[3],gd[4],(255,255,255)],thr=[0.05,0.3,0.55,0.8],mask=f>0.05)
    if 8<=t<=11:
        r=[30,42,52,58][t-8]; w=[4,3,2,1][t-8]
        f=ring_field(yy,xx,cx,cy,r,w,1.15)
        rr=img.copy(); paint(rr,f,[rf[1],rf[2],gd[3]],thr=[0.1,0.45,0.8])
        m=(rr[...,3]>0)&(img[...,3]==0); img[m]=rr[m]
        for k in range(10):
            a=TAU*k/10+0.3; d=r-4+k%3*3
            sparkle(img,cx+d*np.cos(a),cy+d*1.15*np.sin(a),[3,2,2,1][t-8],gd)
    if t in (12,13):
        for k in range(10):
            a=TAU*k/10+0.3; d=58+(t-12)*2
            px(img,cx+d*np.cos(a)*0.95,cy+d*1.1*np.sin(a)*0.95,gd[2] if t==12 else gd[1])
        if t==12: sparkle(img,cx,cy,3,gd)
        else: px(img,cx,cy,gd[3])
    cells.append(img)
finish(base('stage-entry-rift','Veil Tear','void',['rift','gold','void'],16,False,dict(anticipation=0,peak=7,hits=[7],end=13),
 ['battle start (enemies step out of the tear), boss intro, wave change, summon-to-field','any biome (it is the game\'s rift motif, not a place)'],
 'rising tearing-cloth shriek (0-6), bright boom on frame 7, glassy sparkle tail',
 'A gold-rimmed crack (0-2) tears open into a red rift with a void core (3-6), flashes gold-white on 7, throws a shockwave ring and sparkles (8-11) and seals to a single glint (12-13). Uses the altar.jpg ring colours (gold rim, rift red core).','centre of the enemy side (or the boss)','center',chant='The veil parts. Something answers.'),
 cells,(cx,cy),OUT+'stage-entry-rift',dict(layer='front',game_hooks=['battle start / boss intro (before enemy sprites appear on frame 7)','pair with stage/boss-aura-rift']))

# 8 enemy-dissolve-ash: one-shot 14f @14, 96x128, anchor ground
W,H=96,128; cx=48; ground=H-10; ash=R['ash']; fire=R['fire']; sm=R['smoke']
P=[dict(x=rng.normal(cx,11),y=rng.uniform(ground-92,ground-4),vy=rng.uniform(1.6,3.6),vx=rng.uniform(-0.6,0.6),t0=None,kind=int(rng.choice([0,0,0,1,2]))) for _ in range(150)]
for p in P: p['t0']=int(np.clip((ground-p['y'])/92*10+rng.uniform(-1,1),0,10))
cells=[]
for t in range(14):
    img=blank(H,W)
    if t<=3:
        f=ring_field(*grid(H,W),cx,ground,[10,22,30,34][t],[3,3,2,1][t],0.22)
        paint(img,f,[sm[1],sm[2],sm[3]],thr=[0.1,0.45,0.8])
    yyg,xxg=grid(H,W)
    hsh=(np.sin(xxg*12.9898+yyg*78.233)*43758.5453)%1.0
    hsh2=(np.sin(xxg*39.34+yyg*11.13+t*7.7)*24634.6345)%1.0
    front=ground-t*9                       # dissolve front climbs from the feet
    lift=t*2.2
    body=((xxg-cx)/(21-t*0.6))**2+((yyg-(ground-46-lift))/46)**2<=1
    dens=max(0.0,[0.10,0.16,0.18,0.18,0.17,0.15,0.13,0.11,0.09,0.07,0.05,0.03,0.02,0.0][t])
    keep=body&(yyg<front)&(hsh2<dens)
    col=np.where(hsh<0.33,1,np.where(hsh<0.75,2,3))
    for L in (1,2,3):
        m=keep&(col==L); img[m,:3]=ash[L]; img[m,3]=255
    fr=body&(yyg>=front-3)&(yyg<front+1)&(hsh2<0.7)&(t<10)
    img[fr,:3]=fire[3]; img[fr&(hsh<0.4),:3]=fire[4]; img[fr,3]=255
    for p in P:
        age=t-p['t0']*0.9
        if age<0 or age>7: continue
        x=p['x']+p['vx']*age*2+1.5*np.sin(age+p['y']); y=p['y']-p['vy']*age*1.6-age
        if p['kind']==2: col2=fire[4] if age<2 else (fire[3] if age<4 else fire[2])
        else: col2=ash[3] if age<2 else (ash[2] if age<4.5 else ash[1])
        if 1<=y<H-1 and 1<=x<W-1 and y<front: px(img,x,y,col2)
    if t<=5:
        for k in range(5):
            a=k*1.3; r=6+t*3
            sx=cx+r*np.cos(a)*1.4; sy=ground-2-t*2+np.sin(a)*3
            f=disc_field(*grid(H,W),sx,sy,4-t*0.5 if t<5 else 1.5,0.8)
            paint(img,f,[sm[0],sm[1],sm[2]],thr=[0.1,0.4,0.75],mask=img[...,3]==0)
    if t==13:
        for k,(x,y) in enumerate([(40,22),(55,18),(47,12),(60,28),(36,30)]): px(img,x,y,ash[1] if k%2 else ash[2])
    cells.append(img)
finish(base('enemy-dissolve-ash','Ashen Unbinding','neutral',['ash','smoke','fire'],14,False,dict(anticipation=0,peak=3,hits=[0],end=13),
 ['any defeated enemy or grunt (Ashen Legion fits the ash look)','recolour the embers to the enemy element for variety'],
 'soft whump on frame 0, then a dry crumbling hiss rising and fading',
 'A body-sized column of ash crumbles from the feet up behind a glowing ember front (0-9), with a ground puff ring (0-3), smoke at the feet (0-5) and ash flecks lifting off and fading (2-13). In code, clip the enemy sprite from the bottom up in sync with the ember front (front line y = anchor.y - t*18 px in sheet scale, i.e. 9 art px per frame) so the body burns away behind it; the sparse ash flecks overlay the remaining body. The column is sized for ~185px-tall grunts. Frames 11-13 are sparse on purpose.','defeated enemy feet (bottom-centre)','ground'),
 cells,(cx,ground),OUT+'enemy-dissolve-ash',dict(layer='front',game_hooks=['enemy hp reaches 0 (pair with the sprite defeat frames from grunt-spritesheets)']))
print('stage2 done')
