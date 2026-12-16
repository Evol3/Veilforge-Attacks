
import sys; sys.path.insert(0,'/workspace/fx-work/batch3')
from b3lib import *
from PIL import Image
OUT=REPO+'/particles/'
def emitter_gif(cells,fps,path,W=80,H=60,n=14,mode='fall',seed=1,frames=40):
    rng=np.random.default_rng(seed); ch,cw=cells[0].shape[:2]
    P=[(rng.uniform(0,W),rng.uniform(0,H),int(rng.integers(0,len(cells))),rng.uniform(0,TAU)) for _ in range(n)]
    ims=[]
    for t in range(frames):
        f=Image.new('RGBA',(W,H),(20,18,28,255))
        for x0,y0,p0,ph in P:
            v={'fall':0.5,'rise':-0.5,'float':-0.15}[mode]
            y=(y0+v*t*H/20)%(H+ch)-ch/2 if mode!='float' else (y0+3*math.sin(TAU*t/frames+ph))
            x=(x0+2*math.sin(TAU*t/frames*2+ph))%W
            f.alpha_composite(Image.fromarray(cells[(t+p0)%len(cells)],'RGBA'),(int(x-cw/2),int(y-ch/2)))
        ims.append(f.resize((W*3,H*3),Image.NEAREST).convert('RGB').convert('P',palette=Image.ADAPTIVE,colors=255))
    ims[0].save(path,save_all=True,append_images=ims[1:],duration=int(1000/fps),loop=0,disposal=1)

def base(id_,name,el,pals,fps,loop,anchor,attach,sync,fits,sfx,notes,src='Procedural (fx-work/batch3/particles.py), periodic so loops wrap exactly'):
    return dict(id=id_,category='particles',skill_name=name,chant=None,element=el,pals=pals,fps=fps,loop=loop,loop_start=0,anchor=anchor,attach=attach,sync=sync,fits=fits,sfx_hint=sfx,notes=notes,source=src)

# 1 ember-mote: 6-frame flicker, 10x10
fr=R['fire']; cells=[]
shapes=[1,2,3,2,1,0]
for t in range(6):
    c=blank(10,10); s=shapes[t]
    if s==0: px(c,5,5,fr[3]); px(c,5,4,fr[4])
    elif s==1: px(c,5,5,fr[4]); px(c,5,4,fr[5]); px(c,4,5,fr[2]); px(c,6,5,fr[2]); px(c,5,6,fr[2])
    elif s==2:
        for dx,dy in ((0,0),(1,0),(0,1),(1,1)): px(c,4+dx,4+dy,fr[4])
        px(c,4,4,fr[5]); 
        for x,y in ((3,4),(3,5),(6,4),(6,5),(4,3),(5,3),(4,6),(5,6)): px(c,x,y,fr[2])
        px(c,5,2,fr[3])
    else:
        sparkle(c,5,5,3,fr[1:]); px(c,5,1,fr[2])
    cells.append(c)
m=finish(base('ember-mote','Ember Mote','fire',['fire'],10,True,'center','particle centre (spawned by an emitter)',dict(loop_start=0,pulse=3,end=5),
 ['biomes: volcanic, burning ruins, forge, ash fields, braziers/altars','fire elementals, Homura heat stacks','e.g. the summon altar and current placeholder stage Dragonheat'],
 'none per particle (ambient crackle comes from the stage loop)','6-frame flicker; frame 5 is a deliberate 1-2 px dim ember so it can die out on that frame.'),
 cells,(5,5),OUT+'ember-mote',dict(layer='front',emitter=dict(shape='box or line along the bottom of the area',rate_per_s=6,lifetime_ms=[1200,2400],velocity_px_s=dict(x=[-8,8],y=[-40,-20]),gravity_px_s2=-4,sway=dict(amplitude_px=4,period_ms=1600),start_frame='random',die='fade by skipping to frame 5 then remove',scale=[1,1]),game_hooks=['summon anticipation over altar.jpg','fire biome stage overlay','Homura heat stacks (more embers per stack)']))
emitter_gif(cells,10,OUT+'ember-mote/emitter-preview.gif',mode='rise')

# 2 snowflake: 8-frame rotate/twinkle, 12x12
ic=R['ice']; cells=[]
for t in range(8):
    c=blank(12,12); cx=cy=6
    rot=(t%4)/4*(np.pi/2)
    for k in range(4):
        a=rot+k*np.pi/2
        for r in (1,2,3):
            px(c,cx+r*np.cos(a),cy+r*np.sin(a),ic[4-r] if r>1 else ic[3])
        a2=a+np.pi/4
        px(c,cx+2*np.cos(a2),cy+2*np.sin(a2),ic[1])
    px(c,cx,cy,ic[4])
    if t in (2,6): px(c,cx,cy,(255,255,255))
    cells.append(c)
finish(base('snowflake','Frost Flake','ice',['ice'],8,True,'center','particle centre',dict(loop_start=0,pulse=2,end=7),
 ['biomes: snowfield, frozen road, mountain pass, winter town, ice cave','ice skills (ambient after a freeze)','e.g. current placeholder stage Frost Mile'],'none per particle',
 'Turns a quarter-turn per 4 frames, twinkles white on frames 2 and 6. Spawn with random start frames so flakes do not twinkle in sync.'),
 cells,(6,6),OUT+'snowflake',dict(layer='front',emitter=dict(shape='line across the top of the area',rate_per_s=10,lifetime_ms=[3000,5000],velocity_px_s=dict(x=[-6,6],y=[24,48]),gravity_px_s2=0,sway=dict(amplitude_px=6,period_ms=2400),start_frame='random',scale=[1,1],note='for depth, spawn 30% at half speed; stage/snowfall-frost is a ready-made tile'),game_hooks=['snow biome overlay','after an ice/frozen status ends']))
emitter_gif(cells,8,OUT+'snowflake/emitter-preview.gif',mode='fall')

# 3 rift-mote: 8 frames, void diamond + orbiting pixel 12x12
vd=R['void']; cells=[]
for t in range(8):
    c=blank(12,12); cx=cy=6; pul=[0,1,2,2,1,0,0,0][t]
    r=2+ (1 if pul==2 else 0)
    for d in range(r+1):
        for dx,dy in ((d,r-d),(-d,r-d),(d,d-r),(-d,d-r)): px(c,cx+dx,cy+dy,vd[2])
    px(c,cx,cy,vd[4+min(pul,1)]); 
    for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)): px(c,cx+dx,cy+dy,vd[3])
    a=TAU*t/8; px(c,cx+4.4*np.cos(a),cy+4.4*np.sin(a)*0.6,vd[4])
    cells.append(c)
finish(base('rift-mote','Rift Mote','void',['void'],10,True,'center','particle centre',dict(loop_start=0,pulse=2,end=7),
 ['biomes: void rift, ruined/cursed places, moonlit night, dimensional tear','void skills, summon rift','e.g. title screen moon (entrance.jpg)'],'none per particle',
 'Diamond swells on frames 2-3; a pixel orbits once per loop. Reads best on dark backgrounds (its outer ring is the mid violet, not the darkest step).'),
 cells,(6,6),OUT+'rift-mote',dict(layer='front',emitter=dict(shape='ellipse around the area or the caster',rate_per_s=4,lifetime_ms=[1500,3000],velocity_px_s=dict(x=[-6,6],y=[-18,-6]),gravity_px_s2=0,sway=dict(amplitude_px=3,period_ms=2000),start_frame='random',scale=[1,1]),game_hooks=['void biome overlay','void caster idle','summon rift']))
emitter_gif(cells,10,OUT+'rift-mote/emitter-preview.gif',mode='float')

# 4 ink-petal: 8-frame tumble 14x14
pt=R['petal']; vd=R['void']; cells=[]
for t in range(8):
    c=blank(14,14); cx=cy=7
    a=np.pi*t/8; w=abs(np.cos(TAU*t/8))*2.2+0.8; L=4.5
    yy,xx=grid(14,14)
    u=(xx-cx)*np.cos(a)+(yy-cy)*np.sin(a); v=-(xx-cx)*np.sin(a)+(yy-cy)*np.cos(a)
    m=(u/L)**2+(v/w)**2<=1
    face=np.cos(TAU*t/8)>=0
    ramp=[pt[0],pt[1],pt[2],pt[3]] if face else [pt[0],pt[0],pt[1],pt[2]]
    bevel(c,m,ramp)
    tip=(u>L*0.45)&m; c[tip,:3]=vd[2]; c[tip,3]=255
    cells.append(c)
finish(base('ink-petal','Ink-Tipped Petal','nature',['petal','void'],10,True,'center','particle centre',dict(loop_start=0,pulse=0,end=7),
 ['biomes: blossom garden, shrine, library/cathedral, spring field','bloom element skills, Seraphine (ink) and Kohaku (petals)','e.g. current placeholder stage Ink Cathedral'],'none per particle (soft paper flutter if anything)',
 'Half-turn per loop with a width squash that flips to the darker back face on frames 3-5. The violet ink tip keeps it from reading as a generic sakura petal.'),
 cells,(7,7),OUT+'ink-petal',dict(layer='front',emitter=dict(shape='line across the top, offset to the windward side',rate_per_s=3,lifetime_ms=[3000,5000],velocity_px_s=dict(x=[10,24],y=[14,30]),gravity_px_s2=0,sway=dict(amplitude_px=10,period_ms=2600),start_frame='random',scale=[1,1]),game_hooks=['bloom biome overlay','Seraphine / Kohaku skill afterglow','heal/mend lingering petals']))
emitter_gif(cells,10,OUT+'ink-petal/emitter-preview.gif',mode='fall')

# 5 shard-pickup: one-shot 10 frames, 32x40
rf=R['rift']; gd=R['gold']; cells=[]
H,W=40,32; cx=16
ys=[24,20,17,15,14,14,14,14,14,14]
for t in range(10):
    c=blank(H,W); y=ys[t]
    if t<=6:
        sc=[0.4,0.7,1.0,1.0,1.0,1.0,0.8][t]
        wid=[1.0,1.0,0.35,0.9,1.0,0.45,1.0][t]*5*sc
        h=8*sc
        pts=[(cx,y-h),(cx+wid,y-h*0.25),(cx,y+h),(cx-wid,y-h*0.25)]
        m=poly_mask(H,W,pts)
        bevel(c,m,[rf[1],rf[2],rf[3],rf[4]])
        if t in (3,4): sparkle(c,cx+2,y-4,3 if t==3 else 2,gd)
        if t==2: px(c,cx,y-2,rf[5])
    if t==6:
        for k in range(8):
            a=TAU*k/8; px(c,cx+11*np.cos(a),y+11*np.sin(a),gd[3])
    if t>=7:
        rr=[12,14,15][t-7]
        for k in range(8):
            a=TAU*k/8+0.2; s=[2,1,0][t-7]
            if s: sparkle(c,cx+rr*np.cos(a),y+rr*np.sin(a)*0.9,s,gd)
            else: px(c,cx+rr*np.cos(a),y+rr*np.sin(a)*0.9,gd[2])
        if t==7: sparkle(c,cx,y,3,gd)
    if t<=1:
        for k in (-1,1): px(c,cx+5*k,y+6,gd[2])
    cells.append(c)
finish(base('shard-pickup','Rift Shard Get','neutral',['rift','gold'],20,False,'center','where the reward drops (enemy position or reward slot); move toward the shard counter in code if desired',dict(anticipation=0,peak=4,hits=[4],end=9),
 ['currency rewards: rift shards (summon currency), victory/first-clear rewards, shop purchases','recolour the crystal to gold for pact medals'],
 'bright crystalline ping on frame 4 (glint), soft chime sparkle tail',
 'Shard pops up (0-2), spins with a width squash (2-5), glints on 3-4, flashes a ring on 6 and bursts into 8 sparkles (7-9). Crystal is rift red with gold glints to match the summon/altar look.'),
 [np.pad(c,((6,6),(6,6),(0,0))) for c in cells],(cx+6,20),OUT+'shard-pickup',dict(layer='ui',game_hooks=['battle victory reward (store.ts grantVictory shards)','shop bundle purchase','daily shard claim']))
print('particles done')
