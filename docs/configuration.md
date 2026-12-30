# Configuration Guide

## Optional Environment Variables
Never commit secrets. Set optional provider keys only in your OS environment or local `.env` (gitignored):
- `OPENAI_API_KEY` — Optional OpenAI TTS adapter
- `ELEVENLABS_API_KEY` — Optional ElevenLabs voice adapter
- `GEMINI_API_KEY` — Optional Gemini TTS adapter

## Project Configuration (`.project/project.json`)
Key fields created by `scripts/utilities/project_state.py init`:
- `title`: Project name
- `formats`: `["9:16", "16:9"]`
- `target_duration_seconds`: e.g., `60.0`
- `fps`: `60`
- `audience`: `"US Gen-Z"`
