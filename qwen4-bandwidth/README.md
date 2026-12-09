# Qwen4 메모리 대역폭 노트

안될공학 「용량만 보고 사면 후회 — 맥북 프로·RTX 스파크에 Qwen4 올려보니 갈린 메모리 대역폭 전쟁」(2026.12.08, 14:47) 영상을 프레임 단위로 해부해, 영상이 제시한 수치와 논리를 한 장짜리 웹 리포트로 재구성한 프로젝트입니다.

- 원본 영상: https://youtu.be/bcksryORmow
- 배포: https://dogebi.github.io/qwen4-bandwidth/

## 구성

```
index.html          한국어 (기본)
en/index.html       English
zh/index.html       简体中文
ja/index.html       日本語
styles.css          편집 디자인 (라이트 테마, 비대칭 그리드)
app.js              대역폭 차트 · 오프로드 계산기 · 구간 타임라인 · 프레임 갤러리 (ko/en/zh/ja 사전 내장)
transcript.js       YouTube 자동 자막 정리 원문 (8문단, 한국어 원문)
assets/svg/<lang>/ 영상 그래픽 8장 — 언어별 SVG (ko/en/zh/ja, scripts/make_svgs.py로 생성)
assets/frames/      1280px 실사 프레임 6장 (00:08 / 00:45 / 05:00 / 07:10 / 12:50 / 13:50)
```

## 그래픽 재작성

영상 슬라이드 8장은 스크린샷 PNG 대신 SVG로 다시 그렸습니다(`scripts/make_svgs.py`).
숫자·구성은 영상 그대로, 라벨만 4개 언어로 생성되므로 확대해도 깨지지 않고 로케일마다 문구가 맞습니다.
원본 캡처 PNG는 git 이전 커밋에 남아 있고, 배포본에서는 제거했습니다(3.5MB → 448KB).

## 다국어

4개 로케일은 같은 파일을 공유합니다. 각 페이지는 `<script>window.LANG='en'</script>` 만 다르게 설정하고,
`app.js` 안의 사전(`I18N`)이 차트 행 이름·탭·구간 타임라인·프레임 캡션을 해당 언어로 렌더합니다.
본문은 로케일별 HTML에 직접 번역되어 있고, 서로 `hreflang` alternates로 연결됩니다.

## 내용

1. 한 줄 결론 — 33GB 파일, 토큰당 2.2GB 읽기
2. 지능 (Artificial Analysis 25점, DeepSWE 61.8)
3. MoE가 빠른 이유 (N-gram 참조표·MTP)
4. 메모리 대역폭 지도 89.6 → 3,300 GB/s (탭 차트)
5. VRAM의 함정 (PCIe 오프로드, 인터랙티브 계산기)
6. 램 4개가 느린 이유 (9900X 5600→3600)
7. 퀄컴 HBC (0.33 pJ/bit, 8W 스로틀링)
8. 실측 사례 표
9. 프리필 vs 디코드
10. 구매 체크리스트
11. 참조 이미지 갤러리
12. 영상 해부 노트 (rea-video)

## 데이터 출처

모든 수치는 영상 발화·화면 그래픽 인용입니다. 일부는 커뮤니티 실측(M4 Max Mac Studio / DGX Spark)과 보도(노트북체크) 기반이며, 본문에 그 성격을 표기했습니다.

## 로컬 실행

```bash
python3 -m http.server 8811
# http://localhost:8811
```

빌드 없음 — 정적 파일 3개 + 이미지. GitHub Pages(공개 허브 저장소 `dogebi/dogebi.github.io`의 `qwen4-bandwidth/`)로 배포합니다.
