# Animation Principles for Roblox Cinematics

## Acting Over Movement
- **Anticipation:** Slight dip, breath, or head tilt 0.15–0.3s before a major action or line.
- **Follow-through:** Hair/coat accessories settle subtly; shoulders relax after speaking.
- **Asymmetry:** Never stand in a perfectly mirrored T/idle pose. Shift weight onto one hip; keep one shoulder slightly lower (especially `Male_03`).
- **Eye Contact & Micro-Blinks:** Characters blink naturally every 2.5–4.5s and turn eyes/head toward the active speaker slightly before turning the torso.

## Dialogue-to-Performance Mapping
Example line: *"I thought you would never come back."*
1. `0.0s` — Character looks slightly down/away (guard up).
2. `0.6s` — Brief breath/hesitation pause.
3. `1.1s` — Head lifts slowly; eyes lock onto listener.
4. `1.2s` — Camera begins slow dolly-in.
5. `1.4s` — Dialogue plays with subtle lip/jaw motion (if dynamic head) and micro-nod.
6. `3.3s` — Emotional hold (0.6–1.0s silence after line).
7. `3.9s` — Cut to listener reaction (blink, slight eyebrow raise, parted mouth).

## Blending & Transitions
- Use smooth `fadeTime` (`0.2–0.4s`) when crossfading `AnimationTrack`s (`track:Play(0.25)` / `track:Stop(0.25)`).
- Respect `Enum.AnimationPriority`:
  - `Idle` -> base breathing/posture
  - `Movement` -> walking/running
  - `Action` -> gestures, talking, emotional beats
  - `Action2`–`Action4` -> hero/climax overrides
- Characterize `Male_01` and `Male_02` with restrained, controlled motion; avoid bouncy/cartoonish exaggerated arcs.
