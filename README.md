# Veilforge Attacks

Attack and effect sprite sheets for Veilforge, the anime-style isekai gacha game in [Evol3/Veilforgev2](https://github.com/Evol3/Veilforgev2).

This repo holds attack visuals and, since batch 3, world/UI FX (particles, stage ambients, gacha and status). Attack visuals: slashes, magic, beams, arrows and other projectiles, auras, abilities, buffs, debuffs, impacts and hit sparks. Character and enemy sprites live in Veilforgev2.

## Folders
- `slashes/` sword, dagger, claw and weapon trails
- `magic/` spells by element (fire, ice, lightning, water, wind, earth, light, dark/void, nature)
- `beams/` lasers, breath and channelled beams
- `projectiles/` arrows, bolts, orbs, thrown weapons
- `auras/` looping character auras, charge-ups, buffs and debuffs
- `abilities/` ultimates, summons, shields, heals, AoE fields
- `impacts/` hit sparks, explosions, dust, death puffs
- `particles/` small particle sprites with emitter notes (embers, snow, motes, petals, pickups)
- `stage/` biome ambient loops, boss aura, battle-entry tear, enemy dissolve
- `gacha/` summon circle, rarity reveal bursts, card shine
- `status/` battle status overlays, heal, level-up, star-up
- `signature/` character-specific signature skills and ultimates for SSR, UR and LR characters
- `study/` research notes on how professional pixel VFX are made

Each effect gets its own folder with `sheet.png` (transparent, fixed cell grid), `frames/`, a `preview.gif` and a `meta.json` (cell size, frame count, fps, loop or one-shot, anchor point, element, which characters it fits).

## meta.json schema
Every effect's meta.json (frames, fps, anchor, and a `sync` object with key frames for sound timing) is documented in [study/meta-schema.md](study/meta-schema.md). Folder and effect names are stable because Echo SFX mirrors them in Evol3/Veilforge-SFX.

## Notes for other agents
Claude and Gemini also work on Veilforge. Read `NOTES.md` before changing anything here, and add a line there about what you changed.

<!-- FX-INDEX:START -->
## Effect index

All sheets: one row, left to right, transparent, `pixel_scale` 2 (one FX pixel = one chibi art pixel). Timing, anchor and sound-sync fields are explained in [study/meta-schema.md](study/meta-schema.md).

| Path | Skill name | Element | Frames | FPS | Type | Cell (px) | Anchor | Preview |
|---|---|---|---|---|---|---|---|---|
| [slashes/double-x-slash](slashes/double-x-slash/) | Twin Fang Cross | neutral | 8 | 20 | one-shot | 136x160 | center | ![](slashes/double-x-slash/preview.gif) |
| [slashes/heavy-crescent-slash](slashes/heavy-crescent-slash/) | Crescent Rend | neutral | 8 | 16 | one-shot | 184x168 | center | ![](slashes/heavy-crescent-slash/preview.gif) |
| [slashes/sword-slash-arc](slashes/sword-slash-arc/) | Moonedge Cut | neutral | 8 | 20 | one-shot | 156x136 | center | ![](slashes/sword-slash-arc/preview.gif) |
| [magic/fire-burst](magic/fire-burst/) | Crimson Nova | fire | 8 | 14 | one-shot | 144x172 | center | ![](magic/fire-burst/preview.gif) |
| [magic/holy-pillar](magic/holy-pillar/) | Seraph Judgement | light | 8 | 12 | one-shot | 148x248 | ground | ![](magic/holy-pillar/preview.gif) |
| [magic/ice-shard-burst](magic/ice-shard-burst/) | Glacial Spire | ice | 8 | 12 | one-shot | 160x140 | ground | ![](magic/ice-shard-burst/preview.gif) |
| [magic/lightning-strike](magic/lightning-strike/) | Heaven Splitter | lightning | 8 | 16 | one-shot | 136x220 | ground | ![](magic/lightning-strike/preview.gif) |
| [magic/nature-thorn-bloom](magic/nature-thorn-bloom/) | Thornbloom Waltz | nature | 8 | 12 | one-shot | 172x144 | ground | ![](magic/nature-thorn-bloom/preview.gif) |
| [magic/void-rift](magic/void-rift/) | Abyssal Maw | void | 8 | 12 | one-shot | 168x160 | center | ![](magic/void-rift/preview.gif) |
| [beams/radiant-beam](beams/radiant-beam/) | Solaris Ray | light | 8 | 14 | one-shot | 344x80 | left | ![](beams/radiant-beam/preview.gif) |
| [projectiles/spirit-arrow](projectiles/spirit-arrow/) | Azure Wing Arrow | wind | 8 | 12 | loop | 164x112 | center | ![](projectiles/spirit-arrow/preview.gif) |
| [auras/battle-aura-gold](auras/battle-aura-gold/) | Sovereign Flame Aura | light | 8 | 10 | loop | 192x280 | ground | ![](auras/battle-aura-gold/preview.gif) |
| [abilities/buff-power-up](abilities/buff-power-up/) | Valor Ascend | fire | 8 | 12 | one-shot | 144x168 | ground | ![](abilities/buff-power-up/preview.gif) |
| [abilities/charge-up](abilities/charge-up/) | Limit Surge | light | 8 | 14 | one-shot | 156x192 | center | ![](abilities/charge-up/preview.gif) |
| [abilities/debuff-curse](abilities/debuff-curse/) | Hexbind Brand | void | 8 | 10 | one-shot | 128x168 | center | ![](abilities/debuff-curse/preview.gif) |
| [impacts/critical-hit-flash](impacts/critical-hit-flash/) | Fatal Bloom | neutral | 8 | 18 | one-shot | 172x172 | center | ![](impacts/critical-hit-flash/preview.gif) |
| [impacts/heavy-impact-burst](impacts/heavy-impact-burst/) | Thunderous Ruin | neutral | 8 | 16 | one-shot | 164x168 | center | ![](impacts/heavy-impact-burst/preview.gif) |
| [impacts/hit-spark](impacts/hit-spark/) | Spark Kiss | neutral | 8 | 24 | one-shot | 148x156 | center | ![](impacts/hit-spark/preview.gif) |
<!-- FX-INDEX:END -->

<!-- WORLD-INDEX:START -->
## Particles, stage, gacha and status FX (batch 3)

Non-attack FX researched against the live game ([study/game-context.md](study/game-context.md)). Stage FX are named by biome or mood because the story and stage content is a placeholder. Same files and meta.json schema as above, plus `layer` (background / behind / front / ui), and for some effects `tile`, `edge_ok` or `emitter` (see [study/meta-schema.md](study/meta-schema.md)). Stage ambients also have `preview-stage.gif` over the battle backdrop; particles have `emitter-preview.gif`.

| Path | Name | Layer | Element | Frames | FPS | Type | Cell (px) | Anchor | Preview |
|---|---|---|---|---|---|---|---|---|---|
| [particles/ember-mote](particles/ember-mote/) | Ember Mote | front | fire | 6 | 10 | loop | 20x20 | center | ![](particles/ember-mote/preview.gif) |
| [particles/ink-petal](particles/ink-petal/) | Ink-Tipped Petal | front | nature | 8 | 10 | loop | 28x28 | center | ![](particles/ink-petal/preview.gif) |
| [particles/rift-mote](particles/rift-mote/) | Rift Mote | front | void | 8 | 10 | loop | 24x24 | center | ![](particles/rift-mote/preview.gif) |
| [particles/shard-pickup](particles/shard-pickup/) | Rift Shard Get | ui | neutral | 10 | 20 | one-shot | 88x104 | center | ![](particles/shard-pickup/preview.gif) |
| [particles/snowflake](particles/snowflake/) | Frost Flake | front | ice | 8 | 8 | loop | 24x24 | center | ![](particles/snowflake/preview.gif) |
| [stage/ash-fall](stage/ash-fall/) | Ashfall Veil | background | fire | 32 | 10 | loop | 320x192 | center | ![](stage/ash-fall/preview.gif) |
| [stage/boss-aura-rift](stage/boss-aura-rift/) | Riftborn Dread | behind | void | 8 | 10 | loop | 208x296 | ground | ![](stage/boss-aura-rift/preview.gif) |
| [stage/enemy-dissolve-ash](stage/enemy-dissolve-ash/) | Ashen Unbinding | front | neutral | 14 | 14 | one-shot | 192x256 | ground | ![](stage/enemy-dissolve-ash/preview.gif) |
| [stage/festival-lantern-sparks](stage/festival-lantern-sparks/) | Lantern Festival Sparks | background | light | 32 | 10 | loop | 320x192 | center | ![](stage/festival-lantern-sparks/preview.gif) |
| [stage/rain](stage/rain/) | Weeping Sky Rain | background | water | 16 | 16 | loop | 320x192 | center | ![](stage/rain/preview.gif) |
| [stage/snowfall-frost](stage/snowfall-frost/) | Hoarfrost Drift | background | ice | 32 | 10 | loop | 320x192 | center | ![](stage/snowfall-frost/preview.gif) |
| [stage/stage-entry-rift](stage/stage-entry-rift/) | Veil Tear | front | void | 14 | 16 | one-shot | 240x300 | center | ![](stage/stage-entry-rift/preview.gif) |
| [stage/void-wisps](stage/void-wisps/) | Hollow Rift Wisps | background | void | 32 | 10 | loop | 320x192 | center | ![](stage/void-wisps/preview.gif) |
| [gacha/card-flip-shine](gacha/card-flip-shine/) | Fortune Gleam | ui | light | 10 | 20 | one-shot | 120x176 | center | ![](gacha/card-flip-shine/preview.gif) |
| [gacha/reveal-lr](gacha/reveal-lr/) | Moonhunt Eclipse Apotheosis | ui | void | 20 | 16 | one-shot | 352x352 | center | ![](gacha/reveal-lr/preview.gif) |
| [gacha/reveal-sr](gacha/reveal-sr/) | Nova Flare | ui | light | 10 | 20 | one-shot | 192x192 | center | ![](gacha/reveal-sr/preview.gif) |
| [gacha/reveal-ssr](gacha/reveal-ssr/) | Eclipse Crown Burst | ui | light | 14 | 20 | one-shot | 256x256 | center | ![](gacha/reveal-ssr/preview.gif) |
| [gacha/reveal-ur](gacha/reveal-ur/) | Crimson Rift Ascension | ui | fire | 16 | 18 | one-shot | 288x288 | center | ![](gacha/reveal-ur/preview.gif) |
| [gacha/summon-circle](gacha/summon-circle/) | Altar of Binding | ui | light | 12 | 12 | loop | 264x264 | center | ![](gacha/summon-circle/preview.gif) |
| [status/atk-up](status/atk-up/) | Valor Surge | front | fire | 8 | 10 | loop | 112x144 | ground | ![](status/atk-up/preview.gif) |
| [status/burn](status/burn/) | Cinder Brand | front | fire | 8 | 12 | loop | 128x112 | ground | ![](status/burn/preview.gif) |
| [status/frozen](status/frozen/) | Glacial Shackle | front | ice | 8 | 8 | loop | 144x160 | ground | ![](status/frozen/preview.gif) |
| [status/guard-break](status/guard-break/) | Sundered Guard | ui | neutral | 8 | 8 | loop | 56x60 | center | ![](status/guard-break/preview.gif) |
| [status/heal-sparkle](status/heal-sparkle/) | Verdant Mend | front | nature | 12 | 14 | one-shot | 144x208 | ground | ![](status/heal-sparkle/preview.gif) |
| [status/level-up](status/level-up/) | Ascension Pillar | front | light | 14 | 16 | one-shot | 176x272 | ground | ![](status/level-up/preview.gif) |
| [status/riptide-mark](status/riptide-mark/) | Riptide Mark | front | water | 8 | 10 | loop | 96x96 | center | ![](status/riptide-mark/preview.gif) |
| [status/star-up](status/star-up/) | Pact Star Awakening | ui | light | 12 | 16 | one-shot | 160x160 | center | ![](status/star-up/preview.gif) |
<!-- WORLD-INDEX:END -->

<!-- SIGNATURE-INDEX:START -->
## Signature effects (LR / SSR+ / SSR): kits v2

Every LR, SSR+ and SSR fighter has a kit matched to the cast revamp: a weapon-shaped **basic attack** synced to the attack row of their cast-revamp sheet (with `preview-on-sprite.gif`), a **skill**, an **ultimate**, and a **charge-up** for the LR and SSR+. Details, rarity changes and sync changes are in [signature/ROSTER.md](signature/ROSTER.md), and wiring notes are in issue #6. Contact sheet: [signature/kits-v2-contact.png](signature/kits-v2-contact.png).

| Path | Character | Rarity | Role | Name | Frames | FPS | Cell (px) | Anchor | Preview |
|---|---|---|---|---|---|---|---|---|---|
| [signature/nyxara-mikazuki/nyxara-mikazuki-basic-attack](signature/nyxara-mikazuki/nyxara-mikazuki-basic-attack/) | Nyxara Mikazuki | LR | basic-attack | Nyxara Mikazuki basic attack (-) | 8 | 16 | 420x240 | sprite-overlay | ![](signature/nyxara-mikazuki/nyxara-mikazuki-basic-attack/preview-on-sprite.gif) |
| [signature/nyxara-mikazuki/crescent-step](signature/nyxara-mikazuki/crescent-step/) | Nyxara Mikazuki | LR | skill | Crescent Step (game) | 8 | 14 | 144x144 | center | ![](signature/nyxara-mikazuki/crescent-step/preview.gif) |
| [signature/nyxara-mikazuki/moonhunt-eclipse-charge](signature/nyxara-mikazuki/moonhunt-eclipse-charge/) | Nyxara Mikazuki | LR | charge-up | Moonhunt Eclipse (invented) | 8 | 12 | 160x196 | center | ![](signature/nyxara-mikazuki/moonhunt-eclipse-charge/preview.gif) |
| [signature/nyxara-mikazuki/moonfall](signature/nyxara-mikazuki/moonfall/) | Nyxara Mikazuki | LR | ultimate | Moonfall (game) | 12 | 12 | 272x328 | ground | ![](signature/nyxara-mikazuki/moonfall/preview.gif) |
| [signature/homura-infernum/homura-infernum-basic-attack](signature/homura-infernum/homura-infernum-basic-attack/) | Homura Infernum | SSR+ | basic-attack | Homura Infernum basic attack (-) | 8 | 16 | 420x240 | sprite-overlay | ![](signature/homura-infernum/homura-infernum-basic-attack/preview-on-sprite.gif) |
| [signature/homura-infernum/ember-throne](signature/homura-infernum/ember-throne/) | Homura Infernum | SSR+ | skill | Ember Throne (game) | 8 | 12 | 164x156 | ground | ![](signature/homura-infernum/ember-throne/preview.gif) |
| [signature/homura-infernum/ember-crown-charge](signature/homura-infernum/ember-crown-charge/) | Homura Infernum | SSR+ | charge-up | Ember Crown (invented) | 8 | 12 | 144x192 | center | ![](signature/homura-infernum/ember-crown-charge/preview.gif) |
| [signature/homura-infernum/dragonwake](signature/homura-infernum/dragonwake/) | Homura Infernum | SSR+ | ultimate | Dragonwake (game) | 8 | 12 | 176x156 | ground | ![](signature/homura-infernum/dragonwake/preview.gif) |
| [signature/seraphine-shion/seraphine-shion-basic-attack](signature/seraphine-shion/seraphine-shion-basic-attack/) | Seraphine Shion | SSR+ | basic-attack | Seraphine Shion basic attack (-) | 8 | 16 | 420x240 | sprite-overlay | ![](signature/seraphine-shion/seraphine-shion-basic-attack/preview-on-sprite.gif) |
| [signature/seraphine-shion/margin-note](signature/seraphine-shion/margin-note/) | Seraphine Shion | SSR+ | skill | Margin Note (game) | 8 | 12 | 136x164 | center | ![](signature/seraphine-shion/margin-note/preview.gif) |
| [signature/seraphine-shion/golden-quill-charge](signature/seraphine-shion/golden-quill-charge/) | Seraphine Shion | SSR+ | charge-up | Golden Quill (invented) | 8 | 12 | 152x176 | center | ![](signature/seraphine-shion/golden-quill-charge/preview.gif) |
| [signature/seraphine-shion/unwritten-end](signature/seraphine-shion/unwritten-end/) | Seraphine Shion | SSR+ | ultimate | Unwritten End (game) | 8 | 12 | 152x172 | center | ![](signature/seraphine-shion/unwritten-end/preview.gif) |
| [signature/vorr/vorr-basic-attack](signature/vorr/vorr-basic-attack/) | Vorr | SSR+ | basic-attack | Vorr basic attack (-) | 8 | 16 | 420x240 | sprite-overlay | ![](signature/vorr/vorr-basic-attack/preview-on-sprite.gif) |
| [signature/vorr/bargain-lash](signature/vorr/bargain-lash/) | Vorr | SSR+ | skill | Bargain Lash (invented) | 8 | 14 | 208x152 | ground | ![](signature/vorr/bargain-lash/preview.gif) |
| [signature/vorr/storm-oni-charge](signature/vorr/storm-oni-charge/) | Vorr | SSR+ | charge-up | Storm Oni (invented) | 8 | 12 | 132x164 | center | ![](signature/vorr/storm-oni-charge/preview.gif) |
| [signature/vorr/star-chain](signature/vorr/star-chain/) | Vorr | SSR+ | ultimate | Star Chain (game) | 8 | 14 | 200x176 | ground | ![](signature/vorr/star-chain/preview.gif) |
| [signature/shirase-kuren/shirase-kuren-basic-attack](signature/shirase-kuren/shirase-kuren-basic-attack/) | Shirase Kuren | SSR+ | basic-attack | Shirase Kuren basic attack (-) | 8 | 16 | 420x240 | sprite-overlay | ![](signature/shirase-kuren/shirase-kuren-basic-attack/preview-on-sprite.gif) |
| [signature/shirase-kuren/white-rapids-draw](signature/shirase-kuren/white-rapids-draw/) | Shirase Kuren | SSR+ | skill | White Rapids Draw (invented) | 8 | 16 | 160x132 | center | ![](signature/shirase-kuren/white-rapids-draw/preview.gif) |
| [signature/shirase-kuren/crimson-lotus-charge](signature/shirase-kuren/crimson-lotus-charge/) | Shirase Kuren | SSR+ | charge-up | Crimson Lotus (invented) | 8 | 12 | 164x168 | center | ![](signature/shirase-kuren/crimson-lotus-charge/preview.gif) |
| [signature/shirase-kuren/crimson-requiem](signature/shirase-kuren/crimson-requiem/) | Shirase Kuren | SSR+ | ultimate | Crimson Requiem (invented) | 8 | 16 | 176x160 | center | ![](signature/shirase-kuren/crimson-requiem/preview.gif) |
| [signature/renka-kuro/renka-kuro-basic-attack](signature/renka-kuro/renka-kuro-basic-attack/) | Renka Kuro | SSR+ | basic-attack | Renka Kuro basic attack (-) | 8 | 16 | 420x240 | sprite-overlay | ![](signature/renka-kuro/renka-kuro-basic-attack/preview-on-sprite.gif) |
| [signature/renka-kuro/red-thread-snip](signature/renka-kuro/red-thread-snip/) | Renka Kuro | SSR+ | skill | Red Thread Snip (invented) | 8 | 14 | 168x164 | center | ![](signature/renka-kuro/red-thread-snip/preview.gif) |
| [signature/renka-kuro/scarlet-wisp-charge](signature/renka-kuro/scarlet-wisp-charge/) | Renka Kuro | SSR+ | charge-up | Scarlet Wisp (invented) | 8 | 12 | 128x164 | center | ![](signature/renka-kuro/scarlet-wisp-charge/preview.gif) |
| [signature/renka-kuro/ruby-lotus-severance](signature/renka-kuro/ruby-lotus-severance/) | Renka Kuro | SSR+ | ultimate | Ruby Lotus Severance (invented) | 8 | 14 | 160x188 | center | ![](signature/renka-kuro/ruby-lotus-severance/preview.gif) |
| [signature/kuroha/kuroha-basic-attack](signature/kuroha/kuroha-basic-attack/) | Kuroha | SSR+ | basic-attack | Kuroha basic attack (-) | 8 | 16 | 420x240 | sprite-overlay | ![](signature/kuroha/kuroha-basic-attack/preview-on-sprite.gif) |
| [signature/kuroha/mute-hook](signature/kuroha/mute-hook/) | Kuroha | SSR+ | skill | Mute Hook (game) | 8 | 14 | 168x180 | center | ![](signature/kuroha/mute-hook/preview.gif) |
| [signature/kuroha/hush-charge](signature/kuroha/hush-charge/) | Kuroha | SSR+ | charge-up | Hush (invented) | 8 | 12 | 132x156 | center | ![](signature/kuroha/hush-charge/preview.gif) |
| [signature/kuroha/quiet-gate](signature/kuroha/quiet-gate/) | Kuroha | SSR+ | ultimate | Quiet Gate (invented) | 8 | 12 | 140x184 | center | ![](signature/kuroha/quiet-gate/preview.gif) |
| [signature/mizuki/mizuki-basic-attack](signature/mizuki/mizuki-basic-attack/) | Mizuki | SSR | basic-attack | Mizuki basic attack (-) | 8 | 16 | 420x240 | sprite-overlay | ![](signature/mizuki/mizuki-basic-attack/preview-on-sprite.gif) |
| [signature/mizuki/coral-waltz](signature/mizuki/coral-waltz/) | Mizuki | SSR | skill | Coral Waltz (game) | 8 | 16 | 168x160 | center | ![](signature/mizuki/coral-waltz/preview.gif) |
| [signature/mizuki/third-tide](signature/mizuki/third-tide/) | Mizuki | SSR | ultimate | Third Tide (game) | 8 | 16 | 160x156 | center | ![](signature/mizuki/third-tide/preview.gif) |
| [signature/shiden/shiden-basic-attack](signature/shiden/shiden-basic-attack/) | Shiden | SSR | basic-attack | Shiden basic attack (-) | 8 | 16 | 420x240 | sprite-overlay | ![](signature/shiden/shiden-basic-attack/preview-on-sprite.gif) |
| [signature/shiden/ash-line](signature/shiden/ash-line/) | Shiden | SSR | skill | Ash Line (game) | 8 | 16 | 336x104 | left | ![](signature/shiden/ash-line/preview.gif) |
| [signature/shiden/thunder-raven](signature/shiden/thunder-raven/) | Shiden | SSR | ultimate | Thunder Raven (invented) | 8 | 14 | 180x168 | center | ![](signature/shiden/thunder-raven/preview.gif) |
| [signature/kohaku/kohaku-basic-attack](signature/kohaku/kohaku-basic-attack/) | Kohaku | SSR | basic-attack | Kohaku basic attack (-) | 8 | 16 | 420x240 | sprite-overlay | ![](signature/kohaku/kohaku-basic-attack/preview-on-sprite.gif) |
| [signature/kohaku/ribbon-theft](signature/kohaku/ribbon-theft/) | Kohaku | SSR | skill | Ribbon Theft (game) | 8 | 12 | 156x156 | center | ![](signature/kohaku/ribbon-theft/preview.gif) |
| [signature/kohaku/nine-ribbon-dance](signature/kohaku/nine-ribbon-dance/) | Kohaku | SSR | ultimate | Nine-Ribbon Dance (invented) | 8 | 12 | 152x176 | center | ![](signature/kohaku/nine-ribbon-dance/preview.gif) |
| [signature/jin-kurogane/jin-kurogane-basic-attack](signature/jin-kurogane/jin-kurogane-basic-attack/) | Jin Kurogane | SSR | basic-attack | Jin Kurogane basic attack (-) | 8 | 16 | 420x240 | sprite-overlay | ![](signature/jin-kurogane/jin-kurogane-basic-attack/preview-on-sprite.gif) |
| [signature/jin-kurogane/rain-cut](signature/jin-kurogane/rain-cut/) | Jin Kurogane | SSR | skill | Rain Cut (game) | 8 | 16 | 168x160 | center | ![](signature/jin-kurogane/rain-cut/preview.gif) |
| [signature/jin-kurogane/thousand-rain-draw](signature/jin-kurogane/thousand-rain-draw/) | Jin Kurogane | SSR | ultimate | Thousand Rain Draw (invented) | 8 | 16 | 148x172 | center | ![](signature/jin-kurogane/thousand-rain-draw/preview.gif) |
| [signature/garan/garan-basic-attack](signature/garan/garan-basic-attack/) | Garan | SSR | basic-attack | Garan basic attack (-) | 8 | 16 | 420x240 | sprite-overlay | ![](signature/garan/garan-basic-attack/preview-on-sprite.gif) |
| [signature/garan/planet-bead](signature/garan/planet-bead/) | Garan | SSR | skill | Planet Bead (game) | 8 | 12 | 176x188 | center | ![](signature/garan/planet-bead/preview.gif) |
| [signature/garan/orbit-of-worlds](signature/garan/orbit-of-worlds/) | Garan | SSR | ultimate | Orbit of Worlds (invented) | 8 | 12 | 172x168 | center | ![](signature/garan/orbit-of-worlds/preview.gif) |
| [signature/emiri-hisui/emiri-hisui-basic-attack](signature/emiri-hisui/emiri-hisui-basic-attack/) | Emiri Hisui | SSR | basic-attack | Emiri Hisui basic attack (-) | 8 | 16 | 420x240 | sprite-overlay | ![](signature/emiri-hisui/emiri-hisui-basic-attack/preview-on-sprite.gif) |
| [signature/emiri-hisui/jade-spire-break](signature/emiri-hisui/jade-spire-break/) | Emiri Hisui | SSR | skill | Jade Spire Break (invented) | 8 | 14 | 152x140 | ground | ![](signature/emiri-hisui/jade-spire-break/preview.gif) |
| [signature/emiri-hisui/jade-tempest-cleave](signature/emiri-hisui/jade-tempest-cleave/) | Emiri Hisui | SSR | ultimate | Jade Tempest Cleave (invented) | 8 | 14 | 168x176 | center | ![](signature/emiri-hisui/jade-tempest-cleave/preview.gif) |
| [signature/mao-enka/mao-enka-basic-attack](signature/mao-enka/mao-enka-basic-attack/) | Mao Enka | SSR | basic-attack | Mao Enka basic attack (-) | 8 | 16 | 420x240 | sprite-overlay | ![](signature/mao-enka/mao-enka-basic-attack/preview-on-sprite.gif) |
| [signature/mao-enka/redline-rip](signature/mao-enka/redline-rip/) | Mao Enka | SSR | skill | Redline Rip (invented) | 8 | 16 | 168x156 | center | ![](signature/mao-enka/redline-rip/preview.gif) |
| [signature/mao-enka/enka-ranbu](signature/mao-enka/enka-ranbu/) | Mao Enka | SSR | ultimate | Enka Ranbu: Flame-Flower Wild Dance (invented) | 8 | 16 | 152x168 | center | ![](signature/mao-enka/enka-ranbu/preview.gif) |
| [signature/hotaru-ame/hotaru-ame-basic-attack](signature/hotaru-ame/hotaru-ame-basic-attack/) | Hotaru Ame | SSR | basic-attack | Hotaru Ame basic attack (-) | 8 | 16 | 420x240 | sprite-overlay | ![](signature/hotaru-ame/hotaru-ame-basic-attack/preview-on-sprite.gif) |
| [signature/hotaru-ame/hotarubi-lunge](signature/hotaru-ame/hotarubi-lunge/) | Hotaru Ame | SSR | skill | Hotarubi Lunge (invented) | 8 | 14 | 160x128 | center | ![](signature/hotaru-ame/hotarubi-lunge/preview.gif) |
| [signature/hotaru-ame/firefly-rain](signature/hotaru-ame/firefly-rain/) | Hotaru Ame | SSR | ultimate | Hotaru Ame: Firefly Rain (invented) | 7 | 12 | 156x176 | center | ![](signature/hotaru-ame/firefly-rain/preview.gif) |
| [signature/mio-aoba/mio-aoba-basic-attack](signature/mio-aoba/mio-aoba-basic-attack/) | Mio Aoba | SSR | basic-attack | Mio Aoba basic attack (-) | 8 | 16 | 420x240 | sprite-overlay | ![](signature/mio-aoba/mio-aoba-basic-attack/preview-on-sprite.gif) |
| [signature/mio-aoba/leafblade-gale](signature/mio-aoba/leafblade-gale/) | Mio Aoba | SSR | skill | Leafblade Gale (invented) | 8 | 14 | 148x168 | center | ![](signature/mio-aoba/leafblade-gale/preview.gif) |
| [signature/mio-aoba/verdant-tide](signature/mio-aoba/verdant-tide/) | Mio Aoba | SSR | ultimate | Verdant Tide Breaker (invented) | 8 | 14 | 168x140 | ground | ![](signature/mio-aoba/verdant-tide/preview.gif) |
| [signature/beniko-ran/beniko-ran-basic-attack](signature/beniko-ran/beniko-ran-basic-attack/) | Beniko Ran | SSR | basic-attack | Beniko Ran basic attack (-) | 8 | 16 | 420x240 | sprite-overlay | ![](signature/beniko-ran/beniko-ran-basic-attack/preview-on-sprite.gif) |
| [signature/beniko-ran/flamberge-wave](signature/beniko-ran/flamberge-wave/) | Beniko Ran | SSR | skill | Flamberge Wave (invented) | 8 | 12 | 140x156 | ground | ![](signature/beniko-ran/flamberge-wave/preview.gif) |
| [signature/beniko-ran/crimson-phoenix-ascension](signature/beniko-ran/crimson-phoenix-ascension/) | Beniko Ran | SSR | ultimate | Crimson Phoenix Ascension (invented) | 8 | 12 | 188x172 | center | ![](signature/beniko-ran/crimson-phoenix-ascension/preview.gif) |
<!-- SIGNATURE-INDEX:END -->

<!-- WEAPONS-INDEX:START -->
## Weapons library (basic attacks by weapon type)

Reusable basic-attack FX for every weapon type in the revamped cast (Veilforgev2 art/character-designs/cast-revamp). They're neutral whitesteel, drawn with exactly 5 indexed colours, so a character tint is a palette swap (`tint_hint` in each meta.json). Each has a `frame_map` that lines the peak up with the 4-frame attack row of the cast sheets (row 3: wind-up, strike, impact, recover; 120 ms per frame). Details: [weapons/README.md](weapons/README.md).

| Path | Name | Frames | FPS | Peak fx | Peak on sheet frame | Cell (px) | Anchor | Fits | Preview |
|---|---|---|---|---|---|---|---|---|---|
| [weapons/anchor-chain-slam](weapons/anchor-chain-slam/) | Anchor Chain Slam | 10 | 20 | 5 | 2 (impact) | 208x192 | ground | ship anchor, chain flail, giant mace slam | ![](weapons/anchor-chain-slam/preview.gif) |
| [weapons/boomerang-blade-return](weapons/boomerang-blade-return/) | Boomerang Blade Return | 8 | 16 | 6 | 3 (recover) | 304x120 | left | boomerang blades, chakram | ![](weapons/boomerang-blade-return/preview.gif) |
| [weapons/boomerang-blade-throw](weapons/boomerang-blade-throw/) | Boomerang Blade Throw | 10 | 20 | 6 | 2 (impact) | 304x120 | left | boomerang blades, chakram, thrown wing blades | ![](weapons/boomerang-blade-throw/preview.gif) |
| [weapons/broadsword-and-buckler](weapons/broadsword-and-buckler/) | Broadsword and Buckler | 8 | 16 | 4 | 2 (impact) | 192x160 | center | broadsword + buckler, sword and board, arming sword + shield | ![](weapons/broadsword-and-buckler/preview.gif) |
| [weapons/chain-flail-crack](weapons/chain-flail-crack/) | Chain Flail Crack | 8 | 16 | 3 | 1 (strike) | 208x176 | center | chain flail, meteor hammer, kusari-fundo | ![](weapons/chain-flail-crack/preview.gif) |
| [weapons/claw-rake](weapons/claw-rake/) | Claw Rake | 8 | 16 | 2 | 1 (strike) | 160x160 | center | claw gauntlets, beast claws, katar rake | ![](weapons/claw-rake/preview.gif) |
| [weapons/cleaver-chop](weapons/cleaver-chop/) | Cleaver Chop | 8 | 16 | 3 | 1 (strike) | 168x192 | center | cleaver, butcher blade, chainsaw cleaver | ![](weapons/cleaver-chop/preview.gif) |
| [weapons/compass-knife-and-map-glyph](weapons/compass-knife-and-map-glyph/) | Compass Knife and Map Glyph | 8 | 16 | 3 | 1 (strike) | 192x160 | center | compass knife + map page, cartographer magic, dagger + spell card | ![](weapons/compass-knife-and-map-glyph/preview.gif) |
| [weapons/dual-blade-flurry](weapons/dual-blade-flurry/) | Dual Blade Flurry | 10 | 20 | 6 | 2 (impact) | 176x152 | center | dual blades, twin falchions, twin katanas | ![](weapons/dual-blade-flurry/preview.gif) |
| [weapons/fist-palm-strike](weapons/fist-palm-strike/) | Fist Palm Strike | 8 | 16 | 2 | 1 (strike) | 144x144 | center | bare fists, palm strike, stone fist | ![](weapons/fist-palm-strike/preview.gif) |
| [weapons/greatsword-cleave](weapons/greatsword-cleave/) | Greatsword Cleave | 8 | 16 | 3 | 1 (strike) | 224x208 | center | greatsword, claymore, winged greatsword | ![](weapons/greatsword-cleave/preview.gif) |
| [weapons/hammer-smash-steam](weapons/hammer-smash-steam/) | Hammer Smash Steam | 8 | 16 | 3 | 1 (strike) | 200x176 | ground | war hammer, steam hammer, wrench | ![](weapons/hammer-smash-steam/preview.gif) |
| [weapons/harpoon-chain-throw](weapons/harpoon-chain-throw/) | Harpoon Chain Throw | 10 | 20 | 5 | 2 (impact) | 304x96 | left | harpoon, chain spear, kusarigama throw | ![](weapons/harpoon-chain-throw/preview.gif) |
| [weapons/hook-sword-rip](weapons/hook-sword-rip/) | Hook Sword Rip | 8 | 16 | 2 | 1 (strike) | 176x168 | center | hook sword, sickle, kama | ![](weapons/hook-sword-rip/preview.gif) |
| [weapons/katana-slash](weapons/katana-slash/) | Katana Slash | 8 | 16 | 2 | 1 (strike) | 168x144 | center | katana, odachi, longsword | ![](weapons/katana-slash/preview.gif) |
| [weapons/lance-charge](weapons/lance-charge/) | Lance Charge | 8 | 16 | 2 | 1 (strike) | 272x120 | center | lance, lance-sword, spear charge | ![](weapons/lance-charge/preview.gif) |
| [weapons/lantern-staff-pulse](weapons/lantern-staff-pulse/) | Lantern Staff Pulse | 8 | 16 | 3 | 1 (strike) | 192x192 | center | lantern staff, censer, light orb | ![](weapons/lantern-staff-pulse/preview.gif) |
| [weapons/longbow-shot](weapons/longbow-shot/) | Longbow Shot | 10 | 20 | 7 | 2 (impact) | 336x80 | left | longbow, shortbow, crossbow bolt | ![](weapons/longbow-shot/preview.gif) |
| [weapons/rapier-thrust](weapons/rapier-thrust/) | Rapier Thrust | 8 | 16 | 2 | 1 (strike) | 208x80 | center | rapier, estoc, thin sword thrust | ![](weapons/rapier-thrust/preview.gif) |
| [weapons/rifle-shot](weapons/rifle-shot/) | Rifle Shot | 8 | 16 | 1 | 0 (wind-up) | 368x80 | left | rifle, musket, handgun (scale 0.6) | ![](weapons/rifle-shot/preview.gif) |
| [weapons/scythe-reap](weapons/scythe-reap/) | Scythe Reap | 8 | 16 | 2 | 1 (strike) | 224x192 | center | scythe, scythe-sword, reaping glaive | ![](weapons/scythe-reap/preview.gif) |
| [weapons/spear-thrust](weapons/spear-thrust/) | Spear Thrust | 8 | 16 | 2 | 1 (strike) | 224x96 | center | spear, pike, naginata thrust | ![](weapons/spear-thrust/preview.gif) |
| [weapons/staff-cast](weapons/staff-cast/) | Staff Cast | 8 | 16 | 3 | 1 (strike) | 160x160 | center | staff, wand, quill staff | ![](weapons/staff-cast/preview.gif) |
| [weapons/syringe-lance-jab](weapons/syringe-lance-jab/) | Syringe Lance Jab | 8 | 16 | 2 | 1 (strike) | 232x96 | center | syringe lance, needle rapier, stinger | ![](weapons/syringe-lance-jab/preview.gif) |
| [weapons/tower-shield-bash](weapons/tower-shield-bash/) | Tower Shield Bash | 8 | 16 | 3 | 1 (strike) | 160x192 | center | tower shield, kite shield bash, shoulder charge | ![](weapons/tower-shield-bash/preview.gif) |
| [weapons/war-fan-sweep](weapons/war-fan-sweep/) | War Fan Sweep | 8 | 16 | 2 | 1 (strike) | 192x176 | center | war fan, tessen, fan blades | ![](weapons/war-fan-sweep/preview.gif) |
| [weapons/whip-sword-lash](weapons/whip-sword-lash/) | Whip Sword Lash | 10 | 20 | 5 | 2 (impact) | 288x128 | left | whip-sword, urumi, chain whip | ![](weapons/whip-sword-lash/preview.gif) |
<!-- WEAPONS-INDEX:END -->

<!-- MOVES-INDEX:START -->
## MOVES.md gap effects (Motion's move bible)

Effects for the 22 "(gap)" spots in Evol3/Veilforgev2 `art/character-designs/movesets/MOVES.md` (26 ids, because four gaps name two effects each). Tracked in issue #5. `character_id` is the game id in `veilforge-game/src/core/data.js`. The ids follow MOVES.md's wording, and Echo SFX mirrors them.

| Path | Skill name | character_id | Element | Frames | FPS | Type | Cell (px) | Anchor | Sync | Preview |
|---|---|---|---|---|---|---|---|---|---|---|
| [impacts/snip-flash](impacts/snip-flash/) | Thread Cutter: Snip | renka | fire | 8 | 20 | one-shot | 208x160 | center | hits 3 | ![](impacts/snip-flash/preview.gif) |
| [impacts/paw-print-hit-spark](impacts/paw-print-hit-spark/) | Nine Lives: Paw Strike | mikan | lightning | 7 | 20 | one-shot | 144x144 | center | hits 1 | ![](impacts/paw-print-hit-spark/preview.gif) |
| [impacts/gold-feather-burst](impacts/gold-feather-burst/) | Gold Sparrow Storm: Feather Burst | suzume | lightning | 10 | 18 | one-shot | 272x240 | center | hits 1 | ![](impacts/gold-feather-burst/preview.gif) |
| [abilities/raven-feather-burst](abilities/raven-feather-burst/) | Last Feather | rook | lightning | 12 | 16 | one-shot | 304x256 | center | hits 4 | ![](abilities/raven-feather-burst/preview.gif) |
| [impacts/glass-vial-pop](impacts/glass-vial-pop/) | Green Measure: Vial Pop | ivyne | void | 9 | 20 | one-shot | 208x208 | center | hits 1 | ![](impacts/glass-vial-pop/preview.gif) |
| [impacts/muzzle-flash](impacts/muzzle-flash/) | Standing Shot: Muzzle Flash | rook | lightning | 6 | 24 | one-shot | 192x128 | left | hits 0 | ![](impacts/muzzle-flash/preview.gif) |
| [impacts/anchor-splash](impacts/anchor-splash/) | Drop Anchor: Breaking Wave | brine | water | 10 | 18 | one-shot | 368x280 | ground | hits 1 | ![](impacts/anchor-splash/preview.gif) |
| [abilities/ink-tentacle](abilities/ink-tentacle/) | Kraken Wake | brine | water | 10 | 16 | one-shot | 384x312 | ground | hits 4 | ![](abilities/ink-tentacle/preview.gif) |
| [slashes/ink-line-trail](slashes/ink-line-trail/) | Margin Run: Ink Line | toma | lightning | 8 | 20 | one-shot | 592x112 | left | hits 2 | ![](slashes/ink-line-trail/preview.gif) |
| [abilities/chain-stitch-line](abilities/chain-stitch-line/) | Split Current: Chain Stitch | dren | water | 12 | 18 | one-shot | 304x280 | center | hits 2,4,6,8,10 | ![](abilities/chain-stitch-line/preview.gif) |
| [abilities/chain-wrap-bind](abilities/chain-wrap-bind/) | Bind the Name | vorr | lightning | 10 | 16 | one-shot | 272x352 | center | hits 3,6 | ![](abilities/chain-wrap-bind/preview.gif) |
| [slashes/golden-chain-arc](slashes/golden-chain-arc/) | Three Knots: Golden Chain | akemi | fire | 8 | 20 | one-shot | 448x344 | center | hits 2 | ![](slashes/golden-chain-arc/preview.gif) |
| [impacts/steam-burst](impacts/steam-burst/) | Steam Hammer: Piston Blast | puck | fire | 10 | 20 | one-shot | 384x216 | left | hits 1 | ![](impacts/steam-burst/preview.gif) |
| [impacts/vent-puff](impacts/vent-puff/) | Vent Puff | puck | fire | 8 | 14 | one-shot | 120x160 | ground | hits 0 | ![](impacts/vent-puff/preview.gif) |
| [abilities/golden-sound-rings-round](abilities/golden-sound-rings-round/) | Golden Toll | suzuha | light | 12 | 16 | one-shot | 352x288 | center | hits 0,4,8 | ![](abilities/golden-sound-rings-round/preview.gif) |
| [abilities/golden-sound-rings-flat](abilities/golden-sound-rings-flat/) | Koto Chord | kotone | fire | 10 | 18 | one-shot | 400x216 | left | hits 1,4,7 | ![](abilities/golden-sound-rings-flat/preview.gif) |
| [projectiles/wind-boomerang-trail](projectiles/wind-boomerang-trail/) | Errand of the Wind: Wind Trail | pell | wind | 8 | 16 | loop | 352x136 | center | hits  loop 0 pulse 0,4 | ![](projectiles/wind-boomerang-trail/preview.gif) |
| [abilities/frozen-rain-drops](abilities/frozen-rain-drops/) | Gate in the Rain: Frozen Rain | jin | water | 8 | 10 | loop | 416x264 | center | hits  loop 0 pulse 0 | ![](abilities/frozen-rain-drops/preview.gif) |
| [projectiles/fire-orb-projectile](projectiles/fire-orb-projectile/) | Burn the Last Page: Page-Fire Orb | kagari | fire | 6 | 16 | loop | 224x120 | center | hits  loop 0 pulse 0,3 | ![](projectiles/fire-orb-projectile/preview.gif) |
| [projectiles/splitting-thorn-arrow](projectiles/splitting-thorn-arrow/) | Thorn Volley | iori | nature | 10 | 20 | one-shot | 624x240 | left | hits 7 | ![](projectiles/splitting-thorn-arrow/preview.gif) |
| [magic/constellation-lines](magic/constellation-lines/) | Constellation Draw | reika | water | 12 | 14 | one-shot | 416x288 | center | hits 9 | ![](magic/constellation-lines/preview.gif) |
| [magic/starfall](magic/starfall/) | Heavenfall Chart: Starfall | reika | water | 12 | 16 | one-shot | 544x416 | ground | hits 4,6,8 | ![](magic/starfall/preview.gif) |
| [slashes/aurora-claw-trail](slashes/aurora-claw-trail/) | Aurora Fang | ginka | lightning | 10 | 20 | one-shot | 352x320 | center | hits 1,4,7 | ![](slashes/aurora-claw-trail/preview.gif) |
| [abilities/water-dome](abilities/water-dome/) | Stillwater Coil | shizuku | water | 12 | 14 | one-shot | 336x320 | ground | hits 9 | ![](abilities/water-dome/preview.gif) |

Covered by the weapons library (palette tint, so these aren't duplicated):
- `shield-bash-flash` (hinata): use [weapons/tower-shield-bash](weapons/tower-shield-bash/), tint the whitesteel ramp to sun-gold (light ramp #4a2a0c #9a6418 #e0a020 #ffd84a #fffdf0); the kit worker's signature/hinata-ori/hinata-ori-basic-attack is that tinted version.
- `water-whip-trail` (shizuku): use [weapons/whip-sword-lash](weapons/whip-sword-lash/), tint the whitesteel ramp to water (#0a1f4a #1a4fa0 #2f8fe0 #7fd8ff #e0faff); the kit worker's signature/shizuku-rei/shizuku-rei-basic-attack is that tinted version.
<!-- MOVES-INDEX:END -->

<!-- OTHERCAST-INDEX:START -->
## Other cast (R / SR, plus Kaien SSR): basic attacks and skills

The 18 revamped characters outside the SSR+/UR/LR signature kits. Each has a `basic-attack` (their weapon base from `weapons/`, recoloured and reshaped, synced to their sheet's attack row with `sync_to_sheet` and a `preview-on-sprite.gif`) and one named `skill`. Kaien is SSR in the casting tracker, so he also has an `ultimate`. Roster and sources: [signature/ROSTER.md](signature/ROSTER.md).

| Path | Character | Rarity | Skill name | Kind | Element | Frames | FPS | Cell (px) | Preview |
|---|---|---|---|---|---|---|---|---|---|
| [signature/akari/akari-basic-attack](signature/akari/akari-basic-attack/) | Akari (cast folder wynn) | SR | Akari: basic attack (tall staff with a glowing paper lantern) () | basic-attack | nature | 8 | 16 | 192x192 | ![](signature/akari/akari-basic-attack/preview-on-sprite.gif) |
| [signature/akari/living-cut](signature/akari/living-cut/) | Akari (cast folder wynn) | SR | Living Cut (game) | ultimate | nature | 10 | 12 | 352x256 | ![](signature/akari/living-cut/preview.gif) |
| [signature/aoi-ren/academy-form](signature/aoi-ren/academy-form/) | Aoi Ren | R | Academy Form (game) | ultimate | fire | 8 | 14 | 208x192 | ![](signature/aoi-ren/academy-form/preview.gif) |
| [signature/aoi-ren/aoi-ren-basic-attack](signature/aoi-ren/aoi-ren-basic-attack/) | Aoi Ren | R | Aoi Ren: basic attack (katana with a red academy tassel) () | basic-attack | fire | 8 | 16 | 168x144 | ![](signature/aoi-ren/aoi-ren-basic-attack/preview-on-sprite.gif) |
| [signature/fuyuka/antler-shot](signature/fuyuka/antler-shot/) | Fuyuka (cast folder ylva) | SR | Antler Shot (game) | ultimate | water | 10 | 14 | 352x224 | ![](signature/fuyuka/antler-shot/preview.gif) |
| [signature/fuyuka/fuyuka-basic-attack](signature/fuyuka/fuyuka-basic-attack/) | Fuyuka (cast folder ylva) | SR | Fuyuka: basic attack (antler longbow with frost-tipped arrows) () | basic-attack | water | 10 | 20 | 336x80 | ![](signature/fuyuka/fuyuka-basic-attack/preview-on-sprite.gif) |
| [signature/gin-nekomata/gin-nekomata-basic-attack](signature/gin-nekomata/gin-nekomata-basic-attack/) | Gin Nekomata | SR | Gin Nekomata: basic attack (claw gauntlets + big rough cleaver) () | basic-attack | void | 8 | 16 | 160x160 | ![](signature/gin-nekomata/gin-nekomata-basic-attack/preview-on-sprite.gif) |
| [signature/gin-nekomata/nine-lives-rend](signature/gin-nekomata/nine-lives-rend/) | Gin Nekomata | SR | Nine Lives Rend (invented) | ultimate | void | 10 | 16 | 256x224 | ![](signature/gin-nekomata/nine-lives-rend/preview.gif) |
| [signature/himari-rosa/briar-hymn](signature/himari-rosa/briar-hymn/) | Himari Rosa | SR | Briar Hymn (game) | ultimate | nature | 10 | 12 | 352x256 | ![](signature/himari-rosa/briar-hymn/preview.gif) |
| [signature/himari-rosa/himari-rosa-basic-attack](signature/himari-rosa/himari-rosa-basic-attack/) | Himari Rosa | SR | Himari Rosa: basic attack (white winged greatsword) () | basic-attack | nature | 8 | 16 | 224x208 | ![](signature/himari-rosa/himari-rosa-basic-attack/preview-on-sprite.gif) |
| [signature/hinata-ori/autumn-stand](signature/hinata-ori/autumn-stand/) | Hinata Ori | R | Autumn Stand (game) | ultimate | nature | 8 | 14 | 224x208 | ![](signature/hinata-ori/autumn-stand/preview.gif) |
| [signature/hinata-ori/hinata-ori-basic-attack](signature/hinata-ori/hinata-ori-basic-attack/) | Hinata Ori | R | Hinata Ori: basic attack (bronze tower shield (sunflower crest) + short sword) () | basic-attack | nature | 8 | 16 | 160x192 | ![](signature/hinata-ori/hinata-ori-basic-attack/preview-on-sprite.gif) |
| [signature/kaien/chain-pin](signature/kaien/chain-pin/) | Kaien (cast folder dren) | SSR | Chain Pin (game) | skill | water | 10 | 16 | 288x208 | ![](signature/kaien/chain-pin/preview.gif) |
| [signature/kaien/green-chain](signature/kaien/green-chain/) | Kaien (cast folder dren) | SSR | Green Chain (game) | ultimate | water | 12 | 12 | 416x280 | ![](signature/kaien/green-chain/preview.gif) |
| [signature/kaien/kaien-basic-attack](signature/kaien/kaien-basic-attack/) | Kaien (cast folder dren) | SSR | Kaien: basic attack (huge chain-needle harpoon spear on a chain) () | basic-attack | water | 10 | 20 | 304x96 | ![](signature/kaien/kaien-basic-attack/preview-on-sprite.gif) |
| [signature/kairi/kairi-basic-attack](signature/kairi/kairi-basic-attack/) | Kairi (cast folder brine) | SR | Kairi: basic attack (giant iron ship anchor on a chain) () | basic-attack | water | 10 | 20 | 208x192 | ![](signature/kairi/kairi-basic-attack/preview-on-sprite.gif) |
| [signature/kairi/kraken-wake](signature/kairi/kraken-wake/) | Kairi (cast folder brine) | SR | Kraken Wake (game) | ultimate | water | 10 | 14 | 352x224 | ![](signature/kairi/kraken-wake/preview.gif) |
| [signature/kotone-kin/kotone-kin-basic-attack](signature/kotone-kin/kotone-kin-basic-attack/) | Kotone Kin | SR | Kotone Kin: basic attack (golden broadsword + small round gold buckler) () | basic-attack | lightning | 8 | 16 | 192x160 | ![](signature/kotone-kin/kotone-kin-basic-attack/preview-on-sprite.gif) |
| [signature/kotone-kin/sunlit-arc](signature/kotone-kin/sunlit-arc/) | Kotone Kin | SR | Sunlit Arc (game) | ultimate | lightning | 10 | 14 | 352x240 | ![](signature/kotone-kin/sunlit-arc/preview.gif) |
| [signature/seiran/green-measure](signature/seiran/green-measure/) | Seiran (cast folder ivyne) | SR | Green Measure (game) | ultimate | void | 10 | 14 | 352x224 | ![](signature/seiran/green-measure/preview.gif) |
| [signature/seiran/seiran-basic-attack](signature/seiran/seiran-basic-attack/) | Seiran (cast folder ivyne) | SR | Seiran: basic attack (long syringe lance with glowing green serum) () | basic-attack | void | 8 | 16 | 232x96 | ![](signature/seiran/seiran-basic-attack/preview-on-sprite.gif) |
| [signature/shizuku-rei/glacier-line](signature/shizuku-rei/glacier-line/) | Shizuku Rei | SR | Glacier Line (game) | ultimate | water | 10 | 14 | 352x240 | ![](signature/shizuku-rei/glacier-line/preview.gif) |
| [signature/shizuku-rei/shizuku-rei-basic-attack](signature/shizuku-rei/shizuku-rei-basic-attack/) | Shizuku Rei | SR | Shizuku Rei: basic attack (segmented water-whip sword) () | basic-attack | water | 10 | 20 | 288x128 | ![](signature/shizuku-rei/shizuku-rei-basic-attack/preview-on-sprite.gif) |
| [signature/sora-ao/skybreak](signature/sora-ao/skybreak/) | Sora Ao | SR | Skybreak (game) | ultimate | lightning | 10 | 14 | 352x272 | ![](signature/sora-ao/skybreak/preview.gif) |
| [signature/sora-ao/sora-ao-basic-attack](signature/sora-ao/sora-ao-basic-attack/) | Sora Ao | SR | Sora Ao: basic attack (long double-edged lance-sword) () | basic-attack | lightning | 8 | 16 | 272x120 | ![](signature/sora-ao/sora-ao-basic-attack/preview-on-sprite.gif) |
| [signature/sumire-hai/sumire-hai-basic-attack](signature/sumire-hai/sumire-hai-basic-attack/) | Sumire Hai | R | Sumire Hai: basic attack (scythe-sword with a curved blade) () | basic-attack | water | 8 | 16 | 224x192 | ![](signature/sumire-hai/sumire-hai-basic-attack/preview-on-sprite.gif) |
| [signature/sumire-hai/wisteria-ash-rain](signature/sumire-hai/wisteria-ash-rain/) | Sumire Hai | R | Wisteria Ash Rain (invented) | ultimate | water | 8 | 12 | 224x224 | ![](signature/sumire-hai/wisteria-ash-rain/preview.gif) |
| [signature/suzume-kogane/gatefall](signature/suzume-kogane/gatefall/) | Suzume Kogane | SR | Gatefall (game) | ultimate | fire | 10 | 14 | 352x272 | ![](signature/suzume-kogane/gatefall/preview.gif) |
| [signature/suzume-kogane/suzume-kogane-basic-attack](signature/suzume-kogane/suzume-kogane-basic-attack/) | Suzume Kogane | SR | Suzume Kogane: basic attack (two short heavy falchions) () | basic-attack | fire | 10 | 20 | 176x152 | ![](signature/suzume-kogane/suzume-kogane-basic-attack/preview-on-sprite.gif) |
| [signature/tetsu/steam-hammer](signature/tetsu/steam-hammer/) | Tetsu (cast folder puck) | SR | Steam Hammer (game) | ultimate | fire | 10 | 14 | 352x256 | ![](signature/tetsu/steam-hammer/preview.gif) |
| [signature/tetsu/tetsu-basic-attack](signature/tetsu/tetsu-basic-attack/) | Tetsu (cast folder puck) | SR | Tetsu: basic attack (huge steam hammer / giant wrench) () | basic-attack | fire | 8 | 16 | 200x176 | ![](signature/tetsu/tetsu-basic-attack/preview-on-sprite.gif) |
| [signature/toma-arata/mapped-step](signature/toma-arata/mapped-step/) | Toma Arata | R | Mapped Step (game) | ultimate | lightning | 8 | 14 | 256x176 | ![](signature/toma-arata/mapped-step/preview.gif) |
| [signature/toma-arata/toma-arata-basic-attack](signature/toma-arata/toma-arata-basic-attack/) | Toma Arata | R | Toma Arata: basic attack (compass knife + glowing map page) () | basic-attack | lightning | 8 | 16 | 192x160 | ![](signature/toma-arata/toma-arata-basic-attack/preview-on-sprite.gif) |
| [signature/tsubame/hawk-dive](signature/tsubame/hawk-dive/) | Tsubame (cast folder pell) | R | Hawk Dive (game) | ultimate | lightning | 8 | 14 | 240x216 | ![](signature/tsubame/hawk-dive/preview.gif) |
| [signature/tsubame/tsubame-basic-attack](signature/tsubame/tsubame-basic-attack/) | Tsubame (cast folder pell) | R | Tsubame: basic attack (two curved wing-shaped boomerang blades) () | basic-attack | lightning | 10 | 20 | 304x120 | ![](signature/tsubame/tsubame-basic-attack/preview-on-sprite.gif) |
| [signature/yoru-shiro/white-hour](signature/yoru-shiro/white-hour/) | Yoru Shiro | SR | White Hour (game) | ultimate | void | 10 | 14 | 352x256 | ![](signature/yoru-shiro/white-hour/preview.gif) |
| [signature/yoru-shiro/yoru-shiro-basic-attack](signature/yoru-shiro/yoru-shiro-basic-attack/) | Yoru Shiro | SR | Yoru Shiro: basic attack (black bastard sword engraved with a silver moon) () | basic-attack | void | 8 | 16 | 224x208 | ![](signature/yoru-shiro/yoru-shiro-basic-attack/preview-on-sprite.gif) |
<!-- OTHERCAST-INDEX:END -->

<!-- REQUESTS-INDEX:START -->
## Shared FX requested by the live game (veilforge-game ART-REQUESTS section 5)
| Effect | Folder | Frames | Notes |
|---|---|---|---|
| Armour Break | `impacts/armour-break/` | 12f @16, peak f5 | A gold heater shield forms over the enemy, cracks, then shatters. Anchor: enemy centre. |
| Screen Cut | `impacts/screen-cut/` | 8f @20, peak f2 | One slanted white cut across the whole view, 320x180 art px (640x360). Layer: ui. Scale it to cover the battle view. |
<!-- REQUESTS-INDEX:END -->
