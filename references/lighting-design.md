# Lighting & Atmosphere Design

Use Roblox `Lighting` with `LightingStyle` / `Future` (ShadowMap fallback if constrained) plus `Atmosphere`, `BloomEffect`, `ColorCorrectionEffect`, and `DepthOfFieldEffect`.

## Signature Presets

| Preset | ClockTime | Key Tone | Fog / Atmosphere | Best For |
|---|---|---|---|---|
| `cathedral_wedding_warm` | `16.8` | Warm amber key + stained-glass color bounce | Density `0.28`, warm haze | Wedding halls, medieval vows |
| `moonlit_gothic` | `23.5` | Cool silver-blue moonlight + soft rim | Density `0.36`, slate blue | Rooftops, outdoor romance, secrets |
| `monochrome_studio` | `14.0` | Crisp high-contrast neutral key/rim | Density `0.12`, soft neutral | Character turnarounds & QA checks |
| `rainy_night_street` | `21.5` | Deep cyan-blue ambient + warm streetlamps | Density `0.42`, dark mist | Urban drama, tension, confrontations |
| `golden_hour_nostalgia` | `17.6` | Soft peach-gold backlight | Density `0.24`, warm tint | Flashbacks, bittersweet endings |

## Rules
- **Separate silhouette from background:** Always add subtle rim/back light behind dark-haired characters (`Male_01`, `Male_03`, `Female_01`, `Female_03`) so black hair never merges into dark walls.
- **Protect highlights on white hair:** Clamp `BloomEffect.Intensity` (e.g. `<= 0.35`) so `Male_02` and `Female_02` hair retains strand detail instead of blowing out to flat white.
- **Shallow Depth of Field:** Keep `FarIntensity` subtle (`0.15–0.35`) and tie `FocusDistance` to the active camera-to-subject distance.
