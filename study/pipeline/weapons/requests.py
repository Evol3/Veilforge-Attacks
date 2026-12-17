# Forge FX: the two shared FX requested in veilforge-game docs/ART-REQUESTS.md section 5 (armour breaking, screen cut)
import sys
sys.path.insert(0,'/workspace/Veilforge-Attacks/study/pipeline/weapons')
from wlib import *
P=np.pi
GOLD=to_ramp(['#5a3410','#b8741c','#f0b030','#ffe070','#fffbe0'])
STEEL=to_ramp(['#1b2440','#3a5a8c','#7fb0e0','#cfeaff','#ffffff'])
def shield_pts(cx,cy,s):
    return [(cx-s,cy-s*1.1),(cx+s,cy-s*1.1),(cx+s,cy+s*0.1),(cx,cy+s*1.3),(cx-s,cy+s*0.1)]
def armour_break():
    w,h=104,104; n=12; F=[Canvas(w,h) for _ in range(n)]; cx,cy=52,50; g=np.random.default_rng(7)
    # shards: pieces of the heater shield, each with a direction
    shards=[(g.uniform(0,TAU),g.uniform(0.6,1.2),g.uniform(5,9)) for _ in range(14)]
    for i in range(0,5):
        s=[14,18,19,19,19][i]
        poly(F[i],shield_pts(cx,cy,s),3 if i<2 else 4,start=0)
        if i>=1: ring(F[i],cx,cy,s+4+i,0.9,2)
        if i>=2:   # cracks spread
            for k in range(3+i*2):
                a=k*TAU/(3+i*2)+0.3; L_=min(s+2,6+i*4)
                F[i].a  # keep
                line(F[i],cx,cy,cx+np.cos(a)*L_,cy+np.sin(a)*L_*1.1,0)
                F[i].a[int(np.clip(cy+np.sin(a)*L_*1.1,0,h-1)),int(np.clip(cx+np.cos(a)*L_,0,w-1))]=0
            # force the crack pixels dark (put() keeps max, so write directly)
            for k in range(3+i*2):
                a=k*TAU/(3+i*2)+0.3; L_=min(s+2,6+i*4)
                for t in np.linspace(0,1,int(L_)+1):
                    x=int(round(cx+np.cos(a)*L_*t)); y=int(round(cy+np.sin(a)*L_*1.1*t))
                    if 0<=x<w and 0<=y<h and F[i].a[y,x]>=0: F[i].a[y,x]=0
        if i==4: sparkle(F[i],cx,cy,5,4)
    # f5 shatter (peak): flash + shards burst
    star(F[5],cx,cy,10,30,12,0.2,4,jit=0.3,seed=1); disc(F[5],cx,cy,10,4); ring(F[5],cx,cy,26,1.6,4)
    for i in range(5,11):
        k=i-5
        for (a,sp,sz) in shards:
            r_=8+k*7*sp; x=cx+np.cos(a)*r_; y=cy+np.sin(a)*r_+k*k*0.6
            if sz*(1-k/7)>1: spike(F[i],x,y,a+k*0.5,sz*(1-k/8),sz*0.45,4 if k<2 else 3) if True else None
        if 1<=k<=3: ring(F[i],cx,cy,28+k*8,1.2,3-k//2); sparks(F[i],cx,cy,10,20+k*6,30+k*8,i,4)
    motes(F[10],cx,cy+10,8,40,30,3,3); motes(F[11],cx,cy+16,6,44,30,4,2)
    for cv in F: cv.clear_edges(1)
    return F
def spike(cv,x,y,a,L_,w_,imax=4):
    ca,sa=np.cos(a),np.sin(a)
    poly(cv,[(x-sa*w_-ca*L_*0.4,y+ca*w_-sa*L_*0.4),(x+ca*L_,y+sa*L_),(x+sa*w_-ca*L_*0.4,y-ca*w_-sa*L_*0.4)],imax)
def screen_cut():
    w,h=320,180; n=8; F=[Canvas(w,h) for _ in range(n)]
    x0,y0,x1,y1=-10,150,330,30       # slanted cut, lower-left to upper-right, crossing the whole picture
    def band(cv,half,imax,tl=0.0,tr=1.0):
        yy,xx=grid(h,w); dx,dy=x1-x0,y1-y0; Lg=np.hypot(dx,dy)
        t=((xx-x0)*dx+(yy-y0)*dy)/Lg**2; d=np.abs((xx-x0)*dy-(yy-y0)*dx)/Lg
        prof=np.sin(np.clip((t-tl)/max(tr-tl,1e-3),0,1)*P)**0.5
        hw=half*prof; m=(t>=tl)&(t<=tr)&(d<=hw+0.01)
        q=1-d/np.maximum(hw,0.5)
        cv.field(np.where(m,(0.3+0.7*q)*(imax/4.0),0),thr=(0.02,0.3,0.5,0.7,0.9),mask=m)
    sparkle(F[0],40,140,4,4); band(F[0],0.8,3,0.0,0.25)
    band(F[1],1.5,4,0.0,1.0)
    band(F[2],7,4,0.0,1.0)                    # peak: thick white wedge across the whole screen
    band(F[3],4,4,0.0,1.0); band(F[3],10,2,0.1,0.9)
    band(F[4],2,3,0.0,1.0); band(F[4],13,1,0.15,0.85)
    g=np.random.default_rng(3)
    for i in (3,4,5,6):
        k=i-3
        for j in range(14-k*3):
            t=g.uniform(0.05,0.95); x=x0+(x1-x0)*t; y=y0+(y1-y0)*t; off=g.choice([-1,1])*(6+k*6+g.uniform(0,6))
            nx,ny=0.33,0.94
            line(F[i],x+nx*off,y+ny*off,x+nx*off+5,y+ny*off-2,4-min(2,k))
    band(F[5],1,2,0.05,0.95); band(F[6],0.7,1,0.2,0.8)
    for j in range(6): F[7].put(g.uniform(20,300),g.uniform(30,150),2)
    return F
REPO_='/workspace/Veilforge-Attacks'
def run():
    F=armour_break(); cells=[c.render(GOLD) for c in F]
    save_effect(REPO_+'/impacts/armour-break',cells,(52,50),dict(id='armour-break',skill_name='Armour Break',chant=None,category='impacts',layer='front',element='light',palette=['gold'],
      fps=16,anchor_type='center',attach='enemy body centre (the guard shield appears over the enemy and shatters)',
      sync={'anticipation':0,'peak':5,'end':11,'hits':[5]},sfx_hint='armour creak f0-2, cracking f2-4, deep satisfying SHATTER on f5 (Echo SFX "break"), shards tinkle f6-10',
      fits=['an enemy guard / armour breaking (veilforge-game ART-REQUESTS section 5)','Break / crack status applied','boss phase change'],game_hooks=['armour breaking (ART-REQUESTS 5)','status crack'],
      source='Procedural (study/pipeline/weapons/requests.py), gold ramp. Forge FX 2026-12-17.',notes='Requested by Claude in veilforge-game docs/ART-REQUESTS.md section 5: gold, about 12 frames. Gold heater shield forms (f0-1), cracks spread (f2-4), shatters on f5 (peak), shards fly and fall (f6-10).'))
    F=screen_cut(); cells=[c.render(STEEL) for c in F]
    save_effect(REPO_+'/impacts/screen-cut',cells,(160,90),dict(id='screen-cut',skill_name='Screen Cut',chant=None,category='impacts',layer='ui',element='neutral',palette=['steel'],
      fps=20,anchor_type='center',attach='screen centre. Scale the cell to cover the whole battle view (one slanted cut runs off both edges)',
      sync={'anticipation':0,'peak':2,'end':7,'hits':[2]},sfx_hint='tiny glint f0, razor SHING across the screen f1-2, air rush, glass-thin tail',
      fits=['ultimate finisher screen slash (veilforge-game ART-REQUESTS section 5)','critical finisher','cut-in transition'],game_hooks=['screen cut (ART-REQUESTS 5)'],
      edge_ok='The cut deliberately runs off the left and right edges of the screen (full-screen overlay).',
      source='Procedural (study/pipeline/weapons/requests.py), steel ramp. Forge FX 2026-12-17.',notes='Requested in veilforge-game docs/ART-REQUESTS.md section 5: one slanted white cut across the whole picture, about 8 frames. 320x180 art px = 640x360 at pixel_scale 2 (16:9). Peak (thick white wedge) on f2.'))
if __name__=='__main__': run(); print('ok')
