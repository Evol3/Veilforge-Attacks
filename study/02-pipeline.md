# 02 · Forge FX production pipeline (batch 1 lessons)

1. **Key art**: GenerateImage with a strict prompt: "8 frames, grid of 2 rows x 4 columns, read left-to-right, wide empty black gaps, flat pure black background, no characters, no text, crisp chunky pixels, no AA, palette of N steps". 16:9. Beams: 8 rows stacked in 9:16.
2. **Grid snap**: the generator draws on roughly a 4 px block grid at 1280 px. Sample block centres at period 4 (phase measured from edge positions) to get a clean art-pixel image. Auto-detecting the period was unreliable (it locks onto harmonics), so the period is fixed at 4.0.
3. **Palette snap**: nearest colour in the element ramps (luma-weighted), hard alpha where max(RGB) > 44 over black.
4. **Cleanup**: delete isolated dim single pixels (JPEG noise); bright single pixels survive as sparkles.
5. **Slicing**: cut rows/columns at the emptiest line near each expected boundary, so neighbour fragments don't leak. Every frame keeps its offset from its slot centre, so the motion inside the cell is preserved. All frames share one cell. Projectiles are stabilised on the arrow tip.
6. **Anchor**: measured from the peak frame bbox (centre / bottom contact line / left origin).
7. **Output**: sheet@1x, sheet (x2), frames, GIFs and PNG strips on dark and light backgrounds, plus meta.json.
8. **QA** (`study/pipeline/qa.py`): checks sheet size = cell x frames, frame file count, no pixels on cell edges (cut-offs), near-duplicate frames, and sync indices within range.

Loops: the generator can't make seamless loops, so auras are **procedural**. Every particle and wobble runs on a period of exactly N frames (`study/pipeline/aura.py`).

Lessons:
- The 2x4 grid with "wide gaps" prompt came out sliceable every time in batch 1 (18/18).
- The generator loves ground-up effects touching the top of its slot (lightning, holy pillar). Those tops are flat-cut. Ask for "the column fades out before the top edge of its cell" next time.
- Dark-on-dark anticipation frames (curse skull) are weak on dark backgrounds. Brighten or add a lighter rim.
