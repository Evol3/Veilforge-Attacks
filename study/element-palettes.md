# Element palettes (one ramp per element)

Dark → light. Hue-shifted: cool/saturated shadows, warm/pale highlights, near-white core. Machine-readable copy: `PAL` in `study/pipeline/fxpipe.py` (also at `/workspace/fx-work/fxpipe.py`). Keep the names stable; other workers reuse them.

| Ramp | Use | Colours |
|---|---|---|
| steel | neutral slashes, white/steel weapon trails | #1b2440 #3a5a8c #7fb0e0 #cfeaff #ffffff |
| fire | fire, explosions | #3b0f1a #8e2a1c #e0461c #f7962a #ffd23f #fff8e0 |
| smoke | smoke/dust (purple-grey, sits well with fire) | #2a2630 #5e5a64 #9a96a0 #c8c4cc |
| ice | ice, frost | #10234a #1f5fa8 #3fa8e8 #9fe6ff #e8fcff |
| lightning | lightning (indigo shadow, yellow core) | #1a1240 #3b2f9a #7a6cf0 #c9b8ff #ffe14a #fffbe0 |
| wind | wind | #0f3a3a #1f8a6a #5fd8a0 #c8ffe0 #ffffff |
| earth | earth, rock | #2a1a10 #6a3f1f #a8743a #e0b870 #fff0c8 |
| water | water | #0a1f4a #1a4fa0 #2f8fe0 #7fd8ff #e0faff |
| light | light/holy | #4a2a0c #9a6418 #e0a020 #ffd84a #fff2a0 #fffdf0 |
| void | dark/void (blue-leaning violet, never #FF00FF) | #0e0618 #2e0f4a #5a1f8a #9a4fe0 #d0a0ff #f4e8ff |
| nature | nature, plants, poison-free green | #0f2a14 #1f6a2a #4fb83f #b0e860 #f0ffc8 |

Accent ramps:

| Ramp | Use | Colours |
|---|---|---|
| petal | nature accent (flowers) | #7a1f4a #e05a9a #ff9ac8 #ffe0f0 |
| crimson | critical hits, blood-red runes (Ashen Legion) | #3a0a14 #8a1428 #d8283c #ff6a5a #ffd23f #ffffff |
| gold | auras, charge-ups, buffs | #5a3410 #b8741c #f0b030 #ffe070 #fffbe0 |
| cyan | heavy/energy slashes, spirit arrows | #0a1a40 #164a9a #1f8ae0 #4fd0ff #b0f4ff #ffffff |

Batch 3 ramps (game UI colours from Veilforgev2 src/styles.css; machine-readable in `study/pipeline/batch3/b3lib.py`):

| Ramp | Use | Colours |
|---|---|---|
| nova | SR / Nova reveal (game Nova teal #3ec6c2) | #0a2a30 #13706e #3ec6c2 #9ff0e6 #f0fffc |
| rift | summon rift, boss aura, UR reveal (game rift red #e23d4a) | #2a0610 #7a1424 #e23d4a #ff8a7a #ffe0d8 #ffffff |
| pearl | LR reveal (prototype LR #f3ecff + game void #b9a6e8) | #2a1f48 #6a5aa8 #b9a6e8 #e6dcff #f3ecff #ffffff |
| silver | R / Spark accents (game spark #c5cedb) | #2a3040 #5a6478 #c5cedb #f0f4fa |
| ash | ash fall, enemy dissolve | #2a2630 #4a4450 #7a7480 #a8a2ac |

MOVES.md gap ramps (2026-12-17; machine-readable in \`study/pipeline/moves/mlib.py\` EXTRA, which also reuses the signature ramps ruby, magenta, teal, ink, amber, iron and hush from \`signature/_pipeline/sig_build.py\`):

| Ramp | Use | Colours |
|---|---|---|
| sapphire | star / astral water (Ruri) | #0a1240 #1a3aa0 #2f6fe8 #7fb8ff #d8ecff #ffffff |
| inkteal | teal sea-ink (Kairi's kraken ink) | #04161a #0a3a40 #127078 #2fb8b0 #9ff0e6 #f0fffc |
| aurora_v | violet band of the aurora (with teal + wind) | #1a0e40 #4a2a9a #8a5ae8 #d0b0ff |
| raven | black feathers (use a hush[3] rim on dark stages) | #08060c #1c1824 #3a3448 #6a6280 #a8a0c0 |
| steam | white steam (lighter than smoke) | #3a3842 #6e6c78 #a6a4ae #d4d2da #f4f4f8 |
| glass | glass shards, vials | #1a2a3a #4a6a80 #9ac8dc #e0f6ff #ffffff |
| serum | Seiran's glowing green serum (a colour, not poison) | #0a2a10 #1f7a2a #4fd83f #b8ff70 #f0ffd0 |

