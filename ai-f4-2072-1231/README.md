# ai-f4-2072-1231

Teardown note of a 13-second X clip: 「硅谷AI巨头F4 差点带我们去了2072年」 by 勇敢牛牛 (@0x_Jay7).

- source post: https://x.com/0x_Jay7/status/2138473839751553075
- live (4 locales): https://dogebi.github.io/ai-f4-2072-1231/ (+ `/en/`, `/zh/`, `/ja/`)

## What is here

- `scripts/build.py` — single builder; writes `index.html`, `en/`, `zh/`, `ja/` and the four inline SVGs.
- `styles.css`, `theme.js` — paper sheet (light/dark tokens, theme toggle, wide-table scrollers).
- `src/meta.json` — yt-dlp metadata (the video file itself is not committed).
- `out/breakdown.json` — automatic shot breakdown (1 shot, AI-generated video 100%, confidence 0.699).

Rebuild: `python3 scripts/build.py`

## Measured numbers (only from the video)

| item | value | how |
|---|---|---|
| length / frame size | 13.0 s · 720×1280 (9:16) · 24 fps · 312 frames | ffprobe |
| codec / bitrate | h264 791 kbps + aac 128 kbps · 1.50 MB | ffprobe |
| shots | 1 (0.0–13.0 s), no cuts | automatic breakdown |
| production | AI-generated video 100%, confidence 0.699 | classifier (hint only) |
| palette | warm beige mean RGB (173,141,128), pajama blue ≈ #8888a8 | pixel histogram |
| motion | mean frame delta 2.11, peak 5.53 at 7.2 s | 10 fps, 90×160 RGB |
| audio | mean −30.2 dBFS, peak −7.9 dBFS, silence 9.8%; music + short hum, no narration | ffmpeg + whisper |

## Rights

Every visual is an SVG redraw — no video stills, no photos, no face or likeness drawn
(portrait rights: the four faces resemble real public figures). The source mp4 is not
hosted. The page comes down on request from the rights holder.
