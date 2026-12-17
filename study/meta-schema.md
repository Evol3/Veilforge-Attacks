# meta.json schema (every effect folder)

Effect folder: `<category>/<effect-id>/`. **Folder names and ids are stable**: Echo SFX makes matching sounds in Evol3/Veilforge-SFX under the same `<category>/<effect-id>` names, so never rename. Add a new id instead.

Files: `sheet.png` (game scale, transparent, one row), `sheet@1x.png` (art-pixel scale), `frames/NN.png` (game scale, 0-based), `preview.gif` (dark bg), `preview-dark.gif`, `preview-light.gif`, `preview-dark.png`, `preview-light.png`, `meta.json`.

| Field | Type | Meaning |
|---|---|---|
| id | string | Same as the folder name |
| skill_name | string | In-game named skill ("Crescent Rend") |
| chant | string or null | Optional spell chant line |
| category | string | Top-level folder |
| element | string | neutral, fire, ice, lightning, wind, earth, water, light, void, nature |
| palette | string[] | Ramps from element-palettes.md |
| sheet / sheet_1x | string | File names |
| layout | {columns, rows, order} | Always one row, left to right |
| frames | int | Frame count (checked against the sheet width) |
| cell | {w,h} | Cell size in sheet.png pixels (sheet width = w x frames) |
| cell_1x | {w,h} | Cell size in sheet@1x.png |
| pixel_scale | int | sheet.png = sheet@1x.png x pixel_scale (nearest). Currently 2 = chibi art-pixel size |
| fps | number | Playback speed, uniform |
| duration_ms | int | frames x 1000 / fps |
| loop | bool | true = loop, false = one-shot |
| loop_start | int | Loops only: frame the loop restarts on |
| anchor | {x,y,type,attach} | Pixel inside a cell (sheet.png scale) to place on the attach point. type: center, ground (bottom contact line, e.g. feet), left (beam origin) |
| sync | object | 0-based frame indices for sound/gameplay timing: anticipation, peak, end; hits: [..] for each damage/sound hit (multi-hit effects list several); loops have loop_start and pulse |
| sfx_hint | string | Short description of the sound for Echo SFX |
| facing | string | Direction the art faces ("right"); flip_x_for_left: mirror for left-facing users |
| blend | string | normal (no additive needed) |
| fits | string[] | Characters / weapons / uses it suits |
| source | string | How it was made |
| notes | string | Honest notes, weak frames |

Timing rule: a sound or damage number for a hit should fire at `sync.hits[i] * 1000 / fps` ms after the effect starts.

## Batch 3 additions (world, UI and status FX)

| Field | Type | Meaning |
|---|---|---|
| layer | string | Where to draw it: `background` (between the backdrop and the characters, e.g. stage ambients), `behind` (behind one sprite, e.g. auras), `front` (over the sprite), `ui` (screen/UI space: summon, reveals, icons) |
| tile | {x,y,note} | Stage ambients only: the cell tiles seamlessly on these axes. Repeat it across the whole battle area |
| edge_ok | string | Why pixels touching the cell edge are intentional (tileable fullscreen loops). Without it, the QA treats edge pixels as a cut-off |
| emitter | object | Particles only: suggested emitter (shape, rate_per_s, lifetime_ms, velocity_px_s, gravity_px_s2, sway, start_frame). The sheet is one particle's own flicker/tumble loop; spawn many copies with random start frames |
| game_hooks | string[] | Where it fits in the current game flow / engine state (e.g. "engine atkBuff > 0") |

Extra preview files: `preview-stage.gif` (stage ambients tiled over a replica of the battle backdrop from battle.tsx) and `emitter-preview.gif` (particles spawned by a simple emitter). `fits` lists generic biome/use types first; named stages are examples only, because the story content is a placeholder.

## MOVES.md gap additions (2026-12-17, Forge FX)

| Field | Type | Meaning |
|---|---|---|
| character_id | string | The owner's id in the live game, \`veilforge-game/src/core/data.js\` (e.g. \`mikan\` for Tamao Zarpa, \`reika\` for Ruri Caelestis). Matches ART-REQUESTS.md's ask for character_id |
| game_element | string | The owner's element in the live game (fire, water, grass, storm, void). \`element\` stays in this schema's vocabulary (storm -> lightning, grass -> nature) |
| moves_ref | string | The MOVES.md entry and "(gap)" line this effect fills |
| sync.hold | [first,last] | Optional: a frame range that loops seamlessly for a held state (water-dome f4-7 while the guard lasts) |
| sync.release / sync.split | int | Optional projectile beats (bow release, the arrow splitting) |

