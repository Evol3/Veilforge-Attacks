# Signature kits v2 scripts (Forge FX, 2026-12-17)
- fxdraw.py: procedural drawing engine (art-pixel grid, ramps, crescents, stars, rings, particles)
- kits_basic.py: per-character basic-attack recipes, drawn against the cast-revamp attack row; review.py composites them over the real frames
- kits_basic_write.py: writes signature/<slug>/<slug>-basic-attack (meta with sync_to_sheet, preview-on-sprite.gif)
- kits_gen.py: generated key art (2x4 grids, kept on the box in /workspace/fx-kits-v2-work/gen/) -> skills, ultimates, charge-ups via study/pipeline/fxpipe.py (period fixed at 4)
- kits_common.py: character table (ids, Kasting rarity, elements) and meta helpers
- tag_existing.py: tags kept effects with kit_role and the latest rarity
- qa_v2.py: checks sheet/meta/frames/edges/sync/required fields
- commit.py: commits only Forge FX paths (shared clone with another worker)
