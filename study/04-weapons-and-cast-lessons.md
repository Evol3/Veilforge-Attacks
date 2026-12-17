# 04 - Lessons from the weapons library and the R/SR cast pass (Forge FX, 17 Dec 2026)

## What worked
- **Use an indexed canvas, then swap palettes.** Every procedural effect is drawn as ramp indices 0..4 (-1 means transparent) and only coloured when it is rendered. To tint a weapon FX for any character, swap in a 5-colour ramp (`tint_hint` in each `weapons/*/meta.json`). Nothing gets redrawn and the readability stays the same.
- **Line FX up with the sprite using `frame_map`.** The cast sheets play the attack row (row 3, 4 frames) at 120 ms per frame. An FX at 16 or 20 fps runs over those frames, so each FX frame gets mapped to the sheet frame that is showing when it starts. Put the FX peak on sheet frame 2 (the strike) or 3 (the impact). If the peak lands on the wind-up, it reads as late.
- **Contact points come from the real sprite, not a guess.** `onsprite.py` composites the peak over the actual attack frame (`preview-on-sprite.gif`). That caught several smears that were floating clear of the blade.
- **Smears need a belly.** A crescent that is thick in the middle, has a bright outer edge and breaks up as it fades reads as a slash. Plain arcs read as thin horns.
- **Make puffs dissipate with a crescent bite, not dithering.** Dithered fades look like TV static at 1x.

## The live game's loader (veilforge-game/tools/effects/effects.py)
- It globs `*/*/meta.json` and `signature/*/*/meta.json` and keys effects by `id`, so **ids must be unique across the whole repo**. Name a character's basic attack `<slug>-basic-attack`, never just `basic-attack`.
- owner = `character_id.split('-')[0]`. Use the live game id (for example `brine` for Kairi, `dren` for Kaien), not the casting slug.
- The chant comes from the first effect in sorted order, so the basic attack carries a copy of the skill's chant.

## Line up with the game, not only the casting tracker
- Name named effects after the live ult names in `kits.js` (Kraken Wake, Green Chain, Skybreak and so on). That way they can replace the shared per-element ults straight away (HANDOFF task 4d).
- The tracker and the live game disagree on some elements and rarities. Record both (`element_source`, `rarity_source`) instead of silently picking one.

## Weak spots to fix next time
- Procedural weapon FX are crisp but plain next to the generated signature sheets. A hand-drawn key frame at the peak would add character.
- Small silhouettes (Hawk Dive's hawk, Antler Shot's arrows, Living Cut's petals) vanish at 1x. Make the hero shape at least 12 art px.
- Boxy primitives (Steam Hammer's head, Gatefall's gate) need bevels and a highlight edge, or they read as UI rectangles.
- The QA script exits 0 even when it finds problems. Read the output before committing (Green Measure f9 slipped through this way once).
