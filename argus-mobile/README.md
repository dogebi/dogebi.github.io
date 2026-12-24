# Argus Mobile

[Argus](https://github.com/Ray-lea/Argus) (Windows 任务管理器 · Rust + GPUI)의 **모바일 화면 버전** — 스마트폰 화면(390×844)에 맞춘 인터랙티브 데모입니다.
단일 HTML 파일(`index.html`)이며 빌드·서버·의존성이 없습니다.

- 라이브: https://dogebi.github.io/argus-mobile/
- 원본 프로젝트: https://github.com/Ray-lea/Argus (AGPL-3.0-or-later)

## 페이지

| 탭 | 내용 |
| --- | --- |
| 프로세스 | 앱/백그라운드 그룹, 검색(이름·PID), CPU/메모리/이름 정렬, CPU 히트 틴트, 행 탭 → 상세 시트(작업 끝내기·효율성 모드·우선 순위 낮추기) |
| 성능 | CPU 큰 숫자 + 60초 스파크라인, 속도/온도/전력, 20개 논리 프로세서(P 12 / E 8), 메모리·디스크·네트워크·GPU 카드 |
| 기록 | 1시간 / 24시간 / 3일 / 7일 범위, 캔버스 추이 그래프, 그래프 탭 → 그 시각에 가장 바쁜 프로세스 5개 |
| 서비스 | 19개 서비스, 실행 중 개수, 검색, 시작/중지 토글 |

- 테마: 라이트/다크 (Argus 토큰: `#f3f3f3` / `#202020`, 강조색 `#0067c0` / `#4cc2ff`)
- 언어: 한국어 / English / 简体中文 (헤더의 `KO`/`EN`/`ZH` 버튼)
- 일시 중지(⏸)로 1초 시뮬레이션 틱을 멈출 수 있음

## 데이터에 대해

**모든 수치는 시뮬레이션입니다.** 실제 Argus는 Windows 10/11 네이티브 앱(권한 있는 프로세스·하드웨어·네트워크 수집)이고,
휴대폰 브라우저에서는 PC의 실시간 데이터를 읽을 수 없습니다. 프로세스 이름/경로/IP는 원본 데모와 같은 가상 값입니다.

## 실행

```bash
# 아무 정적 서버나
python3 -m http.server 8391 --bind 127.0.0.1
# 또는 파일을 브라우저에서 바로 열기 (file:// 동작)
```

## 원본과의 관계

UI 언어(색·치수·히트 규칙·용어)는 Argus의 `resources/theme.json`과 웹 데모(`website/src/styles/tokens.css`,
`website/src/components/replica/`)에서 가져왔고, 코드는 모바일용으로 새로 작성했습니다. Argus 원본은 AGPL-3.0-or-later입니다.
