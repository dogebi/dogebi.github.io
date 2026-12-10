#!/usr/bin/env python3
"""multi-agent-3pc — 코난쌤 '허더·오르카·파세오 비교' 해부 사이트 (ko/en/zh/ja)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
VID = "9iS4552JnaI"
DATE = "2026.12.10"

CHAPTERS = [("00:00","세 대의 에이전트를 한 화면에서"),("00:31","에이전트 관측과 작업 환경"),
 ("00:56","작업반장·워커·세션의 차이"),("01:22","세 대에 일을 나누는 구성"),
 ("02:35","페르마 증명 재현 실험"),("03:25","오르카 — 세션 불러오기·검색"),
 ("05:08","파세오 — 모바일 연결·세션 복원"),("06:13","허더 — 메모리와 레인 분할"),
 ("06:35","허더 모바일과 TUI의 차이"),("07:13","크루오피스 — 작업 현황판"),
 ("07:37","세션을 계속 열어 두면"),("08:06","완성된 반복 작업을 넘기기"),
 ("08:57","Phoenix — 실행 과정 관측"),("09:11","Trackio — 학습 지표"),
 ("09:31","다른 컴퓨터로 핸드오프"),("10:58","메인 컴퓨터 비우기"),
 ("11:56","운영 기준 한 장")]

T = {
"ko": dict(
 lang="ko", toc_label="목차", title="세 대의 컴퓨터, 한 화면 — 오르카·파세오·허더",
 kicker="영상 해부 · 코난쌤 conanssam",
 h1=["세 대에 흩어진", "에이전트를", "한 화면에서."],
 lede="오르카·파세오·허더를 직접 써 보고 비교한 12분 30초. 기존 세션 검색, 화면 분할, 모바일 연결, 메모리 사용량을 같은 조건에서 재고, 반복 작업을 넘기는 기준과 다른 컴퓨터로 작업을 넘기는 핸드오프까지 정리합니다.",
 meta=[("원본","코난쌤 conanssam (YouTube)<br>2026-11-13 · 12:30 · 9,354회"),
       ("비교","오르카(Orca) · 파세오(Paseo) · 허더(Herdr)"),
       ("구성","M5 Air 32GB(주) + M2 Max + A4000 서버")],
 kpis=[("12:30","길이"),("3대","컴퓨터"),("3종","도구 비교"),("70MB","허더 TUI")],
 s1="한눈에", s1p="세 대에 올라간 세션을 한 화면에서 다루는 문제를, 세 도구의 성격 차이로 설명합니다. 결론은 &lsquo;도구 하나를 고르는 게 아니라 역할을 나눈다&rsquo;에 가깝습니다.",
 s2="왜 세 대인가", s2p="에이전트를 오래 돌리면 세션이 쌓입니다. 화면에는 세션 200개·약 250GB 규모의 예시가 나오고, 세션을 계속 열어 두면 그 자체가 비용이 됩니다.",
 s2n="세션 수·용량은 영상이 예시로 보여 준 화면 값입니다. 도구별 벤치마크가 아니라 사용 중 누적된 상태입니다.",
 s3="개념 정리", s3p="용어가 도구마다 다르지만 구조는 같습니다. 작업을 나눠 주는 역할과 실행하는 역할, 그리고 그 실행 단위인 세션.",
 s3r=[("작업반장","계획을 세우고 하위 작업을 나눠 배분 — Claude Code 안에서 Opus/Fable에게 맡기는 방식이 기본형"),
      ("워커","배분받은 작업을 실제로 수행하는 에이전트"),
      ("세션","워커의 실행 단위. 열어 두면 컨텍스트와 파일이 남고, 닫으면 정리")],
 s4="오르카 (Orca)", s4p="가장 먼저 알려진 도구입니다. 이미 쌓인 세션을 검색해 다시 불러오는 데 강합니다.",
 s4p2=["기존 세션 검색·복원이 가장 앞섬","데스크탑 앱이 있어 터미널 없이 확인 가능","원격 제어·폰 연결도 지원"],
 s4m="메모리 약 540MB — &lsquo;무겁다&rsquo;는 평이 나오는 지점입니다.",
 s5="파세오 (Paseo)", s5p="모바일에서 붙여 쓰는 경험이 핵심입니다. 권한 확인 없이 바로 붙는 오토 욜로 모드로 터미널처럼 쓸 수 있습니다.",
 s5p2=["폰에서 접속해 바로 지시·확인","재시작 후 에이전트 복원은 설정을 켜야 동작","기존 세션을 대량으로 불러오기는 어려움"],
 s5m="메모리 약 875MB (영상 표기 약 870MB).",
 s6="허더 (Herdr)", s6p="TUI 기반이라 가볍습니다. 화면을 레인으로 나눠 터미널을 여러 개 열지 않아도 됩니다.",
 s6p2=["TUI 메모리 약 70MB — 세 도구 중 가장 가벼움","레인 분할로 여러 에이전트를 한 화면에","모바일 앱은 herdr-core에 SSH로 연결 — TUI 세션은 지원하지 않음"],
 s6m="모바일은 &lsquo;같은 세션을 이어받는&rsquo; 방식이 아닙니다. 이 차이를 모르면 연결이 안 된 것처럼 보입니다.",
 s7="메모리 비교", s7p="액티비티 모니터의 메모리 열 기준. 앱·데몬·세션 상태가 달라 동일 조건 벤치마크는 아닙니다.",
 s8="한 표로", s8p="세 도구의 강점이 겹치지 않습니다. 그래서 영상도 &lsquo;하나 선택&rsquo;이 아니라 용도별 병행으로 정리합니다.",
 s8t=[("","오르카","파세오","허더"),
      ("성격","데스크탑 앱 중심","모바일 우선","TUI·레인"),
      ("기존 세션","검색·복원 강함","대량 불러오기 어려움","TUI 세션 단위"),
      ("폰 연결","지원","핵심 기능(오토 욜로)","herdr-core SSH"),
      ("메모리","약 540MB","약 875MB","약 70MB")],
 s9="핸드오프", s9p="작업을 다른 컴퓨터로 넘기는 방법은 세 가지로 정리됩니다. 어느 쪽이든 &lsquo;세션 기록&rsquo;과 &lsquo;파일&rsquo;은 별개입니다.",
 s9r=[("01","아티팩트로 넘기기","공유 문서 형태로 만들어 전달"),
      ("02","다른 에이전트에게 넘기기","세션 히스토리를 그대로 읽혀 이어서 처리"),
      ("03","인수인계서(ide-mod)","Claude Code 함수 훅으로 인수인계서 전달")],
 s9n="ide-mod 방식은 로컬 파일·미커밋 변경을 자동으로 옮기지 않습니다. 받는 쪽에서 코드를 따로 준비하고, 글을 읽은 뒤 실행해야 합니다. early access 훅을 쓰므로 버전 호환은 README 확인.",
 s10="관측", s10p="여러 에이전트를 돌리면 &lsquo;무엇을 했는지&rsquo;가 안 보입니다. 두 도구를 소개합니다.",
 s10r=[("Phoenix","OpenTelemetry 기반으로 에이전트 실행 단계를 추적"),
       ("Trackio","Hugging Face의 실험 추적 도구 — W&B와 비슷한 API, 베타")],
 s11="운영 기준", s11p="영상 마지막 화면의 네 줄을 요약한 것입니다(원문 그대로 옮긴 것이 아닙니다).",
 s11r=[("01","작업반장 하나에 워커 여럿"),
       ("02","반복 작업은 오픈클로·클로드로 넘긴다"),
       ("03","메인 컴퓨터의 세션 슬롯은 비워 둔다"),
       ("04","현황은 보드·모니터로 지켜본다")],
 s12="정정 사항", s12p="영상 설명란에 직접 밝힌 내용입니다. 인용할 때 같이 옮겨야 합니다.",
 s12r=[("01","페르마의 마지막 정리","앤드루 와일스가 이미 증명했습니다. 영상의 사례는 기존 증명의 형식적 재현 실험이지 새로운 증명이 아닙니다."),
       ("02","W&amp;B 유료","영상에서 유료라고 했지만 무료 플랜도 있습니다."),
       ("03","Trackio","W&amp;B가 만든 도구가 아니라 Hugging Face 제작입니다.")],
 s13="영상 해부", s13p="12분 30초 · 1920×1080 · 30fps. 일러스트 슬라이드 중심에 화면 녹화를 얹고, 오른쪽 아래에 캐릭터가 고정됩니다.",
 s13t="17개 챕터 · 자막 495줄(자동 자막 정리 후)",
 s14="프레임", s14p="챕터가 바뀌는 지점에서 뽑았습니다.",
 s15="출처", s15p="영상 설명란에 정리된 링크입니다.",
 s15r=[("오르카","onorca.dev (→ orca.dev)"),("파세오","paseo.sh · 복원 설정은 changelog"),
       ("허더","herdr.dev · mobile · core"),("Phoenix","github.com/Arize-ai/phoenix"),
       ("Trackio","github.com/gradio-app/trackio"),("핸드오프 실습","github.com/jkf87/ide-mod")],
 foot=["원본: 코난쌤 conanssam (12:30)", "정리: "+DATE],
 toc=["한눈에","왜 세 대인가","개념","오르카","파세오","허더","메모리","한 표로","핸드오프","관측","운영 기준","정정","영상 해부","프레임","출처"],
 note="메모리 수치는 영상 설명란 기준(액티비티 모니터 메모리 열)이며 동일 조건 벤치마크가 아닙니다. 제품 사양·가격은 공식 안내를 확인하세요.",
),
"en": dict(
 lang="en", toc_label="Contents", title="Three machines, one screen — Orca · Paseo · Herdr",
 kicker="Teardown · 코난쌤 conanssam",
 h1=["Agents spread", "across three machines,", "on one screen."],
 lede="A 12:30 hands-on comparison of Orca, Paseo and Herdr — session recall, pane splitting, mobile access and memory use — plus the rule for handing repetitive work off and for moving a session to another machine.",
 meta=[("Source","코난쌤 conanssam (YouTube)<br>2026-11-13 · 12:30 · 9,354 views"),
       ("Compared","Orca · Paseo · Herdr"),
       ("Setup","M5 Air 32GB (main) + M2 Max + A4000 server")],
 kpis=[("12:30","length"),("3","machines"),("3","tools"),("70MB","Herdr TUI")],
 s1="At a glance", s1p="The problem is handling sessions scattered over three machines; the answer is not picking one tool but splitting roles between them.",
 s2="Why three machines", s2p="Long-running agents pile up sessions. The video shows an example at 200 sessions and roughly 250GB, and keeping sessions open is itself a cost.",
 s2n="Session count and size are the on-screen example, not a benchmark across tools — they reflect accumulated state during use.",
 s3="Vocabulary", s3p="Each tool names things differently, but the shape is the same: a role that splits work, a role that executes, and the session that carries one execution.",
 s3r=[("Lead","Plans and splits work — the default being Opus/Fable inside Claude Code"),
      ("Worker","The agent that actually performs the assigned task"),
      ("Session","One worker's execution unit. Left open, context and files stay; closed, they go")],
 s4="Orca", s4p="The one people usually meet first. Strong at searching and reloading sessions you already have.",
 s4p2=["Best-in-class session search and restore","Desktop app, no terminal needed","Remote control and phone access included"],
 s4m="About 540MB of memory — the point where &lsquo;it feels heavy&rsquo; comes up.",
 s5="Paseo", s5p="Built around using it from a phone. Auto-yolo mode attaches without permission prompts, so it behaves like a terminal.",
 s5p2=["Attach from the phone and give orders directly","Agent restore after restart needs a setting turned on","Bulk-importing existing sessions is hard"],
 s5m="About 875MB (the video rounds to 870MB).",
 s6="Herdr", s6p="A TUI, so it stays light, and lanes split the screen so you stop opening extra terminals.",
 s6p2=["About 70MB in the TUI — the lightest of the three","Lane split puts several agents on one screen","Mobile connects over SSH to herdr-core — TUI sessions are not supported"],
 s6m="Mobile is not &lsquo;continue the same session&rsquo;. Missing that difference makes a working connection look broken.",
 s7="Memory", s7p="From the Memory column of Activity Monitor. App, daemon and session state differ, so this is not a controlled benchmark.",
 s8="One table", s8p="The strengths barely overlap, which is why the video ends on running them side by side rather than picking one.",
 s8t=[("","Orca","Paseo","Herdr"),
      ("Shape","desktop app","mobile first","TUI + lanes"),
      ("Existing sessions","strong search/restore","bulk import is hard","per TUI session"),
      ("Phone","supported","core feature (auto-yolo)","SSH to herdr-core"),
      ("Memory","~540MB","~875MB","~70MB")],
 s9="Handoff", s9p="Moving work to another machine comes down to three routes. In all of them the transcript and the files are separate things.",
 s9r=[("01","As an artifact","Bundle it into a shared document and send that"),
      ("02","To another agent","Let the receiving agent read the session history and continue"),
      ("03","A handoff brief (ide-mod)","Delivered through Claude Code function hooks")],
 s9n="The ide-mod route does not move local files or uncommitted changes. Prepare the code on the receiving side, read the brief, then run. It relies on early-access hooks, so check the README for version compatibility.",
 s10="Observability", s10p="With several agents running you cannot see what happened. Two tools are recommended.",
 s10r=[("Phoenix","OpenTelemetry-based tracing of agent execution steps"),
       ("Trackio","Hugging Face experiment tracker — W&B-like API, in beta")],
 s11="Operating rule", s11p="A summary of the four lines on the closing slide, not a verbatim quote.",
 s11r=[("01","One lead, several workers"),
       ("02","Push repetitive work to openclaw/Claude"),
       ("03","Keep session slots on the main machine free"),
       ("04","Watch state on a board or monitor")],
 s12="Corrections", s12p="Stated in the video's own description; quote them along with the claims.",
 s12r=[("01","Fermat's Last Theorem","Already proven by Andrew Wiles. The segment is a formal reproduction, not a new proof."),
       ("02","W&amp;B is paid","The video calls it paid; there is a free plan too."),
       ("03","Trackio","Not a W&amp;B product — it is made by Hugging Face.")],
 s13="Teardown", s13p="12:30 · 1920×1080 · 30fps. Illustration slides with screen recordings on top, and a character pinned bottom-right.",
 s13t="17 chapters · 495 caption lines after cleaning the auto-captions",
 s14="Frames", s14p="Pulled where the chapter changes.",
 s15="Sources", s15p="Links collected in the video description.",
 s15r=[("Orca","onorca.dev (→ orca.dev)"),("Paseo","paseo.sh · restore setting in the changelog"),
       ("Herdr","herdr.dev · mobile · core"),("Phoenix","github.com/Arize-ai/phoenix"),
       ("Trackio","github.com/gradio-app/trackio"),("Handoff demo","github.com/jkf87/ide-mod")],
 foot=["Source: 코난쌤 conanssam (12:30)", "Compiled "+DATE],
 toc=["Overview","Why three","Vocabulary","Orca","Paseo","Herdr","Memory","One table","Handoff","Observability","Operating rule","Corrections","Teardown","Frames","Sources"],
 note="Memory figures follow the video's own note (Activity Monitor, memory column) and are not a controlled benchmark. Check official pages for specs and pricing.",
),
"zh": dict(
 lang="zh", toc_label="目录", title="三台电脑，一个画面 — Orca·Paseo·Herdr",
 kicker="拆解 · 코난쌤 conanssam",
 h1=["散在三台电脑上的", "智能体，", "放进一个画面。"],
 lede="12 分 30 秒的实测对比：Orca、Paseo、Herdr 的会话检索、分屏、手机连接和内存占用，最后给出「把重复工作交出去」和「把工作移到另一台电脑」的交接方法。",
 meta=[("原片","코난쌤 conanssam（YouTube）<br>2026-11-13 · 12:30 · 9,354 次"),
       ("对比","Orca · Paseo · Herdr"),
       ("环境","M5 Air 32GB（主力）+ M2 Max + A4000 服务器")],
 kpis=[("12:30","时长"),("3 台","电脑"),("3 款","工具"),("70MB","Herdr TUI")],
 s1="一眼看", s1p="问题是怎么管住散在三台电脑上的会话；答案不是选一个工具，而是把角色分开。",
 s2="为什么三台", s2p="智能体跑久了会话会堆积。片中举例约 200 个会话、约 250GB，而一直开着会话本身就是成本。",
 s2n="会话数量与容量是片中举例的画面数值，不是跨工具基准，代表使用中累积的状态。",
 s3="概念", s3p="各工具叫法不同，结构一样：分派工作的角色、执行的角色，以及承载一次执行的会话。",
 s3r=[("组长","做计划、拆分任务 — 默认是在 Claude Code 里交给 Opus/Fable"),
      ("工人","实际执行被分配任务的智能体"),
      ("会话","一个执行单元。开着上下文和文件都在，关掉就清理")],
 s4="Orca", s4p="最早被大家知道的工具。强项是把已有的会话搜出来重新加载。",
 s4p2=["已有会话的检索与恢复最强","有桌面应用，不用终端也能看","支持远程控制、手机连接"],
 s4m="内存约 540MB — 也是「有点重」的来源。",
 s5="Paseo", s5p="以手机操作为核心。auto-yolo 模式不弹权限确认，可以直接当终端用。",
 s5p2=["手机直接接入下单","重启后恢复智能体需要打开设置","大量导入已有会话比较困难"],
 s5m="内存约 875MB（片中约 870MB）。",
 s6="Herdr", s6p="TUI，所以轻。用 lane 分屏，不必再开一堆终端。",
 s6p2=["TUI 内存约 70MB — 三者最轻","lane 分屏，多个智能体同屏","手机通过 SSH 连 herdr-core — 不支持 TUI 会话"],
 s6m="手机不是「接着同一个会话」，不知道这个差别会以为连不上。",
 s7="内存对比", s7p="按活动监视器的「内存」列。应用、守护进程、会话状态不同，不是同等条件基准。",
 s8="一张表", s8p="三者的强项几乎不重叠，所以片尾的结论是分工并用，而不是三选一。",
 s8t=[("","Orca","Paseo","Herdr"),
      ("形态","桌面应用","手机优先","TUI + 分屏"),
      ("已有会话","检索恢复强","批量导入难","按 TUI 会话"),
      ("手机","支持","核心功能","SSH 到 core"),
      ("内存","约 540MB","约 875MB","约 70MB")],
 s9="交接", s9p="把工作交给另一台电脑有三种方式。无论哪种，会话记录和文件都是两件事。",
 s9r=[("01","做成产物","整理成共享文档发过去"),
      ("02","交给另一个智能体","让对方读取会话历史接着做"),
      ("03","交接说明（ide-mod）","通过 Claude Code 函数钩子传递")],
 s9n="ide-mod 不会自动搬本地文件和未提交改动。接收端要另备代码，读完说明再执行。它用 early access 钩子，版本兼容看 README。",
 s10="观测", s10p="多个智能体同时跑，看不清做过什么。片中介绍了两个工具。",
 s10r=[("Phoenix","基于 OpenTelemetry，追踪智能体执行步骤"),
       ("Trackio","Hugging Face 的实验追踪工具 — 类 W&B API，beta")],
 s11="运营原则", s11p="片尾画面四条的小结，不是逐字引用。",
 s11r=[("01","一个组长 + 多个工人"),("02","重复工作交给 openclaw/Claude"),
       ("03","主机的会话槽尽量空着"),("04","状态用看板、监视器盯")],
 s12="勘误", s12p="片方在简介里自己说明的内容，引用时要一起带上。",
 s12r=[("01","费马大定理","安德鲁·怀尔斯已经证明。片中案例是形式化复现实验，不是新的证明。"),
       ("02","W&amp;B 收费","片中说是付费，其实也有免费方案。"),
       ("03","Trackio","不是 W&amp;B 做的，是 Hugging Face 的工具。")],
 s13="拆解", s13p="12:30 · 1920×1080 · 30fps。插画幻灯片为主，叠屏录，右下角固定一个角色。",
 s13t="17 个章节 · 清洗后字幕 495 行",
 s14="画面", s14p="在章节切换处抽取。",
 s15="来源", s15p="片中简介整理的链接。",
 s15r=[("Orca","onorca.dev（→ orca.dev）"),("Paseo","paseo.sh · 恢复设置在 changelog"),
       ("Herdr","herdr.dev · mobile · core"),("Phoenix","github.com/Arize-ai/phoenix"),
       ("Trackio","github.com/gradio-app/trackio"),("交接示例","github.com/jkf87/ide-mod")],
 foot=["来源：코난쌤 conanssam（12:30）", "整理 "+DATE],
 toc=["一眼看","为什么三台","概念","Orca","Paseo","Herdr","内存","一张表","交接","观测","运营原则","勘误","拆解","画面","来源"],
 note="内存数值按片中说明（活动监视器内存列），不是同等条件基准。规格与价格请查官方页面。",
),
"ja": dict(
 lang="ja", toc_label="目次", title="3 台の PC、1 画面 — Orca・Paseo・Herdr",
 kicker="解剖 · 코난쌤 conanssam",
 h1=["3 台に散らばった", "エージェントを", "1 画面に。"],
 lede="Orca・Paseo・Herdr を実際に使って比べた 12 分 30 秒。既存セッションの検索、画面分割、スマホ接続、メモリ使用量を並べ、繰り返し作業を任せる基準と、別の PC へ作業を渡すハンドオフまでまとめます。",
 meta=[("原典","코난쌤 conanssam（YouTube）<br>2026-11-13 · 12:30 · 9,354 回"),
       ("比較","Orca · Paseo · Herdr"),
       ("構成","M5 Air 32GB（メイン）+ M2 Max + A4000 サーバー")],
 kpis=[("12:30","長さ"),("3 台","PC"),("3 種","ツール"),("70MB","Herdr TUI")],
 s1="ひと目で", s1p="3 台に散ったセッションを 1 画面で扱う問題を、3 つの道具の性格の違いで説明します。結論は「1 つ選ぶ」より「役割を分ける」です。",
 s2="なぜ 3 台か", s2p="エージェントを長く回すとセッションが溜まります。動画では 200 セッション・約 250GB の例が出てきて、開いたままにするだけでコストになります。",
 s2n="セッション数と容量は作中で示された例の画面値で、ツール間のベンチマークではありません。",
 s3="用語", s3p="呼び方は違っても構造は同じ。仕事を割る役、実行する役、その実行単位であるセッション。",
 s3r=[("リード","計画を立て作業を割る — 既定は Claude Code 内で Opus/Fable に任せる形"),
      ("ワーカー","割り当てられた作業を実行するエージェント"),
      ("セッション","ワーカーの実行単位。開けば文脈とファイルが残り、閉じれば消える")],
 s4="Orca", s4p="最初に知られることが多い道具。すでに溜まったセッションを検索して呼び戻すのが得意です。",
 s4p2=["既存セッションの検索・復元が最も強い","デスクトップアプリがあり端末不要","遠隔操作・スマホ接続も対応"],
 s4m="メモリ約 540MB — 「重い」と言われる所以です。",
 s5="Paseo", s5p="スマホから使う体験が中心。権限確認なしで繋がる auto-yolo モードで端末のように扱えます。",
 s5p2=["スマホから直接指示・確認","再起動後の復元は設定をオンにする必要あり","既存セッションの一括取り込みは苦手"],
 s5m="メモリ約 875MB（作中は約 870MB と表記）。",
 s6="Herdr", s6p="TUI なので軽量。レーンで画面を割れば端末を何枚も開かずに済みます。",
 s6p2=["TUI のメモリ約 70MB — 3 つで最軽量","レーン分割で複数エージェントを同画面に","スマホは herdr-core に SSH 接続 — TUI セッションは非対応"],
 s6m="スマホは「同じセッションを引き継ぐ」方式ではありません。この違いを知らないと繋がらないように見えます。",
 s7="メモリ比較", s7p="アクティビティモニタのメモリ列基準。アプリ・デーモン・セッション状態が違うため同一条件のベンチではありません。",
 s8="1 枚の表", s8p="強みがほとんど重ならないので、動画も「1 つ選ぶ」ではなく用途別の併用で締めます。",
 s8t=[("","Orca","Paseo","Herdr"),
      ("性格","デスクトップアプリ","スマホ優先","TUI・レーン"),
      ("既存セッション","検索・復元が強い","一括取り込みは苦手","TUI セッション単位"),
      ("スマホ","対応","中核機能","core へ SSH"),
      ("メモリ","約 540MB","約 875MB","約 70MB")],
 s9="ハンドオフ", s9p="別の PC に作業を渡す方法は 3 つ。どれもセッション記録とファイルは別物です。",
 s9r=[("01","成果物として渡す","共有ドキュメントにして送る"),
      ("02","別のエージェントへ渡す","セッション履歴を読ませて続行させる"),
      ("03","引き継ぎ書（ide-mod）","Claude Code の関数フックで渡す")],
 s9n="ide-mod はローカルファイルや未コミット変更を移しません。受け側でコードを用意し、文書を読んでから実行します。early access のフックを使うため、バージョン互換は README を確認。",
 s10="観測", s10p="複数エージェントを回すと「何をしたか」が見えません。2 つ紹介されます。",
 s10r=[("Phoenix","OpenTelemetry ベースで実行段階を追跡"),
       ("Trackio","Hugging Face の実験追跡 — W&B 風 API、ベータ")],
 s11="運用基準", s11p="最後の画面の 4 行を要約したもので、逐語引用ではありません。",
 s11r=[("01","リード 1 人 + ワーカー複数"),("02","繰り返し作業は openclaw/Claude へ"),
       ("03","メイン機のセッション枠は空けておく"),("04","状態はボード・モニタで監視")],
 s12="訂正", s12p="動画の概要欄で本人が明記している点。引用時は一緒に運ぶ必要があります。",
 s12r=[("01","フェルマーの最終定理","アンドリュー・ワイルズが証明済み。作中の事例は既存証明の形式的再現で、新しい証明ではありません。"),
       ("02","W&amp;B は有料","作中では有料と言及されていますが無料プランもあります。"),
       ("03","Trackio","W&amp;B 製ではなく Hugging Face 製です。")],
 s13="解剖", s13p="12:30 · 1920×1080 · 30fps。イラストスライド中心に画面収録を重ね、右下にキャラクターが固定。",
 s13t="17 チャプター · 字幕 495 行（自動字幕の整理後）",
 s14="フレーム", s14p="チャプターの切り替わりで抜きました。",
 s15="出典", s15p="概要欄にまとめられたリンク。",
 s15r=[("Orca","onorca.dev（→ orca.dev）"),("Paseo","paseo.sh · 復元設定は changelog"),
       ("Herdr","herdr.dev · mobile · core"),("Phoenix","github.com/Arize-ai/phoenix"),
       ("Trackio","github.com/gradio-app/trackio"),("ハンドオフ実習","github.com/jkf87/ide-mod")],
 foot=["原典：코난쌤 conanssam（12:30）", "整理 "+DATE],
 toc=["ひと目で","なぜ 3 台","用語","Orca","Paseo","Herdr","メモリ","1 枚の表","ハンドオフ","観測","運用基準","訂正","解剖","フレーム","出典"],
 note="メモリ値は作中の注記（アクティビティモニタのメモリ列）基準で、同一条件のベンチではありません。仕様・価格は公式案内を確認してください。",
),
}

CHAP_T = {
 "ko": [c[1] for c in CHAPTERS],
 "en": ["Agents of three machines on one screen","Observing agents and the work environment",
        "Lead, worker, session","Splitting work across three","Fermat reproduction experiment",
        "Orca — recall and search","Paseo — mobile and restore","Herdr — memory and lanes",
        "Herdr mobile vs the TUI","Crew Office — status board","What open sessions cost",
        "Handing off finished loops","Phoenix — tracing runs","Trackio — training metrics",
        "Handoff to another machine","Clearing the main machine","The operating rule"],
 "zh": ["三台电脑的智能体同屏","智能体观测与工作环境","组长、工人、会话","把工作分到三台",
        "费马证明的复现实验","Orca — 会话调取与搜索","Paseo — 手机连接与恢复","Herdr — 内存与分屏",
        "Herdr 手机与 TUI 的差别","Crew Office — 状态看板","会话一直开着的代价","把成熟的重复工作交出去",
        "Phoenix — 追踪执行过程","Trackio — 训练指标","转交给另一台电脑","清空主机","运营原则一张"],
 "ja": ["3 台のエージェントを 1 画面に","エージェント観測と作業環境","リード・ワーカー・セッション","3 台に仕事を割る構成",
        "フェルマー証明の再現実験","Orca — セッション呼び出し・検索","Paseo — スマホ接続・復元","Herdr — メモリとレーン",
        "Herdr モバイルと TUI の違い","クルーオフィス — 状況ボード","セッションを開き続けると","完成した反復作業を渡す",
        "Phoenix — 実行の追跡","Trackio — 学習指標","別の PC へのハンドオフ","メイン機を空ける","運用基準 1 枚"],
}

FRAMES = ["f5.jpg","f100.jpg","f380.jpg","f470.jpg","f660.jpg","f720.jpg"]
FRAME_TS = ["00:05","01:40","06:15","07:50","11:00","12:00"]
FRAME_CAP = {
 "ko": ["오르카의 세션 목록","세 대 구성 설명","오르카 메모리 측정 — 약 540MB","세션 200개·약 250GB 예시","메인 컴퓨터는 비워 두기","운영 기준 네 줄"],
 "en": ["Orca's session list","The three-machine setup","Orca memory reading — about 540MB","The 200-session, ~250GB example","Keeping the main machine clear","The four-line operating rule"],
 "zh": ["Orca 的会话列表","三台电脑的构成","Orca 内存实测 — 约 540MB","200 会话、约 250GB 示例","主机尽量空着","运营原则四条"],
 "ja": ["Orca のセッション一覧","3 台構成の説明","Orca のメモリ実測 — 約 540MB","200 セッション・約 250GB の例","メイン機は空けておく","運用基準の 4 行"],
}


def rows_block(items):
    out = []
    for i, item in enumerate(items):
        if len(item) == 3:
            a, b, c = item
        else:
            a, b = item
            c = ""
        body = f"<b>{b}</b>" + (f"<p>{c}</p>" if c else "")
        out.append(f'<div class="row"><span class="n">{a}</span><div>{body}</div></div>')
    return "".join(out)


def page(t):
    lang = t["lang"]; pre = "" if lang == "ko" else "../"

    def href_to(l):
        if l == "ko":
            return "./" if lang == "ko" else "../"
        return f"{l}/" if lang == "ko" else f"../{l}/"

    nav = "".join(f'<a href="#s{i+1}">{n}</a>' for i, n in enumerate(t["toc"]))
    kpi = "".join(f'<div class="kpi"><span class="v">{v}</span><span class="k">{k}</span></div>' for v, k in t["kpis"])
    meta = "".join(f'<dt>{k}</dt><dd>{v}</dd>' for k, v in t["meta"])
    langlinks = "".join(f'<a href="{href_to(l)}"{" class=" + chr(34) + "on" + chr(34) if l == lang else ""}>{n}</a>'
                        for l, n in (("ko", "KO"), ("en", "EN"), ("zh", "中文"), ("ja", "日本語")))
    s3r = rows_block(t["s3r"]); s9r = rows_block(t["s9r"]); s10r = rows_block(t["s10r"])
    s11r = rows_block(t["s11r"]); s12r = rows_block(t["s12r"])
    pros = lambda items: "".join(f"<li>{x}</li>" for x in items)
    s8t = t["s8t"]
    head = "".join(f"<th>{x}</th>" for x in s8t[0])
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in s8t[1:])
    srcs = "".join(f'<tr><td><b>{a}</b></td><td class="mono">{b}</td></tr>' for a, b in t["s15r"])
    frames = "".join(f'<figure><img src="{pre}assets/frames/{f}" alt="{ts}" loading="lazy">'
                     f'<figcaption><span class="t">{ts}</span>{cap}</figcaption></figure>'
                     for f, ts, cap in zip(FRAMES, FRAME_TS, FRAME_CAP[lang]))

    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t["title"]}</title>
<meta name="description" content="{t["lede"][:130]}">
<meta property="og:title" content="{t["title"]}">
<meta property="og:image" content="{pre}assets/frames/f380.jpg">
<link rel="stylesheet" href="{pre}styles.css">
<link rel="alternate" hreflang="ko" href="https://dogebi.github.io/multi-agent-3pc/">
<link rel="alternate" hreflang="en" href="https://dogebi.github.io/multi-agent-3pc/en/">
<link rel="alternate" hreflang="zh" href="https://dogebi.github.io/multi-agent-3pc/zh/">
<link rel="alternate" hreflang="ja" href="https://dogebi.github.io/multi-agent-3pc/ja/">
</head>
<body>
<div class="topbar"><div class="wrap">
  <span>{t["kicker"]}</span>
  <span class="right"><span class="langs">{langlinks}</span></span>
</div></div>

<header class="wrap hero">
  <div>
    <p class="kicker">{t["kicker"]}</p>
    <h1>{t["h1"][0]}<br>{t["h1"][1]}<br><em>{t["h1"][2]}</em></h1>
    <p class="lede">{t["lede"]}</p>
  </div>
  <dl class="hero-meta">{meta}</dl>
</header>

<div class="wrap shell">
<aside class="toc"><div class="toc-title">{t["toc_label"]}</div>{nav}</aside>
<main>

<section id="s1"><h2><span class="num">01</span>{t["s1"]}</h2>
  <div class="kpis">{kpi}</div><p>{t["s1p"]}</p></section>

<section id="s2"><h2><span class="num">02</span>{t["s2"]}</h2>
  <p>{t["s2p"]}</p><p class="small">{t["s2n"]}</p></section>

<section id="s3"><h2><span class="num">03</span>{t["s3"]}</h2>
  <p>{t["s3p"]}</p><div class="rows">{s3r}</div></section>

<section id="s4"><h2><span class="num">04</span>{t["s4"]}</h2>
  <p>{t["s4p"]}</p><ul class="obs">{pros(t["s4p2"])}</ul>
  <p class="note">{t["s4m"]}</p></section>

<section id="s5"><h2><span class="num">05</span>{t["s5"]}</h2>
  <p>{t["s5p"]}</p><ul class="obs">{pros(t["s5p2"])}</ul>
  <p class="note">{t["s5m"]}</p></section>

<section id="s6"><h2><span class="num">06</span>{t["s6"]}</h2>
  <p>{t["s6p"]}</p><ul class="obs">{pros(t["s6p2"])}</ul>
  <p class="note">{t["s6m"]}</p></section>

<section id="s7"><h2><span class="num">07</span>{t["s7"]}</h2>
  <figure class="chart"><img src="{pre}assets/svg/{lang}/mem.svg" alt="memory"></figure>
  <p class="small">{t["note"]}</p></section>

<section id="s8"><h2><span class="num">08</span>{t["s8"]}</h2>
  <p>{t["s8p"]}</p>
  <table class="plain spec"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></section>

<section id="s9"><h2><span class="num">09</span>{t["s9"]}</h2>
  <p>{t["s9p"]}</p><div class="rows">{s9r}</div>
  <p class="note">{t["s9n"]}</p></section>

<section id="s10"><h2><span class="num">10</span>{t["s10"]}</h2>
  <p>{t["s10p"]}</p><div class="rows">{s10r}</div></section>

<section id="s11"><h2><span class="num">11</span>{t["s11"]}</h2>
  <p>{t["s11p"]}</p><div class="rows">{s11r}</div></section>

<section id="s12"><h2><span class="num">12</span>{t["s12"]}</h2>
  <p>{t["s12p"]}</p><div class="rows">{s12r}</div></section>

<section id="s13"><h2><span class="num">13</span>{t["s13"]}</h2>
  <p>{t["s13p"]}</p>
  <div class="timeline">{''.join(f'<div class="seg"><span class="st">{ts}</span><span class="sl">{name}</span></div>' for (ts, _), name in zip(CHAPTERS, CHAP_T.get(lang, [c[1] for c in CHAPTERS])))}</div>
  <p class="small">{t["s13t"]}</p></section>

<section id="s14"><h2><span class="num">14</span>{t["s14"]}</h2>
  <p>{t["s14p"]}</p><div class="shot-gallery">{frames}</div></section>

<section id="s15"><h2><span class="num">15</span>{t["s15"]}</h2>
  <p>{t["s15p"]}</p><table class="plain"><tbody>{srcs}</tbody></table></section>

<p class="small note">{t["note"]}</p>
</main></div>

<footer><div class="wrap"><div>{t["foot"][0]}</div><div>{t["foot"][1]}</div></div></footer>
</body></html>
'''


def charts_spec():
    return {"tag": "YOUTUBE / 3-PC AGENTS", "charts": [{
        "id": "mem", "type": "bars",
        "title": {"ko": "메모리 사용량", "en": "Memory use", "zh": "内存占用", "ja": "メモリ使用量"},
        "sub": {"ko": "MB · 액티비티 모니터 메모리 열 · 동일 조건 아님",
                "en": "MB · Activity Monitor memory column · not a controlled test",
                "zh": "MB · 活动监视器内存列 · 非同等条件",
                "ja": "MB · アクティビティモニタのメモリ列 · 同一条件ではない"},
        "rows": [
            {"label": {"ko": "오르카 (Orca)", "en": "Orca", "zh": "Orca", "ja": "Orca"},
             "value": 540, "unit": "MB", "color": "red"},
            {"label": {"ko": "파세오 (Paseo)", "en": "Paseo", "zh": "Paseo", "ja": "Paseo"},
             "value": 875, "unit": "MB", "color": "amber"},
            {"label": {"ko": "허더 (Herdr) TUI", "en": "Herdr TUI", "zh": "Herdr TUI", "ja": "Herdr TUI"},
             "value": 70, "unit": "MB", "color": "teal"}],
        "scale": 900, "track": 820,
        "foot": {"ko": "영상 표기: 540 / 870 / 70 MB", "en": "video labels: 540 / 870 / 70 MB",
                 "zh": "片中标注：540 / 870 / 70 MB", "ja": "作中の表記：540 / 870 / 70 MB"}}]}


def main():
    spec = charts_spec()
    (ROOT / "charts.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
    for lang, t in T.items():
        d = ROOT if lang == "ko" else ROOT / lang
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(page(t), encoding="utf-8")
        print("wrote", d / "index.html")


if __name__ == "__main__":
    main()
