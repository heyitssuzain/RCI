# Continuity Tracking & Story Ledger

Good Roblox stories feel coherent because characters, props, locations, time, and facts stay consistent across cuts and episodes. RCI tracks these in `.project/continuity-ledger.json`.

## Tracked Categories

| Category | What to Track | Example |
|---|---|---|
| `appearance` | Outfit, hair clip, glasses, headphones, dampness/dirt | `Male_02` wears `white_gothic_school_uniform` with black clip on right fringe |
| `prop` | Which hand holds a prop, where it was placed, condition | Silver ring left on cathedral stairs in `Scene_01`, returned in `Scene_02` |
| `location` | Door states, weather, lighting continuity, spatial geography | Courtyard gate open after `Male_01` enters in `Scene_03` |
| `time` | Time of day, elapsed story duration, flashbacks | Same evening: `16:48` interior sunset -> `23:30` exterior moonlight implies time jump |
| `state_change` | Injuries, tears, broken glass, emotional shifts | `Female_02` sleeve torn on iron fence in `Scene_02`; must persist in `Scene_03` |
| `dialogue_fact` | Promises, secrets, names, lies revealed on screen | `Male_02` said he arrived at 4:00 PM; later evidence contradicts it |
| `story_thread` | Setup/payoff obligations and unresolved cliffhangers | Why did `Male_01` know where the ring was dropped? |

## Entry Shape (`.project/continuity-ledger.json`)

```json
{
  "entries": [
    {
      "id": "CL_001",
      "category": "prop",
      "summary": "Male_02's silver signet ring is dropped on the lower cathedral stair.",
      "introduced_in_scene": "Scene_01",
      "resolved_in_scene": "Scene_02",
      "characters": ["Male_02", "Female_02"],
      "status": "resolved",
      "notes": "Female_02 picks it up between scenes and holds it in her left hand in SH_004."
    }
  ]
}
```

## Review Rule

Before capturing or finalizing a cut:
1. Run `python scripts/validation/validate_project.py <project-dir>` to verify all referenced scenes and characters exist.
2. Check every entry with `status: "open"` — either pay it off or mark it deliberately as `status: "intentional_cliffhanger"`.
3. Verify each `state_change` and `appearance` note against actual Studio screenshots (`screen_capture`).
