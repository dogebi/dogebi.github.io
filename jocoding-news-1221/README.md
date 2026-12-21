# jocoding-news-1221 — 4-language IT-news teardown

Teardown of JoCoding's 2h42m live IT news broadcast on 2026-12-20 (YouTube `5DG2uvxfKYM`):
Skydive and silent speech, GPT-6.3 Astra use cases, Vending Bench 3 and a Millennium Prize
proof, Gemini Helium / Live / Titanium, Anthropic's pre-training block and Rattle, Muse
Video 2 / Kling 4.5 / Seedance 2.6 / DeepSeek 1214, robots and the ZEPA world model,
Korean AI, and the 2027 outlook.

- Live: https://dogebi.github.io/jocoding-news-1221/ (ko / en / zh / ja, light + dark, down to 320 px)
- One builder: `scripts/build.py` → `index.html`, `en/`, `zh/`, `ja/` (paper editorial sheet);
  transcript in `transcript.js` (126 paragraphs from the Korean auto-caption)
- Every visual is an inline SVG redrawn by the builder (timeline, quote/diagram cards,
  benchmark cards, adoption bars) — no video stills, no photos.
- The video has no description, tags or public chapters; the 48 chapters in section 12 are
  derived from auto-caption timestamps and labelled as such.
- `src/` is local working files (metadata, captions); the mp4 was not downloaded or hosted.
- Unofficial study note; figures are quoted from the video and not independently verified.
