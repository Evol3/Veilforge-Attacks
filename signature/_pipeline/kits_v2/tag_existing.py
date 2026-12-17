# tag kept (unchanged-art) signature effects with their kit v2 role and the latest rarity, no art/sync change
import sys, json
sys.path.insert(0,'/workspace/fx-kits-v2-work')
from kits_common import *
KEEP={
 ('nyxara-mikazuki','moonfall'):('ultimate','Kept: the violet/white giant moon still matches the revamp (lavender-silver hair, violet dress, crescent sword) and it is still the biggest effect in the library.'),
 ('homura-infernum','dragonwake'):('ultimate','Kept: a fire dragon pillar still matches the revamp (black/red armour, burning crown, dragon arm, flame greatsword).'),
 ('vorr','star-chain'):('ultimate','Kept: blue lightning and iron chain still match the revamp (blue-grey oni, chain flail crackling with lightning).'),
 ('kuroha','mute-hook'):('skill','Kept as her skill (it is her game skill): the pale violet hooked cut still matches the revamp hook-sword and plum/black palette.'),
 ('mizuki','third-tide'):('ultimate','Kept: azure water cuts still match the revamp (bright blue ponytail, rapier).'),
 ('shiden','ash-line'):('skill','Kept as his skill (it is his game skill): yellow-lightning rifle line matches the revamp exactly.'),
 ('kohaku','ribbon-theft'):('skill','Kept as her skill (game skill): red ribbons suit the revamp (orange fox, red/white shrine outfit, red ribbon fans). The green heal orbs are the heal hook.'),
 ('jin-kurogane','rain-cut'):('skill','Kept as his skill (game skill): the X cut in rain suits the revamp twin katanas and straw kasa in the rain.'),
 ('garan','planet-bead'):('skill','Kept as his skill (game skill): green bead mandala matches the revamp orbiting prayer beads.'),
 ('emiri-hisui','jade-tempest-cleave'):('ultimate','Kept: jade crystal cyclone matches the revamp jade crystal greatsword.'),
 ('mao-enka','enka-ranbu'):('ultimate','Kept: magenta flame flower still matches her magenta palette; her new chainsaw cleaver is covered by the basic attack and Redline Rip.'),
 ('hotaru-ame','firefly-rain'):('ultimate','Kept: amber crescent and fireflies match the revamp amber greatsword and gold flame tips.'),
 ('mio-aoba','verdant-tide'):('ultimate','Kept: teal wave matches the revamp teal leaf greatsword.'),
 ('beniko-ran','crimson-phoenix-ascension'):('ultimate','Kept: gold-crimson phoenix matches the revamp scarlet hair, red/gold armour and flamberge.'),
}
for s in sys.argv[1:]:
    for (slug,fid),(role,note) in KEEP.items():
        if slug!=s: continue
        p=SIG+slug+'/'+fid+'/meta.json'; m=json.load(open(p))
        c=common(slug); m['rarity']=c['rarity']; m['rarity_legacy']=c['rarity_legacy']; m['rarity_source']=c['rarity_source']; m['character']=c['character']
        m['element_game']=c['element_game']; m['kit_role']=role; m['kit_v2_review']='2026-12-17 (Forge FX): '+note+' Art, frames, fps and sync unchanged.'
        m.setdefault('layer','front')
        H={'third-tide':'Three quick water slashes (f1,f2,f3), big tide crash (f4), spray tail.','ash-line':'Rifle crack (f0), sizzling tracer (f1-f2), impact pop at the target end (f3), smoke hiss.','ribbon-theft':'Ribbon swish (f1-f2), cinch snap + bell (f3), soft heal shimmer as orbs fly back (f4).','rain-cut':'Rain hiss throughout, two quick draws (f1, f2), bright clash flare (f3).','planet-bead':'Bead hum, warm gong on the mandala (f3), rising heal chime with the light column (f4).'}
        if not m.get('sfx_hint') and fid in H: m['sfx_hint']=H[fid]
        json.dump(m,open(p,'w'),indent=2,ensure_ascii=False); print('tagged',slug,fid,role)
