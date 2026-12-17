# Signature FX roster (SSR / UR / LR)

Character-specific signature effects for Veilforge's top rarities. Each effect lives in `signature/<character-slug>/<effect-id>/` with the same files and meta.json schema as the rest of the library ([study/meta-schema.md](../study/meta-schema.md)), plus `character`, `character_id`, `rarity`, `rarity_source`, `name_source` (game or invented) and `element_source`.

Compiled by Forge FX on 2026-12-16 from Evol3/Veilforgev2 at commit b9d8ae2 (read-only). Paths below are in Veilforgev2 unless noted.

## How rarity was decided (read this first)
Veilforge has two rarity systems in play, so some labels conflict:
- **Live game code** (`src/game/types.ts`, `src/game/data.ts`) uses Spark / Blaze / Nova / Eclipse. `AGENTS.md` line 358 maps them as "SSR Eclipse", "SR Nova", "R" = Spark + Blaze.
- **Design docs** (`art/character-designs/README.md` lines 92-104, `CLAUDE.md` line 11) use N / R / SR / SSR / UR / LR, as Raf asked, and name one LR and three URs from Claude's prototype. `art/spritesheets/women/ROSTER.md` stamps SR / SSR / UR on the 16 new women.
- Claude's local prototype (`/workspace/claude-proto/src/core/data.js` on the shared box, not in Veilforgev2) also lists rarities. Mizuki, Shiden, Kohaku, Jin and Garan were SSR there but Nova (SR) in the game; **Raf confirmed them as SSR on 2026-12-16**.

## Confirmed roster

| Character | Rarity | Element | Weapon / role | Game skill names | Look & colours | Sources |
|---|---|---|---|---|---|---|
| **Nyxara Mikazuki** (id `nyxara`) | **LR** | void | crescent sword, Finisher | Moonfall (skill + ult), Crescent Step (strike), passive Moon Debt; banner weapon "Moonhunt Eclipse" | silver-white hair, black/navy coat, pale moon blade, violet glow | rarity: art/character-designs/README.md l.99, CLAUDE.md l.11; element/role/skill: src/game/data.ts l.33; ult: src/game/kits.ts l.52; look: art/spritesheets/nyxara.jpg |
| **Homura Infernum** (id `kael`) | **UR** | fire (flame) | dragon arm, Vanguard | Ember Throne (skill), Dragonwake (ult), passive Ember Crown | black hair, dark armour, crimson-orange lava dragon arm | rarity: design README l.100; data.ts l.51; kits.ts l.80; art/spritesheets/kael.jpg |
| **Seraphine Shion** (id `seraphine`) | **UR** | nature (bloom) | needle/quill blade, Warden | Margin Note (skill), Unwritten End (ult), passive Margin | dark violet hair, white-silver dress, ink and petals | rarity: design README l.101; data.ts l.69; kits.ts l.107; art/spritesheets/seraphine.jpg |
| **Vorr** (id `vorr`) | **UR** | lightning (storm) | chains, Bulwark (oni) | Star Chain (skill + ult), passive The Bargain | white hair, horns, dark armour, iron chains | rarity: design README l.102; data.ts l.87; kits.ts l.135; art/spritesheets/vorr.jpg |
| **Shirase Kuren** | **UR** | none assigned (visual: crimson) | crimson glowing greatsword | none in game | black hair with white streak, burgundy dress-armour | art/spritesheets/women/ROSTER.md; art/character-designs/README.md l.13; art/spritesheets/women/shirase-kuren.jpg |
| **Renka Kuro** | **UR** | none assigned (visual: ruby/gold) | ruby glowing greatsword | none in game | black bob, crimson and gold dress | women/ROSTER.md; design README l.15; women/renka-kuro.jpg |
| **Kuroha** (id `sable`) | **SSR** (Eclipse) | void | hooked blade, Finisher | Mute Hook | black hair, one eye stitched shut, dark coat | data.ts l.303 (rarity "eclipse") + AGENTS.md l.358 (Eclipse = SSR); design README l.104 says she is *not* UR/LR |
| **Emiri Hisui** | **SSR** | none assigned (visual: jade) | jade glowing greatsword | none in game | orange side braid, emerald crop top | women/ROSTER.md; design README l.13; women/emiri-hisui.jpg |
| **Mao Enka** | **SSR** | none assigned (visual: magenta) | magenta energy greatsword | none in game | spiky magenta hair, cropped jacket | women/ROSTER.md; design README l.14; women/mao-enka.jpg |
| **Hotaru Ame** | **SSR** | none assigned (visual: amber) | amber glowing sword | none in game | curly auburn ponytail, mustard coat | women/ROSTER.md; design README l.15; women/hotaru-ame.jpg |
| **Mio Aoba** | **SSR** | none assigned (visual: teal) | teal glowing greatsword | none in game | mint hair, black crop top | women/ROSTER.md; design README l.16; women/mio-aoba.jpg |
| **Beniko Ran** | **SSR** | none assigned (visual: gold-crimson) | gold-crimson glowing sword | none in game | long dark-red hair, gold and red armour | women/ROSTER.md; design README l.16; women/beniko-ran.jpg |
| **Mizuki** (id `mira`) | **SSR** | water (tide) | rapier, Duelist | Coral Waltz (skill), Third Tide (ult), Tide Feint, Black Lunge, passive Riptide | black twin-tail hair, dark teal coat, rapier | rarity: Raf confirmed 2026-12-16 (also SSR in Claude's prototype data.js l.12; Nova in data.ts); data.ts l.105; kits.ts l.143-168; art/spritesheets/mira.jpg |
| **Shiden** (id `rook`) | **SSR** | lightning (storm) | rifle, Marksman | Ash Line | black hair, grey trench coat, long rifle | rarity: Raf confirmed 2026-12-16; data.ts l.123; art/spritesheets/rook.jpg |
| **Kohaku** (id `lunette`) | **SSR** | nature (bloom) | curved blade, Skirmisher (fox) | Ribbon Theft | cream-pink hair, fox ears and tails, pink dress | rarity: Raf confirmed 2026-12-16; data.ts l.141; art/spritesheets/lunette.jpg |
| **Jin Kurogane** (id `jin`) | **SSR** | fire (flame) | twin katanas, Duelist | Rain Cut | black hair, dark crimson cloak, two blades | rarity: Raf confirmed 2026-12-16; data.ts l.159; art/spritesheets/jin.jpg |
| **Garan** (id `halden`) | **SSR** | nature (bloom) | prayer beads, Warden (stone monk) | Planet Bead | grey temple-stone skin, olive-brown robe, bead necklace | rarity: Raf confirmed 2026-12-16; data.ts l.177; art/spritesheets/halden.jpg |

Note: Nyxara, Homura, Seraphine and Vorr are also "eclipse" in data.ts, which AGENTS.md labels SSR. The LR/UR labels come from the design docs and Raf's N-LR scheme; I followed those.

## Signature effects made

All 17 confirmed SSR/UR/LR characters have at least one effect (18 effects). Nothing is left on the roster.

| Character | Rarity | Effect | Skill (source) | Frames @ fps | Sync (peak / hits) |
|---|---|---|---|---|---|
| Nyxara Mikazuki | LR | [moonhunt-eclipse-charge](nyxara-mikazuki/moonhunt-eclipse-charge/) | Moonhunt Eclipse (invented, named after her banner weapon) | 8 @ 12 | 4 / — (charge) |
| Nyxara Mikazuki | LR | [moonfall](nyxara-mikazuki/moonfall/) | Moonfall (game), v2 LR showpiece, cell 272x208 | 12 @ 12 | 4 / 3,4,5 |
| Homura Infernum | UR | [dragonwake](homura-infernum/dragonwake/) | Dragonwake (game) | 8 @ 12 | 3 / 2,4 |
| Seraphine Shion | UR | [unwritten-end](seraphine-shion/unwritten-end/) | Unwritten End (game) | 8 @ 12 | 3 / 3 |
| Vorr | UR | [star-chain](vorr/star-chain/) | Star Chain (game) | 8 @ 14 | 3 / 3,4 |
| Shirase Kuren | UR | [crimson-requiem](shirase-kuren/crimson-requiem/) | Crimson Requiem (invented) | 8 @ 16 | 3 / 1,2,3 |
| Renka Kuro | UR | [ruby-lotus-severance](renka-kuro/ruby-lotus-severance/) | Ruby Lotus Severance (invented) | 8 @ 14 | 3 / 2,3,4 |
| Kuroha | SSR | [mute-hook](kuroha/mute-hook/) | Mute Hook (game) | 8 @ 14 | 3 / 3 |
| Emiri Hisui | SSR | [jade-tempest-cleave](emiri-hisui/jade-tempest-cleave/) | Jade Tempest Cleave (invented) | 8 @ 14 | 3 / 1,3 |
| Mao Enka | SSR | [enka-ranbu](mao-enka/enka-ranbu/) | Enka Ranbu: Flame-Flower Wild Dance (invented) | 8 @ 16 | 3 / 1,2,3 |
| Hotaru Ame | SSR | [firefly-rain](hotaru-ame/firefly-rain/) | Hotaru Ame: Firefly Rain (invented) | 7 @ 12 | 3 / 3 |
| Mio Aoba | SSR | [verdant-tide](mio-aoba/verdant-tide/) | Verdant Tide Breaker (invented) | 8 @ 14 | 3 / 2,3 |
| Beniko Ran | SSR | [crimson-phoenix-ascension](beniko-ran/crimson-phoenix-ascension/) | Crimson Phoenix Ascension (invented) | 8 @ 12 | 3 / 2,4 |
| Mizuki | SSR | [third-tide](mizuki/third-tide/) | Third Tide (game ult) | 8 @ 16 | 4 / 1,2,3 |
| Shiden | SSR | [ash-line](shiden/ash-line/) | Ash Line (game) | 8 @ 16 | 2 / 2 |
| Kohaku | SSR | [ribbon-theft](kohaku/ribbon-theft/) | Ribbon Theft (game) | 8 @ 12 | 3 / 3 |
| Jin Kurogane | SSR | [rain-cut](jin-kurogane/rain-cut/) | Rain Cut (game) | 8 @ 16 | 3 / 1,2 |
| Garan | SSR | [planet-bead](garan/planet-bead/) | Planet Bead (game) | 8 @ 12 | 3 / 3,4 |

All chants are invented (the game has none yet). Every invented name is marked `"name_source": "invented"` in meta.json.

## Character accent ramps
Added on top of study/element-palettes.md (defined in `signature/_pipeline/sig_build.py`):

| Ramp | Character | Colours |
|---|---|---|
| moon | Nyxara | #0e0820 #2a1850 #5a3aa0 #9a7ae0 #cfc0ff #f0ecff #ffffff |
| ink + mint | Seraphine | #100c28 #2a2058 #4a3a8c #8a78c8 #d0c8f0 / #1f5a4a #4fb88a #a8f0c8 |
| iron | Vorr (chain links) | #34343e #6a6a78 #a8a8b8 |
| hush | Kuroha | #0a0610 #24142e #4a2a5e #7a5a96 #b8a8c8 #f4f0ff |
| ruby | Shirase, Renka | #2e0610 #7a0e22 #c81830 #ff4050 #ff9a9a #fff0f0 |
| magenta | Mao (never pure #FF00FF) | #2e0828 #7a1460 #c8289a #ff5ac8 #ffb0ec #fff0fc |
| jade | Emiri | #0a2a1e #14664a #22a870 #5ae8a0 #c0ffe0 #f4fff8 |
| amber + rain | Hotaru | #3a1a06 #8a4a0c #d8861a #ffc040 #ffe890 #fffbe8 / #1a2a4a #3a5a8a #8ab0d8 |
| teal | Mio | #06242a #0c5a66 #14a0a8 #4ae0d8 #b0fff4 #f0fffe |

<!-- OTHERCAST:START -->
## Other cast (R/SR)

Added by Forge FX on 2026-12-17. These are the 18 revamped characters outside the SSR+/UR/LR kits above (Gamer's cast revamp, Veilforgev2 `art/character-designs/cast-revamp/`). Each has a `<slug>-basic-attack` (built from its `weapons/` base, recoloured and reshaped, with `sync_to_sheet` for the sheet's attack row and a `preview-on-sprite.gif`) and one named effect. For the 16 characters in the live game, that named effect uses the **ultimate name from the live game** (veilforge-game `src/core/data.js` at 13fd501), so it can replace the shared per-element ultimate (HANDOFF task 4d). Gin and Sumire aren't in the live game, so their names are invented.

**Rarity check (17 Dec):** Kaien (`dren`) is **SSR** in both the casting tracker and the live game (a raid reward), so he also gets an ultimate. Everyone else is R or SR. Effect ids are unique across the repo because veilforge-game's `tools/effects/effects.py` keys effects by `id`.

| Character | Rarity | Element (source) | Weapon | Effects | Sources |
|---|---|---|---|---|---|
| **Aoi Ren** (cast `aoi`, live id `aoi`) | **R** | fire (live game data.js: fire; casting tracker says flame) | katana with a red academy tassel | [aoi-ren-basic-attack](aoi-ren/aoi-ren-basic-attack/) (basic-attack: from weapons/katana-slash)<br>[academy-form](aoi-ren/academy-form/) (ultimate: Academy Form, game) | rarity: docs/casting/roster-tracker.md (17 Dec 2026) and live game veilforge-game/src/core/data.js (Evol3/Veilforgev2 @13fd501) agree; look/weapon: Veilforgev2 art/character-designs/cast-revamp/README.md + `aoi/` (design.png, sheet.png row 3) |
| **Kairi** (cast `brine`, live id `brine`) | **SR** | water (live game data.js: water; casting tracker says tide) | giant iron ship anchor on a chain | [kairi-basic-attack](kairi/kairi-basic-attack/) (basic-attack: from weapons/anchor-chain-slam)<br>[kraken-wake](kairi/kraken-wake/) (ultimate: Kraken Wake, game) | rarity: docs/casting/roster-tracker.md (17 Dec 2026) and live game veilforge-game/src/core/data.js (Evol3/Veilforgev2 @13fd501) agree; look/weapon: Veilforgev2 art/character-designs/cast-revamp/README.md + `brine/` (design.png, sheet.png row 3) |
| **Kaien** (cast `dren`, live id `dren`) | **SSR** | water (live game data.js: water; casting tracker says tide) | huge chain-needle harpoon spear on a chain | [kaien-basic-attack](kaien/kaien-basic-attack/) (basic-attack: from weapons/harpoon-chain-throw)<br>[chain-pin](kaien/chain-pin/) (skill: Chain Pin, game)<br>[green-chain](kaien/green-chain/) (ultimate: Green Chain, game) | rarity: docs/casting/roster-tracker.md (17 Dec 2026) and live game veilforge-game/src/core/data.js (Evol3/Veilforgev2 @13fd501) agree; look/weapon: Veilforgev2 art/character-designs/cast-revamp/README.md + `dren/` (design.png, sheet.png row 3) |
| **Seiran** (cast `ivyne`, live id `ivyne`) | **SR** | void (live game data.js: void; casting tracker says void) | long syringe lance with glowing green serum | [seiran-basic-attack](seiran/seiran-basic-attack/) (basic-attack: from weapons/syringe-lance-jab)<br>[green-measure](seiran/green-measure/) (ultimate: Green Measure, game) | rarity: docs/casting/roster-tracker.md (17 Dec 2026) and live game veilforge-game/src/core/data.js (Evol3/Veilforgev2 @13fd501) agree; look/weapon: Veilforgev2 art/character-designs/cast-revamp/README.md + `ivyne/` (design.png, sheet.png row 3) |
| **Tsubame** (cast `pell`, live id `pell`) | **R** | lightning (live game data.js: storm; casting tracker says storm) | two curved wing-shaped boomerang blades | [tsubame-basic-attack](tsubame/tsubame-basic-attack/) (basic-attack: from weapons/boomerang-blade-throw)<br>[hawk-dive](tsubame/hawk-dive/) (ultimate: Hawk Dive, game) | rarity: docs/casting/roster-tracker.md (17 Dec 2026) and live game veilforge-game/src/core/data.js (Evol3/Veilforgev2 @13fd501) agree; look/weapon: Veilforgev2 art/character-designs/cast-revamp/README.md + `pell/` (design.png, sheet.png row 3) |
| **Tetsu** (cast `puck`, live id `puck`) | **SR** | fire (live game data.js: fire; casting tracker says flame) | huge steam hammer / giant wrench | [tetsu-basic-attack](tetsu/tetsu-basic-attack/) (basic-attack: from weapons/hammer-smash-steam)<br>[steam-hammer](tetsu/steam-hammer/) (ultimate: Steam Hammer, game) | rarity: docs/casting/roster-tracker.md (17 Dec 2026) and live game veilforge-game/src/core/data.js (Evol3/Veilforgev2 @13fd501) agree; look/weapon: Veilforgev2 art/character-designs/cast-revamp/README.md + `puck/` (design.png, sheet.png row 3) |
| **Toma Arata** (cast `toma`, live id `toma`) | **R** | lightning (live game data.js: storm; casting tracker says storm) | compass knife + glowing map page | [toma-arata-basic-attack](toma-arata/toma-arata-basic-attack/) (basic-attack: from weapons/compass-knife-and-map-glyph)<br>[mapped-step](toma-arata/mapped-step/) (ultimate: Mapped Step, game) | rarity: docs/casting/roster-tracker.md (17 Dec 2026) and live game veilforge-game/src/core/data.js (Evol3/Veilforgev2 @13fd501) agree; look/weapon: Veilforgev2 art/character-designs/cast-revamp/README.md + `toma/` (design.png, sheet.png row 3) |
| **Akari** (cast `wynn`, live id `wynn`) | **SR** | nature (live game data.js: grass; casting tracker says bloom) | tall staff with a glowing paper lantern | [akari-basic-attack](akari/akari-basic-attack/) (basic-attack: from weapons/lantern-staff-pulse)<br>[living-cut](akari/living-cut/) (ultimate: Living Cut, game) | rarity: docs/casting/roster-tracker.md (17 Dec 2026) and live game veilforge-game/src/core/data.js (Evol3/Veilforgev2 @13fd501) agree; look/weapon: Veilforgev2 art/character-designs/cast-revamp/README.md + `wynn/` (design.png, sheet.png row 3) |
| **Fuyuka** (cast `ylva`, live id `ylva`) | **SR** | water (live game data.js: water; casting tracker says tide) | antler longbow with frost-tipped arrows | [fuyuka-basic-attack](fuyuka/fuyuka-basic-attack/) (basic-attack: from weapons/longbow-shot)<br>[antler-shot](fuyuka/antler-shot/) (ultimate: Antler Shot, game) | rarity: docs/casting/roster-tracker.md (17 Dec 2026) and live game veilforge-game/src/core/data.js (Evol3/Veilforgev2 @13fd501) agree; look/weapon: Veilforgev2 art/character-designs/cast-revamp/README.md + `ylva/` (design.png, sheet.png row 3) |
| **Gin Nekomata** (cast `gin-nekomata`, live id `gin-nekomata`) | **SR** | void (casting tracker: void (not in the live game); casting tracker says void) | claw gauntlets + big rough cleaver | [gin-nekomata-basic-attack](gin-nekomata/gin-nekomata-basic-attack/) (basic-attack: from weapons/claw-rake)<br>[nine-lives-rend](gin-nekomata/nine-lives-rend/) (ultimate: Nine Lives Rend, invented) | rarity: docs/casting/roster-tracker.md (17 Dec 2026); not in the live game (veilforge-game); look/weapon: Veilforgev2 art/character-designs/cast-revamp/README.md + `gin-nekomata/` (design.png, sheet.png row 3) |
| **Himari Rosa** (cast `himari-rosa`, live id `himari`) | **SR** | nature (live game data.js: grass; casting tracker says bloom) | white winged greatsword | [himari-rosa-basic-attack](himari-rosa/himari-rosa-basic-attack/) (basic-attack: from weapons/greatsword-cleave)<br>[briar-hymn](himari-rosa/briar-hymn/) (ultimate: Briar Hymn, game) | rarity: docs/casting/roster-tracker.md (17 Dec 2026) and live game veilforge-game/src/core/data.js (Evol3/Veilforgev2 @13fd501) agree; look/weapon: Veilforgev2 art/character-designs/cast-revamp/README.md + `himari-rosa/` (design.png, sheet.png row 3) |
| **Hinata Ori** (cast `hinata-ori`, live id `hinata`) | **R** | nature (live game data.js: grass; casting tracker says bloom) | bronze tower shield (sunflower crest) + short sword | [hinata-ori-basic-attack](hinata-ori/hinata-ori-basic-attack/) (basic-attack: from weapons/tower-shield-bash)<br>[autumn-stand](hinata-ori/autumn-stand/) (ultimate: Autumn Stand, game) | rarity: docs/casting/roster-tracker.md (17 Dec 2026) and live game veilforge-game/src/core/data.js (Evol3/Veilforgev2 @13fd501) agree; look/weapon: Veilforgev2 art/character-designs/cast-revamp/README.md + `hinata-ori/` (design.png, sheet.png row 3) |
| **Kotone Kin** (cast `kotone-kin`, live id `kotone`) | **SR** | lightning (live game data.js: storm; casting tracker says flame) | golden broadsword + small round gold buckler | [kotone-kin-basic-attack](kotone-kin/kotone-kin-basic-attack/) (basic-attack: from weapons/broadsword-and-buckler)<br>[sunlit-arc](kotone-kin/sunlit-arc/) (ultimate: Sunlit Arc, game) | rarity: docs/casting/roster-tracker.md (17 Dec 2026) and live game veilforge-game/src/core/data.js (Evol3/Veilforgev2 @13fd501) agree; look/weapon: Veilforgev2 art/character-designs/cast-revamp/README.md + `kotone-kin/` (design.png, sheet.png row 3) |
| **Shizuku Rei** (cast `shizuku-rei`, live id `shizuku`) | **SR** | water (live game data.js: water; casting tracker says tide) | segmented water-whip sword | [shizuku-rei-basic-attack](shizuku-rei/shizuku-rei-basic-attack/) (basic-attack: from weapons/whip-sword-lash)<br>[glacier-line](shizuku-rei/glacier-line/) (ultimate: Glacier Line, game) | rarity: docs/casting/roster-tracker.md (17 Dec 2026) and live game veilforge-game/src/core/data.js (Evol3/Veilforgev2 @13fd501) agree; look/weapon: Veilforgev2 art/character-designs/cast-revamp/README.md + `shizuku-rei/` (design.png, sheet.png row 3) |
| **Sora Ao** (cast `sora-ao`, live id `sora`) | **SR** | lightning (live game data.js: storm; casting tracker says storm) | long double-edged lance-sword | [sora-ao-basic-attack](sora-ao/sora-ao-basic-attack/) (basic-attack: from weapons/lance-charge)<br>[skybreak](sora-ao/skybreak/) (ultimate: Skybreak, game) | rarity: docs/casting/roster-tracker.md (17 Dec 2026) and live game veilforge-game/src/core/data.js (Evol3/Veilforgev2 @13fd501) agree; look/weapon: Veilforgev2 art/character-designs/cast-revamp/README.md + `sora-ao/` (design.png, sheet.png row 3) |
| **Sumire Hai** (cast `sumire-hai`, live id `sumire-hai`) | **R** | water (casting tracker: tide (not in the live game); casting tracker says tide) | scythe-sword with a curved blade | [sumire-hai-basic-attack](sumire-hai/sumire-hai-basic-attack/) (basic-attack: from weapons/scythe-reap)<br>[wisteria-ash-rain](sumire-hai/wisteria-ash-rain/) (ultimate: Wisteria Ash Rain, invented) | rarity: docs/casting/roster-tracker.md (17 Dec 2026); not in the live game (veilforge-game); look/weapon: Veilforgev2 art/character-designs/cast-revamp/README.md + `sumire-hai/` (design.png, sheet.png row 3) |
| **Suzume Kogane** (cast `suzume-kogane`, live id `suzume`) | **SR** | fire (live game data.js: fire; casting tracker says storm) | two short heavy falchions | [suzume-kogane-basic-attack](suzume-kogane/suzume-kogane-basic-attack/) (basic-attack: from weapons/dual-blade-flurry)<br>[gatefall](suzume-kogane/gatefall/) (ultimate: Gatefall, game) | rarity: docs/casting/roster-tracker.md (17 Dec 2026) and live game veilforge-game/src/core/data.js (Evol3/Veilforgev2 @13fd501) agree; look/weapon: Veilforgev2 art/character-designs/cast-revamp/README.md + `suzume-kogane/` (design.png, sheet.png row 3) |
| **Yoru Shiro** (cast `yoru-shiro`, live id `yoru`) | **SR** | void (live game data.js: void; casting tracker says storm) | black bastard sword engraved with a silver moon | [yoru-shiro-basic-attack](yoru-shiro/yoru-shiro-basic-attack/) (basic-attack: from weapons/greatsword-cleave)<br>[white-hour](yoru-shiro/white-hour/) (ultimate: White Hour, game) | rarity: docs/casting/roster-tracker.md (17 Dec 2026) and live game veilforge-game/src/core/data.js (Evol3/Veilforgev2 @13fd501) agree; look/weapon: Veilforgev2 art/character-designs/cast-revamp/README.md + `yoru-shiro/` (design.png, sheet.png row 3) |
<!-- OTHERCAST:END -->
