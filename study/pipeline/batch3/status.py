
import sys; sys.path.insert(0,'/workspace/fx-work/batch3')
from b3lib import *
exec(open('/workspace/fx-work/batch3/gacha_helpers.py').read())
OUT=REPO+'/status/'
gd=R['gold']; rf=R['rift']; fr=R['fire']; cr=R['crimson']; st=R['steel']; wt=R['water']; ic=R['ice']; nt=R['nature']; lt=R['light']
def base(id_,name,el,pals,fps,loop,sync,fits,sfx,notes,attach,anchor,src='Procedural (fx-work/batch3/status.py)'):
    return dict(id=id_,category='status',skill_name=name,chant=None,element=el,pals=pals,fps=fps,loop=loop,loop_start=0,anchor=anchor,attach=attach,sync=sync,fits=fits,sfx_hint=sfx,notes=notes,source=src)
def chevron(img,x,y,w,h,th,ramp):
    H,W=img.shape[:2]
    pts=[(x-w,y+h),(x,y),(x+w,y+h),(x+w,y+h+th),(x,y+th),(x-w,y+h+th)]
    bevel(img,poly_mask(H,W,pts),ramp)

# 1 atk-up: 8f loop @10, 48x64, ground
W,H,N=48,64,8; cells=[]; g=H-4
for t in range(N):
    img=blank(H,W)
    for col,xc in ((0,8),(1,W-9)):
        for k in range(2):
            s=((t+k*4+col*2)%N)/N
            y=g-10-s*44
            if s<0.85: chevron(img,xc,y,5,4,3 if s<0.6 else 2,[cr[1],cr[2],cr[3],cr[4]] if s<0.6 else [cr[1],cr[2],cr[3]])
    for k in range(6):
        s=((t+k*3)%N)/N; x=10+k*5.6; y=g-4-s*50
        px(img,x,y,fr[4] if s<0.5 else fr[2])
    # ground glint ring segments
    yy,xx=grid(H,W); f=ring_field(yy,xx,W/2,g,19,1.3,0.22)
    m=(f>0.3)&(((xx+t*2)%8)<4); img[m,:3]=cr[2]; img[m,3]=255
    cells.append(img)
finish(base('atk-up','Valor Surge','fire',['crimson','fire'],10,True,dict(loop_start=0,pulse=0,end=7),
 ['any attack-up buff (engine Combatant.atkBuff > 0; x1.3 attack)','Homura Ember Throne, war cries, pact attack bonuses'],
 'one-shot on apply: rising brass swell; loop: none or a very faint warm pulse',
 'Two columns of crimson chevrons rise at the body sides (never over the face) with ember specks and a dashed ground ring that crawls around. 4 chevrons on staggered phases so frame 7 -> 0 wraps.','unit feet (bottom-centre)','ground'),
 [np.pad(x_,((4,4),(4,4),(0,0))) for x_ in cells],(W//2+4,g+4),OUT+'atk-up',dict(layer='front',game_hooks=['while atkBuff > 0 (engine.ts); remove when it reaches 0']))

# 2 guard-break: 8f loop @8, 28x30 icon over head
W,H,N=28,30,8; cells=[]
shield=[(14,3),(24,6),(23,16),(14,26),(5,16),(4,6)]
for t in range(N):
    img=blank(H,W); dy=[0,0,1,1,1,0,0,0][t]
    pts=[(x,y+dy) for x,y in shield]
    m=poly_mask(H,W,pts); bevel(img,m,[st[0],st[1],st[2],st[1]])
    # crack zigzag
    crack=[(14,4),(12,10),(16,14),(13,19),(15,25)]
    hot=t in (2,3,4)
    for (x0,y0),(x1,y1) in zip(crack,crack[1:]):
        for i in range(9):
            u=i/8; px(img,x0+(x1-x0)*u,y0+(y1-y0)*u+dy,cr[3] if hot else cr[2])
    # right half slipping down = broken
    px(img,20,18+dy,st[3])
    # chips fall
    for k,(cx,p0) in enumerate(((18,0),(9,4))):
        s=((t+p0)%N)/N; px(img,cx,20+s*8,st[2] if s<0.6 else st[1])
    # down arrow tag
    for i in range(3): px(img,24,9+i+dy,cr[3])
    px(img,23,11+dy,cr[3]); px(img,25,11+dy,cr[3]); px(img,24,12+dy,cr[4])
    cells.append(img)
finish(base('guard-break','Sundered Guard','neutral',['steel','crimson'],8,True,dict(loop_start=0,pulse=2,end=7),
 ['defence-down debuff (engine Combatant.defDown > 0; def x0.75)','armour break, Seraphine Margin Note "unravels a guard"'],
 'one-shot on apply: metallic crack + clank; loop: none',
 'Small status icon: a steel shield with a crimson crack that glows on frames 2-4 while the icon dips 1 px, two chips falling, and a tiny red down-arrow. Read at 1x above the HP bar.','above the unit head / beside the HP bar','center'),
 cells,(W//2,H//2),OUT+'guard-break',dict(layer='ui',game_hooks=['while defDown > 0 (engine.ts)']))

# 3 riptide-mark: 8f loop @10, 48x48
S,N=48,8; c=S/2; cells=[]; yy,xx=grid(S,S)
for t in range(N):
    img=blank(S,S); ph=t/N
    ring(img,c,c,17,1.2,[wt[1],wt[2],wt[3]])
    for k in range(4):
        a=TAU*k/4+ph*TAU/4
        for r in range(12,23): 
            if not 15<=r<=19: px(img,c+r*np.cos(a),c+r*np.sin(a),wt[3] if r in (12,22) else wt[2])
    d=[6,7,8,7,6,5,5,5][t]
    m=np.abs(xx-c)+np.abs(yy-c)<=d; m2=np.abs(xx-c)+np.abs(yy-c)<=d-2
    img[m&~m2,:3]=wt[3] if t in (1,2,3) else wt[2]; img[m&~m2,3]=255
    px(img,c,c,wt[4])
    for k in range(3):
        a=TAU*(ph+k/3); x=c+21*np.cos(a); y=c+21*np.sin(a)
        px(img,x,y,wt[4]); px(img,x,y+1,wt[2])
    cells.append(img)
finish(base('riptide-mark','Riptide Mark','water',['water'],10,True,dict(loop_start=0,pulse=2,end=7),
 ['target mark / "marked for death" debuff (engine Combatant.marked; next hit x1.3, ult consumes it)','Mizuki Riptide passive; any hunter-mark or focus-fire mechanic'],
 'one-shot on apply: watery ping + click-lock; loop: none',
 'Tide reticle: ring with four ticks rotating 90 degrees per loop, a pulsing diamond and three droplets orbiting. Clear centre so the target stays visible.','target centre (body middle)','center'),
 cells,(int(c),int(c)),OUT+'riptide-mark',dict(layer='front',game_hooks=['while target.marked (engine.ts); play impacts/hit-spark when it is consumed']))

# 4 burn: 8f loop @12, 56x48 ground
W,H,N=56,48,8; cells=[]; g=H-4; rng=np.random.default_rng(4)
T=[(rng.uniform(6,W-6),int(rng.integers(0,N)),rng.uniform(0.7,1.2)) for _ in range(11)]
yy,xx=grid(H,W)
for t in range(N):
    img=blank(H,W); F=np.zeros((H,W))
    for x0,p0,sc in T:
        s=((t+p0)%N)/N
        side=abs(x0-W/2)/(W/2); base_y=g-2-6*(1-side)
        ty=base_y-s*22*sc; h=7*(1-s)+3; wd=3.4*(1-0.5*s)+1
        above=np.clip((ty-yy)/h,0,1); dx=(xx-x0-np.sin(s*3)*1.5)/(wd*(1-0.85*above)+0.3); dy=(yy-ty)/h
        F=np.maximum(F,(1-(dx**2+dy**2))*(1.1-0.6*s))
    bed=disc_field(yy,xx,W/2,g,24,0.2); F=np.maximum(F,bed*0.7)
    paint(img,F,fr[:5],thr=[0.08,0.25,0.45,0.68,0.9])
    for k in range(4):
        s=((t+k*2)%N)/N; px(img,12+k*10,g-12-s*24,fr[4] if s<0.5 else fr[3])
    cells.append(img)
finish(base('burn','Cinder Brand','fire',['fire'],12,True,dict(loop_start=0,pulse=0,end=7),
 ['generic burn / damage-over-time (flame element)','reusable for Homura heat stacks (1-3: scale or add copies)','any fire-hazard tile'],
 'loop: soft crackle; tick: short sizzle on each damage tick (game timing)',
 'Eleven small flame tongues lick up from an ember bed at the feet, staggered so the loop wraps; embers rise. Kept below knee height so the character stays readable.','unit feet (bottom-centre)','ground'),
 [np.pad(x_,((4,4),(4,4),(0,0))) for x_ in cells],(W//2+4,g+4),OUT+'burn',dict(layer='front',game_hooks=['no burn state in the engine yet (story-only); ready for a future DoT, or Homura heat > 0']))

# 5 frozen: 8f loop @8, 64x72 ground
W,H,N=64,72,8; cells=[]; g=H-4; yy,xx=grid(H,W)
cryst=[(10,g,8,26,-0.35),(18,g,7,34,-0.15),(27,g,6,22,0.05),(38,g,7,30,0.12),(47,g,8,36,0.25),(55,g,6,20,0.4),(32,g,5,14,0.0)]
for t in range(N):
    img=blank(H,W)
    f=ring_field(yy,xx,W/2,g,26,1.6,0.25); paint(img,f,[ic[1],ic[2],ic[3]],thr=[0.1,0.45,0.8])
    for x0,y0,w,h,lean in cryst:
        tipx=x0+lean*h; pts=[(x0-w/2,y0),(x0-w/2+1,y0-h*0.65),(tipx,y0-h),(x0+w/2-1,y0-h*0.6),(x0+w/2,y0)]
        m=poly_mask(H,W,pts); bevel(img,m,[ic[0],ic[1],ic[2],ic[3]])
        # facet highlight line
        for i in range(int(h*0.7)):
            u=i/(h*0.7); px(img,x0-1+(tipx-x0)*u*0.9,y0-2-i,ic[3])
    # sweeping glint across crystals
    gx=4+t*8
    for x0,y0,w,h,lean in cryst:
        if abs(x0-gx)<5:
            sparkle(img,x0+lean*h*0.6,y0-h*0.6,2 if abs(x0-gx)<3 else 1,ic)
    for k in range(3):
        s=((t+k*3)%N)/N; px(img,14+k*18,10+s*30,ic[4] if s<0.4 else ic[3])
    cells.append(img)
finish(base('frozen','Glacial Shackle','ice',['ice'],8,True,dict(loop_start=0,pulse=4,end=7),
 ['generic freeze / root / skip-turn status (ice/tide element)','frozen-ground hazard'],
 'one-shot on apply: crackling ice-lock; loop: faint glassy tinkle on the glint',
 'Ice crystals encase the feet and shins (static so the encasement reads as solid), a frost ring on the ground, a glint sweeping left to right once per loop and a few frost motes falling. Tint the character sprite pale blue in code while frozen.','unit feet (bottom-centre)','ground'),
 [np.pad(x_,((4,4),(4,4),(0,0))) for x_ in cells],(W//2+4,g+4),OUT+'frozen',dict(layer='front',game_hooks=['no freeze state in the engine yet; ready for a future skip-turn/root status']))

# 6 heal-sparkle: 12f one-shot @14, 64x96 ground
W,H=64,96; cells=[]; g=H-6; yy,xx=grid(H,W)
def plus(img,x,y,s,ramp):
    for i in range(-s,s+1):
        px(img,x+i,y,ramp[2]); px(img,x,y+i,ramp[2])
    for i in range(-s+1,s):
        px(img,x+i,y,ramp[3]); px(img,x,y+i,ramp[3])
    px(img,x,y,ramp[4])
P=[(14,0,2),(48,1,2),(30,2,3),(22,4,2),(42,5,2),(34,6,1)]
for t in range(12):
    img=blank(H,W)
    if t<=5:
        f=ring_field(yy,xx,W/2,g,[8,15,21,25,27,28][t],[2,2,1.6,1.3,1,0.8][t],0.25)
        paint(img,f,[nt[1],nt[2],nt[3]],thr=[0.1,0.45,0.8])
    if 1<=t<=4:
        for k in range(10):
            x=8+k*5.2; h=[10,26,40,30][t-1]*(0.6+0.4*((k*7)%3)/2)
            for i in range(int(h)):
                if (i+k+t)%3: px(img,x,g-2-i,nt[3] if i<h*0.5 else nt[2])
    for x,p0,s in P:
        age=t-p0
        if 0<=age<7:
            y=g-14-age*9
            if age<5: plus(img,x,y,s,nt)
            else: px(img,x,y,nt[3])
    for k in range(8):
        age=t-2-(k%4)
        if 0<=age<6:
            x=10+k*6; y=g-24-age*7-(k*5)%12
            if age%2==0: sparkle(img,x,y,1,lt)
            else: px(img,x,y,lt[4])
    cells.append(img)
finish(base('heal-sparkle','Verdant Mend','nature',['nature','light'],14,False,dict(anticipation=0,peak=3,hits=[3],end=11),
 ['any heal (engine hit.heal, mendLow, mendAll: Seraphine, Garan Planet Bead, Kohaku Ribbon Theft, Homura ult)','regen ticks, potions, rest'],
 'soft rising harp/chime glissando, brightest on frame 3',
 'A green ring blooms at the feet (0-5), a dashed column of light rises (1-4), green plus-signs float up on staggered starts and gold sparkles twinkle. Show the heal number from frame 3.','healed unit feet (bottom-centre)','ground'),
 [np.pad(x_,((4,4),(4,4),(0,0))) for x_ in cells],(W//2+4,g+4),OUT+'heal-sparkle',dict(layer='front',game_hooks=['hit.heal > 0, mendLow, mendAll (engine.ts hit())']))

# 7 level-up: 14f one-shot @16, 80x128 ground
W,H=80,128; cells=[]; g=H-6; yy,xx=grid(H,W)
for t in range(14):
    img=blank(H,W)
    if t<=6:
        f=ring_field(yy,xx,W/2,g,[6,14,22,28,32,34,35][t],[2,2.2,2,1.6,1.2,1,0.8][t],0.25)
        paint(img,f,[gd[1],gd[2],gd[3],gd[4]],thr=[0.08,0.35,0.6,0.85])
    if 1<=t<=8:
        top=g-[16,48,90,110,112,108,100,90][t-1]
        for k in range(9):
            x=W/2-24+k*6
            for y in range(int(top)+(k%3)*6,g-2):
                if (y+k*2+t*3)%5!=0: px(img,x,y,gd[3] if abs(k-4)<2 else gd[2])
            if t>=3: px(img,x,top+(k%3)*6,gd[4])
    if 3<=t<=10:
        q=t-3
        for k in range(3):
            y=g-30-q*12-k*9
            if y>6: chevron(img,W/2,y,12-k*2,8,3,[gd[1],gd[2],gd[3],gd[4]])
    if t==4: sparkle(img,W/2,g-104,8,gd)
    if t>=5:
        rr=np.random.default_rng(9)
        for k in range(14):
            a=rr.uniform(0,TAU); r=rr.uniform(14,36); age=t-5
            x=W/2+r*np.cos(a); y=g-70+r*np.sin(a)*1.3+age*3
            if 3<=x<W-3 and 3<=y<H-3:
                if (age+k)%3==0: sparkle(img,x,y,1,gd)
                elif age<8: px(img,x,y,gd[3] if age<5 else gd[2])
    cells.append(img)
finish(base('level-up','Ascension Pillar','light',['gold'],16,False,dict(anticipation=0,peak=4,hits=[4],end=13),
 ['level up after battle EXP (store.ts addExp), account level up','any "power grows" moment'],
 'rising arpeggio (like sfx.win) with a bright sparkle ping on frame 4',
 'Gold ring at the feet, a dashed pillar of light shoots up (1-8), stacked chevrons climb (3-10) and a big sparkle hits the top on frame 4, then gold glitter drifts down. Put the "LEVEL UP" text in the UI on frame 4 (no text baked in).','unit feet (bottom-centre) or the portrait in the roster','ground'),
 [np.pad(x_,((4,4),(4,4),(0,0))) for x_ in cells],(W//2+4,g+4),OUT+'level-up',dict(layer='front',game_hooks=['owned unit level increases after grantVictory (store.ts)']))

# 8 star-up: 12f one-shot @16, 80x80
S=80; c=S/2; cells=[]
for t in range(12):
    img=blank(S,S)
    if t<=2:
        sparkle(img,c,c,[2,4,6][t],gd); inward(img,c,c,5,[30,22,14][t],gd,t*0.3,1)
    if 3<=t<=9:
        q=t-3
        r=[10,22,20,18,18,17,15][q]; rot=[0.9,0.3,0.0,0,0,0,0][q]
        if q==1:
            for k in range(10): ray(img,c,c,TAU*k/10-np.pi/2,10,36 if k%2==0 else 28,2.4,gd)
        star5(img,c,c,r,rot,[gd[0],gd[1],gd[2],gd[3],gd[4]] if q!=1 else [gd[2],gd[3],gd[4],(255,255,255)])
        if q>=2: ring(img,c,c,[22,28,33,36,0,0,0][q-1] if q<5 else 0,1.2,gd[1:4],under=True) if q<5 else None
        if q in (3,5): sparkle(img,c+12,c-14,3,gd)
    if t>=7:
        for k in range(5):
            a=TAU*k/5-np.pi/2; r=18+(t-7)*5
            x=c+r*np.cos(a); y=c+r*np.sin(a)
            if t<11: star5(img,x,y,3 if t<9 else 2,0,[gd[1],gd[3],gd[4]])
            else: px(img,x,y,gd[2])
    cells.append(img)
finish(base('star-up','Pact Star Awakening','light',['gold'],16,False,dict(anticipation=0,peak=4,hits=[4],end=11),
 ['dupe adds a star (stars 1-5, +8% stats each, Veilforge\'s limit break)','max-star celebration, awakening/ascension screens'],
 'glassy rising shimmer into a bright star-ping on frame 4, five small twinkles as the mini-stars fly out (8-10)',
 'A glint gathers (0-2), a five-point star spins in (3) and flashes with ten rays on frame 4, settles with a ring, then five mini-stars fly out in a pentagon. Matches the gold Stars icons in bits.tsx.','the star row on the card / portrait, or screen centre','center'),
 cells,(int(c),int(c)),OUT+'star-up',dict(layer='ui',game_hooks=['reveal summary or roster when a pull adds a star (PullCard.starsAfter increases)']))
print('status done')
