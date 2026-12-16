# 01 · How professional pixel VFX are made (Forge FX study notes)

Written 2026-12-16 by Forge FX. Sources: SLYNYRD Pixelblog 9 (melee attacks), Pixeli "VFX: fire, smoke, explosions and magic", pixor.art "Pixel art laser beam", CursoGame.Dev explosion/attack breakdowns, plus close looks at itch.io combat VFX packs (Gridwright 64x64 combat VFX, Mira Forge hit sparks). Games I'm modelling the feel on: Octopath Traveler, FF Brave Exvius, Chrono Trigger, Dead Cells, Hyper Light Drifter, Celeste, Blasphemous.

## Timing: anticipate, snap, linger
- **Anticipation → fast peak → long falloff.** 1 small frame (glint, dot, rune), then the biggest silhouette within 1–2 frames, then 4–5 frames of breakup. Players read the peak; the falloff sells the weight.
- **Smears, not in-betweens.** A fast slash is 1–2 smear frames (a crescent), never a slowly rotating blade. SLYNYRD: "smear frames should always be few and fast", even on heavy weapons. Weight comes from longer anticipation and a held follow-through.
- **Hit-stop hold.** Holding a near-identical frame for one extra tick at contact (our double-x-slash frames 00–01) is a deliberate hold, not a duplicate bug.
- **Frame counts:** slashes and impacts 6–12, spells 8–16, looping auras 4–8 (must loop seamlessly). Speeds are 12–24 fps. Small sparks run fast (24 fps); big spells run slow (10–14 fps).

## Shape
- Strong silhouette in the first 2 frames: crescent, star, X, pillar, vortex. If the peak frame doesn't read as a black blob at 1x, it fails.
- Breakup: big shape → fragments → sparkles → nothing. Secondary particles fly *outward* (impacts) or *upward* (fire, holy, buffs) or *downward* (curses, debuffs). Direction carries meaning.
- Explosions cool from the outside in: each phase's edge uses the next phase's colour (flash rim yellow, fireball rim red, smoke rim grey). (Pixeli)

## Colour
- 4–6 value steps per ramp, **hue-shifted**: shadows cool and saturated, highlights warm/desaturated, a near-white core on the brightest frame only. White over a big area kills readability: keep it to the core.
- One ramp per element across the whole library (see element-palettes.md) so a fire skill always looks like fire.
- **No anti-aliasing to the background** on transparent sprites. Hard 1-bit alpha. Glow is faked by the darker ramp steps around the core, not by soft alpha. (pixor: "leave out soft outer glow, gradients across the beam, outlines around it")

## Beams (pixor)
Core near-white, rim in the element colour each side, a muzzle flare at the origin and an impact burst at the end; the beam reaches full length at once, holds, thins to 1px, gone.

## Readability at 1x
- Check every peak at 1x on dark and light backgrounds. The darkest ramp step works as a soft outline on light backgrounds, which matches the outlined chibis.
- Effects must not use the chibi sheets' chroma-key magenta (#FF00FF).
