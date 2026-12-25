#!/usr/bin/env python3
"""ai-phone-assistant · 4-locale teardown page builder.

Run: python3 scripts/build.py
"""
import html
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OWNER = "dogebi"
SLUG = "ai-phone-assistant"
VIDEO_ID = "ySCjU3OssZE"
DATE = "2026.12.25"
CHANNEL = "단테"
VIDEO_TITLE = "내 전화를 대신 받는 AI 비서, 처음부터 만들기 | 번호 연결부터 한국어 전사까지"
PUBLISHED = "2026.12.24"
DURATION = "6:04"
LANGS = ["ko", "en", "zh", "ja"]
LANG_LABEL = {"ko": "KO", "en": "EN", "zh": "中文", "ja": "日本語"}


def e(s):
    return html.escape(str(s), quote=False)


T = {}

T["ko"] = {
    "topbar": f"영상 해부 노트 / {DATE}",
    "kicker": "영상 해부 · 음성 에이전트",
    "h1a": "내 전화를 대신 받는",
    "h1b": "AI 비서를 처음부터",
    "h1em": "번호 연결부터 한국어 전사까지",
    "lede": "전화가 오면 에이전트가 먼저 받아 대화하고, 필요하면 내 휴대폰으로 넘기고, 통화가 끝나면 내용을 글로 남긴다. 영상은 실제로 쓰는 시스템을 예시로 번호 연결(SIP)부터 Asterisk 교환기, 실시간 음성 모델, 한국어 전사 모델 비교, 고유명사 단어장, 파인튜닝 순서까지 짚는다.",
    "meta_pub": "공개",
    "meta_dur": "길이",
    "meta_sub": "주제",
    "meta_subv": "SIP 연결 · 음성 에이전트 · 한국어 STT",
    "toc_title": "목차",
    "toc": [
        ("s1", "한눈에"),
        ("s2", "무엇을 만드나"),
        ("s3", "번호와 교환기"),
        ("s4", "실시간 음성 모델"),
        ("s5", "에이전트의 동작과 제어 화면"),
        ("s6", "한국어 전사 모델 고르기"),
        ("s7", "전화 음질 테스트와 약점"),
        ("s8", "고유명사 단어장"),
        ("s9", "파인튜닝과 모델 교체"),
        ("s10", "교차검증과 한계"),
        ("s11", "영상 해부"),
        ("s12", "전체 스크립트"),
    ],
    "s1_t": "한눈에",
    "s1_p": "구성은 일곱 단계다. 번호 → 교환기 → 실시간 음성 → 전사 → 단어장 → 모델 교체. 영상의 논점은 두 가지로 좁혀진다. 전화를 받는 실시간 모델과 통화를 글로 남기는 전사 모델은 다른 일을 한다는 것, 그리고 업무에 맞추는 순서가 단어장 → 모델 교체 → 파인튜닝이라는 것.",
    "kpis": [
        ("6:04", "영상 길이 · 챕터 9개"),
        ("2.67%", "Cohere Transcribe 2 Nano 의 FLEURS 한국어 CER (Cohere 자체 측정)"),
        ("0.6–0.95초", "2코어 CPU 에서 Nano 가 녹음 1초를 처리한 시간 (합성 음성 6개)"),
        ("80", "단어장 최대 항목 수 · 사람은 100명"),
    ],
    "s1_small": "수치는 모두 영상 발화와 화면 그래픽에서 옮긴 값이다. 전사 비교 테스트는 실제 통화가 아니라 합성 음성 6개(한국어 5 · 영어 1)로 만든 작은 표본이다.",
    "s2_t": "무엇을 만드나",
    "s2_p1": "만드는 것은 전화를 대신 받아 주는 에이전트다. 전화가 오면 에이전트가 먼저 받아 대화하고, 필요하면 내 휴대폰으로 바로 넘겨주고, 통화가 끝나면 대화 내용을 글로 정리해 기록으로 남긴다.",
    "s2_p2": "영상은 저자가 실제로 쓰는 시스템을 예시로 삼는다. 화면에 나오는 통화 기록은 가상 데이터라고 설명란에 밝히고 있다.",
    "s2_cap": "그림 재구성 — 전화 한 통이 처리되는 흐름",
    "s3_t": "번호와 교환기",
    "s3_p1": "제일 먼저 필요한 것은 전화번호다. 업체 이름보다 중요한 조건이 하나 있다. SIP 계정이나 SIP 트렁크를 열어 주는 곳이어야 한다. 그래야 전화를 우리 서버로 받을 수 있다.",
    "s3_p2": "새 번호는 인터넷 전화 업체에서 개통한다. 저자는 미국 번호를 만들어 Twilio를 쓰고 있고, 한국 번호 연결은 아직 직접 해 보지 않았다고 말한다. 한국에서는 070 번호를 주는 업체 중에 개인이 SIP 연결이 되는지 먼저 물어보라고 권한다. 이미 쓰는 인터넷 전화가 있으면 그 업체에 같은 질문을 하면 된다.",
    "s3_p3": "쓰던 휴대폰 번호를 그대로 살리고 싶다면 착신전환을 쓴다. 내 번호로 온 전화를 새로 만든 번호로 넘기는 것이다. 안 받을 때만 넘기는 방식도 있으니 통신사에 확인하라고 덧붙인다.",
    "s3_p4": "번호가 준비되면 교환기다. 리눅스 서버 한 대에 Asterisk 교환기를 띄우고, AudioSocket으로 통화 음성을 Python 코드에 실시간으로 넘긴다.",
    "s3_cap": "그림 재구성 — 번호에서 Python 코드까지",
    "s3_alt_h": "번호를 붙이는 세 가지 경우",
    "s3_alt": [
        ("새 번호", "인터넷 전화 업체에서 개통. SIP 계정·트렁크가 되는지 확인. 저자는 미국 번호(Twilio) 사용."),
        ("기존 인터넷 전화", "쓰던 업체에 SIP 연결 가능 여부를 똑같이 질문."),
        ("쓰던 휴대폰 번호", "착신전환으로 새 번호에 연결. 안 받을 때만 넘기는 방식도 있음."),
    ],
    "s3_note": "참고 — 한국 번호 연결은 영상 제작 시점에 저자가 직접 해 보지 않았다고 명시했다.",
    "s4_t": "실시간 음성 모델",
    "s4_p1": "음성을 듣고 대답하는 두뇌는 두 갈래다. 받아쓰기와 언어 모델, 음성 합성을 이어 붙이는 조립식과, 듣고 생각하고 말하는 것을 한 번에 처리하는 일체형이다.",
    "s4_p2": "조립식은 칸마다 모델을 바꿀 수 있지만 응답이 조금 느려질 수 있다. 저자는 실시간 대화에 일체형인 Gemini Live를 붙였다.",
    "s4_cap": "그림 재구성 — 조립식과 일체형",
    "s5_t": "에이전트의 동작과 제어 화면",
    "s5_p1": "에이전트에게 줄 동작은 ARS 키패드 번호 누르기, 주인에게 연결, 통화 끊기다. 반대로 AI임을 밝히는 것과 긴급번호 차단은 코드로 고정해 둔다.",
    "s5_p2": "여기에 웹 화면을 얹으면 실용성이 크게 올라간다. 실시간 대화를 보면서 에이전트에게만 몰래 지시를 보낼 수 있고, 직접 받고 싶으면 넘겨받기를 누른다. 내 폰이 울리고 1번을 누르면 바로 연결된다.",
    "s5_p3": "급한 전화용 VIP와 약속한 암호도 있다. 암호는 모델에 주지 않고 코드가 직접 감지한다.",
    "s5_cap": "그림 재구성 — 에이전트가 할 수 있는 동작 세 가지",
    "s6_t": "한국어 전사 모델 고르기",
    "s6_p1": "먼저 구분해야 할 것이 있다. 통화하는 동안 실시간으로 듣는 것은 Gemini Live가 한다. 별도의 전사 모델은 음성사서함이나 통화 녹음을 나중에 글로 바꿀 때 쓰는 것이다.",
    "s6_p2": "저자는 리눅스 서버 CPU에서도 가볍게 돌아갈 한국어 전사 모델을 찾았다. 공개된 FLEURS 한국어 글자 오류율(CER)을 먼저 봤다. Cohere가 직접 측정해 공개한 수치이며 제일 큰 Cohere Transcribe 2가 2.28%로 가장 낮았다.",
    "s6_p3": "눈에 띈 것은 Nano다. 제일 큰 모델보다 크기가 4분의 1도 안 되는데(20억 대 4.5억 파라미터) Whisper large와 오류율이 2.7% 안팎으로 거의 같았다.",
    "s6_cap": "그림 재구성 — FLEURS 한국어 글자 오류율 (낮을수록 좋음, 출처: Cohere 모델 카드 · Cohere 자사 측정)",
    "s6_table_th": ["모델", "FLEURS CER", "파라미터"],
    "s6_table": [
        ("Cohere Transcribe 2", "2.28%", "20억"),
        ("Cohere Transcribe 2 Nano", "2.67%", "4.5억 (4분의 1도 안 됨)"),
        ("Whisper large-v3-turbo", "2.68%", "—"),
        ("Whisper large-v3", "2.69%", "—"),
    ],
    "s7_t": "전화 음질 테스트와 약점",
    "s7_p1": "공개 수치만 보고 고를 수는 없어서 직접 테스트를 돌렸다. 다만 실제 통화 녹음이 아니라 합성 음성 6개(한국어 5, 영어 1)를 8kHz 전화 음질로 낮추고 잡음을 섞은 작은 테스트다.",
    "s7_p2": "2코어 CPU 서버에서 돌려보니 차이가 확 났다. Whisper small은 녹음 1초당 1.3초에서 3초가 걸렸고, “국민은행”을 “국민은 행”처럼 띄어 쓰는 오타가 났다.",
    "s7_p3": "Whisper turbo는 3.5초에서 8초까지 걸렸다. 은행 문장은 완벽했지만 택배 메시지에서 첫 문장이 통째로 빠졌다.",
    "s7_p4": "반면 Cohere Nano는 녹음 1초당 0.6초에서 0.95초로, 녹음 시간보다 빨리 끝났다. 한국어 이름과 숫자도 전반적으로 가장 정확했고, Apache 2.0 라이선스라 쓰기도 편해 Nano를 골랐다.",
    "s7_cap": "그림 재구성 — 녹음 1초당 처리 시간 (짧을수록 빠름, 합성 음성 6개 · 실제 통화 아님 · 소표본)",
    "s7_weak_h": "약점",
    "s7_weak": [
        "한국어 문장에 영어 이름이 섞이면 엉뚱하게 나왔다.",
        "CJ 같은 영문 약어는 세 모델 다 약했다.",
        "무엇보다 Nano는 고유명사 단어 목록을 직접 넣어주는 기능을 지원하지 않는다.",
    ],
    "s8_t": "고유명사 단어장",
    "s8_p1": "Nano가 단어 목록을 못 받는데 고유명사는 어떻게 챙길까. 답은 단어장을 따로 두는 것이다. 고유명사나 업무 용어를 발음과 뜻 메모까지 같이 쌓아 둔다. 최대 80개, 사람은 100명까지 저장하고, 넘치면 덜 쓸모 있는 것부터 뺀다.",
    "s8_p2": "예를 들어 “지후”라는 이름을 자꾸 “지우”로 듣는다면 단어장에 적어두는 식이다.",
    "s8_p3": "업데이트 경로는 두 가지다. Telegram으로 직접 가르치거나 지울 수 있고(/learn · /forget), 통화가 끝나면 고친 전사를 근거로 5분마다 확인해서 Gemini Flash가 단어장을 다시 써 주기도 한다.",
    "s8_p4": "이 단어장은 두 군데에 쓰인다. 다음 통화 때 실시간 모델 프롬프트에 들어가고, 통화 뒤 전사를 고칠 때도 참고한다. 모델을 재학습하는 것이 아니라 참고 자료만 바꾸는 것이라 다음 통화부터 바로 반영된다. 물론 잘못 듣는 일을 줄여줄 뿐 완전히 없애지는 못한다.",
    "s8_p5": "안전장치도 있다. 전화 건 사람의 말로 규칙이 바뀌면 안 되니까 공개 코드에서는 이 기능이 기본 꺼짐이고, 말투나 행동 규칙은 주인이 승인해야 반영된다.",
    "s8_cap": "그림 재구성 — 단어장 업데이트 경로 두 가지",
    "s8_gl_h": "단어장 예시 (화면 그래픽)",
    "s8_gl_th": ["단어", "발음", "뜻 · 메모"],
    "s8_gl": [
        ("지후", "[지후]", "사람 이름 · “지우”로 잘못 들음"),
        ("가온물산", "[가온물산]", "거래처 이름 (가상)"),
        ("발주서", "[발주서]", "주문 내용을 적은 문서"),
    ],
    "s9_t": "파인튜닝과 모델 교체",
    "s9_p1": "파인튜닝은 언제 해야 할까. 저자는 아직 파인튜닝을 하지 않았다고 먼저 말하고, 세워둔 순서만 정리한다. 첫째가 방금 본 단어장이고, 둘째가 설정을 바꿔 더 좋은 모델로 갈아타는 것이고, 그래도 같은 유형을 계속 틀릴 때 셋째로 파인튜닝을 고려한다.",
    "s9_p2": "파인튜닝 재료는 통화 녹음과 사람이 고친 전사의 짝이다. 저자는 고친 전사를 원본과 따로 저장해 두어, 나중에 수백 건쯤 모이면 학습 데이터로 쓸 수 있다고 한다. LoRA 같은 방식으로 학습할 때만 GPU를 잠깐 빌려 돌리면 된다. 물론 녹음은 상대에게 미리 알려야 하고 개인정보는 가려서 써야 한다.",
    "s9_p3": "그전에 더 좋은 모델이 나오면 교체하는 게 훨씬 빠르다. 설정 파일에 실시간 대화 모델, 단어장 정리 모델, 전사 모델 이름이 각각 따로 들어 있어 같은 계열이면 이름만 바꾸면 끝난다. 다만 OpenAI Realtime처럼 다른 회사의 실시간 모델로 넘어가려면 연결 코드도 같이 바꿔야 한다.",
    "s9_p4": "어떤 모델을 바꾸든, 바꾸기 전에는 꼭 같은 녹음 묶음을 돌려 전후 결과를 비교하라고 강조한다.",
    "s9_cap": "그림 재구성 — 업무에 맞게 다듬는 세 단계 (파인튜닝은 아직 하지 않음)",
    "s10_t": "교차검증과 한계",
    "s10_p": "영상이 밝힌 출처와 층위, 그리고 페이지 작성 시 확인한 한계를 나눠 적는다.",
    "claims_th": ["항목", "출처 층위", "확인·한계"],
    "claims": [
        ("FLEURS 한국어 CER: Nano 2.67%, Whisper large 2.69%", "Cohere 모델 카드 · Cohere 자사 측정 (영상 인용)", "벤더 자체 측정. 제3자 재현 아님"),
        ("처리 시간 0.6–0.95초 vs 1.3–8초", "저자 2코어 CPU 테스트", "합성 음성 6개(한국어 5·영어 1), 8kHz+잡음, 실제 통화 아님"),
        ("Nano 파라미터 4.5억 vs 20억", "Cohere 모델 카드 (화면 그래픽)", "크기 비교. 화면 표기 그대로"),
        ("번호·SIP·착신전환 절차", "저자 경험 (미국 번호 사용)", "한국 번호 연결은 저자도 미검증"),
        ("단어장 80개·사람 100명·5분마다 갱신", "저자 구현 설정", "코드 공개 저장소 기준 값"),
        ("파인튜닝 순서와 방법", "저자의 계획", "아직 실행하지 않음 — 영상에서 명시"),
    ],
    "s10_note": "참고 — 화면의 통화 기록은 가상 데이터이고, 내레이션은 저자 목소리 합성(단테보이스), 아이콘·썸네일은 ComfyUI로 만들었다고 설명란에 밝힌다. 예시 저장소: github.com/dante01yoon/ai-phone-assistant.",
    "s11_t": "영상 해부",
    "s11_p": "{ANATOMY_P}",
    "anatomy_th": ["항목", "값"],
    "anatomy_rows": "{ANATOMY_ROWS}",
    "s11_tl_h": "구간별 타임라인",
    "timeline": [
        ("00:00", "무엇을 만들까 — 받기·대화·휴대폰 넘김·기록 요약"),
        ("00:26", "전화번호와 교환기 — SIP 계정·트렁크, Asterisk + AudioSocket"),
        ("01:17", "실시간 음성 모델 — 조립식 vs 일체형, Gemini Live"),
        ("01:37", "동작과 제어 화면 — 키패드·주인 연결·끊기, AI 고지·긴급번호 차단"),
        ("02:06", "한국어 전사 모델 고르기 — FLEURS CER, Nano vs Whisper"),
        ("02:43", "전화 음질 테스트 — 합성 음성 6개, 처리 시간과 약점"),
        ("03:43", "고유명사 단어장 — 80개·100명, Telegram /learn·/forget, 안전장치"),
        ("04:40", "파인튜닝과 모델 교체 — 단어장 → 교체 → 파인튜닝 순서"),
        ("05:43", "정리 — 전체 흐름 요약과 예시 코드"),
    ],
    "s11_note": "{ANATOMY_NOTE}",
    "s12_t": "전체 스크립트",
    "s12_p": "자동 자막을 문단 단위로 정리한 원문(한국어)이다. 오인식이 있으니 본문과 대조해 읽으세요.",
    "script_sum": "스크립트 펼치기",
    "footer_a": "원본 영상",
    "footer_b": "영상 해부 · 정리",
    "footer_c": "수치는 영상 발화·화면 그래픽 인용이며 측정·검증하지 않았습니다. 자동 AI 생성 판별은 참고용입니다.",
    "rights": "이 페이지는 원본 영상의 발화와 구성을 요약한 2차 노트입니다. 모든 그림은 SVG로 다시 그린 재구성이며, 영상 프레임·인물 사진은 사용하지 않았습니다. 원 저작자가 원하면 즉시 내리겠습니다.",
}

T["en"] = {
    "topbar": f"Video teardown note / {DATE}",
    "kicker": "Video teardown · voice agents",
    "h1a": "An AI assistant that answers",
    "h1b": "your phone — built from scratch,",
    "h1em": "from number to Korean transcription",
    "lede": "When a call comes in, the agent answers, talks, hands the call to your mobile if needed, and leaves a text record when it ends. Using a system he actually runs, the author covers the number (SIP), an Asterisk exchange, the realtime voice model, a Korean transcription comparison, a proper-noun glossary and the order of fine-tuning.",
    "meta_pub": "Published",
    "meta_dur": "Length",
    "meta_sub": "Topics",
    "meta_subv": "SIP numbers · voice agents · Korean STT",
    "toc_title": "Contents",
    "toc": [
        ("s1", "At a glance"),
        ("s2", "What we build"),
        ("s3", "Number and exchange"),
        ("s4", "Realtime voice model"),
        ("s5", "Agent actions and console"),
        ("s6", "Choosing a Korean STT model"),
        ("s7", "Phone-quality test and weak spots"),
        ("s8", "Proper-noun glossary"),
        ("s9", "Fine-tuning and model swaps"),
        ("s10", "Cross-checks and limits"),
        ("s11", "Anatomy"),
        ("s12", "Full script"),
    ],
    "s1_t": "At a glance",
    "s1_p": "Seven stages: number → exchange → realtime voice → transcription → glossary → model swap. The argument narrows to two points. The realtime model that answers the phone and the transcription model that turns a call into text do different jobs; and the order of adaption is glossary → model swap → fine-tuning.",
    "kpis": [
        ("6:04", "Video length · 9 chapters"),
        ("2.67%", "FLEURS Korean CER for Cohere Transcribe 2 Nano (Cohere's own measurement)"),
        ("0.6–0.95 s", "Time Nano needed per second of audio on a 2-core CPU (6 synthetic voices)"),
        ("80", "Maximum glossary entries · 100 people"),
    ],
    "s1_small": "All figures are taken from the narration and on-screen graphics. The transcription test is a small sample of six synthetic voices (five Korean, one English), not real phone calls.",
    "s2_t": "What we build",
    "s2_p1": "The thing being built is an agent that answers your phone. A call comes in, the agent answers and talks, hands the call to your mobile when needed, and when the call ends it turns the conversation into a written record.",
    "s2_p2": "The example is the system the author actually runs. The description notes that the call log shown on screen is fictional data.",
    "s2_cap": "Redrawn — how one phone call flows through the system",
    "s3_t": "Number and exchange",
    "s3_p1": "The first requirement is a phone number. One condition matters more than the provider's name: it has to open a SIP account or a SIP trunk, so the call can land on your server.",
    "s3_p2": "A new number is opened with an internet telephony provider. The author uses a US number on Twilio and says he has not tried connecting a Korean number yet. In Korea, ask 070 providers up front whether an individual can get SIP; for an existing internet phone, ask that provider the same question.",
    "s3_p3": "To keep your existing mobile number, use call forwarding: forward calls on your number to the new one. Some carriers also offer forwarding only when unanswered — check with the carrier.",
    "s3_p4": "Once the number is ready comes the exchange: run Asterisk on one Linux server and hand the call audio to Python code in realtime over AudioSocket.",
    "s3_cap": "Redrawn — from the number to Python code",
    "s3_alt_h": "Three ways to attach a number",
    "s3_alt": [
        ("New number", "Open it with an internet telephony provider; confirm SIP account/trunk. The author uses a US number (Twilio)."),
        ("Existing internet phone", "Ask the current provider the same SIP question."),
        ("Your mobile number", "Call forwarding to the new number; forwarding only when unanswered also exists."),
    ],
    "s3_note": "Note — the video states the author had not connected a Korean number himself at the time of recording.",
    "s4_t": "Realtime voice model",
    "s4_p1": "The brain that hears and answers comes in two shapes: an assembled stack (speech-to-text + language model + speech synthesis chained together) and an all-in-one model that listens, thinks and speaks in one pass.",
    "s4_p2": "The assembled stack lets you swap each part, but its reply can be a little slower. For realtime conversation the author attached the all-in-one Gemini Live.",
    "s4_cap": "Redrawn — assembled stack versus all-in-one",
    "s5_t": "Agent actions and console",
    "s5_p1": "The actions given to the agent are pressing ARS keypad digits, transferring to the owner, and hanging up. Conversely, disclosing that it is an AI and blocking emergency numbers are fixed in code.",
    "s5_p2": "Adding a web console raises usefulness a lot: you can watch the live conversation, send covert instructions to the agent only, and press take-over to answer yourself. Your phone rings and pressing 1 connects you at once.",
    "s5_p3": "There are VIP rules for urgent calls and an agreed passphrase. The passphrase is not given to the model — code detects it directly.",
    "s5_cap": "Redrawn — the three things the agent can do",
    "s6_t": "Choosing a Korean STT model",
    "s6_p1": "One distinction comes first. What listens in realtime during the call is Gemini Live. A separate transcription model is used later, to turn voicemail or call recordings into text.",
    "s6_p2": "The author looked for a Korean transcription model light enough to run on a Linux server CPU. He started from the published FLEURS Korean character error rate (CER), measured and published by Cohere: the largest model, Cohere Transcribe 2, was lowest at 2.28%.",
    "s6_p3": "What stood out was Nano. It is under a quarter of the largest model's size (450M vs 2B parameters) yet its error rate sits around 2.7%, almost the same as Whisper large.",
    "s6_cap": "Redrawn — FLEURS Korean character error rate (lower is better; source: Cohere model card · Cohere's own measurement)",
    "s6_table_th": ["Model", "FLEURS CER", "Parameters"],
    "s6_table": [
        ("Cohere Transcribe 2", "2.28%", "2B"),
        ("Cohere Transcribe 2 Nano", "2.67%", "450M (under a quarter)"),
        ("Whisper large-v3-turbo", "2.68%", "—"),
        ("Whisper large-v3", "2.69%", "—"),
    ],
    "s7_t": "Phone-quality test and weak spots",
    "s7_p1": "Published numbers alone were not enough, so he ran a test himself — a small one: six synthetic voices (five Korean, one English) downsampled to 8 kHz phone quality with noise mixed in, not real call recordings.",
    "s7_p2": "On a 2-core CPU server the gap was obvious. Whisper small took 1.3 to 3 seconds per second of audio and produced a spacing typo, writing 국민은행 as “국민은 행”.",
    "s7_p3": "Whisper turbo took 3.5 to 8 seconds. The bank sentence came out perfectly, but in a parcel message the whole first sentence was dropped.",
    "s7_p4": "Cohere Nano took 0.6 to 0.95 seconds per audio second — faster than realtime. Korean names and numbers were overall the most accurate, and the Apache 2.0 licence made it easy to use, so Nano was chosen.",
    "s7_cap": "Redrawn — processing time per second of audio (shorter is faster; six synthetic voices · not real calls · small sample)",
    "s7_weak_h": "Weak spots",
    "s7_weak": [
        "Korean sentences mixed with English names came out wrong.",
        "English abbreviations like CJ were weak in all three models.",
        "Above all, Nano does not support passing a custom proper-noun list.",
    ],
    "s8_t": "Proper-noun glossary",
    "s8_p1": "Nano cannot take a word list, so how are proper nouns handled? With a separate glossary: proper nouns and business terms are stored with their pronunciation and a meaning memo. Up to 80 entries and 100 people; when full, the least useful go first.",
    "s8_p2": "If the name “지후” keeps being heard as “지우”, that pair goes into the glossary.",
    "s8_p3": "Two update paths exist: teach or delete directly over Telegram (/learn · /forget), and after each call check the corrected transcript every five minutes so Gemini Flash can rewrite the glossary.",
    "s8_p4": "The glossary is used in two places: the realtime model prompt on the next call, and the correction of transcripts after a call. It is not retraining — only the reference material changes, so it applies from the next call. It reduces mishearings; it does not remove them.",
    "s8_p5": "Safety matters too: a caller's speech must not change the rules, so in the public code this feature is off by default and tone or behaviour rules need the owner's approval.",
    "s8_cap": "Redrawn — the two glossary update paths",
    "s8_gl_h": "Glossary example (on-screen graphic)",
    "s8_gl_th": ["Term", "Pronunciation", "Meaning · memo"],
    "s8_gl": [
        ("지후", "[지후]", "Person's name · often misheard as “지우”"),
        ("가온물산", "[가온물산]", "Client name (fictional)"),
        ("발주서", "[발주서]", "Document listing an order"),
    ],
    "s9_t": "Fine-tuning and model swaps",
    "s9_p1": "When should you fine-tune? The author first says plainly that he has not fine-tuned yet, and lays out only the order he set: first the glossary, second swapping to a better model through settings, and third — only if the same kind of error keeps repeating — fine-tuning.",
    "s9_p2": "Fine-tuning material is pairs of call recordings and human-corrected transcripts. He stores corrected transcripts separately from the originals, so once a few hundred accumulate they can become training data. LoRA-style training only needs a rented GPU for the training run. Callers must be told the call is recorded, and personal data must be redacted.",
    "s9_p3": "But if a better model arrives first, swapping is far faster. The config file holds separate model names for realtime conversation, glossary editing and transcription; within the same family you change the name and you are done. Moving to another vendor's realtime model, like OpenAI Realtime, also means changing the connection code.",
    "s9_p4": "Whatever you swap, he stresses comparing before and after on the same bundle of recordings.",
    "s9_cap": "Redrawn — three steps of adapting to your work (fine-tuning not done yet)",
    "s10_t": "Cross-checks and limits",
    "s10_p": "Source layers named by the video, separated from limits noted while writing this page.",
    "claims_th": ["Item", "Source layer", "Check / limit"],
    "claims": [
        ("FLEURS Korean CER: Nano 2.67%, Whisper large 2.69%", "Cohere model card · Cohere's own measurement (quoted)", "Vendor self-measurement; not reproduced by a third party"),
        ("Processing time 0.6–0.95 s vs 1.3–8 s", "author's 2-core CPU test", "Six synthetic voices (5 ko, 1 en), 8 kHz + noise, not real calls"),
        ("Nano 450M vs 2B parameters", "Cohere model card (on-screen graphic)", "Size comparison as shown on screen"),
        ("Number, SIP, call-forwarding steps", "author's experience (US number)", "Korean number connection untested by the author too"),
        ("Glossary 80 entries · 100 people · 5-minute rewrite", "author's implementation settings", "Values of the public example repository"),
        ("Fine-tuning order and method", "author's plan", "Not executed yet — stated in the video"),
    ],
    "s10_note": "Note — the on-screen call log is fictional data, the narration is the author's synthesised voice, and icons/thumbnails were made with ComfyUI (per the description). Example repo: github.com/dante01yoon/ai-phone-assistant.",
    "s11_t": "Anatomy",
    "s11_p": "{ANATOMY_P}",
    "anatomy_th": ["Item", "Value"],
    "anatomy_rows": "{ANATOMY_ROWS}",
    "s11_tl_h": "Timeline",
    "timeline": [
        ("00:00", "What we build — answer, talk, hand over, write a record"),
        ("00:26", "Number and exchange — SIP account/trunk, Asterisk + AudioSocket"),
        ("01:17", "Realtime voice model — assembled vs all-in-one, Gemini Live"),
        ("01:37", "Actions and console — keypad, transfer, hang up; AI notice, emergency block"),
        ("02:06", "Choosing Korean STT — FLEURS CER, Nano vs Whisper"),
        ("02:43", "Phone-quality test — six synthetic voices, timings, weak spots"),
        ("03:43", "Proper-noun glossary — 80 entries, 100 people, Telegram, safety"),
        ("04:40", "Fine-tuning and swaps — glossary → swap → fine-tune"),
        ("05:43", "Closing summary and the example code"),
    ],
    "s11_note": "{ANATOMY_NOTE}",
    "s12_t": "Full script",
    "s12_p": "The auto-caption, paragraph-split, in the original Korean. Mishearings exist; read it against the body.",
    "script_sum": "Show the script",
    "footer_a": "Source video",
    "footer_b": "Teardown · notes",
    "footer_c": "Figures are quoted from the narration and on-screen graphics and were not measured or verified. Any AI-generation verdict is a hint only.",
    "rights": "This is a second-hand note summarising the source video's narration and layout. Every visual is an SVG redraw — no video frames and no photographs of people. The rights holder can ask for removal and it comes down immediately.",
}

T["zh"] = {
    "topbar": f"视频拆解笔记 / {DATE}",
    "kicker": "视频拆解 · 语音智能体",
    "h1a": "替我接电话的",
    "h1b": "AI 助手，从零搭建：",
    "h1em": "从号码接入到韩语转写",
    "lede": "电话打进来，智能体先接起并对话，需要时转接到本人的手机，通话结束后把内容整理成文字记录。视频以作者实际在用的系统为例子，从号码接入（SIP）、Asterisk 交换机的接入、实时语音模型，到韩语转写模型对比、专有名词词表，再到微调的顺序。",
    "meta_pub": "发布",
    "meta_dur": "时长",
    "meta_sub": "主题",
    "meta_subv": "SIP 接入 · 语音智能体 · 韩语 STT",
    "toc_title": "目录",
    "toc": [
        ("s1", "一眼看"),
        ("s2", "要做的是什么"),
        ("s3", "号码与交换机"),
        ("s4", "实时语音模型"),
        ("s5", "智能体的动作与控制台"),
        ("s6", "挑选韩语转写模型"),
        ("s7", "电话音质测试与弱点"),
        ("s8", "专有名词词表"),
        ("s9", "微调与模型替换"),
        ("s10", "交叉验证与局限"),
        ("s11", "视频解剖"),
        ("s12", "全部文字稿"),
    ],
    "s1_t": "一眼看",
    "s1_p": "一共七步：号码 → 交换机 → 实时语音 → 转写 → 词表 → 模型替换。视频的论点收束到两处：接电话的实时模型，和把通话变成文字的转写模型，是两件不同的事；而适配业务的顺序是词表 → 模型替换 → 微调。",
    "kpis": [
        ("6:04", "视频时长 · 9 个章节"),
        ("2.67%", "Cohere Transcribe 2 Nano 的 FLEURS 韩语字符错误率（Cohere 自行测量）"),
        ("0.6–0.95 秒", "2 核 CPU 上 Nano 处理每 1 秒录音所需时间（合成语音 6 条）"),
        ("80", "词表上限条数 · 人名上限 100 个"),
    ],
    "s1_small": "所有数字都取自口播与画面图形。转写测试的样本很小，是 6 条合成语音（韩语 5、英语 1），并非真实通话。",
    "s2_t": "要做的是什么",
    "s2_p1": "要做的是一个替你接电话的智能体。电话打进来，智能体先接起并对话，需要时直接转接到我的手机，通话结束后把内容整理成文字记录留存。",
    "s2_p2": "例子里是作者实际在用的系统。简介里说明画面中的通话记录是虚拟数据。",
    "s2_cap": "图的重绘 — 一通电话在系统里的流向",
    "s3_t": "号码与交换机",
    "s3_p1": "最先需要的是电话号码。有一条比服务商名字更重要的条件：必须能开通 SIP 账号或 SIP 中继，这样电话才能落到我们自己的服务器上。",
    "s3_p2": "新号码在互联网电话服务商开通。作者用美国号码（Twilio），并且说韩国号码他还没有亲自接通过。在韩国，要先向提供 070 号码的服务商问清楚个人能否开 SIP；已经有互联网电话的，也向同一家服务商问同样的问题。",
    "s3_p3": "想保留正在用的手机号码，就用呼叫转移：把打到自己号码的来电转到新号码上。也有仅无人接听时才转移的方式，需要向运营商确认。",
    "s3_p4": "号码准备好之后是交换机：在一台 Linux 服务器上运行 Asterisk，用 AudioSocket 把通话音频实时交给 Python 代码。",
    "s3_cap": "图的重绘 — 从号码到 Python 代码",
    "s3_alt_h": "接号码的三种情况",
    "s3_alt": [
        ("新号码", "在互联网电话服务商开通，确认能给 SIP 账号/中继。作者用美国号码（Twilio）。"),
        ("已有互联网电话", "向原服务商问同样的 SIP 接入问题。"),
        ("正在用的手机号", "用呼叫转移到新号码；也有仅未接时才转移的方式。"),
    ],
    "s3_note": "注 — 视频明确说明，作者在录制时还没有亲自接通韩国号码。",
    "s4_t": "实时语音模型",
    "s4_p1": "负责听和答的“大脑”有两条路：把语音识别、语言模型、语音合成串起来的拼装式，以及一次完成听、想、说的一体式。",
    "s4_p2": "拼装式每个环节都能换模型，但回复可能略慢。作者在实时对话里接的是一体式的 Gemini Live。",
    "s4_cap": "图的重绘 — 拼装式与一体式",
    "s5_t": "智能体的动作与控制台",
    "s5_p1": "交给智能体的动作是：按 ARS 键盘数字、转接给主人、挂断。反过来，声明自己是 AI、拦截紧急号码，这些是写死在代码里的。",
    "s5_p2": "再加一个网页界面，实用性会大幅提升：能一边看实时对话，一边只给智能体偷偷下指令；想自己接，就按“接管”。我的手机响，按 1 立刻接通。",
    "s5_p3": "还有用于紧急来电的 VIP 和约定的暗号。暗号不交给模型，由代码直接识别。",
    "s5_cap": "图的重绘 — 智能体能做的三个动作",
    "s6_t": "挑选韩语转写模型",
    "s6_p1": "先要分清两件事。通话中实时听的是 Gemini Live。单独的转写模型，是事后把语音留言或通话录音转成文字时才用的。",
    "s6_p2": "作者要找的是能在 Linux 服务器 CPU 上轻量运行的韩语转写模型。先看公开的 FLEURS 韩语字符错误率（CER）。这是 Cohere 自行测量并公开的数字，其中最大的 Cohere Transcribe 2 最低，为 2.28%。",
    "s6_p3": "亮点是 Nano。它不到最大模型体积的四分之一（4.5 亿对 20 亿参数），错误率却与 Whisper large 都在 2.7% 左右，几乎相同。",
    "s6_cap": "图的重绘 — FLEURS 韩语字符错误率（越低越好，来源：Cohere 模型卡 · Cohere 自行测量）",
    "s6_table_th": ["模型", "FLEURS CER", "参数量"],
    "s6_table": [
        ("Cohere Transcribe 2", "2.28%", "20 亿"),
        ("Cohere Transcribe 2 Nano", "2.67%", "4.5 亿（不到四分之一）"),
        ("Whisper large-v3-turbo", "2.68%", "—"),
        ("Whisper large-v3", "2.69%", "—"),
    ],
    "s7_t": "电话音质测试与弱点",
    "s7_p1": "只看公开数字还不够，于是作者自己跑了一次测试。不过不是真实通话录音，而是 6 条合成语音（韩语 5、英语 1）降到 8kHz 电话音质并混入噪声的小测试。",
    "s7_p2": "在 2 核 CPU 服务器上差距很明显。Whisper small 每 1 秒录音要 1.3 到 3 秒，还把“국민은행”写成了带空格的“국민은 행”。",
    "s7_p3": "Whisper turbo 要 3.5 到 8 秒。银行那句完全正确，但在快递短信里整句第一句被漏掉了。",
    "s7_p4": "Cohere Nano 则是每 1 秒录音 0.6 到 0.95 秒，比录音本身还快。韩语人名和数字整体最准，加上 Apache 2.0 许可使用方便，于是选了 Nano。",
    "s7_cap": "图的重绘 — 每 1 秒录音的处理时间（越短越快，合成语音 6 条 · 非真实通话 · 小样本）",
    "s7_weak_h": "弱点",
    "s7_weak": [
        "韩语句子里混入英文名字时会错得离谱。",
        "CJ 这类英文缩写三个模型都弱。",
        "更重要的是，Nano 不支持直接传入专有名词表。",
    ],
    "s8_t": "专有名词词表",
    "s8_p1": "Nano 不能接收词表，那专有名词怎么办？答案是把词表单独放一份。把专有名词和业务术语连同发音、含义备注一起积累起来。上限 80 条、人名 100 个，超出就先删较没用的。",
    "s8_p2": "比如名字“지후”老是被听成“지우”，就把它记进词表。",
    "s8_p3": "更新有两条路径：在 Telegram 里直接教或删（/learn · /forget）；通话结束后依据修正过的转录每 5 分钟检查一次，由 Gemini Flash 重写词表。",
    "s8_p4": "词表用在两处：下一次通话的实时模型提示里，以及通话后修正转录时作参考。这不是重新训练模型，只是换了参考资料，所以从下一次通话就生效。当然它能减少听错，但无法完全消除。",
    "s8_p5": "安全也重要：不能因为来电者说了什么就改变规则，所以公开代码里这个功能默认关闭，语气与行为规则必须由主人批准才生效。",
    "s8_cap": "图的重绘 — 词表的两条更新路径",
    "s8_gl_h": "词表示例（画面图形）",
    "s8_gl_th": ["词", "发音", "含义 · 备注"],
    "s8_gl": [
        ("지후", "[지후]", "人名 · 常被听成“지우”"),
        ("가온물산", "[가온물산]", "客户名称（虚拟）"),
        ("발주서", "[발주서]", "记录订单内容的文件"),
    ],
    "s9_t": "微调与模型替换",
    "s9_p1": "什么时候该微调？作者先说明他还没有做微调，只讲自己定下的顺序：第一是刚讲的词表，第二是改设置换更好的模型，如果同类型错误反复出现，才在第三步考虑微调。",
    "s9_p2": "微调的材料是通话录音与人工修正过的转录所成的配对。作者把修正后的转录跟原始录音分开保存，将来攒到几百条就能当训练数据。用 LoRA 之类的方法，训练时临时租 GPU 跑一下就行。当然录音要提前告知对方，个人信息也要脱敏。",
    "s9_p3": "在那之前先出了更好的模型，直接替换要快得多。配置文件里实时对话模型、词表整理模型、转写模型的名字各自分开，只要同系列改个名字就行。不过换成别家公司的实时模型（例如 OpenAI Realtime），连接代码也得一起改。",
    "s9_p4": "无论换哪个模型，更换之前一定用同一批录音跑一遍，比较前后结果。",
    "s9_cap": "图的重绘 — 贴合业务的三个步骤（微调尚未执行）",
    "s10_t": "交叉验证与局限",
    "s10_p": "把视频点明的来源层次，与写这页时记下的局限分开列。",
    "claims_th": ["项目", "来源层次", "核对 / 局限"],
    "claims": [
        ("FLEURS 韩语 CER：Nano 2.67%、Whisper large 2.69%", "Cohere 模型卡 · Cohere 自行测量（视频引用）", "厂商自测，非第三方复现"),
        ("处理时间 0.6–0.95 秒 vs 1.3–8 秒", "作者在 2 核 CPU 上的测试", "合成语音 6 条（韩 5 · 英 1），8kHz+噪声，非真实通话"),
        ("Nano 4.5 亿 vs 20 亿参数", "Cohere 模型卡（画面图形）", "体积对比，按画面标注"),
        ("号码、SIP、呼叫转移的步骤", "作者经验（使用美国号码）", "韩国号码接入作者也未验证"),
        ("词表 80 条 · 人名 100 个 · 每 5 分钟更新", "作者的实现设置", "依公开示例仓库的取值"),
        ("微调的顺序与方法", "作者的计划", "尚未执行——视频中已说明"),
    ],
    "s10_note": "注 — 画面里的通话记录是虚拟数据；旁白是作者声音合成；图标与缩略图用 ComfyUI 制作（见简介）。示例仓库：github.com/dante01yoon/ai-phone-assistant。",
    "s11_t": "视频解剖",
    "s11_p": "{ANATOMY_P}",
    "anatomy_th": ["项目", "值"],
    "anatomy_rows": "{ANATOMY_ROWS}",
    "s11_tl_h": "分段年表",
    "timeline": [
        ("00:00", "做什么——接听、对话、转接手机、整理记录"),
        ("00:26", "号码与交换机——SIP 账号/中继，Asterisk + AudioSocket"),
        ("01:17", "实时语音模型——拼装式对一体式，Gemini Live"),
        ("01:37", "动作与控制台——键盘、转接主人、挂断，AI 告知与拦截紧急号码"),
        ("02:06", "挑选韩语转写——FLEURS CER，Nano 与 Whisper"),
        ("02:43", "电话音质测试——合成语音 6 条，耗时与弱点"),
        ("03:43", "专有名词词表——80 条、100 人、Telegram、安全措施"),
        ("04:40", "微调与替换——词表 → 替换 → 微调"),
        ("05:43", "总结——整体流程与示例代码"),
    ],
    "s11_note": "{ANATOMY_NOTE}",
    "s12_t": "全部文字稿",
    "s12_p": "按段落整理的自动字幕原文（韩语）。存在误听，请与正文对照阅读。",
    "script_sum": "展开文字稿",
    "footer_a": "原视频",
    "footer_b": "视频拆解 · 整理",
    "footer_c": "数字引自口播与画面图形，未作测量与验证。自动 AI 生成判定仅供参考。",
    "rights": "本页是对原视频口播与结构的二次笔记。所有图均为 SVG 重绘，未使用视频帧与人物照片。原作者如要求，会立即下架。",
}

T["ja"] = {
    "topbar": f"動画解体ノート / {DATE}",
    "kicker": "動画解体 · 音声エージェント",
    "h1a": "電話を代わりに取る",
    "h1b": "AI アシスタントをゼロから —",
    "h1em": "番号接続から韓国語文字起こしまで",
    "lede": "電話が来るとエージェントが先に出て会話し、必要なら本人の携帯へ転送し、通話が終われば内容を文章で残す。動画は実際に使っているシステムを例に、番号接続（SIP）から Asterisk 交換機、リアルタイム音声モデル、韓国語文字起こしモデルの比較、固有名詞の用語帳、ファインチューニングの順序までを辿る。",
    "meta_pub": "公開",
    "meta_dur": "長さ",
    "meta_sub": "テーマ",
    "meta_subv": "SIP 接続 · 音声エージェント · 韓国語 STT",
    "toc_title": "目次",
    "toc": [
        ("s1", "ひと目で"),
        ("s2", "何を作るか"),
        ("s3", "番号と交換機"),
        ("s4", "リアルタイム音声モデル"),
        ("s5", "エージェントの動作と操作画面"),
        ("s6", "韓国語文字起こしモデルの選択"),
        ("s7", "電話音質テストと弱点"),
        ("s8", "固有名詞の用語帳"),
        ("s9", "ファインチューニングとモデル差し替え"),
        ("s10", "照合と限界"),
        ("s11", "動画の解剖"),
        ("s12", "全文スクリプト"),
    ],
    "s1_t": "ひと目で",
    "s1_p": "構成は七段階。番号 → 交換機 → リアルタイム音声 → 文字起こし → 用語帳 → モデル差し替え。論点は二つに絞られる。電話に出るリアルタイムモデルと、通話を文章にする文字起こしモデルは別の仕事だということ。そして業務に合わせる順序は、用語帳 → モデル差し替え → ファインチューニングだということ。",
    "kpis": [
        ("6:04", "動画の長さ · チャプター 9 個"),
        ("2.67%", "Cohere Transcribe 2 Nano の FLEURS 韓国語 CER（Cohere 自社計測）"),
        ("0.6–0.95 秒", "2 コア CPU で Nano が録音 1 秒を処理した時間（合成音声 6 本）"),
        ("80", "用語帳の上限 · 人名は 100 人"),
    ],
    "s1_small": "数値はすべて発話と画面グラフィックからの引用。文字起こしの比較テストは実際の通話ではなく、合成音声 6 本（韓国語 5・英語 1）による小さな標本だ。",
    "s2_t": "何を作るか",
    "s2_p1": "作るのは電話を代わりに取るエージェントだ。電話が来るとエージェントが先に出て会話し、必要なら本人の携帯へすぐ転送し、通話が終われば内容を文章に整えて記録として残す。",
    "s2_p2": "例は筆者が実際に使っているシステム。画面に出る通話記録は仮想データだと説明欄に書かれている。",
    "s2_cap": "図の再構成 — 一通の電話が処理される流れ",
    "s3_t": "番号と交換機",
    "s3_p1": "最初に必要なのは電話番号だ。業者の名前より大事な条件が一つある。SIP アカウントか SIP トランクを出してくれるところであること。そうでないと電話を自分のサーバーで受けられない。",
    "s3_p2": "新規番号はインターネット電話の事業者で開通する。筆者はアメリカ番号を作って Twilio を使っており、韓国の番号接続はまだ自分では試していないと言う。韓国では 070 番号を出す事業者のうち、個人でも SIP 接続できるかを先に聞くよう勧める。すでに使っているインターネット電話があれば、その事業者に同じ質問をすればよい。",
    "s3_p3": "使い慣れた携帯番号をそのまま活かすなら、着信転送を使う。自分の番号にかかってきた電話を新しく作った番号へ転送する。応答がないときだけ転送する方式もあるので、通信会社に確認するよう付け加える。",
    "s3_p4": "番号が用意できたら交換機だ。Linux サーバー 1 台で Asterisk を動かし、AudioSocket で通話音声を Python のコードへリアルタイムに渡す。",
    "s3_cap": "図の再構成 — 番号から Python コードまで",
    "s3_alt_h": "番号をつなぐ三つのケース",
    "s3_alt": [
        ("新規番号", "インターネット電話事業者で開通。SIP アカウント・トランクの可否を確認。筆者はアメリカ番号（Twilio）。"),
        ("既存のインターネット電話", "使っている事業者に同じ SIP の質問をする。"),
        ("使っている携帯番号", "着信転送で新しい番号へ。応答がないときだけ転送する方式もある。"),
    ],
    "s3_note": "注 — 韓国の番号接続は、動画の時点で筆者自身まだ試していないと明言されている。",
    "s4_t": "リアルタイム音声モデル",
    "s4_p1": "音声を聞いて答える頭脳は二通りだ。文字起こし・言語モデル・音声合成をつなぐ組み立て式と、聞いて・考えて・話すことを一度に処理する一体型。",
    "s4_p2": "組み立て式は枠ごとにモデルを替えられるが、応答が少し遅くなることがある。筆者はリアルタイムの会話に一体型の Gemini Live をつないだ。",
    "s4_cap": "図の再構成 — 組み立て式と一体型",
    "s5_t": "エージェントの動作と操作画面",
    "s5_p1": "エージェントに与える動作は、ARS のキーパッド番号を押す・本人に転送する・通話を切る、の三つ。逆に AI であることを名乗ることと緊急番号をブロックすることはコードで固定しておく。",
    "s5_p2": "ここにウェブ画面を乗せると実用性が大きく上がる。リアルタイムの会話を見ながらエージェントにだけこっそり指示を送れ、自分で出たいときは引き継ぎを押す。自分の携帯が鳴り、1 を押せばすぐつながる。",
    "s5_p3": "急な電話用の VIP と、取り決めた合言葉もある。合言葉はモデルには渡さず、コードが直接検知する。",
    "s5_cap": "図の再構成 — エージェントができる三つの動作",
    "s6_t": "韓国語文字起こしモデルの選択",
    "s6_p1": "まず分けるべきものがある。通話中にリアルタイムで聞くのは Gemini Live だ。別の文字起こしモデルは、留守番電話や通話録音をあとで文章にするときに使う。",
    "s6_p2": "筆者は Linux サーバーの CPU でも軽く動く韓国語文字起こしモデルを探した。まず公開されている FLEURS 韓国語の文字誤り率（CER）を見た。Cohere が自社で測って公開した数値で、いちばん大きい Cohere Transcribe 2 が 2.28% と最も低かった。",
    "s6_p3": "目を引いたのは Nano だ。最大モデルの 4 分の 1 もない大きさ（20 億に対し 4.5 億パラメータ）なのに、誤り率は Whisper large と 2.7% 前後でほぼ同じだった。",
    "s6_cap": "図の再構成 — FLEURS 韓国語文字誤り率（低いほど良い。出所：Cohere モデルカード · Cohere 自社計測）",
    "s6_table_th": ["モデル", "FLEURS CER", "パラメータ"],
    "s6_table": [
        ("Cohere Transcribe 2", "2.28%", "20 億"),
        ("Cohere Transcribe 2 Nano", "2.67%", "4.5 億（4 分の 1 未満）"),
        ("Whisper large-v3-turbo", "2.68%", "—"),
        ("Whisper large-v3", "2.69%", "—"),
    ],
    "s7_t": "電話音質テストと弱点",
    "s7_p1": "公開数値だけでは選べないので、自分でテストを回した。ただし実際の通話録音ではなく、合成音声 6 本（韓国語 5、英語 1）を 8kHz の電話音質に落とし、雑音を混ぜた小さなテストだ。",
    "s7_p2": "2 コア CPU のサーバーで回すと差は明らかだった。Whisper small は録音 1 秒あたり 1.3 秒から 3 秒かかり、「국민은행」を「국민은 행」のように分かち書きする誤りを出した。",
    "s7_p3": "Whisper turbo は 3.5 秒から 8 秒かかった。銀行の文は完璧だったが、宅配メッセージでは最初の一文が丸ごと抜けた。",
    "s7_p4": "一方 Cohere Nano は録音 1 秒あたり 0.6 秒から 0.95 秒で、録音時間より早く終わった。韓国の人名と数字も総じて最も正確で、Apache 2.0 ライセンスで使いやすいこともあり Nano を選んだ。",
    "s7_cap": "図の再構成 — 録音 1 秒あたりの処理時間（短いほど速い。合成音声 6 本 · 実際の通話ではない · 小標本）",
    "s7_weak_h": "弱点",
    "s7_weak": [
        "韓国語の文に英語の名前が混ざると的外れな結果になった。",
        "CJ のような英語略語は三つのモデルすべてで弱かった。",
        "なにより Nano は固有名詞リストを直接渡す機能に対応していない。",
    ],
    "s8_t": "固有名詞の用語帳",
    "s8_p1": "Nano は語彙リストを受け取れないが、固有名詞はどうするか。答えは用語帳を別に置くこと。固有名詞や業務用語を、読みと意味のメモまで一緒に貯めていく。上限 80 件、人名は 100 人、超えたら役に立たないものから外す。",
    "s8_p2": "たとえば「지후」という名前がいつも「지우」と聞き取られるなら、用語帳に書き留める。",
    "s8_p3": "更新経路は二つ。Telegram で直接教えたり消したりでき（/learn · /forget）、通話が終わると直した文字起こしをもとに 5 分ごとに確認し、Gemini Flash が用語帳を書き直すこともある。",
    "s8_p4": "この用語帳は二か所で使われる。次の通話のリアルタイムモデルのプロンプトに入り、通話後の文字起こしを直すときにも参照される。モデルを再学習するのではなく参照資料だけを変えるので、次の通話からすぐ反映される。もちろん聞き間違いを減らすだけで、完全にはなくせない。",
    "s8_p5": "安全装置もある。電話をかけてきた人の言葉でルールが変わっては困るので、公開コードではこの機能は既定でオフ、話し方や振る舞いのルールは本人の承認があって初めて反映される。",
    "s8_cap": "図の再構成 — 用語帳の二つの更新経路",
    "s8_gl_h": "用語帳の例（画面グラフィック）",
    "s8_gl_th": ["語", "読み", "意味 · メモ"],
    "s8_gl": [
        ("지후", "[지후]", "人名 · 「지우」と聞き違える"),
        ("가온물산", "[가온물산]", "取引先名（架空）"),
        ("발주서", "[발주서]", "注文内容を書いた文書"),
    ],
    "s9_t": "ファインチューニングとモデル差し替え",
    "s9_p1": "ファインチューニングはいつやるのか。筆者はまず、まだ自分ではやっていないと断り、決めておいた順序だけを整理する。一つ目が先ほどの用語帳、二つ目が設定を変えてより良いモデルへ乗り換えること、それでも同じ種類を間違え続けるときだけ三つ目としてファインチューニングを考える。",
    "s9_p2": "教材は通話録音と、人が直した文字起こしの組だ。筆者は直した文字起こしを元の録音と別に保存しておき、将来数百件たまれば学習データに使えると言う。LoRA のような方式で、学習のあいだだけ GPU を借りて回せばよい。むろん録音は相手に事前に伝え、個人情報は伏せる必要がある。",
    "s9_p3": "その前に良いモデルが出てきたら差し替えるほうがずっと速い。設定ファイルにリアルタイム会話モデル・用語帳整理モデル・文字起こしモデルの名前が別々に入っていて、同じ系列なら名前を変えるだけで済む。ただし OpenAI Realtime のように他社のリアルタイムモデルへ移るなら接続コードも変える必要がある。",
    "s9_p4": "どのモデルを替えるにしても、替える前と同じ録音の束で前後を比べるべきだと強調する。",
    "s9_cap": "図の再構成 — 業務に合わせる三つの段階（ファインチューニングは未実施）",
    "s10_t": "照合と限界",
    "s10_p": "動画が示した出所の層と、このページを書くときに確認した限界を分けて記す。",
    "claims_th": ["項目", "出所の層", "確認・限界"],
    "claims": [
        ("FLEURS 韓国語 CER：Nano 2.67%、Whisper large 2.69%", "Cohere モデルカード · Cohere 自社計測（動画引用）", "ベンダー自社計測。第三者による再現ではない"),
        ("処理時間 0.6–0.95 秒 vs 1.3–8 秒", "筆者の 2 コア CPU テスト", "合成音声 6 本（韓 5・英 1）、8kHz＋雑音、実際の通話ではない"),
        ("Nano 4.5 億 vs 20 億パラメータ", "Cohere モデルカード（画面グラフィック）", "大きさの比較。画面表記のまま"),
        ("番号・SIP・着信転送の手順", "筆者の経験（アメリカ番号を使用）", "韓国の番号接続は筆者も未検証"),
        ("用語帳 80 件・人名 100 人・5 分ごとに更新", "筆者の実装設定", "公開サンプルリポジトリの値"),
        ("ファインチューニングの順序と方法", "筆者の計画", "未実施 — 動画内で明言"),
    ],
    "s10_note": "注 — 画面の通話記録は仮想データ、ナレーションは筆者の声の合成、アイコンとサムネイルは ComfyUI で作成したと説明欄にある。サンプルリポジトリ：github.com/dante01yoon/ai-phone-assistant。",
    "s11_t": "動画の解剖",
    "s11_p": "{ANATOMY_P}",
    "anatomy_th": ["項目", "値"],
    "anatomy_rows": "{ANATOMY_ROWS}",
    "s11_tl_h": "区間タイムライン",
    "timeline": [
        ("00:00", "何を作るか — 受話・会話・携帯への転送・記録の要約"),
        ("00:26", "番号と交換機 — SIP アカウント・トランク、Asterisk + AudioSocket"),
        ("01:17", "リアルタイム音声モデル — 組み立て式と一体型、Gemini Live"),
        ("01:37", "動作と操作画面 — キーパッド・本人転送・切断、AI 名乗りと緊急番号ブロック"),
        ("02:06", "韓国語文字起こしの選択 — FLEURS CER、Nano と Whisper"),
        ("02:43", "電話音質テスト — 合成音声 6 本、処理時間と弱点"),
        ("03:43", "固有名詞の用語帳 — 80 件・100 人、Telegram、安全装置"),
        ("04:40", "ファインチューニングと差し替え — 用語帳 → 差し替え → 学習"),
        ("05:43", "まとめ — 全体の流れとサンプルコード"),
    ],
    "s11_note": "{ANATOMY_NOTE}",
    "s12_t": "全文スクリプト",
    "s12_p": "自動字幕を段落ごとに整理した原文（韓国語）。誤認識があるので本文と照らして読んでください。",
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


def _box(x, y, w, h, label, sub=None, fill="var(--paper-2)", stroke="var(--rule)", ink="var(--ink)"):
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{stroke}"/>']
    if sub:
        out.append(f'<text x="{x + w/2:.0f}" y="{y + h/2 - 4:.0f}" font-size="13.5" font-weight="600" '
                   f'text-anchor="middle" fill="{ink}">{e(label)}</text>')
        out.append(f'<text x="{x + w/2:.0f}" y="{y + h/2 + 15:.0f}" font-size="11.5" '
                   f'text-anchor="middle" fill="var(--ink-3)">{e(sub)}</text>')
    else:
        out.append(f'<text x="{x + w/2:.0f}" y="{y + h/2 + 5:.0f}" font-size="13" '
                   f'text-anchor="middle" fill="{ink}">{e(label)}</text>')
    return "".join(out)


def _arrow(x1, y1, x2, y2, color="var(--rule)", dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{color}" stroke-width="1.6" fill="none"{d} marker-end="url(#ah)"/>'


def _defs():
    return ('<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" '
            'orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="var(--ink-3)"/></marker></defs>')


def svg_pipeline(lang):
    L = {
        "ko": ("전화 한 통의 처리 흐름", ["전화 수신", "에이전트가 대화", "필요하면 내 휴대폰으로", "통화 끝 → 글로 기록"], "AI 고지와 긴급번호 차단은 코드로 고정"),
        "en": ("How one call is handled", ["call arrives", "agent talks", "hand to my mobile if needed", "after the call → text record"], "AI notice and emergency-number block are fixed in code"),
        "zh": ("一通电话的处理流程", ["来电接入", "智能体对话", "需要时转我手机", "通话结束 → 文字记录"], "声明 AI 与拦截紧急号码写死在代码里"),
        "ja": ("一通の電話が処理される流れ", ["着信", "エージェントが会話", "必要なら携帯へ", "通話後 → 文章で記録"], "AI 名乗りと緊急番号ブロックはコードで固定"),
    }[lang]
    title, steps, foot = L
    W, H = 760, 230
    p = [f'<text x="24" y="30" font-size="15" fill="var(--ink-3)">{e(title)}</text>']
    bw, gap = 164, 22
    for i, s in enumerate(steps):
        x = 24 + i * (bw + gap)
        fill = "var(--accent)" if i == 1 else "var(--paper-2)"
        ink = "var(--paper)" if i == 1 else "var(--ink)"
        p.append(_box(x, 70, bw, 62, s, fill=fill, ink=ink))
        if i < 3:
            p.append(_arrow(x + bw + 2, 101, x + bw + gap - 2, 101))
    p.append(f'<text x="24" y="{H-22}" font-size="12.5" fill="var(--accent-2)">{e(foot)}</text>')
    return _svg(W, H, title, _defs() + "".join(p))


def svg_sip(lang):
    L = {
        "ko": ("번호에서 Python 코드까지", "SIP 계정 또는 SIP 트렁크를 주는 번호여야 서버로 받을 수 있다"),
        "en": ("From the number to Python code", "the provider must give a SIP account or SIP trunk so calls reach your server"),
        "zh": ("从号码到 Python 代码", "服务商必须能给 SIP 账号或 SIP 中继，电话才能落到服务器"),
        "ja": ("番号から Python コードまで", "SIP アカウントか SIP トランクを出せる番号でないとサーバーで受けられない"),
    }[lang]
    title, foot = L
    labels = ["전화번호", "SIP 연결", "Asterisk", "AudioSocket", "Python 코드"]
    if lang == "en":
        labels = ["phone number", "SIP trunk", "Asterisk", "AudioSocket", "Python code"]
    elif lang == "zh":
        labels = ["电话号码", "SIP 接入", "Asterisk", "AudioSocket", "Python 代码"]
    elif lang == "ja":
        labels = ["電話番号", "SIP 接続", "Asterisk", "AudioSocket", "Python コード"]
    W, H = 760, 190
    p = [f'<text x="24" y="30" font-size="15" fill="var(--ink-3)">{e(title)}</text>']
    bw, gap = 122, 26
    for i, s in enumerate(labels):
        x = 24 + i * (bw + gap)
        fill = "var(--accent)" if i == 2 else "var(--paper-2)"
        ink = "var(--paper)" if i == 2 else "var(--ink)"
        p.append(_box(x, 64, bw, 50, s, fill=fill, ink=ink))
        if i < 4:
            p.append(_arrow(x + bw + 2, 89, x + bw + gap - 2, 89))
    p.append(f'<text x="24" y="{H-24}" font-size="12.5" fill="var(--accent-2)">{e(foot)}</text>')
    return _svg(W, H, title, _defs() + "".join(p))


def svg_split(lang):
    L = {
        "ko": ("조립식과 일체형", "듣고 생각하고 말하는 걸 한 번에", "받아쓰기 → 언어 모델 → 음성 합성", "칸마다 모델을 바꿀 수 있지만 조금 느리다"),
        "en": ("Assembled stack vs all-in-one", "listens, thinks and speaks in one pass", "speech-to-text → language model → synthesis", "each part is swappable, but a little slower"),
        "zh": ("拼装式与一体式", "听、想、说一次完成", "语音识别 → 语言模型 → 语音合成", "每个环节都能换模型，但稍慢"),
        "ja": ("組み立て式と一体型", "聞いて考えて話すのを一度に", "文字起こし → 言語モデル → 音声合成", "枠ごとに替えられるが少し遅い"),
    }[lang]
    title, one, stacked, note = L
    W, H = 760, 250
    p = [f'<text x="24" y="30" font-size="15" fill="var(--ink-3)">{e(title)}</text>']
    p.append(f'<rect x="24" y="56" width="344" height="120" rx="10" fill="var(--paper-2)" stroke="var(--rule)"/>')
    p.append(f'<text x="44" y="84" font-size="13" font-weight="600" fill="var(--ink)">{e(stacked)}</text>')
    p.append(_box(44, 104, 92, 44, "STT"))
    p.append(_box(150, 104, 92, 44, "LLM"))
    p.append(_box(256, 104, 92, 44, "TTS"))
    p.append(f'<text x="44" y="168" font-size="11.5" fill="var(--ink-3)">{e(note)}</text>')
    p.append(f'<rect x="392" y="56" width="344" height="120" rx="10" fill="var(--accent)" opacity="0.94"/>')
    p.append(f'<text x="412" y="84" font-size="13" font-weight="600" fill="var(--paper)">Gemini Live</text>')
    p.append(f'<text x="412" y="112" font-size="12.5" fill="var(--paper)">{e(one)}</text>')
    p.append(f'<circle cx="560" cy="146" r="14" fill="var(--paper)" opacity="0.25"/>')
    p.append(f'<path d="M552 146 q4 -9 8 0 q4 9 8 0" stroke="var(--paper)" stroke-width="2" fill="none"/>')
    return _svg(W, H, title, _defs() + "".join(p))


def svg_actions(lang):
    L = {
        "ko": ("에이전트가 할 수 있는 동작", ["ARS 키패드 번호 누르기", "주인에게 연결", "통화 끊기"], "코드로 고정: AI임을 밝히기 · 긴급번호 차단"),
        "en": ("What the agent can do", ["press ARS keypad digits", "transfer to the owner", "hang up"], "fixed in code: disclose AI · block emergency numbers"),
        "zh": ("智能体能做的动作", ["按 ARS 键盘数字", "转接给主人", "挂断"], "写死在代码里：声明 AI · 拦截紧急号码"),
        "ja": ("エージェントができる動作", ["ARS キーパッドの数字を押す", "本人へ転送", "通話を切る"], "コードで固定：AI 名乗り · 緊急番号ブロック"),
    }[lang]
    title, steps, foot = L
    W, H = 760, 210
    p = [f'<text x="24" y="30" font-size="15" fill="var(--ink-3)">{e(title)}</text>']
    for i, s in enumerate(steps):
        x = 24 + i * 244
        p.append(f'<rect x="{x}" y="56" width="224" height="84" rx="8" fill="var(--paper-2)" stroke="var(--rule)"/>')
        p.append(f'<circle cx="{x+28}" cy="86" r="14" fill="var(--accent)"/>')
        p.append(f'<text x="{x+28}" y="91" font-size="12" text-anchor="middle" fill="var(--paper)">{i+1}</text>')
        p.append(f'<text x="{x+52}" y="92" font-size="13" fill="var(--ink)">{e(s)}</text>')
    p.append(f'<text x="24" y="{H-22}" font-size="12.5" fill="var(--accent-2)">{e(foot)}</text>')
    return _svg(W, H, title, _defs() + "".join(p))


def svg_cer(lang):
    L = {
        "ko": ("FLEURS 한국어 글자 오류율 (CER, 낮을수록 좋음)", "출처: Cohere 모델 카드 · Cohere 자사 측정", "모델 크기(파라미터)", "20억", "4.5억", "4분의 1도 안 됨"),
        "en": ("FLEURS Korean character error rate (CER, lower is better)", "source: Cohere model card · Cohere's own measurement", "Model size (parameters)", "2B", "450M", "under a quarter"),
        "zh": ("FLEURS 韩语字符错误率（CER，越低越好）", "来源：Cohere 模型卡 · Cohere 自行测量", "模型大小（参数）", "20 亿", "4.5 亿", "不到四分之一"),
        "ja": ("FLEURS 韓国語文字誤り率（CER、低いほど良い）", "出所：Cohere モデルカード · Cohere 自社計測", "モデルサイズ（パラメータ）", "20 億", "4.5 億", "4 分の 1 未満"),
    }[lang]
    title, src, size_h, big, small, quarter = L
    rows = [("Cohere Transcribe 2", 2.28, True), ("Cohere Transcribe 2 Nano", 2.67, False),
            ("Whisper large-v3-turbo", 2.68, False), ("Whisper large-v3", 2.69, False)]
    W, H = 880, 330
    p = [f'<text x="24" y="30" font-size="15" fill="var(--ink-3)">{e(title)}</text>',
         f'<text x="24" y="52" font-size="11.5" fill="var(--accent-2)">{e(src)}</text>']
    x0, maxv, bw = 258, 3.0, 330
    for i in range(4):
        x = x0 + bw * i / 3
        p.append(f'<line x1="{x:.0f}" y1="70" x2="{x:.0f}" y2="238" stroke="var(--rule)"/>')
        p.append(f'<text x="{x:.0f}" y="256" font-size="11" text-anchor="middle" fill="var(--ink-3)">{i}%</text>')
    for i, (name, v, top) in enumerate(rows):
        y = 84 + i * 42
        p.append(f'<text x="{x0-14}" y="{y+20}" font-size="12.5" text-anchor="end" fill="var(--ink)">{e(name)}</text>')
        w = bw * v / maxv
        fill = "var(--accent-2)" if name.endswith("Nano") else ("var(--accent)" if top else "var(--track)")
        p.append(f'<rect x="{x0}" y="{y}" width="{w:.1f}" height="26" rx="4" fill="{fill}"/>')
        p.append(f'<text x="{x0 + w + 8:.1f}" y="{y+19}" font-size="12.5" font-weight="600" fill="var(--ink)">{v:.2f}%</text>')
    # model size column
    p.append(f'<text x="700" y="72" font-size="11.5" fill="var(--ink-3)">{e(size_h)}</text>')
    p.append(f'<rect x="700" y="84" width="72" height="12" rx="3" fill="var(--accent)"/>')
    p.append(f'<text x="700" y="116" font-size="12" fill="var(--ink)">{e(big)}</text>')
    p.append(f'<rect x="700" y="140" width="18" height="12" rx="3" fill="var(--accent-2)"/>')
    p.append(f'<text x="700" y="172" font-size="12" fill="var(--ink)">{e(small)}</text>')
    p.append(f'<text x="700" y="190" font-size="11" fill="var(--ink-3)">{e(quarter)}</text>')
    return _svg(W, H, title, _defs() + "".join(p))


def svg_time(lang):
    L = {
        "ko": ("녹음 1초당 처리 시간 (짧을수록 빠름)", "합성 음성 6개 · 실제 통화 아님 · 소표본", "Whisper small", "Whisper turbo", "Cohere Transcribe 2 Nano", "녹음보다 빠름", "오타: “국민은행” → “국민은 행”", "은행 문장 완벽 · 택배 첫 문장 통째 누락", "한국어 이름·숫자 가장 정확"),
        "en": ("Processing time per second of audio (shorter is faster)", "six synthetic voices · not real calls · small sample", "Whisper small", "Whisper turbo", "Cohere Transcribe 2 Nano", "faster than realtime", "typo: “국민은행” → “국민은 행”", "bank sentence perfect · parcel first sentence dropped", "best on Korean names and numbers"),
        "zh": ("每 1 秒录音的处理时间（越短越快）", "合成语音 6 条 · 非真实通话 · 小样本", "Whisper small", "Whisper turbo", "Cohere Transcribe 2 Nano", "比录音还快", "错字：“국민은행” → “국민은 행”", "银行句完美 · 快递首句整句漏掉", "韩语人名、数字最准"),
        "ja": ("録音 1 秒あたりの処理時間（短いほど速い）", "合成音声 6 本 · 実際の通話ではない · 小標本", "Whisper small", "Whisper turbo", "Cohere Transcribe 2 Nano", "録音より速い", "誤り：「국민은행」→「국민은 행」", "銀行の文は完璧 · 宅配の最初の一文が抜落", "韓国の人名・数字が最も正確"),
    }[lang]
    title, note, s1n, s2n, s3n, fast, c1, c2, c3 = L
    W, H = 940, 330
    p = [f'<text x="24" y="30" font-size="15" fill="var(--ink-3)">{e(title)}</text>',
         f'<text x="24" y="52" font-size="11.5" fill="var(--accent-2)">{e(note)}</text>']
    x0, xw = 230, 280  # 0..8 s
    for i in range(5):
        x = x0 + xw * i / 4
        p.append(f'<line x1="{x:.0f}" y1="70" x2="{x:.0f}" y2="240" stroke="var(--rule)"/>')
        p.append(f'<text x="{x:.0f}" y="258" font-size="11" text-anchor="middle" fill="var(--ink-3)">{i*2}s</text>')
    rows = [(s1n, 1.3, 3.0, "var(--track)", c1), (s2n, 3.5, 8.0, "var(--track)", c2), (s3n, 0.6, 0.95, "var(--accent)", c3)]
    for i, (name, lo, hi, fill, cap) in enumerate(rows):
        y = 84 + i * 48
        p.append(f'<text x="{x0-14}" y="{y+19}" font-size="12.5" text-anchor="end" fill="var(--ink)">{e(name)}</text>')
        x_lo = x0 + xw * lo / 8
        x_hi = max(x0 + xw * hi / 8, x_lo + 6)
        p.append(f'<rect x="{x_lo:.1f}" y="{y}" width="{x_hi - x_lo:.1f}" height="26" rx="4" fill="{fill}"/>')
        label = f"{lo:g}–{hi:g}s" if i < 2 else f"{lo:g}–{hi:g}s"
        p.append(f'<text x="{x_hi + 8:.1f}" y="{y+19}" font-size="12.5" font-weight="600" fill="var(--ink)">{e(label)}</text>')
        p.append(f'<text x="620" y="{y+19}" font-size="10.5" fill="var(--ink-3)">{e(cap)}</text>')
    # 1x line
    x1 = x0 + xw * 1 / 8
    p.append(f'<line x1="{x1:.0f}" y1="64" x2="{x1:.0f}" y2="246" stroke="var(--accent)" stroke-width="1.4"/>')
    p.append(f'<text x="{x1+6:.0f}" y="70" font-size="11" fill="var(--accent)">{e(fast)}</text>')
    return _svg(W, H, title, _defs() + "".join(p))


def svg_glossary(lang):
    L = {
        "ko": ("단어장 업데이트 경로 두 가지", ["① 통화", "녹음 · 음성사서함"], ["② 전사", "Nano"], ["③ 고친 전사", "잘못 들은 단어 수정"], ["④ 단어장", "단어 · 발음 · 뜻"], "Telegram", "/learn · /forget", "5분마다 확인 · Gemini Flash가 다시 씀"),
        "en": ("Two paths that update the glossary", ["① call", "recording · voicemail"], ["② transcription", "Nano"], ["③ corrected transcript", "fix the misheard word"], ["④ glossary", "term · pronunciation · meaning"], "Telegram", "/learn · /forget", "checked every 5 min · Gemini Flash rewrites it"),
        "zh": ("词表的两条更新路径", ["① 通话", "录音 · 语音留言"], ["② 转写", "Nano"], ["③ 修正后的转录", "改掉听错的词"], ["④ 词表", "词 · 发音 · 含义"], "Telegram", "/learn · /forget", "每 5 分钟检查 · Gemini Flash 重写"),
        "ja": ("用語帳を更新する二つの経路", ["① 通話", "録音 · 留守番電話"], ["② 文字起こし", "Nano"], ["③ 直した文字起こし", "聞き間違えた語を修正"], ["④ 用語帳", "語 · 読み · 意味"], "Telegram", "/learn · /forget", "5 分ごとに確認 · Gemini Flash が書き直す"),
    }[lang]
    title, a, b, c, d, tg, cmd, note = L
    W, H = 760, 300
    p = [f'<text x="24" y="30" font-size="15" fill="var(--ink-3)">{e(title)}</text>']
    p.append(_box(24, 60, 168, 66, a[0], a[1]))
    p.append(_box(222, 60, 138, 66, b[0], b[1]))
    p.append(_box(390, 60, 168, 66, c[0], c[1]))
    p.append(_arrow(194, 93, 220, 93))
    p.append(_arrow(362, 93, 388, 93))
    p.append(_box(580, 60, 156, 66, d[0], d[1]))
    p.append(_arrow(560, 93, 578, 93))
    p.append(_box(222, 186, 178, 62, tg, cmd))
    p.append(f'<path d="M402 217 C 470 217, 540 180, 578 129" fill="none" stroke="var(--accent-2)" stroke-width="1.6" marker-end="url(#ah)"/>')
    p.append(f'<text x="24" y="{H-22}" font-size="12" fill="var(--ink-3)">{e(note)}</text>')
    return _svg(W, H, title, _defs() + "".join(p))


def svg_ladder(lang):
    L = {
        "ko": ("업무에 맞게 다듬는 세 단계", [("① 단어장 업데이트", "바로 다음 통화부터"), ("② 더 좋은 모델로 교체", "설정만 바꾸기"), ("③ 파인튜닝", "같은 유형을 계속 틀릴 때만")], "※ 파인튜닝은 아직 하지 않음 · 계획과 방법 정리"),
        "en": ("Three steps of adapting to your work", [("① glossary update", "from the very next call"), ("② swap to a better model", "change settings only"), ("③ fine-tuning", "only if the same errors repeat")], "※ fine-tuning not done yet · plan and method only"),
        "zh": ("贴合业务的三个步骤", [("① 更新词表", "下一次通话就生效"), ("② 换更好的模型", "只改设置"), ("③ 微调", "同类型错误反复出现时")], "※ 微调尚未执行 · 只整理了计划与方法"),
        "ja": ("業務に合わせる三つの段階", [("① 用語帳の更新", "次の通話からすぐ"), ("② より良いモデルへ差し替え", "設定を変えるだけ"), ("③ ファインチューニング", "同じ誤りが続くときだけ")], "※ ファインチューニングは未実施 · 計画と方法のみ"),
    }[lang]
    title, steps, foot = L
    W, H = 760, 240
    p = [f'<text x="24" y="30" font-size="15" fill="var(--ink-3)">{e(title)}</text>']
    heights = [76, 106, 136]
    for i, (lab, sub) in enumerate(steps):
        x = 24 + i * 244
        y = 190 - heights[i]
        fill = "var(--accent)" if i == 0 else "var(--paper-2)"
        ink = "var(--paper)" if i == 0 else "var(--ink)"
        sub_ink = "var(--paper)" if i == 0 else "var(--ink-3)"
        p.append(f'<rect x="{x}" y="{y}" width="224" height="{heights[i]}" rx="8" fill="{fill}" stroke="var(--rule)"/>')
        p.append(f'<text x="{x+16}" y="{y+30}" font-size="13.5" font-weight="600" fill="{ink}">{e(lab)}</text>')
        p.append(f'<text x="{x+16}" y="{y+52}" font-size="11.5" fill="{sub_ink}">{e(sub)}</text>')
    p.append(f'<text x="24" y="{H-14}" font-size="11.5" fill="var(--accent-2)">{e(foot)}</text>')
    return _svg(W, H, title, _defs() + "".join(p))


CHARTS = {"pipeline": svg_pipeline, "sip": svg_sip, "split": svg_split, "actions": svg_actions,
          "cer": svg_cer, "time": svg_time, "glossary": svg_glossary, "ladder": svg_ladder}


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
    claims_th = "".join(f'<th>{e(x)}</th>' for x in t["claims_th"])
    claims = "".join(f'<tr><td>{e(a)}</td><td>{e(b)}</td><td>{e(c)}</td></tr>' for a, b, c in t["claims"])
    anat_th = "".join(f'<th>{e(x)}</th>' for x in t["anatomy_th"])
    anat_rows = "".join(f'<tr><td>{e(a)}</td><td>{e(b)}</td></tr>' for a, b in anatomy["rows"][lang])
    tl = "".join(
        f'<div class="tl-row"><span class="tl-time">{e(a)}</span><div><div class="tl-title">{e(b)}</div></div></div>'
        for a, b in t["timeline"])
    script = "".join(f'<p>{e(x)}</p>' for x in paras)
    charts = {k: fn(lang) for k, fn in CHARTS.items()}
    s11_p = t["s11_p"].replace("{ANATOMY_P}", e(anatomy["p"][lang]))
    s11_note = t["s11_note"].replace("{ANATOMY_NOTE}", e(anatomy["note"][lang]))
    alt = "".join(f'<tr><td><b>{e(a)}</b></td><td>{e(b)}</td></tr>' for a, b in t["s3_alt"])
    s6_th = "".join(f'<th>{e(x)}</th>' for x in t["s6_table_th"])
    s6_rows = "".join(f'<tr><td>{e(a)}</td><td>{e(b)}</td><td>{e(c)}</td></tr>' for a, b, c in t["s6_table"])
    weak = "".join(f'<li>{e(x)}</li>' for x in t["s7_weak"])
    gl_th = "".join(f'<th>{e(x)}</th>' for x in t["s8_gl_th"])
    gl_rows = "".join(f'<tr><td>{e(a)}</td><td>{e(b)}</td><td>{e(c)}</td></tr>' for a, b, c in t["s8_gl"])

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
  <div class="chartwrap">{charts['pipeline']}<p class="chartcap">{e(t['s2_cap'])}</p></div>
</section>

<section id="s3">
  <h2><span class="num">03</span>{e(t['s3_t'])}</h2>
  <p>{e(t['s3_p1'])}</p>
  <p>{e(t['s3_p2'])}</p>
  <p>{e(t['s3_p3'])}</p>
  <p>{e(t['s3_p4'])}</p>
  <div class="chartwrap">{charts['sip']}<p class="chartcap">{e(t['s3_cap'])}</p></div>
  <h3>{e(t['s3_alt_h'])}</h3>
  <div class="tablewrap"><table>
    <tbody>{alt}</tbody>
  </table></div>
  <p class="note">{e(t['s3_note'])}</p>
</section>

<section id="s4">
  <h2><span class="num">04</span>{e(t['s4_t'])}</h2>
  <p>{e(t['s4_p1'])}</p>
  <p>{e(t['s4_p2'])}</p>
  <div class="chartwrap">{charts['split']}<p class="chartcap">{e(t['s4_cap'])}</p></div>
</section>

<section id="s5">
  <h2><span class="num">05</span>{e(t['s5_t'])}</h2>
  <p>{e(t['s5_p1'])}</p>
  <div class="chartwrap">{charts['actions']}<p class="chartcap">{e(t['s5_cap'])}</p></div>
  <p>{e(t['s5_p2'])}</p>
  <p>{e(t['s5_p3'])}</p>
</section>

<section id="s6">
  <h2><span class="num">06</span>{e(t['s6_t'])}</h2>
  <p>{e(t['s6_p1'])}</p>
  <p>{e(t['s6_p2'])}</p>
  <p>{e(t['s6_p3'])}</p>
  <div class="chartwrap">{charts['cer']}<p class="chartcap">{e(t['s6_cap'])}</p></div>
  <div class="tablewrap"><table>
    <thead><tr>{s6_th}</tr></thead>
    <tbody>{s6_rows}</tbody>
  </table></div>
</section>

<section id="s7">
  <h2><span class="num">07</span>{e(t['s7_t'])}</h2>
  <p>{e(t['s7_p1'])}</p>
  <p>{e(t['s7_p2'])}</p>
  <p>{e(t['s7_p3'])}</p>
  <p>{e(t['s7_p4'])}</p>
  <div class="chartwrap">{charts['time']}<p class="chartcap">{e(t['s7_cap'])}</p></div>
  <h3>{e(t['s7_weak_h'])}</h3>
  <ul>{weak}</ul>
</section>

<section id="s8">
  <h2><span class="num">08</span>{e(t['s8_t'])}</h2>
  <p>{e(t['s8_p1'])}</p>
  <p>{e(t['s8_p2'])}</p>
  <p>{e(t['s8_p3'])}</p>
  <p>{e(t['s8_p4'])}</p>
  <div class="chartwrap">{charts['glossary']}<p class="chartcap">{e(t['s8_cap'])}</p></div>
  <h3>{e(t['s8_gl_h'])}</h3>
  <div class="tablewrap"><table>
    <thead><tr>{gl_th}</tr></thead>
    <tbody>{gl_rows}</tbody>
  </table></div>
  <p>{e(t['s8_p5'])}</p>
</section>

<section id="s9">
  <h2><span class="num">09</span>{e(t['s9_t'])}</h2>
  <p>{e(t['s9_p1'])}</p>
  <div class="chartwrap">{charts['ladder']}<p class="chartcap">{e(t['s9_cap'])}</p></div>
  <p>{e(t['s9_p2'])}</p>
  <p>{e(t['s9_p3'])}</p>
  <p>{e(t['s9_p4'])}</p>
</section>

<section id="s10">
  <h2><span class="num">10</span>{e(t['s10_t'])}</h2>
  <p>{e(t['s10_p'])}</p>
  <div class="tablewrap"><table>
    <thead><tr>{claims_th}</tr></thead>
    <tbody>{claims}</tbody>
  </table></div>
  <p class="small">{e(t['s10_note'])}</p>
</section>

<section id="s11">
  <h2><span class="num">11</span>{e(t['s11_t'])}</h2>
  <p>{s11_p}</p>
  <div class="tablewrap"><table>
    <thead><tr>{anat_th}</tr></thead>
    <tbody>{anat_rows}</tbody>
  </table></div>
  <h3>{e(t['s11_tl_h'])}</h3>
  <div class="timeline">{tl}</div>
  <p class="small">{s11_note}</p>
</section>

<section id="s12">
  <h2><span class="num">12</span>{e(t['s12_t'])}</h2>
  <p>{e(t['s12_p'])}</p>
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
