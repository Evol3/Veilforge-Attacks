# Style match: Veilforge (Evol3/Veilforgev2)

Studied 2026-12-16 by Forge FX (read-only shallow clone; nothing pushed to Veilforgev2).

## What I looked at
- `art/character-designs/style-reference/raf-anime-sheet.jpg` (1500x486): painterly anime key art, dark moody backgrounds, strong elemental rim light per character (crimson fire for Kael, violet for Sable/Nyxara, icy white for Ylva, green for Ivyne, gold lantern light for Wynn).
- `art/spritesheets/*.jpg`: chibi gameplay sheets, **1792x1008**, **6 columns x 5 rows**, cells about **298x202 px**, on a flat **magenta (#FF00FF) chroma key**. `women/*.jpg` are 1792x1086 (same grid + a name/rarity bar at the bottom).
- `art/character-designs/grunts/`: Ashen Legion grunts: gunmetal plate, crimson tabards, bone masks. The Acolyte casts blood-red runes.

## Measurements
- Chibi height in-cell: **~185 px** (Kael: 185–186 across frames); width 125–205 px with weapon.
- Proportions: ~2.5 heads tall, big head, big eyes, short legs.
- Pixel scale: "pixel-look" art, not a strict grid. Horizontal colour-run histogram is mostly 1–2 px, so one **art pixel ≈ 2 screen px**.
- Outlines: dark near-black, about 1 art px; saturated accents (gold trims, crimson claws).
- Weapon glows on the SSR/UR women are soft magenta/crimson/jade/gold energy trails. Our slashes should sit next to those comfortably.

## Decisions for the FX library
- **pixel_scale = 2.** Every sheet.png is authored on an art-pixel grid (`sheet@1x.png`) and scaled 2x nearest-neighbour, so one FX pixel matches one chibi art pixel.
- Size targets relative to a 185 px chibi: slash 110–180 px, small hit spark ~60–80 px peak, spell 140–190 px, aura ~176x264 px cell surrounding the body, beam ~340 px long.
- Never use pure #FF00FF in effects. Void/dark uses violet that leans blue (see element-palettes.md).
- Hard alpha only, no AA halo. The darkest ramp step is used as the edge colour so effects read on both dark battle backgrounds and light UI.
- Grunt recolours: the Ash Acolyte's red runes can reuse void/curse effects with the crimson ramp.
