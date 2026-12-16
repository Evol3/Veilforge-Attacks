
import sys; sys.path.insert(0,'/workspace/fx-work/batch3')
from b3lib import *
OUT=REPO+'/stage/'
W,H=160,96
def tile_loop(N,parts,draw,extra_draw=None):
    cells=[]
    for t in range(N):
        c=blank(H,W)
        for p in parts: draw(c,t,p)
        if extra_draw: extra_draw(c,t)
        cells.append(c)
    return cells
def wrap(img,x,y,col):
    px(img,x%W,y%H,col)
def base(id_,name,el,pals,fps,loop,sync,fits,sfx,notes,attach,anchor='center',src='Procedural (fx-work/batch3/stage.py); every particle moves a whole number of tile heights per loop and sways on an integer period, so the loop and the tile both wrap exactly'):
    return dict(id=id_,category='stage',skill_name=name,chant=None,element=el,pals=pals,fps=fps,loop=loop,loop_start=0,anchor=anchor,attach=attach,sync=sync,fits=fits,sfx_hint=sfx,notes=notes,source=src)
TILE=dict(tile=dict(x=True,y=True,note='tile across the whole battle area; seamless on both axes'),edge_ok='tileable fullscreen overlay: pixels cross the cell edges on purpose and wrap to the opposite edge')
def preview_bg(cells,fps,name,bgimg=None):
    bg=bgimg or battle_bg(240,144)
    overlay_gif(cells,bg,fps,OUT+name+'/preview-stage.gif',k=2)
rng=np.random.default_rng(31)

# 1 ash-fall: grey ash flakes falling, rare embers rising. 32f @10
N=32; ash=R['ash']; fire=R['fire']
P=[dict(x=rng.uniform(0,W),y=rng.uniform(0,H),k=int(rng.choice([1,1,2])),A=rng.uniform(2,6),m=int(rng.choice([1,2])),ph=rng.uniform(0,TAU),s=int(rng.choice([0,1,1,2])),c=int(rng.integers(2,4))) for _ in range(56)]
E=[dict(x=rng.uniform(0,W),y=rng.uniform(0,H),ph=rng.uniform(0,TAU),p0=int(rng.integers(0,N))) for _ in range(5)]
def d_ash(c,t,p):
    y=p['y']+p['k']*H*t/N; x=p['x']+p['A']*np.sin(TAU*p['m']*t/N+p['ph'])
    col=ash[p['c']]
    wrap(c,x,y,col)
    if p['s']==1: wrap(c,x+1,y,ash[p['c']-1])
    if p['s']==2: wrap(c,x,y+1,ash[max(p['c']-1,0)]); wrap(c,x+1,y,col)
def d_emb(c,t):
    for e in E:
        y=e['y']-2*H*t/N; x=e['x']+3*np.sin(TAU*2*t/N+e['ph'])
        f=(t+e['p0'])%8
        wrap(c,x,y,fire[4] if f<3 else fire[3]); 
        if f<5: wrap(c,x,y+1,fire[2])
cells=tile_loop(N,P,d_ash,d_emb)
finish(base('ash-fall','Ashfall Veil','fire',['ash','fire'],10,True,dict(loop_start=0,pulse=16,end=31),
 ['biomes: burned town, volcanic slope, war-torn ruins, smouldering battlefield, forge district','fire-boss arenas','e.g. current placeholder stages: the academy courtyard, Dragonheat'],
 'loop: low wind with a faint crackle; very quiet, sits under the battle',
 'Sparse on purpose (56 flakes + 5 embers per 320x192 tile) so it never competes with the chibis. Ash uses the dark-to-mid ash ramp only; embers are the only bright pixels.','whole battle area (draw between the backdrop and the characters for depth, or a second copy in front at lower count)'),
 cells,(W//2,H//2),OUT+'ash-fall',dict(layer='background',**TILE,game_hooks=['battle backdrop overlay for fire/ash biomes']))
preview_bg(cells,10,'ash-fall')

# 2 snowfall-frost: snow at two depths + frost glints. 32f @10
N=32; ic=R['ice']
P=[dict(x=rng.uniform(0,W),y=rng.uniform(0,H),k=int(rng.choice([1,1,1,2])),A=rng.uniform(3,8),m=1,ph=rng.uniform(0,TAU)) for _ in range(54)]
G=[dict(x=rng.uniform(4,W-4),y=rng.uniform(4,H-4),p0=int(rng.integers(0,N))) for _ in range(6)]
def d_snow(c,t,p):
    y=p['y']+p['k']*H*t/N; x=p['x']+p['A']*np.sin(TAU*t/N+p['ph'])
    if p['k']==2:
        wrap(c,x,y,ic[4]); wrap(c,x+1,y,ic[3]); wrap(c,x-1,y,ic[3]); wrap(c,x,y+1,ic[3]); wrap(c,x,y-1,ic[3])
    else: wrap(c,x,y,ic[3] if p['A']>5 else ic[2])
def d_glint(c,t):
    for g in G:
        f=(t-g['p0'])%N
        if f<4: sparkle(c,g['x'],g['y'],[1,2,1,0][f] or 1,ic) if f<3 else px(c,g['x'],g['y'],ic[3])
cells=tile_loop(N,P,d_snow,d_glint)
finish(base('snowfall-frost','Hoarfrost Drift','ice',['ice'],10,True,dict(loop_start=0,pulse=0,end=31),
 ['biomes: snowfield, frozen road, mountain pass, winter town, ice cave, frozen lake','ice-boss arenas','e.g. current placeholder stage Frost Mile'],
 'loop: soft cold wind, occasional tiny glass-chime on a frost glint',
 'Two depths: near flakes are 5-px plus shapes falling twice as fast, far flakes are single pixels. Six frost glints twinkle at staggered times. No ground mist in the tile (a tile cannot hold a floor band); add the mist in code as a CSS gradient if wanted.','whole battle area'),
 cells,(W//2,H//2),OUT+'snowfall-frost',dict(layer='background',**TILE,game_hooks=['battle backdrop overlay for snow/ice biomes']))
preview_bg(cells,10,'snowfall-frost')

# 3 festival-lantern-sparks: rising gold sparks, red embers, twinkles. 32f @10
N=32; gd=R['gold']; rf=R['rift']
P=[dict(x=rng.uniform(0,W),y=rng.uniform(0,H),k=int(rng.choice([1,1,2])),A=rng.uniform(2,5),m=int(rng.choice([1,2])),ph=rng.uniform(0,TAU),kind=int(rng.choice([0,0,0,1,2]))) for _ in range(34)]
S=[dict(x=rng.uniform(4,W-4),y=rng.uniform(4,H-4),p0=int(rng.integers(0,N))) for _ in range(7)]
def d_fest(c,t,p):
    y=p['y']-p['k']*H*t/N; x=p['x']+p['A']*np.sin(TAU*p['m']*t/N+p['ph'])
    if p['kind']==0: wrap(c,x,y,gd[3]); wrap(c,x,y+1,gd[1])
    elif p['kind']==1: wrap(c,x,y,rf[3]); wrap(c,x,y+1,rf[1])
    else:
        wrap(c,x,y,gd[4]); wrap(c,x+1,y,gd[3]); wrap(c,x,y+1,gd[2]); wrap(c,x+1,y+1,gd[2]); wrap(c,x,y+2,gd[1])
def d_tw(c,t):
    for g in S:
        f=(t-g['p0'])%N
        if f<5: sparkle(c,g['x'],g['y'],[1,2,3,2,1][f],gd)
cells=tile_loop(N,P,d_fest,d_tw)
finish(base('festival-lantern-sparks','Lantern Festival Sparks','light',['gold','rift'],10,True,dict(loop_start=0,pulse=0,end=31),
 ['biomes: night festival, lantern market, shrine fair, celebration/eclipse event, temple at night','event and banner stages','e.g. current placeholder Eclipse Festival stages'],
 'loop: distant festival hum, faint wind chimes on sparkle frames',
 'Gold lantern sparks rise with a few rift-red embers and larger 2x2 lantern flecks; 7 sparkles twinkle at staggered times. Uses the game UI gold and rift red so it matches the summon screen.','whole battle area'),
 cells,(W//2,H//2),OUT+'festival-lantern-sparks',dict(layer='background',**TILE,game_hooks=['battle backdrop overlay for festival/event stages','banner/event screens']))
preview_bg(cells,10,'festival-lantern-sparks')

# 4 void-wisps: rising violet wisps with tails, motes, red stitch sparks. 32f @10
N=32; vd=R['void']
P=[dict(x=rng.uniform(0,W),y=rng.uniform(0,H),k=int(rng.choice([1,1,2])),A=rng.uniform(2,6),m=int(rng.choice([1,2])),ph=rng.uniform(0,TAU),L=int(rng.integers(3,7)),kind=int(rng.choice([0,0,0,1,1,2]))) for _ in range(30)]
def d_void(c,t,p):
    y0=p['y']-p['k']*H*t/N
    if p['kind']==0:
        for i in range(p['L']):
            yy=y0+i; xx=p['x']+p['A']*np.sin(TAU*p['m']*t/N+p['ph']+i*0.5)
            col=vd[4] if i==0 else (vd[3] if i<2 else (vd[2] if i<p['L']-1 else vd[1]))
            wrap(c,xx,yy,col)
    elif p['kind']==1:
        x=p['x']+p['A']*np.sin(TAU*p['m']*t/N+p['ph']); f=(t+int(p['ph']*5))%8
        wrap(c,x,y0,vd[4] if f<2 else vd[3])
    else:
        x=p['x']+p['A']*np.sin(TAU*p['m']*t/N+p['ph']); wrap(c,x,y0,rf[3]); wrap(c,x+1,y0+1,rf[2])
cells=tile_loop(N,P,d_void)
finish(base('void-wisps','Hollow Rift Wisps','void',['void','rift'],10,True,dict(loop_start=0,pulse=0,end=31),
 ['biomes: void rift, cursed ruins, dimensional tear, haunted night, moon realm, final-dungeon','void-boss arenas (Nyxara, Kuroha)','e.g. current placeholder stages Moonhunt / The Quiet Gate'],
 'loop: low eerie drone with faint whispery shimmers',
 'Wisps are 3-6 px tails that wave as they rise (lighter head, darker tail); a few rift-red specks hint at the tear. Reads violet-on-brown on the current backdrop and blends with the entrance.jpg moon.','whole battle area'),
 cells,(W//2,H//2),OUT+'void-wisps',dict(layer='background',**TILE,game_hooks=['battle backdrop overlay for void/rift biomes','title/entrance screen']))
preview_bg(cells,10,'void-wisps')

# 5 rain: 16f @16, diagonal streaks
N=16; wt=R['water']
P=[dict(x=rng.uniform(0,W),y=rng.uniform(0,H),k=int(rng.choice([3,4,4,5])),L=int(rng.integers(4,8))) for _ in range(40)]
def d_rain(c,t,p):
    y=p['y']+p['k']*H*t/N; x=p['x']-p['k']*H*t/N*0.25
    for i in range(p['L']):
        col=wt[3] if i==p['L']-1 else (wt[2] if i>p['L']//2 else wt[1])
        wrap(c,x+(i-p['L'])*0.25,y+i-p['L'],col)
cells=tile_loop(N,P,d_rain)
finish(base('rain','Weeping Sky Rain','water',['water'],16,True,dict(loop_start=0,pulse=0,end=15),
 ['biomes: storm coast, rainy camp, harbour, swamp, monsoon forest, any outdoor night stage as weather','Jin Kurogane (Rain Sword) and tide skills as a weather layer','e.g. current placeholder story camp "In the Rain"'],
 'loop: steady rain hiss, no thunder (add a separate thunder one-shot if wanted)',
 'Streaks slant slightly left and fall at 3-5 tile heights per loop (fast, so 16 fps). Bright tip at the bottom of each streak. Splashes are not in the tile; pair with impacts/hit-spark recoloured if ground splashes are wanted.','whole battle area; for depth draw one copy behind and one in front of the characters'),
 cells,(W//2,H//2),OUT+'rain',dict(layer='background',**TILE,game_hooks=['weather layer for any outdoor stage']))
preview_bg(cells,16,'rain')
print('ambients done')
