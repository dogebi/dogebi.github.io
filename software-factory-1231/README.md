# software-factory-1231

Teardown note of a 24-second X clip: the "Software Factory" night-shift dashboard by codila (@0xCodila).

- source post: https://x.com/0xCodila/status/2138427593892536455
- live (4 locales): https://dogebi.github.io/software-factory-1231/ (+ `/en/`, `/zh/`, `/ja/`)

## What is here

- `scripts/build.py` — single builder; writes `index.html`, `en/`, `zh/`, `ja/` and the four inline SVGs.
- `styles.css`, `theme.js` — paper sheet (light/dark tokens, theme toggle, wide-table scrollers).
- `src/meta.json` — yt-dlp metadata (the video file itself is not committed).
- `out/breakdown.json` — automatic shot breakdown (3 shots, code/template render 100%, confidence 0.453).

Rebuild: `python3 scripts/build.py`

## Measured numbers (only from the video)

| item | value | how |
|---|---|---|
| length / frame size | 24.0 s · 1920×1080 · 60 fps · 1,440 frames | ffprobe |
| codec / bitrate | h264 2.36 Mbps + aac 128 kbps · 7.15 MB | ffprobe |
| shots | 3 (0.0–1.4 · 1.4–18.517 · 18.517–24.0 s) | automatic breakdown |
| production | code/template render 100%, confidence 0.453 | classifier (hint only) |
| brightness | luma 225 (light) → 43 (dark, 1.4 s) → 225 (18.5 s) | mean luma at 2 fps |
| experiments | 1 → 126 over 2–18 s (10h30 elapsed on screen) | frame read |
| score | 0.9979 → 0.9697 (lower is better) | frame read |
| kept / undone | 22 / 102 at the end, 1 crash | frame read |
| audio | music ≈120.2 BPM, C major; no narration; mean −19.4 dBFS | audio analysis |

## Rights

Every visual is an SVG redraw — no video stills, no photos, no face or avatar drawn
(the sidebar avatar in the source is not reproduced). The source mp4 is not hosted.
The background section cites one outside write-up (wink.run) and says so. The page
comes down on request from the rights holder.
