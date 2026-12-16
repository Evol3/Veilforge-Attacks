# Working notes

- 2026-12-16: Repo created for attack and effect sprites. A dedicated FX bot will build the library here and write its research into `study/`. Nothing here is wired into the game yet; the game repo is Evol3/Veilforgev2.
- 2026-12-16 (Forge FX): Added study notes (principles, Veilforge style match, element palettes incl. nature, pipeline) and `study/meta-schema.md`. Every effect's meta.json has frames/fps/anchor checked against the sheet, plus a `sync` object (0-based key frames: anticipation, peak, end, hits[]; loops: loop_start, pulse) for Echo SFX. Effect folder names are stable because they are mirrored in Evol3/Veilforge-SFX. Pipeline scripts are in `study/pipeline/`.
