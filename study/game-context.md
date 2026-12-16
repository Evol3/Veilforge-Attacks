# Game context for FX (Veilforge, Evol3/Veilforgev2)

> **Placeholder warning (per Raf, 2026-12-16):** the story content (chapters, stage names, regions, blurbs and the story/casting statuses) is a placeholder and will be heavily reworked. Stage FX are therefore named and designed by **generic biome or mood** (ash-fall, snowfall-frost, festival-lantern-sparks, void-wisps, rain), not by chapter or stage name, and meta.json `fits` lists biome types first, with current stages only as examples. The solid foundations FX can rely on are the art style, the UI palette (gold `#e8c56b`, rift red `#e23d4a`, violet moon), the five elements, the rarity tiers, the gacha/summon flow and the engine battle states (atkBuff, defDown, marked, heal, crit, gauge, level, stars).

Researched 2026-12-16 by Forge FX from Veilforgev2 `main` @ `b9d8ae2` (read-only; nothing pushed there) and Claude's local prototype at `/workspace/claude-proto` (shared box only, not in Veilforgev2). Use this before making any non-attack FX so effects fit the game instead of looking generic.

## 1. Look and colours
- UI palette, `src/styles.css` l.4-23: ink `#07080c`, deep `#10131a`, panel `#171b26`, line `#2c3344`, bone `#f3efe4`, mist `#9aa3b5`, **gold `#e8c56b`** (primary accent), gold-dim `#8c7040`, **rift `#e23d4a`** (summon/danger red). Fonts Russo One (display) + Outfit.
- Element colours (same file): flame `#e07a3d`, tide `#3aa0d8`, storm `#d6b15a` (storm is **gold-yellow**, not blue), void `#b9a6e8` (lavender), bloom `#6dbf7a`.
- The live game has five elements only: flame / tide / storm / void / bloom (`src/game/types.ts` l.2). Our ramp names map: flame→fire, tide→water, storm→lightning, void→void, bloom→nature (+petal).
- Backgrounds in the live game: `public/veilforge/altar.jpg` (1008x1792, a gold lightning ring around a crimson rift above a stone altar, embers, black cathedral) used on Home, the app shell and the summon anticipation; `public/veilforge/entrance.jpg` (huge violet cracked moon, purple ruins, Nyxara vs Homura) used on the title/entrance. Both are dark, high-contrast, gold/crimson/violet.
- Battle stage (`src/components/veil/battle.tsx` l.289-295): one CSS-drawn backdrop for every stage: near-black brown `#12100e`, warm radial glow `#3a2a18` from the top, a pale gold moon disc `#e8c56b`/25%, a jagged dark ridge `#1a1612`, a bone horizon line `#e6d3ae` and a brown floor `#2a241c`. **There is no per-stage background art yet**, so stage ambients are transparent overlays that must read on this warm-dark backdrop.
- Existing in-game FX (`public/veilforge/sprites/fx/{flame,tide,storm,void,bloom,impact}`): 4-frame 256px painted sprites (generated, 2x2 sheets). Our library supersedes them; nothing of ours is wired yet.

## 2. Rarities (two systems, keep both in mind)
- Live game: Spark / Blaze / Nova / Eclipse (`src/game/types.ts` l.1, labels `src/game/data.ts` RARITY_LABEL). AGENTS.md l.358 maps them: **Eclipse = SSR (gold)**, **Nova = SR (teal `#3ec6c2`)**, Spark + Blaze = R (silver `#c5cedb`, orange `#e08a45`). Card frames: `.frame-eclipse` gold border + 22px gold glow, `.frame-nova` teal + 16px glow (`styles.css` l.41-53).
- Design docs + Raf: N / R / SR / SSR / UR / LR (art/character-designs/README.md l.92-104). Claude's prototype (`claude-proto/src/core/data.js` l.3-4): R `#b9c3d6`, SR `#57b7ff`, SSR `#ffd24a`, UR `#ff4d5e`, LR `#f3ecff`.
- FX decision: reveal bursts use **SR = teal (game Nova colour)**, **SSR = gold (game Eclipse = prototype SSR gold)**, **UR = rift red + gold (prototype UR red ≈ game rift red)**, **LR = pearl-white + violet eclipse + prism (prototype LR pearl, entrance-moon violet)**. If Raf settles on the live tiers, SR→Nova and SSR→Eclipse map 1:1; UR/LR are the extra-spectacle tiers for the Eclipse banner units (LR Nyxara, UR Homura/Seraphine/Vorr per signature/ROSTER.md).

## 3. Gacha / summon flow
- Flow (AGENTS.md l.367, `src/components/veil/reveal.tsx`): Idle → PullRequest → **Anticipation** (800 ms: altar.jpg at 60%, a gold ring spinning (`rift-spin` 14 s) and a 176px crimson ring pulsing (`rift-pulse` 2.4 s), text "THE RIFT OPENS") → **RarityImpact** (each card 320 ms; `sfx.eclipse` / `sfx.nova` / `sfx.tick`) → **Reveal** (full-art focus screen for Eclipse only) → **Summary** ("The rift closes"). Skip jumps to Summary. Reduced motion skips straight to Summary.
- Rates: festival Eclipse 8% / Nova 22%, standard 3% / 15%; soft pity 30, hard pity 40; 10-pull guarantees a Nova; dupes add stars up to 5, then medals (AGENTS.md l.358-366, `src/game/data.ts` l.384-385, `src/game/store.ts` l.85-112).
- Currency is rift **shards** + pact **medals** (data.ts BUNDLES, HARD_PITY etc.). Victory grants shards/medals/exp (`store.ts` l.231-243, battle "Claimed. The altar is heavier.").
- FX needed: summon circle (gold ring + rift-red core, loop), rarity impact bursts per tier (one per card at 320 ms, so SR must read in ≤ 0.5 s; the Eclipse/LR one can be longer because the Reveal screen waits for a tap), card-flip shine over the 2:3 card, shard/medal pickup glint, star-up when a dupe adds a star.

## 4. Stages and biomes (mood → palette → ambient)
Live stages (`src/game/data.ts` STAGES l.427-540), 4 chapters:
| Chapter | Stages | Mood (blurbs + story regions) | Palette | Ambient FX |
|---|---|---|---|---|
| 1 Ash Academy | Gate Drill, Tetsu's Alley, Captain on the Dock (boss Kairi) | academy courtyard "that has started echoing", rifts being hammered shut, harbour; story c01 "Ash Academy, Vesper" | warm ash grey + ember orange, smoke ramp | falling ash + rare embers |
| 2 Moonwell | Frost Mile, Lantern Market, The Unnamed Gate (boss Vorr) | "road north freezes in the shape of antlers", lanterns, a gate where a city apologised; story c05 "The winter road / Antler Mile" | ice blue, white, a few warm lantern sparks | snowfall + low frost mist |
| 3 Eclipse Festival | Ink Cathedral, Dragonheat (boss Homura), Moonhunt (boss Nyxara) | festival under the eclipse, ink, a burned throne room, the moon hunting | gold + crimson festival light, violet moon | rising lantern sparks + gold motes |
| 4 The Unsealed | The Quiet Gate (boss Kuroha) | "stitching people to the tear", the academy asked to stop mending | void violet, near-black, rift red stitches | rising void wisps + motes |
Story regions (`src/game/story/c01-c10.ts`, field `region`) add: lantern road under the academy, north field, Saltkettle coast, the winter road, Glassmarket (quarantine), bridge before the strait, the black coast, Narrow Mercy camp (rain, c09 "In the Rain"), the strait. Rain is a reasonable later ambient for c09/Jin.
- Bosses: `boss: true` on 1-3, 2-3, 3-2, 3-3, 4-1 enemies. FX: boss aura loop (rift red, behind) + stage-entry rift flash.
- Enemies: Ashen Legion grunts (gunmetal, crimson tabards, bone masks; `art/character-designs/grunts`) and Caldera foes (`src/game/casting/foes.ts`: Ash Clerk "burns one page", Driven Herd "frost-burned", Sick Shield). Defeat FX: ash dissolve fits the Ashen Legion and the "ash" theme.

## 5. Battle states and statuses
Mechanical states in `src/game/engine.ts` (Combatant l.105-127, hit l.216-289):
- `atkBuff` (turns, x1.3 attack) → **ATK up** overlay. `defDown` (turns, def x0.75; Seraphine's Margin Note "unravels a guard") → **guard break / DEF down** icon.
- `marked` (Mizuki's passive Riptide marks; next hit x1.3, ult consumes it) → **riptide mark** reticle on the target.
- `brace` / `bargain` (Vorr damage reduction) → reuse a guard shield later (not in batch 3).
- `heat` 0-3 (Homura's Ember Crown stacks) → can reuse burn/ember FX tinted per stack.
- `crit` (12-20% chance, forced on low-HP ults; shown as gold "CRIT" text, `cast.tsx` l.338) → batch 1 `impacts/critical-hit-flash`.
- `heal`, `mendLow`, `mendAll` (Seraphine, Garan, Kohaku, Homura ult) → **heal sparkle**.
- `gauge` to 100 → ultimate ready (batch 1 `auras/battle-aura-gold`).
- Story/casting statuses (`src/game/casting/*.ts` `status:` lines, story c05/c06): **burn** and **frozen** are the recurring physical ones (Ash Clerk, frost-burned herd, c05 "Should Have Stayed Frozen"). The casting statuses (Fouled, Sealed, Chained, Hooked, Blank, Scored, Pruned...) are narrative and not in the engine yet; no poison/sleep/stun exist, so none were made.
- Progression: `unitStats` uses level + stars (each star +8%, `engine.ts` l.33-39); `addExp` on victory (`store.ts` l.231-234); stars from dupes up to 5 = Veilforge's limit break → **level-up** and **star-up** one-shots.
- Hit feedback already in CSS: `vf-struck` (brightness 2.2 + knockback 420 ms), `vf-shake`, `dmg-pop` numbers. Our FX should not add a second full-screen flash on every hit.

## 6. What this means for effect design
- Gold `#e8c56b` and rift red `#e23d4a` are the game's signature pair: summon, boss and reveal FX use them. Violet is the moon/void accent.
- Everything sits on very dark backgrounds, so dark outlines must be the darkest ramp step (never pure black blobs) and anticipation frames need a bright rim.
- Stage ambients must be sparse (they play under every fight, on a 48dvh battle box) and never brighter than the characters; keep them at the low/mid ramp steps with only a few bright pixels.
- UI FX (reveal, card shine, level-up) sit on `#07080c`/`#171b26` panels; keep the hard pixel look, no soft glows (the CSS adds the glow).
