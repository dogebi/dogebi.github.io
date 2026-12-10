# minical-build-log

ZeroCho TV 쇼츠(2:33, 바이브코딩 2탄)를 해부한 정적 페이지.
캘린들리형 예약 서비스를 Codex + Superpowers로 만드는 과정을 단계별로 정리했습니다.

- 라이브: https://dogebi.github.io/minical-build-log/
- 원본: https://www.youtube.com/shorts/iGWJj0UfTv4 (ZeroCho TV, 2026-06-27)

## 구성

```
index.html            한국어
en/ zh/ ja/           English / 简体中文 / 日本語
styles.css            편집 디자인 + 타임라인 스트립
charts.json            구간 길이 차트 스펙 (7구간 · 합계 153초)
scripts/build.py       4개 로케일 HTML + charts.json
scripts/make_svgs.py   charts.json → assets/svg/<lang>/seg-<lang>.svg
assets/frames/         화면 영역 크롭 6장 (608×625, 인물 제외)
```

```bash
python3 scripts/build.py
python3 scripts/make_svgs.py --spec charts.json --out assets/svg
```

## 영상에서 확인한 사실

| 항목 | 값 |
|---|---|
| 길이 · 규격 | 2:33 (152.5초) · 608×1080 · 30fps |
| 컷 · 자막 | 31컷 · 자동 자막 93줄 |
| 도구 | Codex + Superpowers 플러그인 (brainstorming, TDD 워크플로) |
| 프로젝트 | `minical` |
| 스택(화면 표기) | NestJS · SQLite(better-sqlite3) · HTML/CSS 목업 |
| 직접 쓴 프롬프트 | 1줄 — "로컬뿐만 아니라 VPS에 배포할 수 있게 구성해 주세요" |
| 수정 3회 | 달력 기반으로 → Pretendard 폰트 → 관리자 비밀번호 |
| 결과 | 09:00–21:00, 30분 간격 슬롯 · 예약 시간 차단 · /admin 암호 |
| 배포 | DNS A 레코드 → VPS IP, 커밋은 zerocho/minical |

## 출처

영상·화면·수치는 ZeroCho TV의 것이며 이 페이지는 해설 목적의 정리입니다.
프레임은 화면 영역만 크롭해 인물을 제외했습니다. 문제가 되면 폴더를 내리겠습니다.
