# gemini-duplex-1217 — 4-language video teardown

Teardown of the 2:27 vertical Short 「AI가 내 말을 끊고 들어온다 — 구글 Gemini Live Duplex 1,
듣는 동안에도 말하는 원리」 by Solostack (YouTube Shorts `8lliFk3Syu0`, published 2026-12-17),
covering Gemini Live Duplex 1 vs Gemini Live 1, Full-Duplex-Bench v1.5, and ChatGPT SkyDive.

- Live: https://dogebi.github.io/gemini-duplex-1217/ (ko / en / zh / ja, light + dark, down to 320 px)
- One builder: `scripts/build.py` → `index.html`, `en/`, `zh/`, `ja/` (paper editorial sheet)
- Frames: every visual is an inline SVG redrawn by the builder (title card, UI mocks, three-card
  icons, official-diagram schematic, whiteboard sketch, table, end card) — no video stills, no
  photos, no person drawn (portrait rights).
- `out/` and `src/` are local working files (rea-video breakdown, downloaded mp4); the source mp4 is
  not hosted here. Rights holders may request removal of the quoted frames.
- Unofficial study note; figures (incl. company-reported benchmark scores) are quoted from the
  video and not independently verified.
