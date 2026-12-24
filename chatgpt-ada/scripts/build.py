#!/usr/bin/env python3
"""chatgpt-ada · 4-locale teardown page builder.

One dict holds every sentence (ko/en/zh/ja); one function emits all four
index.html files plus inline SVG charts. Run: python3 scripts/build.py
"""
import html
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OWNER = "dogebi"
SLUG = "chatgpt-ada"
VIDEO_ID = "-Lv44FP56dI"
DATE = "2026.12.24"
CHANNEL = "스마트대디_SmartDaddy"
VIDEO_TITLE = "AI 계급 사회의 시작.. 수천억 줘도 못쓰는 챗GPT ADA"
PUBLISHED = "2026.12.23"
DURATION = "6:26"

LANGS = ["ko", "en", "zh", "ja"]
LANG_LABEL = {"ko": "KO", "en": "EN", "zh": "中文", "ja": "日本語"}

def e(s):
    return html.escape(str(s), quote=False)

T = {}

T["ko"] = {
    "topbar": f"영상 해부 노트 / {DATE}",
    "kicker": "영상 해부 · AI 산업",
    "h1a": "수천억을 줘도",
    "h1b": "구독으로는 못 쓰는 모델,",
    "h1em": "AI 계급 사회",
    "lede": "오픈AI가 추론 모델 ‘GPT-에이다(ADA)’를 공개했다. 최고 요금제를 써도 고를 수 없고, 기업이 초대받아야 들어가는 ‘보이저’ 프로그램의 첫 모델이다. 영상은 에이다가 만든 게임·CPU 설계·3D 자산을 보여준 뒤, 소비자와 기업 사이의 격차가 어떻게 계급이 되는지 따라간다.",
    "meta_src": "원본",
    "meta_pub": "공개",
    "meta_dur": "길이",
    "meta_sub": "주제",
    "meta_subv": "GPT-ADA · Voyager · 기업 전용 모델",
    "toc_title": "목차",
    "toc": [
        ("s1", "한눈에"),
        ("s2", "무슨 일이 일어났나"),
        ("s3", "게임: 크리터스"),
        ("s4", "칩 설계: 100 → 500"),
        ("s5", "3D 자산: 4시간"),
        ("s6", "보이저의 문"),
        ("s7", "3개월 시나리오"),
        ("s8", "소비자의 격차"),
        ("s9", "교차검증과 한계"),
        ("s10", "영상 해부"),
        ("s11", "전체 스크립트"),
    ],
    "s1_t": "한눈에",
    "s1_p": "영상의 주장은 한 문장으로 줄어든다. 최상위 모델은 이제 ‘돈을 내면 누구나 쓰는 것’이 아니라 ‘초대받은 소수만 먼저 쓰는 것’이라는 주장이다. 근거로 제시된 네 수치를 먼저 본다.",
    "kpis": [
        ("100 → 500", "기준 설계 대비 에이다 CPU 설계 (추정치)"),
        ("4시간", "오리 3D 자산 하나를 만들고 움직이기까지 (아티스트 한 달 → 4시간)"),
        ("$100M+", "액시오스가 보도한 미공개 모델 협상 금액 (보이저 가격 아님)"),
        ("6개월~1년", "소비자가 최신 모델을 받기까지 벌어질 수 있는 격차 (영상 전망)"),
    ],
    "s1_small": "수치는 모두 영상 내 발화·화면 그래픽 인용이다. 시뮬레이션 값과 보도 값은 아래 교차검증 절에 따로 표기했다.",
    "s2_t": "무슨 일이 일어났나",
    "s2_p1": "영상은 지금까지의 AI 요금제를 3만 원·10만 원·30만 원 세 장의 카드로 요약한다. “돈만 내면 누구나 쓸 수 있었다”는 것. 그다음 화면에 ‘AI 계급 사회’라는 제목이 걸린다.",
    "s2_p2": "새 모델의 이름은 ‘GPT-에이다(ADA)’. 수학자 에이다 러브레이스의 이름을 딴 추론 모델이고, 영상은 “지금은 로봇 손으로 피아노를 배웁니다”라는 설명을 붙인다. 핵심은 접근 권한이다. 화면은 “내 구독으로 쓸 수 있을까?”라는 질문에 대해, ChatGPT Pro를 구독해도 에이다는 ‘미포함’이고 ‘OpenAI · Voyager 초대 전용’이라고 표시한다.",
    "s2_p3": "오픈AI는 소수의 기업·연구 기관에 최신 모델을 먼저 쓰게 하는 ‘보이저(Voyager)’ 프로그램을 시작했고, 그 첫 번째 모델이 에이다다. 개인은 신청할 수 없고, 가장 비싼 요금제로 올려도 안 되며, 기업이 관심을 등록해 초대를 받아야 들어간다.",
    "s2_cap": "영상 00:40 화면 재구성 — Pro 구독해도 ‘미포함’, 초대 전용",
    "s3_t": "게임: 크리터스",
    "s3_p1": "첫 번째 결과물은 오픈AI가 영화 제작진과 에이다로 만든 게임 ‘크리터스(Critters)’다. 제작 방식은 화면 두 장으로 요약된다. 지도 위에 길을 그리고, 만날 사람과 할 얘기를 메모에 적으면 — 화면의 메모는 “만나는 사람: 루미 / 할 얘기: ___” — 에이다가 나머지를 만들고, 한 시간 뒤에는 그 퀘스트를 직접 해볼 수 있다.",
    "s3_p2": "영상은 공개 플레이를 직접 해보며 세부를 짚는다. 캐릭터 선택 화면에는 스카이와 리오가 있고, 게임 안에는 이단 점프·대화·물에 젖는 털의 질감·나뭇가지 흔들림·바람과 중력에 따른 낙하가 들어가 있다. 제작자는 “리깅이 원래 난이도가 높은 작업”이라며 캐릭터 애니메이션의 자연스러움을 반복해서 강조한다.",
    "s3_p3": "단, 영상도 균형을 잡는다. “30초짜리 하이라이트를 재밌게 만드는 건 비교적 쉽지만, 유저가 플레이할 때 재밌다고 느끼게 하는 건 많은 작업이 필요하다”고 말한다. 게임은 공개돼 있어 누구나 플레이할 수 있고, 링크는 영상 고정 댓글과 원본 설명에 있다.",
    "s4_t": "칩 설계: 100 → 210 → 500",
    "s4_p1": "영상이 “삼성·하이닉스 주주분들 잘 들어 주셔야 됩니다”라고 예고한 대목이다. 오픈AI는 에이다에게 CPU의 핵심 부분을 처음부터 설계하게 했고, 크기 제약과 ‘기준 설계보다 빨라야 한다’는 조건만 주고 내부 구조는 전부 맡겼다. 결과물은 시뮬레이터에서 리눅스가 부팅되고 메모리 검사까지 통과했다.",
    "s4_p2": "성능 비교의 기준은 ‘1초에 명령을 100개 처리하는 기준 설계’다. 아스트라 6.3이 설계한 회로는 평균 210개, 에이다의 설계는 평균 500개 — 기준의 5배다. 화면에도 “기준 설계 = 100개 · 추정치”, “기준의 5배예요”가 함께 표시된다.",
    "s4_note": "중요한 단서: 이 숫자는 실제로 칩을 찍어서 잰 속도가 아니라 시뮬레이션 값이다. 영상은 “벽을 허물면 돈이 몇 배로 드는” 건축 비유로, 공장에서 찍기 전에 컴퓨터 안에서 최대한 고쳐보는 과정의 가치를 설명한다.",
    "s4_cap": "영상 02:50~03:10 차트 재구성 — 기준 대비 명령 처리량 (추정치)",
    "s5_t": "3D 자산: 한 달이 4시간이 될 때",
    "s5_p1": "두 번째 게임은 ‘바이트 사이즈 타운(Byte-Size Town)’. 문구류가 물건을 먹고 점점 커지는 게임으로, 영상은 공식 3D 제작 과정을 함께 보여준다.",
    "s5_p2": "오리 모델 하나를 쪼개면 큰 덩어리 16개, 작은 조각 37개다. 얼마나 크게 베이느냐에 따라 다르게 부서져야 하기 때문이다. 에이다가 이 오리를 만들고 움직이기까지 걸린 시간은 4시간. 영상은 “아티스트 한 명이 한 달을 꼬박 매달려야 되는 작업”이라고 비교하고, 이런 물건이 600개 정도 더 있다고 말한다.",
    "s5_cap": "영상 03:48~03:56 화면 재구성 — 큰 덩어리 16개 + 작은 조각 37개",
    "s6_t": "보이저의 문",
    "s6_p1": "가입 경로는 세 단계로 확인된다. 개인은 신청 불가, 가장 비싼 요금제로 올려도 불가, 기업이 관심을 등록하고 초대를 받아야 가능. 화면에는 ‘개인 ? 기업과 연구 기관’ 갈림길과, ‘사용량 / 계약 조건’이라는 비용 갈림길이 나온다.",
    "s6_p2": "가격은 공개되지 않았다. 오픈AI가 AFP에 설명한 방식은 ‘쓴 만큼 내거나 회사별로 따로 계약’이다. 액시오스 보도는 다른 층위를 더한다. 오픈AI와 앤트로픽이 미공개 모델을 놓고 기업들과 협상하는 과정에서 일부 제안 금액이 1억 달러 이상이었다는 것 — 영상은 곧바로 “이게 보이저 가격이란 얘기는 아니고요, 실제로 그 돈을 냈는지도 모릅니다”라고 선을 긋는다.",
    "s6_p3": "영상이 더 놀랍다고 말하는 건 제안을 받은 기업의 반응이다. “우리가 거절하면 경쟁사는 돈을 내고 최첨단 프론티어 모델을 먼저 쓸 수 있는데, 우리만 거절할 수 있을까?”라는 압박을 사람들이 느꼈다는 것이다.",
    "s6_cap": "영상 04:22~04:36 화면 재구성 — 보이저 가입 경로와 비용 갈림길",
    "s7_t": "3개월 시나리오",
    "s7_p1": "상황을 가정해 본다. A사가 반도체 회로 설계를 맡고 있고, 경쟁사 B사만 그 AI를 3개월 먼저 쓴다. 3개월 뒤 A사도 같은 모델을 받지만, 그때 B사는 이미 다음 세대 HBM 설계를 보고 있다. 영상의 표현대로 “도입 대기 0개월 · 사용 기간 3개월”이다.",
    "s7_p2": "이 가정에서 도입 비용과 먼저 얻는 시간을 저울에 올리면, 영상의 결론은 “안 쓸 수가 없는 겁니다”다. 수천억 원대 계약이 나올 수 있다는 배경도 여기다. 오픈AI뿐 아니라 구글·앤트로픽도 같은 구조일 것이라고 덧붙인다.",
    "s7_cap": "영상 04:52~05:04 화면 재구성 — 도입 대기 0개월 vs 사용 기간 3개월",
    "s8_t": "소비자의 격차",
    "s8_p1": "영상은 기업 간 격차를 소비자에게 옮긴다. 앤트로픽 내부 기록으로 제시된 화면에는 ‘2026년 12월 3일 → Model 8 훈련 완료’가 찍히고, 화자는 “이번에 출시해서 난리가 난 오푸스 5.6이 모델 6”이라며 “괴물 같은 모델보다 두 단계 더 앞선 모델”이 제한된 사용자에게 먼저 간다고 말한다.",
    "s8_p2": "소비자 시점의 요약은 ‘일반 사용자 ─(초대 필요)→ 최신 모델’이다. 격차는 한 번 벌어지고 끝나지 않는다. 지금은 한 달, 다음엔 6개월, 나중엔 1년이 지나야 겨우 쓸 수 있게 될 것이라는 전망이다. 체감 예시로는 “지금 GPT-6.3 아스트라를 쓰는 여러분에게 1년 전 GPT-5를 쓰라고 하면 답답해서 못 쓰실 것”이라는 문장이 나온다.",
    "s8_p3": "마지막으로 화자는 전망을 둘로 갈라 둔다. 하나는 피처폰과 아이폰의 비유 — 극소수만 최신 경험을 갖고 ‘그들만의 성’을 쌓고, 시간이 지나면 그것이 돈·권력·계급이 된다는 것. 다른 하나는 “기술을 모두에게 열어 준다면?”이라는 가능성이다. 화자는 “선한 기업이 얼마나 있을지 모르겠다”며 첫 번째 쪽에 무게를 두지만, 두 번째를 닫지는 않는다. 2027년은 2026년보다 10배 빠른 진보를 보게 될 것이라는 전망도 여기 붙는다.",
    "s9_t": "교차검증과 한계",
    "s9_p": "영상이 스스로 붙인 단서와, 페이지 작성 시 확인한 층위를 나눠 적는다.",
    "claims": [
        ("CPU 성능 100 → 210 → 500", "영상 내 발화·화면 그래픽", "시뮬레이션 값. 실제 칩 제작 후 측정이 아니다. 화면에도 ‘추정치’로 표기"),
        ("큰 덩어리 16개 + 작은 조각 37개", "영상 내 화면 그래픽", "오리 모델 하나 기준. 분할 방식에 따라 달라질 수 있음"),
        ("4시간 / 아티스트 한 달", "영상 내 발화", "제작진이 밝힌 아티스트 기준. 다른 방식의 작업과 비교한 값이 아님"),
        ("$100M 이상 협상 금액", "액시오스 보도 인용", "미공개 모델 일반 협상 중 일부 금액. 보이저 가격이 아니고 실제 지급 여부도 미확인이라고 영상이 명시"),
        ("가격 = 사용량 과금 또는 회사별 계약", "AFP 인용 (오픈AI 설명)", "정확한 가격표는 비공개"),
        ("오푸스 5.6 = 모델 6, Model 8 훈련 완료", "앤트로픽 내부 기록 화면 인용", "화면 날짜는 2026년 12월 3일. 내부 코드명과 제품명 대응은 영상 발화 기준"),
        ("소비자 지연 1개월 → 6개월 → 1년", "화자 전망", "측정치가 아니라 추세 전망. ‘GPT-6.3 아스트라’ 명칭도 영상 표기"),
    ],
    "claims_th": ["항목", "출처 층위", "확인·한계"],
    "s9_note": "자동 자막은 고유명사를 자주 틀린다(예: ‘아스트라’·‘에이다 러브레이스’ 구간). 수치는 화면 그래픽을 우선으로 대조했다. 이 페이지는 영상의 주장을 정리한 것이고, 별도 실측이나 1차 자료 검증을 수행하지 않았다.",
    "s10_t": "영상 해부",
    "s10_p": "{ANATOMY_P}",
    "anatomy_th": ["항목", "값"],
    "anatomy_rows": "{ANATOMY_ROWS}",
    "s10_tl_h": "구간별 타임라인",
    "timeline": [
        ("00:00", "인트로 — 요금제 3만·10만·30만 원과 ‘AI 계급 사회’"),
        ("00:25", "GPT-에이다 등장, 이름의 유래, ‘내 구독으로는 못 씀’"),
        ("00:55", "크리터스: 지도·메모로 퀘스트 만들기, 직접 플레이"),
        ("02:15", "CPU 핵심 설계: 100 → 210 → 500, 시뮬레이터 검증"),
        ("03:15", "바이트 사이즈 타운: 오리 16+37조각, 4시간, 600개 자산"),
        ("04:05", "보이저 가입·가격: 사용량/계약, 액시오스 $100M 보도, 압박"),
        ("04:45", "3개월 시나리오 — 삼성 vs SK하이닉스, 비용과 시간의 저울"),
        ("05:30", "소비자 격차: Model 8 / 오푸스 5.6, 1개월→6개월→1년"),
        ("06:10", "두 갈래 전망 — 기술을 모두에게 열어 준다면"),
    ],
    "s10_note": "{ANATOMY_NOTE}",
    "s11_t": "전체 스크립트",
    "s11_p": "자동 자막을 문단 단위로 정리한 원문(한국어)이다. 오인식이 있으니 본문 수치와 대조해 읽으세요.",
    "script_sum": "스크립트 펼치기",
    "transcript": "TRANSCRIPT_PARAS",
    "footer_a": "원본 영상",
    "footer_b": "영상 해부 · 정리",
    "footer_c": "수치는 영상 발화·화면 그래픽 인용이며 일부는 보도 인용입니다. AI 생성 여부 분류는 자동 추정치로 참고용입니다.",
    "rights": "이 페이지는 원본 영상의 설명·수치·화면 구성을 인용해 정리한 2차 노트입니다. 모든 그림은 화면을 SVG로 다시 그린 재구성이며, 영상 프레임·인물 사진은 사용하지 않았습니다. 원 저작자가 게재 중단을 원하면 즉시 내리겠습니다.",
}

T["en"] = {
    "topbar": f"Video teardown note / {DATE}",
    "kicker": "Video teardown · AI industry",
    "h1a": "Billions won won't buy it",
    "h1b": "The top model is off the menu",
    "h1em": "an AI class divide",
    "lede": "OpenAI has unveiled a reasoning model called GPT-ADA. You cannot pick it even on the priciest plan: it is the first model of Voyager, a program you enter by invitation. The video shows what ADA built — a game, a CPU design, 3D assets — then argues that the gap between invited firms and everyone else becomes a class divide.",
    "meta_src": "Source",
    "meta_pub": "Published",
    "meta_dur": "Length",
    "meta_sub": "Topics",
    "meta_subv": "GPT-ADA · Voyager · enterprise-only models",
    "toc_title": "Contents",
    "toc": [
        ("s1", "At a glance"),
        ("s2", "What happened"),
        ("s3", "The game: Critters"),
        ("s4", "Chip design: 100 → 500"),
        ("s5", "3D assets: 4 hours"),
        ("s6", "The Voyager gate"),
        ("s7", "A three-month scenario"),
        ("s8", "The consumer gap"),
        ("s9", "Cross-checks and limits"),
        ("s10", "Anatomy"),
        ("s11", "Full script"),
    ],
    "s1_t": "At a glance",
    "s1_p": "The video's claim compresses to one sentence: the strongest models are no longer something anyone can buy, but something a small invited group gets first. Four numbers carry the argument.",
    "kpis": [
        ("100 → 500", "ADA's CPU design vs. the baseline design (estimate)"),
        ("4 hours", "To build and animate one duck 3D asset (a month of artist work → 4 hours)"),
        ("$100M+", "Deal figure Axios reported in unreleased-model talks (not the Voyager price)"),
        ("6–12 months", "Gap consumers may face before getting the newest model (the author's projection)"),
    ],
    "s1_small": "Every figure is quoted from the narration or an on-screen graphic. Simulated values and press figures are separated in the cross-check section.",
    "s2_t": "What happened",
    "s2_p1": "The video opens by summarising today's AI plans as three cards: 30,000 / 100,000 / 300,000 won. Anyone could buy in. Then a title card lands: an AI class divide.",
    "s2_p2": "The new model is GPT-ADA, a reasoning model named after Ada Lovelace; the narration notes she is now learning piano with a robot hand. The point is access. Asked “can I use it on my subscription?”, the on-screen answer is that even ChatGPT Pro does not include it — it is “OpenAI · Voyager, invitation only”.",
    "s2_p3": "Voyager is OpenAI's program that lets a handful of companies and research institutions use the newest models first. Individuals cannot apply, the most expensive plan does not unlock it, and a company has to register interest and be invited.",
    "s2_cap": "Redrawn from 00:40 — Pro plan not included, invitation only",
    "s3_t": "The game: Critters",
    "s3_p1": "The first output is Critters, a game OpenAI made with a film crew using ADA. The workflow fits in two screens: draw a path on the map, write a sticky note saying who you meet and what to say — the note reads “Meet: Rumi / Talk about: ___” — and ADA builds the rest. An hour later you can play that quest.",
    "s3_p2": "The author plays the public build on camera: Sky and Lio on the character select, double jumps, dialogue, fur that hangs wet and dries off, swaying branches, falls that respond to wind and gravity. Rigging, he notes, is the hard part of game production, and the natural character motion is what he keeps pointing at.",
    "s3_p3": "The video also keeps a balance: a 30-second highlight is easy to make fun, while making players actually feel it is a lot of work. The game is public, and the link is in the pinned comment and the description.",
    "s4_t": "Chip design: 100 → 210 → 500",
    "s4_p1": "“Samsung and SK hynix shareholders, listen carefully,” the narrator warns. OpenAI asked ADA to design the core of a CPU from scratch, giving only the size limit and the requirement to beat a baseline design, and handed over the internal structure. The result boots Linux in a simulator and passes memory tests.",
    "s4_p2": "The yardstick is a baseline design that executes 100 instructions per second. Astra 6.3's design averages 210; ADA's averages 500 — five times the baseline. On screen: “baseline design = 100 · estimate” and “five times the baseline”.",
    "s4_note": "Key caveat: these are simulation figures, not speeds measured on a fabricated chip. The video uses a building analogy — knocking a wall down costs multiples more — to explain why you iterate inside a computer before the factory tape-out.",
    "s4_cap": "Redrawn from 02:50–03:10 — instructions vs. baseline (estimate)",
    "s5_t": "3D assets: when a month becomes four hours",
    "s5_p1": "The second game is Byte-Size Town, where office supplies eat objects and grow. The video also runs the official 3D production footage.",
    "s5_p2": "Break one duck model apart and you get 16 big chunks and 37 small pieces, so it shatters differently depending on how hard it is hit. ADA built and animated that duck in four hours. The video compares it with “a month of an artist's full attention” and says there are about 600 more objects like it.",
    "s5_cap": "Redrawn from 03:48–03:56 — 16 big chunks + 37 small pieces",
    "s6_t": "The Voyager gate",
    "s6_p1": "Access is shown as a three-step filter: individuals cannot apply; the top plan does not help; a company registers interest and waits for an invitation. On screen the fork is “individual ? companies and research institutions”, and the cost fork is “usage / contract terms”.",
    "s6_p2": "Pricing is not public. OpenAI told AFP it is pay-as-you-go or a separate contract per company. Axios adds another layer: while OpenAI and Anthropic negotiated unreleased models with firms, some offers exceeded $100 million — and the video immediately draws a line: that is not a Voyager price, and whether anyone paid it is unknown.",
    "s6_p3": "What the author calls more striking is how the receiving side reacted: if we say no, a competitor pays and gets the frontier model before us — can we be the only one to refuse?",
    "s6_cap": "Redrawn from 04:22–04:36 — the Voyager access and cost forks",
    "s7_t": "A three-month scenario",
    "s7_p1": "Assume company A designs semiconductor circuits and rival B uses the AI three months earlier. Three months on, A gets the same model — but B is already looking at next-generation HBM designs. On screen: “wait 0 months, use 3 months”.",
    "s7_p2": "Put adoption cost on one side of the scale and time gained on the other, and the video's verdict is that you cannot not use it. That is the setting for hundreds-of-millions-of-dollars contracts, and the narrator adds that Google and Anthropic will be in the same position.",
    "s7_cap": "Redrawn from 04:52–05:04 — 0 months waiting vs. 3 months of head start",
    "s8_t": "The consumer gap",
    "s8_p1": "The video moves the gap from firms to consumers. An “Anthropic internal record” card reads 2026-12-03 → Model 8 training complete; the narrator says Opus 5.6, the release that caused a stir, is Model 6, and that a model two steps ahead of that monster goes to limited users first.",
    "s8_p2": "The consumer summary is “ordinary users —invitation required→ newest model”. And the gap does not close: one month now, six months next, a year later, according to the projection. The felt example: telling people on GPT-6.3 Astra today to go back to GPT-5 from a year ago would feel unbearable.",
    "s8_p3": "The narrator ends with two branches. One is the feature-phone/iPhone image: very few hold the newest experience and fortify their own castle, and over time that becomes money, power, class. The other is the possibility that the technology is opened to everyone; he doubts how many benevolent firms there are and leans to the first branch without closing the second. Pinned to it is the forecast that 2027 will see progress ten times faster than 2026.",
    "s9_t": "Cross-checks and limits",
    "s9_p": "The caveats the video attaches itself, split from the layers this page checked while writing.",
    "claims": [
        ("CPU performance 100 → 210 → 500", "narration + on-screen graphic", "Simulation figures, not a fabricated-chip measurement; the screen labels them an estimate"),
        ("16 big chunks + 37 small pieces", "on-screen graphic", "For one duck model; other meshes may split differently"),
        ("4 hours / an artist's month", "narration", "The crew's own artist baseline, not a like-for-like comparison with other pipelines"),
        ("$100M+ deal figure", "quoted from Axios", "Some offers in unreleased-model talks; not a Voyager price, and the video says payment is unconfirmed"),
        ("Price = usage or per-company contract", "quoted from AFP (OpenAI)", "Exact price list is private"),
        ("Opus 5.6 = Model 6, Model 8 trained", "quoted from an internal-record card", "Card is dated 2026-12-03; codename-to-product mapping is the narration's claim"),
        ("Consumer lag 1 mo → 6 mo → 1 yr", "the narrator's projection", "A trend forecast, not a measurement; “GPT-6.3 Astra” naming is the video's"),
    ],
    "claims_th": ["Item", "Source layer", "Check / limit"],
    "s9_note": "Auto-captions mishear proper nouns often (the “Astra”, “Ada Lovelace” passages). Figures were checked against on-screen graphics first. This page summarises the video's claims; it ran no independent measurement or primary-source verification.",
    "s10_t": "Anatomy",
    "s10_p": "{ANATOMY_P}",
    "anatomy_th": ["Item", "Value"],
    "anatomy_rows": "{ANATOMY_ROWS}",
    "s10_tl_h": "Timeline",
    "timeline": [
        ("00:00", "Cold open — 30k/100k/300k won plans and the class-divide title"),
        ("00:25", "GPT-ADA, the name's origin, “not on my subscription”"),
        ("00:55", "Critters: map + sticky note quest, hands-on play"),
        ("02:15", "CPU core design: 100 → 210 → 500, simulator check"),
        ("03:15", "Byte-Size Town: duck 16+37 pieces, 4 hours, 600 assets"),
        ("04:05", "Voyager access and pricing: usage/contract, Axios $100M, pressure"),
        ("04:45", "Three-month scenario — Samsung vs SK hynix, cost vs time"),
        ("05:30", "Consumer gap: Model 8 / Opus 5.6, 1 month → 6 → 1 year"),
        ("06:10", "Two branches — if the technology opened to everyone"),
    ],
    "s10_note": "{ANATOMY_NOTE}",
    "s11_t": "Full script",
    "s11_p": "The auto-caption, paragraph-split, in the original Korean. Mishearings exist; read it against the on-screen numbers.",
    "script_sum": "Show the script",
    "transcript": "TRANSCRIPT_PARAS",
    "footer_a": "Source video",
    "footer_b": "Teardown · notes",
    "footer_c": "Figures are quoted from narration and on-screen graphics, some from press reports. Any AI-generation classification is an automatic estimate and only a hint.",
    "rights": "This is a second-hand note quoting the source video's description, figures and layout. Every visual is an SVG redraw of a screen — no video frames and no photographs of people are used. The rights holder can ask for removal and it comes down immediately.",
}

T["zh"] = {
    "topbar": f"视频拆解笔记 / {DATE}",
    "kicker": "视频拆解 · AI 产业",
    "h1a": "给数十亿也买不到",
    "h1b": "订阅里选不到的模型，",
    "h1em": "AI 阶级社会",
    "lede": "OpenAI 发布了推理模型 GPT-ADA。就算买最贵的套餐也选不到它：它是 Voyager 计划的首个模型，只能靠邀请进入。视频展示了 ADA 做出来的游戏、CPU 设计和 3D 资产，然后论证被邀请的企业和其他人之间的差距如何变成阶级。",
    "meta_src": "原视频",
    "meta_pub": "发布",
    "meta_dur": "时长",
    "meta_sub": "主题",
    "meta_subv": "GPT-ADA · Voyager · 企业专属模型",
    "toc_title": "目录",
    "toc": [
        ("s1", "一眼看"),
        ("s2", "发生了什么"),
        ("s3", "游戏：Critters"),
        ("s4", "芯片设计：100 → 500"),
        ("s5", "3D 资产：4 小时"),
        ("s6", "Voyager 的门"),
        ("s7", "三个月情景"),
        ("s8", "消费者的差距"),
        ("s9", "交叉核对与局限"),
        ("s10", "视频解剖"),
        ("s11", "完整文稿"),
    ],
    "s1_t": "一眼看",
    "s1_p": "视频的论点可以压成一句话：最强的模型不再是有钱就能用，而是受邀的少数人先用。论证由四个数字撑起。",
    "kpis": [
        ("100 → 500", "ADA 的 CPU 设计对比基准设计（估算值）"),
        ("4 小时", "做完并让一只鸭子 3D 资产动起来（画师一个月 → 4 小时）"),
        ("$100M+", "Axios 报道的未发布模型谈判数字（不是 Voyager 价格）"),
        ("6–12 个月", "消费者可能面临的差距（作者展望）"),
    ],
    "s1_small": "所有数字均引自视频讲解或屏幕图形。模拟值与媒体报道值在交叉核对一节分开标注。",
    "s2_t": "发生了什么",
    "s2_p1": "视频用三张卡概括现在的 AI 订阅：3 万、10 万、30 万韩元，只要付钱谁都能用。随后画面打出标题：AI 阶级社会。",
    "s2_p2": "新模型叫 GPT-ADA，以数学家阿达·洛夫莱斯命名；旁白说“她如今在用机器手学钢琴”。关键在访问权。面对“我的订阅能用吗”，屏幕的答案是：即使订阅 ChatGPT Pro 也“不包含”，而是“OpenAI · Voyager 仅限邀请”。",
    "s2_p3": "Voyager 是 OpenAI 让少数企业和研究机构先用最新模型的计划。个人不能申请，最贵的套餐也不行，企业必须登记意向并收到邀请。",
    "s2_cap": "00:40 画面重绘 — Pro 套餐不含，仅限邀请",
    "s3_t": "游戏：Critters",
    "s3_p1": "第一个成果是 OpenAI 与电影制作团队用 ADA 做的游戏 Critters。流程能用两幅画面说明：在地图上画路，再写一张便条说明见谁、说什么——便条上写着“见面：Rumi / 要说：___”——其余由 ADA 完成，一小时后就能亲自玩到那个任务。",
    "s3_p2": "作者亲自试玩公开版本：角色选择页有 Sky 和 Lio，还有二段跳、对话、湿了会垂下来又能干的毛、树枝摇动、随风和重力变化的坠落。他说“绑定（rigging）本来就是游戏制作里最难的部分”，反复指向角色动作有多自然。",
    "s3_p3": "视频也保持平衡：做出 30 秒的精彩片段相对容易，让玩家真的觉得好玩需要大量工作。游戏已公开，链接在置顶评论和原视频简介里。",
    "s4_t": "芯片设计：100 → 210 → 500",
    "s4_p1": "“三星、SK 海力士的股东要听清楚”，旁白先打了招呼。OpenAI 让 ADA 从零设计 CPU 的核心部分，只给了尺寸限制和“必须比基准设计更快”的条件，内部结构全部交给它。结果在模拟器里启动了 Linux，还通过了内存测试。",
    "s4_p2": "比较基准是每秒处理 100 条指令的基准设计。Astra 6.3 设计的电路平均 210 条，ADA 的设计平均 500 条——是基准的五倍。屏幕上也标着“基准设计 = 100 · 估算”和“是基准的五倍”。",
    "s4_note": "关键限定：这些不是流片实测速度，而是模拟值。视频用“墙推倒了要花几倍的钱”的建筑比喻，说明在工厂投产前在电脑里反复修改的价值。",
    "s4_cap": "02:50–03:10 图表重绘 — 相对基准的指令处理量（估算）",
    "s5_t": "3D 资产：一个月变成四小时",
    "s5_p1": "第二个游戏是 Byte-Size Town：文具吃掉东西越变越大。视频同时展示了官方 3D 制作过程。",
    "s5_p2": "把一只鸭子模型拆开，得到 16 个大块和 37 个小片——砍的力度不同，碎裂方式也要不同。ADA 做完这只鸭子并让它动起来用了 4 小时。视频对比“画师一个人要整整一个月”，并说这样的物件还有约 600 个。",
    "s5_cap": "03:48–03:56 画面重绘 — 大块 16 个 + 小片 37 个",
    "s6_t": "Voyager 的门",
    "s6_p1": "进入路径有三道过滤：个人不能申请，最贵套餐也没用，企业登记意向再等邀请。屏幕上的岔路是“个人 ? 企业与研究机构”，费用岔路是“用量 / 合同条件”。",
    "s6_p2": "价格没有公开。OpenAI 对 AFP 的说法是按用量付费或按公司单独签约。Axios 的报道多了一层：OpenAI 与 Anthropic 就在谈未发布模型时，部分报价超过 1 亿美元——视频立刻划线说这不是 Voyager 的价格，是否真的付了钱也不知道。",
    "s6_p3": "作者觉得更惊人的是接价方的反应：如果我们拒绝，竞争对手就付钱先用前沿模型，难道只有我们能拒绝吗？",
    "s6_cap": "04:22–04:36 画面重绘 — Voyager 的进入与费用岔路",
    "s7_t": "三个月情景",
    "s7_p1": "假设 A 公司做半导体电路设计，竞争对手 B 只早三个月用上这个 AI。三个月后 A 也拿到同一模型，但 B 已经在看下一代 HBM 设计了。屏幕写的是“等待 0 个月 · 使用 3 个月”。",
    "s7_p2": "把引入成本放在天平一端、提前得到的时间放在另一端，视频给出的结论是“不可能不用”。数千亿韩元级别的合同由此而来；旁白还补上 Google 和 Anthropic 也是一样的结构。",
    "s7_cap": "04:52–05:04 画面重绘 — 等待 0 个月 vs 使用 3 个月",
    "s8_t": "消费者的差距",
    "s8_p1": "视频把企业间的差距移到消费者身上。一张“Anthropic 内部记录”卡写着 2026 年 12 月 3 日 → Model 8 训练完成；旁白说“这次发布闹得天翻地覆的 Opus 5.6 就是 Model 6”，比那个怪物还先进两级的模型先给有限用户。",
    "s8_p2": "消费者一侧的总结是“普通用户 ─需要邀请→ 最新模型”。差距也不会停：现在是 1 个月，接着 6 个月，再后来 1 年，才能用上。体感例子是“对现在用 GPT-6.3 Astra 的各位说，用回一年前的 GPT-5 吧，大概会难受得用不下去”。",
    "s8_p3": "最后作者把展望分成两支。一是功能机与 iPhone 的比喻——极少数人拿着最新体验，把自己那座城堡越筑越牢，时间久了就变成钱、权力和阶级。另一支是“如果技术向所有人开放”。他怀疑有多少善意的企业，重量压在第一支，但没有关掉第二支。也顺带给出 2027 年技术进步会比 2026 年快 10 倍的展望。",
    "s9_t": "交叉核对与局限",
    "s9_p": "把视频自己加的限定，与写页面时核对过的来源层级分开列出。",
    "claims": [
        ("CPU 性能 100 → 210 → 500", "视频讲解 + 屏幕图形", "模拟值，不是流片实测；屏幕也标注为估算"),
        ("大块 16 个 + 小片 37 个", "屏幕图形", "以一只鸭子模型为准，其他网格可能不同"),
        ("4 小时 / 画师一个月", "视频讲解", "制作团队给出的画师基准，不是与其他流程的等比比较"),
        ("1 亿美元以上报价", "引用 Axios 报道", "未发布模型谈判中的部分金额，不是 Voyager 价格；视频明确说是否支付未确认"),
        ("价格 = 按用量或按公司签约", "引用 AFP（OpenAI 说明）", "准确价格表未公开"),
        ("Opus 5.6 = Model 6，Model 8 已训练完", "引用内部记录画面", "画面日期为 2026-12-03；代号与产品名的对应来自视频讲解"),
        ("消费者滞后 1 月 → 6 月 → 1 年", "作者展望", "是趋势预测而不是测量；“GPT-6.3 Astra”也是视频里的叫法"),
    ],
    "claims_th": ["项目", "来源层级", "核对·局限"],
    "s9_note": "自动字幕常听错专有名词（“Astra”“Ada Lovelace”等段落）。数字优先与屏幕图形核对。本页只是整理视频的说法，没有做独立测量或一手资料验证。",
    "s10_t": "视频解剖",
    "s10_p": "{ANATOMY_P}",
    "anatomy_th": ["项目", "数值"],
    "anatomy_rows": "{ANATOMY_ROWS}",
    "s10_tl_h": "分段年表",
    "timeline": [
        ("00:00", "开场 — 3 万·10 万·30 万韩元与「AI 阶级社会」标题"),
        ("00:25", "GPT-ADA 登场、名字由来、“我的订阅用不了”"),
        ("00:55", "Critters：地图+便条做任务，亲自试玩"),
        ("02:15", "CPU 核心设计：100 → 210 → 500，模拟器验证"),
        ("03:15", "Byte-Size Town：鸭子 16+37 片、4 小时、600 个资产"),
        ("04:05", "Voyager 进入与价格：用量/签约、Axios 1 亿美元、压力"),
        ("04:45", "三个月情景 — 三星 vs SK 海力士，成本与时间"),
        ("05:30", "消费者差距：Model 8 / Opus 5.6，1 个月→6 个月→1 年"),
        ("06:10", "两条路 — 如果技术向所有人开放"),
    ],
    "s10_note": "{ANATOMY_NOTE}",
    "s11_t": "完整文稿",
    "s11_p": "按段落整理的自动字幕原文（韩语）。存在误听，请对照正文数字阅读。",
    "script_sum": "展开文稿",
    "transcript": "TRANSCRIPT_PARAS",
    "footer_a": "原视频",
    "footer_b": "拆解 · 整理",
    "footer_c": "数字引自视频讲解与屏幕图形，部分引自媒体报道。AI 生成判定为自动估算，仅供参考。",
    "rights": "本页是引用原视频简介、数字与画面布局的二次笔记。所有图像都是用 SVG 重绘的画面重构，没有使用视频帧或人物照片。原作者如需下架，我们将立即撤下。",
}

T["ja"] = {
    "topbar": f"動画解体ノート / {DATE}",
    "kicker": "動画解体 · AI 産業",
    "h1a": "数千億を出しても",
    "h1b": "サブスクでは選べないモデル、",
    "h1em": "AI 階級社会",
    "lede": "OpenAI が推論モデル GPT-ADA を公開した。最上位プランでも選べず、企業が招待されて入る Voyager の最初のモデルだ。動画は ADA が作ったゲーム・CPU 設計・3D アセットを見せたあと、招待された企業とそれ以外の差がどう階級になるかを追う。",
    "meta_src": "元動画",
    "meta_pub": "公開",
    "meta_dur": "長さ",
    "meta_sub": "テーマ",
    "meta_subv": "GPT-ADA · Voyager · 企業専用モデル",
    "toc_title": "目次",
    "toc": [
        ("s1", "ひと目で"),
        ("s2", "何が起きたか"),
        ("s3", "ゲーム：Critters"),
        ("s4", "チップ設計：100 → 500"),
        ("s5", "3D アセット：4 時間"),
        ("s6", "Voyager の門"),
        ("s7", "3 か月シナリオ"),
        ("s8", "消費者の格差"),
        ("s9", "照合と限界"),
        ("s10", "動画の解剖"),
        ("s11", "全文スクリプト"),
    ],
    "s1_t": "ひと目で",
    "s1_p": "動画の主張は一文に縮む。最上位モデルはもう「金を払えば誰でも使えるもの」ではなく「招待された少数が先に使うもの」だという。根拠は四つの数字。",
    "kpis": [
        ("100 → 500", "基準設計に対する ADA の CPU 設計（推定値）"),
        ("4 時間", "アヒル 1 体の 3D アセットを作り動かすまで（画家 1 か月 → 4 時間）"),
        ("$100M+", "Axios が報じた未公開モデル交渉の金額（Voyager の価格ではない）"),
        ("6–12 か月", "消費者が最新モデルを受け取るまでの差（筆者の見通し）"),
    ],
    "s1_small": "数値はすべて動画の発話・画面グラフィックからの引用。シミュレーション値と報道値は照合の節に分けて記した。",
    "s2_t": "何が起きたか",
    "s2_p1": "動画はこれまでの AI プランを 3 万・10 万・30 万ウォンの 3 枚のカードに要約する。払えば誰でも使えた。そのあと「AI 階級社会」というタイトルが立つ。",
    "s2_p2": "新モデルは GPT-ADA。数学者エイダ・ラブレスの名を取った推論モデルで、ナレーションは「今はロボットの手でピアノを習っています」と添える。要点はアクセス権だ。「自分のサブスクで使えるか」に対して、画面は ChatGPT Pro でも「対象外」、つまり「OpenAI · Voyager 招待専用」と表示する。",
    "s2_p3": "Voyager は、少数の企業・研究機関に最新モデルを先に使わせる OpenAI のプログラム。個人は応募できず、最上位プランでも解放されず、企業が関心を登録して招待を受ける必要がある。",
    "s2_cap": "00:40 の画面を再構成 — Pro でも対象外、招待専用",
    "s3_t": "ゲーム：Critters",
    "s3_p1": "最初の成果物は、OpenAI が映画制作チームと ADA で作ったゲーム Critters。手順は 2 画面に収まる。地図に道を描き、会う人と話す内容をメモに書く — メモには「会う人：Rumi／話すこと：___」 — あとは ADA が作り、1 時間後にはそのクエストを自分で遊べる。",
    "s3_p2": "筆者は公開版を実際に遊ぶ。キャラ选择には Sky と Lio、二段ジャンプ、会話、濡れると垂れて乾く毛、揺れる枝、風と重力で変わる落下。リギングはゲーム制作で難しい工程だと述べ、キャラの自然な動きを繰り返し指さす。",
    "s3_p3": "動画は均衡も取る。30 秒のハイライトを面白くするのは比較的簡単だが、プレイヤーが面白いと感じるには多くの作業が要る、と。ゲームは公開されており、リンクは固定コメントと概要欄にある。",
    "s4_t": "チップ設計：100 → 210 → 500",
    "s4_p1": "「サムスン・SK ハイニックスの株主はよく聞いてください」と前置きが入る。OpenAI は ADA に CPU の核心部分をゼロから設計させ、サイズの制約と「基準設計より速く」という条件だけを渡し、内部構造はすべて任せた。結果はシミュレーターで Linux が起動し、メモリ検査も通った。",
    "s4_p2": "物差しは 1 秒に 100 命令を処理する基準設計。Astra 6.3 の設計は平均 210、ADA の設計は平均 500 で基準の 5 倍。画面にも「基準設計 = 100・推定」「基準の 5 倍」と出る。",
    "s4_note": "重要な留保：これは実際にチップを製造して測った速度ではなくシミュレーション値だ。動画は「壁を壊せば何倍も費用がかかる」という建築の比喩で、工場に出す前にコンピューター内で直し込む価値を説明する。",
    "s4_cap": "02:50〜03:10 のチャートを再構成 — 基準比の命令処理量（推定）",
    "s5_t": "3D アセット：1 か月が 4 時間に",
    "s5_p1": "二つ目のゲームは Byte-Size Town。文房具が物を食べて大きくなる。動画は公式の 3D 制作過程も見せる。",
    "s5_p2": "アヒルのモデルを割ると大きな塊 16 個、小さな破片 37 個。どれだけ大きく切るかで壊れ方が変わるからだ。ADA がこのアヒルを作り動かすまでに 4 時間。動画は「画家 1 人が 1 か月丸ごと費やす仕事」と比べ、こうした物が約 600 個あると述べる。",
    "s5_cap": "03:48〜03:56 の画面を再構成 — 大きな塊 16 個＋小さな破片 37 個",
    "s6_t": "Voyager の門",
    "s6_p1": "入口は三段のフィルターで示される。個人は応募不可、最上位プランでも不可、企業が関心を登録して招待を待つ。画面の分岐は「個人 ? 企業と研究機関」、費用の分岐は「使用量 / 契約条件」。",
    "s6_p2": "価格は非公開。OpenAI が AFP に説明したのは「使った分だけ、または会社ごとに別契約」。Axios の報道はもう一層足す。未公開モデルをめぐる企業との交渉で、一部の提示額が 1 億ドルを超えた — 動画はすぐに「これは Voyager の価格ではないし、実際に払ったかも分からない」と線を引く。",
    "s6_p3": "筆者がさらに驚いたのは受け手の反応だ。断れば競合が金を払ってフロンティアモデルを先に使う、自分たちだけ断れるだろうか、という圧力を人々が感じたという。",
    "s6_cap": "04:22〜04:36 の画面を再構成 — Voyager の入口と費用の分岐",
    "s7_t": "3 か月シナリオ",
    "s7_p1": "A 社が半導体の回路設計を担い、競合 B 社だけがその AI を 3 か月早く使うと仮定する。3 か月後 A 社も同じモデルを得るが、そのとき B 社は次世代 HBM の設計を見ている。画面は「導入待ち 0 か月・使用期間 3 か月」。",
    "s7_p2": "導入費用と先に得る時間を天秤に載せると、動画の結論は「使わざるを得ない」。数千億ウォン級の契約が生まれる背景もここで、Google と Anthropic も同じ構造だろうと添える。",
    "s7_cap": "04:52〜05:04 の画面を再構成 — 待ち 0 か月 vs 使用 3 か月",
    "s8_t": "消費者の格差",
    "s8_p1": "動画は企業間の差を消費者に移す。Anthropic 内部記録として示される画面には 2026 年 12 月 3 日 → Model 8 訓練完了と出て、語り手は「今回の公開で騒ぎになった Opus 5.6 が Model 6」だと言い、その怪物より二段先のモデルが限定ユーザーに先に渡ると話す。",
    "s8_p2": "消費者側の要約は「一般ユーザー ─招待が必要→ 最新モデル」。差は開いたまま閉じない。今は 1 か月、次は 6 か月、そのあとは 1 年遅れてようやく使えるようになるという見通しだ。体感の例は「今 GPT-6.3 Astra を使う皆に 1 年前の GPT-5 を使えと言ったら、たぶん使えない」。",
    "s8_p3": "最後に語り手は見通しを二つに割る。ひとつはフィーチャーフォンと iPhone の比喩 — ごく少数が最新の体験を持ち、自分たちの城を固め、時間が経てば金・権力・階級になる。もうひとつは「技術を全員に開くなら」という可能性。善意の企業がどれだけあるか分からないと言いながら、重みは前者に置きつつ後者を閉じない。2027 年は 2026 年より 10 倍速い進歩になるという見通しもここに付く。",
    "s9_t": "照合と限界",
    "s9_p": "動画自身が付けた留保と、ページ制作時に確認した情報の層を分けて記す。",
    "claims": [
        ("CPU 性能 100 → 210 → 500", "動画の発話＋画面グラフィック", "シミュレーション値で、製造後の実測ではない。画面にも推定と表記"),
        ("大きな塊 16＋破片 37", "画面グラフィック", "アヒル 1 モデル基準。メッシュによっては異なる"),
        ("4 時間／画家 1 か月", "動画の発話", "制作チームの画家ベース。他の工程との等倍比較ではない"),
        ("1 億ドル超の提示額", "Axios 報道の引用", "未公開モデル交渉の一部金額。Voyager の価格でなく、支払いも未確認と動画が明記"),
        ("価格＝使用量または会社別契約", "AFP 引用（OpenAI 説明）", "正確な価格表は非公開"),
        ("Opus 5.6 = Model 6、Model 8 訓練完了", "内部記録画面の引用", "画面の日付は 2026-12-03。コード名と製品名の対応は動画の発話ベース"),
        ("消費者遅延 1 か月 → 6 か月 → 1 年", "語り手の見通し", "計測ではなく傾向予測。「GPT-6.3 Astra」も動画の表記"),
    ],
    "claims_th": ["項目", "出所の層", "確認・限界"],
    "s9_note": "自動字幕は固有名詞をよく誤る（Astra、Ada Lovelace の箇所など）。数値は画面グラフィックを優先して照合した。本ページは動画の主張の整理であり、独自の実測や一次資料の検証は行っていない。",
    "s10_t": "動画の解剖",
    "s10_p": "{ANATOMY_P}",
    "anatomy_th": ["項目", "値"],
    "anatomy_rows": "{ANATOMY_ROWS}",
    "s10_tl_h": "区間タイムライン",
    "timeline": [
        ("00:00", "イントロ — 3 万・10 万・30 万ウォンと「AI 階級社会」"),
        ("00:25", "GPT-ADA 登場、名前の由来、「サブスクでは使えない」"),
        ("00:55", "Critters：地図＋メモでクエスト、実際にプレイ"),
        ("02:15", "CPU 核心設計：100 → 210 → 500、シミュレーター検証"),
        ("03:15", "Byte-Size Town：アヒル 16+37 片、4 時間、600 アセット"),
        ("04:05", "Voyager の入口と価格：使用量/契約、Axios 1 億ドル、圧力"),
        ("04:45", "3 か月シナリオ — サムスン vs SK ハイニックス、費用と時間"),
        ("05:30", "消費者の格差：Model 8 / Opus 5.6、1 か月→6 か月→1 年"),
        ("06:10", "二つの見通し — 技術を全員に開くなら"),
    ],
    "s10_note": "{ANATOMY_NOTE}",
    "s11_t": "全文スクリプト",
    "s11_p": "自動字幕を段落ごとに整理した原文（韓国語）。誤認識があるので本文の数値と照らして読んでください。",
    "script_sum": "スクリプトを開く",
    "transcript": "TRANSCRIPT_PARAS",
    "footer_a": "元動画",
    "footer_b": "動画解体 · 整理",
    "footer_c": "数値は動画の発話・画面グラフィックの引用で、一部は報道からの引用です。AI 生成判定は自動推定で参考程度です。",
    "rights": "本ページは元動画の説明・数値・画面構成を引用した二次ノートです。画像はすべて画面を SVG で描き直した再構成で、動画フレームや人物写真は使っていません。権利者の申し出があれば即時に取下げます。",
}

# -------- inline SVG charts (token-coloured, multilingual labels) -------

def svg_cpu(lang):
    L = {
        "ko": ("CPU 설계 성능 — 초당 명령 처리량 (추정치)", ["기준 설계", "아스트라 6.3", "GPT-에이다"], "기준의 5배"),
        "en": ("CPU design — instructions per second (estimate)", ["Baseline design", "Astra 6.3", "GPT-ADA"], "5× the baseline"),
        "zh": ("CPU 设计 — 每秒指令处理量（估算）", ["基准设计", "Astra 6.3", "GPT-ADA"], "基准的 5 倍"),
        "ja": ("CPU 設計 — 毎秒の命令処理量（推定）", ["基準設計", "Astra 6.3", "GPT-ADA"], "基準の 5 倍"),
    }[lang]
    title, labels, badge = L
    rows = [(labels[0], 100, "100"), (labels[1], 210, "210"), (labels[2], 500, "500")]
    W, H = 760, 330
    x0, maxw, y = 220, 430, 70
    parts = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{e(title)}" xmlns="http://www.w3.org/2000/svg" font-family="system-ui, sans-serif">']
    parts.append(f'<text x="24" y="34" font-size="15" fill="var(--ink-3)">{e(title)}</text>')
    parts.append(f'<text x="{W-24}" y="34" font-size="15" text-anchor="end" fill="var(--accent)">{e(badge)}</text>')
    for i, (lab, val, disp) in enumerate(rows):
        yy = y + i * 86
        w = maxw * val / 500
        parts.append(f'<text x="{x0-14}" y="{yy+26}" font-size="15" text-anchor="end" fill="var(--ink)">{e(lab)}</text>')
        parts.append(f'<rect x="{x0}" y="{yy}" width="{maxw}" height="34" rx="4" fill="var(--track)"/>')
        col = "var(--accent-2)" if i == 2 else "var(--accent)"
        parts.append(f'<rect x="{x0}" y="{yy}" width="{w:.1f}" height="34" rx="4" fill="{col}"/>')
        parts.append(f'<text x="{x0+w+10:.1f}" y="{yy+24}" font-size="17" font-weight="700" fill="var(--ink)">{disp}</text>')
    parts.append(f'<line x1="{x0}" y1="{y+3*86-18}" x2="{x0+maxw}" y2="{y+3*86-18}" stroke="var(--rule)"/>')
    parts.append('</svg>')
    return "".join(parts)

def svg_duck(lang):
    L = {
        "ko": ("오리 모델 하나 — 큰 덩어리 16개 + 작은 조각 37개", "큰 덩어리", "작은 조각", "움직이기까지 4시간 · 아티스트 한 달"),
        "en": ("One duck model — 16 big chunks + 37 small pieces", "Big chunks", "Small pieces", "4 hours to animate · a month of artist work"),
        "zh": ("一只鸭子模型 — 大块 16 个 + 小片 37 个", "大块", "小片", "做完并动起来 4 小时 · 画师一个月"),
        "ja": ("アヒル 1 モデル — 大きな塊 16＋小さな破片 37", "大きな塊", "小さな破片", "動かすまで 4 時間 · 画家 1 か月"),
    }[lang]
    title, la, lb, foot = L
    W, H = 760, 260
    p = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{e(title)}" xmlns="http://www.w3.org/2000/svg" font-family="system-ui, sans-serif">']
    p.append(f'<text x="24" y="32" font-size="15" fill="var(--ink-3)">{e(title)}</text>')
    # left: 16 big chunks (4x4)
    for i in range(16):
        cx = 60 + (i % 4) * 34
        cy = 66 + (i // 4) * 34
        p.append(f'<rect x="{cx}" y="{cy}" width="26" height="26" rx="3" fill="var(--accent-2)" opacity="0.85"/>')
    p.append(f'<text x="124" y="206" font-size="14" text-anchor="middle" fill="var(--ink)">{e(la)}</text>')
    p.append(f'<text x="124" y="232" font-size="26" font-weight="700" text-anchor="middle" fill="var(--ink)">16</text>')
    # right: 37 small pieces
    for i in range(37):
        cx = 300 + (i % 10) * 20
        cy = 64 + (i // 10) * 22
        p.append(f'<rect x="{cx}" y="{cy}" width="13" height="13" rx="2" fill="var(--accent)" opacity="0.85"/>')
    p.append(f'<text x="400" y="206" font-size="14" text-anchor="middle" fill="var(--ink)">{e(lb)}</text>')
    p.append(f'<text x="400" y="232" font-size="26" font-weight="700" text-anchor="middle" fill="var(--ink)">37</text>')
    p.append(f'<line x1="270" y1="60" x2="270" y2="200" stroke="var(--rule)"/>')
    p.append(f'<text x="{W-24}" y="{H-24}" font-size="13" text-anchor="end" fill="var(--ink-3)">{e(foot)}</text>')
    p.append('</svg>')
    return "".join(p)

def svg_price(lang):
    L = {
        "ko": ("지금까지의 요금제 — 화면의 세 카드", ["3만 원", "10만 원", "30만 원"], "돈만 내면 누구나 쓸 수 있었다"),
        "en": ("Plans so far — the three cards on screen", ["30,000 won", "100,000 won", "300,000 won"], "anyone could buy in"),
        "zh": ("此前的订阅 — 屏幕上的三张卡", ["3 万韩元", "10 万韩元", "30 万韩元"], "只要付钱谁都能用"),
        "ja": ("これまでのプラン — 画面の 3 枚のカード", ["3 万ウォン", "10 万ウォン", "30 万ウォン"], "払えば誰でも使えた"),
    }[lang]
    title, cards, foot = L
    W, H = 760, 220
    p = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{e(title)}" xmlns="http://www.w3.org/2000/svg" font-family="system-ui, sans-serif">']
    p.append(f'<text x="24" y="30" font-size="15" fill="var(--ink-3)">{e(title)}</text>')
    for i, c in enumerate(cards):
        x = 24 + i * 244
        p.append(f'<rect x="{x}" y="52" width="224" height="100" rx="8" fill="var(--paper-2)" stroke="var(--rule)"/>')
        p.append(f'<text x="{x+112}" y="110" font-size="26" font-weight="700" text-anchor="middle" fill="var(--ink)">{e(c)}</text>')
    p.append(f'<text x="{W-24}" y="{H-18}" font-size="13" text-anchor="end" fill="var(--accent)">{e(foot)}</text>')
    p.append('</svg>')
    return "".join(p)

def svg_gate(lang):
    L = {
        "ko": ("보이저 문 — 세 단계 필터", ["개인 신청", "최고 요금제", "기업 등록 → 초대"], "불가", "불가", "가능"),
        "en": ("The Voyager gate — three filters", ["Individual", "Top-tier plan", "Company registers → invited"], "No", "No", "Yes"),
        "zh": ("Voyager 的门 — 三道过滤", ["个人申请", "最贵套餐", "企业登记 → 受邀"], "不可", "不可", "可以"),
        "ja": ("Voyager の門 — 三段のフィルター", ["個人の応募", "最上位プラン", "企業登録 → 招待"], "不可", "不可", "可能"),
    }[lang]
    title, labels, n1, n2, y1 = L
    W, H = 760, 190
    p = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{e(title)}" xmlns="http://www.w3.org/2000/svg" font-family="system-ui, sans-serif">']
    p.append(f'<text x="24" y="30" font-size="15" fill="var(--ink-3)">{e(title)}</text>')
    vals = [(labels[0], n1, False), (labels[1], n2, False), (labels[2], y1, True)]
    for i, (lab, mark, ok) in enumerate(vals):
        x = 24 + i * 244
        col = "var(--accent)" if ok else "var(--accent-2)"
        p.append(f'<rect x="{x}" y="52" width="224" height="104" rx="8" fill="var(--paper-2)" stroke="var(--rule)"/>')
        p.append(f'<text x="{x+112}" y="96" font-size="16" text-anchor="middle" fill="var(--ink)">{e(lab)}</text>')
        p.append(f'<text x="{x+112}" y="132" font-size="18" font-weight="700" text-anchor="middle" fill="{col}">{e(mark)}</text>')
    p.append('</svg>')
    return "".join(p)

def svg_ladder(lang):
    L = {
        "ko": ("앤트로픽 모델 계단 — 화면에 적힌 대로", ["Model 6 = Opus 5.6", "Model 7", "Model 8 (훈련 완료)"], "제한된 사용자 먼저", "2026-12-03"),
        "en": ("Anthropic model ladder — as shown on screen", ["Model 6 = Opus 5.6", "Model 7", "Model 8 (trained)"], "limited users first", "2026-12-03"),
        "zh": ("Anthropic 模型阶梯 — 按屏幕所示", ["Model 6 = Opus 5.6", "Model 7", "Model 8（已训练完）"], "先给有限用户", "2026-12-03"),
        "ja": ("Anthropic モデルの階段 — 画面の記載どおり", ["Model 6 = Opus 5.6", "Model 7", "Model 8（訓練完了）"], "限定ユーザーに先に", "2026-12-03"),
    }[lang]
    title, steps, note, date = L
    W, H = 760, 300
    p = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{e(title)}" xmlns="http://www.w3.org/2000/svg" font-family="system-ui, sans-serif">']
    p.append(f'<text x="24" y="30" font-size="15" fill="var(--ink-3)">{e(title)}</text>')
    for i, s in enumerate(steps):
        x = 60 + i * 220
        h = 150 - i * 34
        yy = 250 - h
        col = "var(--accent-2)" if i == 2 else ("var(--accent)" if i == 1 else "var(--track)")
        p.append(f'<rect x="{x}" y="{yy}" width="180" height="{h}" rx="6" fill="{col}"/>')
        p.append(f'<text x="{x+90}" y="{yy-12}" font-size="15" text-anchor="middle" fill="var(--ink)">{e(s)}</text>')
    p.append(f'<text x="24" y="282" font-size="13" fill="var(--ink-3)">{e(date)} · {e(note)}</text>')
    p.append('</svg>')
    return "".join(p)

CHARTS = {"price": svg_price, "cpu": svg_cpu, "duck": svg_duck, "gate": svg_gate, "ladder": svg_ladder}


def page(lang, transcript_paras, anatomy):
    t = T[lang]
    pre = "" if lang == "ko" else "../"
    home = f"https://{OWNER}.github.io/{SLUG}/"
    script_items = "".join(
        f'<p>{e(p)}</p>' if isinstance(p, str) else "" for p in transcript_paras)
    tl = "".join(
        f'<div class="tl-row"><span class="tl-time">{e(a)}</span><div><div class="tl-title">{e(b)}</div></div></div>'
        for a, b in t["timeline"])
    kpis = "".join(
        f'<div class="kpi"><span class="v">{e(v)}</span><span class="k">{e(k)}</span></div>' for v, k in t["kpis"])
    toc = "".join(f'<a href="#{i}">{e(lab)}</a>' for i, lab in t["toc"])
    sw_links = []
    for l in LANGS:
        if l == lang:
            href = ""
        elif lang == "ko":
            href = {"ko": "", "en": "en/", "zh": "zh/", "ja": "ja/"}[l]
        elif l == "ko":
            href = "../"
        else:
            href = f"../{l}/"
        sw_links.append(f'<a class="{"on" if l == lang else ""}" href="{href}">{LANG_LABEL[l]}</a>')
    sw_html = "".join(sw_links)

    claims_rows = "".join(
        f'<tr><td>{e(a)}</td><td>{e(b)}</td><td>{e(c)}</td></tr>' for a, b, c in t["claims"])
    claims_th = "".join(f'<th>{e(x)}</th>' for x in t["claims_th"])
    anat_th = "".join(f'<th>{e(x)}</th>' for x in t["anatomy_th"])
    anat_rows = "".join(f'<tr><td>{e(a)}</td><td>{e(b)}</td></tr>' for a, b in anatomy["rows"][lang])
    s10_p = t["s10_p"].replace("{ANATOMY_P}", e(anatomy["p"][lang]))
    s10_note = t["s10_note"].replace("{ANATOMY_NOTE}", e(anatomy["note"][lang]))

    charts = {k: fn(lang) for k, fn in CHARTS.items()}

    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(T[lang]['h1a'])} — {e(T[lang]['h1em'])} · {e(VIDEO_TITLE)}</title>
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
      <dt>{e(t['meta_src'])}</dt><dd>{e(CHANNEL)}<br>「{e(VIDEO_TITLE)}」</dd>
      <dt>{e(t['meta_pub'])}</dt><dd>{PUBLISHED} · {e(t['meta_dur'])} {DURATION}</dd>
      <dt>{e(t['meta_sub'])}</dt><dd>{e(t['meta_subv'])}</dd>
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
  <div class="chartwrap">{charts['price']}</div>
  <p>{e(t['s2_p3'])}</p>
</section>

<section id="s3">
  <h2><span class="num">03</span>{e(t['s3_t'])}</h2>
  <p>{e(t['s3_p1'])}</p>
  <p>{e(t['s3_p2'])}</p>
  <p>{e(t['s3_p3'])}</p>
</section>

<section id="s4">
  <h2><span class="num">04</span>{e(t['s4_t'])}</h2>
  <p>{e(t['s4_p1'])}</p>
  <p>{e(t['s4_p2'])}</p>
  <div class="chartwrap">{charts['cpu']}<p class="chartcap">{e(t['s4_cap'])}</p></div>
  <div class="note"><b>note</b> {e(t['s4_note'])}</div>
</section>

<section id="s5">
  <h2><span class="num">05</span>{e(t['s5_t'])}</h2>
  <p>{e(t['s5_p1'])}</p>
  <p>{e(t['s5_p2'])}</p>
  <div class="chartwrap">{charts['duck']}<p class="chartcap">{e(t['s5_cap'])}</p></div>
</section>

<section id="s6">
  <h2><span class="num">06</span>{e(t['s6_t'])}</h2>
  <p>{e(t['s6_p1'])}</p>
  <div class="chartwrap">{charts['gate']}<p class="chartcap">{e(t['s6_cap'])}</p></div>
  <p>{e(t['s6_p2'])}</p>
  <p>{e(t['s6_p3'])}</p>
</section>

<section id="s7">
  <h2><span class="num">07</span>{e(t['s7_t'])}</h2>
  <p>{e(t['s7_p1'])}</p>
  <p>{e(t['s7_p2'])}</p>
  <p class="small">{e(t['s7_cap'])}</p>
</section>

<section id="s8">
  <h2><span class="num">08</span>{e(t['s8_t'])}</h2>
  <p>{e(t['s8_p1'])}</p>
  <p>{e(t['s8_p2'])}</p>
  <div class="chartwrap">{charts['ladder']}</div>
  <p>{e(t['s8_p3'])}</p>
</section>

<section id="s9">
  <h2><span class="num">09</span>{e(t['s9_t'])}</h2>
  <p>{e(t['s9_p'])}</p>
  <div class="tablewrap"><table>
    <thead><tr>{claims_th}</tr></thead>
    <tbody>{claims_rows}</tbody>
  </table></div>
  <p class="small">{e(t['s9_note'])}</p>
</section>

<section id="s10">
  <h2><span class="num">10</span>{e(t['s10_t'])}</h2>
  <p>{s10_p}</p>
  <div class="tablewrap"><table>
    <thead><tr>{anat_th}</tr></thead>
    <tbody>{anat_rows}</tbody>
  </table></div>
  <h3>{e(t['s10_tl_h'])}</h3>
  <div class="timeline">{tl}</div>
  <p class="small">{s10_note}</p>
</section>

<section id="s11">
  <h2><span class="num">11</span>{e(t['s11_t'])}</h2>
  <p>{e(t['s11_p'])}</p>
  <details class="script">
    <summary>{e(t['script_sum'])}</summary>
    <div id="scriptBody">{script_items if lang == 'ko' else script_items}</div>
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
    # transcript paragraphs (original Korean)
    import json
    tr_src = (ROOT / "transcript.js").read_text(encoding="utf-8") if (ROOT / "transcript.js").exists() else None
    paras = []
    if tr_src and "[" in tr_src:
        paras = json.loads(tr_src[tr_src.index("["): tr_src.rindex("]") + 1])
    if not paras:
        paras = ["(transcript missing)"]

    anatomy = json.loads((ROOT / "scripts" / "anatomy.json").read_text(encoding="utf-8"))

    for lang in LANGS:
        out = ROOT / ("index.html" if lang == "ko" else f"{lang}/index.html")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(lang, paras, anatomy), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
