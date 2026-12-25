# ed-channel

애드(ED) 유튜브 채널(@edward98777) 롱폼 영상 **126개 전체** 해부 사이트 (4개 언어 허브 + 영상별 미니 해부 노트).

- 라이브: https://dogebi.github.io/ed-channel/
- 허브: `index.html`(ko) · `en/` `zh/` `ja/` — 채널 요약 + SVG 차트 4종 + 영상 126개 목록
- 영상별 노트: `v/<videoId>/index.html` — 길이·조회수·게시일 KPI, 설명란 챕터 타임라인, 설명란, 해부 표, 자동 자막 전문, 교차검증 각주, 이전/다음 영상
- 그림: 전부 인라인 SVG. 영상 프레임·인물 사진 없음

## 빌드

```
python3 scripts/build.py
```

- 입력: `data/entries.json`(채널 목록) · `data/<id>.json`(영상 메타데이터, trim) · `data/subs/<id>.ko*.vtt`(자동 자막)
- 출력: `index.html`, `en/`, `zh/`, `ja/`, `v/<id>/index.html` ×126
- 테마/스타일: `styles.css`, `theme.js` (라이트/다크, 320px까지)

## 수집

`~/.hermes/cache/scratch/fetch_ed_channel.py` — yt-dlp로 영상별 메타데이터(제목·길이·조회수·게시일·설명란·챕터)와 한국어 자동 자막을 받아 `data/`에 저장 (이어받기 지원).

## 출처·한계

- 영상 메타데이터는 수집 시점(2026-12-25)의 유튜브 공개 값
- 자동 자막은 플랫폼 자동 생성이라 오인식이 있음 — 각 영상 페이지에 명시
- 주제 묶음은 제목 키워드 우선순위 규칙(분류기 아님)
- 영상 내용 해석·요약은 넣지 않음 — 원문 자막과 설명란을 그대로 둠
- 126개 전체에 대한 샷/오디오 자동 분해는 돌리지 않음
