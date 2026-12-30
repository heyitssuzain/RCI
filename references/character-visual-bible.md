# Character Visual Bible (Canonical Design Specification)

> **Permanent Design Requirement.** These textual specifications are the authoritative visual reference for RCI's signature cast. Do **not** replace them with default Roblox catalog avatars, ordinary blocky characters, or random anime characters.

## 1. Global Art Direction

- **Style Hybrid:** Recognizable Roblox character silhouette + anime-inspired facial design + dimensional layered 3D hair + premium monochrome gothic streetwear.
- **Primary Rig Standard:** `R15` (use `R15+` with `dynamicHead: true` when supported by `generate_avatar`). Support `R6` only when explicitly required by a project.
- **Face Language:** Large controlled anime-inspired eyes, shaped eyelids, defined eyebrows, small expressive mouth, subtle blush when appropriate, distinct eye color, readable emotional expressions.
  - **Avoid:** generic smiling Roblox faces, overly childish baby faces, random face textures, excessive caricature, inconsistent eye shapes across shots.
- **Hair Language:** Layered dimensional clumps/strands, front bangs, side locks, back layers, natural asymmetry, clear silhouette. Avoid flat single-shell hair.
- **Asset Structure in Studio / Repo:**

```text
Assets/Characters/
  Male/
    Male_01/   (CharacterModel, IdentityProfile, Face, Hair, Accessories, Outfits, Animations, Expressions)
    Male_02/
    Male_03/
  Female/
    Female_01/
    Female_02/
    Female_03/
```

---

## 2. Male Character Lineup

### `Male_01` — The Black Gothic Introvert
- **Identity:** Quiet, mysterious, reserved, slightly intimidating.
- **Hair:** Jet-black, thick, messy, layered; long irregular bangs partially covering forehead; slightly spiky upper silhouette; natural asymmetric volume.
- **Face:** Anime-inspired narrow, slightly sleepy dark grey/charcoal eyes; neutral serious expression; defined eyebrows.
- **Head Accessories:** Large black over-ear headphones with white/silver decorative symbol on earcups; small star-shaped hair clip.
- **Outfit:** Oversized black gothic streetwear jacket/hoodie; white stripe details on sleeves; white cross motifs; layered black garments; slightly oversized sleeves.
- **Accessories:** Silver chain necklace; dark decorative belt; small metal cross/star details.
- **Palette:** Jet black, charcoal, silver, white accents.
- **Personality Animation:** Minimal body movement, subtle head turns, relaxed posture, occasional side-eye, controlled facial reactions.

### `Male_02` — The White-Haired Center Character *(Primary Male Lead)*
- **Identity:** Calm, intelligent, mysterious, premium gothic aesthetic.
- **Hair:** Bright silver-white, thick and voluminous, messy layered spikes, multiple directional strands, long front bangs, slightly uneven silhouette, white/silver highlights, black hair clip crossing part of the fringe. **Must be dimensional, never a flat white cap.**
- **Face:** Anime-inspired dark grey eyes, **rectangular black-framed glasses**, relaxed slightly sleepy expression, small controlled mouth, defined eyebrows.
- **Upper Outfit:** White short-sleeved button-up shirt, black necktie, black-and-white gothic school-uniform aesthetic, dark embroidered-style chest badge with skull-and-crossbones-inspired insignia, black wrist accessory, clean fabric folds.
- **Lower Outfit:** Loose white trousers with large black gothic cross motifs, decorative black graphics, silver chains attached to waist/belt area, dark belt hardware.
- **Accessories:** Black wristband, silver chains, optional headphones around neck, black gothic detailing.
- **Palette:** Pure white, silver, black, very subtle grey.
- **Personality Animation:** Calm idle, slow head turns, natural blinking, small emotional reactions, relaxed posture, subtle conversational gestures.

### `Male_03` — The Black-Haired Streetwear Rebel
- **Identity:** Confident, rebellious, cool, mysterious.
- **Hair:** Messy jet-black, thick layered volume, uneven bangs, spiky side sections, slightly wild silhouette.
- **Face:** Dark sunglasses, confident expression, small mouth, slightly tilted head.
- **Outfit:** White oversized hoodie, black inner shirt, black graphic detailing, gothic decorative motifs, relaxed oversized fit.
- **Accessories:** Silver cross pendant, silver necklace, dark accessories. *(No smoking required; use a cigarette-free alternative mouth prop only if a story beat calls for it.)*
- **Palette:** White, black, silver.
- **Personality Animation:** Relaxed stance, one shoulder slightly lower, confident head movement, small gestures, natural walk cycle.

---

## 3. Female Character Lineup

### `Female_01` — The Black-Haired Star Girl
- **Identity:** Quiet, reserved, confident, slightly mysterious.
- **Hair:** Long, thick black hair, straight layered bangs, extends down back, slightly curved side locks, smooth yet dimensional silhouette.
- **Face:** Anime-inspired dark eyes, calm slightly sleepy expression, subtle blush, defined eyelashes.
- **Accessories:** Large black headphones with white star symbol on earcups; small star hair clip.
- **Outfit:** Black off-shoulder top with white star symbol on front, oversized black sleeves, gothic streetwear, black decorative belt, silver chain details.
- **Palette:** Jet black, white accents, silver.

### `Female_02` — The White-Haired Gothic Center Girl *(Primary Female Lead)*
- **Identity:** Premium, elegant, mysterious, intelligent, visually distinctive.
- **Hair:** Very light silver-white, long thick voluminous layered strands, soft front bangs, long side locks, multiple curved hair sections, large black ribbon/bow accessory, black cross-shaped hair clip.
- **Face:** Anime-inspired dark eyes, sleepy slightly serious expression, subtle blush, carefully designed eyelids.
- **Outfit:** White shirt, black necktie, dark gothic badge with skull-inspired emblem, black-and-white sleeves, oversized white trousers with large black cross motifs and decorative chains.
- **Accessories:** Black over-ear headphones around neck, black cross details, silver chains, small gothic accessories.
- **Palette:** Pure white, silver, black.

### `Female_03` — The Black-Haired Cat-Hood Girl
- **Identity:** Quiet, cute yet mysterious, slightly shy, subtle emotional reactions.
- **Hair:** Long black hair, straight thick bangs, smooth side locks, extending below shoulders.
- **Headwear:** Oversized white hoodie with **integrated cat-ear silhouette**, black bows, black cross details, soft white fabric appearance.
- **Face:** Dark anime-inspired eyes, calm expression, small mouth, subtle blush.
- **Outfit:** Black-and-white gothic clothing, white oversized sleeves, black fitted elements, gothic cross motifs, layered silhouette.
- **Palette:** White, black, subtle silver accents.

---

## 4. Persistent Identity Contract

Every character record in `.project/character-bible.json` must lock:
1. `character_id` (e.g., `Male_02`)
2. `face_identity` (eye shape/color, brows, mouth, glasses/sunglasses, blush)
3. `hair_identity` (color, silhouette, bangs, clips/ribbons)
4. `body_proportions` (height, build, rig type `R15`/`R15+`/`R6`)
5. `base_outfit_id` + swappable `outfit_variants`
6. `accessory_collection`
7. `animation_rig_path`
8. `expression_library`
9. `voice_profile_id`
10. `personality_profile`

Outfits may change between episodes; **face, hair, proportions, voice, and core identity must remain recognizable.**

## 5. Fidelity Reporting & Fallbacks

When comparing a Studio model against this bible via `screen_capture`:
- Mark each trait as `MATCHED`, `APPROXIMATE`, `MISSING`, or `FALLBACK_REQUIRED`.
- If native `generate_avatar` / `generate_mesh` cannot achieve layered hair, sharp rectangular glasses, or crisp badge decals:
  1. Generate a custom accessory/hair mesh with `generate_mesh` or import a Blender-created FBX/GLB mesh.
  2. Apply a crisp decal/texture with `generate_texture` + `upload_image`.
  3. Weld/rig onto the head/torso attachment without altering face identity.
- Never claim pixel-perfect matching when a trait is approximate.
