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
