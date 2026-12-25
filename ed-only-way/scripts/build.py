#!/usr/bin/env python3
"""ed-only-way · 4-locale teardown page builder.

Run: python3 scripts/build.py
"""
import html
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OWNER = "dogebi"
SLUG = "ed-only-way"
VIDEO_ID = "MU72qlHDEC8"
DATE = "2026.12.25"
CHANNEL = "애드(ED)"
VIDEO_TITLE = "원하는 걸 이루는 유일한 방법"
PUBLISHED = "2026.12.24"
DURATION = "4:51"
LANGS = ["ko", "en", "zh", "ja"]
LANG_LABEL = {"ko": "KO", "en": "EN", "zh": "中文", "ja": "日本語"}


def e(s):
    return html.escape(str(s), quote=False)


T = {}

T["ko"] = {
    "topbar": f"영상 해부 노트 / {DATE}",
    "kicker": "영상 해부 · 자기계발 에세이",
    "h1a": "노력이 아니라",
    "h1b": "현실을 봐야 한다 —",
    "h1em": "원하는 걸 이루는 유일한 방법",
    "lede": "대부분은 ‘노력 = 원하는 걸 이룬다’ 공식을 쓴다. 영상은 수백 명의 대가를 들으며 얻은 다른 공식을 말한다. ‘현실 = 원하는 걸 이룬다’, 정확히는 나에 대한 이해와 세상에 대한 이해를 합쳐야 한다는 것이다. 레이 달리오와 나발 라비칸트를 인용해 현실을 똑바로 보는 두 가지 방법, 고통 쪽으로 가기와 에고 걷어내기를 저자 자신의 사례로 풀어낸다.",
    "meta_pub": "공개",
    "meta_dur": "길이",
    "meta_sub": "주제",
    "meta_subv": "현실 직시 · 고통 · 에고 · MVP",
    "toc_title": "목차",
    "toc": [
        ("s1", "한눈에"),
        ("s2", "두 공식"),
        ("s3", "방법 1 · 고통 쪽으로"),
        ("s4", "저자 사례 — 1,000명과 0명"),
        ("s5", "방법 2 · 에고 걷어내기"),
        ("s6", "세 가지 예 — 체스·딸깍·우주 먼지"),
        ("s7", "화면에 나온 인용"),
        ("s8", "영상 해부"),
        ("s9", "교차검증과 한계"),
        ("s10", "전체 스크립트"),
    ],
    "s1_t": "한눈에",
    "s1_p": "영상은 4분 51초, 챕터는 둘이다. 1장 고통, 2장 에고. 논지는 한 줄로 모인다. 원하는 걸 이루는 공식은 ‘노력’이 아니라 ‘현실’이고, 현실을 똑바로 보는 방법은 고통을 회피하지 않는 것과 자아·욕망·두려움을 얇게 걷어내는 것이다.",
    "kpis": [
        ("4:51", "영상 길이 · 챕터 2개 (고통 · 에고)"),
        ("2", "현실을 똑바로 보는 방법"),
        ("1,000명", "저자의 첫 전자책(1만 원) 첫 주 구매자 수"),
        ("0명", "반년 개발한 앱의 런칭 첫 주 유료 구매자 수"),
    ],
    "s1_small": "수치는 모두 영상 발화와 화면 그래픽에서 옮긴 값이다. 저자의 사례는 자기 보고이며 검증된 지표가 아니다.",
    "s2_t": "두 공식",
    "s2_p1": "영상은 두 공식을 맞세운다. 대부분의 사람이 쓰는 공식은 ‘노력 = 원하는 걸 이룬다’다. 저자도 그랬다고 말한다. 그런데 수백 명의 대가들 팟캐스트를 들어보니 그들이 쓰는 공식은 완전히 달랐다고 한다.",
    "s2_p2": "대가들의 공식은 ‘현실 = 원하는 걸 이룬다’다. 조금 더 정확히는 나에 대한 이해와 세상에 대한 이해를 합쳐야 원하는 걸 이룰 수 있다는 것. 그래서 영상은 레이 달리오와 나발 라비칸트의 인사이트를 빌려 현실을 똑바로 보는 두 가지 방법을 설명한다.",
    "s2_cap": "그림 재구성 — 영상이 말하는 두 공식",
    "s2_note": "첫 문장은 영상 도입부의 말이다. “노력하지 말고 현실을 직시해야 돼요.”",
    "s3_t": "방법 1 · 고통 쪽으로",
    "s3_p1": "레이 달리오의 『원칙』에는 이런 구절이 나온다. “고통을 피하지 말고 고통 쪽으로 가라.” 나발 라비칸트도 같은 말을 한다. 그리고 이렇게 정의한다. 고통은 현실을 더 이상 부정할 수 없게 된 순간이다.",
    "s3_p2": "대가들의 팟캐스트를 들어보면 다 비슷하게 고통을 직시하라고 말한다. 이유는 단순하다. 내가 고통을 느낄 때가 현실을 똑바로 마주하는 순간이기 때문이다.",
    "s3_cap": "그림 재구성 — 화면에 나온 『원칙』 카드 (1.7 Pain + Reflection = Progress, 화면 인용)",
    "s3_quote": "고통은 현실을 더 이상 부정할 수 없게 된 순간이다. — 영상 발화",
    "s3_p3": "그래서 판단을 내릴 때는 고통으로 가는 쪽을 고른다. 고통이 있는 곳에 현실도 같이 있기 때문이다. 영상은 이 순환을 이렇게 정리한다. 최대한 빠르게 고통을 받고, 성찰하고, 다시 가설을 세우고, 다시 빠르게 고통을 느끼러 가는 것. 이 반복이 남는 문장은 “최대한 빠르게, 최소한의 기능으로 시장에 빠르게 던져보자”이다.",
    "s3_cap2": "그림 재구성 — 고통을 빠르게 겪는 순환 (MVP 루프)",
    "s4_t": "저자 사례 — 1,000명과 0명",
    "s4_p1": "저자는 1인 사업을 시작하고 첫 전자책을 런칭했을 때 생각보다 잘 됐다고 말한다. 1만 원에 팔기 시작했는데 첫 주에 천 명이 넘는 사람이 구매했다. 솔직히 좀 놀랍기도 했다고 덧붙인다.",
    "s4_p2": "첫 서비스가 잘 팔리다 보니 개발하고 있던 앱 서비스도 잘 팔릴 거라는 망상을 했다. 반년 정도 개발해 런칭할 때는 ‘인생 폈다’는 생각까지 했다. 그런데 런칭하고 첫 주에 아무도 유료 구매를 하지 않았다. 상상 속의 현실이 완전히 무너진 순간이다.",
    "s4_p3": "지금 생각해 보면 서비스가 사람들의 문제를 제대로 해결해 줬는지, 그 문제가 지금 당장 해결해야 했던 것인지에 대한 답이 ‘아니었다’는 것이다. 첫 서비스가 워낙 잘 팔리다 보니 그냥 망상을 해버린 것이라고 말한다. 시장에서 처맞아 보니까 그제서야 현실이 똑바로 보였다고 한다.",
    "s4_cap": "그림 재구성 — 저자가 말한 두 번의 런칭 (첫 전자책 1,000명 · 앱 첫 주 0명)",
    "s4_p4": "이때부터 모토가 바뀐다. “최대한 빠르게, 최소한의 기능으로 시장에 빠르게 던져보자.” 괜히 사업에서 MVP라는 말이 생긴 게 아니라는 것이다. 최소 기능을 만들고 최대한 빠르게 시장에 보내고, 시장 반응을 기반으로 개선하거나 피벗한다. 그래야 현실을 최대한 빠르게 볼 수 있다.",
    "s4_cap2": "그림 재구성 — 영상이 말한 MVP의 정의",
    "s5_t": "방법 2 · 에고 걷어내기",
    "s5_p1": "두 번째 방법은 한 문장으로 압축된다. “에고는 진실을 마주하기 싫어한다.” 나발 라비칸트는 이렇게 말한다. 에고가 작을수록, 반응이 덜 조건화될수록, 결과에 대한 욕심이 적을수록 현실을 똑바로 볼 수 있게 된다고.",
    "s5_p2": "레이 달리오는 슈드(should) 대신 이스(is)를 쓰라고 한다. “이렇게 해야만 한다”가 아니라 “이렇다”라고 말하라는 것. 영상 화면에도 should가 어두워지고 is가 노랗게 강조되는 장면이 나온다.",
    "s5_cap": "그림 재구성 — 화면의 should / is (노란색으로 강조된 쪽이 is)",
    "s5_cap2": "그림 재구성 — 나발 라비칸트의 세 조건 (화면 자막 그대로)",
    "s5_p3": "그래서 현실을 똑바로 보려면 자아와 욕망, 두려움을 얇게 걷어내야 한다. 영상은 이를 ‘연습’이라고 부른다. 내가 아무것도 안 이뤄도 괜찮다, 아무것도 얻고 싶지 않다는 쪽으로 계속 가는 연습을 하라고 말한다.",
    "s6_t": "세 가지 예 — 체스·딸깍·우주 먼지",
    "s6_p1": "에고가 현실을 가리는 현상은 일상에서도 계속 보인다. 영상은 세 가지 예를 든다.",
    "s6_ex": [
        ("체스와 바둑", "남의 수가 더 잘 보이는 이유는 내가 그 게임을 이겨야 한다는 욕망이 없기 때문이다. 욕망이 없으면 좋은 수가 더 잘 보인다. 영상은 남의 체스와 바둑에 훈수를 더 잘 두듯이 내 사업에도 훈수를 둘 수 있게 된다고 말한다."),
        ("월 천만 원 딸깥", "그런 강의에 속는 분들은 돈을 벌고 싶다는 욕망이 너무 크다. 그래서 상식적으로 생각하는 힘을 잃어버린다. 딸깍으로 월 몇천을 벌 수 있으면 굳이 마케팅 캠페인을 만들고 유튜브에서 광고를 해서 수강생을 모을 필요가 없는데도, 그 욕망이 상식을 가려 버린다는 것이다."),
        ("우주에 먼지", "저자는 자아가 커질 때마다 스스로에게 상기시킨다고 한다. 나는 우주에 먼지고, 죽으면 가진 모든 것이 사라지고, 삶은 아무 의미도 없으며, 하는 사업도 핸드폰으로 하는 타이쿤 게임과 다를 게 없다는 것이다."),
    ],
    "s6_p2": "그렇게 욕망과 자아와 두려움을 걷어내다 보면 현실을 더 똑바로 볼 수 있다. 어떤 비대한 자아가 사라지기 시작하면 그때부터 현실이 있는 그대로 보이게 된다는 것이 영상의 결론이다.",
    "s6_cap": "그림 재구성 — 자아가 커질 때마다 저자가 스스로에게 하는 세 가지 상기",
    "s7_t": "화면에 나온 인용",
    "s7_p": "영상에 실제로 등장한 인용과 출처, 그리고 페이지 작성 시 확인한 범위를 나눠 둔다.",
    "quote_th": ["화면에 나온 것", "출처 층위", "확인 · 한계"],
    "quote_rows": [
        ("1.7 Pain + Reflection = Progress / a. Go to the pain rather than avoid it. (카드)", "레이 달리오 『원칙』(Principles) 영문판 본문 — 영상 화면 인용", "화면에 보인 부분만 옮김. 문장 뒷부분은 화자가 가려 판독 불가"),
        ("고통을 피하지 말고 고통 쪽으로 가라", "저자의 한국어 요약 발화", "원문 직역이 아니라 저자의 말"),
        ("에고는 진실을 마주하기 싫어한다", "나발 라비칸트 인용 (영상 발화)", "영상이 말한 표현. 원문 출처 표기 없음"),
        ("에고가 작을수록 · 반응이 덜 조건화될수록 · 결과에 대한 욕심이 적을수록", "나발 라비칸트 인용 (화면 자막)", "화면 자막 그대로"),
        ("슈드(should) 대신 이스(is)", "레이 달리오 『원칙』 — 영상 발화", "책의 구절. 페이지에 원문 쪽수는 없음"),
        ("첫 전자책 1만 원 · 첫 주 1,000명 · 앱 반년 개발 · 첫 주 0명", "저자 자기 보고 (영상 발화)", "제3자 검증 없음"),
    ],
    "s7_note": "참고 — 영상 설명란은 비어 있고 챕터는 영상 안의 CHAPTER 1/2 카드로만 제공된다. 화면에 나온 인물 사진(레이 달리오·나발 라비칸트)은 페이지에 싣지 않고 이름 카드로만 표기했다.",
    "s9_t": "교차검증과 한계",
    "s9_p": "영상이 말한 내용과, 이 페이지를 쓰면서 확인한 범위를 나눠 적는다.",
    "s9_th": ["항목", "확인 · 한계"],
    "s9_rows": [
        ("『원칙』 1.7과 나발 라비칸트 인용", "화면·발화 그대로 옮김. 책 원문 전체와는 대조하지 않음"),
        ("주장의 근거", "저자 경험과 인용에 기댐. 통계나 실험은 없음"),
        ("1,000명 · 0명 · 1만 원 · 반년", "저자 자기 보고. 검증된 지표 아님"),
        ("자동 자막 원문", "오인식 포함 — 예: “노력 이콜 원하는 걸 이룬다”의 ‘이콜’은 ‘=’"),
        ("샷 수 · 템포 등 영상 해부 값", "자동 추정. 분류 결과는 참고용"),
        ("영상 설명란 · 챕터", "설명란은 비어 있음. 챕터는 화면의 CHAPTER 1/2 카드에서 확인"),
    ],
    "s9_note": "참고 — 4분 51초짜리 짧은 에세이이다. 체스·딸깍 광고·우주 먼지 세 예는 모두 저자의 비유이지 검증된 사실이 아니다.",
    "s8_t": "영상 해부",
    "s8_p": "{ANATOMY_P}",
    "anatomy_th": ["항목", "값"],
    "anatomy_rows": "{ANATOMY_ROWS}",
    "s8_tl_h": "구간별 타임라인",
    "timeline": [
        ("00:00", "도입 — 노력이 아니라 현실. 대가들의 다른 공식"),
        ("00:26", "레이 달리오 · 나발 라비칸트, 현실을 보는 두 가지 방법 예고"),
        ("00:34", "CHAPTER 1 고통 — 『원칙』 1.7 카드, “고통 쪽으로 가라”"),
        ("00:58", "저자 사례 — 전자책 1만 원 · 첫 주 1,000명"),
        ("01:17", "앱 반년 개발 → 런칭 첫 주 0명 → 망상이 무너짐"),
        ("01:58", "모토 — 최대한 빠르게, 최소 기능으로 시장에 (MVP)"),
        ("02:26", "고통으로 가는 판단, 성찰·가설·재시도 반복"),
        ("02:38", "CHAPTER 2 에고 — “에고는 진실을 마주하기 싫어한다”"),
        ("02:55", "슈드 대신 이스 — should → is"),
        ("03:05", "예 — 체스·바둑 훈수, 월 천만 원 딸깍"),
        ("03:56", "자아·욕망·두려움을 얇게 걷어내기"),
        ("04:05", "자아가 커질 때마다 우주 먼지 상기 — 사업도 타이쿤 게임"),
        ("04:33", "연습 — 아무것도 안 이뤄도 괜찮다, 현실이 있는 그대로 보임"),
    ],
    "s8_note": "{ANATOMY_NOTE}",
    "s10_t": "전체 스크립트",
    "s10_p": "자동 자막을 문단 단위로 정리한 원문(한국어)이다. 오인식이 있으니 본문과 대조해 읽으세요.",
    "script_sum": "스크립트 펼치기",
    "footer_a": "원본 영상",
    "footer_b": "영상 해부 · 정리",
    "footer_c": "수치는 영상 발화·화면 그래픽 인용이며 측정·검증하지 않았습니다. 자동 AI 생성 판별은 참고용입니다.",
    "rights": "이 페이지는 원본 영상의 발화와 구성을 요약한 2차 노트입니다. 모든 그림은 SVG로 다시 그린 재구성이며, 영상 프레임·인물 사진은 사용하지 않았습니다. 원 저작자가 원하면 즉시 내리겠습니다.",
}

T["en"] = {
    "topbar": f"Video teardown note / {DATE}",
    "kicker": "Video teardown · self-improvement essay",
    "h1a": "Not effort but reality —",
    "h1b": "the only way to get",
    "h1em": "what you want",
    "lede": "Most people run on the formula ‘effort = getting what you want’. Having listened to hundreds of masters, the author names a different one: ‘reality = getting what you want’ — more precisely, understanding yourself plus understanding the world. Quoting Ray Dalio and Naval Ravikant, the video lays out two ways to see reality straight, go toward pain and strip away the ego, through the author’s own launch story.",
    "meta_pub": "Published",
    "meta_dur": "Length",
    "meta_sub": "Topics",
    "meta_subv": "facing reality · pain · ego · MVP",
    "toc_title": "Contents",
    "toc": [
        ("s1", "At a glance"),
        ("s2", "Two formulas"),
        ("s3", "Method 1 · go toward pain"),
        ("s4", "The author’s story — 1,000 and 0"),
        ("s5", "Method 2 · strip the ego"),
        ("s6", "Three examples — chess, clicks, dust"),
        ("s7", "Quotes on screen"),
        ("s8", "Anatomy"),
        ("s9", "Cross-checks and limits"),
        ("s10", "Full script"),
    ],
    "s1_t": "At a glance",
    "s1_p": "The video runs 4:51 with two chapters: 1 pain, 2 ego. The argument packs into one line — the formula for getting what you want is not effort but reality, and seeing reality straight means not avoiding pain and thinning out ego, desire and fear.",
    "kpis": [
        ("4:51", "Video length · 2 chapters (pain · ego)"),
        ("2", "ways to see reality straight"),
        ("1,000", "buyers in the first week of the author’s first e-book (₩10,000)"),
        ("0", "paying buyers in the launch week of an app built for six months"),
    ],
    "s1_small": "All figures are taken from the narration and on-screen graphics. The author’s case is self-reported and not independently verified.",
    "s2_t": "Two formulas",
    "s2_p1": "The video sets two formulas against each other. The one most people use is ‘effort = getting what you want’ — the author says he used it too. But listening to podcasts of hundreds of masters, he found their formula was completely different.",
    "s2_p2": "Theirs is ‘reality = getting what you want’. More precisely, you have to combine understanding yourself with understanding the world. Using Ray Dalio and Naval Ravikant, the video then gives two ways to see reality straight.",
    "s2_cap": "Redrawn — the two formulas the video names",
    "s2_note": "The opening line of the video: “Don’t push harder — face reality.”",
    "s3_t": "Method 1 · go toward pain",
    "s3_p1": "Ray Dalio’s Principles carries this line: “Go to the pain rather than avoid it.” Naval Ravikant says the same, and defines it: pain is the moment reality can no longer be denied.",
    "s3_p2": "Listen to the masters and they all say the same thing — confront pain. The reason is simple: the moment you feel pain is the moment you face reality straight.",
    "s3_cap": "Redrawn — the Principles card shown on screen (1.7 Pain + Reflection = Progress, quoted)",
    "s3_quote": "Pain is the moment reality can no longer be denied. — narration",
    "s3_p3": "So when a decision comes, pick the route toward pain — reality sits in the same place as pain. The video turns it into a loop: feel pain as fast as possible, reflect, form a new hypothesis, go feel pain again. What stays is the motto: “as fast as possible, with the minimum of features, throw it at the market.”",
    "s3_cap2": "Redrawn — the loop the video describes (the MVP loop)",
    "s4_t": "The author’s story — 1,000 and 0",
    "s4_p1": "Starting a one-person business, the author launched a first e-book and it went better than expected. Priced at ₩10,000, it sold to more than a thousand people in the first week. He adds that he was honestly a little surprised.",
    "s4_p2": "Because the first product sold so well, he imagined the app he was building would sell too. After about six months of development, at launch he even thought he had made it. In the first week nobody paid.",
    "s4_p3": "Looking back, the answer to two questions was no: did the service actually solve people’s problem, and was that problem urgent right now? The first product had sold so well that he simply fantasised. Only after the market beat him up did reality become visible.",
    "s4_cap": "Redrawn — the author’s two launches (e-book 1,000 in week one · app 0 in week one)",
    "s4_p4": "From then on the motto changed: “as fast as possible, with the minimum of features, throw it at the market.” That is why business invented the word MVP. Build the smallest thing, ship it fast, then improve or pivot on the market’s reaction — that is the only way to see reality quickly.",
    "s4_cap2": "Redrawn — the definition of MVP the video gives",
    "s5_t": "Method 2 · strip the ego",
    "s5_p1": "The second method compresses into one sentence: “The ego does not want to face the truth.” Naval Ravikant puts it this way — the smaller the ego, the less conditioned the reaction, the less greed for the outcome, the more clearly you see reality.",
    "s5_p2": "Ray Dalio says to write is instead of should: not “this is how it must be” but “this is how it is”. On screen, should dims and is turns yellow.",
    "s5_cap": "Redrawn — should / is from the screen (yellow is the emphasised is)",
    "s5_cap2": "Redrawn — Naval Ravikant’s three conditions (as captioned on screen)",
    "s5_p3": "So to see reality straight you have to thin out ego, desire and fear. The video calls it practice: keep moving toward “it is fine if I achieve nothing” and “I don’t want to gain anything”.",
    "s6_t": "Three examples — chess, clicks, dust",
    "s6_p1": "The ego hiding reality shows up constantly in daily life. The video gives three examples.",
    "s6_ex": [
        ("Chess and baduk", "You see other people’s moves better because you have no desire to win their game. Without desire the good move is clearer. The video says you then coach your own business the way you coach someone else’s game."),
        ("The ₩10M-a-month click", "People who fall for those courses want money too much, so they lose the ability to think plainly. If a click could make tens of millions a month, there would be no need to run a marketing campaign and YouTube ads to gather students — but the desire hides that common sense."),
        ("Dust in the universe", "Whenever his ego grows, the author reminds himself: I am dust in the universe, when I die everything I own disappears, life has no meaning, and this business is nothing but a tycoon game on a phone."),
    ],
    "s6_p2": "Thinning out desire, ego and fear is what lets you see reality more clearly. Once some bloated ego starts to disappear, reality shows itself as it is — that is the video’s conclusion.",
    "s6_cap": "Redrawn — the three reminders the author gives himself when his ego grows",
    "s7_t": "Quotes on screen",
    "s7_p": "The quotes that actually appear, their source layer, and the limits found while writing this page.",
    "quote_th": ["What is on screen", "Source layer", "Check / limit"],
    "quote_rows": [
        ("1.7 Pain + Reflection = Progress / a. Go to the pain rather than avoid it. (card)", "Ray Dalio, Principles (English edition) — quoted from the screen", "Only the visible part is copied; the speaker covers the rest"),
        ("‘Go to the pain rather than avoid it’ in Korean", "the author’s Korean paraphrase", "not a literal translation — his words"),
        ("The ego does not want to face the truth", "Naval Ravikant, quoted in narration", "phrasing as spoken; no original citation given"),
        ("smaller ego · less conditioned reaction · less greed for the outcome", "Naval Ravikant, quoted in on-screen caption", "as captioned on screen"),
        ("write is instead of should", "Ray Dalio, Principles — narration", "given as a passage; no page number on the page"),
        ("e-book ₩10,000 · 1,000 buyers week one · app built six months · 0 in week one", "author’s self-report (narration)", "no third-party verification"),
    ],
    "s7_note": "Note — the description is empty and the chapters exist only as on-screen CHAPTER 1/2 cards. The portraits shown in the video (Ray Dalio, Naval Ravikant) are not shipped here; they appear as name cards only.",
    "s9_t": "Cross-checks and limits",
    "s9_p": "What the video claims, set apart from what could be checked while writing this page.",
    "s9_th": ["Item", "Check · limit"],
    "s9_rows": [
        ("Principles 1.7 and the Naval Ravikant quotes", "copied from the screen and narration; not compared against the full text"),
        ("Basis of the claims", "rests on the author’s experience and quotations; no statistics or experiments"),
        ("1,000 · 0 · ₩10,000 · six months", "author’s self-report; not a verified metric"),
        ("Auto-caption text", "contains mishearings — e.g. ‘이콜’ in the transcript is the spoken ‘=’"),
        ("Shot count, tempo and other anatomy values", "automatic estimates; the classifier is only a hint"),
        ("Description · chapters", "description is empty; chapters confirmed only from the CHAPTER 1/2 cards"),
    ],
    "s9_note": "Note — this is a 4:51 essay. The three examples (chess, the click course, cosmic dust) are the author’s metaphors, not verified facts.",
    "s8_t": "Anatomy",
    "s8_p": "{ANATOMY_P}",
    "anatomy_th": ["Item", "Value"],
    "anatomy_rows": "{ANATOMY_ROWS}",
    "s8_tl_h": "Timeline",
    "timeline": [
        ("00:00", "Opening — reality, not effort; the masters’ different formula"),
        ("00:26", "Ray Dalio and Naval Ravikant; two ways to see reality teased"),
        ("00:34", "CHAPTER 1 pain — the Principles 1.7 card, “go to the pain”"),
        ("00:58", "The author’s story — e-book ₩10,000 · 1,000 in week one"),
        ("01:17", "six months on an app → 0 in launch week → the fantasy collapses"),
        ("01:58", "motto — as fast as possible, minimum features (MVP)"),
        ("02:26", "choosing the pain route; reflect, hypothesise, repeat"),
        ("02:38", "CHAPTER 2 ego — “the ego does not want to face the truth”"),
        ("02:55", "is instead of should — should → is"),
        ("03:05", "examples — chess coaching, the ₩10M click"),
        ("03:56", "thinning out ego, desire and fear"),
        ("04:05", "dust in the universe; the business is a tycoon game"),
        ("04:33", "practice — it is fine to achieve nothing; reality as it is"),
    ],
    "s8_note": "{ANATOMY_NOTE}",
    "s10_t": "Full script",
    "s10_p": "The auto-caption, paragraph-split, in the original Korean. Mishearings exist; read it against the body.",
    "script_sum": "Show the script",
    "footer_a": "Source video",
    "footer_b": "Teardown · notes",
    "footer_c": "Figures are quoted from the narration and on-screen graphics and were not measured or verified. Any AI-generation verdict is a hint only.",
    "rights": "This is a second-hand note summarising the source video’s narration and layout. Every visual is an SVG redraw — no video frames and no photographs of people. The rights holder can ask for removal and it comes down immediately.",
}

T["zh"] = {
    "topbar": f"视频拆解笔记 / {DATE}",
    "kicker": "视频拆解 · 自我成长随笔",
    "h1a": "不是靠努力，",
    "h1b": "而是直面现实——",
    "h1em": "得到想要之物的唯一方法",
    "lede": "大多数人用的是「努力 = 得到想要的东西」这条公式。作者听完数百位大师的播客后，说出了另一条：「现实 = 得到想要的东西」——更准确地说，是把我对自己的理解和对世界的理解合在一起。视频借雷·达利欧与纳瓦尔·拉维坎特的洞见，用作者自己的两次发布经历，讲清直面现实的两条路：朝痛苦走，和削薄自我。",
    "meta_pub": "发布",
    "meta_dur": "时长",
    "meta_sub": "主题",
    "meta_subv": "直面现实 · 痛苦 · 自我 · MVP",
    "toc_title": "目录",
    "toc": [
        ("s1", "一眼看"),
        ("s2", "两条公式"),
        ("s3", "方法一 · 朝痛苦走"),
        ("s4", "作者的经历 — 1000 与 0"),
        ("s5", "方法二 · 削薄自我"),
        ("s6", "三个例子 — 围棋·点击·宇宙尘埃"),
        ("s7", "画面上的引用"),
        ("s8", "视频解剖"),
        ("s9", "交叉验证与局限"),
        ("s10", "全部文字稿"),
    ],
    "s1_t": "一眼看",
    "s1_p": "视频 4 分 51 秒，两章：第一章痛苦，第二章自我。论点能收成一句：得到想要之物的公式不是努力，而是现实；而看清现实的方法是不回避痛苦，以及把自我、欲望、恐惧削薄。",
    "kpis": [
        ("4:51", "视频时长 · 2 章（痛苦 · 自我）"),
        ("2", "看清现实的方法"),
        ("1000 人", "作者第一本电子书（1 万韩元）首周购买人数"),
        ("0 人", "开发半年的 App 上线首周付费人数"),
    ],
    "s1_small": "所有数字取自口播与画面图形。作者的经历属于自述，没有独立验证。",
    "s2_t": "两条公式",
    "s2_p1": "视频把两条公式摆在一起。大多数人用的是「努力 = 得到想要的东西」，作者说自己也曾如此。但听了数百位大师的播客后，他发现他们的公式完全不同。",
    "s2_p2": "他们的公式是「现实 = 得到想要的东西」。更准确地说，必须把对自己的理解和对世界的理解合起来。于是视频借雷·达利欧与纳瓦尔·拉维坎特的洞见，给出看清现实的两条路。",
    "s2_cap": "图的重绘 — 视频所说的两条公式",
    "s2_note": "视频开场第一句：「不要只是努力，要直面现实。」",
    "s3_t": "方法一 · 朝痛苦走",
    "s3_p1": "雷·达利欧《原则》里有这么一句：「不要回避痛苦，朝痛苦走。」纳瓦尔·拉维坎特也说同样的话，并给出定义：痛苦是现实再也无法被否认的那个瞬间。",
    "s3_p2": "听大师们的播客，说法都差不多：直面痛苦。理由很简单——感到痛苦的那一刻，就是正面看清现实的那一刻。",
    "s3_cap": "图的重绘 — 画面上的《原则》卡片（1.7 Pain + Reflection = Progress，画面引用）",
    "s3_quote": "痛苦是现实再也无法被否认的那个瞬间。 — 视频口播",
    "s3_p3": "所以做判断时，选通往痛苦的那一边，因为痛苦所在之处也有现实。视频把这个循环讲得很清楚：尽快承受痛苦，反思，重新立假设，再尽快去感受痛苦。留下来的一句口号是：「尽快、用最少的功能，把东西扔到市场上。」",
    "s3_cap2": "图的重绘 — 视频所说的循环（MVP 循环）",
    "s4_t": "作者的经历 — 1000 与 0",
    "s4_p1": "作者开始一个人做事业，上线第一本电子书时，卖得比想象中好。定价 1 万韩元，首周就有一千多人购买。他补了一句：说实话有点意外。",
    "s4_p2": "第一个产品卖得好，就以为正在开发的 App 也会卖好。开发了大约半年，上线时甚至想到「人生翻盘」。结果上线首周，没有一个人付费。想象中的现实彻底崩塌。",
    "s4_p3": "现在回头看，两个问题的答案都是否定的：这个服务真的解决了人们的问题吗？那个问题是现在就必须解决的吗？他说，第一个产品卖得太好，于是做起了幻想；被市场教训之后，现实才终于看得清。",
    "s4_cap": "图的重绘 — 作者说的两次发布（电子书首周 1000 人 · App 首周 0 人）",
    "s4_p4": "从这时起口号变了：「尽快、用最少的功能，把东西扔到市场上。」商业里之所以有 MVP 这个词，不是没道理的。做出最小功能，尽快送到市场，再根据市场反应改进或转向。只有这样才能最快看到现实。",
    "s4_cap2": "图的重绘 — 视频对 MVP 的定义",
    "s5_t": "方法二 · 削薄自我",
    "s5_p1": "第二条路能压缩成一句话：「自我不想面对真实。」纳瓦尔·拉维坎特说：自我越小、反应被条件化的程度越低、对结果的贪念越少，就越能看清现实。",
    "s5_p2": "雷·达利欧说要用 is（是）代替 should（应该）：不是「必须这样」，而是「本来就是这样」。画面上 should 变暗，is 变黄。",
    "s5_cap": "图的重绘 — 画面上的 should / is（黄色强调的是 is）",
    "s5_cap2": "图的重绘 — 纳瓦尔·拉维坎特的三个条件（画面字幕原样）",
    "s5_p3": "所以要看清现实，得把自我、欲望、恐惧削薄。视频把它叫作练习：往「什么都没做成也没关系」「什么都不想得到」的方向不断练习。",
    "s6_t": "三个例子 — 围棋·点击·宇宙尘埃",
    "s6_p1": "自我遮挡现实这件事，日常生活里一直出现。视频举了三个例子。",
    "s6_ex": [
        ("围棋与国际象棋", "看别人的棋更清楚，是因为你没有「必须赢这盘」的欲望。没有欲望，好棋才看得清。视频说，就像给别人的棋盘支招那样，你也能给自己的事业支招。"),
        ("月入一千万的「点击」", "被这类课骗到的人，想赚钱的欲望太大，于是失去常识思考的能力。如果点一下就能月入几千万，根本不需要做营销活动、在 YouTube 上投广告招学员——但那份欲望把常识遮住了。"),
        ("宇宙里的尘埃", "作者说，每当自我膨胀时，他都会提醒自己：我是宇宙里的尘埃，死后拥有的一切都会消失，人生毫无意义，而自己做的生意也和手机里的经营游戏没什么两样。"),
    ],
    "s6_p2": "这样把欲望、自我与恐惧削掉之后，反而更能看清现实。当某个膨胀的自我开始消失，现实就会以其本来的样子显现——这是视频的结论。",
    "s6_cap": "图的重绘 — 自我膨胀时作者给自己的三重提醒",
    "s7_t": "画面上的引用",
    "s7_p": "把视频里实际出现的引用、来源层次，以及写这页时记下的局限分开列。",
    "quote_th": ["画面内容", "来源层次", "核对 / 局限"],
    "quote_rows": [
        ("1.7 Pain + Reflection = Progress / a. Go to the pain rather than avoid it.（卡片）", "雷·达利欧《原则》英文版正文——画面引用", "只抄了画面可见部分，句子后半被讲述者遮住"),
        ("不要回避痛苦，朝痛苦走", "作者的口播韩语转述", "不是直译，是作者的话"),
        ("自我不想面对真实", "纳瓦尔·拉维坎特（口播引用）", "说法如视频所述，未给出原始出处"),
        ("自我越小 · 反应越少被条件化 · 对结果的贪念越少", "纳瓦尔·拉维坎特（画面字幕）", "按画面字幕原样"),
        ("用 is 代替 should", "雷·达利欧《原则》——口播", "书中段落，页面未标页码"),
        ("电子书 1 万韩元 · 首周 1000 人 · App 开发半年 · 首周 0 人", "作者自述（口播）", "没有第三方验证"),
    ],
    "s7_note": "注 — 视频简介为空，章节只以画面上的 CHAPTER 1/2 卡片出现。画面里出现的雷·达利欧、纳瓦尔·拉维坎特人像没有放进本页，仅以名字卡片呈现。",
    "s9_t": "交叉验证与局限",
    "s9_p": "把视频的说法与写这页时能核对的范围分开列。",
    "s9_th": ["项目", "核对 · 局限"],
    "s9_rows": [
        ("《原则》1.7 与纳瓦尔·拉维坎特的引用", "按画面与口播原样抄录，未与全书原文对照"),
        ("论点的依据", "依赖作者经历与引用，没有统计或实验"),
        ("1000 人 · 0 人 · 1 万韩元 · 半年", "作者自述，非经核验的指标"),
        ("自动字幕原文", "含误听——例如「노력 이콜」中的「이콜」其实是口播的「=」"),
        ("镜头数、节拍等解剖数值", "自动估计，分类结果仅供参考"),
        ("简介 · 章节", "简介为空；章节只从画面 CHAPTER 1/2 卡片确认"),
    ],
    "s9_note": "注 — 这是 4 分 51 秒的短随笔。围棋、点击广告、宇宙尘埃三个例子都是作者的比喻，并非已证事实。",
    "s8_t": "视频解剖",
    "s8_p": "{ANATOMY_P}",
    "anatomy_th": ["项目", "值"],
    "anatomy_rows": "{ANATOMY_ROWS}",
    "s8_tl_h": "分段年表",
    "timeline": [
        ("00:00", "开场——不是努力而是现实；大师们的另一条公式"),
        ("00:26", "雷·达利欧与纳瓦尔·拉维坎特，预告看清现实的两条路"),
        ("00:34", "CHAPTER 1 痛苦——《原则》1.7 卡片，「朝痛苦走」"),
        ("00:58", "作者经历——电子书 1 万韩元，首周 1000 人"),
        ("01:17", "App 开发半年 → 上线首周 0 人 → 幻想崩塌"),
        ("01:58", "口号——尽快、最少功能扔到市场（MVP）"),
        ("02:26", "选择通往痛苦的判断；反思、立假设、反复"),
        ("02:38", "CHAPTER 2 自我——「自我不想面对真实」"),
        ("02:55", "用 is 代替 should —— should → is"),
        ("03:05", "例子——别人的棋、月入一千万的点击"),
        ("03:56", "削薄自我、欲望、恐惧"),
        ("04:05", "宇宙尘埃；生意也只是经营游戏"),
        ("04:33", "练习——什么都没做成也没关系，现实如其所是"),
    ],
    "s8_note": "{ANATOMY_NOTE}",
    "s10_t": "全部文字稿",
    "s10_p": "按段落整理的自动字幕原文（韩语）。存在误听，请与正文对照阅读。",
    "script_sum": "展开文字稿",
    "footer_a": "原视频",
    "footer_b": "视频拆解 · 整理",
    "footer_c": "数字引自口播与画面图形，未作测量与验证。自动 AI 生成判定仅供参考。",
    "rights": "本页是对原视频口播与结构的二次笔记。所有图均为 SVG 重绘，未使用视频帧与人物照片。原作者如要求，会立即下架。",
}

T["ja"] = {
    "topbar": f"動画解体ノート / {DATE}",
    "kicker": "動画解体 · 自己啓発エッセイ",
    "h1a": "努力ではなく",
    "h1b": "現実を見る ——",
    "h1em": "望みを叶える唯一の方法",
    "lede": "多くの人は「努力 ＝ 望みを叶える」という公式を使う。数百人の巨匠のポッドキャストを聴いた筆者は、別の公式を挙げる。「現実 ＝ 望みを叶える」、より正確には自分への理解と世界への理解を合わせることだ。レイ・ダリオとナバル・ラヴィカントを引きながら、現実をまっすぐ見る二つの方法（痛みのほうへ行く・エゴを削る）を、筆者自身のリリース体験で語る。",
    "meta_pub": "公開",
    "meta_dur": "長さ",
    "meta_sub": "テーマ",
    "meta_subv": "現実直視 · 痛み · エゴ · MVP",
    "toc_title": "目次",
    "toc": [
        ("s1", "ひと目で"),
        ("s2", "二つの公式"),
        ("s3", "方法 1 · 痛みのほうへ"),
        ("s4", "筆者の体験 — 1,000 と 0"),
        ("s5", "方法 2 · エゴを削る"),
        ("s6", "三つの例 — チェス・クリック・宇宙の塵"),
        ("s7", "画面に出た引用"),
        ("s8", "動画の解剖"),
        ("s9", "照合と限界"),
        ("s10", "全文スクリプト"),
    ],
    "s1_t": "ひと目で",
    "s1_p": "動画は 4 分 51 秒、チャプターは二つ。第 1 章 痛み、第 2 章 エゴ。論点は一行に収まる。望みを叶える公式は努力ではなく現実であり、現実をまっすぐ見る方法は痛みを避けないこと、そしてエゴ・欲望・恐れを薄く削ることだ。",
    "kpis": [
        ("4:51", "動画の長さ · チャプター 2 個（痛み · エゴ）"),
        ("2", "現実をまっすぐ見る方法"),
        ("1,000 人", "筆者の初の電子書籍（1 万ウォン）の初週購入者"),
        ("0 人", "半年かけて開発したアプリのローンチ初週の有料購入者"),
    ],
    "s1_small": "数値はすべて発話と画面グラフィックからの引用。筆者の体験は自己申告で、検証された指標ではない。",
    "s2_t": "二つの公式",
    "s2_p1": "動画は二つの公式を並べる。多くの人が使うのは「努力 ＝ 望みを叶える」。筆者もそうだったと言う。だが数百人の巨匠のポッドキャストを聴くと、彼らの公式はまったく違ったという。",
    "s2_p2": "彼らの公式は「現実 ＝ 望みを叶える」。より正確には、自分への理解と世界への理解を合わせることだ。そこで動画はレイ・ダリオとナバル・ラヴィカントの洞察を借り、現実をまっすぐ見る二つの方法を示す。",
    "s2_cap": "図の再構成 — 動画が言う二つの公式",
    "s2_note": "動画冒頭の一言：「努力するのではなく、現実を直視すべきです。」",
    "s3_t": "方法 1 · 痛みのほうへ",
    "s3_p1": "レイ・ダリオの『Principles』にはこうある。「痛みを避けず、痛みのほうへ行け」。ナバル・ラヴィカントも同じことを言い、こう定義する。痛みとは、現実をもう否認できなくなった瞬間だ。",
    "s3_p2": "巨匠たちのポッドキャストを聴くと、みな同じように痛みを直視しろと言う。理由は単純だ。痛みを感じるときが、現実とまっすぐ向き合う瞬間だからだ。",
    "s3_cap": "図の再構成 — 画面の『Principles』カード（1.7 Pain + Reflection = Progress、画面引用）",
    "s3_quote": "痛みとは、現実をもう否認できなくなった瞬間だ。 — 発話",
    "s3_p3": "だから判断を下すときは痛みへ向かうほうを選ぶ。痛みがある場所に現実もあるからだ。動画はこの循環をこう整理する。できるだけ早く痛みを受け、省察し、また仮説を立て、また早く痛みを感じに行く。残る合言葉は「できるだけ早く、最小限の機能で市場に投げてみよう」だ。",
    "s3_cap2": "図の再構成 — 動画が語る循環（MVP ループ）",
    "s4_t": "筆者の体験 — 1,000 と 0",
    "s4_p1": "一人で事業を始め、最初の電子書籍をローンチしたとき、思ったより売れたという。1 万ウォンで売り始め、初週に千人を超える人が購入した。正直すこし驚いたとも付け加える。",
    "s4_p2": "最初の商品がよく売れたので、開発中のアプリも売れると思い込んだ。半年ほど開発し、ローンチのときには「人生が開けた」とまで思った。ところがローンチ初週、誰も有料購入しなかった。想像の中の現実が完全に崩れた瞬間だ。",
    "s4_p3": "今思えば、二つの問いの答えはどちらも「違った」。そのサービスは人の問題を本当に解決していたか、その問題は今すぐ解決すべきものだったか。最初の商品がよく売れたせいで幻想を抱いてしまったのだと語る。市場に打ちのめされて、ようやく現実が見えたという。",
    "s4_cap": "図の再構成 — 筆者が語る二度のローンチ（電子書籍 初週 1,000 人 · アプリ 初週 0 人）",
    "s4_p4": "そこから合言葉が変わる。「できるだけ早く、最小限の機能で市場に投げてみよう」。ビジネスに MVP という言葉があるのは偶然ではない。最小限の機能を作り、できるだけ早く市場に送り、反応をもとに改善かピボットをする。そうしてこそ現実を早く見られる。",
    "s4_cap2": "図の再構成 — 動画が述べる MVP の定義",
    "s5_t": "方法 2 · エゴを削る",
    "s5_p1": "二つ目の方法は一文に圧縮される。「エゴは真実と向き合うのを嫌う」。ナバル・ラヴィカントはこう言う。エゴが小さいほど、反応が条件づけられていないほど、結果への欲が少ないほど、現実をまっすぐ見られるようになる。",
    "s5_p2": "レイ・ダリオは should の代わりに is を使えと言う。「こうあるべき」ではなく「こうである」と言えと。画面でも should が暗くなり、is が黄色く強調される場面が出る。",
    "s5_cap": "図の再構成 — 画面の should / is（黄色で強調されているのが is）",
    "s5_cap2": "図の再構成 — ナバル・ラヴィカントの三条件（画面字幕のまま）",
    "s5_p3": "だから現実をまっすぐ見るには、エゴと欲望、恐れを薄く削る必要がある。動画はこれを「練習」と呼ぶ。何も成し遂げなくてもいい、何も得たくないという方向へ練習し続けろと言う。",
    "s6_t": "三つの例 — チェス・クリック・宇宙の塵",
    "s6_p1": "エゴが現実を隠す現象は日常のあちこちで見える。動画は三つの例を挙げる。",
    "s6_ex": [
        ("チェスと囲碁", "人の手がよく見えるのは、その対局に勝たなければという欲がないからだ。欲がなければ良い手が見える。動画は、人のチェスや囲碁に助言するように自分の事業にも助言できるようになると言う。"),
        ("月 1,000 万ウォンのクリック", "そういう講座に引っかかる人は、お金を稼ぎたい欲が大きすぎて常識で考える力を失う。クリックだけで月に数千万稼げるなら、マーケティングを回して YouTube で広告を出して受講生を集める必要はないのに、その欲が常識を隠すのだという。"),
        ("宇宙の塵", "筆者はエゴが大きくなるたびに自分に言い聞かせるという。自分は宇宙の塵で、死ねば持っているものはすべて消え、人生に意味はなく、自分の事業もスマホの経営ゲームと変わらない、と。"),
    ],
    "s6_p2": "そうして欲望・エゴ・恐れを削っていくと、現実をよりまっすぐ見られる。肥大したエゴが消え始めると、現実がありのままに見えてくる——これが動画の結論だ。",
    "s6_cap": "図の再構成 — エゴが大きくなるたびに筆者が自分に言い聞かせる三つ",
    "s7_t": "画面に出た引用",
    "s7_p": "動画に出てきた引用と出所の層、そしてこのページを書くときに確認した限界を分けて記す。",
    "quote_th": ["画面に出たもの", "出所の層", "確認・限界"],
    "quote_rows": [
        ("1.7 Pain + Reflection = Progress / a. Go to the pain rather than avoid it.（カード）", "レイ・ダリオ『Principles』英語版本文 — 画面引用", "画面に見える部分のみ。「話し手が後半を隠している"),
        ("「痛みを避けず、痛みのほうへ行け」", "筆者の韓国語による要約発話", "直訳ではなく筆者の言葉"),
        ("エゴは真実と向き合うのを嫌う", "ナバル・ラヴィカント（発話で引用）", "動画での言い方。原典の表示なし"),
        ("エゴが小さいほど · 反応が条件づけられていないほど · 結果への欲が少ないほど", "ナバル・ラヴィカント（画面字幕）", "画面字幕のまま"),
        ("should の代わりに is", "レイ・ダリオ『Principles』— 発話", "本の一節。ページに原典の頁番号はない"),
        ("電子書籍 1 万ウォン · 初週 1,000 人 · アプリ開発半年 · 初週 0 人", "筆者の自己申告（発話）", "第三者による検証なし"),
    ],
    "s7_note": "注 — 説明欄は空で、チャプターは画面の CHAPTER 1/2 カードだけ。画面に出た人物写真（レイ・ダリオ、ナバル・ラヴィカント）は本ページに載せず、名前カードのみで示した。",
    "s9_t": "照合と限界",
    "s9_p": "動画の主張と、このページを書くときに確認できた範囲を分けて記す。",
    "s9_th": ["項目", "確認・限界"],
    "s9_rows": [
        ("『Principles』1.7 とナバル・ラヴィカントの引用", "画面と発話のままに書き写し、全文とは照合していない"),
        ("主張の根拠", "筆者の体験と引用に依存。統計や実験はない"),
        ("1,000 人 · 0 人 · 1 万ウォン · 半年", "筆者の自己申告。検証された指標ではない"),
        ("自動字幕の原文", "誤認識を含む — 例：「노력 이콜」の「이콜」は発話の「=」"),
        ("カット数・テンポなど解剖の値", "自動推定。分類結果は参考程度"),
        ("説明欄・チャプター", "説明欄は空。チャプターは画面の CHAPTER 1/2 カードのみで確認"),
    ],
    "s9_note": "注 — 4 分 51 秒の短いエッセイ。チェス、クリック広告、宇宙の塵の三例はいずれも筆者の比喩で、検証された事実ではない。",
    "s8_t": "動画の解剖",
    "s8_p": "{ANATOMY_P}",
    "anatomy_th": ["項目", "値"],
    "anatomy_rows": "{ANATOMY_ROWS}",
    "s8_tl_h": "区間タイムライン",
    "timeline": [
        ("00:00", "導入 — 努力ではなく現実。巨匠たちの別の公式"),
        ("00:26", "レイ・ダリオとナバル・ラヴィカント、現実を見る二つの方法の予告"),
        ("00:34", "CHAPTER 1 痛み — 『Principles』1.7 カード、「痛みのほうへ行け」"),
        ("00:58", "筆者の体験 — 電子書籍 1 万ウォン、初週 1,000 人"),
        ("01:17", "アプリ半年開発 → 初週 0 人 → 幻想が崩れる"),
        ("01:58", "合言葉 — できるだけ早く、最小限の機能で市場へ（MVP）"),
        ("02:26", "痛みへ向かう判断、省察・仮説・再試行の反復"),
        ("02:38", "CHAPTER 2 エゴ — 「エゴは真実と向き合うのを嫌う」"),
        ("02:55", "should の代わりに is — should → is"),
        ("03:05", "例 — 人のチェス、月 1,000 万のクリック"),
        ("03:56", "エゴ・欲望・恐れを薄く削る"),
        ("04:05", "宇宙の塵；事業もスマホの経営ゲーム"),
        ("04:33", "練習 — 何も成し遂げなくてもいい、現実がありのままに見える"),
    ],
    "s8_note": "{ANATOMY_NOTE}",
    "s10_t": "全文スクリプト",
    "s10_p": "自動字幕を段落ごとに整理した原文（韓国語）。誤認識があるので本文と照らして読んでください。",
    "script_sum": "スクリプトを開く",
    "footer_a": "元動画",
    "footer_b": "動画解体 · 整理",
    "footer_c": "数値は発話と画面グラフィックの引用で、測定・検証していません。AI 生成判定は自動推定で参考程度です。",
    "rights": "本ページは元動画の発話と構成を要約した二次ノートです。画像はすべて SVG で描き直した再構成で、動画フレームや人物写真は使っていません。権利者の申し出があれば即時に取下げます。",
}


# ------------------------------------------------------------------- SVG ---

def _svg(w, h, title, body):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{e(title)}" '
            f'xmlns="http://www.w3.org/2000/svg" font-family="system-ui, sans-serif">' + body + '</svg>')


def _box(x, y, w, h, label, sub=None, fill="var(--paper-2)", stroke="var(--rule)", ink="var(--ink)", size=13.5):
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{stroke}"/>']
    if sub:
        out.append(f'<text x="{x + w/2:.0f}" y="{y + h/2 - 4:.0f}" font-size="{size}" font-weight="600" '
                   f'text-anchor="middle" fill="{ink}">{e(label)}</text>')
        out.append(f'<text x="{x + w/2:.0f}" y="{y + h/2 + 15:.0f}" font-size="11.5" '
                   f'text-anchor="middle" fill="var(--ink-3)">{e(sub)}</text>')
    else:
        out.append(f'<text x="{x + w/2:.0f}" y="{y + h/2 + 5:.0f}" font-size="{size}" '
                   f'text-anchor="middle" fill="{ink}">{e(label)}</text>')
    return "".join(out)


def _arrow(x1, y1, x2, y2, color="var(--ink-3)", dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{color}" stroke-width="1.6" fill="none"{d} '
            f'marker-end="url(#ah)"/>')


def _defs():
    return ('<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" '
            'orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="var(--ink-3)"/></marker></defs>')


def svg_formula(lang):
    L = {
        "ko": ("두 공식", "노력", "원하는 걸 이룬다", "대부분의 공식", "나에 대한 이해", "세상에 대한 이해", "현실", "대가들의 공식 (레이 달리오 · 나발 라비칸트)"),
        "en": ("Two formulas", "effort", "getting what you want", "what most people use", "understanding myself", "understanding the world", "reality", "the masters’ formula (Ray Dalio · Naval Ravikant)"),
        "zh": ("两条公式", "努力", "得到想要的东西", "大多数人的公式", "对自己的理解", "对世界的理解", "现实", "大师们的公式（雷·达利欧 · 纳瓦尔）"),
        "ja": ("二つの公式", "努力", "望みを叶える", "多くの人の公式", "自分への理解", "世界への理解", "現実", "巨匠たちの公式（レイ・ダリオ · ナバル）"),
    }[lang]
    title, a1, a2, tag_a, b1, b2, real, tag_b = L
    W, H = 880, 290
    p = [f'<text x="24" y="30" font-size="15" fill="var(--ink-3)">{e(title)}</text>']
    # dimmed row
    p.append(f'<g opacity="0.45">{_box(24, 52, 168, 52, a1)}</g>')
    p.append('<text x="216" y="85" font-size="22" text-anchor="middle" fill="var(--ink-3)" opacity="0.6">=</text>')
    p.append(f'<g opacity="0.45">{_box(240, 52, 290, 52, a2)}</g>')
    p.append(f'<line x1="240" y1="78" x2="530" y2="78" stroke="var(--accent-2)" stroke-width="2"/>')
    p.append(f'<text x="560" y="83" font-size="12.5" fill="var(--ink-3)">{e(tag_a)}</text>')
    # accent row
    p.append(_box(24, 150, 200, 58, b1, fill="var(--accent)", ink="var(--paper)"))
    p.append('<text x="250" y="186" font-size="22" text-anchor="middle" fill="var(--ink-2)">+</text>')
    p.append(_box(276, 150, 200, 58, b2, fill="var(--accent)", ink="var(--paper)"))
    p.append(_arrow(482, 179, 508, 179))
    p.append(_box(514, 150, 104, 58, real, fill="var(--accent-2)", ink="var(--paper)"))
    p.append('<text x="640" y="186" font-size="22" text-anchor="middle" fill="var(--ink-2)">=</text>')
    p.append(_box(660, 150, 196, 58, a2, fill="var(--paper-2)"))
    p.append(f'<text x="24" y="{H-16}" font-size="12" fill="var(--accent-2)">{e(tag_b)}</text>')
    return _svg(W, H, title, _defs() + "".join(p))


def svg_principle(lang):
    L = {
        "ko": ("『원칙』 1.7 카드 (화면 재구성)", "1 고통", "2 에고", "PRINCIPLES", "RAY DALIO", "원칙", "1.7 Pain + Reflection = Progress",
               ["a. Go to the pain rather than avoid it.", "If you avoid pain, you stay comfortable —", "you will evolve at a far slower pace.", "Every time you confront something painful,", "you are at a potentially important juncture."],
               "영상 화면에는 카드 일부가 화자에 가려 보인다"),
        "en": ("Principles 1.7 card (redrawn)", "1 pain", "2 ego", "PRINCIPLES", "RAY DALIO", "원칙", "1.7 Pain + Reflection = Progress",
               ["a. Go to the pain rather than avoid it.", "If you avoid pain, you stay comfortable —", "you will evolve at a far slower pace.", "Every time you confront something painful,", "you are at a potentially important juncture."],
               "on screen the speaker covers part of the card"),
        "zh": ("《原则》1.7 卡片（画面重绘）", "1 痛苦", "2 自我", "PRINCIPLES", "RAY DALIO", "원칙", "1.7 Pain + Reflection = Progress",
               ["a. Go to the pain rather than avoid it.", "If you avoid pain, you stay comfortable —", "you will evolve at a far slower pace.", "Every time you confront something painful,", "you are at a potentially important juncture."],
               "画面中卡片的一部分被讲述者遮住"),
        "ja": ("『Principles』1.7 カード（画面再構成）", "1 痛み", "2 エゴ", "PRINCIPLES", "RAY DALIO", "원칙", "1.7 Pain + Reflection = Progress",
               ["a. Go to the pain rather than avoid it.", "If you avoid pain, you stay comfortable —", "you will evolve at a far slower pace.", "Every time you confront something painful,", "you are at a potentially important juncture."],
               "画面ではカードの一部が話し手に隠れている"),
    }[lang]
    title, c1, c2, bt, ba, bk, head, lines, foot = L
    W, H = 880, 340
    p = [f'<text x="24" y="30" font-size="15" fill="var(--ink-3)">{e(title)}</text>']
    # chapter chips
    p.append(f'<rect x="24" y="46" width="92" height="26" rx="13" fill="var(--ink)"/>')
    p.append(f'<text x="70" y="64" font-size="12" text-anchor="middle" fill="var(--paper)">{e(c1)}</text>')
    p.append(f'<rect x="124" y="46" width="92" height="26" rx="13" fill="var(--paper-2)" stroke="var(--rule)"/>')
    p.append(f'<text x="170" y="64" font-size="12" text-anchor="middle" fill="var(--ink-3)">{e(c2)}</text>')
    # book cover
    p.append('<rect x="24" y="92" width="128" height="192" rx="4" fill="#1b1b1b" stroke="var(--rule)"/>')
    p.append(f'<text x="88" y="128" font-size="13" font-weight="700" text-anchor="middle" fill="#f2efe6" letter-spacing="1">{e(bt)}</text>')
    p.append(f'<text x="88" y="148" font-size="10" text-anchor="middle" fill="#c9c4b6" letter-spacing="1">{e(ba)}</text>')
    p.append(f'<text x="88" y="246" font-size="10" text-anchor="middle" fill="#c9c4b6">{e(bk)}</text>')
    # quote card
    p.append('<rect x="176" y="92" width="680" height="192" rx="6" fill="var(--paper-2)" stroke="var(--rule)"/>')
    p.append(f'<text x="200" y="122" font-size="10.5" letter-spacing="1" fill="var(--ink-3)">{e(bt)}</text>')
    p.append(f'<line x1="200" y1="132" x2="640" y2="132" stroke="var(--rule)"/>')
    p.append(f'<text x="200" y="160" font-size="15" font-weight="700" fill="var(--ink)">{e(head)}</text>')
    for i, ln in enumerate(lines):
        gap = 22 if (i == 4 and len(lines) == 5) else 19
        p.append(f'<text x="200" y="{184 + i*19 + (6 if i >= 4 else 0)}" font-size="11.5" fill="var(--ink-2)">{e(ln)}</text>')
    p.append(f'<text x="24" y="{H-16}" font-size="11.5" fill="var(--accent-2)">{e(foot)}</text>')
    return _svg(W, H, title, _defs() + "".join(p))


def svg_mvp(lang):
    L = {
        "ko": ("고통을 빠르게 겪는 순환", ["최소 기능", "시장에 빠르게", "시장 반응", "개선 · 피벗"], "고통 받고 → 성찰하고 → 가설을 세우고 → 다시 고통", "최대한 빠르게, 최소한의 기능으로 시장에 빠르게 던져보자"),
        "en": ("The loop that hits pain fast", ["minimum features", "throw at the market", "market reaction", "improve · pivot"], "feel pain → reflect → form a hypothesis → back to pain", "as fast as possible, with the minimum of features, throw it at the market"),
        "zh": ("尽快承受痛苦的循环", ["最小功能", "尽快送到市场", "市场反应", "改进 · 转向"], "承受痛苦 → 反思 → 立假设 → 再去承受痛苦", "尽快、用最少的功能，把东西尽快扔到市场"),
        "ja": ("痛みを早く受ける循環", ["最小限の機能", "市場へ早く", "市場の反応", "改善・ピボット"], "痛みを受ける → 省察 → 仮説 → また痛みへ", "できるだけ早く、最小限の機能で市場に投げてみよう"),
    }[lang]
    title, steps, foot, motto = L
    W, H = 880, 250
    p = [f'<text x="24" y="30" font-size="15" fill="var(--ink-3)">{e(title)}</text>']
    bw, gap = 176, 44
    for i, s in enumerate(steps):
        x = 24 + i * (bw + gap)
        fill = "var(--accent)" if i == 1 else "var(--paper-2)"
        ink = "var(--paper)" if i == 1 else "var(--ink)"
        p.append(_box(x, 62, bw, 58, s, fill=fill, ink=ink))
        if i < 3:
            p.append(_arrow(x + bw + 4, 91, x + bw + gap - 4, 91))
    # return arrow from last to first
    p.append(f'<path d="M{24+3*(bw+gap)+bw/2:.0f} 126 C {24+3*(bw+gap)+bw/2:.0f} 168, {24+bw/2:.0f} 168, {24+bw/2:.0f} 128" '
             f'fill="none" stroke="var(--accent-2)" stroke-width="1.8" marker-end="url(#ah)"/>')
    p.append(f'<text x="24" y="{H-40}" font-size="12.5" fill="var(--ink-2)">{e(foot)}</text>')
    p.append(f'<text x="24" y="{H-18}" font-size="11.5" fill="var(--accent-2)">{e(motto)}</text>')
    return _svg(W, H, title, _defs() + "".join(p))


def svg_case(lang):
    L = {
        "ko": ("두 번의 런칭 (저자 발화 기준)", "첫 전자책 · 1만 원", "1,000명+", "첫 주 구매", "앱 반년 개발", "0명", "런칭 첫 주", "현실이 똑바로 보임", "노력이 아니라 시장 반응이 현실을 보여준다"),
        "en": ("Two launches (author’s account)", "first e-book · ₩10,000", "1,000+", "buyers in week one", "app built for 6 months", "0", "buyers in launch week", "reality becomes visible", "not effort but the market’s reaction shows reality"),
        "zh": ("两次发布（据作者口述）", "第一本电子书 · 1 万韩元", "1000+ 人", "首周购买", "App 开发半年", "0 人", "上线首周", "现实终于看得清", "不是努力，而是市场反应让你看清现实"),
        "ja": ("二度のローンチ（筆者の発話より）", "初の電子書籍 · 1 万ウォン", "1,000 人超", "初週の購入", "アプリを半年開発", "0 人", "ローンチ初週", "現実がまっすぐ見える", "努力ではなく市場の反応が現実を見せる"),
    }[lang]
    title, c1a, c1b, c1c, c2a, c2b, c2c, c3, foot = L
    W, H = 900, 250
    p = [f'<text x="24" y="30" font-size="15" fill="var(--ink-3)">{e(title)}</text>']
    # card 1 — e-book success
    p.append(_box(24, 52, 220, 116, "", fill="var(--paper-2)"))
    p.append(f'<text x="134" y="80" font-size="12" text-anchor="middle" fill="var(--ink-3)">{e(c1a)}</text>')
    p.append(f'<text x="134" y="124" font-size="28" font-weight="700" text-anchor="middle" fill="var(--accent)">{e(c1b)}</text>')
    p.append(f'<text x="134" y="148" font-size="11.5" text-anchor="middle" fill="var(--ink-3)">{e(c1c)}</text>')
    p.append(_arrow(248, 110, 286, 110))
    # card 2 — app launch
    p.append(_box(290, 52, 220, 116, "", fill="var(--paper-2)"))
    p.append(f'<text x="400" y="80" font-size="12" text-anchor="middle" fill="var(--ink-3)">{e(c2a)}</text>')
    p.append(f'<text x="400" y="124" font-size="28" font-weight="700" text-anchor="middle" fill="var(--accent-2)">{e(c2b)}</text>')
    p.append(f'<text x="400" y="148" font-size="11.5" text-anchor="middle" fill="var(--ink-3)">{e(c2c)}</text>')
    p.append(_arrow(514, 110, 552, 110))
    # card 3 — reality
    p.append(_box(556, 52, 320, 116, "", fill="var(--accent)"))
    p.append(f'<text x="716" y="117" font-size="16" font-weight="600" text-anchor="middle" fill="var(--paper)">{e(c3)}</text>')
    p.append(f'<text x="24" y="{H-16}" font-size="11.5" fill="var(--accent-2)">{e(foot)}</text>')
    return _svg(W, H, title, _defs() + "".join(p))


def svg_ego(lang):
    L = {
        "ko": ("나발 라비칸트의 세 조건 (화면 자막)", ["에고가 작을수록", "반응이 덜 조건화될수록", "결과에 대한 욕심이 적을수록"], "현실을 똑바로 볼 수 있게 된다"),
        "en": ("Naval Ravikant’s three conditions (on-screen caption)", ["the smaller the ego", "the less conditioned the reaction", "the less greed for the outcome"], "you see reality straight"),
        "zh": ("纳瓦尔·拉维坎特的三个条件（画面字幕）", ["自我越小", "反应越少被条件化", "对结果的贪念越少"], "就能看清现实"),
        "ja": ("ナバル・ラヴィカントの三条件（画面字幕）", ["エゴが小さいほど", "反応が条件づけられていないほど", "結果への欲が少ないほど"], "現実をまっすぐ見られるようになる"),
    }[lang]
    title, rows, out = L
    W, H = 880, 250
    p = [f'<text x="24" y="30" font-size="15" fill="var(--ink-3)">{e(title)}</text>']
    for i, r in enumerate(rows):
        y = 54 + i * 52
        p.append(f'<rect x="24" y="{y}" width="420" height="40" rx="8" fill="var(--paper-2)" stroke="var(--rule)"/>')
        p.append(f'<text x="44" y="{y+26}" font-size="13.5" fill="var(--ink)">{e(r)}</text>')
        p.append(f'<path d="M446 {y+20} L 500 {y+20}" stroke="var(--ink-3)" stroke-width="1.4" fill="none"/>')
    p.append(f'<path d="M500 74 L 500 178" stroke="var(--ink-3)" stroke-width="1.4" fill="none"/>')
    p.append(f'<path d="M500 126 L 526 126" stroke="var(--ink-3)" stroke-width="1.6" fill="none" marker-end="url(#ah)"/>')
    p.append(_box(532, 92, 324, 68, out, fill="var(--accent)", ink="var(--paper)"))
    return _svg(W, H, title, _defs() + "".join(p))


def svg_should(lang):
    L = {
        "ko": ("슈드 대신 이스", "should", "is", "“이렇게 해야만 한다”", "“이렇다”", "레이 달리오"),
        "en": ("is instead of should", "should", "is", "“this is how it must be”", "“this is how it is”", "Ray Dalio"),
        "zh": ("用 is 代替 should", "should", "is", "“必须这样”", "“本来就是这样”", "雷·达利欧"),
        "ja": ("should の代わりに is", "should", "is", "「こうあるべき」", "「こうである」", "レイ・ダリオ"),
    }[lang]
    title, sh, is_, shm, ism, who = L
    W, H = 820, 190
    p = [f'<text x="24" y="30" font-size="15" fill="var(--ink-3)">{e(title)}</text>']
    p.append(f'<g opacity="0.35">{_box(24, 54, 220, 76, sh, fill="var(--paper-2)")}</g>')
    p.append(f'<line x1="34" y1="92" x2="234" y2="92" stroke="var(--ink-3)" stroke-width="1.6"/>')
    p.append(f'<text x="276" y="100" font-size="20" fill="var(--ink-3)">→</text>')
    p.append(_box(320, 54, 220, 76, is_, fill="var(--accent)", ink="var(--paper)"))
    p.append(f'<text x="24" y="156" font-size="12.5" fill="var(--ink-3)">{e(shm)}</text>')
    p.append(f'<text x="320" y="156" font-size="12.5" fill="var(--accent-2)">{e(ism)}</text>')
    p.append(f'<text x="796" y="30" font-size="11.5" text-anchor="end" fill="var(--ink-3)">{e(who)}</text>')
    return _svg(W, H, title, _defs() + "".join(p))


def svg_dust(lang):
    L = {
        "ko": ("자아가 커질 때마다 스스로에게 하는 상기", ["나는 우주에 먼지", "죽으면 모든 것이 사라진다", "삶은 아무 의미도 없다", "사업도 타이쿤 게임과 다를 게 없다"], "욕망 · 자아 · 두려움을 걷어낸다", "현실이 있는 그대로 보인다"),
        "en": ("What he tells himself whenever the ego grows", ["I am dust in the universe", "when I die, all of it disappears", "life has no meaning", "the business is no different from a tycoon game"], "thin out desire · ego · fear", "reality shows itself as it is"),
        "zh": ("自我膨胀时给自己的提醒", ["我是宇宙里的尘埃", "死后一切都会消失", "人生毫无意义", "生意和经营游戏没什么两样"], "削掉欲望 · 自我 · 恐惧", "现实会以其本来的样子显现"),
        "ja": ("エゴが大きくなるたびにする自問", ["自分は宇宙の塵", "死ねばすべてが消える", "人生に意味はない", "事業も経営ゲームと変わらない"], "欲望・エゴ・恐れを削る", "現実がありのままに見える"),
    }[lang]
    title, rows, mid, out = L
    W, H = 960, 300
    p = [f'<text x="24" y="30" font-size="15" fill="var(--ink-3)">{e(title)}</text>']
    for i, r in enumerate(rows):
        y = 52 + i * 46
        p.append(f'<rect x="24" y="{y}" width="400" height="36" rx="7" fill="var(--paper-2)" stroke="var(--rule)"/>')
        p.append(f'<text x="40" y="{y+23}" font-size="12.5" fill="var(--ink)">{e(r)}</text>')
    p.append(_arrow(430, 130, 466, 130))
    p.append(_box(470, 96, 236, 68, mid, fill="var(--accent-2)", ink="var(--paper)", size=12.5))
    p.append(_arrow(710, 130, 738, 130))
    p.append(_box(742, 96, 194, 68, out, fill="var(--accent)", ink="var(--paper)", size=12.5))
    p.append(f'<text x="24" y="{H-16}" font-size="11.5" fill="var(--ink-3)">—</text>')
    return _svg(W, H, title, _defs() + "".join(p))


CHARTS = {"formula": svg_formula, "principle": svg_principle, "mvp": svg_mvp, "case": svg_case,
          "ego": svg_ego, "should": svg_should, "dust": svg_dust}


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
        else:
            href = f"../{l}/"
        sw.append(f'<a class="{"on" if l == lang else ""}" href="{href}">{LANG_LABEL[l]}</a>')
    sw_html = "".join(sw)
    toc = "".join(f'<a href="#{i}">{e(lab)}</a>' for i, lab in t["toc"])
    kpis = "".join(f'<div class="kpi"><span class="v">{e(v)}</span><span class="k">{e(k)}</span></div>' for v, k in t["kpis"])
    qt = "".join(f'<th>{e(x)}</th>' for x in t["quote_th"])
    qrows = "".join(f'<tr><td>{e(a)}</td><td>{e(b)}</td><td>{e(c)}</td></tr>' for a, b, c in t["quote_rows"])
    s9_th = "".join(f'<th>{e(x)}</th>' for x in t["s9_th"])
    s9_rows = "".join(f'<tr><td>{e(a)}</td><td>{e(b)}</td></tr>' for a, b in t["s9_rows"])
    anat_th = "".join(f'<th>{e(x)}</th>' for x in t["anatomy_th"])
    anat_rows = "".join(f'<tr><td>{e(a)}</td><td>{e(b)}</td></tr>' for a, b in anatomy["rows"][lang])
    tl = "".join(
        f'<div class="tl-row"><span class="tl-time">{e(a)}</span><div><div class="tl-title">{e(b)}</div></div></div>'
        for a, b in t["timeline"])
    script = "".join(f'<p>{e(x)}</p>' for x in paras)
    charts = {k: fn(lang) for k, fn in CHARTS.items()}
    s8_p = t["s8_p"].replace("{ANATOMY_P}", e(anatomy["p"][lang]))
    s8_note = t["s8_note"].replace("{ANATOMY_NOTE}", e(anatomy["note"][lang]))
    ex = "".join(f'<tr><td><b>{e(a)}</b></td><td>{e(b)}</td></tr>' for a, b in t["s6_ex"])

    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t['h1a'])} {e(t['h1em'])} · {e(VIDEO_TITLE)}</title>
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
  <div class="chartwrap">{charts['formula']}<p class="chartcap">{e(t['s2_cap'])}</p></div>
  <p class="note">{e(t['s2_note'])}</p>
</section>

<section id="s3">
  <h2><span class="num">03</span>{e(t['s3_t'])}</h2>
  <p>{e(t['s3_p1'])}</p>
  <blockquote class="big-quote">{e(t['s3_quote'])}</blockquote>
  <p>{e(t['s3_p2'])}</p>
  <div class="chartwrap">{charts['principle']}<p class="chartcap">{e(t['s3_cap'])}</p></div>
  <p>{e(t['s3_p3'])}</p>
  <div class="chartwrap">{charts['mvp']}<p class="chartcap">{e(t['s3_cap2'])}</p></div>
</section>

<section id="s4">
  <h2><span class="num">04</span>{e(t['s4_t'])}</h2>
  <p>{e(t['s4_p1'])}</p>
  <p>{e(t['s4_p2'])}</p>
  <div class="chartwrap">{charts['case']}<p class="chartcap">{e(t['s4_cap'])}</p></div>
  <p>{e(t['s4_p3'])}</p>
  <p>{e(t['s4_p4'])}</p>
  <p class="small">{e(t['s4_cap2'])}</p>
</section>

<section id="s5">
  <h2><span class="num">05</span>{e(t['s5_t'])}</h2>
  <p>{e(t['s5_p1'])}</p>
  <div class="chartwrap">{charts['ego']}<p class="chartcap">{e(t['s5_cap2'])}</p></div>
  <p>{e(t['s5_p2'])}</p>
  <div class="chartwrap">{charts['should']}<p class="chartcap">{e(t['s5_cap'])}</p></div>
  <p>{e(t['s5_p3'])}</p>
</section>

<section id="s6">
  <h2><span class="num">06</span>{e(t['s6_t'])}</h2>
  <p>{e(t['s6_p1'])}</p>
  <div class="tablewrap"><table>
    <tbody>{ex}</tbody>
  </table></div>
  <p>{e(t['s6_p2'])}</p>
  <div class="chartwrap">{charts['dust']}<p class="chartcap">{e(t['s6_cap'])}</p></div>
</section>

<section id="s7">
  <h2><span class="num">07</span>{e(t['s7_t'])}</h2>
  <p>{e(t['s7_p'])}</p>
  <div class="tablewrap"><table>
    <thead><tr>{qt}</tr></thead>
    <tbody>{qrows}</tbody>
  </table></div>
  <p class="small">{e(t['s7_note'])}</p>
</section>

<section id="s8">
  <h2><span class="num">08</span>{e(t['s8_t'])}</h2>
  <p>{s8_p}</p>
  <div class="tablewrap"><table>
    <thead><tr>{anat_th}</tr></thead>
    <tbody>{anat_rows}</tbody>
  </table></div>
  <h3>{e(t['s8_tl_h'])}</h3>
  <div class="timeline">{tl}</div>
  <p class="small">{s8_note}</p>
</section>

<section id="s9">
  <h2><span class="num">09</span>{e(t['s9_t'])}</h2>
  <p>{e(t['s9_p'])}</p>
  <div class="tablewrap"><table>
    <thead><tr>{s9_th}</tr></thead>
    <tbody>{s9_rows}</tbody>
  </table></div>
  <p class="small">{e(t['s9_note'])}</p>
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