# Forge FX pipeline scripts

These are copies of the scripts used to build the library. The working copies live in /workspace/fx-work on the shared box.
- `fxpipe.py`: grid snap, palette snap (`PAL` = element ramps), cleanup, slicing, and the sheet/GIF/meta writer
- `build_all.py`: per-effect specs (names, fps, anchors, sync, sfx hints) for the generated effects
- `aura.py`: procedural seamless aura loop
- `qa.py`: sheet/meta consistency checks
- `index_readme.py`: regenerates the README effect index
- `keyart/`: the raw GenerateImage key art (2x4 grids on black) that each effect was cut from
