#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the 4-locale teardown page for the 5:14 YouTube episode 「혼자 잘 쓰던 AI를 회사 전체가 함께 쓰는 방법」 (인텔리이펙트).

Every visual is an inline <svg> drawn here — no photos, no video stills, no faces.
Run: python3 scripts/build.py
"""
import html
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SLUG = "ai-native-company-1231"
OWNER = "dogebi"
LANGS = ["ko", "en", "zh", "ja"]
DATE = "2026.12.31"
SRC_URL = "https://youtu.be/c4VYMhFGtpA"
PREV_URL = "https://dogebi.github.io/ai-tsunami-1231/"

# chapters: start label, duration (s), eojeol, title (from meta.json)
CH = [
    ("0:00", 8.0, 12, "AI 회사가 돌아본 1년"),
    ("0:08", 18.0, 35, "말도 안 되는 걸 배우고 있는 20대 초반"),
    ("0:26", 25.0, 57, "실력만큼 중요했던 알리는 일"),
    ("0:51", 12.0, 20, "각자의 능력을 펼칠 수 있는 길"),
    ("1:03", 27.0, 44, "AI 회사가 운동과 명상을 강조한 이유"),
    ("1:30", 22.0, 35, "과정이 아니라 결과를 맡기는 방식"),
    ("1:52", 19.0, 47, "2026년에서 아쉬운 부분"),
    ("2:11", 16.0, 35, "2027년에 보여주고 싶은 모습"),
    ("2:27", 20.0, 39, "COS를 가지고 뛰어들 새로운 분야"),
    ("2:47", 30.0, 74, "27년이 어떨지 상상이 안 돼요"),
    ("3:17", 11.0, 14, "AI를 각자의 산업에 녹이는 한 해"),
    ("3:28", 22.0, 50, "2027년에 공개될 우리 팀의 프로덕트"),
    ("3:50", 17.0, 32, "컴퓨터가 어렵던 이사님이 바로 쓴 COS"),
    ("4:07", 18.0, 42, "회사의 자산으로 남는 결과물과 워크플로우"),
    ("4:25", 11.0, 27, "누구나 그 자리에서 같은 업무를"),
    ("4:36", 25.0, 46, "퇴사한 직원에게 연락하지 않는 인수인계"),
    ("5:01", 13.0, 14, "AI 네이티브 회사가 되는 더 수월한 방법"),
]

T = {}

T["ko"] = {
    "title": "혼자 잘 쓰던 AI를 회사 전체가 함께 쓰는 방법 — 5분 14초 팀 회고 해부",
    "desc": "인텔리이펙트 2편 해부. 5분 14초, 122컷(평균 2.57초), 말이 97.0%, 챕터 17개. 팀 회고 인터뷰 + COS 제품 슬라이드로 구성된다. 측정값과 화면 재구성을 SVG로 정리.",
    "kicker": "영상 해부 노트 · YouTube 인텔리이펙트 · 2026.12.31",
    "h1": "한 사람의 AI 사용법을<br>회사 전체의 자산으로 —<br><em>5분 14초, 챕터 17개의 팀 회고</em>",
    "lede": "인텔리이펙트의 두 번째 에피소드. 지난 편(개발 외주 → 마케팅 전환)에 이어, 팀원 여러 명이 2026년을 돌아보고 2027년에 내놓을 COS를 소개한다. 컷은 2.5초마다 튀고, 말이 영상의 97%를 채우며, 후반부는 제품 UI 슬라이드가 화면을 가져간다.",
    "meta": [
        ("원본", "YouTube · 인텔리이펙트<br>「혼자 잘 쓰던 AI를 회사 전체가 함께 쓰는 방법」 (2편)"),
        ("공개", "2026.12.29 · 5분 14초<br>1920×1080 · 30fps (원본 업로드 3840×2160)"),
        ("반응", "조회 2,622 · 좋아요 15 · 댓글 5 (수집 시점) · 구독자 4,060"),
        ("소리", "사람 목소리 + 음악(≈107.7 BPM) · 평균 −19.7 dBFS"),
    ],
    "toc": ["한눈에", "영상 해부", "17챕터", "화면 구성", "제품 슬라이드", "컷 리듬", "출처와 주의"],
    "s1_t": "한눈에",
    "s1_p": [
        "인텔리이펙트의 두 번째 에피소드다. 제목은 「혼자 잘 쓰던 AI를 회사 전체가 함께 쓰는 방법」. 지난 편(4분 39초, 개발 외주 시장 붕괴 → 마케팅 전환)과 달리 이번에는 팀원 여러 명이 각자 나와 2026년을 돌아보고, 2027년에 공개할 제품 COS를 소개한다.",
        "설명란에는 「우리 팀이 잘한다고 하더라도 다른 사람들이 알아줘야 의미가 있다」는 문장이 먼저 오고, 지난 한 해의 변화 — 마케팅 전환, 운동·독서·명상, ‘과정이 아니라 결과를 맡기는’ 업무 방식 — 와 아쉬운 점, 그리고 2027년 계획이 이어진다. 17개 챕터가 타임스탬프와 함께 붙어 있다.",
    ],
    "kpis": [("5분 14초", "313.6초 · 1920×1080 · 30fps"), ("122컷", "평균 2.57초 · 분당 23.3컷"),
             ("97.0%", "말이 차지하는 시간"), ("17개", "설명란 챕터")],
    "s1_note": "수치는 영상 파일 측정값과 자막 판독값이다. 조회·구독 숫자는 수집 시점 기준.",
    "s2_t": "영상 해부",
    "s2_p": [
        "컷이 아주 잘다 — 122컷, 평균 2.57초, 중간값 2.23초. 5분 14초 영상에서 분당 23.3컷으로, 지난 편(80컷·분당 17.2컷)보다 1.35배 빨랐다. 다만 후반 COS 제품 설명 구간(4:25~)에서 컷 수가 눈에 띄게 줄어든다 — 슬라이드가 화면을 오래 잡고 있기 때문이다.",
        "말은 자동 받아쓰기 111구간, 304.6초(97.0%), 623어. 분당 122.7어. 음성 아래에 배경음악이 깔리고(107.7 BPM 추정) 완전 무음은 0.3%뿐이다.",
    ],
    "s2_rows": [
        ("길이", "313.6초 (5:14) · 9,409프레임", "ffprobe"),
        ("화면", "1920×1080 · 30fps (원본 업로드 3840×2160)", "ffprobe"),
        ("코덱 / 비트레이트", "h264 1.95 Mbps + opus 130 kbps · 82.0 MB", "ffprobe"),
        ("컷", "122컷 · 평균 2.57초 · 중간값 2.23초 · 최장 10.9초 · 분당 23.3컷", "자동 분해"),
        ("제작 방식 (참고)", "AI 75% · 코드 16% · 라이브 5% · 3D 2% · 정지 2% (확신도 0.534)", "자동 분류 · 힌트"),
        ("말", "111구간 · 304.6초(97.0%) · 623어 · 분당 122.7어", "로컬 Whisper"),
        ("소리", "음성 + 음악(≈107.7 BPM) · 평균 −19.7 dBFS · 피크 0.0 dBFS · 무음 0.3%", "오디오 분석"),
        ("주요 색", "#5473f6(제품 블루) · #3ab459(저장 배지) · 배경 그라디언트 #b2cef6 → #dadef5", "프레임 픽셀"),
        ("자막 박스", "하단 중앙 x 680~1239 (폭 559px) · y 878~957 (81~89%) · 검은 박스 + 흰 글씨", "프레임 윤곽선"),
        ("워터마크", "상단 우측 「INTELLI EFFECT..」 고정", "프레임 판독"),
    ],
    "s2_note": "자동 분류가 인터뷰 구간을 ‘AI 영상 75%’로 잡는다 — 분해 결과 스스로 ‘플랫폼 재인코딩으로 노이즈 단서가 사라져 45%는 확정 불가’라고 적어 둔 상태다. 그래서 제작 방식 비율은 참고용으로만 두고, 컷 수·길이·말 시간·자막 위치는 직접 잰 값만 쓴다.",
    "s3_t": "17개 챕터 — 시간 · 분량 · 어절",
    "s3_p": [
        "지난 편에는 챕터가 없었는데 이번 편은 설명란에 17개 타임스탬프가 붙어 있다. 가장 긴 챕터는 ‘27년이 어떨지 상상이 안 돼요’(30초, 74어)이고, 가장 짧은 챕터는 ‘AI 회사가 돌아본 1년’(8초)이다.",
        "17개를 다 합치면 313.6초. 30초 안팎으로 잘게 끊은 구조라, 시청자가 어느 지점에서든 원하는 주제로 뛰어들 수 있는 목차형 편집이다.",
    ],
    "s3_cap": "17개 챕터의 시간·길이·어절. 타임스탬프는 설명란 값, 어절 수는 자동 받아쓰기를 구간별로 합산한 값.",
    "s4_t": "화면 구성 — 인터뷰 · 자료 화면 · 제품 슬라이드",
    "s4_p": [
        "화면은 세 가지 틀이 교차한다. 팀원이 각자 말하는 인터뷰 클립, 생활 촬영물 같은 자료 화면(B-roll — 박스 개봉, 책상, 도시 야경 등), 그리고 후반부의 제품 UI 슬라이드다.",
        "모든 틀에 자막 박스가 붙는다 — 하단 중앙, x 680~1239(폭 559px), y 878~957(세로 81~89%). 상단 우측에는 「INTELLI EFFECT..」 워터마크가 고정된다. 강조색은 제품 UI의 블루 #5473f6과 저장 배지의 그린 #3ab459다.",
    ],
    "s4_cap": "세 가지 화면 틀의 재구성. 인물은 실루엣으로만 표시하고, 자막 박스와 워터마크 위치는 프레임에서 잰 값이다.",
    "s5_t": "제품 슬라이드 — COS를 어떻게 보여주는가",
    "s5_p": [
        "후반부 두 장면이 제품 COS를 설명한다. 하나는 네 장의 카드(결괏물 · 워크플로우 · 스킬 · 에이전트)가 서류함에 꽂혀 있고 그 아래 큼직한 ‘INTELLIEFFECT’ 패널과 초록색 ‘저장됨’ 배지가 붙는 슬라이드다. 자막은 「데이터가 영구적으로 남습니다」.",
        "다른 하나는 ‘신입사원’ 카드와 ‘부장님’ 카드를 나란히 놓고 둘 다 같은 견적서를 만드는 슬라이드다 — 견적일 12월 29일, 스킬 브래킷 1,000개, 단가 12,400원, 납기 발주 후 3주, 합계 VAT 포함 13,640,000원, ‘직인’ 표시. 가운데에 ‘=’ 아이콘과 ‘INTELLIEFFECT 견적서 작성 · 끝났어요’ 카드가 놓이고, 자막은 「같은 업무를 처리할 수 있는」.",
    ],
    "s5_cap": "두 제품 슬라이드의 재구성. 카드 문구와 숫자는 화면에 적힌 그대로다.",
    "s6_t": "컷 리듬 — 후반으로 갈수록 느려진다",
    "s6_p": [
        "30초 구간별 컷 수는 앞쪽에서 10~14컷을 유지하다가, 4분 이후(240초~) 7컷, 마지막 구간 6컷으로 떨어진다. 제품 슬라이드가 길게 유지되기 때문이다 — 가장 긴 샷 10.9초는 4:24.9에 시작한다.",
        "샷 길이 분포는 1~3초가 83개(68.0%)로 압도적이고, 3~6초 29개(23.8%), 6초 이상 5개, 1초 미만 5개다. 지난 편(평균 3.49초)보다 훨씬 촘촘한 리듬이다.",
    ],
    "s6_cap": "위: 30초 구간별 컷 수(마지막 구간은 300~314초로 짧다). 아래: 샷 길이 분포.",
    "s7_t": "출처 · 주의",
    "s7_items": [
        ("원본", "<a href=\"{u}\" target=\"_blank\" rel=\"noopener\">youtu.be/c4VYMhFGtpA</a> · 채널 인텔리이펙트 · 2026.12.29 공개 · 5분 14초. 설명란에 사이트 링크와 ‘출연: IntelliEffect 팀 / 제작: IntelliEffect’ 크레딧이 붙는다."),
        ("같은 채널 1편", "지난 편 <a href=\"" + PREV_URL + "\" target=\"_blank\" rel=\"noopener\">「AI 쓰나미에서 살아남기」(4분 39초)</a>도 이 노트에서 따로 해부했다 — 80컷 · 평균 3.49초 · 말 90.7%."),
        ("인용", "인터뷰 내용은 자동 받아쓰기(로컬 Whisper, 111구간)를 바탕으로 요약했다. 제품 화면 문구는 프레임에서 판독했다."),
        ("화자 주장", "‘컴퓨터가 어렵던 이사님이 바로 썼다’, ‘초등학생도 쓸 수 있는 수준’, ‘사용 업체들이 혁신이라 한다’ 등은 모두 영상에서 팀이 말한 내용이며 이 노트가 검증한 값이 아니다."),
        ("측정", "길이·해상도·프레임레이트·비트레이트는 ffprobe, 컷 수와 샷 길이는 자동 분해, 말 시간·어절 수는 로컬 Whisper, 색과 자막 박스 좌표는 프레임 픽셀에서 잰 값이다."),
        ("권리", "화면 재현은 모두 SVG 재구성이다. 영상 파일, 캡처 이미지, 인물 사진은 싣지 않았다. 권리자가 요청하면 내린다."),
    ],
    "s7_note": "수치는 영상 파일과 자막에서 가져왔다. 팀의 주장은 주장으로 표시했다.",
    "foot_left": "원본 영상",
    "foot_right": "측정값은 영상 파일과 프레임에서 직접 잰 값. 비공식 개인 노트.",
    "credit": "영상 해부 · 정리: dogebi",
    "svg": {
        "s3": "17개 챕터의 시간, 길이, 어절 수 막대.",
        "s4": "세 가지 화면 틀: 인터뷰 클립, 자료 화면, 제품 슬라이드. 자막 박스와 워터마크 위치 표시.",
        "s5": "COS 제품 슬라이드 두 장의 재구성: 네 장의 카드와 저장 배지, 신입사원과 부장님의 같은 견적서.",
        "s6": "30초 구간별 컷 수와 샷 길이 분포.",
        "s3head": "17개 챕터",
        "s4head": "화면 틀 세 가지", "s4a": "팀원 인터뷰", "s4b": "자료 화면 (B-roll)", "s4c": "제품 슬라이드",
        "s4sub": "자막 박스 x 680~1239 · y 878~957", "s4logo": "INTELLI EFFECT..", "s4pal": ["제품 블루", "저장 배지", "배경 좌상", "배경 우하"],
        "s5head": "COS 슬라이드", "s5a": "카드 네 장 + 저장", "s5b": "신입사원 = 부장님",
        "s6head": "컷 리듬", "s6a": "30초 구간별 컷 수", "s6b": "샷 길이 분포", "wu": "어절",
    },
}

T["en"] = {
    "title": "How a team makes company-wide AI out of one person's habit — a 5m14s retrospective, torn down",
    "desc": "Teardown of 인텔리이펙트 episode 2: 5m14s, 122 cuts (mean 2.57s), speech 97.0%, 17 chapters. Team retrospective interview plus the COS product slides, with measured numbers and SVG redraws.",
    "kicker": "Video teardown note · YouTube 인텔리이펙트 · 2026.12.31",
    "h1": "From one person's AI habit<br>to a company-wide asset —<br><em>5m14s and 17 chapters of a team retrospective</em>",
    "lede": "Episode two of 인텔리이펙트. After the last one (outsourcing collapse → pivot to marketing), several team members look back on 2026 and introduce COS, shipping in 2027. Cuts land every 2.5 seconds, speech fills 97% of the runtime, and the closing stretch belongs to product-UI slides.",
    "meta": [
        ("Source", "YouTube · 인텔리이펙트<br>「혼자 잘 쓰던 AI를 회사 전체가 함께 쓰는 방법」 (episode 2)"),
        ("Posted", "2026.12.29 · 5m14s<br>1920×1080 · 30fps (uploaded at 3840×2160)"),
        ("Reach", "2,622 views · 15 likes · 5 comments (at capture) · 4,060 subscribers"),
        ("Audio", "voice + music (≈107.7 BPM) · mean −19.7 dBFS"),
    ],
    "toc": ["At a glance", "Anatomy", "Seventeen chapters", "On screen", "Product slides", "Cut rhythm", "Sources & caveats"],
    "s1_t": "At a glance",
    "s1_p": [
        "Episode two of 인텔리이펙트. The title reads 「혼자 잘 쓰던 AI를 회사 전체가 함께 쓰는 방법」 ('how to turn AI one person used well into something the whole company uses'). Unlike the first episode (outsourcing market collapse → pivot to marketing), several team members each step up to look back on 2026 and introduce COS, the product they will open in 2027.",
        "The description opens with a line about how it only means something if other people notice what the team does, then walks through the year's changes — the pivot to marketing, exercise, reading and meditation, and handing over outcomes instead of process — the regrets, and the 2027 plan. Seventeen chapters are listed with timestamps.",
    ],
    "kpis": [("5m 14s", "313.6 s · 1920×1080 · 30fps"), ("122 cuts", "mean 2.57 s · 23.3 cuts/min"),
             ("97.0%", "of runtime is speech"), ("17", "chapters in the description")],
    "s1_note": "Numbers are measured from the video file or read off frames. Reach figures are as captured.",
    "s2_t": "Anatomy",
    "s2_p": [
        "The cuts are very dense — 122 cuts, mean 2.57 s, median 2.23 s. Over 5m14s that is 23.3 cuts per minute, 1.35× faster than the previous episode (80 cuts, 17.2/min). The product section from 4:25 slows down visibly because the slides hold the screen.",
        "Local Whisper gives 111 segments, 304.6 s (97.0%) and 623 words — 122.7 words per minute. A music bed sits under the voice (estimated 107.7 BPM) and complete silence is only 0.3%.",
    ],
    "s2_rows": [
        ("Length", "313.6 s (5:14) · 9,409 frames", "ffprobe"),
        ("Frame", "1920×1080 · 30fps (uploaded at 3840×2160)", "ffprobe"),
        ("Codec / bitrate", "h264 1.95 Mbps + opus 130 kbps · 82.0 MB", "ffprobe"),
        ("Cuts", "122 · mean 2.57 s · median 2.23 s · longest 10.9 s · 23.3/min", "auto breakdown"),
        ("Production (hint)", "AI 75% · code 16% · live 5% · 3D 2% · still 2% (confidence 0.534)", "classifier · hint only"),
        ("Speech", "111 segments · 304.6 s (97.0%) · 623 words · 122.7/min", "local Whisper"),
        ("Audio", "voice + music (≈107.7 BPM) · mean −19.7 dBFS · peak 0.0 dBFS · silence 0.3%", "audio analysis"),
        ("Key colours", "#5473f6 (product blue) · #3ab459 (saved badge) · gradient #b2cef6 → #dadef5", "frame pixels"),
        ("Subtitle box", "bottom centre, x 680–1239 (559 px wide) · y 878–957 (81–89%) · black box, white text", "frame edges"),
        ("Watermark", "top-right 「INTELLI EFFECT..」 fixed", "frame read"),
    ],
    "s2_note": "The classifier labels the interview stretch 'AI video 75%' — its own output says platform re-encoding erased the noise cues and 45% of the duration cannot be settled without a VLM or a human look. So the production mix is a hint only; cuts, length, speech time and subtitle position are measured.",
    "s3_t": "The 17 chapters — time, length, word count",
    "s3_p": [
        "The first episode had no chapters; this one lists 17 timestamps in the description. The longest is ‘27년이 어떨지 상상이 안 돼요’ (30 s, 74 words) and the shortest is the opening ‘AI 회사가 돌아본 1년’ (8 s).",
        "The 17 add up to 313.6 s. Each runs about half a minute, so a viewer can jump to any topic — a chapter-menu edit.",
    ],
    "s3_cap": "Time, length and word count for the 17 chapters. Timestamps come from the description; word counts are summed per chapter from the transcript.",
    "s4_t": "On screen — interview, B-roll, product slide",
    "s4_p": [
        "Three layouts rotate: a team member speaking to camera, B-roll of daily work (unboxing, desk, night city), and the product-UI slides in the closing stretch.",
        "All three carry the same subtitle box at bottom centre — x 680–1239 (559 px wide), y 878–957 (81–89% of height). The top-right corner holds a fixed 「INTELLI EFFECT..」 watermark. Accents come from the product UI: blue #5473f6 and the green saved badge #3ab459.",
    ],
    "s4_cap": "Reconstruction of the three layouts. The person is a silhouette only; subtitle box and watermark positions are measured on frames.",
    "s5_t": "Product slides — how COS is shown",
    "s5_p": [
        "Two closing slides explain COS. One stacks four cards — 결괏물 (output), 워크플로우 (workflow), 스킬 (skill), 에이전트 (agent) — in a tray above a large INTELLIEFFECT panel with a green ‘저장됨’ (saved) badge. Subtitle: 「데이터가 영구적으로 남습니다」 (‘the data stays permanently’).",
        "The other puts a ‘신입사원’ (new hire) card beside a ‘부장님’ (manager) card and has both produce the same quote — dated 12월 29일, skill bracket 1,000, unit price 12,400원, delivery three weeks after order, total 13,640,000원 incl. VAT, with a red ‘직인’ stamp. In the middle an ‘=’ icon and a card reading ‘INTELLIEFFECT 견적서 작성 · 끝났어요’. Subtitle: 「같은 업무를 처리할 수 있는」.",
    ],
    "s5_cap": "Reconstruction of the two product slides. Card labels and numbers are exactly as on screen.",
    "s6_t": "Cut rhythm — it slows down near the end",
    "s6_p": [
        "Cuts per 30-second bucket hold at 10–14 through the front, then fall to 7 and 6 after the 4-minute mark, because the product slides stay up. The longest shot — 10.9 s — starts at 4:24.9.",
        "Shot lengths: 83 shots of 1–3 s (68.0%), 29 of 3–6 s (23.8%), five of 6 s or more, five under a second. Denser than the first episode's 3.49 s mean.",
    ],
    "s6_cap": "Top: cuts per 30-second bucket (the last bucket is only 300–314 s). Bottom: shot-length distribution.",
    "s7_t": "Sources · caveats",
    "s7_items": [
        ("Source", "<a href=\"{u}\" target=\"_blank\" rel=\"noopener\">youtu.be/c4VYMhFGtpA</a> · channel 인텔리이펙트 · posted 2026.12.29 · 5m14s. The description carries a site link and credits ‘출연: IntelliEffect 팀 / 제작: IntelliEffect’."),
        ("Same channel, episode 1", "The earlier episode <a href=\"" + PREV_URL + "\" target=\"_blank\" rel=\"noopener\">「AI 쓰나미에서 살아남기」(4m39s)</a> has its own teardown — 80 cuts · mean 3.49 s · speech 90.7%."),
        ("Quotation", "The interview is summarised from the automatic transcript (local Whisper, 111 segments). Product-screen copy is read off the frames."),
        ("Team's claims", "That a director who struggled with computers used COS straight away, that it is simple enough for primary-school children, that client companies call it innovative — all said by the team in the video and not verified by this note."),
        ("Measurement", "Length, frame size, frame rate and bitrate from ffprobe; cut count and shot lengths from the automatic breakdown; speech time and word count from local Whisper; colours and subtitle box coordinates measured on frame pixels."),
        ("Rights", "Every redraw is an SVG reconstruction. The video file, captured stills and any person's photo are not reproduced. The page comes down on the rights holder's request."),
    ],
    "s7_note": "Figures come from the video file and transcript. The team's claims are flagged as claims.",
    "foot_left": "Source video",
    "foot_right": "Figures measured from the video file and frames. An unofficial personal note.",
    "credit": "Teardown: dogebi",
    "svg": {
        "s3": "The 17 chapters as bars of time, length and word count.",
        "s4": "Three layouts: interview clip, B-roll, product slide, with subtitle box and watermark positions.",
        "s5": "Two COS product slides redrawn: four cards with a saved badge, and the new-hire = manager quote.",
        "s6": "Cuts per 30-second bucket and shot-length distribution.",
        "s3head": "17 chapters",
        "s4head": "Three layouts", "s4a": "Team interview", "s4b": "B-roll", "s4c": "Product slide",
        "s4sub": "subtitle box x 680–1239 · y 878–957", "s4logo": "INTELLI EFFECT..", "s4pal": ["product blue", "saved badge", "background top-left", "background bottom-right"],
        "s5head": "COS slides", "s5a": "four cards + saved", "s5b": "new hire = manager",
        "s6head": "Cut rhythm", "s6a": "cuts per 30 s", "s6b": "shot length distribution", "wu": "w",
    },
}

T["zh"] = {
    "title": "把一个人用熟的 AI 变成全公司一起用的方法 —— 5 分 14 秒团队回顾拆解",
    "desc": "인텔리이펙트 第 2 集拆解：5 分 14 秒，122 个镜头（平均 2.57 秒），说话占 97.0%，17 个章节。团队回顾访谈 + COS 产品幻灯片，附实测数值与 SVG 重绘。",
    "kicker": "视频拆解笔记 · YouTube 인텔리이펙트 · 2026.12.31",
    "h1": "把一个人的 AI 用法<br>变成全公司的资产 ——<br><em>5 分 14 秒、17 章的团队回顾</em>",
    "lede": "인텔리이펙트 第二集。上一集讲外包市场崩塌转向营销，这一集由多位成员回顾 2026 年，并介绍 2027 年将公开的产品 COS。镜头平均 2.5 秒切一次，说话占片长 97%，后段交给产品界面幻灯片。",
    "meta": [
        ("出处", "YouTube · 인텔리이펙트<br>「혼자 잘 쓰던 AI를 회사 전체가 함께 쓰는 방법」（第 2 集）"),
        ("发布", "2026.12.29 · 5 分 14 秒<br>1920×1080 · 30fps（原始上传 3840×2160）"),
        ("互动", "查看 2,622 · 喜欢 15 · 评论 5（采集时）· 订阅 4,060"),
        ("声音", "人声 + 音乐（≈107.7 BPM）· 平均 −19.7 dBFS"),
    ],
    "toc": ["一览", "视频解剖", "17 个章节", "画面构成", "产品幻灯片", "剪辑节奏", "来源与注意"],
    "s1_t": "一览",
    "s1_p": [
        "인텔리이펙트 的第二集，标题「혼자 잘 쓰던 AI를 회사 전체가 함께 쓰는 방법」（把一个人用熟的 AI 变成全公司一起用的方法）。与第一集（外包市场崩塌→转向营销）不同，这次是多位成员分别出镜回顾 2026 年，并介绍 2027 年将公开的产品 COS。",
        "简介开头写“就算我们做得好，也要别人认可才有意义”，接着讲这一年的变化——转向营销、运动·阅读·冥想、把“交结果而不是交过程”作为工作方式——还有遗憾和 2027 年计划，并附 17 个章节时间戳。",
    ],
    "kpis": [("5 分 14 秒", "313.6 秒 · 1920×1080 · 30fps"), ("122 个镜头", "平均 2.57 秒 · 每分钟 23.3"),
             ("97.0%", "说话占时长"), ("17 个", "简介章节")],
    "s1_note": "数值来自视频文件实测与画面判读。互动数字为采集时点。",
    "s2_t": "视频解剖",
    "s2_p": [
        "剪辑非常碎——122 个镜头，平均 2.57 秒，中位 2.23 秒。5 分 14 秒里每分钟 23.3 个镜头，比第一集（80 个、每分钟 17.2）快 1.35 倍。不过后半段 COS 产品介绍（4:25~）镜头数明显下降，因为幻灯片长时间停留。",
        "本地 Whisper 识别出 111 段、304.6 秒（97.0%）、623 个词，每分钟 122.7 词。人声下有背景音乐（估计 107.7 BPM），完全静音只占 0.3%。",
    ],
    "s2_rows": [
        ("时长", "313.6 秒（5:14）· 9,409 帧", "ffprobe"),
        ("画面", "1920×1080 · 30fps（原始上传 3840×2160）", "ffprobe"),
        ("编码 / 码率", "h264 1.95 Mbps + opus 130 kbps · 82.0 MB", "ffprobe"),
        ("镜头", "122 · 平均 2.57 秒 · 中位 2.23 秒 · 最长 10.9 秒 · 每分钟 23.3", "自动分解"),
        ("制作方式（参考）", "AI 75% · 代码 16% · 实拍 5% · 3D 2% · 静止 2%（置信度 0.534）", "自动分类 · 仅提示"),
        ("说话", "111 段 · 304.6 秒（97.0%）· 623 词 · 每分钟 122.7", "本地 Whisper"),
        ("声音", "人声 + 音乐（≈107.7 BPM）· 平均 −19.7 dBFS · 峰值 0.0 dBFS · 静音 0.3%", "音频分析"),
        ("主要颜色", "#5473f6（产品蓝）· #3ab459（保存标记）· 渐变 #b2cef6 → #dadef5", "帧像素"),
        ("字幕框", "底部中央 x 680~1239（宽 559px）· y 878~957（81~89%）· 黑框白字", "帧轮廓检测"),
        ("水印", "右上角固定在「INTELLI EFFECT..」", "帧判读"),
    ],
    "s2_note": "自动分类把访谈段判成“AI 视频 75%”——分解结果自己写明“平台转码抹掉噪声线索，45% 的时长需 VLM 或人眼确认”。所以制作方式比例只作参考；镜头数、时长、说话时间、字幕位置都是直接实测。",
    "s3_t": "17 个章节——时间 · 长度 · 词数",
    "s3_p": [
        "第一集没有章节，这一集简介里列了 17 个时间戳。最长的是「27년이 어떨지 상상이 안 돼요」（30 秒、74 词），最短的是开头「AI 회사가 돌아본 1년」（8 秒）。",
        "17 章合计 313.6 秒。每章约半分钟，观众可以从任一点进入主题——典型的目录式剪辑。",
    ],
    "s3_cap": "17 个章节的时间、长度与词数。时间戳取自简介，词数按章汇总字幕。",
    "s4_t": "画面构成——访谈 · 资料画面 · 产品幻灯片",
    "s4_p": [
        "画面在三种版式间切换：成员各自说话的访谈片段、日常工作类资料画面（开箱、书桌、城市夜景）、以及后段的产品界面幻灯片。",
        "三种版式都用同一个字幕框——底部中央，x 680~1239（宽 559px），y 878~957（占高度 81~89%）。右上角固定「INTELLI EFFECT..」水印。强调色来自产品界面：蓝 #5473f6 与保存标记的绿 #3ab459。",
    ],
    "s4_cap": "三种版式的重绘。人物只画剪影；字幕框与水印位置是帧上的实测值。",
    "s5_t": "产品幻灯片——COS 怎么被展示",
    "s5_p": [
        "结尾两张幻灯片在讲 COS。一张是四张卡片（결괏물 成果 · 워크플로우 工作流 · 스킬 技能 · 에이전트 智能体）插在托盘里，下面是巨大的 INTELLIEFFECT 面板和绿色的「저장됨」（已保存）标记。字幕是「데이터가 영구적으로 남습니다」。",
        "另一张把「신입사원」（新员工）与「부장님」（部长）卡片并排，两人做出同一份报价单——日期 12월 29일、技能括号 1,000 个、单价 12,400 韩元、交付 下单后 3 周、合计 含税 13,640,000 韩元，带红色「직인」印章。中间是「=」图标和「INTELLIEFFECT 견적서 작성 · 끝났어요」卡片，字幕是「같은 업무를 처리할 수 있는」。",
    ],
    "s5_cap": "两张产品幻灯片的重绘。卡片文案与数字与画面完全一致。",
    "s6_t": "剪辑节奏——越到后面越慢",
    "s6_p": [
        "每 30 秒的镜头数在前段维持 10~14 个，4 分钟之后（240 秒~）降到 7 个，最后一段 6 个，因为产品幻灯片停留较久——最长镜头 10.9 秒起于 4:24.9。",
        "镜头长度：1~3 秒 83 个（68.0%），3~6 秒 29 个（23.8%），6 秒以上 5 个，1 秒以下 5 个。比第一集（平均 3.49 秒）节奏紧得多。",
    ],
    "s6_cap": "上：每 30 秒区间的镜头数（最后一段仅 300~314 秒）。下：镜头长度分布。",
    "s7_t": "来源 · 注意",
    "s7_items": [
        ("原视频", "<a href=\"{u}\" target=\"_blank\" rel=\"noopener\">youtu.be/c4VYMhFGtpA</a> · 频道 인텔리이펙트 · 2026.12.29 发布 · 5 分 14 秒。简介附站点链接与「출연: IntelliEffect 팀 / 제작: IntelliEffect」署名。"),
        ("同频道第 1 集", "上一集 <a href=\"" + PREV_URL + "\" target=\"_blank\" rel=\"noopener\">「AI 쓰나미에서 살아남기」（4 分 39 秒）</a> 也有单独拆解——80 个镜头 · 平均 3.49 秒 · 说话 90.7%。"),
        ("引用", "访谈内容依据自动字幕（本地 Whisper，111 段）摘写。产品画面文案从帧中判读。"),
        ("团队主张", "“不懂电脑的理事一装上就用”、“小学生也能用的水平”、“使用中的企业说是创新”——这些都是片中团队自己说的，本笔记未做验证。"),
        ("测量", "时长、分辨率、帧率、码率来自 ffprobe；镜头数与镜头长度来自自动分解；说话时间与词数来自本地 Whisper；颜色与字幕框坐标在帧像素上实测。"),
        ("权利", "画面重绘全部为 SVG 重绘。未收录视频文件、截图与人物照片。权利人提出即撤下本页。"),
    ],
    "s7_note": "数值取自视频文件与字幕；团队的说法标注为说法。",
    "foot_left": "原视频",
    "foot_right": "数值取自视频文件与帧的直接测量。非官方个人笔记。",
    "credit": "拆解整理：dogebi",
    "svg": {
        "s3": "17 个章节的时间、长度与词数条形图。",
        "s4": "三种画面版式：访谈片段、资料画面、产品幻灯片，含字幕框与水印位置。",
        "s5": "两张 COS 幻灯片重绘：四张卡片与保存标记、新员工与部长的同一份报价单。",
        "s6": "每 30 秒镜头数与镜头长度分布。",
        "s3head": "17 个章节",
        "s4head": "三种画面版式", "s4a": "团队访谈", "s4b": "资料画面（B-roll）", "s4c": "产品幻灯片",
        "s4sub": "字幕框 x 680~1239 · y 878~957", "s4logo": "INTELLI EFFECT..", "s4pal": ["产品蓝", "保存标记", "背景 左上", "背景 右下"],
        "s5head": "COS 幻灯片", "s5a": "四张卡片 + 保存", "s5b": "新员工 = 部长",
        "s6head": "剪辑节奏", "s6a": "每 30 秒镜头数", "s6b": "镜头长度分布", "wu": "词",
    },
}

T["ja"] = {
    "title": "一人の AI 活用を全社の資産に変える方法 —— 5分14秒のチーム振り返りを解剖",
    "desc": "인텔리이펙트 第2話を解剖：5分14秒、122カット（平均2.57秒）、発話97.0%、17チャプター。チームの振り返りインタビューと COS の製品スライド。実測値と SVG 再構成。",
    "kicker": "動画解剖ノート · YouTube 인텔리이펙트 · 2026.12.31",
    "h1": "一人の AI 使い方を<br>会社全体の資産に ——<br><em>5分14秒・17チャプターの振り返り</em>",
    "lede": "인텔리이펙트 の第2話。前回（外注市場の崩壊 → マーケティングへ転換）に続き、複数のメンバーが 2026 年を振り返り、2027 年に公開する製品 COS を紹介する。カットは2.5秒ごとに入り、発話が尺の97%を占め、終盤は製品 UI のスライドが画面を取る。",
    "meta": [
        ("出典", "YouTube · 인텔리이펙트<br>「혼자 잘 쓰던 AI를 회사 전체가 함께 쓰는 방법」（第2話）"),
        ("公開", "2026.12.29 · 5分14秒<br>1920×1080 · 30fps（元のアップロードは 3840×2160）"),
        ("反応", "表示 2,622 · いいね 15 · コメント 5（取得時点）· 登録者 4,060"),
        ("音声", "人の声 + 音楽（≈107.7 BPM）· 平均 −19.7 dBFS"),
    ],
    "toc": ["一目で", "動画の解剖", "17チャプター", "画面の構成", "製品スライド", "カットのリズム", "出典と注意"],
    "s1_t": "一目で",
    "s1_p": [
        "인텔리이펙트 の第2話。タイトルは「혼자 잘 쓰던 AI를 회사 전체가 함께 쓰는 방법」（一人でうまく使っていた AI を会社全体で使う方法）。前回（開発外注市場の崩壊 → マーケティングへ転換）と違い、今回は複数のメンバーがそれぞれ出て 2026 年を振り返り、2027 年に公開する製品 COS を紹介する。",
        "概要欄は「チームが上手でも他の人に認められてこそ意味がある」という一文から始まり、この一年の変化——マーケティングへの転換、運動・読書・瞑想、「過程ではなく結果を任せる」働き方——と反省、2027 年の計画が続く。17 のチャプターがタイムスタンプ付きで並ぶ。",
    ],
    "kpis": [("5分14秒", "313.6 秒 · 1920×1080 · 30fps"), ("122カット", "平均 2.57 秒 · 毎分 23.3"),
             ("97.0%", "発話が占める時間"), ("17", "概要欄のチャプター")],
    "s1_note": "数値は動画ファイルの実測と画面の判読。反応の数字は取得時点。",
    "s2_t": "動画の解剖",
    "s2_p": [
        "カットが非常に細かい——122カット、平均2.57秒、中央値2.23秒。5分14秒で毎分23.3カット、前回（80カット・毎分17.2）の1.35倍だ。ただし後半の COS 製品説明（4:25〜）ではスライドが長く残るためカットが減る。",
        "ローカル Whisper は111セグメント、発話304.6秒（97.0%）、623語、毎分122.7語。声の下に音楽が入り（推定107.7 BPM）、完全な無音は0.3%だけ。",
    ],
    "s2_rows": [
        ("長さ", "313.6 秒（5:14）· 9,409 フレーム", "ffprobe"),
        ("画面", "1920×1080 · 30fps（元のアップロードは 3840×2160）", "ffprobe"),
        ("コーデック / ビットレート", "h264 1.95 Mbps + opus 130 kbps · 82.0 MB", "ffprobe"),
        ("カット", "122 · 平均 2.57 秒 · 中央値 2.23 秒 · 最長 10.9 秒 · 毎分 23.3", "自動分解"),
        ("制作方式（参考）", "AI 75% · コード 16% · 実写 5% · 3D 2% · 静止 2%（確信度 0.534）", "自動分類 · ヒント"),
        ("発話", "111 セグメント · 304.6 秒（97.0%）· 623 語 · 毎分 122.7", "ローカル Whisper"),
        ("音声", "人の声 + 音楽（≈107.7 BPM）· 平均 −19.7 dBFS · ピーク 0.0 dBFS · 無音 0.3%", "音声解析"),
        ("主な色", "#5473f6（製品ブルー）· #3ab459（保存バッジ）· グラデーション #b2cef6 → #dadef5", "フレーム画素"),
        ("字幕枠", "下中央 x 680〜1239（幅 559px）· y 878〜957（81〜89%）· 黒枠 + 白文字", "フレーム輪郭"),
        ("ウォーターマーク", "右上に「INTELLI EFFECT..」固定", "フレーム判読"),
    ],
    "s2_note": "自動分類はインタビュー区間を「AI 動画 75%」と判定する——分解結果自身が「再エンコードでノイズの手がかりが消え、45% は VLM か人の目が要る」と記している。制作方式の比率は参考に留め、カット数・長さ・発話時間・字幕位置は実測値を使う。",
    "s3_t": "17チャプター —— 時間・長さ・語節数",
    "s3_p": [
        "前回はチャプターがなかったが、今回は概要欄に17のタイムスタンプがある。最長は「27년이 어떨지 상상이 안 돼요」（30秒、74語）、最短は冒頭の「AI 회사가 돌아본 1년」（8秒）。",
        "17章の合計が 313.6 秒。1章あたり30秒前後で区切られており、どこからでも興味の主題へ飛べる目次型の編集だ。",
    ],
    "s3_cap": "17チャプターの時間・長さ・語節数。タイムスタンプは概要欄、語節数は文字起こしを章ごとに集計。",
    "s4_t": "画面の構成 —— インタビュー・Bロール・製品スライド",
    "s4_p": [
        "画面は3つの枠が入れ替わる。メンバーがそれぞれ話すインタビュー、日常の資料映像（開封、机、夜の街）、そして終盤の製品 UI スライド。",
        "どの枠にも同じ字幕枠が乗る——下中央、x 680〜1239（幅559px）、y 878〜957（高さの81〜89%）。右上には「INTELLI EFFECT..」のウォーターマークが固定。強調色は製品 UI のブルー #5473f6 と保存バッジのグリーン #3ab459。",
    ],
    "s4_cap": "3つの画面枠の再構成。人物はシルエットのみ。字幕枠とウォーターマークの位置はフレーム実測値。",
    "s5_t": "製品スライド —— COS の見せ方",
    "s5_p": [
        "終盤の2枚が COS を説明する。1枚は4枚のカード（결괏물 成果物・워크플로우 ワークフロー・스킬 スキル・에이전트 エージェント）がトレイに並び、その下に大きな INTELLIEFFECT パネルと緑の「저장됨」（保存済み）バッジが付く。字幕は「데이터가 영구적으로 남습니다」。",
        "もう1枚は「신입사원」（新入社員）と「부장님」（部長）のカードを並べ、二人が同じ見積書を作る——日付 12월 29일、スキルブラケット 1,000個、単価 12,400원、納期 発注後3週間、合計 税込 13,640,000원、赤い「직인」印。中央に「=」アイコンと「INTELLIEFFECT 견적서 작성 · 끝났어요」のカード、字幕は「같은 업무를 처리할 수 있는」。",
    ],
    "s5_cap": "製品スライド2枚の再構成。カードの文言と数字は画面のまま。",
    "s6_t": "カットのリズム —— 終盤ほど遅くなる",
    "s6_p": [
        "30秒区間のカット数は前半 10〜14 で推移し、4分以降（240秒〜）は7、最後の区間は6に落ちる。製品スライドが長く残るためだ——最長ショット10.9秒は 4:24.9 に始まる。",
        "ショット長は1〜3秒が83本（68.0%）、3〜6秒が29本（23.8%）、6秒以上が5本、1秒未満が5本。前回（平均3.49秒）よりかなり細かいリズム。",
    ],
    "s6_cap": "上：30秒区間のカット数（最後の区間は 300〜314 秒）。下：ショット長の分布。",
    "s7_t": "出典 · 注意",
    "s7_items": [
        ("元の動画", "<a href=\"{u}\" target=\"_blank\" rel=\"noopener\">youtu.be/c4VYMhFGtpA</a> · チャンネル 인텔리이펙트 · 2026.12.29 公開 · 5分14秒。概要欄にサイトリンクと「출연: IntelliEffect 팀 / 제작: IntelliEffect」のクレジット。"),
        ("同チャンネル第1話", "前回 <a href=\"" + PREV_URL + "\" target=\"_blank\" rel=\"noopener\">「AI 쓰나미에서 살아남기」（4分39秒）</a> も別に解剖している——80カット · 平均3.49秒 · 発話90.7%。"),
        ("引用", "インタビューは自動文字起こし（ローカル Whisper、111セグメント）から要約。製品画面の文言はフレームからの判読。"),
        ("チームの主張", "「PC が苦手だった理事がすぐ使えた」「小学生でも使える水準」「利用中の企業が革新的だと言う」——いずれも動画内でチームが述べた内容で、本ノートは検証していない。"),
        ("計測", "長さ・解像度・フレームレート・ビットレートは ffprobe、カット数とショット長は自動分解、発話時間と語数はローカル Whisper、色と字幕枠の座標はフレーム画素の実測。"),
        ("権利", "画面の再現はすべて SVG の描き直し。動画ファイル、キャプチャ画像、人物写真は載せていない。権利者の申し出があれば下げる。"),
    ],
    "s7_note": "数値は動画ファイルと文字起こしから。チームの主張は主張として示した。",
    "foot_left": "元の動画",
    "foot_right": "数値は動画ファイルとフレームの実測。非公式の個人ノート。",
    "credit": "解剖・整理：dogebi",
    "svg": {
        "s3": "17チャプターの時間・長さ・語節数の棒。",
        "s4": "3つの画面枠：インタビュー、Bロール、製品スライド。字幕枠とウォーターマークの位置。",
        "s5": "COS の製品スライド2枚の再構成：4枚のカードと保存バッジ、新入社員と部長の同じ見積書。",
        "s6": "30秒区間のカット数とショット長の分布。",
        "s3head": "17チャプター",
        "s4head": "画面枠3つ", "s4a": "チームインタビュー", "s4b": "資料映像（Bロール）", "s4c": "製品スライド",
        "s4sub": "字幕枠 x 680〜1239 · y 878〜957", "s4logo": "INTELLI EFFECT..", "s4pal": ["製品ブルー", "保存バッジ", "背景 左上", "背景 右下"],
        "s5head": "COS スライド", "s5a": "カード4枚 + 保存", "s5b": "新入社員 = 部長",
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


def chapters_svg(lang):
    t = T[lang]
    S = t["svg"]
    s = [f'<svg viewBox="0 0 800 520" role="img" aria-label="{esc(S["s3"])}" xmlns="http://www.w3.org/2000/svg" {FONT}>']
    s.append(f'<text x="20" y="24" font-size="14" font-weight="700" fill="var(--ink)">{esc(S["s3head"])}</text>')
    y0 = 36
    for i, (st, dur, w, title) in enumerate(CH):
        y = y0 + i * 28
        s.append(f'<text x="20" y="{y + 16}" font-size="10.5" {MONO} fill="var(--accent)">{st}</text>')
        s.append(f'<text x="62" y="{y + 16}" font-size="11" fill="var(--ink)">{esc(title)}</text>')
        bw = dur / 30.0 * 130
        s.append(f'<rect x="330" y="{y + 4}" width="{bw:.1f}" height="12" rx="2" fill="var(--accent)" opacity="0.8"/>')
        s.append(f'<text x="470" y="{y + 15}" font-size="10" {MONO} fill="var(--ink-3)">{dur:.0f}s</text>')
        s.append(f'<text x="520" y="{y + 15}" font-size="10" {MONO} fill="var(--ink-3)">{w}{esc(S["wu"])}</text>')
    s.append("</svg>")
    return "".join(s)


def layouts_svg(lang):
    t = T[lang]
    S = t["svg"]
    s = [f'<svg viewBox="0 0 800 360" role="img" aria-label="{esc(S["s4"])}" xmlns="http://www.w3.org/2000/svg" {FONT}>']
    s.append(f'<text x="20" y="24" font-size="14" font-weight="700" fill="var(--ink)">{esc(S["s4head"])}</text>')
    labels = [S["s4a"], S["s4b"], S["s4c"]]
    for i in range(3):
        x = 20 + i * 258
        s.append(f'<text x="{x}" y="48" font-size="11" fill="var(--ink-3)">{esc(labels[i])}</text>')
        s.append(f'<rect x="{x}" y="56" width="240" height="135" rx="6" fill="{"var(--paper-2)" if i != 2 else "#e9eefc"}" stroke="var(--rule)" stroke-width="1.2"/>')
        # subtitle box: y 81-89% of 135
        sy = 56 + 0.81 * 135
        sh = 0.08 * 135
        s.append(f'<rect x="{x + 40}" y="{sy:.1f}" width="160" height="{sh:.1f}" rx="4" fill="#101010"/>')
        s.append(f'<text x="{x + 120}" y="{sy + sh * 0.75:.1f}" font-size="8" text-anchor="middle" fill="#ffffff">subtitle</text>')
        s.append(f'<text x="{x + 234}" y="70" font-size="7.5" text-anchor="end" fill="var(--ink-3)" font-weight="700">{esc(S["s4logo"])}</text>')
        if i == 0:
            s.append(f'<circle cx="{x + 100}" cy="100" r="18" fill="var(--ink-3)" opacity="0.45"/>')
            s.append(f'<path d="M{x + 62},170 q38,-52 76,0 z" fill="var(--ink-3)" opacity="0.45"/>')
        elif i == 1:
            s.append(f'<rect x="{x + 26}" y="80" width="80" height="46" rx="4" fill="var(--rule)" opacity="0.7"/>')
            s.append(f'<rect x="{x + 118}" y="70" width="96" height="62" rx="4" fill="var(--rule)" opacity="0.45"/>')
        else:
            s.append(f'<rect x="{x + 20}" y="70" width="200" height="26" rx="4" fill="#5473f6" opacity="0.85"/>')
            for k in range(4):
                s.append(f'<rect x="{x + 20 + k * 52}" y="104" width="44" height="34" rx="3" fill="#ffffff" stroke="#5473f6" stroke-width="0.8"/>')
    s.append(f'<text x="20" y="214" font-size="10.5" fill="var(--ink-3)">{esc(S["s4sub"])}</text>')
    # measured subtitle box diagram
    s.append('<rect x="20" y="228" width="760" height="60" rx="6" fill="var(--card)" stroke="var(--rule)" stroke-width="1"/>')
    bx = 20 + 680 / 1920 * 760
    bw = 559 / 1920 * 760
    s.append(f'<rect x="{bx:.1f}" y="238" width="{bw:.1f}" height="24" rx="4" fill="#101010"/>')
    s.append(f'<text x="{bx + bw / 2:.1f}" y="254" font-size="9" text-anchor="middle" fill="#ffffff">x 680…1239 · y 878…957</text>')
    s.append('<text x="28" y="256" font-size="9.5" fill="var(--ink-3)">1920×1080</text>')
    # palette
    pal = [("#5473f6", S["s4pal"][0]), ("#3ab459", S["s4pal"][1]), ("#b2cef6", S["s4pal"][2]), ("#dadef5", S["s4pal"][3])]
    for i, (hexv, label) in enumerate(pal):
        x = 20 + i * 195
        s.append(f'<rect x="{x}" y="300" width="180" height="36" rx="6" fill="{hexv}" stroke="var(--rule)" stroke-width="1"/>')
        s.append(f'<text x="{x + 10}" y="323" font-size="10.5" {MONO} fill="{"#ffffff" if hexv in ("#5473f6", "#3ab459") else "var(--ink)"}">{hexv}</text>')
        s.append(f'<text x="{x}" y="352" font-size="9.5" fill="var(--ink-3)">{label}</text>')
    s.append("</svg>")
    return "".join(s)


def product_svg(lang):
    t = T[lang]
    S = t["svg"]
    s = [f'<svg viewBox="0 0 800 420" role="img" aria-label="{esc(S["s5"])}" xmlns="http://www.w3.org/2000/svg" {FONT}>']
    s.append(f'<text x="20" y="24" font-size="14" font-weight="700" fill="var(--ink)">{esc(S["s5head"])}</text>')
    # left: 4 cards tray
    s.append(f'<text x="20" y="48" font-size="11" fill="var(--ink-3)">{esc(S["s5a"])}</text>')
    s.append('<rect x="20" y="58" width="370" height="190" rx="8" fill="#dfe7fb" stroke="var(--rule)" stroke-width="1"/>')
    cards = [("결괏물", "견적서"), ("워크플로우", "맥 자동화 감시 확인"), ("스킬", "전자서 쓰는 법"), ("에이전트", "컴퓨터에서 작업하는 중")]
    for i, (c, sub) in enumerate(cards):
        x = 30 + i * 91
        s.append(f'<rect x="{x}" y="70" width="84" height="92" rx="5" fill="#ffffff" stroke="var(--rule)" stroke-width="0.8"/>')
        s.append(f'<text x="{x + 42}" y="88" font-size="9.5" font-weight="700" text-anchor="middle" fill="#16212e">{esc(c)}</text>')
        s.append(f'<text x="{x + 42}" y="104" font-size="7" text-anchor="middle" fill="#5a6472">{esc(_wrap(sub, 9)[0])}</text>')
    s.append('<rect x="40" y="168" width="330" height="58" rx="6" fill="#5473f6"/>')
    s.append('<text x="205" y="204" font-size="19" font-weight="700" text-anchor="middle" fill="#ffffff">INTELLIEFFECT</text>')
    s.append('<rect x="170" y="232" width="70" height="16" rx="8" fill="#3ab459"/>')
    s.append('<text x="205" y="244" font-size="8.5" text-anchor="middle" fill="#ffffff">저장됨</text>')
    # right: new hire = manager
    s.append(f'<text x="420" y="48" font-size="11" fill="var(--ink-3)">{esc(S["s5b"])}</text>')
    s.append('<rect x="420" y="58" width="360" height="190" rx="8" fill="#dfe7fb" stroke="var(--rule)" stroke-width="1"/>')
    for i, name in enumerate(["신입사원", "부장님"]):
        x = 434 + i * 180
        s.append(f'<rect x="{x}" y="70" width="150" height="164" rx="6" fill="#ffffff" stroke="var(--rule)" stroke-width="0.8"/>')
        s.append(f'<text x="{x + 75}" y="90" font-size="10" font-weight="700" text-anchor="middle" fill="#16212e">{esc(name)}</text>')
        s.append(f'<text x="{x + 75}" y="112" font-size="11" font-weight="700" text-anchor="middle" fill="#16212e">견적서</text>')
        rows = [("스킬 브래킷", "1,000개"), ("단가", "12,400원"), ("납기", "발주 후 3주")]
        for j, (k, v) in enumerate(rows):
            s.append(f'<text x="{x + 12}" y="{132 + j * 16}" font-size="7.5" fill="#5a6472">{esc(k)}</text>')
            s.append(f'<text x="{x + 138}" y="{132 + j * 16}" font-size="7.5" text-anchor="end" fill="#16212e">{esc(v)}</text>')
        s.append(f'<text x="{x + 12}" y="188" font-size="7" fill="#5a6472">합계 VAT 포함</text>')
        s.append(f'<text x="{x + 138}" y="188" font-size="8" text-anchor="end" font-weight="700" fill="#16212e">13,640,000원</text>')
        s.append(f'<text x="{x + 10}" y="212" font-size="6" fill="#5a6472">INTELLIEFFECT</text>')
        s.append(f'<circle cx="{x + 128}" cy="212" r="9" fill="none" stroke="#c0392b" stroke-width="1"/>')
        s.append(f'<text x="{x + 128}" y="215" font-size="6" text-anchor="middle" fill="#c0392b">직인</text>')
    s.append('<circle cx="599" cy="140" r="12" fill="#5473f6"/>')
    s.append('<text x="599" y="146" font-size="13" text-anchor="middle" fill="#ffffff">=</text>')
    # caption strip
    s.append('<text x="20" y="272" font-size="10.5" fill="var(--ink-3)">자막: 「데이터가 영구적으로 남습니다」 / 「같은 업무를 처리할 수 있는」</text>')
    # numbers strip
    s.append('<rect x="20" y="288" width="760" height="52" rx="8" fill="var(--card)" stroke="var(--rule)" stroke-width="1"/>')
    facts = [("견적일", "12월 29일"), ("스킬 브래킷", "1,000개"), ("단가", "12,400원"), ("납기", "3주"), ("합계", "13,640,000원")]
    for i, (k, v) in enumerate(facts):
        x = 36 + i * 152
        s.append(f'<text x="{x}" y="306" font-size="9" fill="var(--ink-3)">{esc(k)}</text>')
        s.append(f'<text x="{x}" y="326" font-size="12" font-weight="700" fill="var(--ink)">{esc(v)}</text>')
    # palette note
    s.append('<rect x="20" y="356" width="760" height="44" rx="8" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="1"/>')
    s.append('<text x="36" y="382" font-size="10.5" fill="var(--ink-2)">#5473f6 · #3ab459 · #ffffff · 배경 #b2cef6 → #dadef5</text>')
    s.append("</svg>")
    return "".join(s)


def rhythm_svg(lang):
    t = T[lang]
    S = t["svg"]
    buckets = [13, 10, 13, 14, 14, 12, 13, 13, 7, 7, 6]
    hist = [("0–1", 5), ("1–3", 83), ("3–6", 29), ("6–12", 5)]
    s = [f'<svg viewBox="0 0 800 448" role="img" aria-label="{esc(S["s6"])}" xmlns="http://www.w3.org/2000/svg" {FONT}>']
    s.append(f'<text x="20" y="26" font-size="15" font-weight="700" fill="var(--ink)">{esc(S["s6head"])}</text>')
    s.append(f'<text x="20" y="48" font-size="11.5" fill="var(--ink-3)">{esc(S["s6a"])}</text>')
    x0, y0, w, h = 60, 78, 700, 132
    s.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0 + h}" stroke="var(--rule)"/>')
    s.append(f'<line x1="{x0}" y1="{y0 + h}" x2="{x0 + w}" y2="{y0 + h}" stroke="var(--rule)"/>')
    bw = w / len(buckets)
    for i, v in enumerate(buckets):
        bh = v / 14.0 * h
        x = x0 + i * bw + 8
        s.append(f'<rect x="{x:.1f}" y="{y0 + h - bh:.1f}" width="{bw - 16:.1f}" height="{bh:.1f}" rx="3" fill="var(--accent)" opacity="0.85"/>')
        s.append(f'<text x="{x + (bw - 16) / 2:.1f}" y="{y0 + h - bh - 6:.1f}" font-size="10.5" text-anchor="middle" fill="var(--ink-2)">{v}</text>')
        s.append(f'<text x="{x + (bw - 16) / 2:.1f}" y="{y0 + h + 16}" font-size="9.5" text-anchor="middle" fill="var(--ink-3)">{i * 30}s</text>')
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
    h.append(f'<div class="chartwrap">{chapters_svg(lang)}</div>')
    h.append(f'<p class="note">{esc(t["s3_cap"])}</p>')
    h.append("</section>")

    h.append('<section id="s4">')
    h.append(f'<h2><span class="num">04</span>{esc(t["s4_t"])}</h2>')
    for p in t["s4_p"]:
        h.append(f"<p>{esc(p)}</p>")
    h.append(f'<div class="chartwrap">{layouts_svg(lang)}</div>')
    h.append(f'<p class="note">{esc(t["s4_cap"])}</p>')
    h.append("</section>")

    h.append('<section id="s5">')
    h.append(f'<h2><span class="num">05</span>{esc(t["s5_t"])}</h2>')
    for p in t["s5_p"]:
        h.append(f"<p>{esc(p)}</p>")
    h.append(f'<div class="chartwrap">{product_svg(lang)}</div>')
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
