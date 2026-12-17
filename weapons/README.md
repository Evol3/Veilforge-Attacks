# weapons/ (basic attacks by weapon type)

Made by Forge FX on 2026-12-17 for the cast revamp in Evol3/Veilforgev2 (`art/character-designs/cast-revamp/`). These are generic basic-attack FX, one per weapon type in the revamped cast. Character versions (tinted, reshaped and synced to each sheet) live in `signature/<character>/basic-attack/`.

## Tinting
Every sheet uses exactly 5 colours, the **whitesteel** ramp `#262a36 #565e70 #9aa3b5 #d6dce8 #ffffff` (dark to white). To tint one, swap colour `i` for colour `i` of your own 5-step ramp (a palette swap, no blending). `meta.json > tint_hint` lists the base ramp and some example element ramps. Keep index 4 near-white so the peak keeps its hot core.

## Syncing to a cast sheet's attack row
Cast sheets are 4x4 with 298x201 cells. Row 3 (0-based row 2) is the attack: wind-up, strike, impact, recover. `attack.gif` plays it at 120 ms per frame (480 ms in all). Most weapon FX are 8 frames at 16 fps (500 ms), so two FX frames fall on each sheet frame. The 10-frame ones run at 20 fps. `meta.json > frame_map` lists which FX frames fall on each sheet frame and which sheet frame the peak lands on. Start the FX on the first frame of the attack row.

## Anchors
- `center`: place the anchor on the target hit point (melee).
- `ground`: the anchor is the ground contact under the target (slams).
- `left`: the anchor is the launch point (hand, bow string, muzzle or hilt). These lane effects travel a fixed distance to the right, given in `anchor.attach`. For nearer targets, crop the lane or move the impact in code.
- All art faces right. Mirror it on x for left-facing users (`flip_x_for_left`).

## List
katana-slash, dual-blade-flurry, rapier-thrust, spear-thrust, harpoon-chain-throw, anchor-chain-slam, hammer-smash-steam, greatsword-cleave, broadsword-and-buckler, tower-shield-bash, scythe-reap, whip-sword-lash, lance-charge, claw-rake, cleaver-chop, boomerang-blade-throw, boomerang-blade-return, longbow-shot, rifle-shot, staff-cast, syringe-lance-jab, lantern-staff-pulse and compass-knife-and-map-glyph. On top of those are war-fan-sweep (Kohaku), chain-flail-crack (Vorr), fist-palm-strike (Garan) and hook-sword-rip (Kuroha), so every revamped weapon has a base.

Folder names are stable because Echo SFX mirrors them in Evol3/Veilforge-SFX.

## Honest notes
- These are procedural. They're crisp and tint cleanly, but they're plainer than the generated signature sheets. They're meant as the everyday basic attack, a step below the skills.
- The lane effects (harpoon, whip, boomerang, longbow and rifle) use fixed distances.
- dual-blade-flurry's X finisher is drawn as straight lines, not crescents.
- The syringe splash and the arrow are small at 1x.
- The scripts are in `study/pipeline/weapons/` (wlib.py, weapons.py and build_weapons.py).
