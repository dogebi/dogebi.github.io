# ai-native-company-1231

Teardown note of a 5m14s Korean interview episode: 인텔리이펙트, 「혼자 잘 쓰던 AI를 회사 전체가 함께 쓰는 방법」 (episode 2).

- source: https://youtu.be/c4VYMhFGtpA
- live (4 locales): https://dogebi.github.io/ai-native-company-1231/ (+ `/en/`, `/zh/`, `/ja/`)
- sibling teardown (episode 1): https://dogebi.github.io/ai-tsunami-1231/

## What is here

- `scripts/build.py` — single builder; writes `index.html`, `en/`, `zh/`, `ja/` and four inline SVGs
  (17-chapter bars, three layouts + palette + subtitle box, two COS product slides, cut rhythm).
- `styles.css` (includes the `html[lang="ja"]` word-break override), `theme.js`.
- `src/meta.json` — yt-dlp metadata, 17 chapters (video file not committed).
- `out/breakdown.json` — automatic shot breakdown (122 shots, confidence 0.534 — hint only).
- `out/transcript.json` — local Whisper transcript (111 segments, Korean).

Rebuild: `python3 scripts/build.py`

## Measured numbers (from the video / transcript)

| item | value | how |
|---|---|---|
| length / frame size | 313.6 s (5:14) · 1920×1080 · 30 fps · 9,409 frames (uploaded 3840×2160) | ffprobe |
| codec / bitrate | h264 1.95 Mbps + opus 130 kbps · 82.0 MB | ffprobe |
| cuts | 122 · mean 2.57 s · median 2.23 s · longest 10.9 s · 23.3/min | auto breakdown |
| cuts / 30 s | 13·10·13·14·14·12·13·13·7·7·6 | auto breakdown |
| shot lengths | 0–1 s: 5 · 1–3 s: 83 (68.0%) · 3–6 s: 29 (23.8%) · 6–12 s: 5 | auto breakdown |
| production mix | AI 75% · code 16% · live 5% · 3D 2% · still 2%, conf 0.534 | classifier (hint; mislabels the interview) |
| speech | 111 segments · 304.6 s · 97.0% of runtime · 623 words · 122.7 words/min | local Whisper |
| audio | voice + music (≈107.7 BPM) · mean −19.7 dBFS · peak 0.0 dBFS · silence 0.3% | ffmpeg / breakdown |
| subtitle box | x 680–1239 (559 px) · y 878–957 (81–89%) · black box, white text | frame edges |
| watermark | top-right 「INTELLI EFFECT..」 | frame read |
| palette | #5473f6 · #3ab459 · #b2cef6 → #dadef5 | frame pixels |
| chapters | 17 timestamps, longest 30 s (74 words), shortest 8 s, sum 313.6 s | meta.json + transcript |

## Caveats

The team's claims (a director who struggled with computers used COS straight away, “simple enough
for primary-school children”, clients calling it innovative) are labelled as claims. The auto
classifier's production mix is a hint: its own output says platform re-encoding erased the noise
cues and 45% of the duration needs a VLM or a human look. Every visual is an SVG redraw; no video
stills, no person's face.
