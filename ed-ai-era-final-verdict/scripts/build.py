#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the 4-locale teardown page for 「천재 개발자의 AI 시대 최종 결론」 (애드(ED)).

Every visual is an inline <svg> drawn here (no photos, no frames, no people).
Run: python3 scripts/build.py
"""
import html, os, re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SLUG = "ed-ai-era-final-verdict"
OWNER = "dogebi"
VID = "WmpKhHJ1OBo"
DATE = "2026.12.22"

LANGS = ["ko", "en", "zh", "ja"]

# --------------------------------------------------------------------------- #
#  copy — all four languages live in one dict so a fix lands everywhere at once
# --------------------------------------------------------------------------- #
T = {}

T["ko"] = dict(
    title="천재 개발자의 AI 시대 최종 결론 — 영상 해부",
    kicker="영상 해부 노트 · 애드(ED) · 2026.12.21",
    h1a="천재 개발자의", h1b="AI 시대", h1em="최종 결론",
    lede="블랙 미스: 오공을 만든 게임 사이언스 대표 펑지는 “AI 공부는 무의미하다, 그냥 자라”고 썼다. 유튜버 애드(ED)는 그 절반에 동의하고 절반에 반대한다. 4분 58초 영상의 주장을 문장 단위로 분해했다.",
    mt_src_l="원본", mt_src="애드(ED)<br>「천재 개발자의 AI 시대 최종 결론」",
    mt_pub_l="공개", mt_pub="2026.12.21 · 4분 58초 (1920×1080, 30fps)",
    mt_who_l="등장하는 인용", mt_who="펑지(웨이보 글) · 잭 클라크(인터뷰 클립) · 나발 라비칸트(명언)<br>화면 삽입 그래픽 4개 — 전부 SVG로 다시 그림",
    toc_title="목차",
    toc=[("s1", "한 줄 결론"), ("s2", "대수면 이론"), ("s3", "3개월 유효기간"),
         ("s4", "반박 — 공개되지 않을 수 있다"), ("s5", "해법 — 업을 찾아 증폭"),
         ("s6", "실전 — 두 층"), ("s7", "이래도 좋고 저래도 좋다"),
         ("s8", "해석 주의"), ("anatom", "영상 해부"), ("script", "전체 스크립트"), ("refs", "출처")],
    s1_t="한 줄 결론",
    s1_p1="영상은 ‘대수면 이론’(AI가 다 해 줄 테니 그냥 자라)을 소개한 뒤, 전제(모델은 계속 빨라진다)는 인정하되 결론(아무것도 하지 마라)은 거부한다. 대신 ‘나한테는 놀이지만 남한테는 일인 일’을 찾아 AI로 증폭하라는 제안으로 끝난다.",
    s1_p2="구조는 3단이다. ① 인용 — 펑지의 글과 잭 클라크의 클립 → ② 반박 근거 — 앤스로픽이 자기 모델을 AI 개발에 쓰지 못하게 막는다는 소식 → ③ 해법 — 천직 탐색과 자동화 위임.",
    kpis=[("4:58", "길이 · 297.9초"), ("9", "자동 검출 샷 · 평균 33.1초"),
          ("4", "화면에 삽입된 그래픽·클립"), ("307", "자막 줄 · 약 1,590단어")],
    s1_note="수치는 영상 파일·자막 파일·자동 분해 결과에서 측정한 값이다. 샷 유형 자동 분류는 토킹 헤드에서 부정확하므로 참고용으로만 적는다.",
    chap_h="영상 구간 (정리자 재구성 — 원본에 챕터 없음)",
    s2_t="대수면 이론 — 펑지의 글",
    s2_p1="영상은 펑지(冯骥, Yocar) — 게임 사이언스 대표, 블랙 미스: 오공을 만든 사람 — 의 웨이보 글로 시작한다. 화면에 띄워진 것은 중국어 원문이 아니라 한국어로 옮긴 판본이고, 스크롤이 멈춘 지점은 글의 중간(3~6번 항목)이다.",
    s2_p2="주장은 두 갈래다. ① SOTA AI에 기대어 원래 없던 장기 경쟁력을 얻겠다는 것은 기본적으로 환상이라는 것. ② AI가 시간을 아껴 준다면 그 시간은 쉬고 놀고 연애하고 멍때리는 데 쓰라는 것.",
    s2_q="“여러분 혹시 대수면 이론을 들어 보셨나요? … 그냥 AI 공부하지 말고 걱정하지 말고 잠이나 푹 자라는 거예요.”",
    s2_qcite="자막 00:00–00:33 발췌",
    s2_p3="여기에 앤스로픽 공동 창업자 잭 클라크의 인터뷰 클립이 붙는다. “내년은 올해의 10배처럼 느껴질 겁니다. 크리스마스에 좀 푹 자세요. 저도 그럴 겁니다.”",
    s3_t="왜 무섭게 들리는가 — 3개월 유효기간",
    s3_p1="ED는 이 이론을 듣고 기대보다 무섭다고 말한다. 올해도 충분히 어지러웠는데 그 위에 10배라니, 라는 반응이다.",
    s3_p2="그의 근거는 자기 경험이다. 1년 전까지 채널에서 ‘AI 잘 쓰는 방법’을 가르쳤는데, 모델이 빨라지면서 배운 것이 3개월이면 쓸모없어졌다고 한다. 달라지는 건 성능만이 아니라 편의성이다 — 공식 문서(앤스로픽·챗GPT)가 말하는 잘 쓰는 방법은 ‘원하는 답을 명확하고 구체적으로 제시하라’ 한 줄로 줄었다는 것.",
    s3_note="<b>의역 주의.</b> 영상에서 ED는 이 문서 조언을 “AI가 너보다 훨씬 똑똑하니까 깝치지 말고 네가 원하는 거나 제대로 말해라”로 옮긴다. 문서의 문장이 아니라 ED의 의역이다.",
    s4_t="반박 — 속도는 보장, 공개는 보장이 아니다",
    s4_p1="ED가 동의하지 않는 것은 두 번째 주장 — ‘아무것도 하지 말고 잘 자라’ — 이다. AI가 모든 걸 해 줄 날이 온다는 것 자체는 인정하지만, 그 날이 언젠지는 모르고 그 사이가 생각보다 훨씬 길 수 있다는 것.",
    s4_p2="그가 든 예는 앤스로픽이다. 원래도 바이오·보안 질문에는 최상위 모델 ‘페이블’을 ‘오푸스’로 자동 다운그레이드했는데, 최근에는 그 제한을 AI 개발에도 적용한다고 했다는 것. 모델 이름은 영상 발화 그대로 옮겼다.",
    s4_p3="그래서 그의 결론은 “모델의 발전은 기하급수적이지만, 프론티어 랩이 그걸 공개하지 않을 가능성도 있다”이다. 모델이 계속 발전하고 우리가 그걸 고지대로 쓸 수 있다는 가정이 순진한 생각이라는 것.",
    s5_t="해법 — 업을 찾아 AI로 증폭",
    s5_p1="그가 제시하는 것은 탐색이 아니라 증폭이다. 내 업을 찾고 AI로 그 업을 키운다. 정확히는 나발 라비칸트의 표현을 빌린다 — ‘나한테는 놀이지만 남한테는 일인 일’을 찾으라는 것.",
    s5_q="“내 업을 찾고 AI를 통해서 그 업을 증폭을 시키는 거예요 … 나한테는 놀이지만 남한테는 일인 일을 찾는 거예요.”",
    s5_qcite="자막 03:04–03:20 발췌 · 나발 라비칸트 인용",
    s5_p2="다른 말로는 천직 찾기다. 그런 다음 AI와 함께 그 천직을 탐험하고 지식을 확장하고 가지고 논다. ED 자신에게 그 천직은 ‘유튜브를 잘하는 방법’이다.",
    s6_t="실전 — 두 층으로 나눈다",
    s6_p1="실행은 두 층이다. 귀찮은 일은 자동화로 넘기고, 남는 시간에 노는 일을 한다.",
    s6_p2="자동화 쪽 예는 돈 관리, 이메일 확인, 간단한 문서 작업이고 — 주말에 조금만 하면 되고 강의는 필요 없다고 말한다. 놀이 쪽 예는 영상을 더 재밌게 만드는 방법, 새 편집 방법, 새 모션 그래픽, 나보다 잘하는 사람의 분석이다.",
    s7_t="이래도 좋고 저래도 좋다",
    s7_p1="마무리는 태세 전환이 아니라 대칭이다. AI가 모두를 대체하면 “잘 놀다 갑니다” 하면 되는 것이고, 대체가 늦으면 좋아하는 일로 돈을 벌며 AI를 쓴다.",
    s7_th=["경우", "영상에서 ED가 말한 것"],
    s7_rows=[("AI가 정말 모든 사람을 대체한다", "“제 입장에서는 그냥 잘 놀다 갑니다 하면 되는 거고” (04:25)"),
             ("대체하지 못하는 기간이 오래된다", "“AI를 쓰면서 내가 좋아하는 일로 돈을 벌 수 있으니까 그래서 좋고” (04:28)")],
    s7_note="<b>정리자 해설.</b> 이 구조는 리스크를 없애 주는 게 아니라 두 결과를 모두 자기 편으로 만든다. ‘그 업’의 수익성이 얼마인지는 영상이 다루지 않는다.",
    s8_t="해석 주의 — 무엇이 측정이고 무엇이 발화인가",
    s8_th=["항목", "영상에서 본 것", "확인 결과"],
    s8_rows=[
        ("자동 자막 “엔트로피”", "00:55 무렵 자막이 ‘엔트로피의 공동 창업자’로 받아쓴다", "02:18 자막과 문맥은 앤스로픽(Anthropic). 자동 자막 오인식."),
        ("모델 이름 ‘페이블’", "“최상위 모델인 페이블에서 오푸스로” 자동 다운그레이드", "영상 발화 그대로 옮김. 외부 확인은 하지 않음."),
        ("펑지의 글 원문", "화면은 한국어 번역판. 1~2번 항목은 화면에 나오지 않음", "중국어 원문은 확인하지 않았고, 화면에 보인 문구만 옮김."),
        ("샷 자동 분류", "9샷 · 3D 97% / AI 3% (신뢰도 0.44)", "토킹 헤드에서는 부정확. 실제 화면은 인물 1명 + 삽입 패널 4개."),
        ("설명란·챕터", "설명란 비어 있고 챕터 없음", "구간 목록은 자막 타임스탬프로 정리자가 재구성."),
        ("잭 클라크 클립", "Sky News 워터마크 클립, 00:45–00:53", "짧은 삽입. 원본 인터뷰 전체는 확인하지 않음."),
    ],
    anatom_t="영상 해부",
    anatom_p="영상 파일과 자막 파일에서 직접 측정한 값이다. 구간 목록은 정리자가 자막 타임스탬프로 다시 만든 것이고, 원본 영상에는 챕터가 없다.",
    m_th=["측정 항목", "값", "방법·비고"],
    m_rows=[
        ("길이", "297.9초 (4:58)", "컨테이너 메타데이터"),
        ("해상도 · 프레임레이트", "1920×1080 · 30fps", "비디오 스트림 (고정 프레임레이트)"),
        ("샷", "9개 · 평균 33.1초", "자동 분해 · 컷 3 / 점프컷 5 / 시작 1"),
        ("화면 유형 (자동 추정)", "3D 97% · AI 3% · 신뢰도 0.44", "픽셀 통계 추정 — 토킹 헤드에는 부정확"),
        ("삽입 그래픽", "4개 (00:06 펑지 글 · 00:45 인터뷰 클립 · 01:13 채널 카드 · 03:14 명언 카드)", "프레임 확인"),
        ("음성", "있음 · RMS −17.9 dBFS · 무음 4.6%", "오디오 분석"),
        ("음악", "감지 비율 5% (사실상 배경음 없음)", "오디오 분석"),
        ("효과음 후보", "150개 · 저신뢰", "음성 사이의 과도 신호 — 확정 아님"),
        ("자막", "307줄 · 한국어 자동 자막", "자막 파일"),
    ],
    script_t="전체 스크립트",
    script_p="자동 자막을 문단 단위로 정리한 원문(한국어)이다. 오인식 구간이 있으니 본문과 대조해 읽으세요.",
    script_sum="스크립트 펼치기",
    refs_t="출처와 권리",
    refs_p="원본 영상은 애드(ED)의 것이다. 이 페이지는 영상의 주장·수치·화면 구성을 인용해 재구성한 해설이며, 영상 파일이나 캡처 이미지, 인물 사진은 싣지 않았다. 모든 그림은 SVG로 다시 그린 것이고 등장인물의 초상은 넣지 않았다. 권리자가 원하면 내리겠다.",
    refs_li=["원본 영상 — 애드(ED), 「천재 개발자의 AI 시대 최종 결론」 (2026.12.21, 4:58)",
             "영상 안 인용 — 펑지(冯骥) 웨이보 글(12-12 16:47), 잭 클라크 Sky News 인터뷰 클립, 나발 라비칸트 명언",
             "자동 자막 — 한국어 자동 생성 자막을 문단 단위로 정리"],
    footer_l="원본 영상", footer_c="영상 해부 · 정리: dogebi", footer_n="수치는 영상 파일과 자막 파일에서 직접 측정했고, 해석과 인용은 본문에 표시했다.",
    cand="공유·인용 시 출처를 남겨 주세요.",
    cap_post="영상 00:06–00:16에 깔린 웨이보 글 화면을 SVG로 다시 그린 것. 화면에 보인 구간만 옮겼고, 3번 항목의 형광 강조는 영상과 같다. 노란 강조 외의 문장부호·오탈자는 원문 그대로다.",
    cap_quote="영상 00:45–00:53에 삽입된 인터뷰 클립의 대사. 인물 사진 없이 인용 카드로 다시 그렸다.",
    cap_half="ED가 자기 경험으로 말한 시간표를 도식화한 것 (01:10–02:03 발화 기반).",
    cap_gate="앤스로픽의 사용 제한에 대한 ED의 설명(02:18–02:38)을 도식화한 것. 모델 이름은 영상 발화 그대로.",
    cap_stack="실전 구조(03:46–04:20)를 두 층으로 정리한 것.",
    # svg texts
    post=dict(
        ui="微博正文", handle="Yocar-冯骥", meta="12-12 16:47 · 来自 微博视频号",
        blocks=[
            ("p", "AI에 대한 제 감정은 이제 꽤 안정됐다고 생각했는데, 오늘 GPT-6.3 Astra의 실전 테스트들이 쏟아지는 걸 보고 나니 여전히 마음이 가라앉지 않습니다."),
            ("p", "이 느낌을 굳이 한 단어로 표현하자면, 머릿속에 제일 먼저 떠오른 말은——참절인환(慘絶人寰)."),
            ("p", "대단한 건 AI이지, 소원을 빌고 엔터를 누른 제가 아니니까요."),
            ("hl", "3. 누구든 SOTA AI에 기대어 원래 없던 장기적인 시장 경쟁력을 얻겠다는 건 확률이 낮은 일이고, 기본적으로 환상입니다."),
            ("p", "4. AI가 정말로 내 시간을 조금 아껴 준다면, 그 시간은 쉬고, 놀고, 산책하고, 연애하고, 멍때리는 데 쓰세요. 아예 그냥 흘려보내도 됩니다——그게 “AI 활용”의 올바른 사용법입니다."),
            ("p", "5. 앞으로 누가 또 AI 불안을 퍼뜨리더라도, 적어도 욕해서 강의를 사지는 마세요. AI를 쓰는 요령은 전부 금방 낡습니다. AI를 잘 쓰는 가장 좋은 방법은 AI한테 어떻게 하면 잘 쓰는지 직접 묻는 겁니다."),
            ("cut", "6. 포스트 AI 시대에는 잘 자고 잘 먹고 잘 …"),
        ]),
    quote=dict(tag="SKY NEWS", en="Yeah, next year it's going to feel like 10 times this year. So get some sleep over Christmas. I'm going to do the same.",
               tr="내년은 올해의 10배처럼 느껴질 겁니다. 크리스마스에 좀 푹 자세요. 저도 그럴 겁니다.",
               who="잭 클라크 — 앤스로픽 공동 창업자"),
    half=dict(
        nodes=[("지난해", ["채널에서 ‘AI 잘 쓰는 방법’을", "가르치며 콘텐츠를 만들었다"]),
               ("3개월", ["배운 것 · 가르친 것이", "쓸모없어졌다"]),
               ("지금", ["공식 문서가 말하는 잘 쓰는 법:", "‘원하는 답을 명확하고", "구체적으로 제시하라’"])],
        foot="성능만이 아니라 편의성이 같이 좋아진다 — 요령은 더 빨리 낡는다"),
    gate=dict(
        rows=[("기존", "바이오 · 보안 질문", "최상위 모델 ‘페이블’ → ‘오푸스’로 자동 다운그레이드"),
              ("추가", "AI 개발 질문", "같은 제한을 AI 개발 영역에도 적용한다")],
        foot="모델 발전은 기하급수적 — 그러나 프론티어 랩이 공개하지 않을 수 있다"),
    stack=dict(
        a_t="맡기는 층 — 자동화", a_note="주말이면 충분 · 강의 불필요",
        a_items=["돈 관리", "이메일 확인", "간단한 문서 작업"],
        b_t="노는 층 — 천직 · 예술", b_note="AI와 함께 직접 한다",
        b_items=["더 재밌는 영상 만들기", "새 편집 방법", "새 모션 그래픽", "더 잘하는 사람 분석"]),
)

T["en"] = dict(
    title="A genius developer's final verdict on the AI era — teardown",
    kicker="Video teardown notes · ED (애드) · 2026-12-21",
    h1a="A genius developer's", h1b="final verdict", h1em="on the AI era",
    lede="Feng Ji, the CEO of Game Science (Black Myth: Wukong), wrote that learning to use AI is pointless — just sleep. YouTuber ED agrees with half of it and argues with the other half. Here is the 4:58 video, broken down claim by claim.",
    mt_src_l="Source", mt_src="ED (애드)<br>“천재 개발자의 AI 시대 최종 결론”",
    mt_pub_l="Published", mt_pub="2026-12-21 · 4:58 (1920×1080, 30 fps)",
    mt_who_l="Quoted in the video", mt_who="Feng Ji (Weibo post) · Jack Clark (interview clip) · Naval Ravikant (quote)<br>4 on-screen inserts — all redrawn as SVG",
    toc_title="Contents",
    toc=[("s1", "One-line verdict"), ("s2", "The sleep theory"), ("s3", "A 3-month shelf life"),
         ("s4", "The objection — it may not ship"), ("s5", "The fix — find the work, amplify"),
         ("s6", "In practice — two layers"), ("s7", "Fine either way"),
         ("s8", "Reading notes"), ("anatom", "Anatomy"), ("script", "Transcript"), ("refs", "Sources")],
    s1_t="One-line verdict",
    s1_p1="The video introduces the “great sleep theory” (AI will do everything, so go to sleep), accepts its premise — models keep getting faster — and rejects its conclusion — do nothing. It ends with the opposite proposal: find the work that is play for you and work for others, then amplify it with AI.",
    s1_p2="The structure has three steps. ① Quote — Feng Ji's post and Jack Clark's clip. ② The objection — Anthropic is restricting its own models from AI-development work. ③ The method — hunt your calling, delegate the chores.",
    kpis=[("4:58", "runtime · 297.9 s"), ("9", "auto-detected shots · 33.1 s avg"),
          ("4", "graphics/clips inserted on screen"), ("307", "caption cues · ≈1,590 words")],
    s1_note="Figures are measured from the video file, the caption file and the automatic breakdown. The shot-type classifier is unreliable on talking heads and is listed only as a hint.",
    chap_h="Chapters (analyst reconstruction — the source video has none)",
    s2_t="The sleep theory — Feng Ji's post",
    s2_p1="The video opens on a Weibo post by Feng Ji (冯骥, Yocar) — CEO of Game Science, the studio behind Black Myth: Wukong. What is on screen is not the Chinese original but a Korean translation, and the scroll stops mid-post (items 3–6).",
    s2_p2="There are two claims. ① Any hope of gaining long-term competitive advantage by leaning on SOTA AI is, basically, a fantasy. ② If AI saves you time, spend that time sleeping, playing, walking, dating, staring into space.",
    s2_q="“Have you heard of the great sleep theory? … don't study AI, don't worry, just get a good night's sleep.”",
    s2_qcite="Captions, 00:00–00:33 (translated)",
    s2_p3="Then an interview clip of Anthropic co-founder Jack Clark is dropped in: “Next year is going to feel like 10 times this year. So get some sleep over Christmas. I'm going to do the same.”",
    s3_t="Why it sounds frightening — the 3-month shelf life",
    s3_p1="ED's first reaction is not excitement but fear. This year already felt dizzying; ten times that is a lot.",
    s3_p2="His evidence is personal. Until a year ago he taught “how to use AI well” on his channel; as models advanced, what he had learned went stale within three months. And what improves is not only capability but convenience — the official docs (Anthropic, ChatGPT) boil the whole craft down to one line: state clearly and specifically what you want.",
    s3_note="<b>Paraphrase, not a quote.</b> ED renders that advice as “AI is smarter than you, so stop being clever and just say what you want properly.” That is his paraphrase, not the document's sentence.",
    s4_t="The objection — speed is promised, access is not",
    s4_p1="What ED disagrees with is the second claim — “do nothing, sleep well”. He accepts that the day AI does everything will come; he objects that nobody knows when, and that the gap may last far longer than we assume.",
    s4_p2="His example is Anthropic. It already auto-downgraded bio and security questions from its top model “Fable” to “Opus”, and recently extended that limit to AI development itself. Model names are quoted exactly as spoken in the video.",
    s4_p3="So his conclusion: model progress really is exponential, but the frontier labs may simply not release it. Assuming that models keep improving and that we get to use them at full strength is, in his words, naive.",
    s5_t="The fix — find the work, amplify it",
    s5_p1="What he proposes is not exploration but amplification: find your own work and grow it with AI. More precisely, borrow Naval Ravikant's line — find the work that is play to you and work to others.",
    s5_q="“Find your own work and amplify it through AI … find the work that is play to you and work to someone else.”",
    s5_qcite="Captions, 03:04–03:20 (translated) · quoting Naval Ravikant",
    s5_p2="In other words, find your calling. Then explore that calling with AI, widen your knowledge, play with it. ED's own calling is “how to do YouTube well”.",
    s6_t="In practice — two layers",
    s6_p1="Execution splits in two. Hand the annoying parts to automation, and spend what is left on the part that plays.",
    s6_p2="The automation list: money management, email triage, simple documents — a weekend's work, no course needed, he says. The play list: making videos more fun, new editing methods, new motion graphics, studying people who are better than him.",
    s7_t="Fine either way",
    s7_p1="The ending is not a pivot but a symmetry. If AI replaces everyone he gets to say “well, I had a good time”; if replacement takes longer he earns money doing what he loves, with AI.",
    s7_th=["Case", "What ED says in the video"],
    s7_rows=[("AI really does replace everyone", "“From my side, I just had a good time and that's that.” (04:25)"),
             ("Replacement takes a long time", "“I earn money doing what I love, using AI — so that's good too.” (04:28)")],
    s7_note="<b>Analyst's note.</b> The structure does not remove the risk; it makes both outcomes work for him. How profitable “that work” is per person is not addressed in the video.",
    s8_t="Reading notes — what is measured, what is spoken",
    s8_th=["Item", "What the video shows", "Check"],
    s8_rows=[
        ("Auto-caption “Entropy”", "Around 00:55 the caption reads “co-founder of Entropy”", "The 02:18 caption and the context say Anthropic. Automatic mishearing."),
        ("Model name “Fable”", "“from the top model Fable to Opus”, auto-downgrade", "Transcribed as spoken. Not verified externally."),
        ("Feng Ji's original post", "The screen shows a Korean translation; items 1–2 never appear", "The Chinese original was not checked; only the on-screen text is quoted."),
        ("Shot classifier", "9 shots · 3D 97% / AI 3% (confidence 0.44)", "Unreliable on talking heads. Real screen: one presenter + 4 inserted panels."),
        ("Description & chapters", "Empty description, no chapters", "The chapter list is reconstructed from caption timestamps."),
        ("Jack Clark clip", "Sky News watermark, 00:45–00:53", "A short insert; the full interview was not checked."),
    ],
    anatom_t="Anatomy",
    anatom_p="Measured directly from the video and caption files. The chapter list was rebuilt from caption timestamps; the source video has no chapters.",
    m_th=["Measurement", "Value", "Method / note"],
    m_rows=[
        ("Length", "297.9 s (4:58)", "container metadata"),
        ("Resolution · frame rate", "1920×1080 · 30 fps", "video stream (constant frame rate)"),
        ("Shots", "9 · 33.1 s average", "automatic breakdown · cut 3 / jump cut 5 / start 1"),
        ("Screen type (auto estimate)", "3D 97% · AI 3% · confidence 0.44", "pixel statistics — unreliable for a talking head"),
        ("Inserted graphics", "4 (00:06 post · 00:45 interview clip · 01:13 channel card · 03:14 quote card)", "frame inspection"),
        ("Voice", "present · RMS −17.9 dBFS · silence 4.6%", "audio analysis"),
        ("Music", "5% detected (effectively no bed)", "audio analysis"),
        ("SFX candidates", "150 · low confidence", "transients between speech — not confirmed"),
        ("Captions", "307 cues · Korean automatic captions", "caption file"),
    ],
    script_t="Transcript",
    script_p="The automatic Korean captions, grouped into paragraphs. It contains mishearings — read it against the body text.",
    script_sum="Open the transcript",
    refs_t="Sources and rights",
    refs_p="The source video belongs to ED. This page is a commentary that quotes the video's claims, figures and screen layout; it hosts no video file, no screenshot and no photograph of any person. Every drawing is an SVG redrawn here, with no portrait of any person in it. Takedown on request.",
    refs_li=["Source video — ED, “천재 개발자의 AI 시대 최종 결론” (2026-12-21, 4:58)",
             "Quoted inside — Feng Ji (冯骥) Weibo post (12-12 16:47), Jack Clark Sky News interview clip, Naval Ravikant quote",
             "Captions — Korean automatic captions, grouped into paragraphs"],
    footer_l="Source video", footer_c="Teardown · notes: dogebi", footer_n="Figures measured from the video and caption files; interpretation and quotation are marked in the text.",
    cand="Please keep the credit when quoting.",
    cap_post="Redrawn as SVG from the Weibo post shown at 00:06–00:16. Only the visible span is copied; the yellow highlight on item 3 is the video's. Text is translated from the Korean version on screen.",
    cap_quote="The line spoken in the interview clip inserted at 00:45–00:53, redrawn as a quote card with no portrait.",
    cap_half="Diagram of the timeline ED gives from his own experience (01:10–02:03).",
    cap_gate="Diagram of ED's explanation of Anthropic's usage limits (02:18–02:38). Model names are as spoken.",
    cap_stack="The practical structure (03:46–04:20) as two layers.",
    post=dict(
        ui="微博正文", handle="Yocar-冯骥", meta="12-12 16:47 · 来自 微博视频号",
        blocks=[
            ("p", "I thought my feelings about AI had settled down, but seeing the flood of GPT-6.3 Astra test results today, my heart still sinks."),
            ("p", "If I had to put this feeling into one word, the first that comes to mind is 惨绝人寰 (unbearably brutal)."),
            ("p", "The impressive one is the AI — not me, praying and pressing enter."),
            ("hl", "3. Anyone hoping to gain long-term market advantage they never had by leaning on SOTA AI is betting on a low probability — basically a fantasy."),
            ("p", "4. If AI really does save you a little time, spend that time resting, playing, walking, dating, spacing out. Letting it just flow by is fine too — that is the proper use of “using AI”."),
            ("p", "5. If someone spreads AI anxiety again, at least don't buy a lecture out of anger. Every trick for using AI goes stale fast. The best way to use AI well is to ask the AI directly how to use it well."),
            ("cut", "6. In the post-AI era, sleep well, eat well, well …"),
        ]),
    quote=dict(tag="SKY NEWS", en="Yeah, next year it's going to feel like 10 times this year. So get some sleep over Christmas. I'm going to do the same.",
               tr=None,
               who="Jack Clark — co-founder, Anthropic"),
    half=dict(
        nodes=[("Last year", ["Taught “how to use AI well”", "and made videos about it"]),
               ("3 months", ["What he learned and taught", "stopped being useful"]),
               ("Now", ["The docs' whole advice:", "“state what you want", "clearly and specifically”"])],
        foot="Convenience improves along with capability — the tricks expire even faster"),
    gate=dict(
        rows=[("Already", "bio · security questions", "top model “Fable” → auto-downgraded to “Opus”"),
              ("New", "AI development questions", "the same limit is now applied to AI-R&D work")],
        foot="Progress is exponential — but frontier labs may not ship it"),
    stack=dict(
        a_t="Delegate — automation", a_note="a weekend's work · no course needed",
        a_items=["money management", "email triage", "simple documents"],
        b_t="Play — calling · craft", b_note="done by hand, with AI",
        b_items=["more fun videos", "new editing", "new motion graphics", "studying the best"]),
)

T["zh"] = dict(
    title="天才开发者的 AI 时代最终结论 — 视频拆解",
    kicker="视频拆解笔记 · 애드(ED) · 2026-12-21",
    h1a="天才开发者的", h1b="AI 时代", h1em="最终结论",
    lede="做出《黑神话：悟空》的游戏科学 CEO 冯骥写道：学 AI 没用，睡吧。YouTuber ED 同意一半，反对一半。这是这条 4 分 58 秒视频的逐句拆解。",
    mt_src_l="原片", mt_src="애드(ED)<br>《천재 개발자의 AI 시대 최종 결론》",
    mt_pub_l="发布", mt_pub="2026-12-21 · 4 分 58 秒（1920×1080，30fps）",
    mt_who_l="片中引用", mt_who="冯骥（微博文章）· Jack Clark（采访片段）· Naval Ravikant（名言）<br>画面插入图形 4 个 — 全部用 SVG 重绘",
    toc_title="目录",
    toc=[("s1", "一句话结论"), ("s2", "大睡眠理论"), ("s3", "三周有效期的三个月"),
         ("s4", "反驳 — 未必会开放"), ("s5", "解法 — 找到自己的事"),
         ("s6", "实践 — 两层"), ("s7", "这样也好那样也好"),
         ("s8", "解读注意"), ("anatom", "视频解剖"), ("script", "完整字幕"), ("refs", "来源")],
    s1_t="一句话结论",
    s1_p1="视频先介绍“大睡眠理论”（AI 什么都会做，睡吧），承认其前提——模型会继续变快——但拒绝其结论：什么都别做。结尾给出相反的建议：找到那件“对我是玩、对别人是活”的事，再用 AI 放大它。",
    s1_p2="结构分三段。① 引用——冯骥的文章与 Jack Clark 的片段；② 反驳依据——Anthropic 禁止用自家模型做 AI 开发的消息；③ 方法——寻找天职，把杂事交给自动化。",
    kpis=[("4:58", "时长 · 297.9 秒"), ("9", "自动检测镜头 · 平均 33.1 秒"),
          ("4", "画面插入的图形/片段"), ("307", "字幕条 · 约 1,590 词")],
    s1_note="数值来自视频文件、字幕文件和自动分解结果。镜头类型的自动分类对真人讲述画面并不可靠，仅作参考。",
    chap_h="视频分段（整理者重建——原片没有章节）",
    s2_t="大睡眠理论 — 冯骥的文章",
    s2_p1="视频从冯骥（Yocar，游戏科学 CEO，《黑神话：悟空》的制作者）的一条微博文章开始。屏幕上放的不是中文原文，而是韩文译本，且滚动的停点只到文章中间（第 3–6 条）。",
    s2_p2="主张有两条。① 想靠 SOTA AI 获得本来不存在的长期竞争优势，基本上是一种幻想。② 如果 AI 真的替你省下一点时间，就把它用在休息、玩、散步、恋爱、发呆上。",
    s2_q="“各位听过‘大睡眠理论’吗？…… 总之不要学 AI，不要担心，好好睡一觉就行了。”",
    s2_qcite="字幕 00:00–00:33 摘录（译文）",
    s2_p3="接着插入一段 Anthropic 联合创始人 Jack Clark 的采访片段：“明年会像今年的十倍。所以圣诞假期好好睡吧，我也打算这么做。”",
    s3_t="为什么听起来可怕 — 三个月的保质期",
    s3_p1="ED 听完的反应不是兴奋，而是恐惧。今年已经够让人头晕了，还要再乘十倍。",
    s3_p2="他的证据是自己的经历。一年前他还在频道里讲“如何用好 AI”，随着模型变快，三个月前学的东西就已作废。而且变化的不仅是能力，还有便利性——官方文档（Anthropic、ChatGPT）把用法浓缩成一句：把你的需求讲清楚、讲具体。",
    s3_note="<b>措辞提示。</b>ED 把这句文档建议转述成“AI 比你聪明得多，别耍花招，把你要的讲清楚就行”。这是他的转述，不是文档原句。",
    s4_t="反驳 — 速度有保证，开放没有",
    s4_p1="ED 不同意的是第二条主张——“什么都别做，好好睡”。他承认 AI 什么都能做的那天会到来，但那天的日期没人知道，中间这段时间可能比想象中长得多。",
    s4_p2="他举的例子是 Anthropic。此前遇到生物、安全问题，最高模型“Fable”会自动降级为“Opus”，而最近这项限制也被用在了 AI 开发领域。模型名按片中说法照录。",
    s4_p3="所以他的结论是：模型的发展确实是指数级的，但前沿实验室也可能不公开。认为模型会一直进步、而我们能原样使用它，是太天真的想法。",
    s5_t="解法 — 找到自己的事，用 AI 放大",
    s5_p1="他提出的不是探索，而是放大：找到自己的事，再用 AI 把它做大。更准确的说法借用了 Naval Ravikant——去找那件“对我是玩、对别人是活”的事。",
    s5_q="“找到自己的事，用 AI 把它放大…… 去找那件对我来说是玩、对别人来说是活的事。”",
    s5_qcite="字幕 03:04–03:20 摘录（译文）· 引自 Naval Ravikant",
    s5_p2="换句话说，就是寻找天职。然后用 AI 一起探索这个天职、扩展知识、拿来玩。对 ED 自己，那个天职是“把 YouTube 做好”。",
    s6_t="实践 — 分成两层",
    s6_p1="执行分两层：烦人的事交给自动化，剩下的时间做“玩”的那部分。",
    s6_p2="自动化那边：记账、查邮件、简单文档——他说一个周末就够，不用买课。玩那边：让视频更有趣、新的剪辑方法、新的动态图形、分析比自己更强的人。",
    s7_t="这样也好，那样也好",
    s7_p1="结尾不是转向，而是对称。AI 真的取代所有人，他可以“就是痛快地玩一场过去了”；取代来得慢，他就用 AI 做着喜欢的事赚钱。",
    s7_th=["情形", "片中 ED 的说法"],
    s7_rows=[("AI 真的取代所有人", "“在我看来，就是好好玩一场走人。” (04:25)"),
             ("取代的时间很长", "“我用 AI 做着喜欢的事赚钱，所以也不错。” (04:28)")],
    s7_note="<b>整理者解说。</b>这个结构并不是消除风险，而是让两种结果都对自己有利。“那件事”能赚多少钱，片中并未讨论。",
    s8_t="解读注意 — 哪些是测量，哪些是发言",
    s8_th=["项目", "片中看到", "核对结果"],
    s8_rows=[
        ("自动字幕“엔트로피”", "00:55 前后字幕写成“熵的联合创始人”", "02:18 的字幕和上下文是 Anthropic。自动字幕误听。"),
        ("模型名“Fable”", "“最高模型从 Fable 降到 Opus”的自动降级", "按片中原话照录，未做外部核实。"),
        ("冯骥文章原文", "屏幕是韩文译本，第 1–2 条没有出现在画面里", "未核对中文原文，只转写画面上出现的文字。"),
        ("镜头自动分类", "9 镜头 · 3D 97% / AI 3%（置信度 0.44）", "对真人讲述不准确。实际画面：1 位讲述者 + 4 个插入面板。"),
        ("简介与章节", "简介为空，没有章节", "分段表由整理者按字幕时间戳重建。"),
        ("Jack Clark 片段", "带 Sky News 水印的片段，00:45–00:53", "短插入；未核对完整采访。"),
    ],
    anatom_t="视频解剖",
    anatom_p="数值直接测自视频与字幕文件。分段表由整理者按字幕时间戳重建，原片没有章节。",
    m_th=["测量项", "数值", "方法/备注"],
    m_rows=[
        ("时长", "297.9 秒（4:58）", "容器元数据"),
        ("分辨率 · 帧率", "1920×1080 · 30fps", "视频流（恒定帧率）"),
        ("镜头", "9 个 · 平均 33.1 秒", "自动分解 · 切 3 / 跳切 5 / 起 1"),
        ("画面类型（自动估计）", "3D 97% · AI 3% · 置信度 0.44", "像素统计——对真人讲述不准确"),
        ("插入图形", "4 个（00:06 文章 · 00:45 采访片段 · 01:13 频道卡 · 03:14 名言卡）", "逐帧确认"),
        ("人声", "有 · RMS −17.9 dBFS · 静音 4.6%", "音频分析"),
        ("音乐", "检测比例 5%（基本无背景乐）", "音频分析"),
        ("音效候选", "150 个 · 低置信度", "人声间隙的瞬态——未确认"),
        ("字幕", "307 条 · 韩文自动字幕", "字幕文件"),
    ],
    script_t="完整字幕",
    script_p="韩文自动字幕按段落整理。存在误听，请与正文对照阅读。",
    script_sum="展开字幕",
    refs_t="来源与权利",
    refs_p="原片版权属于 ED。本页是引用其主张、数值与画面结构的解说，不托管视频文件，也不使用截图或人物照片。所有图均为 SVG 重绘，不含人物肖像。权利人如有异议即下架。",
    refs_li=["原片——ED《천재 개발자의 AI 시대 최종 결론》（2026-12-21，4:58）",
             "片内引用——冯骥微博文章（12-12 16:47）、Jack Clark Sky News 采访片段、Naval Ravikant 名言",
             "字幕——韩文自动字幕，按段落整理"],
    footer_l="原片", footer_c="视频拆解 · 整理：dogebi", footer_n="数值测自视频与字幕文件；解说与引用在正文中标明。",
    cand="引用时请保留出处。",
    cap_post="按 00:06–00:16 画面上的微博文章重绘的 SVG。只抄录画面可见部分，第 3 条的黄色高亮与片中一致。文字由画面上的韩文译本转译，非中文原文。",
    cap_quote="00:45–00:53 插入的采访片段台词，用无肖像的引用卡重绘。",
    cap_half="把 ED 用自己的经历给出的时间表画成示意图（01:10–02:03 发言）。",
    cap_gate="把 02:18–02:38 ED 对 Anthropic 使用限制的说明画成示意图，模型名按片中说法。",
    cap_stack="把实践结构（03:46–04:20）整理为两层。",
    post=dict(
        ui="微博正文", handle="Yocar-冯骥", meta="12-12 16:47 · 来自 微博视频号",
        blocks=[
            ("p", "我原以为自己对 AI 的感受已经相当稳定了，可今天看到 GPT-6.3 Astra 的实战测试一涌而出，心还是沉了下去。"),
            ("p", "如果一定要用一个词形容这种感觉，脑子里最先冒出来的词是——惨绝人寰。"),
            ("p", "厉害的是 AI，不是那个许愿、按下回车的人。"),
            ("hl", "3. 想靠 SOTA AI 获得本来不存在的长期市场竞争力，概率很低，基本上是一种幻想。"),
            ("p", "4. 如果 AI 真的替你省下一点时间，就把这些时间用在休息、玩、散步、恋爱、发呆上。干脆让它流走也无妨——那才是“用 AI”的正确用法。"),
            ("p", "5. 以后谁再散播 AI 焦虑，至少别气得去买课。用 AI 的诀窍很快都会过时。用好 AI 最好的办法，是直接问 AI 该怎么用好它。"),
            ("cut", "6. 后 AI 时代，好好睡、好好吃、好好……"),
        ]),
    quote=dict(tag="SKY NEWS", en="Yeah, next year it's going to feel like 10 times this year. So get some sleep over Christmas. I'm going to do the same.",
               tr="明年会像今年的十倍。圣诞假期好好睡吧，我也打算这么做。",
               who="Jack Clark — Anthropic 联合创始人"),
    half=dict(
        nodes=[("一年前", ["在频道里讲“如何用好 AI”", "并做成内容"]),
               ("三个月", ["学到和教出去的东西", "都失效了"]),
               ("现在", ["官方文档说的用法只剩：", "“把想要的", "讲清楚、讲具体”"])],
        foot="不只是能力，便利性也在变好——诀窍过期得更快"),
    gate=dict(
        rows=[("已有", "生物 · 安全问题", "最高模型“Fable” → 自动降级为“Opus”"),
              ("新增", "AI 开发问题", "同样的限制也应用到 AI 开发领域")],
        foot="模型发展是指数级的——但前沿实验室可能不公开"),
    stack=dict(
        a_t="交出去的一层 — 自动化", a_note="一个周末就够 · 不用买课",
        a_items=["记账", "查邮件", "简单文档"],
        b_t="玩的一层 — 天职 · 创作", b_note="和 AI 一起亲手做",
        b_items=["让视频更有趣", "新剪辑方法", "新动态图形", "分析更强的人"]),
)

T["ja"] = dict(
    title="天才開発者の AI 時代 最終結論 — 動画分解",
    kicker="動画分解ノート · 애드(ED) · 2026-12-21",
    h1a="天才開発者の", h1b="AI 時代", h1em="最終結論",
    lede="『黒神話：悟空』を作ったゲームサイエンス代表の馮驥は「AI の勉強は無意味だ、寝ろ」と書いた。YouTuber の ED はその半分に賛成し、半分に反対する。4分58秒の動画を一主張ずつ分解した。",
    mt_src_l="原動画", mt_src="애드(ED)<br>「천재 개발자의 AI 시대 최종 결론」",
    mt_pub_l="公開", mt_pub="2026-12-21 · 4分58秒（1920×1080、30fps）",
    mt_who_l="動画内の引用", mt_who="馮驥（Weibo 投稿）· Jack Clark（インタビュー映像）· Naval Ravikant（名言）<br>画面挿入グラフィック 4 点 — すべて SVG で描き直し",
    toc_title="目次",
    toc=[("s1", "一行結論"), ("s2", "大睡眠理論"), ("s3", "3か月の賞味期限"),
         ("s4", "反論 — 公開されるとは限らない"), ("s5", "答え — 自分の仕事を増幅"),
         ("s6", "実践 — 二層"), ("s7", "どちらでもよい"),
         ("s8", "読解の注意"), ("anatom", "動画の解剖"), ("script", "全字幕"), ("refs", "出典")],
    s1_t="一行結論",
    s1_p1="動画は「大睡眠理論」（AI が何でもやってくれる、だから寝ろ）を紹介し、前提——モデルはさらに速くなる——は認めつつ、結論——何もしなくていい——は退ける。代わりに「自分には遊びだが他人には仕事である仕事」を見つけて AI で増幅せよ、という提案で終わる。",
    s1_p2="構成は三段。① 引用——馮驥の投稿と Jack Clark の映像。② 反論の根拠——Anthropic が自社モデルを AI 開発に使わせないようにしているという話。③ 方法——天職探しと自動化への委任。",
    kpis=[("4:58", "長さ · 297.9 秒"), ("9", "自動検出ショット · 平均 33.1 秒"),
          ("4", "画面に挿入された図・映像"), ("307", "字幕行 · 約 1,590 語")],
    s1_note="数値は動画ファイル・字幕ファイル・自動分解の結果から測ったもの。ショット種別の自動分類はトーキングヘッドでは不正確なので参考程度。",
    chap_h="動画の区間（整理者による再構成——原動画にチャプターはない）",
    s2_t="大睡眠理論 — 馮驥の投稿",
    s2_p1="動画は馮驥（Yocar、ゲームサイエンス代表、『黒神話：悟空』の制作者）の Weibo 投稿から始まる。画面に映っているのは中国語原文ではなく韓国語訳で、スクロールが止まるのは投稿の途中（3〜6番）。",
    s2_p2="主張は二つ。① SOTA AI に頼って本来ない長期的な競争力を得ようというのは、基本的に幻想である。② AI が時間を少しでも節約してくれるなら、その時間は休み、遊び、散歩し、恋をし、ぼんやりするために使え。",
    s2_q="「みなさん、大睡眠理論をご存じですか？…… とにかく AI の勉強はやめて、心配もしないで、ぐっすり寝なさいということです」",
    s2_qcite="字幕 00:00–00:33 抜粋（訳）",
    s2_p3="続いて Anthropic 共同創業者 Jack Clark のインタビュー映像が挿し込まれる。「来年は今年の 10 倍のように感じられますよ。クリスマスはしっかり寝てください。私もそうします」。",
    s3_t="なぜ怖く聞こえるか — 3か月の賞味期限",
    s3_p1="ED の第一声は期待ではなく恐怖だ。今年も十分に目が回ったのに、その 10 倍だという。",
    s3_p2="根拠は自分の経験にある。1年前までチャンネルで「AI をうまく使う方法」を教えていたが、モデルが速くなるにつれ、学んだことは3か月で使い物にならなくなった。変わるのは性能だけでなく利便性でもある——公式ドキュメント（Anthropic、ChatGPT）が言ううまい使い方は「欲しい答えを明確かつ具体的に示せ」の一行に縮んだ。",
    s3_note="<b>言い換えに注意。</b>ED はこの文書の助言を「AI はあんたよりずっと賢いから、生意気言ってないで欲しいものをきちんと言え」と要約している。文書の文ではなく彼の言い換えだ。",
    s4_t="反論 — 速さは保証、公開は保証されない",
    s4_p1="ED が同意しないのは二つ目の主張——「何もせず、よく寝ろ」——だ。AI がすべてをやってくれる日が来ること自体は認めるが、その日がいつかは誰も知らず、その間は思ったよりずっと長いかもしれないと言う。",
    s4_p2="例に挙げるのは Anthropic。もともとバイオ・セキュリティの質問には最上位モデル「フェイブル」を「オーパス」へ自動で降格していたが、最近はその制限を AI 開発にも適用したという。モデル名は動画の音声どおりの表記。",
    s4_p3="だから彼の結論は「モデルの進歩は指数的だが、フロンティアラボがそれを公開しない可能性もある」だ。モデルが進歩し続け、こちらがそのまま使えるという前提が甘い、という。",
    s5_t="答え — 自分の仕事を見つけ、増幅する",
    s5_p1="彼が示すのは探索ではなく増幅だ。自分の仕事を見つけ、AI でそれを大きくする。正確には Naval Ravikant の言い回しを借りる——「自分には遊びだが他人には仕事である仕事」を見つけろと。",
    s5_q="「自分の仕事を見つけて、AI でその仕事を増幅するんです…… 自分には遊びで、他人には仕事である仕事を見つけるんです」",
    s5_qcite="字幕 03:04–03:20 抜粋（訳）· Naval Ravikant 引用",
    s5_p2="言い換えれば天職探しだ。そのうえで AI と一緒にその天職を探検し、知識を広げ、遊ぶ。ED 自身にとってその天職は「YouTube をうまくやる方法」だ。",
    s6_t="実践 — 二層に分ける",
    s6_p1="実行は二層。面倒なことは自動化に任せ、残った時間で遊ぶ側の仕事をする。",
    s6_p2="自動化側の例は、お金の管理、メール確認、簡単な文書作業——週末に少しやれば済み、講座はいらないと言う。遊び側は、動画をもっと面白くする方法、新しい編集方法、新しいモーショングラフィック、自分より上手い人の分析だ。",
    s7_t="どちらでもよい",
    s7_p1="締めは姿勢の転換ではなく対称性だ。AI が全員を置き換えるなら「よく遊んでいきました」で終わり、置き換えが遅れるなら好きな仕事で稼ぎながら AI を使う。",
    s7_th=["場合", "動画での ED の発言"],
    s7_rows=[("AI が本当に全員を置き換える", "「僕の立場では、よく遊んでいきました、で終わりです」(04:25)"),
             ("置き換えが長引く", "「AI を使いながら好きな仕事で稼げるので、それはそれでいい」(04:28)")],
    s7_note="<b>整理者の解説。</b>この構造はリスクを消すのではなく、両方の結果を自分に都合よくする。「その仕事」の収益性は動画では扱っていない。",
    s8_t="読解の注意 — 測定と発言の区別",
    s8_th=["項目", "動画で見たもの", "確認"],
    s8_rows=[
        ("自動字幕「엔트로피」", "00:55 前後、字幕が「エントロピーの共同創業者」と聞き取る", "02:18 の字幕と文脈は Anthropic。自動字幕の誤認。"),
        ("モデル名「フェイブル」", "「最上位モデル、フェイブルからオーパスへ」自動降格", "動画の発話どおりに表記。外部確認なし。"),
        ("馮驥の原文", "画面は韓国語訳。1〜2番は画面に出ない", "中国語原文は未確認。画面に見えた文言のみ転記。"),
        ("ショット自動分類", "9ショット · 3D 97% / AI 3%（信頼度 0.44）", "トーキングヘッドでは不正確。実際は話者1名＋挿入パネル4点。"),
        ("概要欄・チャプター", "概要欄は空、チャプターなし", "区間表は字幕タイムスタンプから整理者が再構成。"),
        ("Jack Clark 映像", "Sky News のウォーターマーク付き、00:45–00:53", "短い挿入。インタビュー全文は未確認。"),
    ],
    anatom_t="動画の解剖",
    anatom_p="動画ファイルと字幕ファイルから直接測った値。区間表は字幕タイムスタンプから作り直したもので、原動画にチャプターはない。",
    m_th=["測定項目", "値", "方法・備考"],
    m_rows=[
        ("長さ", "297.9 秒（4:58）", "コンテナのメタデータ"),
        ("解像度 · フレームレート", "1920×1080 · 30fps", "ビデオストリーム（固定レート）"),
        ("ショット", "9 · 平均 33.1 秒", "自動分解 · カット 3 / ジャンプカット 5 / 開始 1"),
        ("画面種別（自動推定）", "3D 97% · AI 3% · 信頼度 0.44", "ピクセル統計——トーキングヘッドでは不正確"),
        ("挿入グラフィック", "4（00:06 投稿 · 00:45 映像 · 01:13 チャンネルカード · 03:14 名言カード）", "フレーム確認"),
        ("音声", "あり · RMS −17.9 dBFS · 無音 4.6%", "音声分析"),
        ("音楽", "検出比率 5%（実質 BGM なし）", "音声分析"),
        ("効果音候補", "150 · 低信頼度", "音声の合間の過渡信号——未確定"),
        ("字幕", "307 行 · 韓国語自動字幕", "字幕ファイル"),
    ],
    script_t="全字幕",
    script_p="韓国語の自動字幕を段落ごとに整理した原文。誤認があるので本文と照らし合わせて読んでください。",
    script_sum="字幕を開く",
    refs_t="出典と権利",
    refs_p="原動画の権利は ED にあります。このページは動画の主張・数値・画面構成を引用して再構成した解説で、動画ファイルやスクリーンショット、人物の写真は掲載していません。図はすべて SVG で描き直し、肖像は入れていません。権利者の申し出があれば取り下げます。",
    refs_li=["原動画——ED「천재 개발자의 AI 시대 최종 결론」（2026-12-21、4:58）",
             "動画内の引用——馮驥の Weibo 投稿（12-12 16:47）、Jack Clark の Sky News インタビュー、Naval Ravikant の言葉",
             "字幕——韓国語自動字幕を段落ごとに整理"],
    footer_l="原動画", footer_c="動画分解 · 整理：dogebi", footer_n="数値は動画と字幕ファイルから測定。解釈と引用は本文に明示。",
    cand="引用の際は出典を残してください。",
    cap_post="00:06–00:16 の画面に出た Weibo 投稿を SVG で描き直したもの。見えている範囲のみ転記し、3番の黄色いハイライトは動画と同じ。文字は画面上の韓国語訳からの翻訳。",
    cap_quote="00:45–00:53 に挿入されたインタビュー映像の台詞を、肖像のない引用カードに描き直したもの。",
    cap_half="ED が自分の経験から語った時間の流れ（01:10–02:03）を図にしたもの。",
    cap_gate="02:18–02:38 の Anthropic の制限に関する ED の説明を図にしたもの。モデル名は発話どおり。",
    cap_stack="実践の構造（03:46–04:20）を二層に整理したもの。",
    post=dict(
        ui="微博正文", handle="Yocar-冯骥", meta="12-12 16:47 · 来自 微博视频号",
        blocks=[
            ("p", "AI に対する自分の感情はもうかなり落ち着いたと思っていたが、今日 GPT-6.3 Astra の実戦テストが溢れ出すのを見て、やはり気持ちが沈みました。"),
            ("p", "この感覚を一言で言うなら、頭に最初に浮かんだ言葉は——惨絶人寰。"),
            ("p", "すごいのは AI であって、願いをかけて Enter を押した私ではないからです。"),
            ("hl", "3. 誰であれ SOTA AI に頼って本来ない長期的な市場競争力を得ようというのは、確率の低い話で、基本的に幻想です。"),
            ("p", "4. AI が本当に少し時間を節約してくれるなら、その時間は休み、遊び、散歩し、恋をし、ぼんやりするのに使ってください。そのまま流してしまってもいい——それが「AI 活用」の正しい使い方です。"),
            ("p", "5. これから誰かがまた AI 不安を撒き散らしても、少なくとも腹を立てて講座を買わないでください。AI を使うコツはどれもすぐ古びます。AI をうまく使う最善の方法は、AI にどう使えばいいか直接尋ねることです。"),
            ("cut", "6. ポスト AI 時代には、よく寝て、よく食べて、よく……"),
        ]),
    quote=dict(tag="SKY NEWS", en="Yeah, next year it's going to feel like 10 times this year. So get some sleep over Christmas. I'm going to do the same.",
               tr="来年は今年の 10 倍のように感じられますよ。クリスマスはしっかり寝てください。私もそうします。",
               who="Jack Clark — Anthropic 共同創業者"),
    half=dict(
        nodes=[("1年前", ["チャンネルで「AI のうまい使い方」を", "教え、コンテンツにした"]),
               ("3か月", ["学んだこと・教えたことは", "使い物にならなくなった"]),
               ("いま", ["公式ドキュメントの助言は一行：", "「欲しい答えを明確かつ", "具体的に示せ」"])],
        foot="性能だけでなく利便性も良くなる——コツの期限はもっと短くなる"),
    gate=dict(
        rows=[("既存", "バイオ・セキュリティの質問", "最上位モデル「フェイブル」→「オーパス」へ自動降格"),
              ("追加", "AI 開発の質問", "同じ制限を AI 開発の領域にも適用")],
        foot="モデルの進歩は指数的——ただしフロンティアラボは公開しないかもしれない"),
    stack=dict(
        a_t="任せる層 — 自動化", a_note="週末に少し · 講座は不要",
        a_items=["お金の管理", "メール確認", "簡単な文書作業"],
        b_t="遊ぶ層 — 天職 · 表現", b_note="AI と一緒に手でやる",
        b_items=["動画を面白く", "新しい編集", "新しいモーショングラフィック", "上手い人の分析"]),
)

# --------------------------------------------------------------------------- #
#  SVG helpers
# --------------------------------------------------------------------------- #
def esc(s):
    return html.escape(str(s), quote=False)


def char_w(ch, size):
    o = ord(ch)
    if o >= 0x2E80:               # CJK / kana / hangul ideographs
        return size * 1.0
    if ch in " ":
        return size * 0.3
    if ch.isupper() or ch in "mwMW@%":
        return size * 0.68
    return size * 0.55


def wrap(text, maxw, size):
    """Greedy wrap by estimated advance width. CJK breaks anywhere, latin on spaces."""
    out, line, cur = [], "", 0.0
    tokens = re.findall(r"[A-Za-z0-9’'\"“”‘’().,:;!?\-—–/+×%&°]+|\s|.", text)
    for tk in tokens:
        w = sum(char_w(c, size) for c in tk)
        if cur + w > maxw and line.strip():
            out.append(line.rstrip())
            line, cur = "", 0.0
            if tk.isspace():
                continue
        line += tk
        cur += w
    if line.strip():
        out.append(line.rstrip())
    return out


def tlines(lines, x, y, size, lh, fill="var(--ink)", weight="400", anchor="start"):
    spans = "".join(
        f'<tspan x="{x}" dy="{0 if i == 0 else lh}">{esc(l)}</tspan>' for i, l in enumerate(lines))
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{spans}</text>'


def svg_open(w, h, aria):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{esc(aria)}" '
            f'xmlns="http://www.w3.org/2000/svg" '
            f'style="font-family:var(--sans);width:100%;height:auto">')


def chartwrap(inner, cap):
    return f'<div class="chartwrap">{inner}<p class="chartcap">{esc(cap)}</p></div>'


# ---- 1. the Weibo post card (redrawn) ------------------------------------- #
def svg_post(l, aria):
    d = T[l]["post"]
    W, x0, tw = 980, 44, 892
    y = 158
    parts = []
    parts.append(f'<rect x="0.5" y="0.5" width="{W-1}" height="__H__" rx="10" fill="var(--card)" stroke="var(--rule)"/>')
    parts.append(f'<line x1="0" y1="66" x2="{W}" y2="66" stroke="var(--rule)"/>')
    parts.append(f'<text x="26" y="43" font-size="24" fill="var(--ink-2)">‹</text>')
    parts.append(f'<text x="{W/2}" y="43" font-size="19" font-weight="650" fill="var(--ink)" text-anchor="middle">{esc(d["ui"])}</text>')
    parts.append(f'<text x="{W-28}" y="43" font-size="22" fill="var(--ink-2)" text-anchor="end">···</text>')
    parts.append(f'<circle cx="64" cy="108" r="21" fill="var(--paper-2)"/>')
    parts.append(f'<text x="64" y="115" font-size="18" font-weight="650" fill="var(--ink-2)" text-anchor="middle">冯</text>')
    parts.append(f'<text x="98" y="102" font-size="17" font-weight="650" fill="var(--ink)">{esc(d["handle"])}</text>')
    parts.append(f'<circle cx="228" cy="96" r="8" fill="var(--accent)"/>')
    parts.append(f'<path d="M224 96 l3 3 l6 -7" fill="none" stroke="var(--card)" stroke-width="2"/>')
    parts.append(f'<text x="98" y="124" font-size="12.5" fill="var(--ink-3)">{esc(d["meta"])}</text>')
    size, lh = 15.5, 27
    for kind, text in d["blocks"]:
        lines = wrap(text, tw, size)
        if kind == "hl":
            ty = y - size + 2
            parts.append(f'<rect x="{x0-8}" y="{ty}" width="{tw+16}" height="{len(lines)*lh+2}" fill="var(--accent)" opacity="0.2"/>')
        parts.append(tlines(lines, x0, y, size, lh, "var(--ink)" if kind == "hl" else "var(--ink-2)"))
        y += len(lines) * lh + 10
    y -= 10
    if d["blocks"][-1][0] == "cut":
        parts.append(f'<rect x="{x0-10}" y="{y-lh-8}" width="{tw+20}" height="34" fill="var(--card)" opacity="0.72"/>')
    H = y + 4
    out = svg_open(W, H, aria) + "".join(parts).replace("__H__", str(H - 1)) + "</svg>"
    return out, H


# ---- 2. interview quote card ---------------------------------------------- #
def svg_quote(l, aria):
    d = T[l]["quote"]
    W = 980
    x0, tw = 44, 892
    en_lines = wrap("“" + d["en"] + "”", tw, 20)
    tr_lines = wrap(d["tr"], tw, 15.5) if d.get("tr") else []
    y = 78
    parts = [f'<rect x="0.5" y="0.5" width="{W-1}" height="__H__" rx="10" fill="var(--card)" stroke="var(--rule)"/>']
    parts.append(f'<rect x="44" y="34" width="118" height="26" rx="3" fill="var(--ink)"/>')
    parts.append(f'<text x="103" y="52" font-size="12" font-weight="700" letter-spacing="1" fill="var(--paper)" text-anchor="middle">{esc(d["tag"])}</text>')
    parts.append(tlines(en_lines, x0, y, 20, 30, "var(--ink)", "500"))
    y += len(en_lines) * 30 + 8
    if tr_lines:
        parts.append(tlines(tr_lines, x0, y, 15.5, 25, "var(--ink-3)"))
        y += len(tr_lines) * 25 + 4
    parts.append(f'<text x="{W-44}" y="{y+14}" font-size="13" fill="var(--accent)" text-anchor="end">{esc(d["who"])}</text>')
    H = y + 40
    out = svg_open(W, H, aria) + "".join(parts).replace("__H__", str(H - 1)) + "</svg>"
    return out, H


# ---- 3. 3-month shelf-life timeline --------------------------------------- #
def svg_half(l, aria):
    d = T[l]["half"]
    W, H = 980, 300
    bw, gap = 290, 55
    parts = []
    x = 0
    for i, (title, lines) in enumerate(d["nodes"]):
        bx = i * (bw + gap)
        parts.append(f'<rect x="{bx+0.5}" y="34.5" width="{bw-1}" height="170" rx="8" fill="var(--paper-2)" stroke="var(--rule)"/>')
        parts.append(f'<text x="{bx+20}" y="70" font-size="13" font-weight="700" letter-spacing=".06em" fill="var(--accent)">{esc(title.upper())}</text>')
        tlines_ = wrap_lines(lines, bw - 40, 15)
        parts.append(tlines(tlines_, bx + 20, 104, 15, 24, "var(--ink)", "500"))
        if i < 2:
            ax = bx + bw + 10
            parts.append(f'<path d="M{ax} 120 h30" stroke="var(--rule)" stroke-width="2"/>')
            parts.append(f'<path d="M{ax+30} 114 l10 6 l-10 6 z" fill="var(--rule)"/>')
    parts.append(f'<text x="0" y="238" font-size="13.5" fill="var(--ink-3)">{esc(d["foot"])}</text>')
    parts.append(f'<line x1="0" y1="262" x2="{W}" y2="262" stroke="var(--rule)"/>')
    parts.append(f'<text x="0" y="284" font-size="12" fill="var(--ink-3)">00:55 → 02:03</text>')
    return svg_open(W, H, aria) + "".join(parts) + "</svg>", H


def wrap_lines(lines, maxw, size):
    out = []
    for ln in lines:
        out.extend(wrap(ln, maxw, size))
    return out[:6]


# ---- 4. the gate / restriction panel -------------------------------------- #
def svg_gate(l, aria):
    d = T[l]["gate"]
    W = 980
    x0, tw = 44, 892
    y = 78
    parts = [f'<rect x="0.5" y="0.5" width="{W-1}" height="__H__" rx="10" fill="var(--card)" stroke="var(--rule)"/>']
    parts.append(f'<text x="44" y="48" font-size="13" font-weight="700" letter-spacing=".06em" fill="var(--accent)">ANTHROPIC · 02:18</text>')
    for tag, q, detail in d["rows"]:
        parts.append(f'<rect x="44" y="{y-24}" width="76" height="26" rx="13" fill="none" stroke="var(--rule)"/>')
        parts.append(f'<text x="82" y="{y-6}" font-size="12.5" fill="var(--ink-2)" text-anchor="middle">{esc(tag)}</text>')
        parts.append(f'<text x="140" y="{y-5}" font-size="16" font-weight="650" fill="var(--ink)">{esc(q)}</text>')
        dl = wrap(detail, tw - 110, 14.5)
        parts.append(tlines(dl, 140, y + 24, 14.5, 23, "var(--ink-3)"))
        y += 30 + len(dl) * 23 + 22
        parts.append(f'<line x1="44" y1="{y-30}" x2="{W-44}" y2="{y-30}" stroke="var(--rule)"/>')
    parts.append(f'<text x="44" y="{y+4}" font-size="14.5" font-weight="600" fill="var(--accent-2)">{esc(d["foot"])}</text>')
    H = y + 36
    return svg_open(W, H, aria) + "".join(parts).replace("__H__", str(H - 1)) + "</svg>", H


# ---- 5. two-layer practice stack ------------------------------------------ #
def svg_stack(l, aria):
    d = T[l]["stack"]
    W = 980
    parts = []
    y = 26
    for key, accent in (("a", False), ("b", True)):
        title, note, items = d[f"{key}_t"], d[f"{key}_note"], d[f"{key}_items"]
        h = 118
        parts.append(f'<rect x="0.5" y="{y+0.5}" width="{W-1}" height="{h}" rx="10" '
                     f'fill="var(--paper-2)" stroke="var(--rule)"/>')
        parts.append(f'<rect x="0" y="{y}" width="5" height="{h}" rx="2" fill="{"var(--accent-2)" if accent else "var(--accent)"}"/>')
        parts.append(f'<text x="26" y="{y+38}" font-size="17" font-weight="650" fill="var(--ink)">{esc(title)}</text>')
        parts.append(f'<text x="{W-26}" y="{y+38}" font-size="12.5" fill="var(--ink-3)" text-anchor="end">{esc(note)}</text>')
        cx = 26
        for it in items:
            w = sum(char_w(c, 13.5) for c in it) + 26
            parts.append(f'<rect x="{cx}" y="{y+58}" width="{w}" height="34" rx="17" fill="var(--card)" stroke="var(--rule)"/>')
            parts.append(f'<text x="{cx+w/2}" y="{y+80}" font-size="13.5" fill="var(--ink-2)" text-anchor="middle">{esc(it)}</text>')
            cx += w + 10
        y += h + 26
    H = y - 10
    return svg_open(W, H, aria) + "".join(parts) + "</svg>", H


# --------------------------------------------------------------------------- #
#  page
# --------------------------------------------------------------------------- #
def td_tr(rows, cls=None):
    return "".join(
        "<tr>" + "".join(f"<td{' class=\"num\"' if i == 0 and cls == 'num' else ''}>{c}</td>"
                         for i, c in enumerate(r)) + "</tr>"
        for r in rows)


def page(l):
    d = T[l]
    pre = "" if l == "ko" else "../"
    toc = "".join(f'<a href="#{i}">{esc(t)}</a>' for i, t in d["toc"])

    kpis = "".join(
        f'<div class="kpi"><span class="v">{esc(v)}</span><span class="k">{esc(k)}</span></div>'
        for v, k in d["kpis"])

    svg1, _ = svg_post(l, d["cap_post"])
    svg2, _ = svg_quote(l, d["cap_quote"])
    svg3, _ = svg_half(l, d["cap_half"])
    svg4, _ = svg_gate(l, d["cap_gate"])
    svg5, _ = svg_stack(l, d["cap_stack"])

    alt = dict(ko="요약", en="summary", zh="摘要", ja="要約")[l]
    chsum = dict(ko="구간", en="chapters", zh="分段", ja="区間")[l]

    body = f"""
<header class="wrap">
  <div class="hero">
    <div>
      <p class="kicker">{esc(d['kicker'])}</p>
      <h1>{esc(d['h1a'])}<br>{esc(d['h1b'])}<br><em>{esc(d['h1em'])}</em></h1>
      <p class="lede">{esc(d['lede'])}</p>
    </div>
    <dl class="hero-meta">
      <dt>{esc(d['mt_src_l'])}</dt><dd>{d['mt_src']}</dd>
      <dt>{esc(d['mt_pub_l'])}</dt><dd>{esc(d['mt_pub'])}</dd>
      <dt>{esc(d['mt_who_l'])}</dt><dd>{d['mt_who']}</dd>
    </dl>
  </div>
</header>

<div class="wrap">
<div class="shell">

<aside class="toc">
  <div class="toc-title">{esc(d['toc_title'])}</div>
  {toc}
</aside>

<main>

<section id="s1">
  <h2><span class="num">01</span>{esc(d['s1_t'])}</h2>
  <p>{esc(d['s1_p1'])}</p>
  <div class="kpis">{kpis}</div>
  <p class="small">{esc(d['s1_note'])}</p>
  <p>{esc(d['s1_p2'])}</p>
  <h3>{esc(d['chap_h'])}</h3>
  <div id="chapterList" class="chapters"></div>
</section>

<section id="s2">
  <h2><span class="num">02</span>{esc(d['s2_t'])}</h2>
  <p>{esc(d['s2_p1'])}</p>
  <p>{esc(d['s2_p2'])}</p>
  {chartwrap(svg1, d['cap_post'])}
  <p class="big-quote">{esc(d['s2_q'])}<br><span class="small" style="font-family:var(--mono);font-size:12px">{esc(d['s2_qcite'])}</span></p>
  <p>{esc(d['s2_p3'])}</p>
  {chartwrap(svg2, d['cap_quote'])}
</section>

<section id="s3">
  <h2><span class="num">03</span>{esc(d['s3_t'])}</h2>
  <p>{esc(d['s3_p1'])}</p>
  <p>{esc(d['s3_p2'])}</p>
  {chartwrap(svg3, d['cap_half'])}
  <div class="note">{d['s3_note']}</div>
</section>

<section id="s4">
  <h2><span class="num">04</span>{esc(d['s4_t'])}</h2>
  <p>{esc(d['s4_p1'])}</p>
  <p>{esc(d['s4_p2'])}</p>
  {chartwrap(svg4, d['cap_gate'])}
  <p>{esc(d['s4_p3'])}</p>
</section>

<section id="s5">
  <h2><span class="num">05</span>{esc(d['s5_t'])}</h2>
  <p>{esc(d['s5_p1'])}</p>
  <p class="big-quote">{esc(d['s5_q'])}<br><span class="small" style="font-family:var(--mono);font-size:12px">{esc(d['s5_qcite'])}</span></p>
  <p>{esc(d['s5_p2'])}</p>
</section>

<section id="s6">
  <h2><span class="num">06</span>{esc(d['s6_t'])}</h2>
  <p>{esc(d['s6_p1'])}</p>
  {chartwrap(svg5, d['cap_stack'])}
  <p>{esc(d['s6_p2'])}</p>
</section>

<section id="s7">
  <h2><span class="num">07</span>{esc(d['s7_t'])}</h2>
  <p>{esc(d['s7_p1'])}</p>
  <div class="tablewrap"><table>
    <thead><tr><th>{esc(d['s7_th'][0])}</th><th>{esc(d['s7_th'][1])}</th></tr></thead>
    <tbody>{td_tr([(a, b) for a, b in d['s7_rows']])}</tbody>
  </table></div>
  <div class="note">{d['s7_note']}</div>
</section>

<section id="s8">
  <h2><span class="num">08</span>{esc(d['s8_t'])}</h2>
  <div class="tablewrap"><table>
    <thead><tr>{''.join(f'<th>{esc(h)}</th>' for h in d['s8_th'])}</tr></thead>
    <tbody>{td_tr(d['s8_rows'])}</tbody>
  </table></div>
</section>

<section id="anatom">
  <h2><span class="num">09</span>{esc(d['anatom_t'])}</h2>
  <p>{esc(d['anatom_p'])}</p>
  <div class="tablewrap"><table>
    <thead><tr>{''.join(f'<th>{esc(h)}</th>' for h in d['m_th'])}</tr></thead>
    <tbody>{''.join('<tr>' + f'<td>{esc(r[0])}</td><td class="num">{esc(r[1])}</td><td>{esc(r[2])}</td>' + '</tr>' for r in d['m_rows'])}</tbody>
  </table></div>
  <h3>{esc(d['chap_h'])}</h3>
  <div id="chapterList2" class="timeline"></div>
</section>

<section id="script">
  <h2><span class="num">10</span>{esc(d['script_t'])}</h2>
  <p>{esc(d['script_p'])}</p>
  <details class="script">
    <summary>{esc(d['script_sum'])}</summary>
    <div id="scriptBody"></div>
  </details>
</section>

<section id="refs">
  <h2><span class="num">11</span>{esc(d['refs_t'])}</h2>
  <p>{esc(d['refs_p'])}</p>
  <p><a href="https://youtu.be/{VID}" target="_blank" rel="noopener">https://youtu.be/{VID}</a></p>
  <ul>{''.join(f'<li>{esc(x)}</li>' for x in d['refs_li'])}</ul>
  <p class="small">{esc(d['cand'])}</p>
</section>

</main>
</div>
</div>

<footer>
  <div class="wrap">
    <div>{esc(d['footer_l'])}: <a href="https://youtu.be/{VID}" target="_blank" rel="noopener">ED (애드)</a><br>
      {esc(d['footer_c'])}</div>
    <div>{esc(d['footer_n'])}<br>{DATE}</div>
  </div>
</footer>
"""
    head = f"""<!doctype html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(d['title'])}</title>
<meta name="description" content="{esc(d['lede'][:150])}">
<meta name="theme-color" content="#ebf0ed" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#111b22" media="(prefers-color-scheme: dark)">
<script>(function(){{try{{var r=document.documentElement;var s=localStorage.getItem('theme');if(s==='light'||s==='dark'){{r.dataset.theme=s;return;}}var d=r.getAttribute('data-theme-default')==='dark';var o=!!(window.matchMedia&&window.matchMedia('(prefers-color-scheme: dark)').matches);r.dataset.theme=d?'dark':(o?'dark':'light');}}catch(e){{}}}})();</script>
<link rel="stylesheet" href="{pre}styles.css">
<link rel="alternate" hreflang="ko" href="https://{OWNER}.github.io/{SLUG}/">
<link rel="alternate" hreflang="en" href="https://{OWNER}.github.io/{SLUG}/en/">
<link rel="alternate" hreflang="zh" href="https://{OWNER}.github.io/{SLUG}/zh/">
<link rel="alternate" hreflang="ja" href="https://{OWNER}.github.io/{SLUG}/ja/">
<link rel="alternate" hreflang="x-default" href="https://{OWNER}.github.io/{SLUG}/">
</head>
<body>

<div class="topbar">
  <div class="wrap">
    <span>{esc(d['kicker'])}</span>
    <span class="right">
      <button class="themebtn" type="button" data-theme-toggle aria-label="Toggle dark mode"><span class="moon" aria-hidden="true"></span><span class="sun" aria-hidden="true"></span></button>
      <span class="langs"><a href="{pre}"{' class="on"' if l == 'ko' else ''}>KO</a><a href="{pre}en/"{' class="on"' if l == 'en' else ''}>EN</a><a href="{pre}zh/"{' class="on"' if l == 'zh' else ''}>中文</a><a href="{pre}ja/"{' class="on"' if l == 'ja' else ''}>日本語</a></span>
    </span>
  </div>
</div>
"""
    tail = f"""
<script>window.LANG='{l}';window.ASSET_BASE='{pre}';</script>
<script src="{pre}content.js"></script>
<script src="{pre}transcript.js"></script>
<script src="{pre}app.js"></script>
<script src="{pre}theme.js" defer></script>
</body>
</html>
"""
    return head + body + tail


# ---- chapter list (analyst reconstruction) -------------------------------- #
CH = [
    ("00:00", {"ko": "대수면 이론 소개", "en": "Introducing the sleep theory", "zh": "大睡眠理论登场", "ja": "大睡眠理論の紹介"},
     {"ko": "펑지의 글을 인용하며 시작", "en": "Opens by quoting Feng Ji's post", "zh": "从引用冯驥的文章开始", "ja": "馮驥の投稿の引用から始まる"}),
    ("00:06", {"ko": "펑지의 글 — 두 가지 주장", "en": "Feng Ji's post — two claims", "zh": "冯驥的文章 — 两个主张", "ja": "馮驥の投稿 — 二つの主張"},
     {"ko": "화면에 웨이보 글 번역판이 뜬다", "en": "A translated Weibo post appears on screen", "zh": "画面出现微博文章的译本", "ja": "画面に Weibo 投稿の訳版が出る"}),
    ("00:41", {"ko": "“내년은 올해의 10배”", "en": "“Next year is 10× this year”", "zh": "“明年是今年的十倍”", "ja": "「来年は今年の 10 倍」"},
     {"ko": "잭 클라크 클립이 이어 붙는다 (00:45–00:53)", "en": "Jack Clark's clip is cut in (00:45–00:53)", "zh": "接上 Jack Clark 的片段（00:45–00:53）", "ja": "Jack Clark の映像が続く（00:45–00:53）"}),
    ("00:55", {"ko": "ED의 반응 — 기대보다 무섭다", "en": "ED's reaction — fear, not excitement", "zh": "ED 的反应 — 不是期待而是害怕", "ja": "ED の反応 — 期待より怖い"},
     {"ko": "올해도 어지러웠는데 10배라니", "en": "This year was dizzying; ten times is a lot", "zh": "今年已经够晕，还要十倍", "ja": "今年も目が回ったのに 10 倍とは"}),
    ("01:10", {"ko": "AI 공부는 의미가 없다? — 3개월", "en": "Studying AI is pointless? — 3 months", "zh": "学 AI 没意义？——三个月", "ja": "AI の勉強は無意味？——3か月"},
     {"ko": "가르치던 사용법이 3개월이면 낡는다", "en": "What he taught went stale in three months", "zh": "教的用法三个月就过时", "ja": "教えていた使い方は3か月で古びる"}),
    ("02:03", {"ko": "두 번째 의견에는 공감하지 않는다", "en": "He disagrees with the second claim", "zh": "不同意第二条主张", "ja": "二つ目の主張には同意しない"},
     {"ko": "‘그냥 자라’는 결론부터 반박", "en": "He rejects the “just sleep” conclusion", "zh": "先反驳“睡吧”的结论", "ja": "「寝ろ」という結論から反論"}),
    ("02:18", {"ko": "앤스로픽 — AI 개발에 제한", "en": "Anthropic — limits on AI development", "zh": "Anthropic — 限制 AI 开发", "ja": "Anthropic — AI 開発に制限"},
     {"ko": "최상위 모델 페이블 → 오푸스 자동 다운그레이드", "en": "Top model Fable auto-downgrades to Opus", "zh": "最高模型 Fable 自动降级为 Opus", "ja": "最上位モデルをオーパスへ自動降格"}),
    ("02:38", {"ko": "속도는 보장, 공개는 보장 아님", "en": "Speed is promised, access is not", "zh": "速度有保证，开放没有", "ja": "速さは保証、公開は不確か"},
     {"ko": "프론티어 랩이 공개하지 않을 수 있다", "en": "Frontier labs may simply not release it", "zh": "前沿实验室可能不公开", "ja": "ラボは公開しないかもしれない"}),
    ("03:04", {"ko": "해법 — 내 업을 찾아 증폭", "en": "The fix — find the work, amplify it", "zh": "解法 — 找到自己的事并放大", "ja": "答え — 仕事を見つけ増幅"},
     {"ko": "‘내 업을 찾고 AI로 증폭’", "en": "“Find your work and amplify it with AI”", "zh": "“找到自己的事，用 AI 放大”", "ja": "「自分の仕事を AI で増幅」"}),
    ("03:12", {"ko": "나발 라비칸트 — 놀이와 일", "en": "Naval Ravikant — play and work", "zh": "Naval Ravikant — 玩与活", "ja": "Naval Ravikant — 遊びと仕事"},
     {"ko": "“나한테는 놀이지만 남한테는 일”", "en": "“Play for me, work for others”", "zh": "“对我是玩，对别人是活”", "ja": "「自分には遊び、他人には仕事」"}),
    ("03:46", {"ko": "귀찮은 일은 자동화, 남는 시간은 예술", "en": "Automate the chores, spend the rest on art", "zh": "杂事交给自动化，剩下时间做艺术", "ja": "面倒は自動化、残りは芸術"},
     {"ko": "돈 관리·이메일·문서 → 자동화 / 편집·모션 → 직접", "en": "money, email, docs → automation / editing, motion → by hand", "zh": "记账·邮件·文档→自动化 / 剪辑·动效→亲手", "ja": "お金·メール·文書→自動化 / 編集·モーション→手で"}),
    ("04:25", {"ko": "이래도 좋고 저래도 좋다", "en": "Fine either way", "zh": "这样也好那样也好", "ja": "どちらでもよい"},
     {"ko": "대체되면 잘 놀다 가고, 안 되면 좋아하는 일로 번다", "en": "Replaced: he played well. Not replaced: he earns from what he loves", "zh": "被取代就好好玩过，没被取代就靠喜欢的事赚钱", "ja": "置き換えならよく遊んだ、違えば好きな仕事で稼ぐ"}),
]

def chapters_html(l):
    return "".join(
        f'<div class="tl-row"><span class="tl-time">{t}</span>'
        f'<span class="tl-title">{esc(v[l])}</span>'
        f'<span class="tl-desc">{esc(desc[l])}</span></div>'
        for t, v, desc in CH)


def main():
    import json as _json  # noqa
    # content.js (chapters per language, consumed by app.js)
    rows = [{"ts": t, "l": v, "d": desc} for t, v, desc in CH]
    js = "window.VIDEO_ID = '%s';\nwindow.CONTENT = %s;\n" % (
        VID,
        _json.dumps({l: {"chapters": [[r["ts"], r["l"][l]] for r in rows],
                         "frames": [],
                         "models": {}} for l in LANGS}, ensure_ascii=False, indent=1))
    (ROOT / "content.js").write_text(js, encoding="utf-8")

    for l in LANGS:
        html_out = page(l)
        # the static timeline section (#chapterList2) is filled in directly
        html_out = html_out.replace('<div id="chapterList2" class="timeline"></div>',
                                    f'<div id="chapterList2" class="timeline">{chapters_html(l)}</div>')
        out = ROOT / ("index.html" if l == "ko" else f"{l}/index.html")
        out.write_text(html_out, encoding="utf-8")
        print("wrote", out, len(html_out))


if __name__ == "__main__":
    main()
