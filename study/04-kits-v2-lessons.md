# 04 · Kits v2 lessons: FX matched to character sprites

Forge FX, 2026-12-17.

- **Check the sprite before drawing anything.** The cast-revamp attack rows already have glow baked in (Nyxara's violet slash, Homura's flames, Seraphine's light burst, Shiden's muzzle flash, and so on). A basic-attack overlay has to extend and frame that glow, not paint a second copy over it. Read the weapon reach from the rightmost alpha pixel of each attack frame, then check every overlay over the real frames (`preview-on-sprite.gif`).
- **Sync in body frames, play on the FX clock.** One `frame_map` (FX frame -> body frame) at a single fps is simpler to wire than two timelines. Put the peak on the body's impact frame and the thin leading smear on the strike frame.
- **The weapon is the silhouette.** A rapier reads as thrust lines and rings, scissors as two blades on a pivot, a chainsaw as a sawtooth edge, a flamberge as a wavy edge, prayer beads as orbiting discs. A generic crescent on everyone would undo the revamp.
- **Procedural for alignment, generated for richness.** Basic attacks are drawn in code (they need exact placement against the sprite). Skills, ultimates and charge-ups come from generated 2x4 key art, with the grid period fixed at 4: auto-detect locked onto 8 and shrank three effects to half size until it was pinned.
- **Pixel-line strokes:** a brush stroke drawn as joined segments turns into beads, so draw it as one distance field to the curve.
- **The packer keys effects by `id`** (veilforge-game `tools/effects/effects.py`). Generic ids like `basic-attack` would collide across fighters, so kit ids carry the slug.
- **Shared clone hygiene:** `git pull --rebase --autostash origin main` (a bare pull failed with "cannot rebase onto multiple branches" while the other worker was fetching). Stage NOTES/README edits as HEAD plus my lines through the index, so another worker's uncommitted text is never committed.
