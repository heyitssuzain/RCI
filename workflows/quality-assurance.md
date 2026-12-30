# Workflow: Quality Assurance & Self-Correction Loop

No requirement may be marked `VERIFIED` without corresponding objective evidence.

## 1. Visual QA
- [ ] Character identity matches `references/character-visual-bible.md` (hair, face, glasses/accessories, outfit, silhouette).
- [ ] No missing accessories, wrong clothing, floating props, or severe clipping.
- [ ] Lighting separates dark hair from dark backgrounds and preserves white hair strand detail.
- [ ] Camera framing checked independently in `9:16` (safe zones) and `16:9` (cinematic depth).
- [ ] Scene continuity preserved across cuts (positions, props, lighting, outfits).

## 2. Technical QA
- [ ] `get_console_output` shows zero uncaught Luau errors during playtest.
- [ ] `.project/` manifests pass `python scripts/validation/validate_project.py <project-dir>`.
- [ ] All Studio asset paths in `.project/asset-manifest.json` resolve cleanly.
- [ ] No unintended modifications outside `RCI_*` namespaces.

## 3. Audio QA
- [ ] Every speaking character uses a unique `voice_profile_id`.
- [ ] `scripts/audio/cue_sheet.py validate` reports zero blocking errors.
- [ ] Music ducks smoothly beneath dialogue; no clipping (`<= -1.0 dBTP`); no unintended dead air.
- [ ] Every external audio asset has logged license/provenance.

## 4. Video Export QA
- [ ] `ffprobe` confirms target width, height, aspect ratio, FPS (`60`), video codec, audio stream, and expected duration.
- [ ] Black-frame detection passes (`blackdetect` via `ffmpeg_pipeline.py verify`).
- [ ] Subtitles legible, typo-free, synced, and inside safe zones.

## 5. Self-Correction Loop
If any check fails: record the defect in `.project/qa-report.json` -> identify owning stage -> fix root cause -> re-run the failed check -> verify pass before advancing.
