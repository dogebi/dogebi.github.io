# lastkv-kv-cache

Teardown note of a 14m12s Korean explainer: 안될공학 (host 패치), 「AI판 초전도체 논란인가, AI 메모리 10분의 1로도 가능...」 — KV cache basics and the **LastKV** study.

- source: https://youtu.be/oBLTCmi7ffg
- live (4 locales): https://dogebi.github.io/lastkv-kv-cache/ (+ `/en/`, `/zh/`, `/ja/`)

## What is here

- `scripts/build.py` — single builder; writes `index.html`, `en/`, `zh/`, `ja/` and seven inline SVGs
  (nine-act timeline, 36 GiB memory board, formula + five knobs, LastKV structure, benchmark bars,
  cost / training-step bars, Jevons + HBM–L2–SRAM hierarchy).
- `styles.css`, `theme.js` — paper sheet, light/dark tokens, theme toggle, wide-table scrollers.
- `scenes.js` — two playable scenes: KV-cache post-its piling up per token (cache / no-cache toggle) and LastKV chunks (old chunks keep only L32, memory counts 36 → 3.75 GiB). Labels come from a per-locale JSON block emitted by `build.py`.
- `motion.js` (+ the motion block at the end of `styles.css`) — scroll reveal, animated chart bars, LastKV arc draw-in with travelling dots, top scroll-progress line; opt-in behind `html.motion` and fully disabled under `prefers-reduced-motion`.
- `src/meta.json`, `src/subs_json.ko.json3` — yt-dlp metadata and the Korean auto-caption track (video not committed).
- `out/breakdown.json` — automatic shot breakdown (hint only).

Rebuild: `python3 scripts/build.py`

## Measured numbers (from the free file, captions and slides)

| item | value | how |
|---|---|---|
| length / frame | 852.2 s (14:12) · 1920×1080 · 29.97 fps | ffprobe |
| codec / bitrate | VP9 1.74 Mbps + Opus 106 kbps · 197 MB | ffprobe |
| audio | mean −17.7 dBFS · peak −3.5 dBFS | ffmpeg volumedetect |
| speech | single narrator · 2,008 word-blocks · 412 chars/min | caption json3 |
| cuts | 135 · mean 6.31 s · longest 22.2 s · shortest 0.23 s | automatic breakdown |
| production (hint) | code/template render 99% + AI video 1%, confidence 0.566 | classifier · hint only |
| palette | #f0e9d9 cream · #111d33 navy · #2a1e42 indigo · #f4c762 yellow | frame pixels |
| subtitle box | bottom centre y≈956–1016 (88–94% of 1080) | frame read |
| watermark | none | frame read |
| reach | 102,675 views · 979 likes (0.95%) · 137 comments · 446,000 subs | metadata at capture |

## Numbers the video quotes from the paper (not reproduced here)

3B / 128K on A100 80GB: weights ≈5.6 GiB, KV cache 36 GiB → 3.75 GiB (89.6% less). 8B + 1.7T tokens:
17-benchmark average 46.21 → 48.62 (captions say 48.61), HumanEval 36.46 → 50.30, MQAR 68.4 → 100.0,
RULER 124M 16.52 → 20.05, RULER 760M 34.2 → 34.3, VBench (14B video) 80.3 → 81.6. Training step time
+9.7~13.5% (760M 2.91→3.28 s, 1.5B 4.31→4.89 s, 3B 7.12→7.81 s). Workshop-stage result (description:
COLM 2026 workshop; captions mishear it as 2024).

## Rights

Every visual is an SVG redraw — no video stills, no photos, no avatar or person drawn. The source mp4
is not hosted. The page comes down on the rights holder's request.
