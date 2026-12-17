import sys, json, glob, subprocess
sys.path.insert(0,'/workspace/fx-kits-v2-work')
import commit as C
from kits_common import CH, SIG
Q='\x60'
order=['nyxara-mikazuki','homura-infernum','seraphine-shion','vorr','shirase-kuren','renka-kuro','kuroha','mizuki','shiden','kohaku','jin-kurogane','garan','emiri-hisui','mao-enka','hotaru-ame','mio-aoba','beniko-ran']
LOOK={
 'nyxara':('floor-length silver-white/lavender hair, crescent hairpin, black-silver moon-knight armour, violet','long curved crescent-moon sword, violet edge'),
 'kael':('spiky black hair with ember tips, gold horned crown, red/gold/black royal armour, ember cape, dragon arm','flame greatsword (right hand)'),
 'seraphine':('pale champagne-gold hime hair, round gold glasses, white/gold archivist robes with sage ink trim','tall golden quill-pen staff'),
 'vorr':('wild white mane, red oni horns, grey-blue skin, storm-blue hakama, broken chains','iron chain flail crackling with lightning'),
 'shirase-kuren':('very long black hair with a white streak, white/crimson open-back armour dress, red eyes','extremely long crimson odachi'),
 'renka-kuro':('very long glossy black hime-cut hair with magenta flame wisps, black/gold dress','giant scissor blades that split into two swords'),
 'sable':('black asymmetric bob, one eye stitched with violet thread, plum/black assassin outfit, torn cape','single large black hook-sword'),
 'mira':('long wavy azure-blue side ponytail, white/navy naval officer coat, gold epaulettes','slim silver rapier with coral guard'),
 'rook':('shaggy ash-grey hair, raven-feather mantle, gunmetal coat, yellow lightning, scarf mask','very long antique rifle with bayonet'),
 'lunette':('long amber-gold hair, fox ears, nine tails with red ribbons, red/white shrine-dancer outfit, bells','two red ribbon war fans with blade edges'),
 'jin':('long black high ponytail, straw kasa with rain veil, charcoal kimono, vermilion haori, rain','two katanas'),
 'halden':('bald, cracked grey temple-stone skin with green cracks, moss-green/gold monk robes','stone fists + orbiting giant prayer beads'),
 'emiri-hisui':('bright orange twin braids, emerald crop-top armour, jade jewellery','giant glowing jade crystal greatsword'),
 'mao-enka':('spiky magenta hair, black/magenta rocker armour, fishnets, flame decals','huge serrated chainsaw-tooth cleaver sword'),
 'hotaru-ame':('auburn curly high ponytail with golden flame tips, black/mustard short coat','glowing amber greatsword'),
 'mio-aoba':('mint-green shoulder hair, black crop top, teal armour plates, leaf motifs','teal leaf-shaped greatsword'),
 'beniko-ran':('very long scarlet hair, gold/red armour bikini-plate, long red cape, gold tiara','wavy flame-shaped flamberge'),
}
roleo={'basic-attack':0,'skill':1,'charge-up':2,'ultimate':3}
def c(x): return Q+x+Q
def metas(s):
    ms=[json.load(open(p)) for p in glob.glob(SIG+s+'/*/meta.json')]
    return sorted([m for m in ms if m.get('kit_role')],key=lambda m:roleo[m['kit_role']])
def srcshort(m):
    if m['kit_role']=='basic-attack': return '-'
    return 'game' if m.get('name_source','').startswith('game') else 'invented'
def state(m):
    if m.get('kit_version')==2 and m.get('revision',1)>=2: return 'redone (rev %d)'%m['revision']
    if m.get('kit_version')==2: return 'new'
    return 'kept'
R=[]
R.append('# Signature FX roster (LR / SSR+ / SSR)\n')
R.append('Character kits for Veilforge\'s top rarities, matched to Gamer\'s cast revamp. Each effect lives in %s with the schema in [study/meta-schema.md](../study/meta-schema.md), plus %s, %s, %s, %s, %s (basic-attack / skill / charge-up / ultimate), %s and %s. Wiring notes: issue #6 "Signature kits v2: matched to the cast revamp".\n'%(c('signature/<character-slug>/<effect-id>/'),c('character'),c('character_id'),c('rarity'),c('rarity_legacy'),c('kit_role'),c('name_source'),c('design_ref')))
R.append('Updated by Forge FX on 2026-12-17 (kits v2) from Evol3/Veilforgev2 at 16b78a9 (read-only): %s (README, AUDIT, each %s design.png, pixel.png, sheet.png) and %s, %s, %s. The live game is now %s (commit 13fd501): its %s section 5 asks for signature effects with %s, and %s packs them by %s, so every effect id is unique.\n'%(c('art/character-designs/cast-revamp/'),c('<id>/'),c('docs/casting/roster-tracker.md'),c('review.md'),c('naming-rules.md'),c('veilforge-game/'),c('docs/ART-REQUESTS.md'),c('character_id'),c('tools/effects/effects.py'),c('id')))
R.append('## Rarity and names (latest casting docs)\n- Kasting\'s tracker (17 Dec) uses **LR / SSR+ / SSR / SR / R**. SSR+ is the old UR tier, so %s holds the Kasting label and %s the old one.\n- **Change: Kuroha (sable) is now SSR+** (she was SSR), so she gets a charge-up like the other SSR+.\n- Mizuki, Shiden, Kohaku, Jin and Garan are SSR (Raf confirmed this on 2026-12-16, and the tracker agrees).\n- Elements are now assigned to the women: Shirase void, Renka flame, Emiri bloom, Mao void, Hotaru flame, Mio bloom, Beniko flame.\n- Proposed renames, pending Raf (review.md / naming-rules.md): **Jin Kurogane -> Jin Amaya**, **Renka Kuro -> Renka Sekiyo**. Folder names and ids stay the same (START-HERE rule: one fighter, one folder).\n- Not in this roster: Kaien (dren) is SSR in the tracker, but he is a roster man covered in the other-cast set. The other SSR+/LR women in casting (Ruri Caelestis, Tsubaki Catenata, Yaeko Kito, Ryoka Draconia, Hisame de Invierno, Mayumi Ceiba, Gekka Sanguina LR) and the 16 fighters in ART-REQUESTS section 1 have no cast-revamp battle sprite yet, so their kits wait for sprites.\n'%(c('rarity'),c('rarity_legacy')))
R.append('## Roster (new looks and weapons)\n| Character | id | Rarity | Element | New look | Weapon | Design source |\n|---|---|---|---|---|---|---|')
for s in order:
    cid,name,rar,leg,el,rv=CH[s]; lk,wp=LOOK[rv]
    R.append('| **%s** | %s | %s%s | %s | %s | %s | %s |'%(name,c(cid),rar,' (was %s)'%leg if leg!=rar else '',el,lk,wp,c('art/character-designs/cast-revamp/%s/'%rv)))
R.append('\n## Kits\n| Character | Role | Effect | Name (source) | State | Frames @ fps | Sync (peak / hits) |\n|---|---|---|---|---|---|---|')
for s in order:
    for m in metas(s):
        R.append('| %s | %s | [%s](%s/%s/) | %s (%s) | %s | %d @ %d | %d / %s |'%(CH[s][1],m['kit_role'],m['id'],s,m['id'],m['skill_name'],srcshort(m),state(m),m['frames'],m['fps'],m['sync']['peak'],','.join(map(str,m['sync'].get('hits',[]))) or '-'))
R.append('\n## Changes to existing folders\n- %s rev 2: refit to the revamp look. Frames, fps and sync are unchanged.\n- %s rev 2: repainted in gold and sage (it was violet ink). Sync is unchanged.\n- %s rev 2: rebuilt for the odachi. **Sync changed: hits [1,2,3] became [2,3,4]**, and peak 3 is unchanged.\n- %s rev 2: rebuilt around the scissor blades in magenta. Sync is unchanged.\n- Kept effects (art untouched): moonfall, dragonwake, star-chain, mute-hook, third-tide, ash-line, ribbon-theft, rain-cut, planet-bead, jade-tempest-cleave, enka-ranbu, firefly-rain, verdant-tide, crimson-phoenix-ascension. Their meta now has %s, the latest rarity and a %s line saying why each was kept. Five empty %s fields are filled in.\n'%(c('nyxara-mikazuki/moonhunt-eclipse-charge'),c('seraphine-shion/unwritten-end'),c('shirase-kuren/crimson-requiem'),c('renka-kuro/ruby-lotus-severance'),c('kit_role'),c('kit_v2_review'),c('sfx_hint')))
R.append('## Basic attacks\n%s: 8 frames at 16 fps, a 420x240 overlay drawn in front of the body. Its %s (168,220) goes on body-cell point (148,196); the same placement puts the body cell top-left at FX (20,24). %s = {0:0,1:0,2:1,3:2,4:2,5:3,6:3,7:3} over row 3 of the cast-revamp %s, so the FX peak f3 lands on the body\'s impact frame. Each folder has a %s (and a light version) made from the real frames.\n'%(c('<slug>-basic-attack'),c('anchor'),c('sync_to_sheet.frame_map'),c('sheet.png'),c('preview-on-sprite.gif')))
R.append('## Character accent ramps\nThe v1 ramps (moon, ink, mint, iron, hush, ruby, magenta, jade, amber, teal, rain) still apply. Kits v2 adds lav, champ (champagne gold), sage, coral, bead, stone, storm, volt and feather. All are defined in %s.\n'%c('_pipeline/kits_v2/fxdraw.py'))
roster='\n'.join(R)+'\n'
rows=['| Path | Character | Rarity | Role | Name | Frames | FPS | Cell (px) | Anchor | Preview |','|---|---|---|---|---|---|---|---|---|---|']
for s in order:
    for m in metas(s):
        p='signature/%s/%s'%(s,m['id']); prev=p+('/preview-on-sprite.gif' if m['kit_role']=='basic-attack' else '/preview.gif')
        rows.append('| [%s](%s/) | %s | %s | %s | %s (%s) | %d | %d | %dx%d | %s | ![](%s) |'%(p,p,CH[s][1],m['rarity'],m['kit_role'],m['skill_name'],srcshort(m),m['frames'],m['fps'],m['cell']['w'],m['cell']['h'],m['anchor']['type'],prev))
sec='## Signature effects (LR / SSR+ / SSR): kits v2\n\nEvery LR, SSR+ and SSR fighter has a kit matched to the cast revamp: a weapon-shaped **basic attack** synced to the attack row of their cast-revamp sheet (with %s), a **skill**, an **ultimate**, and a **charge-up** for the LR and SSR+. Details, rarity changes and sync changes are in [signature/ROSTER.md](signature/ROSTER.md), and wiring notes are in issue #6. Contact sheet: [signature/kits-v2-contact.png](signature/kits-v2-contact.png).\n\n'%c('preview-on-sprite.gif')+'\n'.join(rows)+'\n'
def build_readme(text):
    a=text.index('## Signature effects'); b=text.index('<!-- SIGNATURE-INDEX:END -->')
    return text[:a]+sec+text[b:]
if __name__=='__main__':
    print(C.g('pull','--rebase','--autostash','origin','main'))
    head=C.g('show','HEAD:README.md'); newr=build_readme(head)
    for path,content in (('README.md',newr),('signature/ROSTER.md',roster)):
        sha=C.g('hash-object','-w','--stdin',inp=content).strip(); C.g('update-index','--add','--cacheinfo','100644,%s,%s'%(sha,path))
    wt=open(C.R+'/README.md').read()
    open(C.R+'/README.md','w').write(build_readme(wt))
    open(C.R+'/signature/ROSTER.md','w').write(roster)
    for p in sys.argv[2:]: C.g('add','-A','--',p)
    note=open(sys.argv[1]).read(); C.stage_text_append('NOTES.md',note)
    print(C.g('diff','--cached','--name-only'))
    C.g('commit','-F','/workspace/fx-kits-v2-work/msg-final.txt')
    for k in range(3):
        p=subprocess.run(['git','-C',C.R,'push','origin','HEAD:main'],capture_output=True,text=True)
        if p.returncode==0: break
        print(C.g('pull','--rebase','--autostash','origin','main'))
    else: raise SystemExit('push failed '+p.stderr)
    print('COMMITTED '+C.g('log','-1','--format=%h').strip())
