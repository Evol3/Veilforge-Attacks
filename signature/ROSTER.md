# Signature FX roster (LR / SSR+ / SSR)

Character kits for Veilforge's top rarities, matched to Gamer's cast revamp. Each effect lives in `signature/<character-slug>/<effect-id>/` with the schema in [study/meta-schema.md](../study/meta-schema.md), plus `character`, `character_id`, `rarity`, `rarity_legacy`, `kit_role` (basic-attack / skill / charge-up / ultimate), `name_source` and `design_ref`. Wiring notes: issue #6 "Signature kits v2: matched to the cast revamp".

Updated by Forge FX on 2026-12-17 (kits v2) from Evol3/Veilforgev2 at 16b78a9 (read-only): `art/character-designs/cast-revamp/` (README, AUDIT, each `<id>/` design.png, pixel.png, sheet.png) and `docs/casting/roster-tracker.md`, `review.md`, `naming-rules.md`. The live game is now `veilforge-game/` (commit 13fd501): its `docs/ART-REQUESTS.md` section 5 asks for signature effects with `character_id`, and `tools/effects/effects.py` packs them by `id`, so every effect id is unique.

## Rarity and names (latest casting docs)
- Kasting's tracker (17 Dec) uses **LR / SSR+ / SSR / SR / R**. SSR+ is the old UR tier, so `rarity` holds the Kasting label and `rarity_legacy` the old one.
- **Change: Kuroha (sable) is now SSR+** (she was SSR), so she gets a charge-up like the other SSR+.
- Mizuki, Shiden, Kohaku, Jin and Garan are SSR (Raf confirmed this on 2026-12-16, and the tracker agrees).
- Elements are now assigned to the women: Shirase void, Renka flame, Emiri bloom, Mao void, Hotaru flame, Mio bloom, Beniko flame.
- Proposed renames, pending Raf (review.md / naming-rules.md): **Jin Kurogane -> Jin Amaya**, **Renka Kuro -> Renka Sekiyo**. Folder names and ids stay the same (START-HERE rule: one fighter, one folder).
- Not in this roster: Kaien (dren) is SSR in the tracker, but he is a roster man covered in the other-cast set. The other SSR+/LR women in casting (Ruri Caelestis, Tsubaki Catenata, Yaeko Kito, Ryoka Draconia, Hisame de Invierno, Mayumi Ceiba, Gekka Sanguina LR) and the 16 fighters in ART-REQUESTS section 1 have no cast-revamp battle sprite yet, so their kits wait for sprites.

## Roster (new looks and weapons)
| Character | id | Rarity | Element | New look | Weapon | Design source |
|---|---|---|---|---|---|---|
| **Nyxara Mikazuki** | `nyxara` | LR | void | floor-length silver-white/lavender hair, crescent hairpin, black-silver moon-knight armour, violet | long curved crescent-moon sword, violet edge | `art/character-designs/cast-revamp/nyxara/` |
| **Homura Infernum** | `kael` | SSR+ (was UR) | flame | spiky black hair with ember tips, gold horned crown, red/gold/black royal armour, ember cape, dragon arm | flame greatsword (right hand) | `art/character-designs/cast-revamp/kael/` |
| **Seraphine Shion** | `seraphine` | SSR+ (was UR) | bloom | pale champagne-gold hime hair, round gold glasses, white/gold archivist robes with sage ink trim | tall golden quill-pen staff | `art/character-designs/cast-revamp/seraphine/` |
| **Vorr** | `vorr` | SSR+ (was UR) | storm | wild white mane, red oni horns, grey-blue skin, storm-blue hakama, broken chains | iron chain flail crackling with lightning | `art/character-designs/cast-revamp/vorr/` |
| **Shirase Kuren** | `shirase-kuren` | SSR+ (was UR) | void | very long black hair with a white streak, white/crimson open-back armour dress, red eyes | extremely long crimson odachi | `art/character-designs/cast-revamp/shirase-kuren/` |
| **Renka Kuro** | `renka-kuro` | SSR+ (was UR) | flame | very long glossy black hime-cut hair with magenta flame wisps, black/gold dress | giant scissor blades that split into two swords | `art/character-designs/cast-revamp/renka-kuro/` |
| **Kuroha** | `sable` | SSR+ (was SSR (upgraded to SSR+ by Kasting)) | void | black asymmetric bob, one eye stitched with violet thread, plum/black assassin outfit, torn cape | single large black hook-sword | `art/character-designs/cast-revamp/sable/` |
| **Mizuki** | `mira` | SSR | tide | long wavy azure-blue side ponytail, white/navy naval officer coat, gold epaulettes | slim silver rapier with coral guard | `art/character-designs/cast-revamp/mira/` |
| **Shiden** | `rook` | SSR | storm | shaggy ash-grey hair, raven-feather mantle, gunmetal coat, yellow lightning, scarf mask | very long antique rifle with bayonet | `art/character-designs/cast-revamp/rook/` |
| **Kohaku** | `lunette` | SSR | bloom | long amber-gold hair, fox ears, nine tails with red ribbons, red/white shrine-dancer outfit, bells | two red ribbon war fans with blade edges | `art/character-designs/cast-revamp/lunette/` |
| **Jin Kurogane** | `jin` | SSR | flame | long black high ponytail, straw kasa with rain veil, charcoal kimono, vermilion haori, rain | two katanas | `art/character-designs/cast-revamp/jin/` |
| **Garan** | `halden` | SSR | bloom | bald, cracked grey temple-stone skin with green cracks, moss-green/gold monk robes | stone fists + orbiting giant prayer beads | `art/character-designs/cast-revamp/halden/` |
| **Emiri Hisui** | `emiri-hisui` | SSR | bloom | bright orange twin braids, emerald crop-top armour, jade jewellery | giant glowing jade crystal greatsword | `art/character-designs/cast-revamp/emiri-hisui/` |
| **Mao Enka** | `mao-enka` | SSR | void | spiky magenta hair, black/magenta rocker armour, fishnets, flame decals | huge serrated chainsaw-tooth cleaver sword | `art/character-designs/cast-revamp/mao-enka/` |
| **Hotaru Ame** | `hotaru-ame` | SSR | flame | auburn curly high ponytail with golden flame tips, black/mustard short coat | glowing amber greatsword | `art/character-designs/cast-revamp/hotaru-ame/` |
| **Mio Aoba** | `mio-aoba` | SSR | bloom | mint-green shoulder hair, black crop top, teal armour plates, leaf motifs | teal leaf-shaped greatsword | `art/character-designs/cast-revamp/mio-aoba/` |
| **Beniko Ran** | `beniko-ran` | SSR | flame | very long scarlet hair, gold/red armour bikini-plate, long red cape, gold tiara | wavy flame-shaped flamberge | `art/character-designs/cast-revamp/beniko-ran/` |

## Kits
| Character | Role | Effect | Name (source) | State | Frames @ fps | Sync (peak / hits) |
|---|---|---|---|---|---|---|
| Nyxara Mikazuki | basic-attack | [nyxara-mikazuki-basic-attack](nyxara-mikazuki/nyxara-mikazuki-basic-attack/) | Nyxara Mikazuki basic attack (-) | new | 8 @ 16 | 3 / 3 |
| Nyxara Mikazuki | skill | [crescent-step](nyxara-mikazuki/crescent-step/) | Crescent Step (game) | new | 8 @ 14 | 3 / 3,4 |
| Nyxara Mikazuki | charge-up | [moonhunt-eclipse-charge](nyxara-mikazuki/moonhunt-eclipse-charge/) | Moonhunt Eclipse (invented) | redone (rev 2) | 8 @ 12 | 4 / - |
| Nyxara Mikazuki | ultimate | [moonfall](nyxara-mikazuki/moonfall/) | Moonfall (game) | kept | 12 @ 12 | 4 / 3,4,5 |
| Homura Infernum | basic-attack | [homura-infernum-basic-attack](homura-infernum/homura-infernum-basic-attack/) | Homura Infernum basic attack (-) | new | 8 @ 16 | 3 / 3 |
| Homura Infernum | skill | [ember-throne](homura-infernum/ember-throne/) | Ember Throne (game) | new | 8 @ 12 | 3 / 2,3 |
| Homura Infernum | charge-up | [ember-crown-charge](homura-infernum/ember-crown-charge/) | Ember Crown (invented) | new | 8 @ 12 | 4 / - |
| Homura Infernum | ultimate | [dragonwake](homura-infernum/dragonwake/) | Dragonwake (game) | kept | 8 @ 12 | 3 / 2,4 |
| Seraphine Shion | basic-attack | [seraphine-shion-basic-attack](seraphine-shion/seraphine-shion-basic-attack/) | Seraphine Shion basic attack (-) | new | 8 @ 16 | 3 / 3 |
| Seraphine Shion | skill | [margin-note](seraphine-shion/margin-note/) | Margin Note (game) | new | 8 @ 12 | 3 / 3 |
| Seraphine Shion | charge-up | [golden-quill-charge](seraphine-shion/golden-quill-charge/) | Golden Quill (invented) | new | 8 @ 12 | 4 / - |
| Seraphine Shion | ultimate | [unwritten-end](seraphine-shion/unwritten-end/) | Unwritten End (game) | redone (rev 2) | 8 @ 12 | 3 / 3 |
| Vorr | basic-attack | [vorr-basic-attack](vorr/vorr-basic-attack/) | Vorr basic attack (-) | new | 8 @ 16 | 3 / 3 |
| Vorr | skill | [bargain-lash](vorr/bargain-lash/) | Bargain Lash (invented) | new | 8 @ 14 | 3 / 3,4 |
| Vorr | charge-up | [storm-oni-charge](vorr/storm-oni-charge/) | Storm Oni (invented) | new | 8 @ 12 | 4 / - |
| Vorr | ultimate | [star-chain](vorr/star-chain/) | Star Chain (game) | kept | 8 @ 14 | 3 / 3,4 |
| Shirase Kuren | basic-attack | [shirase-kuren-basic-attack](shirase-kuren/shirase-kuren-basic-attack/) | Shirase Kuren basic attack (-) | new | 8 @ 16 | 3 / 3 |
| Shirase Kuren | skill | [white-rapids-draw](shirase-kuren/white-rapids-draw/) | White Rapids Draw (invented) | new | 8 @ 16 | 3 / 2,3 |
| Shirase Kuren | charge-up | [crimson-lotus-charge](shirase-kuren/crimson-lotus-charge/) | Crimson Lotus (invented) | new | 8 @ 12 | 4 / - |
| Shirase Kuren | ultimate | [crimson-requiem](shirase-kuren/crimson-requiem/) | Crimson Requiem (invented) | redone (rev 2) | 8 @ 16 | 3 / 2,3,4 |
| Renka Kuro | basic-attack | [renka-kuro-basic-attack](renka-kuro/renka-kuro-basic-attack/) | Renka Kuro basic attack (-) | new | 8 @ 16 | 3 / 3 |
| Renka Kuro | skill | [red-thread-snip](renka-kuro/red-thread-snip/) | Red Thread Snip (invented) | new | 8 @ 14 | 3 / 3 |
| Renka Kuro | charge-up | [scarlet-wisp-charge](renka-kuro/scarlet-wisp-charge/) | Scarlet Wisp (invented) | new | 8 @ 12 | 4 / - |
| Renka Kuro | ultimate | [ruby-lotus-severance](renka-kuro/ruby-lotus-severance/) | Ruby Lotus Severance (invented) | redone (rev 2) | 8 @ 14 | 3 / 2,3,4 |
| Kuroha | basic-attack | [kuroha-basic-attack](kuroha/kuroha-basic-attack/) | Kuroha basic attack (-) | new | 8 @ 16 | 3 / 3 |
| Kuroha | skill | [mute-hook](kuroha/mute-hook/) | Mute Hook (game) | kept | 8 @ 14 | 3 / 3 |
| Kuroha | charge-up | [hush-charge](kuroha/hush-charge/) | Hush (invented) | new | 8 @ 12 | 4 / - |
| Kuroha | ultimate | [quiet-gate](kuroha/quiet-gate/) | Quiet Gate (invented) | new | 8 @ 12 | 4 / 4,5 |
| Mizuki | basic-attack | [mizuki-basic-attack](mizuki/mizuki-basic-attack/) | Mizuki basic attack (-) | new | 8 @ 16 | 3 / 2,3 |
| Mizuki | skill | [coral-waltz](mizuki/coral-waltz/) | Coral Waltz (game) | new | 8 @ 16 | 3 / 1,2,3 |
| Mizuki | ultimate | [third-tide](mizuki/third-tide/) | Third Tide (game) | kept | 8 @ 16 | 4 / 1,2,3 |
| Shiden | basic-attack | [shiden-basic-attack](shiden/shiden-basic-attack/) | Shiden basic attack (-) | new | 8 @ 16 | 3 / 3 |
| Shiden | skill | [ash-line](shiden/ash-line/) | Ash Line (game) | kept | 8 @ 16 | 2 / 2 |
| Shiden | ultimate | [thunder-raven](shiden/thunder-raven/) | Thunder Raven (invented) | new | 8 @ 14 | 3 / 3,4 |
| Kohaku | basic-attack | [kohaku-basic-attack](kohaku/kohaku-basic-attack/) | Kohaku basic attack (-) | new | 8 @ 16 | 3 / 3 |
| Kohaku | skill | [ribbon-theft](kohaku/ribbon-theft/) | Ribbon Theft (game) | kept | 8 @ 12 | 3 / 3 |
| Kohaku | ultimate | [nine-ribbon-dance](kohaku/nine-ribbon-dance/) | Nine-Ribbon Dance (invented) | new | 8 @ 12 | 3 / 3,4 |
| Jin Kurogane | basic-attack | [jin-kurogane-basic-attack](jin-kurogane/jin-kurogane-basic-attack/) | Jin Kurogane basic attack (-) | new | 8 @ 16 | 3 / 2,3 |
| Jin Kurogane | skill | [rain-cut](jin-kurogane/rain-cut/) | Rain Cut (game) | kept | 8 @ 16 | 3 / 1,2 |
| Jin Kurogane | ultimate | [thousand-rain-draw](jin-kurogane/thousand-rain-draw/) | Thousand Rain Draw (invented) | new | 8 @ 16 | 3 / 1,2,3,4 |
| Garan | basic-attack | [garan-basic-attack](garan/garan-basic-attack/) | Garan basic attack (-) | new | 8 @ 16 | 3 / 3 |
| Garan | skill | [planet-bead](garan/planet-bead/) | Planet Bead (game) | kept | 8 @ 12 | 3 / 3,4 |
| Garan | ultimate | [orbit-of-worlds](garan/orbit-of-worlds/) | Orbit of Worlds (invented) | new | 8 @ 12 | 3 / 3,4 |
| Emiri Hisui | basic-attack | [emiri-hisui-basic-attack](emiri-hisui/emiri-hisui-basic-attack/) | Emiri Hisui basic attack (-) | new | 8 @ 16 | 3 / 3 |
| Emiri Hisui | skill | [jade-spire-break](emiri-hisui/jade-spire-break/) | Jade Spire Break (invented) | new | 8 @ 14 | 3 / 2,3 |
| Emiri Hisui | ultimate | [jade-tempest-cleave](emiri-hisui/jade-tempest-cleave/) | Jade Tempest Cleave (invented) | kept | 8 @ 14 | 3 / 1,3 |
| Mao Enka | basic-attack | [mao-enka-basic-attack](mao-enka/mao-enka-basic-attack/) | Mao Enka basic attack (-) | new | 8 @ 16 | 3 / 3,4 |
| Mao Enka | skill | [redline-rip](mao-enka/redline-rip/) | Redline Rip (invented) | new | 8 @ 16 | 3 / 2,3 |
| Mao Enka | ultimate | [enka-ranbu](mao-enka/enka-ranbu/) | Enka Ranbu: Flame-Flower Wild Dance (invented) | kept | 8 @ 16 | 3 / 1,2,3 |
| Hotaru Ame | basic-attack | [hotaru-ame-basic-attack](hotaru-ame/hotaru-ame-basic-attack/) | Hotaru Ame basic attack (-) | new | 8 @ 16 | 3 / 3 |
| Hotaru Ame | skill | [hotarubi-lunge](hotaru-ame/hotarubi-lunge/) | Hotarubi Lunge (invented) | new | 8 @ 14 | 3 / 3 |
| Hotaru Ame | ultimate | [firefly-rain](hotaru-ame/firefly-rain/) | Hotaru Ame: Firefly Rain (invented) | kept | 7 @ 12 | 3 / 3 |
| Mio Aoba | basic-attack | [mio-aoba-basic-attack](mio-aoba/mio-aoba-basic-attack/) | Mio Aoba basic attack (-) | new | 8 @ 16 | 3 / 3 |
| Mio Aoba | skill | [leafblade-gale](mio-aoba/leafblade-gale/) | Leafblade Gale (invented) | new | 8 @ 14 | 3 / 2,3,4 |
| Mio Aoba | ultimate | [verdant-tide](mio-aoba/verdant-tide/) | Verdant Tide Breaker (invented) | kept | 8 @ 14 | 3 / 2,3 |
| Beniko Ran | basic-attack | [beniko-ran-basic-attack](beniko-ran/beniko-ran-basic-attack/) | Beniko Ran basic attack (-) | new | 8 @ 16 | 3 / 3 |
| Beniko Ran | skill | [flamberge-wave](beniko-ran/flamberge-wave/) | Flamberge Wave (invented) | new | 8 @ 12 | 3 / 3 |
| Beniko Ran | ultimate | [crimson-phoenix-ascension](beniko-ran/crimson-phoenix-ascension/) | Crimson Phoenix Ascension (invented) | kept | 8 @ 12 | 3 / 2,4 |

## Changes to existing folders
- `nyxara-mikazuki/moonhunt-eclipse-charge` rev 2: refit to the revamp look. Frames, fps and sync are unchanged.
- `seraphine-shion/unwritten-end` rev 2: repainted in gold and sage (it was violet ink). Sync is unchanged.
- `shirase-kuren/crimson-requiem` rev 2: rebuilt for the odachi. **Sync changed: hits [1,2,3] became [2,3,4]**, and peak 3 is unchanged.
- `renka-kuro/ruby-lotus-severance` rev 2: rebuilt around the scissor blades in magenta. Sync is unchanged.
- Kept effects (art untouched): moonfall, dragonwake, star-chain, mute-hook, third-tide, ash-line, ribbon-theft, rain-cut, planet-bead, jade-tempest-cleave, enka-ranbu, firefly-rain, verdant-tide, crimson-phoenix-ascension. Their meta now has `kit_role`, the latest rarity and a `kit_v2_review` line saying why each was kept. Five empty `sfx_hint` fields are filled in.

## Basic attacks
`<slug>-basic-attack`: 8 frames at 16 fps, a 420x240 overlay drawn in front of the body. Its `anchor` (168,220) goes on body-cell point (148,196); the same placement puts the body cell top-left at FX (20,24). `sync_to_sheet.frame_map` = {0:0,1:0,2:1,3:2,4:2,5:3,6:3,7:3} over row 3 of the cast-revamp `sheet.png`, so the FX peak f3 lands on the body's impact frame. Each folder has a `preview-on-sprite.gif` (and a light version) made from the real frames.

## Character accent ramps
The v1 ramps (moon, ink, mint, iron, hush, ruby, magenta, jade, amber, teal, rain) still apply. Kits v2 adds lav, champ (champagne gold), sage, coral, bead, stone, storm, volt and feather. All are defined in `_pipeline/kits_v2/fxdraw.py`.

