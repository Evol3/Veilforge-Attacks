# 04 · MOVES.md gap effects: lessons (2026-12-17)

These are 24 procedural effects for the "(gap)" spots in Motion's move bible. The code is in `study/pipeline/moves/`: `mlib.py` holds the shared drawing kit, `a.py`-`e.py` hold the effects, `qa_moves.py` is the QA, and `review.py` builds the frame strips.

## Craft
- **Ordered dither reads as a net or checkerboard at 2x.** Fading big shapes with a Bayer pattern looked like mesh (first snip smear, vial crown, puffs). What worked: (a) step the bevel down the ramp, (b) shrink the shape, (c) break it into a few smaller blobs, and (d) for breakup, use chunky 2-3 px block noise (`mlib.dither` is now block noise, not Bayer). Hollowing a puff with an inner hole made donut "eyes"; splitting it into 2-3 smaller ellipses read as wisps.
- **Bevel order is outer -> inner.** Thin shapes (feathers, thorns) drawn with the darkest step on the outside vanish on dark stages: only the spine showed. Start thin shapes one or two steps up (`order=[1,2,3]` or `[2,3,4]`). For dark objects (raven feathers), put a light rim on the outside (`[3,1,2]`) so the silhouette reads.
- **Chains need a continuous strand under the links.** Links alone at a 20 px spacing read as dotted lines. Draw a 2-3 px strand along the path first (dark and thin behind, bevelled in front), then 7-8 px links every ~6 px, alternating side-on and flat-on.
- **Depth on a coil**: split the helix by sin(theta). Back links are iron-dark and thin, front links are steel and bright. That makes the wrap read without a mask over the target.
- **Two shapes from one palette.** MOVES.md wanted Kotone's and Rin's sound rings to share a design but differ. The same gold ramp with a different *geometry* (round expanding rings vs flat strings with a travelling chord bar) keeps them in one family and still distinct.
- **Not a red crescent.** Tsubaki's sprite review asked for a big readable chain instead. A thin gold smear band with a 1 px ruby thread line lets the chain links carry the shape.
- **Thin projectile = invisible.** The first thorn arrow (2 px shaft, 8 px head) disappeared at 1x across a 300 px lane. A 3 px shaft, a 14 px head, a glowing vine smear behind and thorns 24 px long fixed it. Lane effects need about 2x the detail of a melee hit.
- **NaN power trap.** `(1-u)**0.9` with u > 1 gives NaN, and `np.digitize` puts NaN in the top (white) bucket. That made a solid white bar at the cell edge on the fire orb. Clip fields to [0,1] before any fractional power.

## Loops
- Periodic by construction: phase = f*2π/n, every scroll moves exactly one period (L/n per frame), and rotating glints use their own symmetry (a 4-arm glint turns 90° per loop). Water-dome's hold frames (4-7) form their own seamless 4-frame sub-loop (`sync.hold`).

## Process
- **Check the other workers' folders before every batch.** Two near-overlaps turned up mid-run (`signature/kairi/kraken-wake`, `signature/kaien/chain-pin`). Different choreography, so they're kept and cross-referenced. Two gaps were fully covered by the weapons/ library with a palette tint, so those were reused and not redrawn.
- **The live game's statuses changed.** veilforge-game kits.js @ 13fd501 has stun and poison, so older notes saying "the game has no stun/poison" are stale. These effects stay as hit visuals, and status overlays are separate.
- **Elements.** Keep `element` in schema vocabulary and add `game_element` from data.js. MOVES.md and data.js disagree for several characters.
