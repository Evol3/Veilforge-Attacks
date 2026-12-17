# Forge FX kits v2: generated key art -> sheets (skills, ultimates, charge-ups)
import sys, json, os, math, numpy as np
sys.path.insert(0,'/workspace/fx-kits-v2-work')
from kits_common import *
from fxpipe import build, write_effect, bbox
G='/workspace/fx-kits-v2-work/gen/'
S=[]  # spec list
def add(slug,fid,gen,pals,fps,role,name,chant,src,sync,anchor='center',attach='',sfx='',fits=None,notes='',post=None,drop=None,change=None,thr=44):
    S.append(dict(slug=slug,id=fid,gen=gen,pals=pals,fps=fps,role=role,skill_name=name,chant=chant,name_source=src,sync=sync,anchor=anchor,attach=attach,sfx_hint=sfx,fits=fits or [],notes=notes,post=post,drop=drop,change=change,thr=thr))
pk=lambda p,h,e=7:{'anticipation':0,'peak':p,'end':e,'hits':h}
TGT='centred on the target'; SELF='caster chest/core (charge-up plays on the caster before the ultimate); draw in front'
# --- LR ---
add('nyxara-mikazuki','crescent-step','nyx-crescent-step',['moon','lav'],14,'skill','Crescent Step','Step once. The moon does the rest.','game (her strike, src/game/data.ts)',pk(3,[3,4]),attach=TGT+' (dash slash)',sfx='Airy whoosh, glassy moon ring as the crescent forms (f3), second shimmer slash (f4), tinkling stars.',notes='Mid-tier skill for the LR. Frames 3-4 are the crescent and its afterimage.')
add('nyxara-mikazuki','moonhunt-eclipse-charge','nyx-eclipse-charge-v2',['moon','lav'],12,'charge-up','Moonhunt Eclipse','Dead moon, open your eye. I name my prey.','invented (named after her banner weapon)',pk(4,[]),attach=SELF+'; plays before Moonfall',sfx='Low void hum rising into a choir-like shimmer, bright glassy chime on the corona flash (f4), soft sparkle tail.',change='2026-12-17 rev 2 (kits v2): refit to the cast revamp look (lavender/silver hair, violet dress): motes spiral into a black eclipse, silver-white corona flash on f4, collapses into a silver crescent. Frames, fps and sync peak (4) unchanged.')
# --- SSR+ (UR tier) ---
add('homura-infernum','ember-throne','homura-ember-throne',['fire','gold','smoke'],12,'skill','Ember Throne','Kneel to the fire, it was a king before me.','game (src/game/data.ts skill)',pk(3,[2,3]),anchor='ground',attach='ground under the target; flame crown rises',sfx='Rune hiss on f1, fire roar as spires burst (f2), crown flare boom (f3), crackling embers.')
add('homura-infernum','ember-crown-charge','homura-ember-crown-charge',['fire','gold'],12,'charge-up','Ember Crown','Crown, wake. Throne, burn.','invented (named after his game passive Ember Crown)',pk(4,[]),attach=SELF+'; plays before Dragonwake',sfx='Rising ember crackle, whooshing spiral, deep fire-bell boom on the crown flash (f4).')
add('seraphine-shion','margin-note','seraphine-margin-note',['champ','sage'],12,'skill','Margin Note','A note in the margin: you survive this page.','game (src/game/data.ts skill)',pk(3,[3]),attach=TGT+' (or an ally when used as a heal/buff)',sfx='Quill scratch (f1-f2), soft chime as the seal closes (f3), paper flutter.')
add('seraphine-shion','unwritten-end','seraphine-unwritten-end-v2',['champ','sage'],12,'ultimate','Unwritten End','This ending was never written. I strike it out.','game (ult, src/game/kits.ts)',pk(3,[3]),attach=TGT,sfx='Quill scratch drawing a circle, heavy gold slash and bell strike as it is crossed out (f3), pages bursting, soft flutter.',change='2026-12-17 rev 2 (kits v2): repainted for the cast revamp (pale champagne-gold hair, ivory/sage robes, golden quill staff): gold script sigil with sage ink, crossed out by a white-gold stroke on f3, then pages and petals. Was violet/pink ink. Frames, fps and sync unchanged.')
add('seraphine-shion','golden-quill-charge','seraphine-quill-charge',['champ','sage'],12,'charge-up','Golden Quill','Ink, gather. The last line is mine.','invented',pk(4,[]),attach=SELF+'; plays before Unwritten End',sfx='Whispering page swirl, rising chime, bright bell on f4.')
def fade_top(cells,rows=10):
    out=[]
    for c in cells:
        c=c.copy(); a=c[...,3]>0; ys=np.where(a.any(1))[0]
        if len(ys):
            y0=ys.min()
            for k in range(rows):
                y=y0+k; keep=(k+1)/(rows+1)
                if y<c.shape[0]:
                    from fxdraw import BAYER
                    b=np.tile(BAYER,(1,c.shape[1]//4+1))[y%4,:c.shape[1]]
                    c[y,b>=keep,3]=0
        out.append(c)
    return out
add('vorr','bargain-lash','vorr-bargain-lash',['iron','storm','cyan'],14,'skill','Bargain Lash','The debt is due. I came to collect it with iron.','invented (from his game passive The Bargain)',pk(3,[3,4]),anchor='ground',attach='ground under the target (flail smashes down)',sfx='Chain rattle whirl (f1-f2), crushing iron slam + thunder crack (f3), electric ground crackle (f4).',post=fade_top,notes='Chain top fades out (ordered dither) instead of being cut by the cell.')
add('vorr','storm-oni-charge','vorr-storm-oni-charge',['storm','iron','ruby'],12,'charge-up','Storm Oni','Horns up. Storm, sign the contract.','invented',pk(4,[]),attach=SELF+'; plays before Star Chain',sfx='Chain clinks pulled inward, rising electric whine, thunder clap with an oni roar on f4.')
add('shirase-kuren','white-rapids-draw','shirase-white-rapids',['ruby','hush'],16,'skill','White Rapids Draw','One breath. One draw. The river is already red.','invented (Shirase = white rapids)',pk(3,[2,3]),attach=TGT+' (long horizontal iaido cut)',sfx='Sheath click (f0), razor hiss (f2), sharp ring + slice (f3), petal scatter.')
add('shirase-kuren','crimson-requiem','shirase-crimson-requiem-v2',['ruby','hush'],16,'ultimate','Crimson Requiem','Crimson lotus, bloom on the edge of my blade. Requiem.','invented',pk(3,[2,3,4]),attach=TGT,sfx='Void crack hum (f1), huge odachi whoosh (f2), white-hot slash ring (f3), second crossing slash + petal burst (f4).',change='2026-12-17 rev 2 (kits v2): rebuilt for the cast revamp (extremely long crimson odachi, white streak, crimson/white): a giant crescent from the long blade over black void cracks, a crossing second cut and crimson lotus petals. Was a red starburst. SYNC CHANGED: hits [1,2,3] -> [2,3,4] (peak 3 unchanged).')
add('shirase-kuren','crimson-lotus-charge','shirase-lotus-charge',['ruby','hush'],12,'charge-up','Crimson Lotus','Lotus, open. Blade, remember.','invented (Kuren = crimson lotus)',pk(4,[]),attach=SELF+'; plays before Crimson Requiem',sfx='Petal swirl, low void breath, single bright blade ring on f4.')
add('renka-kuro','red-thread-snip','renka-red-thread',['magenta','ruby','iron'],14,'skill','Red Thread Snip','Fate tied us? Then fate can be cut.','invented',pk(3,[3]),attach=TGT,sfx='Thread twang (f0), scissor blades opening scrape (f1), loud SNIP + flame burst (f3-f4).')
add('renka-kuro','ruby-lotus-severance','renka-scissor-lotus-v2',['magenta','ruby','iron'],14,'ultimate','Ruby Lotus Severance','Two blades, one flower. Bloom and be severed.','invented',pk(3,[2,3,4]),attach=TGT,sfx='Blades unlocking, twin flame swooshes (f2), cross SNIP flash (f3), lotus fire bloom (f4).',change='2026-12-17 rev 2 (kits v2): rebuilt for the cast revamp (giant scissor blades that split into two swords, magenta flame wisps, long black hime hair): crossed silver blades split into two flame arcs, meet in an X and bloom a magenta flame lotus. Was a red/gold lotus burst. Frames, fps and sync unchanged.')
add('renka-kuro','scarlet-wisp-charge','renka-wisp-charge',['magenta'],12,'charge-up','Scarlet Wisp','Hair of flame, gather. Blades, wake.','invented',pk(4,[]),attach=SELF+'; plays before Ruby Lotus Severance',sfx='Fluttering flame wisps, rising sizzle, metallic X ring on f4.')
add('kuroha','quiet-gate','kuroha-quiet-gate',['hush','lav'],12,'ultimate','Quiet Gate','Hush. The gate opens only for the silent.','invented (from her game title The Quiet Gate)',pk(4,[4,5]),attach=TGT,sfx='Sound drains away (f0-f1, reverse swell), thin rift crack (f2), deep silent thump as the gate opens (f3), one sharp hooked slash (f4), feathers.')
add('kuroha','hush-charge','kuroha-hush-charge',['hush','lav'],12,'charge-up','Hush','...','invented',pk(4,[]),attach=SELF+'; plays before Quiet Gate (she is SSR+ now)',sfx='Room sound sucked inward, near silence, a single tiny metallic tick on f4.')
# --- SSR ---
add('mizuki','coral-waltz','mizuki-coral-waltz',['water','coral'],16,'skill','Coral Waltz','One, two, three. Riposte.','game (src/game/data.ts skill)',pk(3,[1,2,3]),attach=TGT,sfx='Three quick water pierces (f1,f2,f3), splash on the riposte (f4).')
add('emiri-hisui','jade-spire-break','emiri-jade-spire',['jade'],14,'skill','Jade Spire Break','Hisui, rise. Break the ground and everything on it.','invented',pk(3,[2,3]),anchor='ground',attach='ground under the target',sfx='Ground crack (f1), crystal eruption crunch (f2-f3), glassy shatter (f4).')
add('mao-enka','redline-rip','mao-redline-rip-v2',['magenta','fire'],16,'skill','Redline Rip','Rev it to the red line!','invented',pk(3,[2,3]),attach=TGT,sfx='Chainsaw rev (f0-f1), grinding rip (f2-f3), spark spray.')
add('hotaru-ame','hotarubi-lunge','hotaru-hotarubi-lunge',['amber'],14,'skill','Hotarubi Lunge','Fireflies, show me the way through.','invented (hotarubi = firefly light)',pk(3,[3]),attach='front of the caster, pointing at the target',sfx='Soft firefly twinkles, fire whoosh lunge (f2), bright pierce pop (f3).')
add('mio-aoba','leafblade-gale','mio-leafblade-gale',['teal','jade'],14,'skill','Leafblade Gale','Green leaves, sharpen. Wind, carry them.','invented (Aoba = green leaves)',pk(3,[2,3,4]),attach=TGT,sfx='Rustling wind spin-up, slicing leaf whirls (f2-f4), gust release.')
add('beniko-ran','flamberge-wave','beniko-flamberge-wave',['fire','crimson','gold'],12,'skill','Flamberge Wave','Ripple, crimson blade. Drown them in fire.','invented',pk(3,[3]),anchor='ground',attach='ground in front of the target; the wave rolls forward',sfx='Fire whip rising (f1-f2), big wave roar (f3), crackling petals.')
add('shiden','thunder-raven','shiden-thunder-raven',['volt','feather','smoke'],14,'ultimate','Thunder Raven','Feathered barrel, one shot. Fly, raven.','invented (from his game title The Feathered Barrel)',pk(3,[3,4]),attach=TGT+' (or left-anchored from the muzzle)',sfx='Rifle crack (f0), tracer whine (f1), raven screech + thunder (f2-f3), explosion (f4), falling feathers.')
add('kohaku','nine-ribbon-dance','kohaku-nine-ribbon',['crimson','amber','champ'],12,'ultimate','Nine-Ribbon Dance','Nine ribbons, nine tails. I will take the ending.','invented (from her game title Nine-Ribbon Thief)',pk(3,[3,4]),attach=TGT,sfx='Fox fire puff, ribbon swishes building (f1-f2), fan snap + bell chime (f3), ribbon whip-out (f4).')
def vignette(cells):
    out=[]
    for c in cells:
        c=c.copy(); h,w=c.shape[:2]; yy,xx=np.mgrid[0:h,0:w]
        d=np.hypot((xx-w/2)/(w/2),(yy-h/2)/(h/2))
        from fxdraw import BAYER
        b=np.tile(BAYER,(h//4+1,w//4+1))[:h,:w]
        keep=np.clip((1.0-d)/0.35,0,1)
        c[(b>=keep),3]=0; out.append(c)
    return out
add('jin-kurogane','thousand-rain-draw','jin-thousand-rain',['rain','steel','fire'],16,'ultimate','Thousand Rain Draw','The rain has not stopped. Neither have I.','invented',pk(3,[1,2,3,4]),attach=TGT,sfx='Rain hiss throughout, flurry of thin cuts (f1-f2), huge X slash (f3), droplets shatter (f4).',post=vignette,notes='Rain block edges are dissolved with an elliptical ordered-dither vignette so the rain does not read as a rectangle.')
add('garan','orbit-of-worlds','garan-orbit-worlds',['bead','gold','stone'],12,'ultimate','Orbit of Worlds','Small worlds, I carried you. Now heal, and strike.','invented (from his lore: the beads are small worlds)',pk(3,[3,4]),attach=TGT+' (or centred on Garan as a heal)',sfx='Stone bead hum orbiting (f1-f2), whoosh (f2), deep temple gong slam (f3), shockwave + chime (f4).')
def run(spec):
    s=dict(spec); s['src']=G+s['gen']+'.jpg'; s['rows']=2; s['cols']=4; s.setdefault('period',4.0)
    s['category']='signature'; s['element']=EL[CH[s['slug']][4]]
    cells,anc,p,R=build(s)
    if s.get('post'): cells=s['post'](cells)
    if s.get('drop'): cells=[c for i,c in enumerate(cells) if i not in s['drop']]
    pkf=s['sync'].get('peak',0); b=bbox(cells[pkf][...,3]>0)
    cx=int((b[0]+b[2])//2); cy=int((b[1]+b[3])//2)
    anc=(cx,int(b[3])-1) if s['anchor']=='ground' else (cx,cy)
    out=SIG+s['slug']+'/'+s['id']
    import subprocess
    rel=out.replace(REPO,'')+'/meta.json'
    gp=subprocess.run(['git','-C',REPO,'show','HEAD:'+rel],capture_output=True,text=True)
    old=json.loads(gp.stdout) if gp.returncode==0 else None
    s['source']='GenerateImage key art (kits v2) -> grid-snap, palette-snap, cleanup (study/pipeline/fxpipe.py via signature/_pipeline/kits_gen.py)'
    write_effect(s,cells,anc,out,k=2)
    ex=common(s['slug']); ex.update(kit_role=s['role'],name_source=s['name_source'],source=s['source'],layer='front' if s['role']!='charge-up' else 'front')
    ex['notes']=(s['notes']+' ' if s['notes'] else '')+('Game skill name.' if s['name_source'].startswith('game') else 'Invented name and chant (the game has no name for this yet).')+' Chant invented.'
    if s.get('change'): ex['_change']=s['change']
    m=finish_meta(out,ex,old)
    n=m['frames']; pkk=m['sync']['peak']
    print(s['slug'],s['id'],'frames',n,'cell1x',m['cell_1x'],'peak',pkk,'px',[int((c[...,3]>0).sum()) for c in cells])
if __name__=='__main__':
    want=set(sys.argv[1:])
    for s in S:
        if not want or s['slug'] in want or s['id'] in want: run(s)
