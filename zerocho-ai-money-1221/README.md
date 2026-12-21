# zerocho-ai-money-1221 — 4-language teardown note

Teardown of ZeroCho TV's 2026-12-18 video (23:08, `3jt5_ewYqxU`): "AI로 월 몇천만 원? 수익화 강의 결제 전 꼭 확인할 두 가지".
Covers the two questions to ask before paying for a monetization course, revenue vs profit, the saved-time
calculation, two public cases (Brock Coding ₩300k freelance job, Pieter Levels' 17-day ARR), the domain-knowledge
argument, and the paid Fish Audio S3 Pro segment (disclosed).

- Live: https://dogebi.github.io/zerocho-ai-money-1221/ (ko) · `en/` · `zh/` · `ja/`
- One builder: `scripts/build.py` (+ `scripts/text_zh_ja.py`) → `index.html`, `en/`, `zh/`, `ja/`, `app.js`, `content.js`
- Every visual is an inline SVG redrawn from the video's slides and narration — no frames, no photos, no people drawn.
- `src/` holds the mp4/metadata/auto-captions (gitignored); `out/` holds the automatic shot breakdown (gitignored).
- Figures are quoted from the narration and on-screen slides; the worked example is a hypothetical the speaker labels
  as such; "fewer than 5% use AI" is his impression, marked as a remark. Unofficial study note.
