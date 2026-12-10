# short-local-ai

YouTube Shorts 한 편(2:05)을 메모리 관점에서 정리한 정적 페이지.
"집에서 AI 돌리려면 RTX 5090 · DGX Spark · Mac mini 중 뭘 사야 하나"를
모델 크기 → 4비트 손실 → 대역폭 → 적재 가능성 순서로 따라갑니다.

- 라이브: https://dogebi.github.io/short-local-ai/
- 원본: https://www.youtube.com/shorts/mgH7oL3wZGo (ai_study_ever, 2026-10-31)

## 구성

```
index.html            한국어
en/ zh/ ja/           English / 简体中文 / 日本語
styles.css            편집 디자인
charts.json           차트 스펙 (4비트 손실 · 모델 메모리 · 대역폭)
scripts/build.py      4개 로케일 HTML + charts.json 생성
scripts/make_svgs.py  charts.json → assets/svg/<lang>/*.svg
assets/frames/        슬라이드 완성 지점 6장 (608×1080)
```

```bash
python3 scripts/build.py
python3 scripts/make_svgs.py --spec charts.json --out assets/svg
```

## 수치 (모두 영상 발화·설명란 인용)

| 항목 | 값 |
|---|---|
| 길이 | 2:05 (125.3초) · 608×1080 세로 |
| 모델 메모리 공식 | 파라미터 수 × 숫자 하나의 바이트 |
| 8B · 16bit | ≈16GB (8 × 2바이트) |
| 70B · 4bit | ≈35GB |
| 200B · 4bit | ≈100GB |
| 4bit 손실 (Qwen2 평균) | 72B 81.3→81.2 · 7B 66.9→64.1 · 0.5B 34.4→29.7 |
| RTX 5090 | 32GB GDDR7 · 512-bit · 1,792 GB/s |
| Mac mini (M5 Pro) | 64GB 통합 · 307 GB/s |
| DGX Spark | 128GB LPDDR5x · 256-bit · 273 GB/s |
| 실측 파일 | Qwen3-Embedding-0.6B 1.19GB · Qwen3-8B-MLX-4bit 4.35GB |

6배 차이의 근거는 영상 설명대로 버스 폭 2배(512 vs 256) × 줄당 속도 3배입니다.
공식 스펙 기준 실제 비율은 1,792 / 273 ≈ 6.6배입니다.

## 출처

영상과 수치는 원작자(ai_study_ever)의 것이며, 이 페이지는 해설·비평 목적의 정리입니다.
프레임 이미지는 영상에서 추출한 인용입니다. 문제가 되면 폴더를 내리겠습니다.
