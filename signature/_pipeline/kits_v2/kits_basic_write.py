# writes signature/<slug>/<slug>-basic-attack from the procedural cells in basic/<revamp id>.npy
import sys, json, os, shutil, numpy as np
sys.path.insert(0,'/workspace/fx-kits-v2-work')
from kits_common import *
from fxpipe import write_effect
from kits_basic import FRAME_MAP, OFF, W, H, body_frames, on_sprite
from PIL import Image
B={ # slug: (weapon shape, hits, sfx, fits note)
 'nyxara-mikazuki':('giant crescent-moon arc from her crescent sword, moon halo, afterimage crescent, star shards, ground ring',[3],'Deep airy whoosh (f2), glassy moon-bell ring on the crescent (f3), shard tinkle (f4).'),
 'homura-infernum':('overhead flame-greatsword cleave arc with gold inner edge, ground fire tongues and embers',[3],'Heavy fire whoosh (f2), blade chop + flame burst (f3), crackling ground fire (f4-f5).'),
 'seraphine-shion':('golden quill-staff ink stroke (S-curve brush), gold glyph tick ring, sage ink drops and petals',[3],'Quill scratch (f1-f2), bright chime + soft thud as the stroke lands (f3), paper flutter.'),
 'vorr':('chain-flail swing: iron links and spiked ball on a storm arc, lightning burst and ground ring on the smash',[3],'Chain rattle whirl (f1-f2), iron slam + thunder crack (f3), electric crackle (f4).'),
 'shirase-kuren':('very long flat odachi crescent (the longest cut in the library), void hairline cracks, crimson petals',[3],'Sheath click (f0), long razor hiss (f1-f2), clean ringing cut (f3), petal scatter.'),
 'renka-kuro':('giant scissors: two blades open from a pivot and snip shut, X flash, red thread cut, magenta flame wisps',[3],'Blade scrape open (f1), SNIP (f3), flame flutter (f4-f5).'),
 'kuroha':('hook-sword reap: crescent with a curled hook tip, silence rings shrinking in first, black feathers',[3],'Sound drains (f0-f1), thin hooked slice with almost no reverb (f3), feather rustle.'),
 'emiri-hisui':('rising jade crystal-greatsword cleave with crystal spikes erupting from the ground',[3],'Crystal hum (f0), heavy upward swing (f2), glassy crunch + spikes (f3), shatter (f5).'),
 'mao-enka':('chainsaw rip: flat horizontal arc with a sawtooth edge and a fountain of sparks',[3,4],'Chainsaw rev (f0-f2), grinding rip (f3-f4), sparks.'),
 'hotaru-ame':('amber greatsword lunge: long tapering flame spear with pierce rings and swirling fireflies',[3],'Firefly twinkle (f0), fire whoosh (f2), pierce pop + ring (f3).'),
 'mio-aoba':('low ground-hugging teal arc from her leaf greatsword, leaves thrown off the sweep',[3],'Rustling wind (f1), low sweeping slice (f2-f3), leaves flutter.'),
 'beniko-ran':('wavy flamberge arc (rippled crescent edge), crimson inner flame, fire petals',[3],'Rippling fire whip (f2), heavy flame slash (f3), crackle.'),
 'mizuki':('rapier thrusts: a feint thrust then a long water lunge with pierce rings, coral sparks and droplets',[2,3],'Light feint swish (f2), sharp water pierce + ring (f3), droplets.'),
 'shiden':('rifle muzzle flash and tracer: small flash on the strike frame, big flash, full-length tracer and target spark on impact, smoke puffs, black feathers',[3],'Bolt click (f1), small crack (f2), big rifle report + electric whine (f3), smoke hiss.'),
 'kohaku':('twin war-fan flurry: two ribbed fans of light snap open with amber arcs, petals, fox fire and bells',[3],'Fan snaps (f1-f2), double fan slash + bell jingle (f3), petal swirl.'),
 'jin-kurogane':('twin katana cross: two fast crossing steel arcs with vermilion edges in constant falling rain',[2,3],'Rain hiss throughout, first draw (f2), second draw + clash spark (f3).'),
 'garan':('orbiting prayer beads drawn into the fist slam: bead streaks, green star burst, gold ring, stone chips',[3],'Stone bead hum (f0-f1), whoosh as beads pull in (f2), deep gong punch (f3), chips.'),
}
def write(slug):
    cid,name,rar,leg,el,rv=CH[slug]
    cells=list(np.load('/workspace/fx-kits-v2-work/basic/%s.npy'%rv))
    fid=slug+'-basic-attack'; out=SIG+slug+'/'+fid
    shape,hits,sfx=B[slug]
    spec=dict(id=fid,skill_name=name+' basic attack',chant=None,category='signature',element=EL[el],pals=[],fps=16,
      anchor='sprite-overlay',attach='Overlay on the fighter, drawn in FRONT of the body. Place the FX cell so its anchor sits on the body cell point (148,196) (feet line, horizontal centre of the 298x201 cast-revamp cell); equivalently the body cell top-left goes at FX pixel (20,24).',
      sync=dict(anticipation=0,peak=3,end=7,hits=hits),sfx_hint=sfx,fits=[name+' basic attack ('+shape+')'],loop=False)
    write_effect(spec,cells,(84,110),out,k=2)
    on_sprite(rv,cells,out+'/preview-on-sprite.gif')
    on_sprite(rv,cells,out+'/preview-on-sprite-light.gif',bg=(232,228,220))
    ex=common(slug)
    ex.update(kit_role='basic-attack',name_source='generic (basic attack, no skill name)',layer='front',
      palette=sorted({k for k in ['moon','lav','fire','gold','champ','sage','storm','cyan','iron','ruby','hush','magenta','jade','nature','amber','teal','wind','crimson','water','coral','volt','feather','smoke','steel','rain','bead','stone']}),
      sync_to_sheet={'sheet':'art/character-designs/cast-revamp/%s/sheet.png'%rv,'repo':GAMEREF,'row':3,'row_index_0based':2,'cell':{'w':298,'h':201},
        'body_frames':['wind-up','strike','impact','recover'],'frame_map':FRAME_MAP,
        'cell_offset':{'x':OFF[0]*2,'y':OFF[1]*2,'note':'FX pixel where the body cell top-left goes'},
        'body_hold_ms':{'0':125,'1':62,'2':125,'3':188},
        'note':'Play the FX at 16 fps and show body frame frame_map[fx_frame] each tick, so the body attack row runs 0,0,1,2,2,3,3,3 (500 ms). FX peak f3 lands on body frame 2 (impact); the strike smear f2 is on body frame 1 (strike).'},
      source='Procedural, drawn in code on the art-pixel grid against the real attack frames (signature/_pipeline/kits_basic.py, fxdraw.py)',
      notes='Weapon shape: '+shape+'. Checked by compositing over the real attack row (preview-on-sprite.gif). Drawn in code, so it is crisp but flatter than the generated sheets. The sprite already has some baked glow on its attack frames; this overlay is shaped to sit with it, not replace it.')
    ex.pop('palette')
    finish_meta(out,ex)
    m=json.load(open(out+'/meta.json')); m['palette']='per-character ramps in signature/_pipeline/fxdraw.py'; json.dump(m,open(out+'/meta.json','w'),indent=2,ensure_ascii=False)
    print(fid,m['frames'],m['cell'],m['anchor'])
if __name__=='__main__':
    for s in sys.argv[1:]: write(s)
