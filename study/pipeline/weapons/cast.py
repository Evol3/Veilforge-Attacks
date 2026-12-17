# Forge FX: per-character config + basic-attack builder for the 18 other revamped characters (2026-12-17)
import sys, json, os
sys.path.insert(0,'/workspace/Veilforge-Attacks/study/pipeline/weapons')
from weapons import *
GREF='/workspace/Veilforgev2-ref2'
CAST_DIR='art/character-designs/cast-revamp'
R_SMOKE=to_ramp(['#2a2630','#5e5a64','#9a96a0','#c8c4cc','#e8e4ec'])
TRACK='docs/casting/roster-tracker.md (17 Dec 2026)'
# slug, cast folder, name, unit id, rarity, element (fx), game element, role, weapon base, ramp, accent ramp, contact (sheet px, at the peak sheet frame), weapon text
CH=[
 dict(slug='aoi-ren',cid='aoi',name='Aoi Ren',uid='aoi',rarity='R',el='fire',gel='flame',role='Duelist',base='katana-slash',
      ramp=['#2a0a1a','#8a1428','#d8283c','#ff9a8a','#fff4f0'],acc=['#14143a','#2a2a8a','#4a5ae0','#a8b8ff','#ffffff'],weapon='katana with a red academy tassel'),
 dict(slug='kairi',cid='brine',name='Kairi',uid='brine',rarity='SR',el='water',gel='tide',role='Vanguard',base='anchor-chain-slam',
      ramp=['#062a2a','#0e6a6a','#1fb8a8','#7ff0dc','#e8fff8'],acc=['#1a1410','#4a3a2a','#8a7a64','#c8b89a','#f0e8d8'],weapon='giant iron ship anchor on a chain'),
 dict(slug='kaien',cid='dren',name='Kaien',uid='dren',rarity='SSR',el='water',gel='tide',role='Vanguard',base='harpoon-chain-throw',
      ramp=['#082a2a','#146a5a','#2fae90','#9cf0d0','#f0fff8'],acc=['#0a1f4a','#1a4fa0','#2f8fe0','#7fd8ff','#e0faff'],weapon='huge chain-needle harpoon spear on a chain'),
 dict(slug='seiran',cid='ivyne',name='Seiran',uid='ivyne',rarity='SR',el='void',gel='void',role='Warden',base='syringe-lance-jab',
      ramp=['#1a0a24','#4a1a5a','#8a4aa0','#d8b8e8','#fbf4ff'],acc=['#0f2a0a','#2f7a1a','#5fc83a','#b8ff70','#f4ffe0'],weapon='long syringe lance with glowing green serum'),
 dict(slug='tsubame',cid='pell',name='Tsubame',uid='pell',rarity='R',el='wind',gel='storm',role='Skirmisher',base='boomerang-blade-throw',
      ramp=['#0e2a4a','#2a6ab0','#6ab8f0','#c8ecff','#ffffff'],acc=['#2a1a10','#6a4a2a','#a8804a','#e0c8a0','#fff8ec'],weapon='two curved wing-shaped boomerang blades'),
 dict(slug='tetsu',cid='puck',name='Tetsu',uid='puck',rarity='SR',el='fire',gel='flame',role='Vanguard',base='hammer-smash-steam',
      ramp=['#2a1406','#7a4a14','#d0901c','#ffd070','#fff8e0'],acc=None,weapon='huge steam hammer / giant wrench'),
 dict(slug='toma-arata',cid='toma',name='Toma Arata',uid='toma',rarity='R',el='lightning',gel='storm',role='Skirmisher',base='compass-knife-and-map-glyph',
      ramp=['#0a1440','#1f3fa0','#3f7fe8','#a8d0ff','#fffbe8'],acc=['#3a2408','#8a5a14','#d8a030','#ffe090','#fffbe8'],weapon='compass knife + glowing map page'),
 dict(slug='akari',cid='wynn',name='Akari',uid='wynn',rarity='SR',el='light',gel='bloom',role='Warden',base='lantern-staff-pulse',
      ramp=['#4a2a0c','#9a6418','#e0a020','#ffd84a','#fffdf0'],acc=['#0f2a14','#1f6a2a','#4fb83f','#b0e860','#f0ffc8'],weapon='tall staff with a glowing paper lantern'),
 dict(slug='fuyuka',cid='ylva',name='Fuyuka',uid='ylva',rarity='SR',el='ice',gel='tide',role='Marksman',base='longbow-shot',
      ramp=['#10234a','#1f5fa8','#3fa8e8','#9fe6ff','#e8fcff'],acc=['#2a2418','#6a5a40','#b8a888','#ece4d4','#ffffff'],weapon='antler longbow with frost-tipped arrows'),
 dict(slug='gin-nekomata',cid='gin-nekomata',name='Gin Nekomata',uid='W16',rarity='SR',el='void',gel='void',role='Bulwark',base='claw-rake',
      ramp=['#120c1a','#3a2e4a','#7a6a8a','#c8c0d4','#ffffff'],acc=['#0e0618','#5a1f8a','#9a4fe0','#d0a0ff','#f4e8ff'],weapon='claw gauntlets + big rough cleaver'),
 dict(slug='himari-rosa',cid='himari-rosa',name='Himari Rosa',uid='W08',rarity='SR',el='nature',gel='bloom',role='Bulwark',base='greatsword-cleave',
      ramp=['#3a0a24','#a83a6a','#f080b0','#ffd0e4','#fffaf6'],acc=['#5a3410','#b8741c','#f0b030','#ffe070','#fffbe0'],weapon='white winged greatsword'),
 dict(slug='hinata-ori',cid='hinata-ori',name='Hinata Ori',uid='W02',rarity='R',el='nature',gel='bloom',role='Bulwark',base='tower-shield-bash',
      ramp=['#2a1a06','#7a5a1a','#c89a2a','#f8d860','#fffbe0'],acc=['#14240a','#3a5a14','#7a9a2a','#c0d860','#f4ffd0'],weapon='bronze tower shield (sunflower crest) + short sword'),
 dict(slug='kotone-kin',cid='kotone-kin',name='Kotone Kin',uid='W06',rarity='SR',el='fire',gel='flame',role='Duelist',base='broadsword-and-buckler',
      ramp=['#5a3410','#b8741c','#f0b030','#ffe070','#fffbe0'],acc=['#1a1240','#3b2f9a','#7a6cf0','#ffe14a','#fffbe0'],weapon='golden broadsword + small round gold buckler'),
 dict(slug='shizuku-rei',cid='shizuku-rei',name='Shizuku Rei',uid='W09',rarity='SR',el='water',gel='tide',role='Bulwark',base='whip-sword-lash',
      ramp=['#0a1f4a','#1a4fa0','#2f8fe0','#7fd8ff','#e0faff'],acc=['#1a2440','#4a5a80','#9aa8c8','#dce4f4','#ffffff'],weapon='segmented water-whip sword'),
 dict(slug='sora-ao',cid='sora-ao',name='Sora Ao',uid='W15',rarity='SR',el='lightning',gel='storm',role='Duelist',base='lance-charge',
      ramp=['#101a4a','#2a4ab8','#6a8af0','#c8d8ff','#ffffff'],acc=['#1a1240','#3b2f9a','#7a6cf0','#ffe14a','#fffbe0'],weapon='long double-edged lance-sword'),
 dict(slug='sumire-hai',cid='sumire-hai',name='Sumire Hai',uid='W12',rarity='R',el='water',gel='tide',role='Warden',base='scythe-reap',
      ramp=['#1e1a2a','#4a4060','#8a78b0','#d0c4ec','#f8f4ff'],acc=['#2a2630','#4a4450','#7a7480','#a8a2ac','#e0dce4'],weapon='scythe-sword with a curved blade'),
 dict(slug='suzume-kogane',cid='suzume-kogane',name='Suzume Kogane',uid='W01',rarity='SR',el='lightning',gel='storm',role='Vanguard',base='dual-blade-flurry',
      ramp=['#2a1206','#7a3a14','#c8702a','#f8b878','#fff4e8'],acc=['#3b0f1a','#8e2a1c','#e0461c','#ffd23f','#fff8e0'],weapon='two short heavy falchions'),
 dict(slug='yoru-shiro',cid='yoru-shiro',name='Yoru Shiro',uid='W07',rarity='SR',el='lightning',gel='storm',role='Vanguard',base='greatsword-cleave',
      ramp=['#0a0e24','#1e2a5a','#4a5a9a','#b8c4e8','#ffffff'],acc=['#0e0618','#5a1f8a','#9a4fe0','#d0a0ff','#f4e8ff'],weapon='black bastard sword engraved with a silver moon'),
]
BY={c['slug']:c for c in CH}

def overlay(c,F,anc,d):
    """character accents painted on separate canvases with the accent ramp; returns list of Canvas (or None)"""
    s=c['slug']; n=len(F); O=[Canvas(F[0].w,F[0].h) for _ in range(n)]; ax,ay=anc; pk=d['peak']; g=np.random.default_rng(len(s))
    def after(i): return i-pk
    if s=='aoi-ren':      # indigo tassel streak + academy 5-point crest on impact
        for i in (2,3): line(O[i],ax-30,ay+14,ax-6,ay+4,3); line(O[i],ax-30,ay+15,ax-6,ay+5,2)
        star(O[3],ax+16,ay-4,5,7,3,0,4); sparkle(O[4],ax+18,ay-10,3,3)
    elif s=='kairi':      # water splash ring + foam behind the shockwave
        for i in range(5,9):
            k=i-5; ring(O[i],ax,ay-2,18+k*7,1.2,3-min(2,k//2),sq=0.3)
            for j in range(6):
                a=np.pi+(j+0.5)*np.pi/6; r=12+k*6; disc(O[i],ax+r*np.cos(a)*1.4,ay-4+r*np.sin(a)*0.9-k*2,2.2-0.3*k,3)
    elif s=='kaien':      # spray along the chain + water burst on hit
        for i in range(2,6): motes(O[i],70,24,6,50,6,i,3)
        for i,k in ((5,0),(6,1),(7,2)):
            for j in range(8):
                a=-np.pi/2+(j-3.5)*0.4; r=8+k*6; disc(O[i],134+r*np.cos(a),24+r*np.sin(a)+k*3,2.0-0.4*k,3)
    elif s=='seiran':     # serum splash in toxic green, drips
        for i in range(3,8):
            k=i-3
            for j in range(9-k):
                a=g.uniform(-2.2,2.2); r=4+k*4+g.uniform(0,5); disc(O[i],ax+r*np.cos(a),ay+r*np.sin(a)+k*2,1.8-0.2*k,3 if k<2 else 2)
        ring(O[2],ax,ay,4,1,4)
    elif s=='tsubame':    # feathers drifting behind the blade + hit feathers
        for i in range(2,9):
            for j in range(2 if i<6 else 4):
                x=g.uniform(20,140); y=g.uniform(14,48); poly(O[i],[(x,y),(x+5,y-2),(x+7,y),(x+2,y+2)],3)
    elif s=='tetsu':      # handled in build (grey steam + brass gear sparks)
        pass
    elif s=='toma-arata': # ochre route line + pin
        for i in range(2,7):
            for x in range(8,int(ax),6): line(O[i],x,ay+8,x+3,ay+8,3 if i<5 else 2)
            poly(O[i],[(ax-3,ay-12),(ax+3,ay-12),(ax,ay-4)],4); disc(O[i],ax,ay-13,2.5,4)
    elif s=='akari':      # green-gold petal motes rising (Mender)
        for i in range(3,8): motes(O[i],ax,ay-8-i*3,6,26,18,i,4)
    elif s=='fuyuka':     # antler-branch ice burst at the hit + frost trail
        for i in range(3,7): motes(O[i],40+i*18,20,4,14,4,i,4)
        for i,k in ((7,0),(8,1)):
            for a in (-2.4,-1.9,2.4,1.9):
                x0,y0=154,20; x1=x0+np.cos(a)*(10+k*4); y1=y0+np.sin(a)*(10+k*4)
                line(O[i],x0,y0,x1,y1,4-k); line(O[i],(x0+x1)/2,(y0+y1)/2,(x0+x1)/2+np.cos(a+0.7)*5,(y0+y1)/2+np.sin(a+0.7)*5,3-k)
    elif s=='gin-nekomata': # violet cat-eye glint + shadow claw echo
        for i in (1,2): poly(O[i],[(ax-24,ay-22),(ax-18,ay-25),(ax-12,ay-22),(ax-18,ay-19)],4)
        for i in (3,4):
            for o in (-9,0,9): line(O[i],ax-20+o,ay+14+o,ax+8+o,ay-14+o,3 if i==3 else 2)
    elif s=='himari-rosa': # gold feathers + pink petals scattering from the cleave
        for i in range(3,8):
            for j in range(3+i):
                x=ax+g.uniform(-34,30); y=ay+g.uniform(-34,30)+(i-3)*2
                if j%2: poly(O[i],[(x,y),(x+6,y-3),(x+8,y-1),(x+2,y+1)],3)
                else: disc(O[i],x,y,1.6,4)
    elif s=='hinata-ori': # sunflower petal ring on impact
        for i,k in ((3,0),(4,1),(5,2),(6,3)):
            for j in range(10):
                a=j*TAU/10+k*0.15; r=12+k*6
                x=ax+r*np.cos(a); y=ay+r*np.sin(a)*1.2
                poly(O[i],[(x,y),(x+np.cos(a)*5,y+np.sin(a)*6),(x+np.cos(a+0.5)*2,y+np.sin(a+0.5)*2)],4-min(k,2))
    elif s=='kotone-kin': # ember flames along the swipe + sun rays from the buckler
        for i in (2,3): motes(O[i],ax-14,ay-6,10,22,14,i,4)
        for i in (4,5):
            for j in range(8):
                a=j*TAU/8; line(O[i],ax+np.cos(a)*(16+i*2),ay+np.sin(a)*(16+i*2),ax+np.cos(a)*(22+i*3),ay+np.sin(a)*(22+i*3),4 if i==4 else 3)
    elif s=='shizuku-rei': # silver droplets + splash crown at the crack
        for i in range(2,9): motes(O[i],70,34,5,60,12,i,4)
        for i,k in ((5,0),(6,1),(7,2)):
            for j in range(7):
                a=-np.pi+(j+0.5)*np.pi/7; r=8+k*5; disc(O[i],136+r*np.cos(a),34+r*np.sin(a)*1.3,1.8-0.3*k,4)
    elif s=='sora-ao':    # yellow lightning crackle around the rush cone
        for i in (2,3,4):
            for j in range(3):
                x=g.uniform(40,110); y=30+g.uniform(-14,14); pts=[(x,y)]
                for k in range(4): pts.append((pts[-1][0]+g.uniform(3,7),pts[-1][1]+g.uniform(-4,4)))
                for a_,b_ in zip(pts[:-1],pts[1:]): line(O[i],a_[0],a_[1],b_[0],b_[1],4)
    elif s=='sumire-hai': # ash flecks + violet flower petals
        for i in range(2,8):
            for j in range(5):
                x=ax+g.uniform(-40,30); y=ay+g.uniform(-30,30)+i*2
                if j%2: O[i].put(x,y,3)
                else: poly(O[i],[(x,y-2),(x+2,y),(x,y+2),(x-2,y)],4)
    elif s=='suzume-kogane': # copper feathers + small bolts on each hit
        for i in (2,4,6):
            x0,y0=ax+g.uniform(-6,6),ay+g.uniform(-6,6)
            pts=[(x0,y0-16)]
            for k in range(4): pts.append((pts[-1][0]+g.uniform(-4,4),pts[-1][1]+8))
            for a_,b_ in zip(pts[:-1],pts[1:]): line(O[i],a_[0],a_[1],b_[0],b_[1],4)
        for i in range(7,10):
            for j in range(3): x=ax+g.uniform(-26,26); y=ay+g.uniform(-20,20); poly(O[i],[(x,y),(x+5,y-2),(x+7,y),(x+2,y+2)],3)
    elif s=='yoru-shiro': # silver crescent glints + thin violet bolt on the cleave
        for i in (3,4):
            ring(O[i],ax+10,ay-24,6,1.0,4,arc=(0.6,3.8)); 
        for i in (3,):
            pts=[(ax-30,ay-34)]
            for k in range(6): pts.append((pts[-1][0]+9,pts[-1][1]+g.uniform(2,9)))
            for a_,b_ in zip(pts[:-1],pts[1:]): line(O[i],a_[0],a_[1],b_[0],b_[1],3)
    return O

def comp(base,over):
    out=base.copy(); m=over[...,3]>0; out[m]=over[m]; return out

def build_basic(c):
    B=build([c['base']]); F,anc,d,fps=B[c['base']]
    ramp=to_ramp(c['ramp'])
    O=overlay(c,F,anc,d)
    cells=[]
    for i,cv in enumerate(F):
        base=cv.render(ramp)
        if c['acc'] and O[i] is not None:
            despeckle(O[i]); O[i].clear_edges(1); base=comp(base,O[i].render(to_ramp(c['acc'])))
        cells.append(base)
    if c['slug']=='tetsu':
        # re-render the steam in a grey smoke ramp (the brass ramp would turn it orange) + brass gear sparks
        S=[Canvas(F[0].w,F[0].h) for _ in F]; gx,gy=anc
        for i,(r_,dy,h_) in enumerate([(9,10,0),(11,16,0),(12,24,0.12),(11,32,0.4)]):
            k=i+4
            puff(S[k],gx-22-i*4,gy-dy,r_,3,10+i,h_); puff(S[k],gx+22+i*3,gy-dy-2,r_,3,20+i,h_); puff(S[k],gx,gy-dy-10,r_-2,3,30+i,h_)
        for k in range(4,8):
            F[k].a[F[k].a<=2]=-1; cells[k]=F[k].render(ramp)
            # keep brass pixels, drop the base's own puffs (indices 0-2 below the impact line), then lay grey steam under the sparks
            sm=S[k].render(R_SMOKE); base=cells[k]
            m=sm[...,3]>0; base[m]=sm[m]
            sp=Canvas(F[0].w,F[0].h); sparks(sp,gx,gy-12,8,14+k*3,22+k*3,k,4,arc=(-np.pi,0)); base=comp(base,sp.render(ramp)); cells[k]=base
    return cells,anc,d,fps
