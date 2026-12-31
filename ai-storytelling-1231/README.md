# ai-storytelling-1231

Teardown note of a 9m17s Korean YouTube lecture on storytelling: 애드(ED), 「AI 시대, 작은 채널을 폭발적으로 성장 시킬 가장 강력한 무기」.

- source: https://youtu.be/IWUdWl8Tv_I
- live (4 locales): https://dogebi.github.io/ai-storytelling-1231/ (+ `/en/`, `/zh/`, `/ja/`)

## What is here

- `scripts/build.py` — single builder; writes `index.html`, `en/`, `zh/`, `ja/` and four inline SVGs (six techniques, five-stage structure, character invocation, on-screen layout + palette).
- `styles.css` (with a `html[lang="ja"]` word-break override), `theme.js` — paper sheet, light/dark tokens, theme toggle.
- `src/meta.json` — yt-dlp metadata (video file not committed).
- `out/breakdown.json` — automatic shot breakdown (46 shots, mixed production, confidence 0.456 — hint only).
- `out/transcript.json` — local Whisper transcript (332 segments, Korean).

Rebuild: `python3 scripts/build.py`

## Measured numbers (from the video / transcript)

| item | value | how |
|---|---|---|
| length / frame size | 557.5 s (9:17) · 1920×1080 · 30 fps · 16,723 frames | ffprobe |
| codec / bitrate | h264 776 kbps + opus 123 kbps · 63.2 MB | ffprobe |
| cuts | 46 · mean 12.1 s · median 4.1 s · longest 72.2 s · 5.0/min | auto breakdown |
| production mix | code 45% · 3D 41% · AI 14%, confidence 0.456 | classifier (hint; mislabels the presenter) |
| speech | 332 segments · 511.2 s · 91.7% of runtime · 1,334 eojeol · 157/min | local Whisper |
| audio | voice-led, no music bed, mean −17.8 dBFS, peak 0.0 dBFS | ffmpeg / breakdown |
| palette | #efc83d · #ffffff · #1c1c1c · #7f766c | frame pixels |
| PiP window | 426×606 px, origin 74.8% across / 13.6% down | frame edge detection |
| chapters | 0:00 / 0:37 / 2:13 / 3:43 / 5:28 / 6:35 / 8:07 | description timestamps |

## Caveats

The channel-performance numbers quoted in the video (300k views, 20×, 10×, 1k → 400–500k) are the
presenter's own claims — the note says so and does not verify them. The auto classifier's
production mix is a hint: the breakdown itself reports that YouTube re-encoding erased the noise
cues it relies on. Every visual is an SVG redraw; no video stills, no presenter photo.
