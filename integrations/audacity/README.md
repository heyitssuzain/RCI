# Audacity Optional Audio Polishing Guide

Audacity is optional. Use it when voiceover recordings or ambience beds need manual cleanup before FFmpeg mixing:

1. **Noise Reduction** (profile room tone -> subtle reduction `6–9 dB`).
2. **High-Pass Filter** (`80 Hz`, 12 dB/oct) to remove low rumble.
3. **Gentle Compression** (`Ratio 2.5:1–3:1`, soft knee) for consistent dialogue presence.
4. **Limiter** (`-1.0 dBTP` ceiling) to prevent clipping.
5. Export clean WAV (`48 kHz`, 24-bit) into `Production/voice/` or `Production/audio/`.
