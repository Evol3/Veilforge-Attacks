# Veilforge Attacks

Attack and effect sprite sheets for Veilforge, the anime-style isekai gacha game in [Evol3/Veilforgev2](https://github.com/Evol3/Veilforgev2).

This repo is only for attack visuals: slashes, magic, beams, arrows and other projectiles, auras, abilities, buffs, debuffs, impacts and hit sparks. Character and enemy sprites live in Veilforgev2.

## Folders
- `slashes/` sword, dagger, claw and weapon trails
- `magic/` spells by element (fire, ice, lightning, water, wind, earth, light, dark/void, nature)
- `beams/` lasers, breath and channelled beams
- `projectiles/` arrows, bolts, orbs, thrown weapons
- `auras/` looping character auras, charge-ups, buffs and debuffs
- `abilities/` ultimates, summons, shields, heals, AoE fields
- `impacts/` hit sparks, explosions, dust, death puffs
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
| [magic/holy-pillar](magic/holy-pillar/) | Seraph Judgement | light | 8 | 12 | one-shot | 148x188 | ground | ![](magic/holy-pillar/preview.gif) |
| [magic/ice-shard-burst](magic/ice-shard-burst/) | Glacial Spire | ice | 8 | 12 | one-shot | 160x140 | ground | ![](magic/ice-shard-burst/preview.gif) |
| [magic/lightning-strike](magic/lightning-strike/) | Heaven Splitter | lightning | 8 | 16 | one-shot | 136x164 | ground | ![](magic/lightning-strike/preview.gif) |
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
