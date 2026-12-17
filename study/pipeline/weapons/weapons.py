# Forge FX: weapons/ library generators (2026-12-17). Run: python3 weapons.py [ids]
import sys
sys.path.insert(0,'/workspace/Veilforge-Attacks/study/pipeline/weapons')
from wlib import *
P=np.pi
def C(w,h,n): return [Canvas(w,h) for _ in range(n)]

def melee_arc(w,h,cx,cy,rad,thick,a0,a1,sq=1.0,peak=2,n=8,impact=(0,0),star_n=4,heavy=False,seed=1,after=0):
    """shared crescent schedule: glint, half smear, full smear (peak), cut flash, breakup, sparks, motes"""
    F=C(w,h,n); ix,iy=impact
    ex=cx+rad*np.cos(a0); ey=cy+rad*np.sin(a0)*sq
    hx=cx+rad*np.cos(a1); hy=cy+rad*np.sin(a1)*sq
    sched=[]
    # n=8 schedule (heavy shifts by one frame: longer anticipation)
    if heavy:
        sparkle(F[0],ex,ey,2,3); sparkle(F[1],ex,ey,3,4); smear(F[1],cx,cy,rad,thick*0.4,a0,a1,prog=0.18,sq=sq)
        smear(F[2],cx,cy,rad,thick*0.8,a0,a1,prog=0.7,sq=sq)
        smear(F[3],cx,cy,rad,thick,a0,a1,prog=1,sq=sq)
        if after: smear(F[3],cx-3,cy,rad-thick*0.9,thick*0.45,a0,a1,prog=0.95,sq=sq,fade=0.3)
        disc(F[3],ix,iy,thick*0.5,4); star(F[3],ix,iy,star_n,thick*1.4,thick*0.5,rot=0.3,imax=4,jit=0.2,seed=seed)
        smear(F[4],cx,cy,rad,thick*0.9,a0,a1,prog=1,fade=0.45,sq=sq,rough=0.15,seed=seed)
        star(F[4],ix,iy,star_n+2,thick*1.8,thick*0.6,rot=0.1,imax=3,jit=0.35,seed=seed+1); ring(F[4],ix,iy,thick*1.5,1.0,3); sparks(F[4],ix,iy,8,thick*1.2,thick*2.2,seed,4)
        smear(F[5],cx,cy,rad,thick*0.6,a0,a1,prog=1,fade=0.78,sq=sq,rough=0.4,seed=seed+2)
        ring(F[5],ix,iy,thick*1.6,1.0,2); sparks(F[5],ix,iy,8,thick*2.0,thick*3.0,seed+3,3)
        sparks(F[6],ix,iy,6,thick*2.6,thick*3.4,seed+4,2); motes(F[6],ix,iy,4,thick*2,thick*1.6,seed,3)
        motes(F[7],ix,iy,4,thick*2.6,thick*2,seed+5,2)
    else:
        sparkle(F[0],ex,ey,2,4)
        smear(F[1],cx,cy,rad,thick*0.55,a0,a1,prog=0.45,sq=sq)
        smear(F[2],cx,cy,rad,thick,a0,a1,prog=1,sq=sq)
        if after: smear(F[2],cx-2,cy+1,rad-thick*0.95,thick*0.4,a0,a1,prog=0.9,sq=sq,fade=0.4)
        smear(F[3],cx,cy,rad,thick*0.9,a0,a1,prog=1,fade=0.35,sq=sq)
        disc(F[3],ix,iy,thick*0.5,4); star(F[3],ix,iy,star_n,thick*1.3,thick*0.5,rot=0.35,imax=4,jit=0.15,seed=seed)
        smear(F[4],cx,cy,rad,thick*0.7,a0,a1,prog=1,fade=0.7,sq=sq,rough=0.3,seed=seed)
        star(F[4],ix,iy,star_n+2,thick*1.6,thick*0.55,rot=0.1,imax=3,jit=0.3,seed=seed+1); ring(F[4],ix,iy,thick*1.4,1.0,3); sparks(F[4],ix,iy,7,thick*1.0,thick*1.9,seed,4)
        smear(F[5],cx,cy,rad,thick*0.6,a0,a1,prog=1,fade=0.8,sq=sq,rough=0.45,seed=seed+2); ring(F[5],ix,iy,thick*2.0,0.9,2); sparks(F[5],ix,iy,7,thick*1.8,thick*2.6,seed+3,3)
        smear(F[6],cx,cy,rad,thick*0.4,a0,a1,prog=1,fade=0.93,sq=sq,rough=0.6,seed=seed+6); sparks(F[6],ix,iy,5,thick*2.4,thick*3.0,seed+4,2); motes(F[6],ix,iy,3,thick*1.8,thick*1.4,seed,3)
        motes(F[7],ix,iy,3,thick*2.4,thick*1.8,seed+5,2)
    return F

W={}
def reg(f): W[f.__name__.replace('_','-')]=f; return f

@reg
def katana_slash():
    w,h=84,72; cx,cy=36,38
    F=melee_arc(w,h,cx,cy,27,9,2.5,-0.7,sq=0.85,impact=(58,34),seed=3)
    line(F[3],18,36,78,30,4); line(F[3],22,37,74,31,3)     # iai cut line
    return F,(cx+6,cy-2),dict(peak=2,hits=[2],anchor_type='center',attach='weapon contact point in front of the attacker (cell centre on the target hit point)',
        sfx='quick steel draw: short shing, airy whoosh on f1, bright clean cut on f2, tiny ring-out',fits=['katana','odachi','longsword','iai draw'],
        notes='Rising iai cut. f0 tip glint, f1 half smear, f2 full crescent (peak), f3 cut line + hit star, f4-7 breakup.')

@reg
def dual_blade_flurry():
    w,h=88,76; cx,cy=44,38; n=10; F=C(w,h,n)
    sparkle(F[0],30,20,2,4); sparkle(F[0],30,56,2,3)
    smear(F[1],cx-4,cy,24,5,-2.3,0.6,prog=0.5)
    smear(F[2],cx-4,cy,24,8,-2.3,0.6,prog=1); star(F[2],60,44,4,6,2,0.4,4)
    smear(F[3],cx-4,cy,24,6,-2.3,0.6,prog=1,fade=0.6,rough=0.3); smear(F[3],cx-4,cy,24,5,2.3,-0.6,prog=0.5)
    smear(F[4],cx-4,cy,24,8,2.3,-0.6,prog=1); star(F[4],60,32,4,6,2,0.0,4)
    smear(F[5],cx-4,cy,24,6,2.3,-0.6,prog=1,fade=0.6,rough=0.3)
    line(F[5],26,18,66,58,3,2); line(F[5],26,58,66,18,3,2)
    line(F[6],24,16,68,60,2,4); line(F[6],24,60,68,16,2,4); line(F[6],25,17,67,59,3,2); line(F[6],25,59,67,17,3,2); line(F[6],26,18,66,58,4,1); line(F[6],26,58,66,18,4,1); star(F[6],46,38,8,13,4,0.2,4,jit=0.3,seed=2)
    line(F[7],28,20,64,56,2); line(F[7],28,56,64,20,2); sparks(F[7],46,38,10,10,20,4,4)
    sparks(F[8],46,38,8,18,26,5,3); motes(F[8],46,38,4,16,12,1,3)
    motes(F[9],46,38,4,22,16,2,2)
    return F,(46,38),dict(peak=6,hits=[2,4,6],fps=20,anchor_type='center',attach='centred on the target hit point',
        sfx='three fast blade hits: tick-tick then a crossed X clang on f6',fits=['dual blades','twin falchions','twin katanas','scissor blades split'],
        notes='Down cut (f2), up cut (f4), X finisher (f6, peak).')

@reg
def rapier_thrust():
    w,h=104,40; y=20; F=C(w,h,8)
    sparkle(F[0],22,y,2,4)
    lens(F[1],10,60,y,1.5); 
    lens(F[2],4,92,y,3.2); ring(F[2],92,y,4,0.9,3,sq=1.6); speed_lines(F[2],6,70,y,4,9,1,2)
    lens(F[3],30,92,y,2.0); star(F[3],92,y,4,8,2,0.0,4); ring(F[3],86,y,6,0.9,2,sq=1.6); ring(F[3],78,y,7,0.9,2,sq=1.6)
    star(F[4],92,y,6,10,3,0.3,3,jit=0.3,seed=4); ring(F[4],92,y,10,1,2,sq=1.4); sparks(F[4],92,y,6,6,12,2,4,arc=(-1.2,1.2))
    ring(F[5],92,y,13,0.9,1,sq=1.4); sparks(F[5],92,y,6,10,16,3,3,arc=(-1.4,1.4)); motes(F[5],70,y,3,20,5,4,3)
    sparks(F[6],92,y,4,14,18,5,2,arc=(-1.4,1.4)); motes(F[6],80,y,3,16,7,6,2)
    motes(F[7],86,y,2,14,8,7,2)
    return F,(92,20),dict(peak=2,hits=[2],anchor_type='center',attach='hit point = the bright tip ring (anchor). The streak extends left toward the attacker',
        sfx='light hiss on f1, sharp needle tink on f2, small ring',fits=['rapier','estoc','thin sword thrust'],
        notes='Fencing lunge: fine streak with pierce rings stacked behind the tip.')

@reg
def spear_thrust():
    w,h=112,48; y=24; F=C(w,h,8)
    sparkle(F[0],30,y,2,4); lens(F[0],10,30,y,1.0)
    lens(F[1],6,70,y,3)
    lens(F[2],2,100,y,6); speed_lines(F[2],4,80,y,6,14,2,2); poly(F[2],[(84,y-9),(102,y),(84,y+9),(88,y)],4)
    lens(F[3],30,100,y,4); star(F[3],98,y,5,11,3,0.6,4,jit=0.2,seed=1); speed_lines(F[3],20,90,y,5,13,3,1)
    star(F[4],98,y,7,13,4,0.2,3,jit=0.35,seed=2); sparks(F[4],98,y,8,8,16,3,4,arc=(-1.3,1.3)); ring(F[4],96,y,9,1,2,sq=1.8)
    ring(F[5],96,y,13,1,1,sq=1.7); sparks(F[5],98,y,8,12,20,4,3,arc=(-1.5,1.5))
    sparks(F[6],98,y,5,16,22,5,2,arc=(-1.5,1.5)); motes(F[6],84,y,3,14,8,1,3)
    motes(F[7],90,y,3,14,10,2,2)
    return F,(98,24),dict(peak=2,hits=[2],anchor_type='center',attach='hit point = spearhead tip (anchor); streak extends left',
        sfx='deep air rush on f1, heavy punch-through on f2',fits=['spear','pike','naginata thrust','harpoon stab'],
        notes='Wedge streak with a spearhead flash and a forward cone of speed lines.')

@reg
def harpoon_chain_throw():
    w,h=152,48; y=24; n=10; F=C(w,h,n)
    sparkle(F[0],8,y,3,4)
    xs=[8,8,40,80,122,134,134,110,70,30]
    for i in range(1,9):
        x=xs[i]
        if i<=5: chain(F[i],[(4,y+2),(x-10,y+(3 if i<4 else 0))],link=5,imax=3)
        else: chain(F[i],[(4,y+2),(x-10,y+1)],link=5,imax=2)
        if i<=4:
            lens(F[i],max(4,x-40),x-6,y,2.0,imax=3); poly(F[i],[(x-10,y-5),(x+4,y),(x-10,y+5),(x-7,y)],4)
        elif i==5:
            poly(F[i],[(x-10,y-5),(x+4,y),(x-10,y+5),(x-7,y)],4); star(F[i],x+4,y,5,12,4,0.3,4,jit=0.2,seed=3); sparks(F[i],x+4,y,8,8,16,2,4)
        elif i==6:
            poly(F[i],[(x-10,y-5),(x+4,y),(x-10,y+5),(x-7,y)],3); ring(F[i],x+4,y,10,1,2,sq=1.5); sparks(F[i],x+4,y,6,12,18,3,3)
        else:
            poly(F[i],[(x-10,y-5),(x+4,y),(x-10,y+5),(x-7,y)],3); speed_lines(F[i],x+4,x+30,y,3,6,i,1)
    motes(F[9],20,y,3,10,6,1,2); sparkle(F[9],10,y,2,3)
    return F,(4,24),dict(peak=5,hits=[5],fps=20,anchor_type='left',attach='left edge = harpoon launch point (hand/spear tip). Hit lands 130 art px (260 game px) to the right on f5; crop or scale in code for nearer targets',
        sfx='chain rattle out (f1-4), impact clank f5, chain reel-in rattle f7-9',fits=['harpoon','chain spear','kusarigama throw'],
        notes='Thrown head trails chain links, hits on f5 and is reeled back.')

@reg
def anchor_chain_slam():
    w,h=104,96; gx,gy=60,86; n=10; F=C(w,h,n)
    sparkle(F[0],22,10,3,4); chain(F[0],[(10,60),(22,14)],5,2)
    chain(F[1],[(10,62),(30,10)],5,2); smear(F[1],56,70,46,6,-2.4,-1.4,prog=1,sq=1.0)
    chain(F[2],[(10,62),(48,12)],5,3); smear(F[2],56,72,48,10,-2.5,-0.7,prog=1)
    chain(F[3],[(10,62),(70,30)],5,3); smear(F[3],56,72,48,13,-2.5,-0.25,prog=1); 
    chain(F[4],[(10,62),(gx-6,gy-14)],5,3); smear(F[4],56,72,48,9,-2.5,-0.25,prog=1,fade=0.5)
    star(F[4],gx,gy-6,7,18,5,0.0,4,jit=0.3,seed=2,sq=0.7); ring(F[4],gx,gy-2,16,1.3,3,sq=0.3)
    chain(F[5],[(10,62),(gx-6,gy-14)],5,3); star(F[5],gx,gy-8,9,22,6,0.2,4,jit=0.4,seed=3,sq=0.8); ring(F[5],gx,gy-2,24,1.5,4,sq=0.28)
    for k in range(5): poly(F[5],[(gx-24+k*12,gy-2),(gx-20+k*12,gy-10-(k%2)*5),(gx-16+k*12,gy-2)],3)
    chain(F[6],[(10,62),(gx-8,gy-12)],5,2); ring(F[6],gx,gy-2,32,1.3,3,sq=0.26); sparks(F[6],gx,gy-14,10,14,26,4,3,arc=(-P,0)); puff(F[6],gx-22,gy-6,6,2,1); puff(F[6],gx+24,gy-6,6,2,2)
    chain(F[7],[(10,62),(gx-14,gy-20)],5,2); ring(F[7],gx,gy-2,38,1.0,2,sq=0.25); puff(F[7],gx-30,gy-9,8,2,3); puff(F[7],gx+30,gy-9,8,2,4); sparks(F[7],gx,gy-18,6,24,32,5,2,arc=(-P,0))
    chain(F[8],[(10,62),(gx-30,gy-34)],5,2); puff(F[8],gx-34,gy-12,8,1,5,0.2); puff(F[8],gx+34,gy-12,8,1,6,0.2)
    puff(F[9],gx-38,gy-14,6,1,7,0.45); puff(F[9],gx+38,gy-14,6,1,8,0.45)
    return F,(gx,gy),dict(peak=5,hits=[5],fps=20,anchor_type='ground',attach='anchor = ground contact under the target (bottom centre of the slam). The chain runs back to the attacker at the left edge',
        sfx='heavy chain whirl f1-3, colossal iron slam + ground boom on f5, debris patter and chain drag after',fits=['ship anchor','chain flail','giant mace slam'],
        notes='Overhead arc, ground slam with a flat shockwave and rock spikes, dust settles. The chain end is fixed at the left edge.')

@reg
def hammer_smash_steam():
    w,h=100,88; gx,gy=58,80; F=C(w,h,8)
    sparkle(F[0],30,8,3,4); puff(F[0],22,20,4,1,1)
    smear(F[1],50,66,44,8,-2.3,-0.9,prog=1)
    smear(F[2],50,68,46,14,-2.4,-0.15,prog=1); puff(F[2],18,24,5,1,2)
    star(F[3],gx,gy-6,8,22,6,0.1,4,jit=0.35,seed=3,sq=0.75); ring(F[3],gx,gy-2,20,1.4,4,sq=0.3); smear(F[3],50,68,46,8,-2.4,-0.15,prog=1,fade=0.6)
    for k in range(4): line(F[3],gx,gy-2,gx-26+k*17,gy-2+(k%2)*2,2)
    ring(F[4],gx,gy-2,28,1.4,3,sq=0.28); star(F[4],gx,gy-8,6,14,5,0.3,3,jit=0.3,seed=4); puff(F[4],gx-20,gy-10,9,2,5); puff(F[4],gx+20,gy-10,9,2,6); sparks(F[4],gx,gy-14,8,12,24,1,4,arc=(-P,0))
    ring(F[5],gx,gy-2,36,1.1,2,sq=0.26); puff(F[5],gx-28,gy-16,11,2,7); puff(F[5],gx+26,gy-18,11,2,8); puff(F[5],gx,gy-24,9,2,9); sparks(F[5],gx,gy-22,6,24,32,2,3,arc=(-P,0))
    puff(F[6],gx-32,gy-24,12,2,10,0.12); puff(F[6],gx+30,gy-26,12,2,11,0.12); puff(F[6],gx,gy-34,10,1,12,0.12)
    puff(F[7],gx-34,gy-32,11,1,13,0.4); puff(F[7],gx+32,gy-34,10,1,14,0.4); puff(F[7],gx,gy-42,8,1,15,0.45)
    return F,(gx,gy),dict(peak=3,hits=[3],anchor_type='ground',attach='anchor = ground contact under the target',
        sfx='steam hiss wind-up f0-1, heavy whoosh f2, metal-on-stone SLAM f3, steam vent billow f4-7',fits=['war hammer','steam hammer','wrench','maul'],
        notes='Steam puffs use indices 1-2 only so they stay soft grey, never white.')

@reg
def greatsword_cleave():
    w,h=112,104; cx,cy=48,56
    F=melee_arc(w,h,cx,cy,40,14,-2.6,0.9,sq=1.0,impact=(80,62),star_n=5,heavy=True,seed=5,after=1)
    return F,(70,56),dict(peak=3,hits=[3],anchor_type='center',attach='weapon contact point / target centre',
        sfx='slow heavy wind-up f0-1, huge whoosh f2, crushing cleave f3, debris after',fits=['greatsword','claymore','winged greatsword','bastard sword (two hands)'],
        notes='Heavy timing: anticipation is 2 frames, peak on f3 with an afterimage band inside the main crescent.')

@reg
def broadsword_and_buckler():
    w,h=96,80; cx,cy=40,42; F=C(w,h,8)
    sparkle(F[0],16,20,2,4); ring(F[0],24,52,4,0.8,2)
    smear(F[1],cx,cy,28,6,-2.0,0.4,prog=0.55,sq=0.7)
    smear(F[2],cx,cy,30,10,-2.0,0.6,prog=1,sq=0.7); star(F[2],68,48,4,8,2,0.4,4)
    smear(F[3],cx,cy,30,8,-2.0,0.6,prog=1,fade=0.55,sq=0.7); disc(F[3],60,44,9,4); ring(F[3],60,44,12,1.2,3)
    ring(F[4],62,44,16,1.6,4); star(F[4],72,44,6,12,4,0.2,3,jit=0.3,seed=2); sparks(F[4],62,44,8,14,22,2,4,arc=(-1.4,1.4))
    ring(F[5],64,44,21,1.2,2); sparks(F[5],64,44,7,20,28,3,3,arc=(-1.5,1.5)); smear(F[5],cx,cy,30,4,-2.0,0.6,prog=1,fade=0.9,sq=0.7,rough=0.5)
    ring(F[6],66,44,25,0.9,1); motes(F[6],66,44,4,18,14,4,3)
    motes(F[7],66,44,3,24,16,5,2)
    return F,(62,44),dict(peak=4,hits=[2,4],anchor_type='center',attach='target centre (hit point)',
        sfx='sword swipe f2 then round shield bash (dull bonk + ring) f4',fits=['broadsword + buckler','sword and board','arming sword + shield'],
        notes='Two-beat basic: flat sword swipe (hit 1, f2), then a round buckler bash ring (hit 2, f4 peak).')

@reg
def tower_shield_bash():
    w,h=80,96; cx,cy=40,52; F=C(w,h,8)
    poly(F[0],[(20,30),(26,30),(26,70),(20,70)],2)
    poly(F[1],[(22,22),(34,22),(34,80),(22,80)],3); speed_lines(F[1],2,22,52,4,22,1,1)
    smear(F[2],10,52,36,10,-1.1,1.1,prog=1,sq=1.25); speed_lines(F[2],2,30,52,6,26,2,2)
    smear(F[3],14,52,40,12,-1.15,1.15,prog=1,sq=1.25); star(F[3],56,52,6,14,5,0.0,4,jit=0.25,seed=3,sq=1.3); puff(F[3],30,90,5,2,1)
    smear(F[4],18,52,42,7,-1.15,1.15,prog=1,fade=0.5,sq=1.25,rough=0.2); ring(F[4],58,52,14,1.3,3,sq=1.4); sparks(F[4],58,52,8,12,22,2,4,arc=(-1.3,1.3)); puff(F[4],24,89,6,2,2); puff(F[4],46,90,5,2,3)
    ring(F[5],60,52,19,1,2,sq=1.35); sparks(F[5],60,52,6,20,26,3,3,arc=(-1.4,1.4)); puff(F[5],18,86,7,2,4); puff(F[5],50,88,6,1,5)
    motes(F[6],60,52,4,16,22,4,3); puff(F[6],14,84,7,1,6,0.3)
    motes(F[7],62,52,3,18,24,5,2)
    return F,(56,52),dict(peak=3,hits=[3],anchor_type='center',attach='target centre (hit point); the shield-front crescent faces right',
        sfx='armour shuffle f0-1, heavy metal BONK + whomp f3, dust scuff',fits=['tower shield','kite shield bash','shoulder charge'],
        notes='Tall flat crescent = shield face shockwave; dust at the feet line.')

@reg
def scythe_reap():
    w,h=112,96; cx,cy=50,40
    F=melee_arc(w,h,cx,cy,38,11,-2.9,1.3,sq=0.75,impact=(70,64),star_n=4,heavy=False,seed=7,after=1)
    # hooked tip: a short inward hook at the head on the peak frames
    for i in (2,3):
        hx=cx+38*np.cos(1.3); hy=cy+38*np.sin(1.3)*0.75
        poly(F[i],[(hx-2,hy-6),(hx+2,hy+4),(hx-14,hy+2)],4)
    return F,(66,58),dict(peak=2,hits=[2],anchor_type='center',attach='target centre; the reap sweeps from upper-back to low-front',
        sfx='eerie long whoosh f1, sharp hooked rip f2, whispery tail',fits=['scythe','scythe-sword','reaping glaive','kama'],
        notes='Wide flattened crescent with a hooked head on f2-3.')

@reg
def whip_sword_lash():
    w,h=144,64; y=34; n=10; F=C(w,h,n)
    sparkle(F[0],8,y,3,4)
    def wave(cv,L,amp,ph,imax=4,drops=0,seed=0):
        pts=[(4+x,y+amp*np.sin(x/14.0+ph)*min(1,x/30)) for x in np.arange(0,L,1.0)]
        for k,(x,yy) in enumerate(pts):
            seg=(int(x)//9)%2
            cv.put(x,yy,imax if seg else imax-1); cv.put(x,yy-1,imax-1 if seg else imax-2); cv.put(x,yy+1,imax-2)
            if int(x)%9==0: line(cv,x,yy-3,x+2,yy+3,imax-1)
        g=np.random.default_rng(seed)
        for k in range(drops):
            x,yy=pts[int(g.uniform(0.3,1)*(len(pts)-1))]; cv.put(x+g.uniform(-3,3),yy+g.uniform(-6,6),3)
        return pts[-1]
    Ls=[0,30,70,112,134,134,120,90,50,20]; amps=[0,8,10,9,4,2,5,8,6,3]
    for i in range(1,10):
        tip=wave(F[i],Ls[i],amps[i],i*1.3,4 if i<6 else 3,drops=4 if i>2 else 0,seed=i)
        if i==4: star(F[i],tip[0]+2,tip[1],4,8,2,0.3,4)
        if i==5: star(F[i],tip[0]+2,tip[1],6,13,4,0.2,4,jit=0.3,seed=2); ring(F[i],tip[0]+2,tip[1],10,1,3,sq=1.2); sparks(F[i],tip[0],tip[1],8,8,16,3,4)
        if i==6: ring(F[i],136,y,14,1,2,sq=1.2); sparks(F[i],136,y,6,14,20,4,3)
    motes(F[9],30,y,4,20,8,1,2)
    return F,(4,34),dict(peak=5,hits=[5],fps=20,anchor_type='left',attach='left edge = blade hilt/hand. The segmented blade whips out to the right, cracks at 134 art px on f5 and retracts',
        sfx='segmented rattle-swish out, whip CRACK f5 (add water splash for water users), rattle back',fits=['whip-sword','urumi','chain whip','water whip'],
        notes='Segmented sine wave; tint water users with the water ramp and droplets.')

@reg
def lance_charge():
    w,h=136,60; y=30; F=C(w,h,8)
    sparkle(F[0],14,y,3,4); speed_lines(F[0],2,30,y,3,8,0,1)
    lens(F[1],4,60,y,5); speed_lines(F[1],2,70,y,6,16,1,2)
    lens(F[2],4,122,y,9,pt=0.35); speed_lines(F[2],2,110,y,9,24,2,2); ring(F[2],112,y,8,1,3,sq=2.0); ring(F[2],98,y,10,1,2,sq=2.2)
    lens(F[3],40,122,y,6,pt=0.35); star(F[3],122,y,6,12,4,0.0,4,jit=0.2,seed=3); ring(F[3],116,y,12,1.2,3,sq=1.8); speed_lines(F[3],20,110,y,6,20,3,1)
    star(F[4],122,y,8,13,4,0.3,3,jit=0.35,seed=4); ring(F[4],118,y,16,1.2,2,sq=1.6); sparks(F[4],122,y,10,10,18,4,4,arc=(-1.3,1.3))
    ring(F[5],118,y,20,1,1,sq=1.5); sparks(F[5],122,y,8,14,22,5,3,arc=(-1.5,1.5)); speed_lines(F[5],60,120,y,4,18,5,1)
    motes(F[6],112,y,5,16,14,6,3)
    motes(F[7],116,y,3,16,16,7,2)
    return F,(122,30),dict(peak=2,hits=[2],anchor_type='center',attach='hit point = lance tip (anchor). The rush cone extends left over the charging attacker',
        sfx='galloping rush f0-1, piercing boom f2, sonic ring',fits=['lance','lance-sword','spear charge','dash pierce'],
        notes='Long pointed rush cone with sonic rings at the tip.')

@reg
def claw_rake():
    w,h=80,80; F=C(w,h,8); cx,cy=40,40
    offs=[-9,0,9]
    sparkle(F[0],22,18,2,4)
    for i,(prog,th,fade) in enumerate([(0.5,3,0),(1,5,0),(1,4,0.45),(1,3,0.8)]):
        for o in offs: smear(F[i+1],cx-14+o,cy-14+o,34,th,1.9,-0.3,prog=prog,fade=fade,rough=0.3 if fade else 0,seed=o+9)
    star(F[3],52,44,5,10,3,0.2,4,jit=0.25,seed=1); sparks(F[3],52,44,8,8,16,2,4)
    sparks(F[4],52,44,8,14,22,3,3); motes(F[4],50,42,3,14,10,4,3)
    for o in offs: line(F[5],24+o,58+o,60+o,22+o,1)
    sparks(F[5],52,44,5,20,26,4,2); motes(F[6],52,44,4,20,16,5,2); motes(F[7],52,44,2,24,18,6,1)
    return F,(48,42),dict(peak=2,hits=[2],anchor_type='center',attach='target centre',
        sfx='three-way rip (shhk) f1-2, feral scrape, small debris',fits=['claw gauntlets','beast claws','katar rake'],
        notes='Three parallel rising rakes; f5 leaves thin scar lines.')

@reg
def cleaver_chop():
    w,h=84,96; cx,cy=30,44
    F=melee_arc(w,h,cx,cy,34,15,-1.9,1.0,sq=1.15,impact=(52,74),star_n=6,heavy=True,seed=11)
    for i in (3,4): line(F[i],52,22,52,92,4 if i==3 else 3,2 if i==3 else 1)
    return F,(52,62),dict(peak=3,hits=[3],anchor_type='center',attach='target centre; the chop comes down from above-front',
        sfx='meaty wind-up f1, thick whoosh f2, wet THUNK f3',fits=['cleaver','butcher blade','chainsaw cleaver','axe chop'],
        notes='Short thick vertical crescent with a splitting line on f3-4.')

def boomer(cv,x,y,a,imax=4,s=11):
    """V-shaped wing blade rotated by a (bevelled, white leading edges)"""
    ca,sa=np.cos(a),np.sin(a)
    def R(px_,py_): return (x+px_*ca-py_*sa, y+px_*sa+py_*ca)
    poly(cv,[R(-2,0),R(s*0.55,-s),R(s*0.8,-s*0.85),R(s*0.25,-1),R(s*0.25,1),R(s*0.8,s*0.85),R(s*0.55,s),R(-2,0)],imax)

def spin_trail(cv,x,y,r,a,imax=3):
    smear(cv,x,y,r,3.5,a-2.6,a,prog=1)

@reg
def boomerang_blade_throw():
    w,h=152,60; y=32; n=10; F=C(w,h,n)
    sparkle(F[0],10,y,3,4); boomer(F[0],12,y,0.0,2,8)
    xs=[10,16,36,60,86,112,134,140,146,150]
    for i in range(1,n):
        x=xs[i]; yy=y-7*np.sin(i/9*P)
        if i<7:
            boomer(F[i],x,yy,i*1.25,4); spin_trail(F[i],x,yy,12,i*1.25)
            if i>=2: speed_lines(F[i],max(4,x-34),x-12,yy,3,4,i,1)
    star(F[6],134,y-3,5,12,5,0.2,4,jit=0.2,seed=2); sparks(F[6],134,y-3,8,8,18,2,4)
    boomer(F[7],140,y-6,8.9,3); ring(F[7],134,y-3,12,1,2); sparks(F[7],134,y-3,6,12,20,3,3)
    motes(F[8],134,y,3,10,8,4,2); motes(F[9],136,y,2,8,8,5,1)
    return F,(10,32),dict(peak=6,hits=[6],fps=20,anchor_type='left',attach='left edge (x=10 art px) = throwing hand. Hit at 124 art px to the right on f6; play boomerang-blade-return next',
        sfx='spinning whirr rising f1-5, slicing clang f6',fits=['boomerang blades','chakram','thrown wing blades'],
        notes='Arcs slightly upward with a circular spin smear around the blade. Pair with boomerang-blade-return.')

@reg
def boomerang_blade_return():
    w,h=152,60; y=32; F=C(w,h,8)
    xs=[134,120,98,74,50,28,12,10]
    for i in range(7):
        x=xs[i]; yy=y+7*np.sin(i/7*P)
        boomer(F[i],x,yy,-i*1.2,4 if i>0 else 3); spin_trail(F[i],x,yy,12,-i*1.2)
        if i>=1: speed_lines(F[i],x+12,min(148,x+34),yy,3,4,i,1)
    sparkle(F[6],10,y,5,4); ring(F[7],10,y,7,1,3); sparkle(F[7],10,y,2,3)
    return F,(10,32),dict(peak=6,hits=[],catch=6,anchor_type='left',attach='left edge (x=10 art px) = catching hand; starts at the target (x=134)',
        sfx='whirr fading in, light catch snap on f6',fits=['boomerang blades','chakram'],
        notes='Return flight (no damage); catch flash on f6.')

@reg
def longbow_shot():
    w,h=168,40; y=20; n=10; F=C(w,h,n)
    sparkle(F[0],8,y,2,3); line(F[0],6,y-10,6,y+10,2)
    ring(F[1],8,y,5,1,4,sq=1.6); sparkle(F[1],8,y,4,4)
    def arrow(cv,x,i=4,trail=24):
        lens(cv,max(2,x-trail-6),x-8,y,1.6,imax=2)
        line(cv,x-18,y,x,y,i-1,2); line(cv,x-16,y,x-2,y,i); poly(cv,[(x-6,y-4),(x+4,y),(x-6,y+4)],i)
        line(cv,x-18,y-3,x-13,y,3); line(cv,x-18,y+3,x-13,y,3); line(cv,x-20,y-3,x-15,y,2); line(cv,x-20,y+3,x-15,y,2)
    xs=[0,0,30,62,94,126,150]
    for i in range(2,7): arrow(F[i],xs[i],4,26 if i>2 else 18)
    ring(F[2],10,y,8,1,2,sq=1.6)
    star(F[7],154,y,5,10,3,0.3,4,jit=0.2,seed=1); sparks(F[7],154,y,8,6,14,2,4,arc=(1.9,4.4))
    ring(F[8],154,y,10,1,2,sq=1.4); sparks(F[8],154,y,6,10,16,3,3,arc=(1.9,4.4))
    motes(F[9],150,y,3,10,8,4,2)
    return F,(8,20),dict(peak=7,hits=[7],release=1,fps=20,anchor_type='left',attach='left edge (x=8 art px) = bow string / arrow nock. Arrow flies 146 art px (292 game px) and hits on f7; move or crop in code for other distances',
        sfx='string creak f0, twang + release whoosh f1, arrow whistle f2-6, thunk f7',fits=['longbow','shortbow','crossbow bolt'],
        notes='Release flash on f1 (sync.release), arrow travels f2-6, hit star f7.')

@reg
def rifle_shot():
    w,h=184,40; y=20; F=C(w,h,8)
    sparkle(F[0],6,y,2,3)
    star(F[1],8,y,4,10,3,P/4,4,jit=0.1,seed=1,sq=0.8); lens(F[1],6,30,y,4,pt=0.5); line(F[1],8,y,176,y,4); line(F[1],30,y-1,176,y-1,2)
    star(F[1],176,y,5,9,3,0.2,4,jit=0.2,seed=2)
    star(F[2],8,y,4,6,2,0.0,3); line(F[2],60,y,176,y,3); star(F[2],176,y,7,12,4,0.1,4,jit=0.3,seed=3); sparks(F[2],176,y,8,6,14,3,4,arc=(1.9,4.4))
    puff(F[3],12,y-3,5,2,1); line(F[3],120,y,170,y,2); ring(F[3],176,y,10,1,3,sq=1.3); sparks(F[3],176,y,6,12,18,4,3,arc=(1.9,4.4))
    puff(F[4],16,y-6,6,2,2); ring(F[4],176,y,14,1,1,sq=1.3); motes(F[4],172,y,3,10,8,5,3)
    puff(F[5],20,y-9,6,2,3,0.15); motes(F[5],172,y,2,12,10,6,2)
    puff(F[6],22,y-12,6,1,4,0.3)
    puff(F[7],24,y-14,5,1,5,0.5)
    return F,(8,20),dict(peak=1,hits=[1],anchor_type='left',attach='left edge (x=8 art px) = muzzle. Tracer is instant to 168 art px (336 game px); crop the tracer in code for nearer targets and move the impact',
        sfx='bolt clack f0, sharp CRACK f1 with tail echo, ricochet ping f2',fits=['rifle','musket','handgun (scale 0.6)','bayonet rifle'],
        notes='Muzzle star + tracer + impact all peak on f1; muzzle smoke drifts up-right f3-7.')

@reg
def staff_cast():
    w,h=80,80; cx,cy=40,40; F=C(w,h,8)
    sparkle(F[0],cx,cy,2,4); motes(F[0],cx,cy,3,10,10,1,2)
    glyph_circle(F[1],cx,cy,16,0.5,3); disc(F[1],cx,cy,3,4)
    glyph_circle(F[2],cx,cy,20,1.0,3,rot=0.2); disc(F[2],cx,cy,5,4); sparkle(F[2],cx,cy,7,4)
    glyph_circle(F[3],cx,cy,22,1.0,3,rot=0.4); star(F[3],cx,cy,8,18,5,0.2,4,jit=0.2,seed=2); disc(F[3],cx,cy,6,4)
    glyph_circle(F[4],cx,cy,24,1.0,2,rot=0.6); star(F[4],cx,cy,8,12,4,0.5,3,jit=0.3,seed=3); sparks(F[4],cx,cy,10,14,26,2,4)
    glyph_circle(F[5],cx,cy,26,1.0,1,rot=0.8,inner=False); sparks(F[5],cx,cy,8,22,32,3,3); motes(F[5],cx,cy,4,12,12,4,3)
    ring(F[6],cx,cy,28,0.8,1); motes(F[6],cx,cy-6,6,22,20,5,3)
    motes(F[7],cx,cy-10,5,26,20,6,2)
    return F,(40,40),dict(peak=3,hits=[3],anchor_type='center',attach='staff head / orb (caster side). Pair with a projectile or a target impact for the damage',
        sfx='rising hum + chime f0-2, bright magic pop f3, sparkle tail',fits=['staff','wand','quill staff','orb focus'],
        notes='Generic cast flourish at the staff head: rune circle forms, bursts on f3.')

@reg
def syringe_lance_jab():
    w,h=116,48; y=24; F=C(w,h,8)
    sparkle(F[0],30,y,2,4)
    lens(F[1],10,70,y,1.5); line(F[1],60,y,76,y,4)
    lens(F[2],4,104,y,2.5,pt=0.15); line(F[2],70,y,104,y,4); ring(F[2],104,y,3,0.8,3,sq=1.5)
    star(F[3],104,y,4,8,2,0.2,4); lens(F[3],40,104,y,1.6,pt=0.15)
    g=np.random.default_rng(3)
    for k in range(9):
        a=g.uniform(-2.3,2.3); r=g.uniform(4,10); poly(F[3],[(104+r*np.cos(a)-1,y+r*np.sin(a)),(104+r*np.cos(a)+1,y+r*np.sin(a)-2),(104+r*np.cos(a)+2,y+r*np.sin(a)+1)],3)
    for k in range(10):
        a=g.uniform(-2.0,2.0); r=g.uniform(8,16); disc(F[4],104+r*np.cos(a),y+r*np.sin(a),1.6,3)
    ring(F[4],104,y,8,1,2,sq=1.4)
    for k in range(8):
        a=g.uniform(-1.6,1.6); r=g.uniform(12,20); disc(F[5],104+r*np.cos(a),y+r*np.sin(a)+4,1.3,2)
    for k in range(6): F[6].put(96+g.uniform(0,16),y+8+g.uniform(0,10),2)
    for k in range(4): F[7].put(96+g.uniform(0,16),y+14+g.uniform(0,6),1)
    return F,(104,24),dict(peak=2,hits=[2],anchor_type='center',attach='hit point = needle tip (anchor); the needle streak extends left',
        sfx='glass clink f0, thin hiss f1, needle stick + squirt f2-3, drips',fits=['syringe lance','needle rapier','stinger'],
        notes='Needle-thin jab, serum splash on f3, drips fall f5-7. Tint the splash with the serum colour.')

@reg
def lantern_staff_pulse():
    w,h=96,96; cx,cy=48,48; F=C(w,h,8)
    disc(F[0],cx,cy,4,3)
    disc(F[1],cx,cy,7,4); motes(F[1],cx,cy,4,10,10,1,3)
    disc(F[2],cx,cy,10,4); star(F[2],cx,cy,8,18,6,0.0,4,jit=0.15,seed=1); 
    ring(F[3],cx,cy,16,1.6,4); disc(F[3],cx,cy,8,4); star(F[3],cx,cy,8,14,5,P/8,3,jit=0.2,seed=2)
    ring(F[4],cx,cy,24,1.5,3); ring(F[4],cx,cy,14,1,2); disc(F[4],cx,cy,6,3); motes(F[4],cx,cy,6,22,22,3,3)
    ring(F[5],cx,cy,32,1.3,2); ring(F[5],cx,cy,22,1,1); disc(F[5],cx,cy,4,3); motes(F[5],cx,cy-6,6,28,24,4,3)
    ring(F[6],cx,cy,38,1.0,1); motes(F[6],cx,cy-12,7,30,26,5,3)
    motes(F[7],cx,cy-18,6,32,26,6,2)
    return F,(48,48),dict(peak=3,hits=[3],anchor_type='center',attach='lantern centre (caster side) or target centre for a light hit',
        sfx='warm whomp f1-2, soft bell pulse f3, sparkle rise',fits=['lantern staff','censer','light orb'],
        notes='Warm core flare then concentric pulse rings; motes rise. Tint warm gold for healers.')

@reg
def compass_knife_and_map_glyph():
    w,h=96,80; cx,cy=48,40; F=C(w,h,8)
    sparkle(F[0],30,30,2,4)
    smear(F[1],cx-10,cy,20,5,2.2,-0.4,prog=1)
    smear(F[2],cx-10,cy,20,6,2.2,-0.4,prog=1,fade=0.5); 
    for i,(s,imax) in enumerate([(10,3),(16,4),(18,3),(20,2),(22,1)]):
        f=F[i+2]; x0,y0=cx+10,cy
        poly(f,[(x0-s,y0-s*0.75),(x0+s,y0-s*0.75),(x0+s,y0+s*0.75),(x0-s,y0+s*0.75)],1) if i==1 else None
        for k in (-1,0,1):
            line(f,x0-s,y0+k*s*0.5,x0+s,y0+k*s*0.5,max(1,imax-1)); line(f,x0+k*s*0.5,y0-s*0.75,x0+k*s*0.5,y0+s*0.75,max(1,imax-1))
        poly(f,[(x0,y0-s*0.7),(x0+2,y0),(x0,y0+s*0.7),(x0-2,y0)],imax); poly(f,[(x0-s*0.7,y0),(x0,y0-2),(x0+s*0.7,y0),(x0,y0+2)],imax)
        if i<=2: sparkle(f,x0,y0,3+i,4)
    sparks(F[4],cx+10,cy,8,16,26,2,3); sparks(F[5],cx+10,cy,6,22,30,3,2)
    motes(F[6],cx+10,cy,4,26,20,4,2); motes(F[7],cx+10,cy,3,28,22,5,1)
    return F,(58,40),dict(peak=3,hits=[3],anchor_type='center',attach='target centre (the map-grid glyph lands on the target)',
        sfx='small knife flick f1, paper rustle + magic stamp f3, compass tick',fits=['compass knife + map page','cartographer magic','dagger + spell card'],
        notes='Short knife cut, then a map grid with a compass rose stamps onto the target.')

@reg
def war_fan_sweep():
    w,h=96,88; cx,cy=30,52; F=C(w,h,8)
    sparkle(F[0],22,20,2,4)
    for i,(prog,th,fade) in enumerate([(0.5,24,0),(1,30,0),(1,30,0.5),(1,24,0.85)]):
        f=F[i+1]
        smear(f,cx,cy,40,th,-1.6,0.9,prog=prog,fade=fade,rough=0.2 if fade else 0,seed=i)
        for k in range(7):
            a=-1.6+2.5*k/6
            if (k/6)<=prog and (k/6)>=fade*prog: line(f,cx+12*np.cos(a),cy+12*np.sin(a),cx+40*np.cos(a),cy+40*np.sin(a),1)
    speed_lines(F[3],50,94,50,5,20,1,2); speed_lines(F[4],60,94,52,4,22,2,1)
    sparks(F[3],70,56,6,6,14,1,4); motes(F[5],70,56,4,16,14,2,3); motes(F[6],74,56,4,18,16,3,2); motes(F[7],76,56,2,20,16,4,1)
    return F,(66,52),dict(peak=2,hits=[2],anchor_type='center',attach='target centre; the fan opens from the attacker side (left)',
        sfx='fan snap open f1, wide gust whoosh f2, rustle',fits=['war fan','tessen','fan blades','wing gust'],
        notes='Ribbed fan-shaped smear opening on f1-2, gust lines after.')

@reg
def chain_flail_crack():
    w,h=104,88; cx,cy=38,44; F=C(w,h,8)
    for i in range(4):
        a=-P/2+i*1.7; x=cx+26*np.cos(a); y=cy+26*np.sin(a)*0.6
        chain(F[i],[(cx-30,cy+20),(x,y)],5,2 if i<2 else 3)
        disc(F[i],x,y,4,4); smear(F[i],cx,cy,26,4+i,a-2.4,a,prog=1,sq=0.6)
    chain(F[3],[(cx-30,cy+20),(84,44)],5,3); star(F[3],84,44,6,14,4,0.2,4,jit=0.3,seed=1); disc(F[3],84,44,4,4)
    ring(F[4],84,44,12,1.2,3); sparks(F[4],84,44,10,10,20,2,4); chain(F[4],[(cx-30,cy+20),(80,46)],5,2)
    ring(F[5],84,44,17,1,2); sparks(F[5],84,44,8,16,24,3,3); chain(F[5],[(cx-30,cy+20),(70,54)],5,2)
    motes(F[6],84,44,4,16,14,4,3); chain(F[6],[(cx-30,cy+20),(54,64)],5,1)
    motes(F[7],84,44,3,20,16,5,2)
    return F,(84,44),dict(peak=3,hits=[3],anchor_type='center',attach='target centre (the flail head strikes at the anchor); chain runs to the wielder at the lower left',
        sfx='chain whirl loop f0-2, iron CRACK f3, rattle drop',fits=['chain flail','meteor hammer','kusari-fundo'],
        notes='Two whirls then a crack. Add lightning crackle for storm users.')

@reg
def fist_palm_strike():
    w,h=72,72; cx,cy=36,36; F=C(w,h,8)
    sparkle(F[0],22,36,2,3); speed_lines(F[0],2,22,36,3,6,0,1)
    disc(F[1],30,36,5,3); speed_lines(F[1],2,26,36,5,10,1,2)
    disc(F[2],cx,cy,9,4); star(F[2],cx,cy,8,18,6,0.0,4,jit=0.2,seed=1)
    ring(F[3],cx,cy,14,1.6,4); star(F[3],cx,cy,8,12,4,P/8,3,jit=0.3,seed=2); sparks(F[3],cx,cy,8,12,22,2,4)
    ring(F[4],cx,cy,20,1.4,3); ring(F[4],cx,cy,12,1,2); sparks(F[4],cx,cy,8,18,28,3,3)
    ring(F[5],cx,cy,26,1.1,2); motes(F[5],cx,cy,4,20,20,4,3)
    ring(F[6],cx,cy,30,0.9,1); motes(F[6],cx,cy,3,24,24,5,2)
    motes(F[7],cx,cy,2,26,26,6,1)
    return F,(36,36),dict(peak=2,hits=[2],anchor_type='center',attach='target centre',
        sfx='short breath f1, deep palm THUD f2, air ring',fits=['bare fists','palm strike','stone fist','gauntlet punch'],
        notes='Compact burst + two shock rings.')

@reg
def hook_sword_rip():
    w,h=88,84; cx,cy=38,40
    F=melee_arc(w,h,cx,cy,28,10,-2.2,0.8,sq=1.0,impact=(60,52),star_n=4,seed=13)
    for i in (2,3):
        hx=cx+28*np.cos(0.8); hy=cy+28*np.sin(0.8)
        poly(F[i],[(hx+1,hy-2),(hx-12,hy+6),(hx-6,hy-2)],4)
    for i in (4,5): smear(F[i],60,52,10,3,0.0,-2.6,prog=1,fade=0.2*(i-3))
    return F,(56,46),dict(peak=2,hits=[2],anchor_type='center',attach='target centre',
        sfx='hooked swipe f1-2, tearing rip back f4',fits=['hook sword','sickle','kama','hooked blade'],
        notes='Crescent with a hook tip, then a short reverse rip on f4-5.')

def build(names=None):
    out={}
    for name,fn in W.items():
        if names and name not in names: continue
        F,anc,d=fn()
        n=len(F); fps=d.get('fps',16)
        for cv in F: despeckle(cv); cv.clear_edges(1)
        out[name]=(F,anc,d,fps)
    return out
