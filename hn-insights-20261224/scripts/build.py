#!/usr/bin/env python3
"""hn-insights-20261224 · 4-locale daily-notes page builder.

One dict holds every sentence (ko/en/zh/ja); one function emits the four
index.html files plus inline SVG boards.
Run: python3 scripts/build.py
"""
import html
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OWNER = "dogebi"
SLUG = "hn-insights-20261224"
DATE = "2026.12.24"
LANGS = ["ko", "en", "zh", "ja"]
LANG_LABEL = {"ko": "KO", "en": "EN", "zh": "中文", "ja": "日本語"}


def e(s):
    return html.escape(str(s), quote=False)


STARS = "★"

T = {}

# ---------------------------------------------------------------- Korean ----
T["ko"] = {
    "topbar": f"아침 브리핑 노트 / {DATE}",
    "kicker": "Hacker News 인사이트 · 매일 노트",
    "h1a": "구현이 기획을 앞지른다",
    "h1b": "오늘 HN에서 읽은 여섯 가지와",
    "h1em": "AI 에이전트 운영이라는 기회",
    "lede": "2026년 12월 24일 Hacker News의 주요 게시물과 토론을 Rust·Herdr·AI 에이전트·개발 자동화·수익화 다섯 관점에서 정리했다. 결론은 하나다. AI가 개발을 많이 할수록, 그 AI가 제대로 일하는지 확인하고 관리하는 기술의 값이 커진다.",
    "meta_pub": "정리일",
    "meta_scope": "범위",
    "meta_scopev": "주요 게시물 6건 · 토론 · 개인 메모",
    "meta_view": "관점",
    "meta_viewv": "Rust · Herdr · AI 에이전트 · 자동화 · 수익화",
    "toc_title": "목차",
    "toc": [
        ("s1", "한눈에"),
        ("s2", "오늘의 트렌드"),
        ("s3", "소프트웨어 특이점"),
        ("s4", "Rust로 CUDA에 도전"),
        ("s5", "에이전트 샌드박스"),
        ("s6", "Neon vs Opus"),
        ("s7", "사용자 감성 분석"),
        ("s8", "사업 기회"),
        ("s9", "추천 프로젝트"),
        ("s10", "최종 인사이트"),
        ("s11", "출처와 한계"),
    ],
    "s1_t": "한눈에",
    "s1_p": "오늘 가장 실질적인 신호는 ‘모델이 얼마나 똑똑한가’보다 ‘모델이 실제 업무에서 어떻게 일하고, 그 일을 누가 감시하는가’로 옮겨갔다는 점이다. 네 숫자가 그 이동을 보여준다.",
    "kpis": [
        ("6", "다룬 주요 이슈 (특이점 · Rust GPU · 샌드박스 · 모델 평가 · 감성 · 품질 논쟁)"),
        ("3.3×", "BLAKE3 처리량 GPU/CPU 비율 (31.3 → 103.3 GB/s, 업체 측정)"),
        ("22,066", "AI 기업·모델 평가로 분류된 HN 댓글 수"),
        ("20 / 32", "출시 당시보다 최근 평가가 하락한 모델 수"),
    ],
    "s1_small": "각 항목은 원 게시물·토론·사이트의 수치를 인용한 정리이며, 별도 재현 실험이나 구매 수요 검증은 하지 않았다.",
    "s2_t": "오늘의 핵심 트렌드",
    "s2_p": "여섯 이슈를 ‘핵심 인사이트’와 ‘나와의 관련성’ 두 축으로 정리했다. 별점은 필자의 주관적 평가다.",
    "trend_th": ["주요 이슈", "핵심 인사이트", "관련성"],
    "trends": [
        ("소프트웨어 특이점", "구현 속도가 기획 속도를 앞지르기 시작함", "★★★★★"),
        ("Rust의 GPU 활용", "고성능 컴퓨팅으로 Rust 활용 영역 확대", "★★★★★"),
        ("AI 에이전트 샌드박스", "독립적인 실행 환경의 중요성 증가", "★★★★★"),
        ("Neon vs Opus", "실제 업무 성과 중심의 모델 평가", "★★★★★"),
        ("AI 모델 사용자 감성 분석", "사용자 경험과 모델 성능의 괴리", "★★★★☆"),
        ("AI 모델 성능 저하 논쟁", "지속적인 품질 측정의 필요성", "★★★★☆"),
    ],
    "s3_t": "소프트웨어 특이점이 다가오고 있다",
    "s3_src": "We are entering the software singularity — 원문 · HN 토론",
    "s3_p1": "저자는 소프트웨어를 구현하는 속도가 무엇을 만들지 결정하는 속도를 앞지르는 시점을 ‘소프트웨어 특이점’으로 정의한다. 개발 추상화 단계가 그 이동을 보여준다.",
    "s3_p2": "그래서 가치가 커지는 능력도 바뀐다. “만드는 법”보다 “무엇을 왜 만들지 정하고, 여러 에이전트에 나눠 맡기고, 결과를 검증하는 일”이 중요해진다. Herdr로 여러 AI 에이전트를 운영해 본 경험을 계속 발전시킬 이유가 여기 있다.",
    "s3_h": "커질 능력 다섯 가지",
    "s3_list": [
        "어떤 문제를 해결할지 결정하는 능력",
        "AI에 업무를 정확하게 분배하는 능력",
        "여러 에이전트를 동시에 운영하는 능력",
        "결과물의 품질을 검증하는 능력",
        "고객의 문제를 제품으로 전환하는 능력",
    ],
    "s4_t": "일반적인 Rust 코드로 최적화된 CUDA에 도전하다",
    "s4_src": "Beating optimized CUDA with ordinary Rust — 원문 · HN 토론",
    "s4_p1": "VectorWare가 일반적인 Rust 코드를 GPU에서 실행하는 기술과 성능 측정 결과를 공개했다. NVIDIA DGX Spark에서 진행한 BLAKE3 처리량 실험이다.",
    "s4_cap": "BLAKE3 처리량 (GB/s) — 영상이 아니라 게시물 표의 수치",
    "s4_p2": "GPU는 CPU 대비 약 3.3배를 기록했다. 단 이는 특정 환경과 작업에 대한 업체 측 측정이며, Rust가 모든 CUDA 프로그램보다 빠르다는 뜻은 아니다. Rust로 공부를 이어갈 때 확장할 수 있는 영역은 넓다.",
    "s4_th": ["Rust 기술", "응용 분야"],
    "s4_rows": [
        ("Tokio", "비동기 에이전트 운영"),
        ("Rayon", "병렬 데이터 처리"),
        ("Tauri", "데스크톱 애플리케이션"),
        ("Axum", "AI Gateway 및 API 서버"),
        ("Serde", "설정 및 로그 처리"),
        ("GPU 컴퓨팅", "고성능 데이터 처리"),
        ("시스템 프로그래밍", "에이전트 실행 환경 관리"),
    ],
    "s4_order": "현재 방향에서 추천하는 학습 순서: Tokio → Serde → 프로세스 관리 → Tauri → GPU 컴퓨팅.",
    "s5_t": "AI 에이전트 샌드박스가 인프라로 부상한다",
    "s5_src": "Firecracker vs. gVisor for AI Agent Sandboxes — 원문 · HN 토론",
    "s5_p1": "AI 에이전트가 직접 프로그램을 설치하고 코드를 실행하고 데이터베이스를 시작하면서 실행 환경의 격리가 중요한 문제로 떠올랐다.",
    "s5_th": ["항목", "Firecracker", "gVisor"],
    "s5_rows": [
        ("실행 구조", "MicroVM", "사용자 공간 커널"),
        ("Linux 커널", "독립 커널", "시스템 호출 중개"),
        ("적합한 환경", "복잡한 개발 환경", "검증된 도구 실행 환경"),
        ("KVM", "필요", "일반 구성에서 불필요"),
        ("활용 방향", "독립적인 AI 개발 환경", "경량 에이전트 실행"),
    ],
    "s5_note": "Firecracker를 쓰는 E2B의 기술 비교 글이라는 점도 함께 읽어야 한다. 비교가 완전히 중립적이지 않을 수 있다.",
    "s5_p2": "지금의 개발 환경을 발전시키면 이런 구조를 그릴 수 있다. 직접 구현하면서 프로세스 관리·작업 격리·장애 복구·에이전트 관리에 대한 전문성이 쌓이고, 이는 기업용 AI 개발 환경 구축 서비스로 발전시킬 수 있는 분야다.",
    "s5_cap": "구상도 — Herdr 아래 Rust 에이전트 매니저, 에이전트별 워크트리·샌드박스, 모니터링·로그·복구",
    "s6_t": "AI 모델을 실제 업무 성과로 평가하기 시작했다",
    "s6_src": "Neon vs. Opus: We measured what benchmarks can’t tell you — 원문 · HN 토론",
    "s6_p1": "Devin 개발팀이 Gemini 4 Neon과 Opus 5.5를 실제 에이전트 작업 환경에서 비교했다. Devin 측이 발표한 Neon의 상대적 개선 결과는 다음과 같다.",
    "s6_th": ["평가 항목", "결과"],
    "s6_rows": [
        ("작업 완료율", "4.8% 증가"),
        ("PR 병합 세션", "4.4% 증가"),
        ("요청 범위 초과 불만", "22.1% 감소"),
        ("외부 요인에 의한 중단 세션", "10.3% 감소"),
        ("작업 미완성 관련 불만", "17.3% 감소"),
    ],
    "s6_p2": "더 흥미로운 건 모델의 작업 습관이다. Opus는 주변 코드와 규칙까지 폭넓게 확인하는 경향이 있었고, Neon은 요청 범위를 더 좁게 유지했다. 단, 이는 Devin 환경의 자체 실험이므로 다른 환경에 그대로 적용된다고 단정할 수 없다.",
    "s6_p3": "그래서 직접 평가 체계를 만들 수 있다. 최근 겪은 LiteLLM 오류, Hermes Gateway 중단, Herdr 작업 상태 확인 문제가 그대로 측정 항목이 된다.",
    "s6_m_th": ["평가 지표", "측정 내용"],
    "s6_m_rows": [
        ("Task Success Rate", "실제 작업 성공률"),
        ("Human Intervention", "사람이 개입한 횟수"),
        ("Retry Count", "재시도 횟수"),
        ("Recovery Time", "장애 복구 시간"),
        ("Cost per Success", "성공한 작업당 비용"),
        ("Scope Violation", "요청 범위 초과 횟수"),
    ],
    "s7_t": "AI에 대한 사용자 평가가 데이터 자산이 된다",
    "s7_src": "Show HN: Tracking HN sentiment on AI labs and their models — 분석 사이트 · HN 토론",
    "s7_p1": "한 개발자가 Hacker News 댓글을 수집·분류해 AI 기업과 모델에 대한 사용자 평가를 시각화했다.",
    "s7_list": [
        "모델 평가에 해당하는 댓글 22,066개 분석",
        "분석 대상 32개 모델 중 20개는 출시 당시보다 최근 평가가 하락",
        "AI 기업 평가와 개별 모델 평가 사이에 차이가 관찰됨",
    ],
    "s7_p2": "HN 이용자에 한정된 데이터이므로 전체 시장 만족도로 해석하면 안 된다. 그렇지만 이미 운영 중인 개인 Wiki에 수집 파이프라인을 붙이면 매일 기술 뉴스를 축적하며 사업 기회를 묻는 시스템이 된다.",
    "s7_cap": "구상 파이프라인 — HN·GitHub·Reddit·기술 블로그 → 수집 → 중복 제거·분류 → LLM 분석 → Personal Wiki → 사업 기회 발굴",
    "s7_q_h": "매일 던질 질문",
    "s7_q": [
        "어떤 기술이 성장하고 있는가?",
        "개발자들이 반복해서 겪는 불편은 무엇인가?",
        "현재 내 기술로 해결할 수 있는 문제인가?",
        "고객이 돈을 지불할 가능성이 있는가?",
    ],
    "s8_t": "오늘 발견한 사업 기회",
    "s8_p": "오늘의 HN과 기존 경험을 연결해 개인적 우선순위로 매긴 표다. 수익화 가능성은 현재 역량과 예상 고객 문제에 근거한 가설이며, 실제 구매 수요는 검증이 필요하다.",
    "s8_th": ["순위", "사업 아이디어", "기술 적합성", "수익화 가능성"],
    "s8_rows": [
        ("1", "AI Agent Monitoring & Recovery", "★★★★★", "높음"),
        ("2", "Rust 기반 개발 자동화 도구", "★★★★★", "높음"),
        ("3", "AI 모델 성능 및 비용 분석", "★★★★★", "높음"),
        ("4", "Multi-Agent 개발 환경 구축", "★★★★★", "높음"),
        ("5", "기술 트렌드 자동 분석 Wiki", "★★★★☆", "중간"),
        ("6", "GPU 기반 고성능 처리", "★★★☆☆", "장기적"),
    ],
    "s9_t": "가장 추천하는 프로젝트: Rust 기반 AI Agent Monitor",
    "s9_p": "현재 직접 겪고 있는 문제에서 출발하는 프로젝트다. 경험 하나하나가 기능 항목으로 바뀐다.",
    "s9_th": ["실제 경험", "개발할 기능"],
    "s9_rows": [
        ("Hermes Gateway deadline", "Gateway 상태 감시"),
        ("WSL 무응답", "시스템 응답 상태 확인"),
        ("LiteLLM num_retries 오류", "최초 오류 및 재시도 분석"),
        ("Git Pull 실패", "실패 작업 선별 및 재처리"),
        ("Wi-Fi 연결 중단", "네트워크 상태 감시"),
        ("프록시 노드 선택", "지연 시간 및 연결 품질 측정"),
        ("Herdr 작업 관리", "에이전트별 작업 상태 통합"),
    ],
    "s9_stack_h": "기술 스택",
    "s9_stack": ["Rust — 핵심 엔진", "Tokio — 비동기 처리", "SQLite — 실행 기록과 통계", "Tauri — 데스크톱 UI", "Herdr — 멀티 에이전트 작업 관리", "LiteLLM — 모델 연결 및 사용량 분석"],
    "s9_plan_h": "30일 실행 계획",
    "s9_plan": [
        ("1주차", "Rust로 프로세스와 Gateway 상태 확인"),
        ("2주차", "장애 로그 수집 및 원인 분류"),
        ("3주차", "Herdr 작업 상태 연동 가능성 검증 및 복구 안내"),
        ("4주차", "Tauri 대시보드 제작 및 실제 사용자 테스트"),
    ],
    "s10_t": "최종 인사이트",
    "s10_p": "오늘 HN에서 가장 주목할 부분은 이것이다. AI가 개발 업무를 더 많이 수행할수록, 그 AI가 제대로 일하고 있는지 확인하고 관리하는 기술의 가치도 커진다. 최근 겪은 문제들이 그대로 학습 과제이자 제품 아이디어가 될 수 있다.",
    "s10_cap": "경험에서 경제적 가치까지 — 문제 → 원인 분석 → 지식 축적 → Rust 자동화 → 개발 도구 → 제공 → 가치",
    "s10_p2": "그래서 방향은 이렇게 잡는다. Rust를 기술적 기반으로, Herdr를 작업 관리 환경으로, AI 에이전트 운영 안정성을 전문 분야로 삼는다. 오늘의 HN은 이 방향을 더 깊이 탐색할 만한 근거를 보여줬다.",
    "s11_t": "출처와 한계",
    "s11_p": "이 페이지는 오늘의 HN 게시물·토론과 개인 메모를 정리한 것이다. 게시물의 수치는 인용이며 재현하지 않았다.",
    "refs": [
        ("We are entering the software singularity", "HN 게시물 · 토론"),
        ("Beating optimized CUDA with ordinary Rust (VectorWare)", "게시물 (NVIDIA DGX Spark 측정)"),
        ("Firecracker vs. gVisor for AI Agent Sandboxes (E2B)", "게시물 (업체 기술 비교)"),
        ("Neon vs. Opus: We measured what benchmarks can’t tell you (Devin)", "게시물 (자체 실험)"),
        ("Show HN: Tracking HN sentiment on AI labs and their models", "분석 사이트 · 토론"),
    ],
    "s11_note": "별점·우선순위·수익화 가능성은 필자의 주관적 평가다. 모델 비교·GPU 처리량은 각 발표 주체의 측정이며, 독립 검증되지 않았다.",
    "footer_a": "브리핑 정리",
    "footer_b": "출처",
    "footer_c": "수치는 인용이며 재현·검증하지 않았습니다. 별점과 우선순위는 개인 평가입니다.",
}

# ------------------------------------------------------------------ English --
T["en"] = {
    "topbar": f"Morning briefing note / {DATE}",
    "kicker": "Hacker News insights · daily note",
    "h1a": "Building outruns planning",
    "h1b": "Six things from today's HN and",
    "h1em": "the agent-operations opening",
    "lede": "A 24 December 2026 pass over the top Hacker News posts and threads, read through five lenses: Rust, Herdr, AI agents, developer automation and monetisation. The conclusion is one line: the more work AI does, the more the tooling that checks and manages it is worth.",
    "meta_pub": "Compiled",
    "meta_scope": "Scope",
    "meta_scopev": "6 posts · threads · personal notes",
    "meta_view": "Lenses",
    "meta_viewv": "Rust · Herdr · AI agents · automation · monetisation",
    "toc_title": "Contents",
    "toc": [
        ("s1", "At a glance"),
        ("s2", "Today's trends"),
        ("s3", "Software singularity"),
        ("s4", "Rust vs CUDA"),
        ("s5", "Agent sandboxes"),
        ("s6", "Neon vs Opus"),
        ("s7", "Sentiment data"),
        ("s8", "Business ideas"),
        ("s9", "Recommended project"),
        ("s10", "Closing note"),
        ("s11", "Sources and limits"),
    ],
    "s1_t": "At a glance",
    "s1_p": "Today's most practical signal is a shift of attention: away from how smart the model is, toward how it actually behaves at work and who watches it. Four numbers show the move.",
    "kpis": [
        ("6", "Issues covered (singularity · Rust GPU · sandbox · model eval · sentiment · quality debate)"),
        ("3.3×", "BLAKE3 throughput GPU/CPU ratio (31.3 → 103.3 GB/s, vendor measurement)"),
        ("22,066", "HN comments classified as AI lab/model evaluations"),
        ("20 / 32", "Models whose recent sentiment dropped below launch"),
    ],
    "s1_small": "Each item quotes numbers from the original post, thread or site. No independent replication or demand validation was done.",
    "s2_t": "Today's key trends",
    "s2_p": "Six issues, each with a core insight and a relevance score. The stars are the author's own judgement.",
    "trend_th": ["Issue", "Core insight", "Relevance"],
    "trends": [
        ("Software singularity", "Implementation speed now outruns the pace of deciding what to build", "★★★★★"),
        ("Rust on the GPU", "High-performance computing widens what Rust is used for", "★★★★★"),
        ("AI agent sandboxes", "Independent execution environments are becoming critical", "★★★★★"),
        ("Neon vs Opus", "Model evaluation moves to real work outcomes", "★★★★★"),
        ("AI model sentiment analysis", "Gap between user experience and benchmark performance", "★★★★☆"),
        ("AI model quality-degradation debate", "Ongoing quality measurement is necessary", "★★★★☆"),
    ],
    "s3_t": "The software singularity is approaching",
    "s3_src": "We are entering the software singularity — post · HN thread",
    "s3_p1": "The author defines the software singularity as the moment when the speed of implementing software exceeds the speed of deciding what to make. The abstraction ladder shows the shift.",
    "s3_p2": "So the skills that gain value change too. Deciding what to build and why, handing work to several agents, and verifying the output matter more than knowing how to build by hand. That is the reason to keep developing the experience of running several AI agents through Herdr.",
    "s3_h": "Five skills that grow",
    "s3_list": [
        "Deciding which problem to solve",
        "Distributing work to AI accurately",
        "Operating several agents at once",
        "Verifying the quality of the output",
        "Turning a customer's problem into a product",
    ],
    "s4_t": "Beating optimized CUDA with ordinary Rust",
    "s4_src": "Beating optimized CUDA with ordinary Rust — post · HN thread",
    "s4_p1": "VectorWare published a technique for running ordinary Rust code on the GPU, with measurements: a BLAKE3 throughput experiment on an NVIDIA DGX Spark.",
    "s4_cap": "BLAKE3 throughput (GB/s) — figures from the post's table",
    "s4_p2": "The GPU reached about 3.3× the CPU. That is a vendor measurement on one environment and workload; it does not mean Rust beats every CUDA program. The surface area Rust still opens up is broad.",
    "s4_th": ["Rust tool", "Where it applies"],
    "s4_rows": [
        ("Tokio", "Running async agents"),
        ("Rayon", "Parallel data processing"),
        ("Tauri", "Desktop applications"),
        ("Axum", "AI gateway and API servers"),
        ("Serde", "Config and log handling"),
        ("GPU compute", "High-performance data work"),
        ("Systems programming", "Managing agent execution environments"),
    ],
    "s4_order": "Suggested learning order from here: Tokio → Serde → process management → Tauri → GPU compute.",
    "s5_t": "AI agent sandboxes rise as infrastructure",
    "s5_src": "Firecracker vs. gVisor for AI Agent Sandboxes — post · HN thread",
    "s5_p1": "Once agents install software, run code and start databases themselves, isolation of the execution environment becomes a real problem.",
    "s5_th": ["Item", "Firecracker", "gVisor"],
    "s5_rows": [
        ("Structure", "MicroVM", "User-space kernel"),
        ("Linux kernel", "Own kernel", "Syscall interposition"),
        ("Fits", "Complex dev environments", "Verified tool execution"),
        ("KVM", "Required", "Not required in the usual setup"),
        ("Direction", "Isolated AI dev environment", "Lightweight agent runs"),
    ],
    "s5_note": "Read it knowing the comparison comes from E2B, which uses Firecracker; it may not be neutral.",
    "s5_p2": "Evolving the current setup suggests this shape. Building it builds expertise in process management, work isolation, recovery and agent management — a field that can grow into enterprise AI development-environment services.",
    "s5_cap": "Sketch — Herdr over a Rust agent manager, per-agent worktree and sandbox, monitoring, logs, recovery",
    "s6_t": "Model evaluation moves to real work outcomes",
    "s6_src": "Neon vs. Opus: We measured what benchmarks can't tell you — post · HN thread",
    "s6_p1": "The Devin team compared Gemini 4 Neon with Opus 5.5 in a real agent work environment. The relative improvements they report for Neon:",
    "s6_th": ["Measure", "Result"],
    "s6_rows": [
        ("Task completion", "+4.8%"),
        ("Sessions with a merged PR", "+4.4%"),
        ("Scope-exceeded complaints", "−22.1%"),
        ("Sessions interrupted by external factors", "−10.3%"),
        ("Incomplete-work complaints", "−17.3%"),
    ],
    "s6_p2": "More interesting is working habit: Opus tended to read wider context and the surrounding rules, while Neon kept closer to the requested scope. It is Devin's own experiment, so it does not transfer automatically to other environments.",
    "s6_p3": "Which means you can build your own evaluation harness. The recent LiteLLM error, the Hermes gateway stall and Herdr task-state checks become the metrics themselves.",
    "s6_m_th": ["Metric", "What it measures"],
    "s6_m_rows": [
        ("Task Success Rate", "Work that actually succeeded"),
        ("Human Intervention", "Number of times a human stepped in"),
        ("Retry Count", "Number of retries"),
        ("Recovery Time", "Time to recover from a failure"),
        ("Cost per Success", "Spend per successful task"),
        ("Scope Violation", "Times the request scope was exceeded"),
    ],
    "s7_t": "User sentiment about AI becomes a data asset",
    "s7_src": "Show HN: Tracking HN sentiment on AI labs and their models — site · HN thread",
    "s7_p1": "A developer collected and classified Hacker News comments to visualise how users rate AI labs and their models.",
    "s7_list": [
        "22,066 comments classified as model evaluations",
        "20 of 32 tracked models now rate below their launch",
        "Lab-level and model-level sentiment differ",
    ],
    "s7_p2": "It is HN-only data and should not be read as overall market satisfaction. Still, bolting a collector onto the personal wiki already in use gives a system that accumulates tech news daily and asks the business question.",
    "s7_cap": "Sketch pipeline — HN/GitHub/Reddit/blogs → collector → dedupe + classify → LLM analysis → personal wiki → opportunity",
    "s7_q_h": "The daily questions",
    "s7_q": [
        "Which technology is growing?",
        "What friction do developers hit repeatedly?",
        "Is it a problem my current stack can solve?",
        "Would a customer pay for it?",
    ],
    "s8_t": "Business ideas found today",
    "s8_p": "Today's HN crossed with existing experience, ranked by personal priority. Monetisation potential is a hypothesis from current skills and assumed customer pain; real demand still has to be tested.",
    "s8_th": ["Rank", "Idea", "Tech fit", "Monetisation"],
    "s8_rows": [
        ("1", "AI Agent Monitoring & Recovery", "★★★★★", "High"),
        ("2", "Rust developer automation tools", "★★★★★", "High"),
        ("3", "AI model performance and cost analysis", "★★★★★", "High"),
        ("4", "Multi-agent development environment", "★★★★★", "High"),
        ("5", "Automated tech-trend analysis wiki", "★★★★☆", "Medium"),
        ("6", "GPU high-performance processing", "★★★☆☆", "Long-term"),
    ],
    "s9_t": "Recommended project: a Rust AI Agent Monitor",
    "s9_p": "It starts from problems being hit right now. Each experience becomes a feature item.",
    "s9_th": ["What happened", "What to build"],
    "s9_rows": [
        ("Hermes Gateway deadline", "Gateway health monitoring"),
        ("WSL unresponsive", "System responsiveness check"),
        ("LiteLLM num_retries error", "First-error and retry analysis"),
        ("Git pull failure", "Select and retry failed jobs"),
        ("Wi-Fi drop", "Network state monitoring"),
        ("Proxy node selection", "Latency and connection quality probe"),
        ("Herdr task management", "Unified per-agent task status"),
    ],
    "s9_stack_h": "Stack",
    "s9_stack": ["Rust — core engine", "Tokio — async runtime", "SQLite — run history and stats", "Tauri — desktop UI", "Herdr — multi-agent task control", "LiteLLM — model routing and usage analytics"],
    "s9_plan_h": "30-day plan",
    "s9_plan": [
        ("Week 1", "Check process and Gateway state from Rust"),
        ("Week 2", "Collect failure logs and classify causes"),
        ("Week 3", "Verify Herdr task-state integration and recovery hints"),
        ("Week 4", "Build the Tauri dashboard and test with real users"),
    ],
    "s10_t": "Closing note",
    "s10_p": "The part of today's HN worth keeping: the more development work AI performs, the more valuable the tooling that checks and manages it becomes. The problems hit recently can serve directly as study material and as product ideas.",
    "s10_cap": "From experience to economic value — problem → cause analysis → knowledge → Rust automation → dev tool → offer → value",
    "s10_p2": "So the direction is: Rust as the technical base, Herdr as the task environment, and AI agent operational stability as the speciality. Today's HN gave several reasons to explore that direction deeper.",
    "s11_t": "Sources and limits",
    "s11_p": "This page organises today's HN posts and threads plus personal notes. Figures are quoted, not reproduced.",
    "refs": [
        ("We are entering the software singularity", "HN post · thread"),
        ("Beating optimized CUDA with ordinary Rust (VectorWare)", "post (NVIDIA DGX Spark measurements)"),
        ("Firecracker vs. gVisor for AI Agent Sandboxes (E2B)", "post (vendor comparison)"),
        ("Neon vs. Opus: We measured what benchmarks can't tell you (Devin)", "post (own experiment)"),
        ("Show HN: Tracking HN sentiment on AI labs and their models", "site · thread"),
    ],
    "s11_note": "Stars, rankings and monetisation notes are the author's subjective assessment. Model comparisons and GPU throughput are the publishers' own measurements, not independently verified.",
    "footer_a": "Briefing",
    "footer_b": "Sources",
    "footer_c": "Figures are quoted, not reproduced or verified. Stars and rankings are personal assessment.",
}

# ------------------------------------------------------------------ Chinese --
T["zh"] = {
    "topbar": f"晨间简报笔记 / {DATE}",
    "kicker": "Hacker News 洞察 · 每日笔记",
    "h1a": "实现跑在规划之前",
    "h1b": "今天 HN 上的六件事，以及",
    "h1em": "AI 智能体运维这个窗口",
    "lede": "2026 年 12 月 24 日 Hacker News 主要帖子与讨论，从 Rust、Herdr、AI 智能体、开发自动化、变现五个视角整理。结论一句话：AI 做的开发越多，检查和管理它的技术就越值钱。",
    "meta_pub": "整理日",
    "meta_scope": "范围",
    "meta_scopev": "6 篇帖子 · 讨论 · 个人笔记",
    "meta_view": "视角",
    "meta_viewv": "Rust · Herdr · AI 智能体 · 自动化 · 变现",
    "toc_title": "目录",
    "toc": [
        ("s1", "一眼看"),
        ("s2", "今日趋势"),
        ("s3", "软件奇点"),
        ("s4", "Rust 挑战 CUDA"),
        ("s5", "智能体沙箱"),
        ("s6", "Neon vs Opus"),
        ("s7", "情绪数据"),
        ("s8", "商业机会"),
        ("s9", "推荐项目"),
        ("s10", "最终洞察"),
        ("s11", "来源与局限"),
    ],
    "s1_t": "一眼看",
    "s1_p": "今天最实在的信号是注意力在转移：不再只是“模型多聪明”，而是“模型在实际工作里怎么干、谁来盯”。四个数字说明这件事。",
    "kpis": [
        ("6", "覆盖议题（奇点 · Rust GPU · 沙箱 · 模型评估 · 情绪分析 · 质量争论）"),
        ("3.3×", "BLAKE3 吞吐 GPU/CPU 之比（31.3 → 103.3 GB/s，厂商测量）"),
        ("22,066", "被归类为 AI 企业/模型评价的 HN 评论数"),
        ("20 / 32", "近期评价低于发布时的模型数量"),
    ],
    "s1_small": "各项数字引自原帖、讨论或站点，未做独立复现或需求验证。",
    "s2_t": "今日核心趋势",
    "s2_p": "六个议题，各给一条核心洞察和一个相关度评分。星级为主观判断。",
    "trend_th": ["议题", "核心洞察", "相关度"],
    "trends": [
        ("软件奇点", "实现速度开始跑在决定做什么的速度之前", "★★★★★"),
        ("Rust 的 GPU 应用", "高性能计算扩大了 Rust 的使用范围", "★★★★★"),
        ("AI 智能体沙箱", "独立执行环境的重要性上升", "★★★★★"),
        ("Neon vs Opus", "以实际工作结果为中心的模型评估", "★★★★★"),
        ("AI 模型用户情绪分析", "用户体验与模型性能之间存在落差", "★★★★☆"),
        ("AI 模型性能下降争论", "需要持续的质量测量", "★★★★☆"),
    ],
    "s3_t": "软件奇点正在靠近",
    "s3_src": "We are entering the software singularity — 原帖 · HN 讨论",
    "s3_p1": "作者把“实现软件的速度超过决定要做什么的速度”这一时点称为软件奇点。抽象层级的阶梯展示了这种移动。",
    "s3_p2": "因此增值的能力也变了：决定做什么、把工作准确分给几个智能体、验证结果，比“会写”更重要。这正是继续发展 Herdr 多智能体运维经验的原因。",
    "s3_h": "会升值的五项能力",
    "s3_list": [
        "决定要解决哪个问题",
        "把工作准确分给 AI",
        "同时运维多个智能体",
        "验证产出的质量",
        "把客户的问题变成产品",
    ],
    "s4_t": "用普通 Rust 代码挑战优化过的 CUDA",
    "s4_src": "Beating optimized CUDA with ordinary Rust — 原帖 · HN 讨论",
    "s4_p1": "VectorWare 公布了在 GPU 上运行普通 Rust 代码的技术与实测结果：在 NVIDIA DGX Spark 上的 BLAKE3 吞吐实验。",
    "s4_cap": "BLAKE3 吞吐（GB/s）— 数据来自帖子表格",
    "s4_p2": "GPU 约为 CPU 的 3.3 倍。但这是厂商在特定环境与负载下的测量，并不意味着 Rust 比所有 CUDA 程序都快。Rust 可扩展的领域仍然很宽。",
    "s4_th": ["Rust 技术", "应用方向"],
    "s4_rows": [
        ("Tokio", "异步智能体运维"),
        ("Rayon", "并行数据处理"),
        ("Tauri", "桌面应用"),
        ("Axum", "AI Gateway 与 API 服务"),
        ("Serde", "配置与日志处理"),
        ("GPU 计算", "高性能数据处理"),
        ("系统编程", "智能体执行环境管理"),
    ],
    "s4_order": "建议的学习顺序：Tokio → Serde → 进程管理 → Tauri → GPU 计算。",
    "s5_t": "AI 智能体沙箱正在成为基础设施",
    "s5_src": "Firecracker vs. gVisor for AI Agent Sandboxes — 原帖 · HN 讨论",
    "s5_p1": "智能体自己装程序、跑代码、启数据库之后，执行环境的隔离就成了真问题。",
    "s5_th": ["项目", "Firecracker", "gVisor"],
    "s5_rows": [
        ("执行结构", "MicroVM", "用户态内核"),
        ("Linux 内核", "独立内核", "系统调用中介"),
        ("适用环境", "复杂开发环境", "已验证工具的执行"),
        ("KVM", "需要", "一般配置下不需要"),
        ("方向", "独立的 AI 开发环境", "轻量智能体执行"),
    ],
    "s5_note": "别忘了这是使用 Firecracker 的 E2B 写的对比，未必完全中立。",
    "s5_p2": "把现在的开发环境往前推一步，可以画出这样的结构。亲手实现会积累进程管理、任务隔离、故障恢复与智能体管理的经验，也是能发展成企业级 AI 开发环境服务的方向。",
    "s5_cap": "构想图 — Herdr 之下的 Rust 智能体管理器，按智能体分工作树与沙箱，监控、日志、恢复",
    "s6_t": "模型评估转向实际工作成果",
    "s6_src": "Neon vs. Opus: We measured what benchmarks can't tell you — 原帖 · HN 讨论",
    "s6_p1": "Devin 团队在真实智能体工作环境里比较了 Gemini 4 Neon 与 Opus 5.5，并公布了 Neon 的相对改善：",
    "s6_th": ["评估项", "结果"],
    "s6_rows": [
        ("任务完成率", "提升 4.8%"),
        ("有 PR 合并的会话", "提升 4.4%"),
        ("超出请求范围的抱怨", "下降 22.1%"),
        ("被外部因素中断的会话", "下降 10.3%"),
        ("工作未完成的抱怨", "下降 17.3%"),
    ],
    "s6_p2": "更有意思的是工作习惯：Opus 倾向查看更宽的上下文与周边规则，Neon 更守住请求范围。这是 Devin 自己的实验，不能直接推到其他环境。",
    "s6_p3": "所以要自己做评估体系。最近的 LiteLLM 错误、Hermes Gateway 中断、Herdr 任务状态确认问题，本身就是测量项。",
    "s6_m_th": ["指标", "测什么"],
    "s6_m_rows": [
        ("Task Success Rate", "实际任务成功率"),
        ("Human Intervention", "人工介入次数"),
        ("Retry Count", "重试次数"),
        ("Recovery Time", "故障恢复时间"),
        ("Cost per Success", "每次成功任务的成本"),
        ("Scope Violation", "超出请求范围的次数"),
    ],
    "s7_t": "用户对 AI 的评价成为数据资产",
    "s7_src": "Show HN: Tracking HN sentiment on AI labs and their models — 站点 · HN 讨论",
    "s7_p1": "一位开发者收集并分类 Hacker News 评论，把用户对 AI 公司与模型的评价可视化。",
    "s7_list": [
        "22,066 条评论被归类为模型评价",
        "32 个被跟踪模型中有 20 个近期评价低于发布时",
        "企业层面与单个模型层面的评价存在差异",
    ],
    "s7_p2": "这只是 HN 用户的数据，不能当作整体市场满意度。但把采集管道接到已经在用的个人 Wiki 上，就能每天积累技术新闻并追问商业机会。",
    "s7_cap": "构想管道 — HN/GitHub/Reddit/技术博客 → 采集 → 去重分类 → LLM 分析 → 个人 Wiki → 机会挖掘",
    "s7_q_h": "每天要问的问题",
    "s7_q": [
        "哪项技术在成长？",
        "开发者反复遇到的痛点是什么？",
        "这是我现在这套技术能解决的问题吗？",
        "客户会付钱吗？",
    ],
    "s8_t": "今天发现的商业机会",
    "s8_p": "把今天的 HN 与既有经验连接后给出的个人排序。变现潜力是依据现有能力与假设的客户问题所作的假设，真实需求仍需验证。",
    "s8_th": ["排名", "机会", "技术契合", "变现潜力"],
    "s8_rows": [
        ("1", "AI Agent Monitoring & Recovery", "★★★★★", "高"),
        ("2", "Rust 开发自动化工具", "★★★★★", "高"),
        ("3", "AI 模型性能与成本分析", "★★★★★", "高"),
        ("4", "Multi-Agent 开发环境", "★★★★★", "高"),
        ("5", "技术趋势自动分析 Wiki", "★★★★☆", "中"),
        ("6", "GPU 高性能处理", "★★★☆☆", "长期"),
    ],
    "s9_t": "最推荐的项目：Rust 版 AI Agent Monitor",
    "s9_p": "它从正在亲身遇到的问题出发。每一条经历都变成一条功能。",
    "s9_th": ["实际经历", "要做的功能"],
    "s9_rows": [
        ("Hermes Gateway deadline", "Gateway 状态监控"),
        ("WSL 无响应", "系统响应状态检查"),
        ("LiteLLM num_retries 错误", "首次错误与重试分析"),
        ("Git Pull 失败", "失败任务筛选与重试"),
        ("Wi-Fi 中断", "网络状态监控"),
        ("代理节点选择", "延迟与连接质量测量"),
        ("Herdr 任务管理", "按智能体汇总任务状态"),
    ],
    "s9_stack_h": "技术栈",
    "s9_stack": ["Rust — 核心引擎", "Tokio — 异步运行时", "SQLite — 执行记录与统计", "Tauri — 桌面 UI", "Herdr — 多智能体任务管理", "LiteLLM — 模型连接与用量分析"],
    "s9_plan_h": "30 天计划",
    "s9_plan": [
        ("第 1 周", "用 Rust 检查进程与 Gateway 状态"),
        ("第 2 周", "收集故障日志并分类原因"),
        ("第 3 周", "验证 Herdr 任务状态联动与恢复提示"),
        ("第 4 周", "做 Tauri 面板并请真实用户试用"),
    ],
    "s10_t": "最终洞察",
    "s10_p": "今天 HN 最值得注意的一点：AI 承担的开发工作越多，检查和管理它是否在正常工作的技术就越有价值。最近遇到的问题本身就可以是学习课题和产品想法。",
    "s10_cap": "从经验到经济价值 — 问题 → 原因分析 → 知识积累 → Rust 自动化 → 开发工具 → 提供 → 价值",
    "s10_p2": "所以方向这样定：以 Rust 为技术基础，以 Herdr 为任务环境，把 AI 智能体运维稳定性作为专长。今天的 HN 给了不少值得深挖这条方向的理由。",
    "s11_t": "来源与局限",
    "s11_p": "本页整理了今天的 HN 帖子、讨论与个人笔记。数字均为引用，未做复现。",
    "refs": [
        ("We are entering the software singularity", "HN 帖子 · 讨论"),
        ("Beating optimized CUDA with ordinary Rust (VectorWare)", "帖子（NVIDIA DGX Spark 测量）"),
        ("Firecracker vs. gVisor for AI Agent Sandboxes (E2B)", "帖子（厂商对比）"),
        ("Neon vs. Opus: We measured what benchmarks can't tell you (Devin)", "帖子（自测）"),
        ("Show HN: Tracking HN sentiment on AI labs and their models", "站点 · 讨论"),
    ],
    "s11_note": "星级、排序与变现判断为主观评估。模型对比与 GPU 吞吐为发布方自己的测量，未经独立验证。",
    "footer_a": "简报整理",
    "footer_b": "来源",
    "footer_c": "数字为引用，未复现或验证。星级与排序属个人评估。",
}

# ----------------------------------------------------------------- Japanese --
T["ja"] = {
    "topbar": f"朝のブリーフィングノート / {DATE}",
    "kicker": "Hacker News インサイト · 毎日ノート",
    "h1a": "実装が企画を追い越す",
    "h1b": "今日の HN で読んだ六つと",
    "h1em": "AI エージェント運用という機会",
    "lede": "2026 年 12 月 24 日の Hacker News の主要投稿と議論を、Rust・Herdr・AI エージェント・開発自動化・収益化の五つの視点で整理した。結論は一つ。AI が開発を多く担うほど、それが正しく動いているかを確認し管理する技術の価値が上がる。",
    "meta_pub": "整理日",
    "meta_scope": "範囲",
    "meta_scopev": "主要投稿 6 件 · 議論 · 個人メモ",
    "meta_view": "視点",
    "meta_viewv": "Rust · Herdr · AI エージェント · 自動化 · 収益化",
    "toc_title": "目次",
    "toc": [
        ("s1", "ひと目で"),
        ("s2", "今日のトレンド"),
        ("s3", "ソフトウェア特異点"),
        ("s4", "Rust で CUDA に挑む"),
        ("s5", "エージェント砂場"),
        ("s6", "Neon vs Opus"),
        ("s7", "感情データ"),
        ("s8", "事業機会"),
        ("s9", "推奨プロジェクト"),
        ("s10", "最終インサイト"),
        ("s11", "出所と限界"),
    ],
    "s1_t": "ひと目で",
    "s1_p": "今日いちばん実務的な信号は、関心の移動だ。モデルがどれだけ賢いかではなく、実際の仕事でどう振る舞い、誰が監視するかへ移っている。四つの数字がその移動を示す。",
    "kpis": [
        ("6", "扱った論点（特異点・Rust GPU・砂場・モデル評価・感情・品質論争）"),
        ("3.3×", "BLAKE3 スループットの GPU/CPU 比（31.3 → 103.3 GB/s、ベンダー測定）"),
        ("22,066", "AI 企業・モデル評価と分類された HN コメント数"),
        ("20 / 32", "公開時より最近の評価が下がったモデル数"),
    ],
    "s1_small": "数値は各投稿・議論・サイトからの引用で、独立した再現や需要検証は行っていない。",
    "s2_t": "今日の主要トレンド",
    "s2_p": "六つの論点に核心インサイトと関連度を付けた。星は筆者の主観評価。",
    "trend_th": ["論点", "核心インサイト", "関連度"],
    "trends": [
        ("ソフトウェア特異点", "実装速度が企画の速度を追い越し始めた", "★★★★★"),
        ("Rust の GPU 活用", "高性能計算で Rust の用途が広がる", "★★★★★"),
        ("AI エージェント砂場", "独立した実行環境の重要性が増す", "★★★★★"),
        ("Neon vs Opus", "実際の業務成果でのモデル評価", "★★★★★"),
        ("AI モデルのユーザー感情分析", "ユーザー体験とモデル性能の落差", "★★★★☆"),
        ("AI モデル性能低下の議論", "継続的な品質計測の必要性", "★★★★☆"),
    ],
    "s3_t": "ソフトウェア特異点が近づいている",
    "s3_src": "We are entering the software singularity — 投稿 · HN 議論",
    "s3_p1": "筆者は、ソフトウェアを実装する速度が、何を作るかを決める速度を上回る時点を「ソフトウェア特異点」と定義する。抽象化の階段がその移動を示す。",
    "s3_p2": "だから価値が上がる能力も変わる。「作る技術」より「何をなぜ作るかを決め、複数エージェントに分け、成果を検証する力」が重要になる。Herdr で複数エージェントを運用してきた経験を伸ばす理由はここだ。",
    "s3_h": "伸びる五つの能力",
    "s3_list": [
        "どの問題を解くかを決める力",
        "AI に仕事を正確に分配する力",
        "複数エージェントを同時に運用する力",
        "成果物の品質を検証する力",
        "顧客の問題を製品に変える力",
    ],
    "s4_t": "普通の Rust コードで最適化された CUDA に挑む",
    "s4_src": "Beating optimized CUDA with ordinary Rust — 投稿 · HN 議論",
    "s4_p1": "VectorWare が、普通の Rust コードを GPU で動かす技術と計測結果を公開した。NVIDIA DGX Spark での BLAKE3 スループット実験だ。",
    "s4_cap": "BLAKE3 スループット（GB/s）— 投稿の表の数値",
    "s4_p2": "GPU は CPU の約 3.3 倍だった。ただし特定の環境と作業でのベンダー測定であり、Rust がすべての CUDA プログラムより速いという意味ではない。Rust で伸ばせる領域はまだ広い。",
    "s4_th": ["Rust の技術", "応用先"],
    "s4_rows": [
        ("Tokio", "非同期エージェント運用"),
        ("Rayon", "並列データ処理"),
        ("Tauri", "デスクトップアプリ"),
        ("Axum", "AI Gateway と API サーバー"),
        ("Serde", "設定とログ処理"),
        ("GPU 計算", "高性能データ処理"),
        ("システムプログラミング", "エージェント実行環境の管理"),
    ],
    "s4_order": "推奨する学習順序：Tokio → Serde → プロセス管理 → Tauri → GPU 計算。",
    "s5_t": "AI エージェント砂場が基盤になる",
    "s5_src": "Firecracker vs. gVisor for AI Agent Sandboxes — 投稿 · HN 議論",
    "s5_p1": "エージェントが自らプログラムを入れ、コードを走らせ、データベースを起動するようになると、実行環境の隔離が現実の問題になる。",
    "s5_th": ["項目", "Firecracker", "gVisor"],
    "s5_rows": [
        ("構成", "MicroVM", "ユーザー空間カーネル"),
        ("Linux カーネル", "独立カーネル", "システムコール仲介"),
        ("向く環境", "複雑な開発環境", "検証済みツールの実行"),
        ("KVM", "必要", "通常構成では不要"),
        ("方向", "独立した AI 開発環境", "軽量エージェント実行"),
    ],
    "s5_note": "Firecracker を使う E2B による比較記事であることも踏まえて読むべきだ。",
    "s5_p2": "今の開発環境を伸ばすとこういう形が描ける。自ら作ることでプロセス管理・作業隔離・障害復旧・エージェント管理の専門性が積み上がり、企業向け AI 開発環境構築サービスへ育てられる領域だ。",
    "s5_cap": "構想図 — Herdr の下に Rust エージェントマネージャー、エージェント別ワークツリーと砂場、監視・ログ・復旧",
    "s6_t": "モデル評価が実際の業務成果へ移った",
    "s6_src": "Neon vs. Opus: We measured what benchmarks can't tell you — 投稿 · HN 議論",
    "s6_p1": "Devin チームが Gemini 4 Neon と Opus 5.5 を実際のエージェント作業環境で比較した。Devin 側が公表した Neon の相対改善は次のとおり。",
    "s6_th": ["評価項目", "結果"],
    "s6_rows": [
        ("タスク完了率", "4.8% 増"),
        ("PR がマージされたセッション", "4.4% 増"),
        ("依頼範囲超過の不満", "22.1% 減"),
        ("外部要因で中断したセッション", "10.3% 減"),
        ("作業未完了の不満", "17.3% 減"),
    ],
    "s6_p2": "もっと面白いのは作業の癖だ。Opus は周辺コードや規則まで広く確認する傾向があり、Neon は依頼範囲を狭く保った。Devin 環境での自社実験なので、他の環境にそのまま当てはまるとは限らない。",
    "s6_p3": "だから自分の評価基盤を作れる。最近の LiteLLM エラー、Hermes Gateway 停止、Herdr のタスク状態確認の問題が、そのまま計測項目になる。",
    "s6_m_th": ["指標", "測るもの"],
    "s6_m_rows": [
        ("Task Success Rate", "実際の作業成功率"),
        ("Human Intervention", "人が介入した回数"),
        ("Retry Count", "再試行回数"),
        ("Recovery Time", "障害復旧までの時間"),
        ("Cost per Success", "成功した作業あたりの費用"),
        ("Scope Violation", "依頼範囲を超えた回数"),
    ],
    "s7_t": "AI へのユーザー評価がデータ資産になる",
    "s7_src": "Show HN: Tracking HN sentiment on AI labs and their models — サイト · HN 議論",
    "s7_p1": "ある開発者が Hacker News のコメントを収集・分類し、AI 企業とモデルへの評価を可視化した。",
    "s7_list": [
        "モデル評価に該当するコメント 22,066 件を分析",
        "追跡 32 モデルのうち 20 は公開時より最近の評価が下落",
        "AI 企業レベルと個別モデルレベルの評価に差が観察された",
    ],
    "s7_p2": "HN 利用者に限られたデータなので、市場全体の満足度とは解釈できない。それでも、すでに運用している個人 Wiki に収集パイプラインを足せば、毎日技術ニュースを溜めて事業機会を問う仕組みになる。",
    "s7_cap": "構想パイプライン — HN・GitHub・Reddit・技術ブログ → 収集 → 重複除去・分類 → LLM 分析 → 個人 Wiki → 事業機会",
    "s7_q_h": "毎日問うこと",
    "s7_q": [
        "どの技術が成長しているか",
        "開発者が繰り返し困っていることは何か",
        "今の技術で解ける問題か",
        "顧客は金を払う可能性があるか",
    ],
    "s8_t": "今日見つけた事業機会",
    "s8_p": "今日の HN と既存の経験を結び、個人的な優先順位で並べた表。収益化の可能性は現在の力と想定される顧客課題に基づく仮説で、実際の需要は検証が要る。",
    "s8_th": ["順位", "事業アイデア", "技術適合", "収益化"],
    "s8_rows": [
        ("1", "AI Agent Monitoring & Recovery", "★★★★★", "高い"),
        ("2", "Rust ベースの開発自動化ツール", "★★★★★", "高い"),
        ("3", "AI モデルの性能と費用分析", "★★★★★", "高い"),
        ("4", "Multi-Agent 開発環境", "★★★★★", "高い"),
        ("5", "技術トレンド自動分析 Wiki", "★★★★☆", "中"),
        ("6", "GPU ベースの高性能処理", "★★★☆☆", "長期"),
    ],
    "s9_t": "いちばん勧めるプロジェクト：Rust 製 AI Agent Monitor",
    "s9_p": "いま実際に困っている問題から出発するプロジェクトだ。経験の一つひとつが機能になる。",
    "s9_th": ["実際の経験", "作る機能"],
    "s9_rows": [
        ("Hermes Gateway deadline", "Gateway の状態監視"),
        ("WSL 無応答", "システム応答状態の確認"),
        ("LiteLLM num_retries エラー", "初回エラーと再試行の分析"),
        ("Git Pull 失敗", "失敗ジョブの選別と再処理"),
        ("Wi-Fi 切断", "ネットワーク状態の監視"),
        ("プロキシノード選択", "遅延と接続品質の計測"),
        ("Herdr タスク管理", "エージェント別タスク状態の統合"),
    ],
    "s9_stack_h": "技術スタック",
    "s9_stack": ["Rust — コアエンジン", "Tokio — 非同期処理", "SQLite — 実行記録と統計", "Tauri — デスクトップ UI", "Herdr — マルチエージェント管理", "LiteLLM — モデル接続と利用量分析"],
    "s9_plan_h": "30 日計画",
    "s9_plan": [
        ("1 週目", "Rust でプロセスと Gateway 状態を確認"),
        ("2 週目", "障害ログを収集し原因を分類"),
        ("3 週目", "Herdr タスク状態連携の可否検証と復旧案内"),
        ("4 週目", "Tauri ダッシュボードを作り実ユーザーで試す"),
    ],
    "s10_t": "最終インサイト",
    "s10_p": "今日の HN で最も注目すべき点はこれだ。AI が開発業務を多く担うほど、それが正しく動いているかを確認し管理する技術の価値も大きくなる。最近困ったことはそのまま学習課題であり製品アイデアになる。",
    "s10_cap": "経験から経済的価値へ — 問題 → 原因分析 → 知識蓄積 → Rust 自動化 → 開発ツール → 提供 → 価値",
    "s10_p2": "だから方向はこう定める。Rust を技術の土台に、Herdr を作業管理環境に、AI エージェント運用の安定性を専門分野にする。今日の HN はこの方向を深掘りする根拠をいくつか見せてくれた。",
    "s11_t": "出所と限界",
    "s11_p": "本ページは今日の HN 投稿・議論と個人メモの整理である。数値は引用で、再現はしていない。",
    "refs": [
        ("We are entering the software singularity", "HN 投稿 · 議論"),
        ("Beating optimized CUDA with ordinary Rust (VectorWare)", "投稿（NVIDIA DGX Spark 測定）"),
        ("Firecracker vs. gVisor for AI Agent Sandboxes (E2B)", "投稿（ベンダー比較）"),
        ("Neon vs. Opus: We measured what benchmarks can't tell you (Devin)", "投稿（自社実験）"),
        ("Show HN: Tracking HN sentiment on AI labs and their models", "サイト · 議論"),
    ],
    "s11_note": "星・順位・収益化の記述は主観評価。モデル比較と GPU スループットは発表主体の測定であり、独立検証はしていない。",
    "footer_a": "ブリーフィング",
    "footer_b": "出所",
    "footer_c": "数値は引用で、再現・検証していません。星と順位は個人評価です。",
}

# ------------------------------------------------------------ SVG boards ---

def _svg(vb_w, vb_h, title, body):
    return (f'<svg viewBox="0 0 {vb_w} {vb_h}" role="img" aria-label="{e(title)}" '
            f'xmlns="http://www.w3.org/2000/svg" font-family="system-ui, sans-serif">' + body + '</svg>')


def svg_ladder(lang):
    steps = {
        "ko": ["Machine Code", "Assembly", "C / C++", "Python / JS", "Prompt", "AI Agent", "Multi-Agent"],
        "en": ["Machine Code", "Assembly", "C / C++", "Python / JS", "Prompt", "AI Agent", "Multi-Agent"],
        "zh": ["Machine Code", "Assembly", "C / C++", "Python / JS", "Prompt", "AI Agent", "Multi-Agent"],
        "ja": ["Machine Code", "Assembly", "C / C++", "Python / JS", "Prompt", "AI Agent", "Multi-Agent"],
    }[lang]
    titles = {"ko": "개발 추상화 단계 — 위로 갈수록 사람의 일이 결정으로 옮겨간다",
              "en": "Abstraction ladder — human work moves up to deciding",
              "zh": "开发抽象层级 — 人的工作向决策上移",
              "ja": "抽象化の階段 — 人の仕事が意思決定へ移る"}[lang]
    W, H = 760, 330
    n = len(steps)
    p = [f'<text x="24" y="28" font-size="15" fill="var(--ink-3)">{e(titles)}</text>']
    for i, s in enumerate(steps):
        x = 24 + i * 104
        h = 40 + i * 34
        y = 300 - h
        col = "var(--accent-2)" if i >= 5 else ("var(--accent)" if i == 4 else "var(--track)")
        p.append(f'<rect x="{x}" y="{y}" width="92" height="{h}" rx="5" fill="{col}"/>')
        fcol = "var(--paper)" if i >= 4 else "var(--ink)"
        p.append(f'<text x="{x+46}" y="{y+22}" font-size="11" text-anchor="middle" fill="{fcol}">{e(s)}</text>')
    p.append('<path d="M40 52 L700 52" stroke="var(--rule)" stroke-dasharray="4 5"/>')
    p.append('<path d="M700 52 l-8 -4 v8 z" fill="var(--rule)"/>')
    return _svg(W, H, titles, "".join(p))


def svg_blake(lang):
    L = {
        "ko": ("BLAKE3 처리량 (GB/s, NVIDIA DGX Spark · VectorWare 측정)", ["CPU", "GPU 최적화 1", "GPU 최적화 2", "GPU 최적화 3"], "CPU 대비 3.3×"),
        "en": ("BLAKE3 throughput (GB/s, NVIDIA DGX Spark · VectorWare)", ["CPU", "GPU pass 1", "GPU pass 2", "GPU pass 3"], "3.3× CPU"),
        "zh": ("BLAKE3 吞吐（GB/s，NVIDIA DGX Spark · VectorWare）", ["CPU", "GPU 优化 1", "GPU 优化 2", "GPU 优化 3"], "为 CPU 的 3.3 倍"),
        "ja": ("BLAKE3 スループット（GB/s、NVIDIA DGX Spark・VectorWare 測定）", ["CPU", "GPU 最適化 1", "GPU 最適化 2", "GPU 最適化 3"], "CPU の 3.3 倍"),
    }[lang]
    title, labels, badge = L
    rows = [(labels[0], 31.3, "31.3"), (labels[1], 76.8, "76.8"), (labels[2], 95.0, "95"), (labels[3], 103.3, "103.3")]
    W, H = 760, 300
    x0, maxw, y = 200, 440, 70
    p = [f'<text x="24" y="32" font-size="15" fill="var(--ink-3)">{e(title)}</text>',
         f'<text x="{W-24}" y="32" font-size="15" text-anchor="end" fill="var(--accent)">{e(badge)}</text>']
    for i, (lab, val, disp) in enumerate(rows):
        yy = y + i * 52
        w = maxw * val / 103.3
        p.append(f'<text x="{x0-12}" y="{yy+21}" font-size="14" text-anchor="end" fill="var(--ink)">{e(lab)}</text>')
        p.append(f'<rect x="{x0}" y="{yy}" width="{maxw}" height="26" rx="4" fill="var(--track)"/>')
        col = "var(--accent-2)" if i == 3 else "var(--accent)"
        p.append(f'<rect x="{x0}" y="{yy}" width="{w:.1f}" height="26" rx="4" fill="{col}"/>')
        p.append(f'<text x="{x0+w+10:.1f}" y="{yy+19}" font-size="15" font-weight="700" fill="var(--ink)">{disp}</text>')
    return _svg(W, H, title, "".join(p))


def svg_sandbox(lang):
    L = {
        "ko": ["Herdr", "Rust Agent Manager", "Claude", "Codex", "Hermes", "Worktree", "Sandbox", "Monitoring · Logs · Recovery"],
        "en": ["Herdr", "Rust Agent Manager", "Claude", "Codex", "Hermes", "Worktree", "Sandbox", "Monitoring · Logs · Recovery"],
        "zh": ["Herdr", "Rust Agent Manager", "Claude", "Codex", "Hermes", "Worktree", "Sandbox", "监控 · 日志 · 恢复"],
        "ja": ["Herdr", "Rust Agent Manager", "Claude", "Codex", "Hermes", "Worktree", "Sandbox", "監視 · ログ · 復旧"],
    }[lang]
    W, H = 760, 320
    p = []
    def box(x, y, w, h, txt, fill="var(--paper-2)", stroke="var(--rule)", fs=13, tc="var(--ink)"):
        p.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{stroke}"/>')
        p.append(f'<text x="{x+w/2}" y="{y+h/2+5}" font-size="{fs}" text-anchor="middle" fill="{tc}">{e(txt)}</text>')
    box(290, 16, 180, 40, L[0], fill="var(--accent)", tc="var(--paper)", fs=15)
    p.append('<path d="M380 56 L380 84" stroke="var(--rule)" stroke-width="2"/>')
    box(250, 84, 260, 42, L[1], fill="var(--paper-2)", fs=14)
    p.append('<path d="M380 126 L380 148" stroke="var(--rule)" stroke-width="2"/>')
    p.append('<path d="M130 148 L630 148" stroke="var(--rule)" stroke-width="2"/>')
    for i, name in enumerate(["Claude", "Codex", "Hermes"]):
        cx = 230 + i * 150
        p.append(f'<path d="M{cx} 148 L{cx} 168" stroke="var(--rule)" stroke-width="2"/>')
        box(cx - 62, 168, 124, 34, name, fs=14)
        box(cx - 62, 210, 124, 30, L[5], fs=12)
        box(cx - 62, 248, 124, 30, L[6], fs=12)
    box(130, 292, 500, 22, L[7], fill="var(--track)", fs=12)
    for i in range(3):
        cx = 230 + i * 150
        p.append(f'<path d="M{cx} 278 L{cx} 292" stroke="var(--rule)" stroke-width="2"/>')
    title = {"ko": "구상 아키텍처", "en": "Target architecture", "zh": "构想架构", "ja": "構想アーキテクチャ"}[lang]
    return _svg(W, H, title, "".join(p))


def svg_pipeline(lang):
    L = {
        "ko": ["HN · GitHub · Reddit · 블로그", "Rust Collector", "중복 제거 · 분류", "LLM 분석", "Personal Wiki", "사업 기회"],
        "en": ["HN · GitHub · Reddit · blogs", "Rust collector", "Dedupe · classify", "LLM analysis", "Personal wiki", "Opportunity"],
        "zh": ["HN · GitHub · Reddit · 博客", "Rust 采集器", "去重 · 分类", "LLM 分析", "个人 Wiki", "商业机会"],
        "ja": ["HN · GitHub · Reddit · ブログ", "Rust コレクター", "重複除去 · 分類", "LLM 分析", "個人 Wiki", "事業機会"],
    }[lang]
    W, H = 760, 120
    p = []
    n = len(L)
    bw = 108
    gap = (W - 40 - n * bw) / (n - 1)
    for i, s in enumerate(L):
        x = 20 + i * (bw + gap)
        fill = "var(--accent)" if i == n - 1 else ("var(--accent-2)" if i == 3 else "var(--paper-2)")
        tc = "var(--paper)" if i in (3, n - 1) else "var(--ink)"
        p.append(f'<rect x="{x:.0f}" y="34" width="{bw}" height="52" rx="6" fill="{fill}" stroke="var(--rule)"/>')
        # wrap label into two lines if long
        words = s.split(" ")
        if len(s) > 16 and len(words) > 1:
            mid = (len(words) + 1) // 2
            l1, l2 = " ".join(words[:mid]), " ".join(words[mid:])
            p.append(f'<text x="{x+bw/2:.0f}" y="56" font-size="11" text-anchor="middle" fill="{tc}">{e(l1)}</text>')
            p.append(f'<text x="{x+bw/2:.0f}" y="71" font-size="11" text-anchor="middle" fill="{tc}">{e(l2)}</text>')
        else:
            p.append(f'<text x="{x+bw/2:.0f}" y="65" font-size="11" text-anchor="middle" fill="{tc}">{e(s)}</text>')
        if i < n - 1:
            ax = x + bw + 4
            p.append(f'<path d="M{ax:.0f} 60 L{ax+gap-8:.0f} 60" stroke="var(--rule)" stroke-width="2"/>')
            p.append(f'<path d="M{ax+gap-8:.0f} 60 l-7 -4 v8 z" fill="var(--rule)"/>')
    title = {"ko": "수집 → 지식 → 기회", "en": "Collect → knowledge → opportunity", "zh": "采集 → 知识 → 机会", "ja": "収集 → 知識 → 機会"}[lang]
    return _svg(W, H, title, "".join(p))


def svg_chain(lang):
    L = {
        "ko": ["문제", "원인 분석", "지식 축적", "Rust 자동화", "개발 도구", "다른 개발자", "경제적 가치"],
        "en": ["Problem", "Cause analysis", "Knowledge", "Rust automation", "Dev tool", "Other developers", "Economic value"],
        "zh": ["问题", "原因分析", "知识积累", "Rust 自动化", "开发工具", "其他开发者", "经济价值"],
        "ja": ["問題", "原因分析", "知識蓄積", "Rust 自動化", "開発ツール", "他の開発者", "経済的価値"],
    }[lang]
    W, H = 760, 130
    p = []
    n = len(L)
    bw = 92
    gap = (W - 40 - n * bw) / (n - 1)
    for i, s in enumerate(L):
        x = 20 + i * (bw + gap)
        fill = "var(--accent-2)" if i == n - 1 else ("var(--accent)" if i == 3 else "var(--paper-2)")
        tc = "var(--paper)" if i in (3, n - 1) else "var(--ink)"
        p.append(f'<rect x="{x:.0f}" y="38" width="{bw}" height="50" rx="6" fill="{fill}" stroke="var(--rule)"/>')
        words = s.split(" ")
        if len(words) > 1:
            p.append(f'<text x="{x+bw/2:.0f}" y="58" font-size="11" text-anchor="middle" fill="{tc}">{e(words[0])}</text>')
            p.append(f'<text x="{x+bw/2:.0f}" y="73" font-size="11" text-anchor="middle" fill="{tc}">{e(" ".join(words[1:]))}</text>')
        else:
            p.append(f'<text x="{x+bw/2:.0f}" y="68" font-size="11" text-anchor="middle" fill="{tc}">{e(s)}</text>')
        if i < n - 1:
            ax = x + bw + 4
            p.append(f'<path d="M{ax:.0f} 63 L{ax+gap-8:.0f} 63" stroke="var(--rule)" stroke-width="2"/>')
            p.append(f'<path d="M{ax+gap-8:.0f} 63 l-7 -4 v8 z" fill="var(--rule)"/>')
    title = {"ko": "경험에서 가치까지", "en": "From experience to value", "zh": "从经验到价值", "ja": "経験から価値へ"}[lang]
    return _svg(W, H, title, "".join(p))


def svg_rank(lang):
    L = {
        "ko": ("오늘의 사업 기회 — 기술 적합도 (필자 평가)", [
            ("AI Agent Monitoring & Recovery", 5),
            ("Rust 개발 자동화 도구", 5),
            ("AI 모델 성능·비용 분석", 5),
            ("Multi-Agent 개발 환경", 5),
            ("기술 트렌드 자동 분석 Wiki", 4),
            ("GPU 기반 고성능 처리", 3),
        ]),
        "en": ("Today's opportunities — tech fit (author's own scores)", [
            ("AI Agent Monitoring & Recovery", 5),
            ("Rust developer automation tools", 5),
            ("AI model performance and cost", 5),
            ("Multi-agent development env", 5),
            ("Automated trend-analysis wiki", 4),
            ("GPU high-performance processing", 3),
        ]),
        "zh": ("今天的机会 — 技术契合度（作者评分）", [
            ("AI Agent Monitoring & Recovery", 5),
            ("Rust 开发自动化工具", 5),
            ("AI 模型性能与成本分析", 5),
            ("Multi-Agent 开发环境", 5),
            ("技术趋势自动分析 Wiki", 4),
            ("GPU 高性能处理", 3),
        ]),
        "ja": ("今日の事業機会 — 技術適合度（筆者評価）", [
            ("AI Agent Monitoring & Recovery", 5),
            ("Rust 開発自動化ツール", 5),
            ("AI モデルの性能・費用分析", 5),
            ("Multi-Agent 開発環境", 5),
            ("技術トレンド自動分析 Wiki", 4),
            ("GPU ベースの高性能処理", 3),
        ]),
    }[lang]
    title, rows = L
    W, H = 760, 300
    p = [f'<text x="24" y="30" font-size="15" fill="var(--ink-3)">{e(title)}</text>']
    for i, (name, score) in enumerate(rows):
        yy = 52 + i * 40
        p.append(f'<text x="30" y="{yy+20}" font-size="13" fill="var(--ink)">{e(f"#{i+1}")}</text>')
        p.append(f'<text x="62" y="{yy+20}" font-size="13" fill="var(--ink)">{e(name)}</text>')
        for s in range(5):
            cx = 560 + s * 34
            col = "var(--accent)" if s < score else "var(--track)"
            p.append(f'<rect x="{cx}" y="{yy+4}" width="26" height="18" rx="3" fill="{col}"/>')
    return _svg(W, H, title, "".join(p))


CHARTS = {"ladder": svg_ladder, "blake": svg_blake, "sandbox": svg_sandbox,
          "pipeline": svg_pipeline, "chain": svg_chain, "rank": svg_rank}


def page(lang):
    t = T[lang]
    pre = "" if lang == "ko" else "../"
    home = f"https://{OWNER}.github.io/{SLUG}/"

    sw = []
    for l in LANGS:
        if l == lang:
            href = ""
        elif lang == "ko":
            href = "" if l == "ko" else f"{l}/"
        elif l == "ko":
            href = "../"
        else:
            href = f"../{l}/"
        sw.append(f'<a class="{"on" if l == lang else ""}" href="{href}">{LANG_LABEL[l]}</a>')
    sw_html = "".join(sw)

    toc = "".join(f'<a href="#{i}">{e(lab)}</a>' for i, lab in t["toc"])
    kpis = "".join(f'<div class="kpi"><span class="v">{e(v)}</span><span class="k">{e(k)}</span></div>' for v, k in t["kpis"])
    trends = "".join(f'<tr><td>{e(a)}</td><td>{e(b)}</td><td class="num">{e(c)}</td></tr>' for a, b, c in t["trends"])
    trend_th = "".join(f'<th>{e(x)}</th>' for x in t["trend_th"])
    s3_list = "".join(f'<li>{e(x)}</li>' for x in t["s3_list"])
    s4_rows = "".join(f'<tr><td>{e(a)}</td><td>{e(b)}</td></tr>' for a, b in t["s4_rows"])
    s4_th = "".join(f'<th>{e(x)}</th>' for x in t["s4_th"])
    s5_rows = "".join(f'<tr><td>{e(a)}</td><td>{e(b)}</td><td>{e(c)}</td></tr>' for a, b, c in t["s5_rows"])
    s5_th = "".join(f'<th>{e(x)}</th>' for x in t["s5_th"])
    s6_rows = "".join(f'<tr><td>{e(a)}</td><td class="num">{e(b)}</td></tr>' for a, b in t["s6_rows"])
    s6_th = "".join(f'<th>{e(x)}</th>' for x in t["s6_th"])
    s6m_rows = "".join(f'<tr><td>{e(a)}</td><td>{e(b)}</td></tr>' for a, b in t["s6_m_rows"])
    s6m_th = "".join(f'<th>{e(x)}</th>' for x in t["s6_m_th"])
    s7_list = "".join(f'<li>{e(x)}</li>' for x in t["s7_list"])
    s7_q = "".join(f'<li>{e(x)}</li>' for x in t["s7_q"])
    s8_rows = "".join(f'<tr><td class="num">{e(a)}</td><td>{e(b)}</td><td class="num">{e(c)}</td><td>{e(d)}</td></tr>' for a, b, c, d in t["s8_rows"])
    s8_th = "".join(f'<th>{e(x)}</th>' for x in t["s8_th"])
    s9_rows = "".join(f'<tr><td>{e(a)}</td><td>{e(b)}</td></tr>' for a, b in t["s9_rows"])
    s9_th = "".join(f'<th>{e(x)}</th>' for x in t["s9_th"])
    s9_stack = "".join(f'<li>{e(x)}</li>' for x in t["s9_stack"])
    plan = "".join(
        f'<div class="tl-row"><span class="tl-time">{e(a)}</span><div><div class="tl-title">{e(b)}</div></div></div>'
        for a, b in t["s9_plan"])
    refs = "".join(f'<li><b>{e(a)}</b> — {e(b)}</li>' for a, b in t["refs"])
    charts = {k: fn(lang) for k, fn in CHARTS.items()}

    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t['h1a'])} — {e(t['h1em'])} · HN {DATE}</title>
<meta name="description" content="{e(t['lede'])}">
<meta name="theme-color" content="#ebf0ed" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#111b22" media="(prefers-color-scheme: dark)">
<script>(function(){{try{{var r=document.documentElement;var s=localStorage.getItem('theme');if(s==='light'||s==='dark'){{r.dataset.theme=s;return;}}var o=!!(window.matchMedia&&window.matchMedia('(prefers-color-scheme: dark)').matches);r.dataset.theme=o?'dark':'light';}}catch(e){{}}}})();</script>
<link rel="stylesheet" href="{pre}styles.css">
<link rel="alternate" hreflang="ko" href="{home}">
<link rel="alternate" hreflang="en" href="{home}en/">
<link rel="alternate" hreflang="zh" href="{home}zh/">
<link rel="alternate" hreflang="ja" href="{home}ja/">
<link rel="alternate" hreflang="x-default" href="{home}">
</head>
<body>

<div class="topbar">
  <div class="wrap">
    <span>{e(t['topbar'])}</span>
    <span class="right">
      <button class="themebtn" type="button" data-theme-toggle aria-label="Toggle dark mode"><span class="moon" aria-hidden="true"></span><span class="sun" aria-hidden="true"></span></button>
      <span class="langs">{sw_html}</span>
    </span>
  </div>
</div>

<header class="wrap">
  <div class="hero">
    <div>
      <p class="kicker">{e(t['kicker'])}</p>
      <h1>{e(t['h1a'])}<br>{e(t['h1b'])}<br><em>{e(t['h1em'])}</em></h1>
      <p class="lede">{e(t['lede'])}</p>
    </div>
    <dl class="hero-meta">
      <dt>{e(t['meta_pub'])}</dt><dd>{DATE}</dd>
      <dt>{e(t['meta_scope'])}</dt><dd>{e(t['meta_scopev'])}</dd>
      <dt>{e(t['meta_view'])}</dt><dd>{e(t['meta_viewv'])}</dd>
    </dl>
  </div>
</header>

<div class="wrap">
<div class="shell">

<aside class="toc">
  <div class="toc-title">{e(t['toc_title'])}</div>
  {toc}
</aside>

<main>

<section id="s1">
  <h2><span class="num">01</span>{e(t['s1_t'])}</h2>
  <p>{e(t['s1_p'])}</p>
  <div class="kpis">{kpis}</div>
  <p class="small">{e(t['s1_small'])}</p>
</section>

<section id="s2">
  <h2><span class="num">02</span>{e(t['s2_t'])}</h2>
  <p>{e(t['s2_p'])}</p>
  <div class="tablewrap"><table>
    <thead><tr>{trend_th}</tr></thead>
    <tbody>{trends}</tbody>
  </table></div>
</section>

<section id="s3">
  <h2><span class="num">03</span>{e(t['s3_t'])}</h2>
  <p class="small">{e(t['s3_src'])}</p>
  <p>{e(t['s3_p1'])}</p>
  <div class="chartwrap">{charts['ladder']}</div>
  <p>{e(t['s3_p2'])}</p>
  <h3>{e(t['s3_h'])}</h3>
  <ul>{s3_list}</ul>
</section>

<section id="s4">
  <h2><span class="num">04</span>{e(t['s4_t'])}</h2>
  <p class="small">{e(t['s4_src'])}</p>
  <p>{e(t['s4_p1'])}</p>
  <div class="chartwrap">{charts['blake']}<p class="chartcap">{e(t['s4_cap'])}</p></div>
  <p>{e(t['s4_p2'])}</p>
  <div class="tablewrap"><table>
    <thead><tr>{s4_th}</tr></thead>
    <tbody>{s4_rows}</tbody>
  </table></div>
  <p class="note">{e(t['s4_order'])}</p>
</section>

<section id="s5">
  <h2><span class="num">05</span>{e(t['s5_t'])}</h2>
  <p class="small">{e(t['s5_src'])}</p>
  <p>{e(t['s5_p1'])}</p>
  <div class="tablewrap"><table>
    <thead><tr>{s5_th}</tr></thead>
    <tbody>{s5_rows}</tbody>
  </table></div>
  <p class="note">{e(t['s5_note'])}</p>
  <p>{e(t['s5_p2'])}</p>
  <div class="chartwrap">{charts['sandbox']}<p class="chartcap">{e(t['s5_cap'])}</p></div>
</section>

<section id="s6">
  <h2><span class="num">06</span>{e(t['s6_t'])}</h2>
  <p class="small">{e(t['s6_src'])}</p>
  <p>{e(t['s6_p1'])}</p>
  <div class="tablewrap"><table>
    <thead><tr>{s6_th}</tr></thead>
    <tbody>{s6_rows}</tbody>
  </table></div>
  <p>{e(t['s6_p2'])}</p>
  <p>{e(t['s6_p3'])}</p>
  <div class="tablewrap"><table>
    <thead><tr>{s6m_th}</tr></thead>
    <tbody>{s6m_rows}</tbody>
  </table></div>
</section>

<section id="s7">
  <h2><span class="num">07</span>{e(t['s7_t'])}</h2>
  <p class="small">{e(t['s7_src'])}</p>
  <p>{e(t['s7_p1'])}</p>
  <ul>{s7_list}</ul>
  <p>{e(t['s7_p2'])}</p>
  <div class="chartwrap">{charts['pipeline']}<p class="chartcap">{e(t['s7_cap'])}</p></div>
  <h3>{e(t['s7_q_h'])}</h3>
  <ul>{s7_q}</ul>
</section>

<section id="s8">
  <h2><span class="num">08</span>{e(t['s8_t'])}</h2>
  <p>{e(t['s8_p'])}</p>
  <div class="chartwrap">{charts['rank']}</div>
  <div class="tablewrap"><table>
    <thead><tr>{s8_th}</tr></thead>
    <tbody>{s8_rows}</tbody>
  </table></div>
</section>

<section id="s9">
  <h2><span class="num">09</span>{e(t['s9_t'])}</h2>
  <p>{e(t['s9_p'])}</p>
  <div class="tablewrap"><table>
    <thead><tr>{s9_th}</tr></thead>
    <tbody>{s9_rows}</tbody>
  </table></div>
  <div class="twocol">
    <div><h3>{e(t['s9_stack_h'])}</h3><ul>{s9_stack}</ul></div>
    <div><h3>{e(t['s9_plan_h'])}</h3><div class="timeline">{plan}</div></div>
  </div>
</section>

<section id="s10">
  <h2><span class="num">10</span>{e(t['s10_t'])}</h2>
  <p>{e(t['s10_p'])}</p>
  <div class="chartwrap">{charts['chain']}<p class="chartcap">{e(t['s10_cap'])}</p></div>
  <p>{e(t['s10_p2'])}</p>
</section>

<section id="s11">
  <h2><span class="num">11</span>{e(t['s11_t'])}</h2>
  <p>{e(t['s11_p'])}</p>
  <ul>{refs}</ul>
  <p class="small">{e(t['s11_note'])}</p>
</section>

</main>
</div>
</div>

<footer>
  <div class="wrap">
    <div>{e(t['footer_a'])}: {OWNER} · {DATE}<br>{e(t['footer_b'])}: Hacker News posts &amp; threads, {DATE}</div>
    <div>{e(t['footer_c'])}</div>
  </div>
</footer>

<script src="{pre}theme.js" defer></script>
</body>
</html>
"""


def main():
    for lang in LANGS:
        out = ROOT / ("index.html" if lang == "ko" else f"{lang}/index.html")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(lang), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
