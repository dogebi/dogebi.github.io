# kv-cache-explained-1230

Teardown note of a 13-second X clip: 「How KV caching works」 by Tech with Mak (@techNmak).

- source post: https://x.com/techNmak/status/2138222016285319215
- live (4 locales): https://dogebi.github.io/kv-cache-explained-1230/ (+ `/en/`, `/zh/`, `/ja/`)

## What is here

- `scripts/build.py` — single builder; writes `index.html`, `en/`, `zh/`, `ja/` and the four inline SVGs.
- `styles.css`, `theme.js` — the paper sheet (light/dark tokens, theme toggle, wide-table scrollers).
- `src/meta.json` — yt-dlp metadata for the post (video file itself is not committed).
- `out/breakdown.json` — automatic shot breakdown (2 shots, code/template render 100%, confidence 0.582).

Rebuild: `python3 scripts/build.py`

## Measured numbers (only from the video)

| item | value | how |
|---|---|---|
| length / frame size | 13.0 s · 1600×1200 (4:3) · 60 fps · 780 frames | ffprobe |
| codec / bitrate | h264 · 1.36 Mbps · 2.11 MiB · no audio stream | ffprobe |
| shots | 2 (0.0–12.3 s · 12.3–13.0 s), 1 dissolve, 6.5 s average | automatic breakdown |
| production | code/template render 100%, confidence 0.582 | classifier (hint only) |
| palette | #ffffff background 91%, black type, blue accent ≈ #2440d8 | frame pixel histogram |
| motion | mean frame delta 0.73, peak 5.70 at 10.8 s | ffmpeg 10 fps, 160×120 RGB |
| weights shown | D: 6.5 · 0.5 · 30.0 · 63.0% / E: 19.4 · 10.2 · 22.9 · 39.2 · 8.2% | on-screen read |

## Rights

Every visual is an SVG redraw (no video stills, no photos, no person or avatar drawn —
portrait rights). The source mp4 is not hosted. The page comes down on request from the rights holder.
