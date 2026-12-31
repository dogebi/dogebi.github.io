#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the 4-locale teardown page for the 4:39 YouTube episode 「AI 쓰나미에서 살아남기」 (인텔리이펙트).

Every visual is an inline <svg> drawn here — no photos, no video stills, no faces.
Run: python3 scripts/build.py
"""
import html
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SLUG = "ai-tsunami-1231"
OWNER = "dogebi"
LANGS = ["ko", "en", "zh", "ja"]
DATE = "2026.12.31"
SRC_URL = "https://youtu.be/-AsTNHyZk0U"

# act: start (s), end (s), eojeol
ACTS = [(0.0, 11.1, 21), (15.7, 71.3, 113), (71.3, 101.4, 47), (101.4, 129.0, 58),
        (129.0, 195.1, 123), (195.1, 243.5, 90), (243.5, 278.8, 42)]

T = {}

T["ko"] = {
    "title": "AI 쓰나미에서 살아남기 — 4분 39초 인터뷰 해부",
    "desc": "인텔리이펙트 4분 39초 에피소드 해부. 80컷(평균 3.5초), 말이 90.7%를 채우고 자막·로고·B-roll로 구성된다. 외주 시장 붕괴 → 마케팅 전환 스토리를 측정값과 SVG 재구성으로 정리.",
    "kicker": "영상 해부 노트 · YouTube 인텔리이펙트 · 2026.12.31",
    "h1": "AI로 3~4명 몫을 1명이 해냈는데,<br>일감이 사라졌다 —<br><em>4분 39초 전환 스토리</em>",
    "lede": "프리랜서 개발자에서 팀으로, 다시 ‘팀 전원이 AI로 일하는 회사’로 넘어가는 첫 에피소드. 인터뷰 한 사람이 화면을 채우고, 3.5초마다 컷이 튀며, 자막 박스와 로고 워터마크, 자료 화면이 붙는다. 말은 영상 시간의 90.7%, 배경음악은 95.7 BPM으로 깔린다.",
    "meta": [
        ("원본", "YouTube · 인텔리이펙트<br>「AI 쓰나미에서 살아남기」 (첫 번째 에피소드)"),
        ("공개", "2026.08.07 · 4분 39초<br>1920×1080 · 30fps"),
        ("반응", "조회 9,058 · 좋아요 142 · 댓글 9 (수집 시점) · 구독자 4,060"),
        ("소리", "사람 목소리 + 배경음악(≈95.7 BPM) · 평균 −21.8 dBFS"),
    ],
    "toc": ["한눈에", "영상 해부", "7막 타임라인", "생산성 공식의 배신", "화면 틀", "컷 리듬", "출처와 주의"],
    "s1_t": "한눈에",
    "s1_p": [
        "인텔리이펙트의 첫 번째 에피소드다. 제목은 「AI 쓰나미에서 살아남기」. 개발 외주로 살아온 팀이 업계가 무너지는 걸 겪고, 팀 전원이 AI로 일하는 회사로 방향을 바꾸는 이야기를 4분 39초로 압축한 인터뷰 형식이다.",
        "설명란에는 이렇게 적혀 있다 — 「AI가 짠 코드는 실무에 못 쓴다」는 말이 사라지는 데 오래 걸리지 않았고, 3~4명이 하던 개발을 한 명이 해내는 시대에 만드는 능력만으로는 살아남을 수 없다고 판단해 한 번도 해본 적 없는 영역에 도전하기로 했다는 것. 마지막에 질문 하나(‘대표님 업무에서 지금 자동화할 수 있는 게 뭔지’)를 던지고 링크를 붙인다.",
    ],
    "kpis": [("4분 39초", "278.9초 · 1920×1080 · 30fps"), ("80컷", "평균 3.49초 · 분당 17.2컷"),
             ("90.7%", "말이 차지하는 시간"), ("7막", "훅 → 붕괴 → 전환")],
    "s1_note": "수치는 영상 파일 측정값과 자막 판독값이다. 조회·구독 숫자는 수집 시점 기준.",
    "s2_t": "영상 해부",
    "s2_p": [
        "자동 분해는 컷을 80개로 잡는다. 평균 3.49초, 중간값 3.23초, 최장 8.2초, 최단 0.63초 — 30초 구간마다 6~10컷이 지나가는 빠른 리듬이다. 인터뷰 원샷과 자료 화면(B-roll)이 번갈아 붙는 구조를 숫자로 확인할 수 있다.",
        "말은 자동 받아쓰기 63구간, 252.9초(90.7%), 494어. 분당 117어로 슬로우하게 끊어 말한다. 배경음악이 0.83 비율로 깔리고 템포는 95.7 BPM으로 추정된다. −40 dB 기준 완전 무음 구간은 없었다.",
    ],
    "s2_rows": [
        ("길이", "278.9초 (4:39) · 8,365프레임", "ffprobe"),
        ("화면", "1920×1080 · 30fps (원본 업로드 2560×1440)", "ffprobe"),
        ("코덱 / 비트레이트", "h264 1.89 Mbps + opus 116 kbps · 70.3 MB", "ffprobe"),
        ("컷", "80컷 · 평균 3.49초 · 중간값 3.23초 · 최장 8.2초 · 분당 17.2컷", "자동 분해"),
        ("제작 방식 (참고)", "AI 47% · 3D 32% · 코드 10% · 라이브 9% · 정지 2% (확신도 0.438)", "자동 분류 · 힌트"),
        ("말", "63구간 · 252.9초(90.7%) · 494어 · 분당 117어", "로컬 Whisper"),
        ("소리", "음성 + 음악(≈95.7 BPM) · 평균 −21.8 dBFS · 피크 −3.5 dBFS · 무음 0%", "오디오 분석"),
        ("주요 색", "#cd755b(오렌지) · #ffffff(글자) · #080707(검정) · #787878(회색)", "프레임 픽셀"),
        ("자막 박스", "하단 중앙 y 895~955 (1080 기준 83~88%) · 검은 라운드 박스 + 흰 글씨", "프레임 윤곽선"),
        ("워터마크", "상단 우측 「INTELLI EFFECT..」 고정", "프레임 판독"),
    ],
    "s2_note": "자동 분류가 인터뷰 원샷을 ‘AI 영상·3D’로 잡는 문제가 이 영상에서도 나온다(분해 결과 스스로 ‘플랫폼 재인코딩으로 노이즈 단서가 사라져 36%는 확정 불가’라고 적음). 그래서 제작 방식 비율은 참고용으로만 두고, 컷 수·길이·말 시간·자막 위치는 직접 잰 값만 쓴다.",
    "s3_t": "7막 타임라인 — 한 문장씩",
    "s3_p": [
        "설명란에 챕터가 없다. 대신 자동 받아쓰기의 구간을 끊어 보면 이야기가 일곱 덩어리로 나뉜다 — 훅, 프리랜서 공식, 축제와 예감, 생산성, 착각과 붕괴, 마케팅 전환, AI 인플루언서와 예고.",
        "가장 긴 덩어리는 ‘착각과 붕괴’(66.1초, 123어)다. 0:00의 훅에서 한 말을 2:09에 다시 꺼내 ‘결과적으로는 그게 착각이었습니다’로 닫는 구조라, 앞의 주장과 뒤의 반전이 같은 문장으로 묶인다.",
    ],
    "s3_cap": "7막의 길이·어절 수와 한 줄 요약. 막 경계는 자동 받아쓰기 구간에서 끊었다.",
    "act_names": ["훅", "프리랜서 공식", "축제와 예감", "3~4명 → 1명", "착각과 붕괴", "마케팅으로 전환", "AI 인플루언서"],
    "act_desc": [
        "「AI를 잘 쓰면 파도를 타고 계속 서핑할 수 있다」 → 결과적으로는 착각",
        "생산성↑ → 프로젝트↑ → 수익↑ · Copilot → ChatGPT → 클로드 → 클로드 코드 · 주변 3가지 반응",
        "2023~2024 = 매일 새 모델이 쏟아지는 축제 · 새벽 출시 → 다음 날 실무 적용 · 외주 시장 붕괴 예감",
        "원래 3~4명 투입 프로젝트를 1명이, 그것도 동시에 2~3개 · 단가·공수는 옛 방식 그대로 → 수익성↑",
        "공고급감 · 같은 공고에 3~4배 몰림 · 단가 폭락 · 기존 고객은 남았지만 신규 유치가 막힘",
        "부족한 건 개발이 아니라 마케팅 · 마케팅 업계도 ‘AI 소재는 아직’ 같은 반응 · 직접 부딪히기로",
        "AI 인플루언서 계정 여러 개 · 에이전틱하게 이미지·영상 생성 → 업로드 · ‘팔로우할까?’ → 다음 화 예고",
    ],
    "s3_note": "막 경계(초)는 0 / 15.7 / 71.3 / 101.4 / 129.0 / 195.1 / 243.5이고 어절 수는 자동 받아쓰기 구간별 합산이다.",
    "s4_t": "생산성 공식의 배신 — 계산과 현실",
    "s4_p": [
        "영상의 논리는 한 줄 공식에서 출발한다. 프리랜서는 생산성이 오르면 프로젝트를 더 받고, 더 많이 하면 수익이 바로 는다 — 지난 2023~24년에는 그 공식이 그대로 맞아떨어졌다. 3~4명이 필요했던 일을 1명이 해냈고, 단가와 공수는 옛 방식에 맞춰져 있었으니 차액이 그대로 회사 수익이 됐다.",
        "문제는 시장 쪽이었다. 발표자는 유명 외주 플랫폼의 공고가 눈에 띄게 줄었고, 하나 올라와도 예전보다 3~4배 많은 개발자·업체가 몰리고, 단가를 터무니없는 수준까지 낮춰 따내는 모습이 보였다고 말한다. 결과적으로 ‘생산성’은 병목이 아니게 됐고, 병목은 ‘신규 고객을 데려오는 마케팅’으로 옮겨갔다.",
    ],
    "s4_cap": "왼쪽은 인터뷰에서 말한 프리랜서 공식, 오른쪽은 같은 인터뷰에서 말한 실제 상황. 수치는 모두 화자의 진술이다.",
    "formula": ["생산성 ↑", "프로젝트 ↑", "수익 ↑"],
    "reality": ["생산성 ↑↑", "공고 ↓ · 3~4배 몰림 · 단가 ↓", "신규 고객 절벽"],
    "turn": "병목이 개발에서 마케팅으로 옮겨간다",
    "s5_t": "화면 틀 — 인터뷰 원샷 + 자막 + 워터마크",
    "s5_p": [
        "화면은 거의 두 가지 틀이다. 인물이 창가 책상에 앉아 이야기하는 원샷과, 이야기 사이에 끼어드는 자료 화면(B-roll) — 로고 애니메이션, 풍경, 도시, AI 인플루언서 이미지 등.",
        "두 틀 모두 하단 중앙에 자막 박스가 붙는다. 검은 라운드 박스 안에 흰 글씨, 1920×1080 기준 y 895~955(83~88%) 구간이다. 상단 우측에는 「INTELLI EFFECT..」 워터마크가 고정된다. 강조색은 클로드 코드 로고에서 잡힌 오렌지 #cd755b다.",
    ],
    "s5_cap": "두 화면 틀의 재구성. 인물은 실루엣으로만 표시하고, 자막 박스 위치와 워터마크 위치는 프레임에서 잰 값이다.",
    "s6_t": "컷 리듬 — 30초마다 몇 컷인가",
    "s6_p": [
        "80컷이 4분 39초에 들어 있다. 30초 구간으로 나누면 6~10컷이 꾸준히 지나가고, 마지막 구간(270~279초)만 2컷으로 떨어진다 — ‘다음 영상에서 만나요’ 예고가 길게 남기 때문이다.",
        "샷 길이 분포는 1~3초 33개(41.2%), 3~6초 41개(51.2%), 6초 이상 4개뿐이다. 1초 미만은 2개. 발표자의 말을 한 문장 단위로 끊어 화면을 바꾸는 편집이고, 가장 긴 샷(8.2초)은 0:58.7에 시작한다.",
    ],
    "s6_cap": "위: 30초 구간별 컷 수. 아래: 샷 길이 분포(초 구간별 샷 수).",
    "s7_t": "출처 · 주의",
    "s7_items": [
        ("원본", "<a href=\"{u}\" target=\"_blank\" rel=\"noopener\">youtu.be/-AsTNHyZk0U</a> · 채널 인텔리이펙트 · 2026.08.07 공개 · 4분 39초. 설명란에 사이트 링크(agenticworkflows.club, utm 파라미터 포함)와 제휴 링크 고지가 붙는다."),
        ("인용", "인터뷰 내용은 자동 받아쓰기(로컬 Whisper, 63구간)를 바탕으로 요약했다. 화자의 말은 정리해 옮긴 것이다."),
        ("화자 주장", "3~4명 투입 프로젝트를 1명이 맡았다, 동시에 2~3개를 진행했다, 공고에 3~4배가 몰렸다, 단가가 터무니없이 낮아졌다 — 모두 영상에서 화자가 말한 값이며 이 노트가 검증한 값이 아니다."),
        ("측정", "길이·해상도·프레임레이트·비트레이트는 ffprobe, 컷 수와 샷 길이는 자동 분해, 말 시간·어절 수는 로컬 Whisper, 색과 자막 박스 위치는 프레임 픽셀에서 잰 값이다."),
        ("권리", "화면 재현은 모두 SVG 재구성이다. 영상 파일, 캡처 이미지, 인물 사진은 싣지 않았다. 권리자가 요청하면 내린다."),
    ],
    "s7_note": "수치는 영상 파일과 자막에서 가져왔다. 성과 수치는 화자 진술로 표시했다.",
    "foot_left": "원본 영상",
    "foot_right": "측정값은 영상 파일과 프레임에서 직접 잰 값. 비공식 개인 노트.",
    "credit": "영상 해부 · 정리: dogebi",
    "svg": {
        "s3": "7막 타임라인: 훅, 프리랜서 공식, 축제와 예감, 3~4명에서 1명, 착각과 붕괴, 마케팅 전환, AI 인플루언서.",
        "s4": "왼쪽 프리랜서 공식과 오른쪽 실제 상황을 나란히 놓은 도식.",
        "s5": "화면 틀 두 개: 인터뷰 원샷과 자료 화면, 자막 박스와 워터마크 위치.",
        "s6": "30초 구간별 컷 수와 샷 길이 분포.",
        "s3head": "7막 타임라인",
        "s4head": "공식 → 현실",
        "s4a": "말한 공식", "s4b": "실제로 일어난 일",
        "s5head": "화면 틀", "s5a": "인터뷰 원샷", "s5b": "자료 화면 (B-roll)",
        "s5sub": "자막 박스 y 895~955 (83~88%)", "s5logo": "INTELLI EFFECT..",
        "s6head": "컷 리듬", "s6a": "30초 구간별 컷 수", "s6b": "샷 길이 분포", "wu": "어절",
    },
}

T["en"] = {
    "title": "Surviving the AI tsunami — a 4m39s interview, torn down",
    "desc": "Teardown of 인텔리이펙트's 4m39s episode. 80 cuts (mean 3.5s), speech fills 90.7%, with subtitle box, watermark and B-roll. The outsourcing-collapse-to-marketing pivot story with measured numbers and SVG redraws.",
    "kicker": "Video teardown note · YouTube 인텔리이펙트 · 2026.12.31",
    "h1": "AI did three or four people's work with one,<br>and the work disappeared —<br><em>a 4m39s pivot story</em>",
    "lede": "Episode one of a team that went from freelance outsourcing to ‘a company where everyone works with AI’. One interviewee fills the frame, cuts land every 3.5 seconds, and a subtitle box, a corner watermark and B-roll sit on top. Speech is 90.7% of the runtime; the music bed runs at about 95.7 BPM.",
    "meta": [
        ("Source", "YouTube · 인텔리이펙트<br>「AI 쓰나미에서 살아남기」 (episode one)"),
        ("Posted", "2026.08.07 · 4m39s<br>1920×1080 · 30fps"),
        ("Reach", "9,058 views · 142 likes · 9 comments (at capture) · 4,060 subscribers"),
        ("Audio", "voice + music bed (≈95.7 BPM) · mean −21.8 dBFS"),
    ],
    "toc": ["At a glance", "Anatomy", "Seven acts", "The betrayed formula", "On screen", "Cut rhythm", "Sources & caveats"],
    "s1_t": "At a glance",
    "s1_p": [
        "Episode one of the channel 인텔리이펙트. The title reads 「AI 쓰나미에서 살아남기」 (surviving the AI tsunami). It is an interview-format 4m39s cut about a team that lived on dev outsourcing, watched the market collapse, and turned into a company where everyone works with AI.",
        "The description says the line ‘AI-written code is unusable in production’ stopped being true fast, and that once one person does the work of three or four, building alone no longer keeps you alive — so the team chose a field it had never tried. It closes with one question (‘what in your work can be automated right now?’) and a link.",
    ],
    "kpis": [("4m 39s", "278.9 s · 1920×1080 · 30fps"), ("80 cuts", "mean 3.49 s · 17.2 cuts/min"),
             ("90.7%", "of runtime is speech"), ("seven", "acts — hook, collapse, pivot")],
    "s1_note": "Numbers are measured from the video file or read off frames. Reach figures are as captured.",
    "s2_t": "Anatomy",
    "s2_p": [
        "The automatic breakdown finds 80 cuts: mean 3.49 s, median 3.23 s, longest 8.2 s, shortest 0.63 s — six to ten cuts per 30 seconds. That is the measured signature of an interview single cut against inserts.",
        "Local Whisper gives 63 speech segments, 252.9 s (90.7%) and 494 words: 117 words per minute, a slow delivery. A music bed sits under the voice at ratio 0.83, tempo estimated at 95.7 BPM. No complete silence under −40 dB was found.",
    ],
    "s2_rows": [
        ("Length", "278.9 s (4:39) · 8,365 frames", "ffprobe"),
        ("Frame", "1920×1080 · 30fps (uploaded at 2560×1440)", "ffprobe"),
        ("Codec / bitrate", "h264 1.89 Mbps + opus 116 kbps · 70.3 MB", "ffprobe"),
        ("Cuts", "80 · mean 3.49 s · median 3.23 s · longest 8.2 s · 17.2/min", "auto breakdown"),
        ("Production (hint)", "AI 47% · 3D 32% · code 10% · live 9% · still 2% (confidence 0.438)", "classifier · hint only"),
        ("Speech", "63 segments · 252.9 s (90.7%) · 494 words · 117/min", "local Whisper"),
        ("Audio", "voice + music (≈95.7 BPM) · mean −21.8 dBFS · peak −3.5 dBFS · silence 0%", "audio analysis"),
        ("Key colours", "#cd755b (orange) · #ffffff (text) · #080707 (black) · #787878 (grey)", "frame pixels"),
        ("Subtitle box", "bottom centre, y 895–955 (83–88% of 1080) · black rounded pill, white text", "frame edges"),
        ("Watermark", "top-right 「INTELLI EFFECT..」 fixed", "frame read"),
    ],
    "s2_note": "The classifier again mislabels the interview single as 'AI video / 3D' — its own output notes that platform re-encoding erased the noise cues and that 36% of the duration cannot be settled without a VLM or a human look. So the production mix is a hint only; cuts, length, speech time and subtitle position are measured.",
    "s3_t": "Seven acts — one line each",
    "s3_p": [
        "The description has no chapters. Cut the transcript at its pauses and the story falls into seven blocks: hook, the freelance formula, the festival and the hunch, the productivity jump, the delusion and the collapse, the pivot to marketing, and AI influencers plus the cliffhanger.",
        "The longest block is ‘the delusion and the collapse’ (66.1 s, 123 words). The claim made at 0:00 comes back at 2:09 and closes with ‘in the end, that was a delusion’ — the opening claim and the reversal are the same sentence.",
    ],
    "s3_cap": "Length, word count and one-line summary of the seven acts. Act boundaries come from transcript pauses.",
    "act_names": ["Hook", "The freelance formula", "Festival and hunch", "3–4 people → 1", "Delusion and collapse", "Pivot to marketing", "AI influencers"],
    "act_desc": [
        "‘Use AI well and you keep surfing the wave’ → in the end, a delusion",
        "productivity ↑ → projects ↑ → income ↑ · Copilot → ChatGPT → Claude → Claude Code · three reactions around",
        "2023–24 = a festival of new models daily · release at dawn, shipped to work next day · hunch the market would fall",
        "one person took a 3–4 person project, two or three at once · rates and estimates stayed on the old method → margin ↑",
        "fewer listings · 3–4× more bidders per listing · rates collapse · old clients stayed, new ones stopped",
        "the gap wasn't dev, it was marketing · marketing saw the same ‘AI output isn't good yet’ talk · so they went in themselves",
        "several AI influencer accounts · agentic image and video generation → upload · ‘will they follow?’ → next episode",
    ],
    "s3_note": "Act boundaries (seconds): 0 / 15.7 / 71.3 / 101.4 / 129.0 / 195.1 / 243.5; word counts are summed per act from the transcript.",
    "s4_t": "The betrayed formula — calculation vs reality",
    "s4_p": [
        "The argument starts from one line: for a freelancer, more productivity meant more projects and more projects meant more income. Through 2023–24 it held exactly — one person did work that used to take three or four, while rates and estimates stayed on the old method, so the difference became company margin.",
        "The problem was the market. The speaker says listings on a well-known outsourcing platform shrank visibly; when one appeared, three or four times as many developers and agencies rushed it and cut rates to absurd levels. Productivity stopped being the bottleneck, and the bottleneck moved to marketing — bringing in new customers.",
    ],
    "s4_cap": "Left: the formula stated in the interview. Right: the situation stated in the same interview. Every number is the speaker's claim.",
    "formula": ["Productivity ↑", "Projects ↑", "Income ↑"],
    "reality": ["Productivity ↑↑", "Listings ↓ · 3–4× bidders · rates ↓", "New-customer cliff"],
    "turn": "The bottleneck moves from development to marketing",
    "s5_t": "On screen — interview single, subtitle, watermark",
    "s5_p": [
        "Two layouts cover almost the whole video: the interviewee at a desk by the window, and the B-roll that drops in between — logo animation, landscape, city, AI influencer images.",
        "Both layouts carry a subtitle box at bottom centre: white text inside a black rounded pill, spanning y 895–955 at 1920×1080 (83–88%). The top-right corner holds a fixed 「INTELLI EFFECT..」 watermark. The accent colour sampled from the Claude Code logo is orange #cd755b.",
    ],
    "s5_cap": "Reconstruction of the two layouts. The person is drawn as a silhouette only; subtitle and watermark positions are measured on frames.",
    "s6_t": "Cut rhythm — cuts per 30 seconds",
    "s6_p": [
        "Eighty cuts in 4m39s. By 30-second bucket, six to ten cuts pass steadily; only the last bucket (270–279 s) drops to two, because the ‘see you in the next episode’ tease holds.",
        "Shot lengths: 33 shots of 1–3 s (41.2%), 41 of 3–6 s (51.2%), only four of 6 s or more, two under a second. The edit changes picture at roughly sentence boundaries; the longest shot (8.2 s) starts at 0:58.7.",
    ],
    "s6_cap": "Top: cuts per 30-second bucket. Bottom: shot-length distribution.",
    "s7_t": "Sources · caveats",
    "s7_items": [
        ("Source", "<a href=\"{u}\" target=\"_blank\" rel=\"noopener\">youtu.be/-AsTNHyZk0U</a> · channel 인텔리이펙트 · posted 2026.08.07 · 4m39s. The description carries a site link (agenticworkflows.club with utm parameters) and an affiliate disclosure."),
        ("Quotation", "The interview is summarised from the automatic transcript (local Whisper, 63 segments). The speaker's Korean is condensed here."),
        ("Speaker's claims", "That one person took projects that needed three or four, ran two or three at once, that listings drew three or four times the applicants, and that rates fell absurdly — all stated by the speaker in the video and not verified by this note."),
        ("Measurement", "Length, frame size, frame rate and bitrate from ffprobe; cut count and shot lengths from the automatic breakdown; speech time and word count from local Whisper; colours and subtitle box position measured on frame pixels."),
        ("Rights", "Every redraw is an SVG reconstruction. The video file, captured stills and any person's photo are not reproduced. The page comes down on the rights holder's request."),
    ],
    "s7_note": "Figures come from the video file and transcript. Performance numbers are flagged as the speaker's claims.",
    "foot_left": "Source video",
    "foot_right": "Figures measured from the video file and frames. An unofficial personal note.",
    "credit": "Teardown: dogebi",
    "svg": {
        "s3": "Seven-act timeline: hook, freelance formula, festival and hunch, 3–4 people to 1, delusion and collapse, pivot to marketing, AI influencers.",
        "s4": "Left the freelance formula, right the reality, side by side.",
        "s5": "Two layouts: interview single and B-roll, with subtitle box and watermark positions.",
        "s6": "Cuts per 30-second bucket and shot-length distribution.",
        "s3head": "Seven acts",
        "s4head": "Formula → reality",
        "s4a": "What was said", "s4b": "What happened",
        "s5head": "Layouts", "s5a": "Interview single", "s5b": "B-roll insert",
        "s5sub": "subtitle box y 895–955 (83–88%)", "s5logo": "INTELLI EFFECT..",
        "s6head": "Cut rhythm", "s6a": "cuts per 30 s", "s6b": "shot length distribution", "wu": "w",
    },
}

T["zh"] = {
    "title": "在 AI 海啸中活下来 —— 4 分 39 秒访谈拆解",
    "desc": "인텔리이펙트 4 分 39 秒访谈拆解：80 个镜头（平均 3.5 秒），说话占 90.7%，带字幕框、水印与资料画面。外包市场崩塌→转做营销的故事，附实测数值与 SVG 重绘。",
    "kicker": "视频拆解笔记 · YouTube 인텔리이펙트 · 2026.12.31",
    "h1": "AI 让一个人干了三四个人的活，<br>活却没了 ——<br><em>4 分 39 秒的转型故事</em>",
    "lede": "一个从接外包开发的团队，转型成“全员用 AI 工作的公司”的第一集。受访者占满画面，每 3.5 秒一个镜头，画面上压着字幕框、右上角水印和资料画面。说话占片长的 90.7%，背景音乐约 95.7 BPM。",
    "meta": [
        ("出处", "YouTube · 인텔리이펙트<br>「AI 쓰나미에서 살아남기」（第一集）"),
        ("发布", "2026.08.07 · 4 分 39 秒<br>1920×1080 · 30fps"),
        ("互动", "查看 9,058 · 喜欢 142 · 评论 9（采集时）· 订阅 4,060"),
        ("声音", "人声 + 背景音乐（≈95.7 BPM）· 平均 −21.8 dBFS"),
    ],
    "toc": ["一览", "视频解剖", "七幕时间线", "被背叛的公式", "画面版式", "剪辑节奏", "来源与注意"],
    "s1_t": "一览",
    "s1_p": [
        "频道 인텔리이펙트 的第一集，标题「AI 쓰나미에서 살아남기」（在 AI 海啸中活下来）。形式是访谈，用 4 分 39 秒讲完一个靠开发外包活下来的团队，如何面对行业崩塌、转向“全员用 AI 工作”的经过。",
        "简介写道：「AI 写的代码不能用于生产」这句话没撑多久就过时了；当三四个人的开发由一个人完成，光靠做得出来已经活不下去，于是团队去挑战一个从没做过的领域。结尾抛出一个问题（“你老板的工作里，现在能自动化的是什么”）并附上链接。",
    ],
    "kpis": [("4 分 39 秒", "278.9 秒 · 1920×1080 · 30fps"), ("80 个镜头", "平均 3.49 秒 · 每分钟 17.2"),
             ("90.7%", "说话占时长"), ("七幕", "钩子 → 崩塌 → 转型")],
    "s1_note": "数值来自视频文件实测与画面判读。互动数字为采集时点。",
    "s2_t": "视频解剖",
    "s2_p": [
        "自动分解检测出 80 个镜头：平均 3.49 秒，中位 3.23 秒，最长 8.2 秒，最短 0.63 秒——每 30 秒区间稳定有 6~10 个镜头。访谈单机位与资料画面交替，这个结构在数字上很清楚。",
        "本地 Whisper 识别出 63 段、252.9 秒（90.7%）、494 个词，即每分钟 117 词，语速偏慢。人声下有背景音乐（比例 0.83），速度估计 95.7 BPM。−40 dB 下没有完全静音区间。",
    ],
    "s2_rows": [
        ("时长", "278.9 秒（4:39）· 8,365 帧", "ffprobe"),
        ("画面", "1920×1080 · 30fps（原始上传 2560×1440）", "ffprobe"),
        ("编码 / 码率", "h264 1.89 Mbps + opus 116 kbps · 70.3 MB", "ffprobe"),
        ("镜头", "80 · 平均 3.49 秒 · 中位 3.23 秒 · 最长 8.2 秒 · 每分钟 17.2", "自动分解"),
        ("制作方式（参考）", "AI 47% · 3D 32% · 代码 10% · 实拍 9% · 静止 2%（置信度 0.438）", "自动分类 · 仅提示"),
        ("说话", "63 段 · 252.9 秒（90.7%）· 494 词 · 每分钟 117", "本地 Whisper"),
        ("声音", "人声 + 音乐（≈95.7 BPM）· 平均 −21.8 dBFS · 峰值 −3.5 dBFS · 静音 0%", "音频分析"),
        ("主要颜色", "#cd755b（橙）· #ffffff（文字）· #080707（黑）· #787878（灰）", "帧像素"),
        ("字幕框", "底部中央 y 895~955（1080 的 83~88%）· 黑色圆角框 + 白字", "帧轮廓检测"),
        ("水印", "右上角固定在「INTELLI EFFECT..」", "帧判读"),
    ],
    "s2_note": "自动分类把访谈单机位判成“AI 视频/3D”的问题在这支视频同样出现（分解结果自己写明：平台转码抹掉噪声线索，36% 时长需 VLM 或人眼确认）。所以制作方式比例只作参考，镜头数、时长、说话时间、字幕位置都是直接实测。",
    "s3_t": "七幕时间线——每幕一句",
    "s3_p": [
        "简介里没有章节，但把字幕按停顿时段切开，故事正好分成七块：钩子、外包公式、盛宴与预感、产能跃升、错觉与崩塌、转向营销、AI 网红与预告。",
        "最长的一块是“错觉与崩塌”（66.1 秒、123 词）。0:00 说出的那句主张在 2:09 被重新提起，并以“结果那是错觉”收尾——开头的主张与结尾的反转是同一句话。",
    ],
    "s3_cap": "七幕的时长、词节数与一句话摘要。幕边界取自字幕停顿。",
    "act_names": ["钩子", "外包公式", "盛宴与预感", "三四个人→一个", "错觉与崩塌", "转向营销", "AI 网红"],
    "act_desc": [
        "「AI 用得好就能踩着浪一直冲浪」→ 结果是错觉",
        "生产率↑ → 项目↑ → 收入↑ · Copilot → ChatGPT → Claude → Claude Code · 周围三种反应",
        "2023~24 = 每天都有新模型的盛宴 · 凌晨发布、第二天就上生产 · 预感外包市场会崩",
        "原本要三四个人的项目一个人做，同时开两三个 · 报价与工时仍按老方式 → 利润率↑",
        "公告骤减 · 同一公告挤进三四倍的人 · 报价崩塌 · 老客户还在，新客户进不来",
        "缺的不是开发而是营销 · 营销圈也是“AI 素材还不行” · 于是自己下场",
        "开多个 AI 网红账号 · 用智能体生成图与视频 → 上传 · “会有人关注吗？” → 下集",
    ],
    "s3_note": "幕边界（秒）：0 / 15.7 / 71.3 / 101.4 / 129.0 / 195.1 / 243.5；词节数按幕汇总字幕。",
    "s4_t": "被背叛的公式——计算与现实",
    "s4_p": [
        "整段论证从一条公式出发：自由职业者生产率提高就能接更多项目，项目多收入马上涨。2023~24 年确实如此——三四个人的活一个人干完，报价与工时还按老方式算，差额直接变成公司利润。",
        "问题出在市场一侧。讲者说知名外包平台的公告明显减少，就算出现一个，也有三四倍的开发者和公司抢，报价低到离谱。结果生产率不再是瓶颈，瓶颈移到了“把新客户带进来的营销”。",
    ],
    "s4_cap": "左为访谈里说的公式，右为同一段访谈里说的实际情形。所有数字都是讲者的说法。",
    "formula": ["生产率 ↑", "项目 ↑", "收入 ↑"],
    "reality": ["生产率 ↑↑", "公告 ↓ · 挤进 3~4 倍 · 报价 ↓", "新客户断崖"],
    "turn": "瓶颈从开发转到营销",
    "s5_t": "画面版式——访谈单机位 + 字幕 + 水印",
    "s5_p": [
        "画面基本只有两种：受访者坐在靠窗的桌前说话，以及中间插进来的资料画面（标志动画、风景、城市、AI 网红图片等）。",
        "两种版式都在底部中央压着字幕框：黑色圆角框里白字，1920×1080 下位于 y 895~955（83~88%）。右上角固定「INTELLI EFFECT..」水印。取自 Claude Code 标志的强调色是橙色 #cd755b。",
    ],
    "s5_cap": "两种版式的重绘。人物只画剪影；字幕框与水印位置是帧上的实测值。",
    "s6_t": "剪辑节奏——每 30 秒几个镜头",
    "s6_p": [
        "4 分 39 秒里 80 个镜头。按 30 秒分桶，稳定是 6~10 个；只有最后一段（270~279 秒）掉到 2 个，因为“下集见”的预告停留较久。",
        "镜头长度：1~3 秒 33 个（41.2%），3~6 秒 41 个（51.2%），6 秒以上只有 4 个，1 秒以下 2 个。剪辑大致按句子切画面；最长镜头（8.2 秒）起于 0:58.7。",
    ],
    "s6_cap": "上：每 30 秒区间的镜头数。下：镜头长度分布。",
    "s7_t": "来源 · 注意",
    "s7_items": [
        ("原视频", "<a href=\"{u}\" target=\"_blank\" rel=\"noopener\">youtu.be/-AsTNHyZk0U</a> · 频道 인텔리이펙트 · 2026.08.07 发布 · 4 分 39 秒。简介附有站点链接（agenticworkflows.club，带 utm 参数）与联盟链接声明。"),
        ("引用", "访谈内容依据自动字幕（本地 Whisper，63 段）摘写。讲者的韩语是压缩后的表述。"),
        ("讲者主张", "三四个人的项目一个人做、同时跑两三个、公告挤进三四倍、报价低到离谱——这些都是讲者在片中所说，本笔记未做验证。"),
        ("测量", "时长、分辨率、帧率、码率来自 ffprobe；镜头数与镜头长度来自自动分解；说话时间与词数来自本地 Whisper；颜色与字幕框位置在帧像素上实测。"),
        ("权利", "画面重绘全部为 SVG 重绘。未收录视频文件、截图与人物照片。权利人提出即撤下本页。"),
    ],
    "s7_note": "数值取自视频文件与字幕；成绩数字标注为讲者说法。",
    "foot_left": "原视频",
    "foot_right": "数值取自视频文件与帧的直接测量。非官方个人笔记。",
    "credit": "拆解整理：dogebi",
    "svg": {
        "s3": "七幕时间线：钩子、外包公式、盛宴与预感、三四个人到一个、错觉与崩塌、转向营销、AI 网红。",
        "s4": "左侧外包公式、右侧实际情况的并排示意。",
        "s5": "两种版式：访谈单机位与资料画面，含字幕框和水印位置。",
        "s6": "每 30 秒镜头数与镜头长度分布。",
        "s3head": "七幕时间线",
        "s4head": "公式 → 现实",
        "s4a": "讲者的公式", "s4b": "实际发生的事",
        "s5head": "画面版式", "s5a": "访谈单机位", "s5b": "资料画面（B-roll）",
        "s5sub": "字幕框 y 895~955（83~88%）", "s5logo": "INTELLI EFFECT..",
        "s6head": "剪辑节奏", "s6a": "每 30 秒镜头数", "s6b": "镜头长度分布", "wu": "词",
    },
}

T["ja"] = {
    "title": "AI 津波を生き延びる —— 4分39秒のインタビューを解剖",
    "desc": "인텔리이펙트 の4分39秒インタビューを解剖：80カット（平均3.5秒）、発話が90.7%、字幕枠・ウォーターマーク・Bロール付き。外注市場の崩壊からマーケティングへ転換する物語を実測値とSVG再構成で整理。",
    "kicker": "動画解剖ノート · YouTube 인텔리이펙트 · 2026.12.31",
    "h1": "3〜4人分の仕事を1人でこなせたのに、<br>仕事が消えた ——<br><em>4分39秒の転換ストーリー</em>",
    "lede": "開発外注で食べてきたチームが「全員が AI で働く会社」に踏み出す第一話。インタビュイーが画面を占め、3.5秒ごとにカットが入り、字幕枠・右上のウォーターマーク・Bロールが重なる。発話が動画時間の90.7%、BGMは約95.7 BPM。",
    "meta": [
        ("出典", "YouTube · 인텔리이펙트<br>「AI 쓰나미에서 살아남기」（第1話）"),
        ("公開", "2026.08.07 · 4分39秒<br>1920×1080 · 30fps"),
        ("反応", "表示 9,058 · いいね 142 · コメント 9（取得時点）· 登録者 4,060"),
        ("音声", "人の声 + BGM（≈95.7 BPM）· 平均 −21.8 dBFS"),
    ],
    "toc": ["一目で", "動画の解剖", "7幕のタイムライン", "裏切られた公式", "画面の枠", "カットのリズム", "出典と注意"],
    "s1_t": "一目で",
    "s1_p": [
        "チャンネル 인텔리이펙트 の第1話、タイトルは「AI 쓰나미에서 살아남기」（AI津波を生き延びる）。開発外注で生きてきたチームが市場の崩壊を経験し、「全員が AI で働く会社」へ舵を切るまでを4分39秒のインタビュー形式でまとめている。",
        "概要欄にはこうある——「AI が書いたコードは実務に使えない」という言葉が消えるのに長くはかからず、3〜4人がやっていた開発を1人がこなす時代に、作る力だけでは生き残れないと判断して未経験の領域に挑むことを選んだ、と。最後に質問をひとつ投げてリンクを置く。",
    ],
    "kpis": [("4分39秒", "278.9 秒 · 1920×1080 · 30fps"), ("80カット", "平均 3.49 秒 · 毎分 17.2"),
             ("90.7%", "発話が占める時間"), ("7幕", "フック → 崩壊 → 転換")],
    "s1_note": "数値は動画ファイルの実測と画面の判読。反応の数字は取得時点。",
    "s2_t": "動画の解剖",
    "s2_p": [
        "自動分解は80カットを検出する。平均3.49秒、中央値3.23秒、最長8.2秒、最短0.63秒——30秒ごとに6〜10カットが流れていく速いテンポだ。インタビューのワンショットと資料映像（Bロール）が交互に入る構造が数字で見える。",
        "ローカル Whisper は63セグメント、発話252.9秒（90.7%）、494語を検出。毎分117語でゆっくり区切って話す。声の下に音楽が比率0.83で入り、テンポは95.7 BPMと推定。−40 dB で完全な無音区間はなかった。",
    ],
    "s2_rows": [
        ("長さ", "278.9 秒（4:39）· 8,365 フレーム", "ffprobe"),
        ("画面", "1920×1080 · 30fps（元のアップロードは 2560×1440）", "ffprobe"),
        ("コーデック / ビットレート", "h264 1.89 Mbps + opus 116 kbps · 70.3 MB", "ffprobe"),
        ("カット", "80 · 平均 3.49 秒 · 中央値 3.23 秒 · 最長 8.2 秒 · 毎分 17.2", "自動分解"),
        ("制作方式（参考）", "AI 47% · 3D 32% · コード 10% · 実写 9% · 静止 2%（確信度 0.438）", "自動分類 · ヒント"),
        ("発話", "63 セグメント · 252.9 秒（90.7%）· 494 語 · 毎分 117", "ローカル Whisper"),
        ("音声", "人の声 + 音楽（≈95.7 BPM）· 平均 −21.8 dBFS · ピーク −3.5 dBFS · 無音 0%", "音声解析"),
        ("主な色", "#cd755b（オレンジ）· #ffffff（文字）· #080707（黒）· #787878（グレー）", "フレーム画素"),
        ("字幕枠", "下中央 y 895〜955（1080 の 83〜88%）· 黒の角丸枠 + 白文字", "フレーム輪郭"),
        ("ウォーターマーク", "右上に「INTELLI EFFECT..」固定", "フレーム判読"),
    ],
    "s2_note": "自動分類がインタビューのワンショットを「AI 動画・3D」と判定する問題はこの動画でも起きている（分解結果自身が「再エンコードでノイズの手がかりが消え、36% は VLM か人の目が要る」と記す）。制作方式の比率は参考に留め、カット数・長さ・発話時間・字幕位置は実測値を使う。",
    "s3_t": "7幕のタイムライン —— 1行ずつ",
    "s3_p": [
        "概要欄にチャプターはない。文字起こしの区切りで切ると、物語は7つの塊に分かれる——フック、フリーランスの公式、祭りと予感、生産性の跳ね上がり、錯覚と崩壊、マーケティングへの転換、AI インフルエンサーと次回予告。",
        "最長の塊は「錯覚と崩壊」（66.1秒、123語）。0:00 のフックで言った主張が 2:09 に戻ってきて「結果的にそれは錯覚だった」で閉じる——冒頭の主張と最後の反転が同じ一文でつながる。",
    ],
    "s3_cap": "7幕の長さ・語節数と一行要約。幕の境界は文字起こしの区切りから。",
    "act_names": ["フック", "フリーランスの公式", "祭りと予感", "3〜4人 → 1人", "錯覚と崩壊", "マーケティングへ", "AI インフルエンサー"],
    "act_desc": [
        "「AI を使いこなせば波に乗って滑り続けられる」→ 結果的にそれは錯覚",
        "生産性↑ → 案件↑ → 収入↑ · Copilot → ChatGPT → Claude → Claude Code · 周囲の3つの反応",
        "2023〜24 = 毎日新しいモデルが降る祭り · 未明の発表を翌日実務へ · 市場崩壊の予感",
        "3〜4人必要な案件を1人で、しかも同時に2〜3件 · 単価と工数は旧方式のまま → 利益率↑",
        "案件が激減 · 1件に3〜4倍が殺到 · 単価が崩落 · 既存客は残るが新規が止まる",
        "足りないのは開発ではなくマーケティング · 業界も「AI 素材はまだ」と同じ反応 · 自分でやる",
        "AI インフルエンサーのアカウントを複数 · エージェント的に画像・動画を生成 → 投稿 · 「フォローされるか？」→ 次回",
    ],
    "s3_note": "幕の境界（秒）は 0 / 15.7 / 71.3 / 101.4 / 129.0 / 195.1 / 243.5、語節数は文字起こしの区間ごとに集計。",
    "s4_t": "裏切られた公式 —— 計算と現実",
    "s4_p": [
        "議論は一行の公式から始まる。フリーランスは生産性が上がれば案件を多く受け、多くこなせば収入がすぐ増える。2023〜24 年はその通りで、3〜4人必要だった仕事を1人が終え、単価と工数は旧方式のままだったので、差額がそのまま会社の利益になった。",
        "問題は市場側だった。話し手は、有名な外注プラットフォームの案件が目に見えて減り、1件出ても以前の3〜4倍の開発者や会社が殺到し、単価を途方もない水準まで下げる動きも見えたと言う。結果として生産性はボトルネックでなくなり、ボトルネックは「新しい顧客を連れてくるマーケティング」へ移った。",
    ],
    "s4_cap": "左はインタビューで述べた公式、右は同じインタビューで述べた現実。数字はすべて話し手の発言。",
    "formula": ["生産性 ↑", "案件 ↑", "収入 ↑"],
    "reality": ["生産性 ↑↑", "案件 ↓ · 3〜4倍が殺到 · 単価 ↓", "新規客の崖"],
    "turn": "ボトルネックが開発からマーケティングへ",
    "s5_t": "画面の枠 —— インタビューワンショット + 字幕 + ウォーターマーク",
    "s5_p": [
        "画面はほぼ2種類だ。窓際の机で話すワンショットと、合間に差し込まれる資料映像（ロゴアニメ、風景、街、AI インフルエンサーの画像など）。",
        "どちらにも下中央に字幕枠が乗る。黒い角丸枠の中に白文字、1920×1080 で y 895〜955（83〜88%）の範囲。右上には「INTELLI EFFECT..」のウォーターマークが固定。Claude Code のロゴから取った強調色はオレンジ #cd755b。",
    ],
    "s5_cap": "2つの画面枠の再構成。人物はシルエットのみ。字幕枠とウォーターマークの位置はフレーム実測値。",
    "s6_t": "カットのリズム —— 30秒ごとに何カット",
    "s6_p": [
        "4分39秒に80カット。30秒ごとに区切ると安定して6〜10カットが流れ、最後の区間（270〜279秒）だけ2カットに落ちる——「また次の動画で」の予告が長く残るため。",
        "ショット長は1〜3秒が33本（41.2%）、3〜6秒が41本（51.2%）、6秒以上は4本だけ、1秒未満が2本。話し手の発話をほぼ一文単位で切って画面を変える編集で、最長ショット（8.2秒）は 0:58.7 に始まる。",
    ],
    "s6_cap": "上：30秒区間ごとのカット数。下：ショット長の分布。",
    "s7_t": "出典 · 注意",
    "s7_items": [
        ("元の動画", "<a href=\"{u}\" target=\"_blank\" rel=\"noopener\">youtu.be/-AsTNHyZk0U</a> · チャンネル 인텔리이펙트 · 2026.08.07 公開 · 4分39秒。概要欄にサイトへのリンク（agenticworkflows.club、utm 付き）とアフィリエイト開示がある。"),
        ("引用", "インタビューの内容は自動文字起こし（ローカル Whisper、63セグメント）から要約した。話し手の韓国語は圧縮した表現にしている。"),
        ("話し手の主張", "3〜4人必要な案件を1人で、同時に2〜3件、案件に3〜4倍が殺到、単価が崩落 —— いずれも動画内で話し手が述べた値で、本ノートは検証していない。"),
        ("計測", "長さ・解像度・フレームレート・ビットレートは ffprobe、カット数とショット長は自動分解、発話時間と語数はローカル Whisper、色と字幕枠の位置はフレーム画素の実測。"),
        ("権利", "画面の再現はすべて SVG の描き直し。動画ファイル、キャプチャ画像、人物写真は載せていない。権利者の申し出があれば下げる。"),
    ],
    "s7_note": "数値は動画ファイルと文字起こしから。成果の数字は話し手本人の発言として示した。",
    "foot_left": "元の動画",
    "foot_right": "数値は動画ファイルとフレームの実測。非公式の個人ノート。",
    "credit": "解剖・整理：dogebi",
    "svg": {
        "s3": "7幕のタイムライン：フック、フリーランスの公式、祭りと予感、3〜4人から1人、錯覚と崩壊、マーケティングへの転換、AI インフルエンサー。",
        "s4": "左にフリーランスの公式、右に現実を並べた図。",
        "s5": "2つの画面枠：インタビューワンショットと資料映像、字幕枠とウォーターマークの位置。",
        "s6": "30秒区間ごとのカット数とショット長の分布。",
        "s3head": "7幕のタイムライン",
        "s4head": "公式 → 現実",
        "s4a": "話し手の公式", "s4b": "実際に起きたこと",
        "s5head": "画面の枠", "s5a": "インタビューワンショット", "s5b": "資料映像（Bロール）",
        "s5sub": "字幕枠 y 895〜955（83〜88%）", "s5logo": "INTELLI EFFECT..",
        "s6head": "カットのリズム", "s6a": "30秒区間のカット数", "s6b": "ショット長の分布", "wu": "語",
    },
}

FONT = 'font-family="system-ui,-apple-system,Segoe UI,Noto Sans CJK SC,Noto Sans CJK JP,Noto Sans CJK KR,sans-serif"'
MONO = 'font-family="ui-monospace,Consolas,monospace"'


def esc(x):
    return html.escape(str(x))


def _wrap(text, n):
    out, cur = [], ""
    for ch in text:
        cur += ch
        if len(cur) >= n and (ch in " ，,、。)·" or len(cur) >= n + 4):
            out.append(cur)
            cur = ""
    if cur:
        out.append(cur)
    return out or [""]


def mmss(s):
    return f"{int(s // 60)}:{s % 60:04.1f}"


def acts_svg(lang):
    t = T[lang]
    S = t["svg"]
    s = [f'<svg viewBox="0 0 800 470" role="img" aria-label="{esc(S["s3"])}" xmlns="http://www.w3.org/2000/svg" {FONT}>']
    s.append(f'<text x="20" y="26" font-size="15" font-weight="700" fill="var(--ink)">{esc(S["s3head"])}</text>')
    for i, (a, b, w) in enumerate(ACTS):
        y = 40 + i * 60
        dur = b - a
        s.append(f'<rect x="20" y="{y}" width="760" height="52" rx="8" fill="{"var(--paper-2)" if i % 2 == 0 else "var(--card)"}" stroke="var(--rule)" stroke-width="1"/>')
        s.append(f'<text x="36" y="{y + 22}" font-size="11" {MONO} fill="var(--accent)">{mmss(a)}</text>')
        s.append(f'<text x="36" y="{y + 40}" font-size="10.5" {MONO} fill="var(--ink-3)">{dur:.1f}s · {w}{esc(S['wu'])}</text>')
        s.append(f'<text x="150" y="{y + 23}" font-size="13" font-weight="700" fill="var(--ink)">{esc(t["act_names"][i])}</text>')
        s.append(f'<text x="150" y="{y + 41}" font-size="11" fill="var(--ink-2)">{esc(_wrap(t["act_desc"][i], 62)[0])}</text>')
        # duration bar
        bw = dur / 66.1 * 120
        s.append(f'<rect x="{720 - bw:.1f}" y="{y + 16}" width="{bw:.1f}" height="20" rx="3" fill="var(--accent)" opacity="0.85"/>')
    s.append("</svg>")
    return "".join(s)


def formula_svg(lang):
    t = T[lang]
    S = t["svg"]
    s = [f'<svg viewBox="0 0 800 330" role="img" aria-label="{esc(S["s4"])}" xmlns="http://www.w3.org/2000/svg" {FONT}>']
    s.append(f'<text x="20" y="26" font-size="15" font-weight="700" fill="var(--ink)">{esc(S["s4head"])}</text>')
    # left column: what was said
    s.append(f'<text x="20" y="56" font-size="11.5" fill="var(--ink-3)">{esc(S["s4a"])}</text>')
    for i, txt in enumerate(t["formula"]):
        y = 70 + i * 66
        s.append(f'<rect x="20" y="{y}" width="340" height="48" rx="8" fill="var(--card)" stroke="var(--rule)" stroke-width="1.2"/>')
        s.append(f'<text x="190" y="{y + 31}" font-size="15" font-weight="700" text-anchor="middle" fill="var(--ink)">{esc(txt)}</text>')
        if i < 2:
            s.append(f'<path d="M190,{y + 50} l0,12" stroke="var(--accent)" stroke-width="1.6"/>')
            s.append(f'<path d="M186,{y + 60} l4,8 l4,-8 z" fill="var(--accent)"/>')
    # right column: reality
    s.append(f'<text x="440" y="56" font-size="11.5" fill="var(--ink-3)">{esc(S["s4b"])}</text>')
    for i, txt in enumerate(t["reality"]):
        y = 70 + i * 66
        s.append(f'<rect x="440" y="{y}" width="340" height="48" rx="8" fill="var(--paper-2)" stroke="var(--accent)" stroke-width="1.2"/>')
        s.append(f'<text x="610" y="{y + 31}" font-size="13.5" font-weight="700" text-anchor="middle" fill="var(--ink)">{esc(txt)}</text>')
        if i < 2:
            s.append(f'<path d="M610,{y + 50} l0,12" stroke="var(--accent)" stroke-width="1.6"/>')
            s.append(f'<path d="M606,{y + 60} l4,8 l4,-8 z" fill="var(--accent)"/>')
    # bottom band: the bottleneck shift
    s.append('<rect x="20" y="276" width="760" height="38" rx="8" fill="var(--ink)"/>')
    s.append(f'<text x="400" y="300" font-size="13" text-anchor="middle" fill="var(--paper)">{esc(t["turn"])}</text>')
    s.append("</svg>")
    return "".join(s)


def layout_svg(lang):
    t = T[lang]
    S = t["svg"]
    s = [f'<svg viewBox="0 0 800 400" role="img" aria-label="{esc(S["s5"])}" xmlns="http://www.w3.org/2000/svg" {FONT}>']
    s.append(f'<text x="20" y="26" font-size="15" font-weight="700" fill="var(--ink)">{esc(S["s5head"])}</text>')
    # frame A: interview single, 512 wide at 16:9
    s.append(f'<text x="20" y="52" font-size="11.5" fill="var(--ink-3)">{esc(S["s5a"])}</text>')
    s.append('<rect x="20" y="60" width="370" height="208" rx="6" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="1.2"/>')
    # window band
    s.append('<rect x="270" y="60" width="120" height="150" fill="var(--rule)" opacity="0.35"/>')
    # silhouette (no face)
    s.append('<circle cx="140" cy="130" r="26" fill="var(--ink-3)" opacity="0.5"/>')
    s.append('<path d="M84,238 q56,-78 112,0 z" fill="var(--ink-3)" opacity="0.5"/>')
    # subtitle box: y 83..88% of 208
    sy = 60 + 0.83 * 208
    sh = 0.05 * 208
    s.append(f'<rect x="{130}" y="{sy:.1f}" width="150" height="{sh:.1f}" rx="4" fill="#0b0b0b"/>')
    s.append(f'<text x="{20 + 185}" y="{sy + sh * 0.72:.1f}" font-size="9" text-anchor="middle" fill="#ffffff">자막 · subtitle</text>')
    # logo top-right
    s.append(f'<text x="386" y="74" font-size="8.5" text-anchor="end" fill="var(--ink-3)" font-weight="700">{esc(S["s5logo"])}</text>')
    s.append(f'<text x="20" y="288" font-size="10" fill="var(--ink-3)">{esc(S["s5sub"])}</text>')
    # frame B: B-roll
    s.append(f'<text x="420" y="52" font-size="11.5" fill="var(--ink-3)">{esc(S["s5b"])}</text>')
    s.append('<rect x="420" y="60" width="360" height="203" rx="6" fill="#080707" stroke="var(--rule)" stroke-width="1.2"/>')
    s.append('<rect x="444" y="84" width="150" height="18" rx="3" fill="#cd755b" opacity="0.9"/>')
    s.append('<rect x="444" y="112" width="220" height="12" rx="3" fill="#ffffff" opacity="0.6"/>')
    s.append('<rect x="444" y="132" width="180" height="12" rx="3" fill="#ffffff" opacity="0.35"/>')
    sy2 = 60 + 0.83 * 203
    sh2 = 0.05 * 203
    s.append(f'<rect x="{525}" y="{sy2:.1f}" width="150" height="{sh2:.1f}" rx="4" fill="#0b0b0b"/>')
    s.append(f'<text x="{420 + 180}" y="{sy2 + sh2 * 0.72:.1f}" font-size="9" text-anchor="middle" fill="#ffffff">자막 · subtitle</text>')
    s.append(f'<text x="778" y="74" font-size="8.5" text-anchor="end" fill="var(--ink-3)" font-weight="700">{esc(S["s5logo"])}</text>')
    # palette
    pal = [("#cd755b", "accent"), ("#ffffff", "text"), ("#080707", "bg"), ("#787878", "grey")]
    for i, (hexv, label) in enumerate(pal):
        x = 20 + i * 195
        s.append(f'<rect x="{x}" y="312" width="180" height="44" rx="6" fill="{hexv}" stroke="var(--rule)" stroke-width="1"/>')
        s.append(f'<text x="{x + 10}" y="338" font-size="11.5" {MONO} fill="{"var(--paper)" if hexv in ("#080707", "#cd755b", "#787878") else "var(--ink)"}">{hexv}</text>')
        s.append(f'<text x="{x}" y="374" font-size="10.5" fill="var(--ink-3)">{label}</text>')
    s.append("</svg>")
    return "".join(s)


def rhythm_svg(lang):
    t = T[lang]
    S = t["svg"]
    buckets = [10, 9, 6, 9, 9, 9, 7, 10, 9, 2]
    hist = [("0–1", 2), ("1–3", 33), ("3–6", 41), ("6–12", 4)]
    s = [f'<svg viewBox="0 0 800 448" role="img" aria-label="{esc(S["s6"])}" xmlns="http://www.w3.org/2000/svg" {FONT}>']
    s.append(f'<text x="20" y="26" font-size="15" font-weight="700" fill="var(--ink)">{esc(S["s6head"])}</text>')
    s.append(f'<text x="20" y="48" font-size="11.5" fill="var(--ink-3)">{esc(S["s6a"])}</text>')
    x0, y0, w, h = 60, 78, 700, 132
    s.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0 + h}" stroke="var(--rule)"/>')
    s.append(f'<line x1="{x0}" y1="{y0 + h}" x2="{x0 + w}" y2="{y0 + h}" stroke="var(--rule)"/>')
    bw = w / len(buckets)
    for i, v in enumerate(buckets):
        bh = v / 10.0 * h
        x = x0 + i * bw + 10
        s.append(f'<rect x="{x:.1f}" y="{y0 + h - bh:.1f}" width="{bw - 20:.1f}" height="{bh:.1f}" rx="3" fill="var(--accent)" opacity="0.85"/>')
        s.append(f'<text x="{x + (bw - 20) / 2:.1f}" y="{y0 + h - bh - 6:.1f}" font-size="11" text-anchor="middle" fill="var(--ink-2)">{v}</text>')
        s.append(f'<text x="{x + (bw - 20) / 2:.1f}" y="{y0 + h + 16}" font-size="10" text-anchor="middle" fill="var(--ink-3)">{i * 30}s</text>')
    s.append(f'<text x="20" y="286" font-size="11.5" fill="var(--ink-3)">{esc(S["s6b"])}</text>')
    y1 = 300
    maxn = max(n for _, n in hist)
    for i, (label, n) in enumerate(hist):
        x = 60 + i * 175
        bh = n / maxn * 100
        s.append(f'<rect x="{x}" y="{y1 + 100 - bh:.1f}" width="130" height="{bh:.1f}" rx="3" fill="var(--ink-2)" opacity="0.75"/>')
        s.append(f'<text x="{x + 65}" y="{y1 + 100 - bh - 6:.1f}" font-size="11.5" text-anchor="middle" fill="var(--ink)">{n}</text>')
        s.append(f'<text x="{x + 65}" y="{y1 + 118}" font-size="10.5" text-anchor="middle" fill="var(--ink-3)">{label} s</text>')
    s.append("</svg>")
    return "".join(s)


def lang_switch(lang):
    out = ['<span class="langs">']
    for code, label in [("ko", "KO"), ("en", "EN"), ("zh", "中文"), ("ja", "日本語")]:
        href = ("../" if lang != "ko" else "") + ("" if code == "ko" else code + "/")
        cls = ' class="on"' if code == lang else ""
        out.append(f'<a{cls} href="{href}">{label}</a>')
    out.append("</span>")
    return "".join(out)


def page(lang):
    t = T[lang]
    pre = "" if lang == "ko" else "../"
    url = f"https://{OWNER}.github.io/{SLUG}/"
    lang_href = {"ko": "", "en": "en/", "zh": "zh/", "ja": "ja/"}
    toc_label = {"ko": "목차", "en": "INDEX", "zh": "目录", "ja": "目次"}[lang]
    h = ["<!doctype html>", f'<html lang="{lang}">', "<head>",
         '<meta charset="utf-8">', '<meta name="viewport" content="width=device-width, initial-scale=1">',
         f"<title>{esc(t['title'])}</title>",
         f'<meta name="description" content="{esc(t["desc"])}">',
         '<meta name="theme-color" content="#ebf0ed" media="(prefers-color-scheme: light)">',
         '<meta name="theme-color" content="#111b22" media="(prefers-color-scheme: dark)">',
         '<script>(function(){try{var r=document.documentElement;var s=localStorage.getItem(\'theme\');'
         'if(s===\'light\'||s===\'dark\'){r.dataset.theme=s;return;}'
         'var o=!!(window.matchMedia&&window.matchMedia(\'(prefers-color-scheme: dark)\').matches);'
         'r.dataset.theme=o?\'dark\':\'light\';}catch(e){}})();</script>',
         f'<link rel="stylesheet" href="{pre}styles.css">',
         f'<link rel="canonical" href="{url}{lang_href[lang]}">']
    for code in LANGS:
        h.append(f'<link rel="alternate" hreflang="{code}" href="{url}{lang_href[code]}">')
    h.append(f'<link rel="alternate" hreflang="x-default" href="{url}">')
    h += ["</head>", "<body>",
          '<div class="topbar"><div class="wrap">',
          f"<span>{esc(t['kicker'])}</span>",
          '<span class="right"><button class="themebtn" type="button" data-theme-toggle '
          'aria-label="Toggle dark mode"><span class="moon" aria-hidden="true"></span>'
          '<span class="sun" aria-hidden="true"></span></button>' + lang_switch(lang) + "</span>",
          "</div></div>",
          '<header class="wrap"><div class="hero"><div>',
          f'<p class="kicker">{esc(t["kicker"])}</p>',
          f"<h1>{t['h1']}</h1>",
          f'<p class="lede">{esc(t["lede"])}</p>',
          "</div>", '<dl class="hero-meta">']
    for dt, dd in t["meta"]:
        h.append(f"<dt>{esc(dt)}</dt><dd>{dd}</dd>")
    h += ["</dl></div></header>", '<div class="wrap"><div class="shell">',
          f'<aside class="toc"><div class="toc-title">{toc_label}</div>' + "".join(
              f'<a href="#{k}">{esc(v)}</a>' for k, v in zip(
                  ["s1", "s2", "s3", "s4", "s5", "s6", "s7"], t["toc"])) + "</aside>",
          "<main>"]

    h.append('<section id="s1">')
    h.append(f'<h2><span class="num">01</span>{esc(t["s1_t"])}</h2>')
    for p in t["s1_p"]:
        h.append(f"<p>{esc(p)}</p>")
    h.append('<div class="kpis">' + "".join(
        f'<div class="kpi"><span class="v">{esc(v)}</span><span class="k">{esc(k)}</span></div>'
        for v, k in t["kpis"]) + "</div>")
    h.append(f'<p class="note">{esc(t["s1_note"])}</p>')
    h.append("</section>")

    h.append('<section id="s2">')
    h.append(f'<h2><span class="num">02</span>{esc(t["s2_t"])}</h2>')
    for p in t["s2_p"]:
        h.append(f"<p>{esc(p)}</p>")
    heads = {"ko": ["항목", "측정값", "도구"], "en": ["Item", "Measured", "Tool"],
             "zh": ["项目", "实测", "工具"], "ja": ["項目", "実測", "手段"]}[lang]
    h.append("<table><thead><tr>" + "".join(f"<th>{esc(x)}</th>" for x in heads) + "</tr></thead><tbody>")
    for a, b, c in t["s2_rows"]:
        h.append(f'<tr><td>{esc(a)}</td><td>{esc(b)}</td><td class="small">{esc(c)}</td></tr>')
    h.append("</tbody></table>")
    h.append(f'<p class="small">{esc(t["s2_note"])}</p>')
    h.append("</section>")

    h.append('<section id="s3">')
    h.append(f'<h2><span class="num">03</span>{esc(t["s3_t"])}</h2>')
    for p in t["s3_p"]:
        h.append(f"<p>{esc(p)}</p>")
    h.append(f'<div class="chartwrap">{acts_svg(lang)}</div>')
    h.append(f'<p class="note">{esc(t["s3_cap"])}</p>')
    h.append(f'<p class="note">{esc(t["s3_note"])}</p>')
    h.append("</section>")

    h.append('<section id="s4">')
    h.append(f'<h2><span class="num">04</span>{esc(t["s4_t"])}</h2>')
    for p in t["s4_p"]:
        h.append(f"<p>{esc(p)}</p>")
    h.append(f'<div class="chartwrap">{formula_svg(lang)}</div>')
    h.append(f'<p class="note">{esc(t["s4_cap"])}</p>')
    h.append("</section>")

    h.append('<section id="s5">')
    h.append(f'<h2><span class="num">05</span>{esc(t["s5_t"])}</h2>')
    for p in t["s5_p"]:
        h.append(f"<p>{esc(p)}</p>")
    h.append(f'<div class="chartwrap">{layout_svg(lang)}</div>')
    h.append(f'<p class="note">{esc(t["s5_cap"])}</p>')
    h.append("</section>")

    h.append('<section id="s6">')
    h.append(f'<h2><span class="num">06</span>{esc(t["s6_t"])}</h2>')
    for p in t["s6_p"]:
        h.append(f"<p>{esc(p)}</p>")
    h.append(f'<div class="chartwrap">{rhythm_svg(lang)}</div>')
    h.append(f'<p class="note">{esc(t["s6_cap"])}</p>')
    h.append("</section>")

    h.append('<section id="s7">')
    h.append(f'<h2><span class="num">07</span>{esc(t["s7_t"])}</h2>')
    h.append("<dl>")
    for k, v in t["s7_items"]:
        h.append(f"<dt><b>{esc(k)}</b></dt><dd>{v.format(u=SRC_URL)}</dd>")
    h.append("</dl>")
    h.append(f'<p class="note">{esc(t["s7_note"])}</p>')
    h.append("</section>")

    h += ["</main></div></div>",
          "<footer><div class='wrap'>",
          f'<div><span>{esc(t["foot_left"])}</span>: '
          f'<a href="{SRC_URL}" target="_blank" rel="noopener">YouTube · 인텔리이펙트</a><br>'
          f'{esc(t["credit"])} · {DATE}</div>',
          f'<div>{esc(t["foot_right"])}<br>{DATE}</div>',
          "</div></footer>",
          f"<script>window.LANG='{lang}';</script>",
          f'<script src="{pre}theme.js" defer></script>',
          "</body>", "</html>"]
    return "\n".join(h)


def main():
    out = {"ko": ROOT / "index.html", "en": ROOT / "en" / "index.html",
           "zh": ROOT / "zh" / "index.html", "ja": ROOT / "ja" / "index.html"}
    for lang, path in out.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(page(lang), encoding="utf-8")
        print("wrote", path.relative_to(ROOT))


if __name__ == "__main__":
    main()
