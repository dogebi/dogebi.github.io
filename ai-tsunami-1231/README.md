# ai-tsunami-1231

Teardown note of a 4m39s Korean interview episode: 인텔리이펙트, 「AI 쓰나미에서 살아남기」.

- source: https://youtu.be/-AsTNHyZk0U
- live (4 locales): https://dogebi.github.io/ai-tsunami-1231/ (+ `/en/`, `/zh/`, `/ja/`)

## What is here

- `scripts/build.py` — single builder; writes `index.html`, `en/`, `zh/`, `ja/` and four inline SVGs
  (seven-act timeline, formula → reality, on-screen layouts + palette, cut rhythm + shot-length histogram).
- `styles.css` (includes the `html[lang="ja"]` word-break override), `theme.js` — paper sheet, light/dark, theme toggle.
- `src/meta.json` — yt-dlp metadata (video file not committed).
- `out/breakdown.json` — automatic shot breakdown (80 shots, confidence 0.438 — hint only).
- `out/transcript.json` — local Whisper transcript (63 segments, Korean).

Rebuild: `python3 scripts/build.py`

## Measured numbers (from the video / transcript)

| item | value | how |
|---|---|---|
| length / frame size | 278.9 s (4:39) · 1920×1080 · 30 fps · 8,365 frames | ffprobe |
| codec / bitrate | h264 1.89 Mbps + opus 116 kbps · 70.3 MB | ffprobe |
| cuts | 80 · mean 3.49 s · median 3.23 s · longest 8.2 s · shortest 0.63 s · 17.2/min | auto breakdown |
| cuts / 30 s | 10 · 9 · 6 · 9 · 9 · 9 · 7 · 10 · 9 · 2 | auto breakdown |
| shot lengths | 0–1 s: 2 · 1–3 s: 33 (41.2%) · 3–6 s: 41 (51.2%) · 6–12 s: 4 | auto breakdown |
| production mix | AI 47% · 3D 32% · code 10% · live 9% · still 2%, conf 0.438 | classifier (hint; mislabels the interview single) |
| speech | 63 segments · 252.9 s · 90.7% of runtime · 494 words · 117 words/min | local Whisper |
| audio | voice + music bed (ratio 0.83, ≈95.7 BPM) · mean −21.8 dBFS · peak −3.5 dBFS · no silence | ffmpeg / breakdown |
| subtitle box | bottom centre, y 895–955 at 1080 (83–88%), black pill + white text | frame read / crop |
| watermark | top-right 「INTELLI EFFECT..」 | frame read |
| palette | #cd755b · #ffffff · #080707 · #787878 | frame pixels |

## Caveats

The speaker's numbers (3–4 person projects done by one, 3–4× bidders, collapsing rates) are labelled
as his claims and not verified. The auto classifier's production mix is a hint: its own output notes
the platform re-encoding erased the noise cues and 36% of the duration needs a VLM or a human look.
Every visual is an SVG redraw; no video stills, no person's face.
