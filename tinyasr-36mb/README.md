# tinyasr-36mb

Teardown note of a 2m50s vertical Short: Solostack, 「36MB 받아쓰기 AI, 1.6GB만큼 정확할까」 — Telegram's 36MB TinyASR vs Whisper.

- source: https://www.youtube.com/shorts/MpXxJuKWH40
- live (4 locales): https://dogebi.github.io/tinyasr-36mb/ (+ `/en/`, `/zh/`, `/ja/`)

## What is here

- `scripts/build.py` — single builder; writes `index.html`, `en/`, `zh/`, `ja/` and seven inline SVGs
  (eight-act timeline, accuracy bars, 10dB/5dB noise panels, speed + model-size ladder, 100-cell scene).
- `scenes.js` — playable 100-cell grid ("100글자 중 몇 글자 틀릴까") with model switcher; labels from a
  per-locale JSON block emitted by `build.py`.
- `motion.js`, `styles.css`, `theme.js` — paper sheet, light/dark toggle, scroll reveal, animated bars.
- `src/meta.json`, `src/subs_json.ko.json3` — yt-dlp metadata and the Korean auto-caption track (video not committed).
- `out/breakdown.json` — automatic shot breakdown (hint only).

Rebuild: `python3 scripts/build.py`

## Measured numbers (downloaded copy / captions / frames)

| item | value | how |
|---|---|---|
| length / frame | 169.86 s (2:50) · 1080×1920 · 30 fps | ffprobe |
| codec / bitrate | VP9 + Opus · 1.44 Mbps · 30.6 MB | ffprobe |
| cuts | 17 · mean 10.0 s · longest 22.5 s · shortest 3.0 s | automatic breakdown |
| production (hint) | code/template 87% + 3D 13%, confidence 0.645 | classifier · hint only |
| speech | single narrator · 1,155 chars · 408 chars/min | caption json3 |
| audio | mean −19.2 dBFS · peak −1.5 dBFS · music ≈126 BPM | ffmpeg / auto analysis |
| palette | #0e101d navy · #ffbe62 amber bar · #92a7e0 blue bar · #151821 card | frame pixels |
| layout | headline 10–17% · Solostack watermark top-left 2–4% · subtitles y≈77–79% · credit strip 81–83% | frame read |
| reach | 7,027 views · 189 likes (2.7%) · 3 comments · 17,900 subs | metadata at capture |

## Numbers quoted from the video (author-measured, not reproduced here)

FLEURS Korean 120 sentences, CER: TinyASR 36MB 2.96%, Whisper large-v3-turbo 1.6GB 2.72%, small 488MB 5.22%,
base 148MB 11.01%, tiny 78MB 18.03%. Mixed voices 10dB: 6.13% / 21.2% / 3.56% · 5dB: 24.5% / 56.5% / 17.8%.
7m13s (433 s) audio → 18.7 s on Android Chrome, 23.3 s on a single Mac mini core. Licence changed 2026-12-29
to Apache 2.0 (crates.io 0.1.0 still GPL as of 12-30).

## Rights

Every visual is an SVG redraw — no video stills, no photos, no phone screenshots, no person drawn.
The source mp4 is not hosted. The page comes down on the rights holder's request.
