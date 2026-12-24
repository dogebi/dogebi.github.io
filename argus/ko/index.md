---
title: "Argus · 빠르고 현대적이며 다양한 정보를 한눈에 보여 주는 Windows 작업 관리자"
description: "Argus는 오픈 소스 Windows 작업 관리자입니다. GPU로 그리는 네이티브 인터페이스, 화면 주사율에 맞춰 흐르는 그래프, 포트, 파일 사용 확인, 프로세스별 디스크 I/O, 디스크 상태, 30일 기록을 제공합니다."
url: "https://argustask.com/ko/"
---

# 빠르고 현대적이며, 다양한 정보를 담은 Windows 작업 관리자

작업 관리자 대체 `Ctrl` `Shift` `Esc`키로 Argus 열기

Argus는 Rust로 Windows 정보를 직접 읽고 GPU에서 창을 그립니다. 프로세스, 성능, 서비스, 시작 프로그램, 네트워크 연결, 파일 사용 여부를 매끄럽게 반응하는 하나의 창에 담았습니다.

[Windows용 다운로드](https://dl.argustask.com/v0.9.2/Argus_0.9.2_x64-setup.exe) [포터블 버전 및 체크섬](https://argustask.com/argus/ko/download/)

[**v0.9.2** 출시일: 2026년 12월 21일 · 변경 사항](https://argustask.com/ko/changelog/#v0.9.2)

Windows 10 / 11 · x64 · ARM64 · 설치 파일 15.3 MiB · 오픈 소스 · AGPL-3.0

스폰서 [스폰서 되기 →](mailto:contact@argustask.com)

[Real official LLM APIs, clear pricing.](https://zhenapi.ai/p/argus)

## 화면 데모

- ![프로세스 페이지에서 앱별 보기를 프로세스 트리로 전환한 뒤 code를 검색해 Visual Studio Code와 자식 프로세스만 남깁니다](https://argustask.com/assets/feature-stills/processes-ko-light.svg)![프로세스 페이지에서 앱별 보기를 프로세스 트리로 전환한 뒤 code를 검색해 Visual Studio Code와 자식 프로세스만 남깁니다](https://argustask.com/assets/feature-stills/processes-ko-dark.svg)
  **프로세스**: 앱별, 프로세스 트리, 목록 또는 분포로 보기, 검색·정렬 및 프로세스 트리 끝내기 지원. 여러 프로세스 일괄 끝내기 및 우선 순위 변경, CPU 코어 선택, 프로세스 검사(핸들·모듈·스레드)를 지원하며, 32비트·서명 없음·응답 없음 프로그램과 리소스 누수 의심을 이름 옆에 표시합니다.
- ![성능 페이지에서 CPU 사용률, 속도, 온도, 소비 전력과 각 P 코어 및 E 코어별 그래프를 표시합니다](https://argustask.com/assets/feature-stills/performance-ko-light.svg)![성능 페이지에서 CPU 사용률, 속도, 온도, 소비 전력과 각 P 코어 및 E 코어별 그래프를 표시합니다](https://argustask.com/assets/feature-stills/performance-ko-dark.svg)
  **성능**: CPU 코어별 부하, 클럭, 온도, 소비 전력, 네트워크 처리량과 메모리, 디스크(SMART), GPU 세부 정보
- ![기록 페이지의 시간 범위 목록에서 3일을 선택한 뒤 그래프 위의 두 구간을 차례로 클릭해 각 구간에서 가장 바빴던 프로세스를 아래에 표시합니다](https://argustask.com/assets/feature-stills/history-ko-light.svg)![기록 페이지의 시간 범위 목록에서 3일을 선택한 뒤 그래프 위의 두 구간을 차례로 클릭해 각 구간에서 가장 바빴던 프로세스를 아래에 표시합니다](https://argustask.com/assets/feature-stills/history-ko-dark.svg)
  **기록 조회**: 시간 범위를 고른 뒤 그래프의 원하는 시점을 클릭해 당시 리소스를 가장 많이 사용한 프로세스 확인
- ![스프레드시트 파일을 창에 끌어다 놓으면 Excel과 Windows 탐색기가 사용 중임을 대화 상자에 표시하고 그중 하나를 끝냅니다](https://argustask.com/assets/feature-stills/files-ko-light.svg)![스프레드시트 파일을 창에 끌어다 놓으면 Excel과 Windows 탐색기가 사용 중임을 대화 상자에 표시하고 그중 하나를 끝냅니다](https://argustask.com/assets/feature-stills/files-ko-dark.svg)
  **파일 사용 확인**: 파일이나 폴더를 창에 끌어다 놓아 해당 경로를 사용 중인 프로세스 조회
- ![HandBrake를 오른쪽 클릭해 우선 순위를 낮음으로 설정한 뒤 효율성 모드를 켭니다](https://argustask.com/assets/feature-stills/rules-ko-light.svg)![HandBrake를 오른쪽 클릭해 우선 순위를 낮음으로 설정한 뒤 효율성 모드를 켭니다](https://argustask.com/assets/feature-stills/rules-ko-dark.svg)
  **바로 가기 메뉴**: 우선 순위 설정, 효율성 모드 켜기, 시작할 때마다 자동 적용되는 규칙 추가
- ![연결 페이지에서 8080을 검색해 포트를 수신 대기 중인 프로세스와 연결된 프로세스를 찾고 연결을 끊습니다](https://argustask.com/assets/feature-stills/ports-ko-light.svg)![연결 페이지에서 8080을 검색해 포트를 수신 대기 중인 프로세스와 연결된 프로세스를 찾고 연결을 끊습니다](https://argustask.com/assets/feature-stills/ports-ko-dark.svg)
  **연결 및 포트**: 포트 번호로 연결과 소유 프로세스를 찾고 바로 연결 끊기

휴대폰을 가로로 돌리면 바탕 화면 전체를 볼 수 있습니다

- GitHub 스타 **35k** 기준일: 12월 24일
- 다운로드 수 **445,247** GitHub Releases 누적
- 릴리스 수 **14** 시작일: 10월 16일
- 커밋 수 **20** 시작일: 12월 22일

문제의 원인을 바로 찾도록 설계했습니다. 페이지는 수십 밀리초 안에 열리고 그래프는 디스플레이에 맞춰 흐르며, 포트, 파일 사용 확인, 프로세스별 디스크 I/O, 디스크 상태, 30일간의 기록을 한곳에서 확인할 수 있습니다.

## 빠른 응답

클릭한 순간부터 화면에 페이지가 나타날 때까지 작업 관리자보다 훨씬 짧은 시간만 걸립니다. PID순 정렬: 52 ms(작업 관리자 871 ms).

AMD Ryzen 9 9950X, 측정 중 CPU 사용률 약 12%

마우스를 클릭한 시점(콜드 스타트는 프로그램을 시작한 시점)부터 대상 화면이 창에 모두 표시될 때까지 걸린 시간의 중앙값입니다. [측정 데이터](https://argustask.com/benchmarks/windows-interaction.json)

## 현대적인 화면

GPU가 그리는 네이티브 창이 디스플레이의 모든 프레임에 맞춰 움직입니다. 모양, 강조색, 테마는 Windows 설정을 따릅니다.

### 매끄럽게 흐르는 그래프

같은 부하 기록을 두 방식으로 그렸습니다. Argus는 디스플레이 주사율에 맞춰 곡선을 연속으로 이동하고, 작업 관리자는 갱신할 때마다 한 칸씩 이동합니다.

### 시스템 강조색 따르기

Windows 11에서는 Mica 배경을 사용합니다. 강조색을 고르면 위쪽 창에 바로 적용됩니다.

### 언제든 표시하거나 숨기기

전역 바로 가기 키는 바꾸거나 끌 수 있습니다. 시스템 트레이에 숨겨져 있으면 창 그리기를 멈추고 측정, 기록, 규칙 적용만 계속합니다.

### 수집부터 렌더링까지 네이티브

인터페이스는 Rust와 GPUI Kit으로 구동됩니다. 프로세스와 하드웨어 데이터는 NT 및 Win32 인터페이스에서 읽고, Direct3D 11로 창을 그린 뒤 DirectComposition으로 합성합니다.

## 풍부한 정보

작업 관리자에서는 다른 도구를 열어야 하거나 아예 표시되지 않는 정보를 바로 보여 줍니다. 두 도구가 다른 항목만 모았습니다.

| 확인할 내용 | Argus | 작업 관리자 |
| --- | --- | --- |
| 포트를 사용 중인 프로세스 찾기 | ‘연결’ 페이지에서 TCP·UDP 엔드포인트를 보여 주며, 정확한 포트 번호로 검색하고 연결을 끊을 수 있습니다 | 지원하지 않음(리소스 모니터 또는 명령줄 필요) |
| 파일을 사용 중인 프로세스 찾기 | 파일이나 폴더를 창에 끌어다 놓고 사용 중인 프로세스 종료 | 지원하지 않음(리소스 모니터 필요) |
| 부모와 자식 프로세스 관계 | 프로세스 트리 보기 | 앱별 그룹으로만 표시 |
| 디스크 읽기 및 쓰기 | 프로세스별 읽기, 쓰기, I/O 속도를 각각 표시 | 합산된 디스크 열 하나만 표시 |
| 디스크 상태 및 수명 | 디스크 세부 정보 페이지에 상태, 남은 수명, 온도, SMART 특성 표시 | 모델, 용량, 전송 속도만 표시 |
| 어제 부하가 높았던 시점 확인 | 기본 30일간 그래프를 보관하며 원하는 시점이나 구간에서 가장 바빴던 프로세스 표시 | 앱 기록에 누적 합계만 표시 |
| 우선 순위와 효율성 모드 | 프로그램이 시작될 때마다 자동 적용되는 규칙으로 저장 | 실행 중인 프로세스에만 일회성으로 적용 |
| 서비스의 시작 유형 변경 | ‘서비스’ 페이지에서 자동, 수동, 사용 안 함으로 바로 변경 | 지원하지 않음(서비스 관리 콘솔 필요) |
| CPU 온도와 소비 전력 | 선택 사항인 커널 센서로 패키지 온도, 전력, 코어별 측정값 표시 | 표시 안 함 |
| 성능 코어와 효율 코어 | 코어별 보기를 P 코어와 E 코어로 필터링하고 각 클럭 표시 | 코어 유형 구분 없이 논리 프로세서만 표시 |
| GPU 소비 전력 및 클럭 | ‘성능’ 페이지에 GPU 소비 전력, 코어 및 메모리 클럭, 각 엔진 사용률 표시 | 사용률, 메모리, 온도만 표시 |
| 배터리 상태 | ‘성능’ 페이지에 배터리 상태, 충방전 횟수, 설계 용량, 충전·방전 전력 표시 | 표시 안 함 |

## AI 액세스

이 컴퓨터의 AI 클라이언트가 MCP를 통해 프로세스, 성능, 기록, 서비스, 시작 프로그램을 읽기 전용으로 조회할 수 있습니다. 기본값은 꺼짐이며 네트워크 포트를 열지 않습니다. 프로세스를 끝내거나 설정을 변경할 수 없습니다.

### 읽기 전용, 이 컴퓨터에서만

- **읽기 전용**
  프로세스, 성능, 기록, 서비스, 시작 프로그램을 조회할 수 있습니다. 프로세스를 끝내거나 서비스, 시작 프로그램, 설정을 변경할 수는 없습니다.
- **이 컴퓨터에서만**
  명명된 파이프로 통신하며, 같은 Windows 사용자의 샌드박스 밖에서 실행되는 프로그램에만 응답합니다. 네트워크 포트는 열지 않습니다.
- **기본값은 꺼짐**
  ‘설정 → AI 액세스’에서 켭니다. 액세스 상태 카드에 마지막으로 조회한 클라이언트와 시간이 표시됩니다.
- **제공하지 않는 데이터**
  명령줄, 계정 이름, 네트워크 연결과 주소, 일련 번호, 디스크 세부 정보, SMART 데이터. 경로의 사용자 폴더는 환경 변수로 표시합니다.

AI 클라이언트가 조회 결과를 사용하는 모델 서비스로 보낼 수 있으므로, 켜기 전에 해당 클라이언트의 개인정보 처리 방침을 확인하세요. [Guide](https://argustask.com/en/docs/guide/settings/ai-access/)

### AI 클라이언트에 Argus 추가하기

설정에서 AI 액세스를 켠 다음, 명령을 실행하거나 파일을 편집할 수 있는 AI 클라이언트에 지시문을 보내거나 구성을 직접 추가합니다.

Argus를 로컬 MCP 서버(이름 argus, 전송 방식 stdio, 명령 \`C:\\Program Files\\Argus\\argus.exe\`, 인수 \`--mcp\`)로 이 AI 클라이언트의 MCP 구성에 추가하고, 변경 사항이 적용되도록 다시 불러오는 방법을 설명해 주세요.

프로그램 경로는 설정 페이지 카드에 표시된 경로를 사용합니다. 포터블 버전은 프로그램이 있는 위치입니다.

## 꾸준한 개선

2026년 10월 16일 첫 출시 이후 14개의 버전을 배포했습니다. 모든 변경 사항은 업데이트 기록에 남깁니다.

1. [v0.9.2](https://argustask.com/argus/ko/changelog/#v0.9.2) 2026년 12월 21일
   최신
   v0.9.2에서는 프로세스 이름 옆 표시, 디지털 서명 확인, 프로세스 페이지의 ‘분포’ 보기, 작업 표시줄 모니터의 ‘두 줄 곡선’ 스타일을 추가하고 마우스 휠과 터치패드의 스크롤 감각을 개선했습니다. 또한 일부 메인보드에서 커널 센서를 켠 뒤 시스템이 멈추는 위험을 줄이고, 여러 작업 표시줄 레이아웃에서 작업 표시줄 모니터의 위치를 수정했습니다. 특권 서비스나 AI 액세스를 사용한다면 먼저 ‘업데이트 안내’를 확인하세요.
   - 프로세스 이름 옆 표시
   - 기록 및 프로세스 관찰의 표시
   - 디지털 서명 확인
   - 분포 보기
   - 스크롤 및 터치패드 제스처
   - 기록 페이지 키보드 조작
   새 기능 16 · 수정 19
2. [v0.9.1](https://argustask.com/argus/ko/changelog/#v0.9.1) 2026년 12월 17일
   새 작업 표시줄의 작업 표시줄 모니터: 최신 Windows 11은 알림 아이콘과 시계를 작업 표시줄 단추와 같은 영역에 배치합니다.
   - 새 작업 표시줄의 작업 표시줄 모니터
   - 작업 표시줄 모니터가 나타났다 사라지는 문제
   - 관리자 권한 실행과 포터블 버전
   - 인터페이스 설정 저장
   수정 4
3. [v0.9.0](https://argustask.com/argus/ko/changelog/#v0.9.0) 2026년 12월 17일
   v0.9.0에서는 성능 페이지에 메모리 및 GPU 세부 정보 보기가 추가되어 슬롯별 메모리 사양 비교, 실시간 메모리 타이밍과 온도, 그래픽 카드 센서, 전력 그래프, 클럭 제한 시간, PCIe 링크를 확인할 수 있습니다. 디스크 세부 정보는 USB 연결 모드와 일부 USB 인클로저에 장착된 NVMe 드라이브의 상태 정보를 읽을 수 있습니다. 프로세스 페이지에는 프로세스 검사 창, 하이브리드 아키텍처 프로세서의 CPU 코어(CPU 세트) 설정, 관심 프로세스, 브라우저 하위 프로세스 작업 설명이 추가되었으며, 앱별 보기에서 작업 표시줄 창을 함께 나열합니다. 설정과 구성 요소 페이지의 검색, 구성 파일 가져오기 및 내보내기, 트레이 아이콘 숨기기, 작업 표시줄 모니터 간격 설정과 끌어서 위치 조정, 모니터 글자 굵기와 사용자 지정 색상도 지원하며, 모니터 측정값과 임계값을 확장하고 튀르키예어, 브라질 포르투갈어, 히브리어, 우크라이나어, 아랍어 인터페이스를 추가했습니다(히브리어와 아랍어는 오른쪽에서 왼쪽으로 배열되는 미러링 레이아웃 적용). 기록과 프로세스 관찰 파일은 새로운 열 기반 압축 형식을 사용하여 디스크와 메모리 사용량을 크게 줄이고 조회 속도를 높였습니다. 특권 서비스를 사용하거나 이전 버전과 기록 폴더를 함께 사용해야 하는 경우 먼저 ‘업데이트 안내’를 확인하세요. 각 기능의 자세한 사용법은 문서 사이트(영어)에서 확인할 수 있습니다.
   - 메모리 세부 정보
   - GPU 세부 정보
   - USB 및 외장 디스크 세부 정보
   - Intel 및 메인보드 센서
   - 성능 페이지 장치 이름
   - 프로세스 검사
   새 기능 23 · 성능 6 · 수정 22

[전체 업데이트 기록 보기](https://argustask.com/argus/ko/changelog/) [GitHub Releases](https://github.com/Ray-lea/Argus/releases)

## 오픈 소스

Argus는 AGPL-3.0 라이선스에 따라 GitHub에서 공개적으로 개발됩니다. 코드, 이슈, 릴리스가 모두 공개되어 있으며 피드백과 기여를 언제나 환영합니다.

[Ray-lea / Argus](https://github.com/Ray-lea/Argus) 빠르고 현대적이며 다양한 정보를 한눈에 보여 주는 Windows 작업 관리자

- 34,831 스타
- 1,136 포크
- AGPL-3.0

- Rust
- GPUI
- Direct3D 11
- NT API
- Windows 11

[GitHub에서 스타 누르기](https://github.com/Ray-lea/Argus) [포크](https://github.com/Ray-lea/Argus/fork)

### 공개 개발 현황

12월 22일 개발 시작 이후 총 20개의 커밋.

12월 22일 12월 23일

### 소스에서 빌드

Visual Studio C++ Build Tools, stable MSVC Rust, Node.js, pnpm이 필요합니다.

```
git clone https://github.com/Ray-lea/Argus.git
cd Argus
rustup override set stable-x86_64-pc-windows-msvc
pnpm install
start.bat build
# target\release\argus.exe 생성
```

[Development guide](https://argustask.com/en/docs/development/)

### 피드백 및 지원

- [**공식 Discord 서버** 질문과 의견 공유 및 사용자와의 소통](https://discord.gg/DUJzvrTNDq)
- [**Telegram 채널** 새 버전 출시 및 프로젝트 소식 받기](https://t.me/argustask)
- [**GitHub Issues** 버그 제보 또는 기능 제안](https://github.com/Ray-lea/Argus/issues/new/choose)
- [**보안 제보** 취약점을 비공개로 제보](https://argustask.com/argus/ko/security/)

**Argus**프로젝트 후원 & 특별 감사 [bronyaicu](https://github.com/bronyaicu)

따뜻한 후원에 힘입어 Argus가 꾸준히 발전하고 있습니다.

## 자주 묻는 질문

**Windows 작업 관리자를 Argus로 대체할 수 있나요?**

네. ‘설정 → 권한’에서 대체를 켜면 Ctrl+Shift+Esc, 작업 표시줄 메뉴, taskmgr 실행 시 Argus가 열립니다. 선택 사항인 특권 서비스와 최초 한 번의 관리자 승인이 필요하며, 끄면 Windows 작업 관리자로 복원됩니다.

[자세히 보기](https://argustask.com/en/docs/architecture/task-manager/)

**작업 관리자를 대체하면 보안 소프트웨어에서 경고하는 이유는 무엇인가요?**

작업 관리자 대체는 IFEO의 Debugger 값을 통해 taskmgr.exe 실행을 Argus로 넘깁니다. 일부 악성코드도 같은 방식을 악용하기 때문에 Kaspersky, Malwarebytes 등에서 이 레지스트리 값을 탐지할 수 있습니다. 파일이나 폴더 예외 설정만으로는 이 탐지가 제외되지 않습니다. 보안 업체에 오탐을 신고하거나, ‘설정 → 권한’에서 Windows 작업 관리자를 복원하고 전역 바로 가기 키(기본값 Ctrl+Alt+Esc)로 Argus를 여세요.

[자세히 보기](https://argustask.com/en/docs/guide/settings/task-manager/#antivirus-interference)

**관리자 권한으로 실행해야 하나요?**

프로세스와 리소스 사용량을 확인하는 데는 표준 사용자 권한으로 충분합니다. 서비스 제어나 프로세스별 네트워크 트래픽 수집처럼 추가 권한이 필요한 작업과 수집은 선택 사항인 특권 서비스가 대신 처리합니다. 설치할 때 관리자 승인이 한 번 필요하며, 인터페이스는 계속 표준 사용자 권한으로 실행할 수 있습니다.

[자세히 보기](https://argustask.com/en/docs/guide/settings/permissions/)

**어떤 버전의 Windows를 지원하나요?**

Windows 10 22H2(빌드 19045) 이상 및 Windows 11(x64, ARM64)을 지원하며, DirectX 11을 지원하는 그래픽 장치와 드라이버가 필요합니다.

[자세히 보기](https://argustask.com/en/docs/guide/hardware-data/#system-compatibility)

**백그라운드에 계속 켜 두면 리소스를 얼마나 쓰나요?**

트레이 및 최소화 상태에서는 기본 5초 간격으로 샘플링하며 숨김 상태가 유지되면 UI 캐시를 자동 해제합니다. 바탕 화면이나 작업 표시줄 모니터가 활성화된 동안에는 전면 새로 고침 간격을 따릅니다.

[자세히 보기](https://argustask.com/en/docs/guide/resident-mode/)

**CPU 온도가 표시되지 않는 이유는 무엇인가요?**

Windows는 프로세서 온도를 기본으로 제공하지 않습니다. ‘설정 → 권한’에서 커널 센서를 켜면 특권 서비스와 서명된 PawnIO 드라이버를 통해 온도, 전력, 코어별 측정값을 읽습니다.

[자세히 보기](https://argustask.com/en/docs/guide/hardware-data/)

**AI 클라이언트는 어떤 데이터를 읽을 수 있나요?**

‘설정 → AI 액세스’를 켠 경우에만 프로세스, 성능, 기록, 서비스, 시작 프로그램의 읽기 전용 데이터를 조회할 수 있습니다. 명령줄, 계정 이름, 네트워크 연결, SMART 등의 민감한 항목은 제외되며 전체 목록은 가이드에서 확인할 수 있습니다.

[자세히 보기](https://argustask.com/en/docs/guide/settings/ai-access/)

**Argus가 데이터를 외부로 전송하나요?**

프로세스 목록, 기록, 설정은 모두 이 PC에만 저장됩니다. 사용 통계 수집(텔레메트리), 광고 추적, 자동 오류 보고 기능은 없습니다. 네트워크 연결은 업데이트 확인 및 다운로드, 선택 사항인 PawnIO 다운로드, 사용자가 직접 연 외부 링크에만 사용되며, 업데이트 확인은 설정에서 수동으로 바꿀 수 있습니다. AI 액세스를 켠 경우 AI 클라이언트가 읽은 데이터의 업로드 여부는 해당 클라이언트에 따라 다릅니다.

[자세히 보기](https://argustask.com/argus/ko/privacy/)

**설치 버전과 포터블 버전 중 무엇을 쓰면 좋나요?**

앱 내 업데이트와 시작 메뉴 바로 가기가 필요하면 설치 버전을, 수동 업데이트하는 단일 실행 파일이 필요하면 포터블 버전을 선택하세요. 두 버전은 설정과 기록을 공유합니다.

[자세히 보기](https://argustask.com/argus/ko/download/)

**다른 위치에 설치했는데 Program Files에 Argus 폴더가 있는 이유는 무엇인가요?**

특권 서비스, ‘관리자 권한으로 실행’, 커널 센서는 매번 확인 창을 띄우지 않고 SYSTEM 또는 관리자 권한으로 실행됩니다. 따라서 Argus 설치 위치와 관계없이 관리자만 수정할 수 있는 Program Files에 관련 파일을 보관하며, 해당 기능을 켰을 때만 생성됩니다.

[자세히 보기](https://argustask.com/en/docs/guide/settings/permissions/)

## Argus 다운로드

무료 오픈 소스 소프트웨어입니다. 설치 버전은 백그라운드에서 업데이트를 다운로드하고 설치 전에 서명을 검증합니다.

[설치 프로그램 다운로드](https://dl.argustask.com/v0.9.2/Argus_0.9.2_x64-setup.exe) [포터블 버전 및 체크섬](https://argustask.com/argus/ko/download/)

v0.9.2 · Windows 10 22H2(빌드 19045) 이상 및 Windows 11, x64 및 ARM64 아키텍처 지원 · [Documentation](https://argustask.com/en/docs/)
