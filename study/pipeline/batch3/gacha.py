
import sys; sys.path.insert(0,'/workspace/fx-work/batch3')
from b3lib import *
OUT=REPO+'/gacha/'
gd=R['gold']; rf=R['rift']; nv=R['nova']; pl=R['pearl']; vd=R['void']; ic=R['ice']; pt=R['petal']
def base(id_,name,el,pals,fps,loop,sync,fits,sfx,notes,attach,anchor='center',chant=None,src='Procedural (fx-work/batch3/gacha.py)'):
    return dict(id=id_,category='gacha',skill_name=name,chant=chant,element=el,pals=pals,fps=fps,loop=loop,loop_start=0,anchor=anchor,attach=attach,sync=sync,fits=fits,sfx_hint=sfx,notes=notes,source=src)
def ray(img,cx,cy,a,r0,r1,w,ramp):
    pts=[(cx+r0*np.cos(a-w/r0*0.5) ,cy+r0*np.sin(a-w/r0*0.5)),(cx+r1*np.cos(a),cy+r1*np.sin(a)),(cx+r0*np.cos(a+w/r0*0.5),cy+r0*np.sin(a+w/r0*0.5))]
    # widen the base so short rays still read
    pts=[(cx+(r0)*np.cos(a)-w*np.sin(a),cy+r0*np.sin(a)+w*np.cos(a)),(cx+r1*np.cos(a),cy+r1*np.sin(a)),(cx+r0*np.cos(a)+w*np.sin(a),cy+r0*np.sin(a)-w*np.cos(a))]
    H,W=img.shape[:2]; m=poly_mask(H,W,pts); bevel(img,m,ramp)
def ring(img,cx,cy,r,w,ramp,sq=1.0,under=False):
    yy,xx=grid(*img.shape[:2]); f=ring_field(yy,xx,cx,cy,r,w,sq)
    n=len(ramp); thr=[0.05+i*0.9/n for i in range(n)]
    paint(img,f,ramp,thr=thr,mask=(img[...,3]==0) if under else None)
def disc(img,cx,cy,r,ramp,sq=1.0):
    yy,xx=grid(*img.shape[:2]); f=disc_field(yy,xx,cx,cy,r,sq)
    n=len(ramp); paint(img,f,ramp,thr=[0.02+i*0.85/n for i in range(n)])
def inward(img,cx,cy,n,r,ramp,rot=0,s=1):
    for k in range(n):
        a=rot+TAU*k/n
        if s: sparkle(img,cx+r*np.cos(a),cy+r*np.sin(a),s,ramp)
        else: px(img,cx+r*np.cos(a),cy+r*np.sin(a),ramp[-2])
def glitter(img,cx,cy,t0,t,n,rad,fall,ramp,seed):
    g=np.random.default_rng(seed)
    for k in range(n):
        a=g.uniform(0,TAU); r=g.uniform(0.5,1)*rad; ph=g.integers(0,3)
        age=t-t0
        x=cx+r*np.cos(a)*(1+0.08*age); y=cy+r*np.sin(a)*(1+0.08*age)+fall*age*age*0.5
        if not (3<=x<img.shape[1]-3 and 3<=y<img.shape[0]-3): continue
        if (age+ph)%3==0: sparkle(img,x,y,1,ramp)
        else: px(img,x,y,ramp[-2] if age<3 else ramp[-3])
def star5(img,cx,cy,r,rot,ramp):
    H,W=img.shape[:2]; bevel(img,poly_mask(H,W,star_pts(cx,cy,r,r*0.45,rot)),ramp)

# ---------- summon-circle: 12f loop @12, 128x128
S=128; c0=S/2; N=12; cells=[]
yy,xx=grid(S,S)
for t in range(N):
    img=blank(S,S); ph=t/N
    # hexagram, rotates 60 deg per loop (6-fold symmetric -> seamless)
    for k in range(2):
        rot=k*np.pi/3+ph*np.pi/3
        pts=[(c0+40*np.cos(rot+TAU*i/3-np.pi/2),c0+40*np.sin(rot+TAU*i/3-np.pi/2)) for i in range(3)]
        im=Image.new('L',(S,S),0); ImageDraw.Draw(im).polygon(pts,outline=255)
        m=np.asarray(im)>0; img[m,:3]=gd[1]; img[m,3]=255
    ring(img,c0,c0,56,1.6,[gd[0],gd[2],gd[3]])
    ring(img,c0,c0,47,0.8,[gd[1],gd[1]])
    for k in range(24):
        a=TAU*k/24+ph*TAU/24
        for r in (50,51,52): px(img,c0+r*np.cos(a),c0+r*np.sin(a),gd[3] if k%3==0 else gd[2])
    for k in range(12):
        a=TAU*k/12-ph*TAU/12
        x=c0+43*np.cos(a); y=c0+43*np.sin(a)
        for dx,dy in ((0,-1),(1,0),(0,1),(-1,0)): px(img,x+dx,y+dy,gd[2])
        px(img,x,y,gd[4] if (k+t)%4==0 else gd[3])
    pr=21+1.5*np.cos(TAU*ph); br=np.cos(TAU*ph)>0.3
    ring(img,c0,c0,pr,1.4,[rf[1],rf[2],rf[3] if br else rf[2]])
    # core: vertical rift eye
    hw=4+1*np.cos(TAU*ph)
    v=np.abs(yy-c0)/14; e=hw*np.clip(1-v**1.5,0,1)-np.abs(xx-c0)
    m=(e>=0)&(v<1); img[m,:3]=rf[1]; img[m,3]=255
    img[m&(e>hw*0.45),:3]=rf[2]; img[m&(e>hw*0.8),:3]=rf[3] if br else rf[2]
    for k in range(8):
        s=((t+k*3)%N)/N; a=TAU*k/8+0.3; r=12+k%3*2
        px(img,c0+r*np.cos(a),c0+12-s*30,gd[3] if s<0.5 else rf[3])
    cells.append(np.pad(img,((2,2),(2,2),(0,0))))
finish(base('summon-circle','Altar of Binding','light',['gold','rift'],12,True,dict(loop_start=0,pulse=0,end=11),
 ['summon anticipation phase ("THE RIFT OPENS", reveal.tsx)','summon tab idle, banner screens','any binding/contract moment'],
 'loop: low choir hum with a soft heartbeat pulse on frame 0',
 'Gold outer ring with 24 rotating rune ticks, 12 counter-rotating glyph dots, a rotating hexagram, a pulsing rift-red inner ring and a vertical rift eye in the centre (the altar.jpg portal). Every part rotates by its own symmetry angle per loop, so it is seamless. Replaces or sits over the CSS rift-spin/rift-pulse rings (256px vs the CSS 288px ring, scale 1.125x).','screen centre of the summon anticipation','center',chant='By oath and ember, open.'),
 cells,(c0+2,c0+2),OUT+'summon-circle',dict(layer='ui',game_hooks=['reveal.tsx phase "anticipation" (800 ms; loop it)','summon.tsx idle background']))

# ---------- reveal-sr: 10f @20, 96x96
S=96; c=S/2; cells=[]
for t in range(10):
    img=blank(S,S)
    if t==0: sparkle(img,c,c,2,nv)
    if t==1: sparkle(img,c,c,4,nv); inward(img,c,c,6,14,nv,0,0)
    if t==2: disc(img,c,c,7,nv[1:]); ring(img,c,c,11,1.2,nv[1:4])
    if t==3:
        for k in range(8): ray(img,c,c,TAU*k/8+np.pi/8,8,40 if k%2==0 else 30,2.4,nv[1:])
        ring(img,c,c,17,1.6,nv[1:4],under=True); disc(img,c,c,9,nv[2:]+[(255,255,255)])
    if t==4:
        for k in range(8): ray(img,c,c,TAU*k/8+np.pi/8+0.1,12,36 if k%2==0 else 26,1.8,nv[1:4])
        ring(img,c,c,25,1.5,nv[1:4]); disc(img,c,c,6,nv[2:])
    if t==5: ring(img,c,c,31,1.1,nv[1:3]); inward(img,c,c,8,28,nv,np.pi/8,2); sparkle(img,c,c,3,nv)
    if t>=6:
        r=33+(t-6)*3; inward(img,c,c,8,r,nv,np.pi/8+0.05*(t-6),[2,1,1,0][t-6])
        if t<8: px(img,c,c,nv[3])
    cells.append(img)
finish(base('reveal-sr','Nova Flare','light',['nova'],20,False,dict(anticipation=1,peak=3,hits=[3],end=9),
 ['SR tier card reveal (live game: Nova, teal #3ec6c2)','10-pull: plays once per SR card (RarityImpact, 320 ms per card)'],
 'bright two-note chime peaking on frame 3 (matches sfx.nova triad)',
 'Fast and compact (0.5 s) so a 10-pull is not slowed down: glint, 8 rays on frame 3, ring and 8 sparkles drifting out. Teal is the live game Nova colour.','centre of the card being revealed'),
 cells,(c,c),OUT+'reveal-sr',dict(layer='ui',game_hooks=['reveal.tsx phase "rarity" when card.rarity === "nova"']))

# ---------- reveal-ssr: 14f @20, 128x128
S=128; c=S/2; cells=[]
for t in range(14):
    img=blank(S,S)
    if t<=3:
        r=[52,38,24,12][t]; inward(img,c,c,12,r,gd,t*0.15,1 if t<3 else 2)
        if t>=2: disc(img,c,c,[0,0,5,8][t],gd[1:])
        if t==3: sparkle(img,c,c,6,gd)
    if t==4:
        for k in range(12): ray(img,c,c,TAU*k/12,10,60 if k%2==0 else 44,3,gd)
        disc(img,c,c,16,gd[2:]+[(255,255,255)]); ring(img,c,c,22,1.8,gd[1:4],under=True)
    if 5<=t<=9:
        q=t-5
        for k in range(12): ray(img,c,c,TAU*k/12+0.06*(q+1),14+q*3,(56 if k%2==0 else 40)-q*7,max(2.6-q*0.5,1),gd[:4] if q<2 else gd[:3])
        ring(img,c,c,26+q*7,max(2-q*0.3,0.8),gd[1:4]); 
        if q<3: ring(img,c,c,16+q*9,1,gd[2:4])
        star5(img,c,c,[16,18,17,14,10][q],0.12*q,gd)
    if t>=8: glitter(img,c,c,8,t,22,44,0.8,gd,3)
    cells.append(img)
finish(base('reveal-ssr','Eclipse Crown Burst','light',['gold'],20,False,dict(anticipation=0,peak=4,hits=[4],end=13),
 ['SSR tier reveal (live game: Eclipse, gold #e8c56b)','single pulls and the Eclipse card in a 10-pull'],
 'rising shimmer (0-3) into a big bell-like hit on frame 4, glitter tail (matches sfx.eclipse)',
 'Twelve motes converge (0-3), a 12-ray gold flash on frame 4, then double rings, a five-point star (the game\'s rarity star) and falling glitter. Gold matches the .frame-eclipse card glow.','centre of the card being revealed (or screen centre before the Reveal screen)'),
 cells,(c,c),OUT+'reveal-ssr',dict(layer='ui',game_hooks=['reveal.tsx phase "rarity" when card.rarity === "eclipse" (before the full-art Reveal)']))

# ---------- reveal-ur: 16f @18, 144x144
S=144; c=S/2; cells=[]; yy,xx=grid(S,S)
for t in range(16):
    img=blank(S,S)
    if t<=4:
        L=[14,34,50,54,54][t]; o=[0,0,0.3,0.7,1][t]; hw=1+o*12
        v=np.abs(yy-c)/L; e=hw*np.clip(1-v**1.6,0,1)-np.abs(xx-c-1.2*np.sin(yy*0.8))
        m=(e>=0)&(v<1); img[m,:3]=vd[0]; img[m,3]=255
        img[m&(e<hw*0.6),:3]=rf[2]; img[m&(e<hw*0.3),:3]=rf[3]
        rim=m&~erode(m); img[rim,:3]=gd[3]
        if t<=1: img[m,:3]=rf[4]
        if t>=3: inward(img,c,c,8,[0,0,0,44,30][t],rf,0,2)
    if t==5:
        for k in range(16): ray(img,c,c,TAU*k/16,10,68 if k%2==0 else 52,3.2,gd if k%2==0 else rf)
        disc(img,c,c,20,[rf[3],gd[3],gd[4],(255,255,255)]); ring(img,c,c,27,2,rf[1:4],under=True)
    if 6<=t<=10:
        q=t-5
        for k in range(16): ray(img,c,c,TAU*k/16-0.07*q,16+q*3,(64 if k%2==0 else 48)-q*7,max(3-q*0.5,1),(gd if k%2==0 else rf)[:4])
        ring(img,c,c,24+q*8,max(2.2-q*0.3,0.8),rf[1:5]); ring(img,c,c,16+q*6,1.2,gd[1:4])
        if q<=3: disc(img,c,c,12-q*2,[rf[2],gd[3],gd[4]])
        star5(img,c,c,[20,19,16,12,8][q-1],-0.1*q,[rf[1],rf[2],gd[2],gd[3],gd[4]])
    if t>=9:
        glitter(img,c,c,9,t,18,54,0.9,gd,5); glitter(img,c,c,9,t,14,46,1.2,rf,6)
        if t<=11:
            Lc=[30,16,6][t-9]; m=(np.abs(xx-c)<=0)&(np.abs(yy-c)<Lc); img[m,:3]=gd[3]; img[m,3]=255
    cells.append(img)
finish(base('reveal-ur','Crimson Rift Ascension','fire',['rift','gold','void'],18,False,dict(anticipation=0,peak=5,hits=[5],end=15),
 ['UR tier reveal (design docs / prototype UR red; uses the game rift red #e23d4a)','Eclipse-banner featured units (UR Homura, Seraphine, Vorr per signature/ROSTER.md)'],
 'tearing crack (0-4), huge boom on frame 5, crackling ember glitter tail',
 'A rift crack tears open (0-4) with a gold rim, explodes into 16 alternating red/gold rays on frame 5, then shockwave rings, a red-gold star, a crack that seals to a line (9-11) and red and gold glitter. Uses the same rift motif as the summon circle and stage-entry-rift.','centre of the card / screen'),
 cells,(c,c),OUT+'reveal-ur',dict(layer='ui',game_hooks=['top-tier reveal before the full-art Reveal screen (needs a UR tier in game data; today all top units are Eclipse)']))

# ---------- reveal-lr: 20f @16, 176x176
S=176; c=S/2; cells=[]; yy,xx=grid(S,S)
PRISM=[ic,pt,gd,nv,vd]
for t in range(20):
    img=blank(S,S)
    if t<=6:
        r=[5,11,17,22,25,26,26][t]
        if t>=1: ring(img,c,c,r+3+(t%2),1.4,pl[2:5])
        disc(img,c,c,r,[vd[0],vd[0]])
        for k in range(10):
            rr=[74,64,52,42,34,28,26][t]; a=TAU*k/10+0.12*t
            sparkle(img,c+rr*np.cos(a),c+rr*np.sin(a),2 if t>2 else 1,PRISM[k%5])
        if t>=4:
            a=-np.pi/4+0.5*(t-4); bx=c+(r+3)*np.cos(a); by=c+(r+3)*np.sin(a)
            disc(img,bx,by,[3,4,6][t-4],[pl[2],pl[4],(255,255,255)]); sparkle(img,bx,by,[7,10,13][t-4],pl)   # the eclipse "diamond ring" bead
    if t==7:
        for k in range(24): ray(img,c,c,TAU*k/24,14,84 if k%2==0 else 66,3.4,PRISM[k%5] if k%2 else pl)
        disc(img,c,c,34,[pl[2],pl[3],pl[4],(255,255,255)]); ring(img,c,c,42,2.4,pl[1:5],under=True)
    if t==8:
        disc(img,c,c,44,[pl[3],pl[4],(255,255,255)])
        for k in range(24): ray(img,c,c,TAU*k/24+0.05,30,86 if k%2==0 else 70,3,PRISM[k%5] if k%2 else pl[:5])
    if 9<=t<=13:
        q=t-8
        for k in range(24): ray(img,c,c,TAU*k/24+0.06*q,22+q*4,(82 if k%2==0 else 64)-q*8,max(3-q*0.45,1),(PRISM[k%5] if k%2 else pl)[:4])
        ring(img,c,c,30+q*10,max(2.6-q*0.35,0.8),pl[1:5]); ring(img,c,c,22+q*7,1.4,gd[1:4]); ring(img,c,c,40+q*9,1,vd[2:5])
        # crescent moon (Nyxara LR)
        R1=[22,24,24,22,20][q-1]
        m1=(xx-c)**2+(yy-c)**2<=R1*R1; m2=(xx-c-R1*0.45)**2+(yy-c+R1*0.25)**2<=(R1*0.85)**2
        cm=m1&~m2; img[cm,:3]=pl[3]; img[cm,3]=255; bevel(img,cm,[pl[1],pl[3],pl[4],(255,255,255)])
        sparkle(img,c+R1*0.9,c-R1*0.6,[8,7,6,5,4][q-1],pl)
    if t>=12:
        glitter(img,c,c,12,t,30,72,0.7,pl,11); glitter(img,c,c,12,t,12,60,1.0,gd,12); glitter(img,c,c,12,t,10,66,0.85,vd,13)
        if t<=17:
            R1=[18,16,14,11,8,5][t-12]
            m1=(xx-c)**2+(yy-c)**2<=R1*R1; m2=(xx-c-R1*0.45)**2+(yy-c+R1*0.25)**2<=(R1*0.85)**2
            cm=m1&~m2; bevel(img,cm,[pl[1],pl[2],pl[3],pl[4]])
        if t in (14,16,18): sparkle(img,c+[30,-34,10][(t-14)//2],c+[-28,10,34][(t-14)//2],5,pl)
    cells.append(img)
finish(base('reveal-lr','Moonhunt Eclipse Apotheosis','void',['pearl','void','gold','ice','petal','nova'],16,False,dict(anticipation=0,peak=7,hits=[7,8],end=19),
 ['LR tier reveal (design docs / prototype LR pearl #f3ecff)','the rarest units only (LR Nyxara Mikazuki today)'],
 'silence and a deep heartbeat as the eclipse forms (0-6), a rising shimmer on the diamond-ring bead, a colossal choir-and-bell hit on 7 with a second swell on 8, long sparkling star-shower tail',
 'The showpiece. A black eclipse forms with a pearl corona and prism motes spiralling in (0-6), the eclipse "diamond ring" bead swells (4-6), then a 24-ray prism flash on 7 and a full white-pearl bloom on 8, triple rings (pearl, gold, violet) and a glowing crescent moon (Nyxara) with a star glint (9-13), and a three-colour star shower while the crescent shrinks away (12-19). 1.25 s; hold the Reveal screen until it ends.','screen centre (draw over a darkened screen)','center',chant='Bow, for the moon has chosen you.'),
 cells,(c,c),OUT+'reveal-lr',dict(layer='ui',game_hooks=['top-tier reveal before the full-art Reveal screen (needs an LR tier in game data; Nyxara is the LR in the design docs)']))

# ---------- card-flip-shine: 10f @20, 60x88
W,H=60,88; cells=[]; yy,xx=grid(H,W)
card=np.zeros((H,W),bool); card[3:H-3,3:W-3]=True
for (x,y) in ((3,3),(W-4,3),(3,H-4),(W-4,H-4)): card[y,x]=False
border=card&~erode(card)
for t in range(10):
    img=blank(H,W)
    u=xx+yy*0.55; pos=-10+t*14
    if 1<=t<=7:
        d=np.abs(u-pos)
        band=card&(d<5); img[band,:3]=gd[3]; img[band,3]=255
        img[card&(d<2.5),:3]=gd[4]; img[card&(d<1),:3]=(255,255,255)
        bl=border&(np.abs(u-pos)<14); img[bl,:3]=gd[3]; img[bl,3]=255
    if t==0: sparkle(img,6,6,3,gd)
    if t in (6,7,8): sparkle(img,W-7,H-7,[3,4,2][t-6],gd)
    if t in (3,4): sparkle(img,W-8,8,2,gd)
    if t==9: img[border&(((xx+yy)%4)==0),:3]=gd[2]; img[border&(((xx+yy)%4)==0),3]=255
    cells.append(img)
finish(base('card-flip-shine','Fortune Gleam','light',['gold'],20,False,dict(anticipation=0,peak=4,hits=[4],end=9),
 ['card flip / card reveal in the summon grid (2:3 cards)','new-card shine, shop item highlight; scale to the card size in code (pixel look is fine at 1.5-2x)'],
 'quick glassy swish across frames 1-7 with a tiny ting on the corner sparkle (frame 7)',
 'A diagonal white-gold band sweeps the card (1-7) while the border lights up around it, with corner sparkles on 0, 3-4 and 6-8 and a dotted border twinkle on 9. Gold works for every tier; tint it with a CSS filter or per-rarity colour if wanted.','over the card, centred (cell is a 2:3 card with a 3 px margin)'),
 cells,(W//2,H//2),OUT+'card-flip-shine',dict(layer='ui',game_hooks=['reveal.tsx card flip when a card is shown (index < opened)']))
print('gacha done')
