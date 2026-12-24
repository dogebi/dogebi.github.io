---
title: "개인정보 처리방침 · Argus"
description: "Argus의 데이터 보관 방식과 업데이트 서비스 연결 안내."
url: "https://argustask.com/ko/privacy/"
---

# 개인정보 처리방침

Argus의 데이터 보관 방식과 업데이트 서비스 연결 안내.

Argus는 프로세스, 하드웨어, 네트워크 연결, 리소스 사용량 정보를 로컬 기기 안에서만 처리합니다. 설정, 기록(기본 30일 보관), 프로그램 파일의 디지털 서명 검증 결과, 진단 로그는 모두 기기에 남습니다. Argus에는 사용 통계 수집, 광고 추적기, 자동 오류 보고 기능이 없으며 프로세스 목록, 명령줄, 계정 이름, 파일 내용, 기록을 자동으로 업로드하지 않습니다.

### 네트워크 기능 및 제어 방법

| 기능 | 연결 시점, 수신 대상 및 전송 데이터 | 제어 방법 |
| --- | --- | --- |
| 업데이트 확인 및 다운로드 | 자동 확인은 기본적으로 켜져 있으며 실행 약 1분 후 처음 확인하고 이후 매일 확인합니다(실패 시 약 6시간 후 재시도). Argus는 GitHub Releases와 배포 도메인에서 매니페스트와 설치 프로그램을 요청하며, 설치 버전은 새 버전을 자동으로 다운로드합니다. 공식 미러를 지원하는 버전에서는 기본 경로가 GitHub, Cloudflare에서 호스팅하는 update.argustask.com 및 dl.argustask.com, 설정된 프록시와 내장 프록시(`gh-proxy.com`, `gh-proxy.org`, `ghfast.top`) 순서로 연결을 시도합니다. 요청을 받는 서비스는 IP 주소, 요청 시각, 리소스 URL, `Argus/<version>` User-Agent를 확인할 수 있으며 URL에는 업데이트 채널, 다운로드 버전 또는 릴리스 노트 언어가 포함됩니다. | ‘설정 → 업데이트 → 업데이트 자동 확인’을 끄면 이후 확인은 수동으로 전환됩니다(이미 진행 중인 다운로드는 완료될 수 있음). ‘다운로드 경로 → GitHub만 사용’을 선택하면 프록시 대체 연결을 끄거나 원하는 프록시를 고를 수 있습니다. 포터블 버전도 업데이트를 확인하며 다운로드할 때는 브라우저를 엽니다. |
| PawnIO 설치 또는 업그레이드 | 사용자가 커널 센서를 직접 켜고 드라이버 설치 또는 업그레이드를 승인하면 Argus는 PawnIO 공식 GitHub Releases 및 배포 도메인에서 필요한 설치 프로그램을 다운로드합니다. 요청을 받는 서비스는 IP 주소, 요청 시각, 파일 URL, Argus 버전을 확인할 수 있습니다. | 커널 센서는 선택 사항이므로 꺼 두면 이 다운로드는 발생하지 않습니다. 저장된 설정을 복원하더라도 드라이버를 자동으로 다운로드하거나 설치하지 않습니다. |
| 외부 링크 및 피드백 | 프로젝트, 릴리스, PawnIO, QQ 그룹, Discord 서버, Telegram 채널 링크를 클릭하면 브라우저나 연결된 앱이 열립니다. 이슈, 그룹 메시지, 로그, 스크린샷을 제출하면 제출한 내용과 관련 계정 정보가 수신 대상에 공유됩니다. 하드웨어 지원 보고서에서 GitHub 양식을 열면 주소에 프로세서 이름과 하드웨어 코드가 포함되며 보고서는 포함되지 않습니다. | 링크 열기, 첨부 파일 선택, 내용 제출은 모두 사용자가 직접 수행합니다. 로그에는 시스템 및 하드웨어 정보와 사용자 폴더 이름을 포함한 오류 관련 경로가 기록될 수 있으므로 제출하기 전에 민감한 내용을 확인하고 지울 수 있습니다. 하드웨어 지원 보고서에는 하드웨어 모델, BIOS 버전, 센서 원시 데이터가 포함되며 일련 번호, 계정 이름, 경로는 포함되지 않습니다. 아직 지원되지 않는 디스크의 경우 사용 시간, 총 쓰기 양 등의 SMART 특성도 포함됩니다. 복사하기 전에 전체 내용이 표시되고 사용자가 직접 붙여 넣습니다. 공개 이슈와 첨부 파일은 다른 사람도 볼 수 있습니다. |

AI 액세스는 기본적으로 꺼져 있습니다. 켜면 이 컴퓨터에서 같은 Windows 사용자가 실행한 AI 클라이언트가 프로세스, 성능, 기록, 서비스, 시작 프로그램 데이터를 읽을 수 있습니다. Argus는 명령줄, 계정 이름, 네트워크 연결과 주소를 제공하지 않습니다. AI 클라이언트는 읽은 데이터를 사용하는 모델 서비스로 보낼 수 있으며, 이때는 해당 클라이언트의 개인정보 처리방침이 적용됩니다. 자세한 내용은 [AI 액세스](https://github.com/Ray-lea/Argus/blob/main/docs/guide/settings/ai-access.md) (중국어 간체)를 참고하세요.

공식 웹 사이트, 문서, 다운로드는 Cloudflare를 통해 제공되며 IP 주소, 요청 시각, 리소스 경로, 브라우저 또는 클라이언트 식별자를 처리할 수 있습니다. 문서 검색은 브라우저 안에서 동작합니다. 프로젝트 주소로 보낸 메일은 Cloudflare가 관리자에게 전달합니다. 자세한 내용은 [Cloudflare 개인정보 처리방침](https://www.cloudflare.com/privacypolicy/) 문서를 참고하세요.

웹 사이트 페이지가 로드되면 브라우저가 프로젝트의 스타 수와 포크 수를 GitHub API에서 직접 읽습니다. GitHub는 IP 주소, 요청 시각, 브라우저 식별자를 알 수 있으며, 이 요청에는 쿠키와 참조 페이지 주소가 포함되지 않습니다.

타사 서비스는 각자의 개인정보 처리방침에 따라 요청 데이터를 처리합니다:

- GitHub 업데이트 다운로드, PawnIO 설치 프로그램 다운로드, 웹 사이트의 스타 및 포크 수, 이슈 제보: [GitHub 개인정보 보호정책](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement).
- `gh-proxy.com` 및 현재 해당 주소로 연결되는 `gh-proxy.org`: [GH-Proxy 개인정보 처리방침](https://gh-proxy.com/privacy). `ghfast.top` 서비스 정보는 [운영자 웹 사이트](https://ghfast.top/)에서 확인할 수 있으며, 사용자 지정 프록시 운영자는 자체 개인정보 처리방침을 게시합니다. 각 프록시 서비스는 해당 운영자가 관리하며, ‘GitHub만 사용’을 선택하면 프록시로 업데이트 요청을 보내지 않습니다.
- QQ 그룹 및 QQ 서비스: [Tencent 제품 정책](https://www.tencent.com/zh-cn/policies/)에서 안내하는 QQ 개인정보 보호 지침이 적용됩니다.
- [Discord 개인정보 처리방침](https://discord.com/privacy).
- Telegram 채널: [Telegram 개인정보 처리방침](https://telegram.org/privacy). 사용자가 직접 여는 다른 웹 사이트에는 각 사이트의 개인정보 처리방침이 적용됩니다.

자세한 설정 방법은 [업데이트 설정](https://github.com/Ray-lea/Argus/blob/main/docs/guide/settings/updates.md) 및 [커널 센서](https://github.com/Ray-lea/Argus/blob/main/docs/guide/settings/kernel-sensors.md) (중국어 간체)을 참고하세요. 개인정보 관련 문의는 [GitHub Issues](https://github.com/Ray-lea/Argus/issues), 보안 취약점이나 민감한 내용은 [비공개 보안 제보](https://github.com/Ray-lea/Argus/security/advisories/new)를 이용해 주세요.
