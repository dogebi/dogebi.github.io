# multi-agent-3pc

코난쌤(conanssam) 유튜브 12:30 영상 **「컴퓨터 여러 대를 하나로 제어하는 방법｜허더·오르카·파세오 비교」** 를
해부한 정적 페이지(ko/en/zh/ja).

- 라이브: https://dogebi.github.io/multi-agent-3pc/
- 원본: https://youtu.be/9iS4552JnaI (2026-11-13 · 9,354회)

## 구성

```
index.html            한국어
en/ zh/ ja/           English / 简体中文 / 日本語
styles.css            편집 디자인 + 17챕터 타임라인
charts.json           메모리 비교 차트 스펙
scripts/build.py      4개 로케일 HTML 생성 (본문·챕터 라벨·캡션 사전 포함)
scripts/make_svgs.py  charts.json → assets/svg/<lang>/mem.svg
assets/frames/        챕터 전환 지점 프레임 6장 (1920×1080)
```

```bash
python3 scripts/build.py
python3 scripts/make_svgs.py --spec charts.json --out assets/svg
```

## 영상·설명란에서 확인한 사실

| 항목 | 값 |
|---|---|
| 규격 | 12:30 (749.8초) · 1920×1080 · 30fps |
| 비교 대상 | 오르카(Orca) · 파세오(Paseo) · 허더(Herdr) |
| 메모리 | 오르카 약 540MB · 파세오 약 875MB(영상 표기 870MB) · 허더 TUI 약 70MB |
| 챕터 | 17개 (자막 정리 후 495줄) |
| 구성 | M5 Air 32GB(주) + M2 Max + A4000 서버 |
| 핸드오프 | ide-mod — 인수인계서 전달, 로컬 파일·미커밋 변경은 자동 이전 안 됨 |
| 관측 | Phoenix(OpenTelemetry) · Trackio(Hugging Face, 베타) |

### 정정 (영상 설명란의 자기 정정)

- 페르마의 마지막 정리는 앤드루 와일스가 이미 증명 — 영상 사례는 형식적 재현 실험
- W&B는 무료 플랜이 있음
- Trackio는 W&B가 아닌 Hugging Face 제작

## 주의

메모리 수치는 액티비티 모니터의 메모리 열 기준이며, 앱·데몬·세션 상태가 달라 동일 조건 벤치마크가 아닙니다.
프레임은 영상에서 인용했고, 문제가 되면 폴더를 내리겠습니다.
