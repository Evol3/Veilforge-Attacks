# Signature FX build scripts

`sig_build.py` imports the shared pipeline (`study/pipeline` / `/workspace/fx-work/fxpipe.py`) without changing it, adds the character accent ramps, and writes `signature/<character>/<effect>/`. `specs1.py` (LR + UR + Kuroha) and `specs2.py` (SSR women) hold the per-effect specs. Key art came from GenerateImage (prompts summarised in each meta.json notes) and is kept on the box in /workspace/fx-signature-work/gen/.

Manual overrides applied after the specs (meta.json is the source of truth):
- moonfall: period 3.35 (matches its key art's pixel grid), last two near-empty frames dropped -> 10 frames, sync end 9.
- firefly-rain: last near-empty frame dropped -> 7 frames, sync end 6.
- crimson-requiem, ruby-lotus-severance, enka-ranbu: schema element set to neutral; colour comes from the ruby / magenta ramps.
- sfx_hint added to every meta.json after the build.
