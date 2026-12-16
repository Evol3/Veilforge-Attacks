
import sys, numpy as np
sys.path.insert(0,'/workspace/fx-work')
from fxpipe import PAL, hex2rgb, write_effect
rng=np.random.default_rng(5)
W,H,N=88,132,8
cx=W/2; ground=H-6; top=8
yy,xx=np.mgrid[0:H,0:W].astype(float)
ramp=[hex2rgb(h) for h in PAL['gold']]
def basew(y):
    u=(ground-y)/(ground-top)          # 0 at feet, 1 at tip
    w=np.where(u<0.55, 34+8*np.sin(np.clip(u/0.55,0,1)*np.pi/2), 42*np.clip((1-u)/0.45,0,1)**0.8)
    return np.where((u>=0)&(u<=1),w,-1)
tongues=[(rng.uniform(-1,1),int(rng.integers(0,N)),rng.uniform(0.8,1.3)) for _ in range(16)]
sparks=[(rng.uniform(6,W-6),rng.uniform(30,H-10),int(rng.integers(0,N))) for _ in range(14)]
cells=[]
for t in range(N):
    ph=2*np.pi*t/N
    sway=2.5*np.sin(ph)*np.clip((ground-yy)/(ground-top),0,1)**2
    w=basew(yy)*(1+0.10*np.sin(2*np.pi*yy/20+ph*1)+0.03*np.sin(2*np.pi*yy/13-ph*2))
    e=w-np.abs(xx-cx-sway)                # distance inside edge
    F=np.zeros((H,W))
    F=np.where((e>=0)&(e<1.5),0.2,F)
    F=np.where((e>=1.5)&(e<3.5),0.55,F)
    F=np.where((e>=3.5)&(e<5.5),0.8,F)
    F=np.where((e>=5.5)&(e<8),0.38,F)
    F=np.where((e>=8)&(e<10),0.16+0.1*np.cos(ph-np.pi),F)  # faint inner, pulses on frame 4
    # tongues licking upward off the upper edge
    for side,p0,sc in tongues:
        s=((t+p0)%N)/N
        yb=ground-40-(1-abs(side))*70
        xb=cx+np.sign(side)*max(basew(np.array([yb]))[0]-3,2)
        ty=yb-s*34*sc; tx=xb+side*4*s
        h=8*(1-s)+3; wd=3.5*(1-0.5*s)+1
        above=np.clip((ty-yy)/h,0,1)
        dx=(xx-tx)/(wd*(1-0.85*above)+0.3); dy=(yy-ty)/h
        f=(1-(dx**2+dy**2))*(1.1-0.6*s)
        F=np.maximum(F,f)
    # feet ring
    ring=np.abs(np.sqrt(((xx-cx)/36)**2+((yy-ground)/5)**2)-1)<0.18
    F=np.where(ring&(F<0.55),0.55,F)
    lv=np.digitize(F,[0.12,0.3,0.5,0.7,0.92])
    img=np.zeros((H,W,4),np.uint8)
    for L in range(1,6):
        m=lv==L; img[m,:3]=ramp[L-1]; img[m,3]=255
    for sx,sy,p0 in sparks:
        s=((t+p0)%N)/N; y=int(sy-s*36); x=int(sx)
        if 0<=y<H-1:
            img[y,x,:3]=ramp[4]; img[y,x,3]=255; img[y+1,x,:3]=ramp[2]; img[y+1,x,3]=255
    cells.append(img)
spec=dict(sfx_hint='loop: low roaring flame rumble with a soft swell on the pulse frame',id='battle-aura-gold',category='auras',skill_name='Sovereign Flame Aura',chant='Awaken, blood of the hero!',element='light',pals=['gold'],fps=10,anchor='ground',loop=True,loop_start=0,
  attach='caster feet (bottom-centre); draw BEHIND the character sprite',
  sync=dict(loop_start=0,pulse=4,end=7),fits=['any chibi (sized for ~185px-tall characters)','ultimate-ready / overdrive / limit-break state'],
  source='Procedural (fx-work/aura.py): flame-shaped envelope with time-periodic wobble + 16 flame tongues and sparks on 8-frame periodic life cycles, so frame 7 -> 0 wraps exactly; gold ramp',
  notes='Seamless 8-frame loop; faint inner fill pulses brightest on frame 4. Centre is left clear so the character stays readable.')
cells=[np.pad(c,((4,4),(4,4),(0,0))) for c in cells]  # PADDED
m=write_effect(spec,cells,(int(cx)+4,int(ground)+4),'/workspace/Veilforge-Attacks/auras/battle-aura-gold',k=2)
print(m['cell'],m['anchor'])
