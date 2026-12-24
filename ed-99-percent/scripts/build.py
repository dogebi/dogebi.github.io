#!/usr/bin/env python3
"""ed-99-percent · 4-locale teardown page builder.

Run: python3 scripts/build.py
"""
import html
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OWNER = "dogebi"
SLUG = "ed-99-percent"
VIDEO_ID = "1nH2noX1-Zc"
DATE = "2026.12.24"
CHANNEL = "애드(ED)"
VIDEO_TITLE = "99%를 앞서갈 수 있음"
PUBLISHED = "2026.12.23"
DURATION = "4:26"
LANGS = ["ko", "en", "zh", "ja"]
LANG_LABEL = {"ko": "KO", "en": "EN", "zh": "中文", "ja": "日本語"}


def e(s):
    return html.escape(str(s), quote=False)


T = {}

T["ko"] = {
    "topbar": f"영상 해부 노트 / {DATE}",
    "kicker": "영상 해부 · 집중과 생산성",
    "h1a": "방해 요소를 지우면",
    "h1b": "99%를 앞선다는 말의",
    "h1em": "뇌과학적 근거",
    "lede": "앤드류 후버만이 팟캐스트에서 “지금처럼 성공하기 쉬운 시대는 없다, 사람들이 한시도 집중하지 못하기 때문”이라고 말했다. 영상은 그 주장을 ‘생각의 씨앗’과 ‘일의 골짜기’라는 두 그림으로 설명하고, 저자가 실제로 지키는 아침 3시간 규칙으로 마무리한다.",
    "meta_pub": "공개",
    "meta_dur": "길이",
    "meta_sub": "주제",
    "meta_subv": "집중 · 감각 차단 · 일의 골짜기",
    "toc_title": "목차",
    "toc": [
        ("s1", "한눈에"),
        ("s2", "누가 한 말인가"),
        ("s3", "생각은 씨앗에서 나온다"),
        ("s4", "책상에 앉기 직전이 문제다"),
        ("s5", "일의 골짜기"),
        ("s6", "아침 3시간 규칙"),
        ("s7", "왜 쉬는 시간이 핵심인가"),
        ("s8", "교차검증과 한계"),
        ("s9", "영상 해부"),
        ("s10", "전체 스크립트"),
    ],
    "s1_t": "한눈에",
    "s1_p": "주장은 단순하고, 근거는 두 단계다. 첫째 생각은 감각 입력 위에 쌓인다. 둘째 그래서 일하기 직전과 일하는 중의 감각을 차단하면 생각이 한곳으로 모인다. 네 수치가 요약이다.",
    "kpis": [
        ("99%", "방해 요소를 제거하고 집중하면 앞서갈 수 있다는 주장 (측정치 아님)"),
        ("3시간", "저자가 매일 아침 가장 중요한 일에 배치하는 시간"),
        ("0", "그 3시간 동안 허용하는 스마트폰 감각 입력"),
        ("1", "일의 골짜기 — 머릿속에 두는 단 하나의 작업 골짜기"),
    ],
    "s1_small": "수치는 영상 발화 인용이다. ‘99%’는 수사적 표현이며 실제 실험이나 표본이 제시되지는 않았다.",
    "s2_t": "누가 한 말인가",
    "s2_p1": "화자는 최근 앤드류 후버만 교수의 팟캐스트를 듣다가 이 대목을 발견했다고 말한다. 후버만이 크리스 윌리엄슨의 팟캐스트(Modern Wisdom)에 나와 한 발언이다. 화면에도 두 사람의 인터뷰 클립이 짧게 인용된다.",
    "s2_p2": "인용의 요지는 이렇다. “지금 시대에는 그 어느 때보다 성공하기가 쉽다. 지금 시대의 사람들은 한시도 집중하지 못하기 때문이다. 내가 방해 요소들을 제거하고 집중할 수만 있으면 대부분의 사람들을 앞서갈 수 있다.”",
    "s2_p3": "화자는 여기에 동의한다며 일상의 장면을 붙인다. 사람들이 시도 때도 없이 핸드폰으로 쇼츠와 릴스를 보고 문자를 본다. 그런 방해 요소를 제거하고 내 일에 집중하기만 해도 99%의 사람을 앞설 수 있다는 것이다.",
    "s2_note": "자동 자막은 이 이름을 ‘후버만’과 ‘후쿠만’으로 섞어 적는다. 본문은 ‘후버만’으로 통일했다.",
    "s3_t": "생각은 씨앗에서 나온다",
    "s3_p1": "후버만에 따르면 생각은 명사, 사물, 사건 같은 하나의 작은 씨앗에서 출발한다. 씨앗이 던져지면 뇌는 과거의 감각 경험을 자동으로 호출해 그 위에 겹겹이 쌓아 올린다. 화자는 이를 케이크를 레이어링하는 것에 비유한다.",
    "s3_p2": "그렇게 얹힌 감각 기억은 불씨에 연료를 붓듯 생각 자체를 계속 키우고 증폭시키는 성질이 있다고 한다.",
    "s3_cap": "그림 재구성 — 씨앗 하나 위에 관련 기억이 겹겹이 쌓인다",
    "s4_t": "책상에 앉기 직전이 문제다",
    "s4_p1": "문제는 책상에 앉기 직전이다. 스마트폰으로 수많은 감각 자극을 받으면, 공부나 일을 시작하기도 전에 그 자극에 감각 기억과 생각이 연쇄적으로 붙는다.",
    "s4_p2": "화자는 인간은 AI와 다르게 한 번에 배치 처리할 수 있는 감각에 제한이 있다고 말한다. 그래서 책을 펴고 일을 시작해도 뇌는 방금 전 들어온 감각 입력을 무의식적으로 계속 처리하며 기억을 덧붙이고, 결국 “어? 내가 뭐 하고 있었지?” 하며 집중을 놓치게 된다는 것이다.",
    "s4_p3": "그래서 후버만은 일하는 도중에 최대한 아무 감각도 받아들이지 않으려 한다고 화자는 전한다.",
    "s5_t": "일의 골짜기",
    "s5_p1": "일할 때 중간중간 쉬는 시간, 또는 일을 시작하기 전에 그냥 가만히 조용히 있는다. 아무 감각도 받아들이지 않는다. 그러면 모든 감각 기억과 생각이 그 일에만 붙는다. 후버만은 이를 ‘일의 골짜기’라고 부른다.",
    "s5_p2": "머릿속에 일이라는 골짜기가 단 하나만 있고, 무슨 생각을 하든 그 골짜기 안으로 들어가게 된다는 것이다. 여러 생각을 해도 그것들이 모두 일로 연결된다.",
    "s5_p3": "화자는 산책을 하다가 좋은 아이디어들이 서로 연결되며 “이 영상 만들면 쩔겠는데?” 같은 순간이 오는 것도, 하나의 몰입과 집중에서 생기는 현상이라고 말한다.",
    "s5_cap": "그림 재구성 — 여러 감각과 생각이 하나의 골짜기로 모인다",
    "s6_t": "아침 3시간 규칙",
    "s6_p1": "화자가 요즘 무조건 지키는 원칙은 이렇다. 아침 세 시간 동안 가장 중요한 일을 배치하고, 그 세 시간 동안은 핸드폰을 아예 갖고 다니지 않는다. 보통 카페에서 일하는데 애초에 핸드폰을 들고 나가지 않는다.",
    "s6_p2": "이유는 단순하다. “내가 가장 중요하다고 생각되는 일보다 더 중요한 건 하나도 없기” 때문이다. 모든 집중과 감각과 생각을 그 한 점에 몰입한다.",
    "s6_p3": "다만 노트북으로 다른 것을 볼 수 있다는 위험이 남는다. 그래서 뭘 하고 싶은 자극이 들 때마다 노트에 펜으로 끄적인다. 습관은 없애는 게 아니라 교체해야 한다는 것 — 화자는 《습관의 힘》의 내용을 근거로 든다.",
    "s6_cap": "그림 재구성 — 하루 24시간 중 아침 3시간을 가장 중요한 일에 고정",
    "s7_t": "왜 쉬는 시간이 핵심인가",
    "s7_p1": "화자는 “이것만으로도 대부분의 사람을 앞서갈 수 있다”고 본다. 대부분의 사람이 쉬는 시간마다 핸드폰을 켜고 쇼츠와 릴스를 보고 문자를 하기 때문에, 감각과 생각이 그 일들에 붙어 ‘일의 골짜기’가 형성되지 않는다는 설명이다.",
    "s7_p2": "추천은 극단이 아니다. 쇼츠를 영원히 안 보고 계속 끊을 수는 없으니, 가장 생산성이 있는 세 시간 동안만 가장 중요한 일을 배치하고 다른 모든 감각을 없애라는 것. 이 연습만으로도 대부분을 앞설 수 있다고 마무리한다.",
    "s7_cap": "그림 재구성 — 세 단계: 폰 두지 않기 · 자극을 노트로 교체 · 나머지 감각 차단",
    "s8_t": "교차검증과 한계",
    "s8_p": "영상이 밝힌 출처의 층위와, 페이지 작성 시 확인한 한계를 나눠 적는다.",
    "claims_th": ["항목", "출처 층위", "확인·한계"],
    "claims": [
        ("“성공하기 가장 쉬운 시대, 집중하면 99%를 앞선다”", "후버만의 팟캐스트 발언 인용", "수사적 표현. 측정·표본 없음"),
        ("생각은 씨앗 위에 감각 기억이 겹겹이 쌓이며 만들어진다", "후버만 설명 (화자 요약)", "비유적 모델. 논문·수치 인용 없음"),
        ("인간은 AI처럼 감각을 배치 처리하지 못한다", "화자의 비유", "비유. 실험 비교 아님"),
        ("일하는 중 감각 입력을 최소화해 ‘일의 골짜기’를 만든다", "후버만의 개인 운용 방식", "개인 경험에 기반한 습관. 대조군 없음"),
        ("아침 3시간 폰 없이 + 노트로 자극 교체", "화자의 개인 규칙", "저자 경험. 효과 측정 없음"),
        ("습관은 없애는 게 아니라 교체한다", "《습관의 힘》 인용", "서적 인용. 영상에 구체 수치는 없음"),
    ],
    "s8_note": "자동 자막은 ‘후버만’을 ‘후쿠만’으로 적기도 한다. 수치보다 개념 위주의 영상이라 화면 그래픽은 씨앗·골짜기·노트·시계 등 일러스트 중심이며 별도 표 데이터는 없다.",
    "s9_t": "영상 해부",
    "s9_p": "{ANATOMY_P}",
    "anatomy_th": ["항목", "값"],
    "anatomy_rows": "{ANATOMY_ROWS}",
    "s9_tl_h": "구간별 타임라인",
    "timeline": [
        ("00:00", "인트로 — “쇼츠를 끊으면 원하는 걸 잃을 수 있어요”"),
        ("00:15", "후버만 인용 — 성공하기 쉬운 시대, 집중하지 못하는 사람들"),
        ("01:00", "생각의 씨앗 — 과거 감각 경험이 레이어처럼 쌓이고 증폭된다"),
        ("01:45", "책상에 앉기 직전의 스마트폰, 배치 처리의 한계"),
        ("02:25", "일의 골짜기 — 감각을 받지 않고 한곳에 모으기"),
        ("03:00", "아침 세 시간 규칙 — 폰 없이, 노트로 자극 교체"),
        ("03:50", "쉬는 시간의 쇼츠 — 왜 그것이 골짜기를 깨는가"),
        ("04:10", "마무리 — 가장 생산적인 세 시간만 감각을 차단하라"),
    ],
    "s9_note": "{ANATOMY_NOTE}",
    "s10_t": "전체 스크립트",
    "s10_p": "자동 자막을 문단 단위로 정리한 원문(한국어)이다. 오인식이 있으니 본문과 대조해 읽으세요.",
    "script_sum": "스크립트 펼치기",
    "footer_a": "원본 영상",
    "footer_b": "영상 해부 · 정리",
    "footer_c": "수치는 영상 발화 인용이며 측정·검증하지 않았습니다. 자동 AI 생성 판별은 참고용입니다.",
    "rights": "이 페이지는 원본 영상의 발화와 구성을 요약한 2차 노트입니다. 모든 그림은 SVG로 다시 그린 재구성이며, 영상 프레임·인물 사진은 사용하지 않았습니다. 원 저작자가 원하면 즉시 내리겠습니다.",
}

T["en"] = {
    "topbar": f"Video teardown note / {DATE}",
    "kicker": "Video teardown · Focus and productivity",
    "h1a": "Remove the distractions",
    "h1b": "and you pass 99% — the",
    "h1em": "neuroscience behind the claim",
    "lede": "On a podcast Andrew Huberman said there has never been an easier time to succeed, because people cannot focus for a minute. The video unpacks that with two pictures — the seed of a thought and the 'work valley' — then closes with the three-morning-hour rule the narrator actually keeps.",
    "meta_pub": "Published",
    "meta_dur": "Length",
    "meta_sub": "Topics",
    "meta_subv": "Focus · sensory blocking · work valley",
    "toc_title": "Contents",
    "toc": [
        ("s1", "At a glance"),
        ("s2", "Who said it"),
        ("s3", "A thought starts as a seed"),
        ("s4", "The minute before the desk"),
        ("s5", "The work valley"),
        ("s6", "The three morning hours"),
        ("s7", "Why breaks matter"),
        ("s8", "Cross-checks and limits"),
        ("s9", "Anatomy"),
        ("s10", "Full script"),
    ],
    "s1_t": "At a glance",
    "s1_p": "One claim, two steps of reasoning. First, a thought is built on sensory input. Second, block that input before and during work and thought funnels into one place. Four figures summarise it.",
    "kpis": [
        ("99%", "Share of people you can pass by removing distractions and focusing (not a measurement)"),
        ("3 hours", "Morning block the narrator reserves for the most important work"),
        ("0", "Phone sensory input allowed during those three hours"),
        ("1", "Work valley — the single work groove kept in your head"),
    ],
    "s1_small": "Figures are quoted from the narration. '99%' is rhetorical; no experiment or sample is shown.",
    "s2_t": "Who said it",
    "s2_p1": "The narrator says he found this while listening to Andrew Huberman's podcast. Huberman was on Chris Williamson's Modern Wisdom, and a clip is shown briefly on screen.",
    "s2_p2": "The quote's gist: there has never been a time when success was easier, because people today cannot focus for a moment; if you remove distractions and focus, you can pass most people.",
    "s2_p3": "The narrator agrees and adds everyday scenes: people constantly watching shorts and reels and texting on the phone. Remove those distractions and focus on your work, he says, and you pass 99% of people.",
    "s2_note": "Auto-captions spell the name inconsistently; this page uses 'Huberman' throughout.",
    "s3_t": "A thought starts as a seed",
    "s3_p1": "According to Huberman, a thought starts from one small seed — a noun, object or event. Once the seed is thrown, the brain automatically recalls past sensory experience and layers it on top, like layering a cake.",
    "s3_p2": "Those layered sensory memories then act like fuel on an ember, amplifying and growing the thought itself.",
    "s3_cap": "Redrawn — one seed with related memories stacked on top",
    "s4_t": "The minute before the desk is the problem",
    "s4_p1": "The problem is the minute before you sit down. Open your phone first and a stream of sensory stimuli arrives; before the studying or the work has started, sensory memories and thoughts chain onto that input.",
    "s4_p2": "The narrator adds that humans, unlike AI, have a limited amount of sensation they can batch at once. So even with a book open, the brain keeps unconsciously processing the input that just came in and appending memories — until you ask 'wait, what was I doing?' and lose focus.",
    "s4_p3": "That is why Huberman reportedly tries to take in as little sensation as possible while working.",
    "s5_t": "The work valley",
    "s5_p1": "On breaks during work, or before starting, just stay still and quiet. Take in no sensation. Then every sensory memory and thought attaches only to the work. Huberman calls this the 'work valley'.",
    "s5_p2": "There is exactly one valley in the head, and whatever you think about falls into it — multiple thoughts all connect to the work.",
    "s5_p3": "The narrator says the good ideas that connect while walking, the 'this video would be amazing' moments, come from the same single-point immersion.",
    "s5_cap": "Redrawn — many senses and thoughts funnel into one valley",
    "s6_t": "The three morning hours",
    "s6_p1": "The narrator's rule: place your most important work in the first three morning hours, and do not carry a phone at all during them. He usually works in a café and simply leaves the phone at home.",
    "s6_p2": "The reason is plain: nothing is more important than the most important work. All focus, senses and thought go into that one point.",
    "s6_p3": "One risk remains — the laptop still shows things. So whenever an urge to look at something arrives, he scribbles in a notebook with a pen. Habits should be replaced, not removed; he cites The Power of Habit.",
    "s6_cap": "Redrawn — morning three hours pinned to the most important work of a 24-hour day",
    "s7_t": "Why breaks matter",
    "s7_p1": "The narrator believes this alone puts you ahead of most people. Most people open their phone on every break and watch shorts and reels and text, so their senses and thoughts attach to those instead and no work valley forms.",
    "s7_p2": "The recommendation is not extreme. You cannot quit shorts forever, so reserve the three most productive hours, put the most important work there and remove all other sensation — that practice alone, he closes, can put you ahead.",
    "s7_cap": "Redrawn — three steps: leave the phone · swap urges for a notebook · block the other senses",
    "s8_t": "Cross-checks and limits",
    "s8_p": "The source layers the video names, split from the limits noted while writing this page.",
    "claims_th": ["Item", "Source layer", "Check / limit"],
    "claims": [
        ("“Easiest time to succeed; focus and you pass 99%”", "quoted Huberman podcast remark", "Rhetorical; no measurement or sample"),
        ("Thought = a seed with sensory memories layered on it", "Huberman's account (narrator's summary)", "A metaphor; no paper or numbers cited"),
        ("Humans cannot batch senses like AI", "the narrator's analogy", "Analogy, not an experimental comparison"),
        ("Minimise sensory input to build a 'work valley'", "Huberman's personal practice", "Habit from personal experience; no control group"),
        ("Three morning hours without a phone + notebook swap", "the narrator's personal rule", "Author's experience; no measured effect"),
        ("Replace a habit, don't remove it", "quoted from The Power of Habit", "Book reference; no figures in the video"),
    ],
    "s8_note": "Auto-captions sometimes write the name as '후쿠만'. The video is concept-led: on-screen graphics are illustrations (seed, valley, notebook, clock), with no data tables.",
    "s9_t": "Anatomy",
    "s9_p": "{ANATOMY_P}",
    "anatomy_th": ["Item", "Value"],
    "anatomy_rows": "{ANATOMY_ROWS}",
    "s9_tl_h": "Timeline",
    "timeline": [
        ("00:00", "Cold open — “quit shorts and you may lose what you want”"),
        ("00:15", "The Huberman quote — easy era, unfocused people"),
        ("01:00", "Seed of thought — past senses layer up and amplify"),
        ("01:45", "Phone right before the desk, limits of batching"),
        ("02:25", "Work valley — take in no sensation, gather into one place"),
        ("03:00", "Three morning hours — no phone, notebook swap"),
        ("03:50", "Shorts on breaks — why that breaks the valley"),
        ("04:10", "Close — block sensation for the three most productive hours"),
    ],
    "s9_note": "{ANATOMY_NOTE}",
    "s10_t": "Full script",
    "s10_p": "The auto-caption, paragraph-split, in the original Korean. Mishearings exist; read it against the body.",
    "script_sum": "Show the script",
    "footer_a": "Source video",
    "footer_b": "Teardown · notes",
    "footer_c": "Figures are quoted from the narration and not measured or verified. Any AI-generation verdict is a hint only.",
    "rights": "This is a second-hand note summarising the source video's narration and layout. Every visual is an SVG redraw — no video frames and no photographs of people. The rights holder can ask for removal and it comes down immediately.",
}

T["zh"] = {
    "topbar": f"视频拆解笔记 / {DATE}",
    "kicker": "视频拆解 · 专注与生产力",
    "h1a": "去掉干扰源",
    "h1b": "就能超过 99%——这句话的",
    "h1em": "神经科学依据",
    "lede": "安德鲁·休伯曼在播客里说：现在是最容易成功的时代，因为人们一刻也专注不了。视频用两幅图讲清这句话——“想法的种子”和“工作的山谷”，最后落到作者实际遵守的早晨三小时规则。",
    "meta_pub": "发布",
    "meta_dur": "时长",
    "meta_sub": "主题",
    "meta_subv": "专注 · 感官屏蔽 · 工作山谷",
    "toc_title": "目录",
    "toc": [
        ("s1", "一眼看"),
        ("s2", "这句话出自谁"),
        ("s3", "想法从一颗种子开始"),
        ("s4", "问题在坐到桌前那一刻"),
        ("s5", "工作的山谷"),
        ("s6", "早晨三小时规则"),
        ("s7", "为什么休息时间是关键"),
        ("s8", "交叉核对与局限"),
        ("s9", "视频解剖"),
        ("s10", "完整文稿"),
    ],
    "s1_t": "一眼看",
    "s1_p": "一个主张，两步推理。第一，想法建立在感官输入之上。第二，在工作前和工作时屏蔽感官，想法就会汇聚到一处。四个数字概括。",
    "kpis": [
        ("99%", "排除干扰并专注就能超过的人的比例（非测量值）"),
        ("3 小时", "作者每天早晨留给最重要工作的时间"),
        ("0", "这三小时内允许的手机感官输入"),
        ("1", "工作的山谷——脑中唯一保留的工作沟槽"),
    ],
    "s1_small": "数字引自视频讲解。“99%”是修辞，没有给出实验或样本。",
    "s2_t": "这句话出自谁",
    "s2_p1": "作者说最近听安德鲁·休伯曼的播客时发现了这段话。休伯曼做客克里斯·威廉姆森的播客（Modern Wisdom），画面也短暂引用了访谈片段。",
    "s2_p2": "引文大意：现在比任何时代都更容易成功，因为今天的人一刻也不能专注；只要能去掉干扰并集中注意力，就能超过大多数人。",
    "s2_p3": "作者同意并补上日常场景：人们不分时候地刷短视频、看 reels、发消息。去掉这些干扰、专注自己的事，就能超过 99% 的人。",
    "s2_note": "自动字幕对这个名字的写法不一致；本页统一用“休伯曼”。",
    "s3_t": "想法从一颗种子开始",
    "s3_p1": "按休伯曼的说法，想法始于一个很小的种子——一个名词、物件或事件。种子抛出后，大脑会自动调出过去的感官经验，一层层叠在上面，就像给蛋糕分层。",
    "s3_p2": "叠上的感官记忆像往火苗上添柴，让想法本身不断变大、被放大。",
    "s3_cap": "画面重绘——一颗种子之上层层叠着相关记忆",
    "s4_t": "问题在坐到桌前那一刻",
    "s4_p1": "问题在于坐到桌子前的那一小会儿。先刷手机，就会收到大量感官刺激；学习和工作还没开始，感官记忆和想法已经成串地挂在这些刺激上了。",
    "s4_p2": "作者说，人与 AI 不同，一次能批处理的感觉有限。所以就算翻开书开始做事，大脑仍在无意识地处理刚进来的感官输入并追加记忆，最后“咦，我刚才在做什么？”地失去专注。",
    "s4_p3": "所以休伯曼在工作过程中尽量不接受任何感官输入。",
    "s5_t": "工作的山谷",
    "s5_p1": "工作间隙休息，或者开工之前，就那样安静地待着，不接受任何感官。这样所有感官记忆和想法都只挂在工作上。休伯曼把它叫做“工作的山谷”。",
    "s5_p2": "脑子里只有一个山谷，无论想什么都会掉进那个山谷——多个想法都与工作连在一起。",
    "s5_p3": "作者说，散步时好点子彼此连上、“这个视频做出来一定炸”的瞬间，也是来自同一个单点沉浸。",
    "s5_cap": "画面重绘——许多感官与想法汇入同一个山谷",
    "s6_t": "早晨三小时规则",
    "s6_p1": "作者最近必守的原则：把最重要的工作放在早晨三小时，这三小时里干脆不带手机。他通常在咖啡馆工作，出门就不带手机。",
    "s6_p2": "理由很简单：“没有什么比我认为最重要的那件事更重要。”所有专注、感官和想法都投到一个点上。",
    "s6_p3": "剩下的风险是笔记本仍能看到别的东西。所以每当想看点什么，他就用笔在本子上随手写。习惯不是消除而是替换——作者引用《习惯的力量》。",
    "s6_cap": "画面重绘——24 小时中把早晨三小时固定给最重要的工作",
    "s7_t": "为什么休息时间是关键",
    "s7_p1": "作者认为“只做到这一点就能超过大多数人”。因为大多数人在每个休息时间都打开手机刷短视频、看 reels、发消息，感官和想法就挂在了那些事上，“工作的山谷”形成不了。",
    "s7_p2": "建议并不极端：不可能永远不看短视频，所以只在最有生产力的三小时把最重要的工作放进去，并去掉其他所有感官。练这个，就足以超过大多数人。",
    "s7_cap": "画面重绘——三步：不带手机 · 用本子替换冲动 · 屏蔽其余感官",
    "s8_t": "交叉核对与局限",
    "s8_p": "把视频交代的来源层级，与写页面时记下的局限分开列出。",
    "claims_th": ["项目", "来源层级", "核对·局限"],
    "claims": [
        ("“最容易成功的时代，专注就能超过 99%”", "引用休伯曼播客发言", "修辞表达，没有测量或样本"),
        ("想法是种子，上面层层叠着感官记忆", "休伯曼的解释（作者概括）", "比喻模型，未引用论文或数据"),
        ("人无法像 AI 那样批处理感官", "作者的类比", "类比，并非实验比较"),
        ("工作时不接受感官输入以形成“工作的山谷”", "休伯曼的个人做法", "个人经验习惯，无对照组"),
        ("早晨三小时不带手机 + 用本子替换冲动", "作者的个人规则", "作者经验，未测量效果"),
        ("习惯不是消除而是替换", "引用《习惯的力量》", "书籍引用，视频未给具体数字"),
    ],
    "s8_note": "自动字幕有时把名字写成“후쿠만”。视频以概念为主：屏幕图形是种子、山谷、本子、时钟等插画，没有数据表。",
    "s9_t": "视频解剖",
    "s9_p": "{ANATOMY_P}",
    "anatomy_th": ["项目", "数值"],
    "anatomy_rows": "{ANATOMY_ROWS}",
    "s9_tl_h": "分段年表",
    "timeline": [
        ("00:00", "开场——「戒掉短视频可能会失去你想要的」"),
        ("00:15", "休伯曼引文——最容易成功的时代，无法专注的人"),
        ("01:00", "想法的种子——过去的感官层层叠加并被放大"),
        ("01:45", "坐到桌前那一刻的手机，批处理的极限"),
        ("02:25", "工作的山谷——不接受感官，汇聚到一处"),
        ("03:00", "早晨三小时——不带手机、本子替换"),
        ("03:50", "休息时间的短视频——为什么它会打破山谷"),
        ("04:10", "收尾——只在最有生产力的三小时屏蔽感官"),
    ],
    "s9_note": "{ANATOMY_NOTE}",
    "s10_t": "完整文稿",
    "s10_p": "按段落整理的自动字幕原文（韩语）。存在误听，请对照正文阅读。",
    "script_sum": "展开文稿",
    "footer_a": "原视频",
    "footer_b": "拆解 · 整理",
    "footer_c": "数字引自视频讲解，未做测量或验证。AI 生成判定仅为自动估算，供参考。",
    "rights": "本页是概括原视频讲述与结构的二次笔记。所有图像均为 SVG 重绘，未使用视频帧或人物照片。原作者如需下架，立即撤下。",
}

T["ja"] = {
    "topbar": f"動画解体ノート / {DATE}",
    "kicker": "動画解体 · 集中と生産性",
    "h1a": "邪魔なものを消せば",
    "h1b": "99% を追い越せるという言葉の",
    "h1em": "脳科学の根拠",
    "lede": "アンドリュー・フーバーマンはポッドキャストで「これほど成功しやすい時代はない、人は一瞬も集中できないからだ」と語った。動画はその主張を「思考の種」と「仕事の谷」という二枚の図で説明し、話し手が実際に守っている朝の三時間ルールで締める。",
    "meta_pub": "公開",
    "meta_dur": "長さ",
    "meta_sub": "テーマ",
    "meta_subv": "集中 · 感覚遮断 · 仕事の谷",
    "toc_title": "目次",
    "toc": [
        ("s1", "ひと目で"),
        ("s2", "誰の言葉か"),
        ("s3", "思考は種から始まる"),
        ("s4", "机に座る直前が問題"),
        ("s5", "仕事の谷"),
        ("s6", "朝の三時間ルール"),
        ("s7", "休憩が要な理由"),
        ("s8", "照合と限界"),
        ("s9", "動画の解剖"),
        ("s10", "全文スクリプト"),
    ],
    "s1_t": "ひと目で",
    "s1_p": "主張は一つ、根拠は二段。第一に思考は感覚入力の上に積まれる。第二に仕事の前と最中の感覚を遮断すれば思考は一か所に集まる。四つの数字で要約する。",
    "kpis": [
        ("99%", "邪魔を除いて集中すれば追い越せる割合（測定値ではない）"),
        ("3 時間", "話し手が毎朝もっとも重要な仕事に置く時間"),
        ("0", "その三時間に許されるスマホの感覚入力"),
        ("1", "仕事の谷——頭の中に置く唯一の作業の溝"),
    ],
    "s1_small": "数値は発話からの引用。「99%」は修辞で、実験や標本は示されていない。",
    "s2_t": "誰の言葉か",
    "s2_p1": "話し手はアンドリュー・フーバーマンのポッドキャストを聞いていてこの箇所を見つけたと言う。フーバーマンがクリス・ウィリアムソンのポッドキャスト（Modern Wisdom）に出た際の発言だ。画面にもインタビューのクリップが短く引用される。",
    "s2_p2": "引用の要点：今ほど成功しやすい時代はない。今の人は一瞬も集中できないからだ。邪魔なものを取り除いて集中さえできれば、ほとんどの人を追い越せる。",
    "s2_p3": "話し手は同意し、日常の場面を添える。人々は四六時中スマホでショートやリールを見てメッセージを打っている。その邪魔を除いて自分の仕事に集中すれば 99% の人を追い越せる、という。",
    "s2_note": "自動字幕はこの名前の表記が揺れる。本ページは「フーバーマン」で統一した。",
    "s3_t": "思考は種から始まる",
    "s3_p1": "フーバーマンによれば、思考は名詞・物・出来事といった小さな種から始まる。種が投げ込まれると脳は過去の感覚経験を自動で呼び出し、その上に幾重にも積み上げる。話し手はケーキをレイヤーするのに例える。",
    "s3_p2": "そうして積まれた感覚記憶は、火に燃料を注ぐように思考そのものを増幅させる性質があるという。",
    "s3_cap": "図の再構成 — 一つの種の上に関連する記憶が幾重にも重なる",
    "s4_t": "机に座る直前が問題",
    "s4_p1": "問題は机に座る直前だ。スマホで多くの感覚刺激を受けると、勉強や仕事を始める前にその刺激へ感覚記憶と思考が連鎖してくっつく。",
    "s4_p2": "話し手は、人間は AI と違って一度にまとめて処理できる感覚に限界があると述べる。だから本を開いて仕事を始めても、脳は直前に入った感覚入力を無意識に処理し続けて記憶を足し、「あれ、何をしていたっけ」と集中を失う。",
    "s4_p3": "それゆえフーバーマンは仕事中、できるだけ感覚を受け入れないようにしていると話し手は伝える。",
    "s5_t": "仕事の谷",
    "s5_p1": "仕事の合間の休憩、あるいは始める前に、ただ静かにじっとしている。何の感覚も受け入れない。すると感覚記憶も思考もその仕事にだけくっつく。フーバーマンはこれを「仕事の谷」と呼ぶ。",
    "s5_p2": "頭の中に仕事という谷がただ一つあり、何を考えてもその谷に入る——複数の思考もすべて仕事につながる。",
    "s5_p3": "散歩中に良いアイデアがつながり「この動画は最高になる」と思う瞬間も、同じ一点への没入から生まれるものだと話し手は言う。",
    "s5_cap": "図の再構成 — 多くの感覚と思考が一つの谷へ集まる",
    "s6_t": "朝の三時間ルール",
    "s6_p1": "話し手が必ず守る原則：朝の三時間に最も重要な仕事を置き、その間はスマホを一切持ち歩かない。普段はカフェで働くが、最初からスマホを持って出ない。",
    "s6_p2": "理由は単純だ。もっとも重要だと思う仕事より大事なものは何もない。集中も感覚も思考もその一点に注ぐ。",
    "s6_p3": "残る危険はノート PC で別のものを見られること。何か見たくなったらペンでノートに書きなぐる。習慣はなくすのではなく置き換える——話し手は『習慣の力』を根拠に挙げる。",
    "s6_cap": "図の再構成 — 24 時間のうち朝の三時間を最重要の仕事に固定",
    "s7_t": "休憩が要な理由",
    "s7_p1": "話し手は「これだけでも大半の人を追い越せる」と見る。大半の人は休憩のたびにスマホを開けてショートやリールを見てメッセージを打つので、感覚と思考がそちらにつき、「仕事の谷」ができないという説明だ。",
    "s7_p2": "提案は極端ではない。ショートを永遠に見ないことはできないから、いちばん生産性の高い三時間だけ最重要の仕事を置き、他のすべての感覚を消す。この練習だけで大半を追い越せる、と締める。",
    "s7_cap": "図の再構成 — 三段階：スマホを持たない・衝動をノートに置き換える・他の感覚を遮断",
    "s8_t": "照合と限界",
    "s8_p": "動画が示した出所の層と、ページ制作時に記した限界を分けて記す。",
    "claims_th": ["項目", "出所の層", "確認・限界"],
    "claims": [
        ("「最も成功しやすい時代、集中すれば 99% を追い越す」", "フーバーマンのポッドキャスト発言の引用", "修辞表現。測定・標本なし"),
        ("思考は種の上に感覚記憶が重なってできる", "フーバーマンの説明（話し手の要約）", "比喩的モデル。論文や数値の引用なし"),
        ("人間は AI のように感覚をまとめて処理できない", "話し手の比喩", "比喩。実験比較ではない"),
        ("仕事中は感覚入力を最小化して「仕事の谷」を作る", "フーバーマンの個人的な実践", "個人経験の習慣。対照群なし"),
        ("朝の三時間スマホなし＋ノートで衝動を置換", "話し手の個人的ルール", "本人の経験。効果の測定なし"),
        ("習慣はなくすのでなく置き換える", "『習慣の力』からの引用", "書籍引用。動画に具体数値なし"),
    ],
    "s8_note": "自動字幕は名前を「후쿠만」と書くこともある。動画は概念中心で、画面は種・谷・ノート・時計などのイラストが中心、データ表はない。",
    "s9_t": "動画の解剖",
    "s9_p": "{ANATOMY_P}",
    "anatomy_th": ["項目", "値"],
    "anatomy_rows": "{ANATOMY_ROWS}",
    "s9_tl_h": "区間タイムライン",
    "timeline": [
        ("00:00", "導入 — 「ショートを断つと欲しいものを失うかも」"),
        ("00:15", "フーバーマンの引用 — 成功しやすい時代、集中できない人々"),
        ("01:00", "思考の種 — 過去の感覚が層になり増幅する"),
        ("01:45", "机に座る直前のスマホ、まとめて処理する限界"),
        ("02:25", "仕事の谷 — 感覚を受けず一か所に集める"),
        ("03:00", "朝の三時間 — スマホなし、ノートで置換"),
        ("03:50", "休憩のショート — なぜ谷が壊れるか"),
        ("04:10", "締め — 最も生産性の高い三時間だけ感覚を遮断"),
    ],
    "s9_note": "{ANATOMY_NOTE}",
    "s10_t": "全文スクリプト",
    "s10_p": "自動字幕を段落ごとに整理した原文（韓国語）。誤認識があるので本文と照らして読んでください。",
    "script_sum": "スクリプトを開く",
    "footer_a": "元動画",
    "footer_b": "動画解体 · 整理",
    "footer_c": "数値は発話の引用で、測定・検証していません。AI 生成判定は自動推定で参考程度です。",
    "rights": "本ページは元動画の発話と構成を要約した二次ノートです。画像はすべて SVG で描き直した再構成で、動画フレームや人物写真は使っていません。権利者の申し出があれば即時に取下げます。",
}


# ------------------------------------------------------------------- SVG ---

def _svg(w, h, title, body):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{e(title)}" '
            f'xmlns="http://www.w3.org/2000/svg" font-family="system-ui, sans-serif">' + body + '</svg>')


def svg_seed(lang):
    L = {
        "ko": ("생각의 씨앗 위에 기억 레이어가 쌓인다", ["씨앗 (명사 · 사물 · 사건)", "과거 감각 경험", "겹겹이 쌓인 기억", "증폭되는 생각"], "불씨에 연료처럼"),
        "en": ("Memories layer on top of the seed of a thought", ["seed (noun · object · event)", "past sensory experience", "layers of memory", "amplified thought"], "like fuel on an ember"),
        "zh": ("记忆层层叠在想法的种子上", ["种子（名词·物件·事件）", "过去的感官经验", "层层叠加的记忆", "被放大的想法"], "像往火苗上添柴"),
        "ja": ("思考の種の上に記憶が積み重なる", ["種（名詞・物・出来事）", "過去の感覚経験", "積み重なる記憶", "増幅する思考"], "火に燃料を注ぐように"),
    }[lang]
    title, labels, foot = L
    W, H = 760, 300
    p = [f'<text x="24" y="30" font-size="15" fill="var(--ink-3)">{e(title)}</text>']
    # stack: 3 layers over a seed dot
    cx = 200
    p.append(f'<circle cx="{cx}" cy="250" r="16" fill="var(--accent-2)"/>')
    p.append(f'<text x="{cx}" y="286" font-size="12" text-anchor="middle" fill="var(--ink)">{e(labels[0])}</text>')
    for i, lab in enumerate(labels[1:3]):
        y = 200 - i * 52
        p.append(f'<rect x="{cx-92}" y="{y}" width="184" height="36" rx="6" fill="var(--paper-2)" stroke="var(--rule)"/>')
        p.append(f'<text x="{cx}" y="{y+23}" font-size="13" text-anchor="middle" fill="var(--ink)">{e(lab)}</text>')
    p.append(f'<rect x="{cx-92}" y="82" width="184" height="36" rx="6" fill="var(--accent)"/>')
    p.append(f'<text x="{cx}" y="105" font-size="13" text-anchor="middle" fill="var(--paper)">{e(labels[3])}</text>')
    # right column notes
    p.append(f'<line x1="380" y1="60" x2="380" y2="250" stroke="var(--rule)"/>')
    p.append(f'<text x="410" y="130" font-size="14" fill="var(--ink)">{e(foot)}</text>')
    return _svg(W, H, title, "".join(p))


def svg_valley(lang):
    L = {
        "ko": ("일의 골짜기 — 들어오는 감각이 하나로 모인다", ["오늘의 잡생각", "쇼츠 · 릴스", "메시지", "일의 골짜기"], "하나만 남기면 모든 생각이 그리로"),
        "en": ("The work valley — incoming sensation gathers into one place", ["stray thoughts", "shorts · reels", "messages", "the work valley"], "leave one, and every thought goes there"),
        "zh": ("工作的山谷——进来的感官汇到一处", ["杂念", "短视频 · reels", "消息", "工作的山谷"], "只留一个，所有想法都流向那里"),
        "ja": ("仕事の谷 — 入ってくる感覚が一つに集まる", ["雑念", "ショート · リール", "メッセージ", "仕事の谷"], "一つだけ残せば思考はみなそこへ"),
    }[lang]
    title, inputs, foot = L
    W, H = 760, 280
    p = [f'<text x="24" y="30" font-size="15" fill="var(--ink-3)">{e(title)}</text>']
    for i, lab in enumerate(inputs[:3]):
        y = 70 + i * 54
        p.append(f'<rect x="24" y="{y}" width="150" height="34" rx="6" fill="var(--paper-2)" stroke="var(--rule)"/>')
        p.append(f'<text x="99" y="{y+22}" font-size="12" text-anchor="middle" fill="var(--ink)">{e(lab)}</text>')
        p.append(f'<path d="M176 {y+17} C 260 {y+17}, 300 140, 360 140" fill="none" stroke="var(--rule)" stroke-width="2" stroke-dasharray="4 4"/>')
    p.append(f'<path d="M360 90 L520 60 L520 220 L360 190 Z" fill="var(--track)" stroke="var(--rule)"/>')
    p.append(f'<ellipse cx="520" cy="140" rx="56" ry="80" fill="var(--accent)" opacity="0.85"/>')
    p.append(f'<text x="520" y="146" font-size="13" text-anchor="middle" fill="var(--paper)">{e(inputs[3])}</text>')
    p.append(f'<text x="24" y="{H-20}" font-size="13" fill="var(--ink-3)">{e(foot)}</text>')
    return _svg(W, H, title, "".join(p))


def svg_clock(lang):
    L = {
        "ko": ("아침 3시간 — 가장 중요한 일에 고정", "3h", "가장 중요한 일", "나머지 21시간"),
        "en": ("Morning three hours — pinned to the most important work", "3h", "most important work", "the other 21 hours"),
        "zh": ("早晨三小时——固定给最重要的工作", "3h", "最重要的工作", "其余 21 小时"),
        "ja": ("朝の三時間 — 最重要の仕事に固定", "3h", "最重要の仕事", "残り 21 時間"),
    }[lang]
    title, big, a, b = L
    W, H = 760, 260
    cx, cy, r = 170, 130, 80
    import math
    p = [f'<text x="24" y="30" font-size="15" fill="var(--ink-3)">{e(title)}</text>']
    # 3 of 24 hours = 45 degrees
    ang = math.radians(45)
    x1, y1 = cx, cy - r
    x2, y2 = cx + r * math.sin(ang), cy - r * math.cos(ang)
    p.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="var(--track)"/>')
    p.append(f'<path d="M{cx} {cy} L{x1} {y1} A {r} {r} 0 0 1 {x2:.1f} {y2:.1f} Z" fill="var(--accent)"/>')
    p.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="var(--rule)"/>')
    p.append(f'<text x="360" y="110" font-size="44" font-weight="700" fill="var(--ink)">{e(big)}</text>')
    p.append(f'<text x="360" y="140" font-size="14" fill="var(--accent)">{e(a)}</text>')
    p.append(f'<text x="360" y="170" font-size="13" fill="var(--ink-3)">{e(b)}</text>')
    return _svg(W, H, title, "".join(p))


def svg_steps(lang):
    L = {
        "ko": ("세 시간 동안의 세 단계", ["폰을 두고 나온다", "자극이 오면 노트에 끄적", "나머지 감각 차단"], "습관은 없애는 게 아니라 교체"),
        "en": ("Three steps for the three hours", ["leave the phone behind", "scribble the urge in a notebook", "block the other senses"], "replace the habit, don't remove it"),
        "zh": ("三小时里的三步", ["把手机留在家里", "冲动来了就在本子上写", "屏蔽其余感官"], "习惯不是消除而是替换"),
        "ja": ("三時間のための三段階", ["スマホを置いて出る", "衝動が来たらノートに書きなぐる", "他の感覚を遮断"], "習慣はなくすのでなく置き換える"),
    }[lang]
    title, steps, foot = L
    W, H = 760, 200
    p = [f'<text x="24" y="30" font-size="15" fill="var(--ink-3)">{e(title)}</text>']
    for i, s in enumerate(steps):
        x = 24 + i * 244
        p.append(f'<rect x="{x}" y="56" width="224" height="84" rx="8" fill="var(--paper-2)" stroke="var(--rule)"/>')
        p.append(f'<circle cx="{x+26}" cy="82" r="14" fill="var(--accent)"/>')
        p.append(f'<text x="{x+26}" y="87" font-size="12" text-anchor="middle" fill="var(--paper)">{i+1}</text>')
        p.append(f'<text x="{x+50}" y="88" font-size="13" fill="var(--ink)">{e(s)}</text>')
    p.append(f'<text x="{W-24}" y="{H-20}" font-size="13" text-anchor="end" fill="var(--accent-2)">{e(foot)}</text>')
    return _svg(W, H, title, "".join(p))


CHARTS = {"seed": svg_seed, "valley": svg_valley, "clock": svg_clock, "steps": svg_steps}


def page(lang, paras, anatomy):
    t = T[lang]
    pre = "" if lang == "ko" else "../"
    home = f"https://{OWNER}.github.io/{SLUG}/"
    sw = []
    for l in LANGS:
        if l == lang:
            href = ""
        elif lang == "ko":
            href = f"{l}/"
        elif l == "ko":
            href = "../"
        else:
            href = f"../{l}/"
        sw.append(f'<a class="{"on" if l == lang else ""}" href="{href}">{LANG_LABEL[l]}</a>')
    sw_html = "".join(sw)
    toc = "".join(f'<a href="#{i}">{e(lab)}</a>' for i, lab in t["toc"])
    kpis = "".join(f'<div class="kpi"><span class="v">{e(v)}</span><span class="k">{e(k)}</span></div>' for v, k in t["kpis"])
    claims_th = "".join(f'<th>{e(x)}</th>' for x in t["claims_th"])
    claims = "".join(f'<tr><td>{e(a)}</td><td>{e(b)}</td><td>{e(c)}</td></tr>' for a, b, c in t["claims"])
    anat_th = "".join(f'<th>{e(x)}</th>' for x in t["anatomy_th"])
    anat_rows = "".join(f'<tr><td>{e(a)}</td><td>{e(b)}</td></tr>' for a, b in anatomy["rows"][lang])
    tl = "".join(
        f'<div class="tl-row"><span class="tl-time">{e(a)}</span><div><div class="tl-title">{e(b)}</div></div></div>'
        for a, b in t["timeline"])
    script = "".join(f'<p>{e(x)}</p>' for x in paras)
    charts = {k: fn(lang) for k, fn in CHARTS.items()}
    s9_p = t["s9_p"].replace("{ANATOMY_P}", e(anatomy["p"][lang]))
    s9_note = t["s9_note"].replace("{ANATOMY_NOTE}", e(anatomy["note"][lang]))

    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t['h1a'])} — {e(t['h1em'])} · {e(VIDEO_TITLE)}</title>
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
      <dt>{e(t['meta_pub'])}</dt><dd>{PUBLISHED} · {e(t['meta_dur'])} {DURATION}</dd>
      <dt>{e(t['meta_sub'])}</dt><dd>{e(t['meta_subv'])}</dd>
      <dt>src</dt><dd>{e(CHANNEL)}<br>「{e(VIDEO_TITLE)}」</dd>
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
  <p>{e(t['s2_p1'])}</p>
  <p>{e(t['s2_p2'])}</p>
  <p>{e(t['s2_p3'])}</p>
  <p class="note">{e(t['s2_note'])}</p>
</section>

<section id="s3">
  <h2><span class="num">03</span>{e(t['s3_t'])}</h2>
  <p>{e(t['s3_p1'])}</p>
  <p>{e(t['s3_p2'])}</p>
  <div class="chartwrap">{charts['seed']}<p class="chartcap">{e(t['s3_cap'])}</p></div>
</section>

<section id="s4">
  <h2><span class="num">04</span>{e(t['s4_t'])}</h2>
  <p>{e(t['s4_p1'])}</p>
  <p>{e(t['s4_p2'])}</p>
  <p>{e(t['s4_p3'])}</p>
</section>

<section id="s5">
  <h2><span class="num">05</span>{e(t['s5_t'])}</h2>
  <p>{e(t['s5_p1'])}</p>
  <p>{e(t['s5_p2'])}</p>
  <div class="chartwrap">{charts['valley']}<p class="chartcap">{e(t['s5_cap'])}</p></div>
  <p>{e(t['s5_p3'])}</p>
</section>

<section id="s6">
  <h2><span class="num">06</span>{e(t['s6_t'])}</h2>
  <p>{e(t['s6_p1'])}</p>
  <p>{e(t['s6_p2'])}</p>
  <div class="chartwrap">{charts['clock']}<p class="chartcap">{e(t['s6_cap'])}</p></div>
  <p>{e(t['s6_p3'])}</p>
</section>

<section id="s7">
  <h2><span class="num">07</span>{e(t['s7_t'])}</h2>
  <p>{e(t['s7_p1'])}</p>
  <p>{e(t['s7_p2'])}</p>
  <div class="chartwrap">{charts['steps']}<p class="chartcap">{e(t['s7_cap'])}</p></div>
</section>

<section id="s8">
  <h2><span class="num">08</span>{e(t['s8_t'])}</h2>
  <p>{e(t['s8_p'])}</p>
  <div class="tablewrap"><table>
    <thead><tr>{claims_th}</tr></thead>
    <tbody>{claims}</tbody>
  </table></div>
  <p class="small">{e(t['s8_note'])}</p>
</section>

<section id="s9">
  <h2><span class="num">09</span>{e(t['s9_t'])}</h2>
  <p>{s9_p}</p>
  <div class="tablewrap"><table>
    <thead><tr>{anat_th}</tr></thead>
    <tbody>{anat_rows}</tbody>
  </table></div>
  <h3>{e(t['s9_tl_h'])}</h3>
  <div class="timeline">{tl}</div>
  <p class="small">{s9_note}</p>
</section>

<section id="s10">
  <h2><span class="num">10</span>{e(t['s10_t'])}</h2>
  <p>{e(t['s10_p'])}</p>
  <details class="script">
    <summary>{e(t['script_sum'])}</summary>
    <div id="scriptBody">{script}</div>
  </details>
</section>

</main>
</div>
</div>

<footer>
  <div class="wrap">
    <div>{e(t['footer_a'])}: <a href="https://youtu.be/{VIDEO_ID}" target="_blank" rel="noopener">{e(CHANNEL)}</a><br>
      {e(t['footer_b'])}: {OWNER} · {DATE}</div>
    <div>{e(t['footer_c'])}<br>{e(t['rights'])}</div>
  </div>
</footer>

<script src="{pre}theme.js" defer></script>
</body>
</html>
"""


def main():
    tr = (ROOT / "transcript.js").read_text(encoding="utf-8")
    paras = json.loads(tr[tr.index("["): tr.rindex("]") + 1])
    anatomy = json.loads((ROOT / "scripts" / "anatomy.json").read_text(encoding="utf-8"))
    for lang in LANGS:
        out = ROOT / ("index.html" if lang == "ko" else f"{lang}/index.html")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(lang, paras, anatomy), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
