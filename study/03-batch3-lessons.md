# 03 · Batch 3 lessons: world, UI and status FX

Forge FX, 2026-12-16.

- **Research the game first.** The live game has 5 elements, Spark/Blaze/Nova/Eclipse rarities, a 4-phase pull flow and a handful of engine states (atkBuff, defDown, marked, heal, crit, gauge, level, stars). Building around those meant no wasted effects: no poison, sleep or stun (the game has none). See game-context.md.
- **Story content is a placeholder** (Raf). Name and design stage FX by biome or mood, and list biome types first in `fits`.
- **Everything in batch 3 is procedural.** For loops and tiles it's the only way to get exact seams: every particle moves a whole number of tile heights per loop and sways on an integer period, and every rotating ring turns by its own symmetry angle per loop (24 ticks: 15°, hexagram: 60°, 4 ticks: 90°).
- **Ambient overlays should be faint.** On the warm-dark battle backdrop, mid-ramp greys disappear (first ash pass), so use the two lightest non-white steps for the bulk and keep the brightest pixels rare. Always check them over a backdrop replica (`preview-stage.gif`), never only on the transparent sheet.
- **Spectacle escalates with duration as well as size.** SR 0.5 s (10-pulls stay quick), SSR 0.7 s, UR 0.9 s, LR 1.25 s. Each tier adds a layer: rays, then rings and a star, then a rift crack, then an eclipse with prism rays and a crescent.
- **Crisp rays come from polygon triangles beveled with the ramp** (dark edge, light core), not distance fields; thin rays need the ramp started one step up or they read as dark lines.
- **Dissolves shouldn't replace the sprite with noise.** A dense noise silhouette looked like TV static. The better split: the game clips the sprite bottom-up in sync with an ember front, and the FX supplies the front plus sparse flecks.
- **QA** (`study/pipeline/batch3/qa3.py`): sheet size = cell × frames, frame-file count, duration, sync in range, no empty frames, no edge pixels unless `edge_ok` is set, and required files and fields present. It caught glitter falling off the cell and a 1 px line that ran the full height of a jagged rift mask.
