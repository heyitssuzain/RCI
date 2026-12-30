# Modular Voice Provider Adapters

RCI never hardcodes a single commercial TTS vendor or API key. Every character receives a unique `voice_profile_id` mapped to an adapter:

| Adapter | Status | Config Env Var | Notes |
|---|---|---|---|
| `manual_wav` | **Implemented (Zero-dep)** | None | Import actor or pre-generated WAV files into `Production/voice/` |
| `openai_tts` | **External Provider (Config)** | `OPENAI_API_KEY` | Optional scriptable synthesis |
| `elevenlabs` | **External Provider (Config)** | `ELEVENLABS_API_KEY` | Optional expressive character voices |
| `gemini_tts` | **External Provider (Config)** | `GEMINI_API_KEY` | Optional Gemini speech synthesis |

## Voice Assignment Rules
1. Never assign the same `voice_profile_id` to two speaking characters.
2. Target natural American English cadence with explicit emotional tags (`calm`, `guarded`, `quiet`, `confident`, `vulnerable`).
3. Keep raw generated WAVs in `Production/voice/` and register them in `.project/audio-cue-sheet.json` + `.project/asset-manifest.json`.
4. Never commit API keys or secrets into any repository file.
