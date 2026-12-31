#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the 4-locale teardown page for the 9:17 YouTube talk 「AI 시대, 작은 채널을 폭발적으로 성장 시킬 가장 강력한 무기」 (애드(ED)).

Every visual is an inline <svg> drawn here — no photos, no video stills, no faces.
Run: python3 scripts/build.py
"""
import html
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SLUG = "ai-storytelling-1231"
OWNER = "dogebi"
LANGS = ["ko", "en", "zh", "ja"]
DATE = "2026.12.31"
SRC_URL = "https://youtu.be/IWUdWl8Tv_I"

# chapters: start (s), label, duration (s), eojeol count
CH = [("0:00", 37, 90), ("0:37", 96, 224), ("2:13", 90, 218), ("3:43", 105, 244),
      ("5:28", 67, 166), ("6:35", 92, 217), ("8:07", 70.5, 175)]

T = {}

T["ko"] = {
    "title": "AI 시대 작은 채널을 키우는 무기 — 9분 17초 스토리텔링 강의 해부",
    "desc": "애드(ED)의 9분 17초 강의 해부. 46컷, 말이 영상의 91.7%를 차지하고, 픽사 스토리텔링 기법 6가지(한 문장·변화·공감·진심·5단계 구조·캐릭터 소환)로 구성된다. 측정값과 화면 재구성을 SVG로 정리.",
    "kicker": "영상 해부 노트 · YouTube 애드(ED) · 2026.12.31",
    "h1": "조회수가 아니라<br>스토리텔링이 전부라고 말하는<br><em>9분 17초의 6가지 기법</em>",
    "lede": "구독자 2.6만 채널의 9분 17초 강의. 발표자가 화면에 계속 나오고, 말이 영상 시간의 91.7%를 채운다. 내용은 픽사 스토리텔링 책에서 뽑은 여섯 기법 — 한 문장, 변화, 공감, 진심, 5단계 구조, 캐릭터 소환 — 이고, 마지막 기법을 강조하며 끝난다.",
    "meta": [
        ("원본", "YouTube · 애드(ED)<br>「AI 시대, 작은 채널을 폭발적으로 성장 시킬 가장 강력한 무기」"),
        ("공개", "2026.12.25 · 9분 17초<br>1920×1080 · 30fps"),
        ("반응", "조회 44,274 · 좋아요 694 · 댓글 80 (수집 시점) · 구독자 26,100"),
        ("소리", "사람 목소리만 — 배경음악 없음 · 평균 −17.8 dBFS"),
    ],
    "toc": ["한눈에", "영상 해부", "여섯 기법", "5단계 구조", "캐릭터 소환", "화면 연출", "출처와 주의"],
    "s1_t": "한눈에",
    "s1_p": [
        "유튜브 채널 애드(ED)의 강의 영상이다. 제목은 「AI 시대, 작은 채널을 폭발적으로 성장 시킬 가장 강력한 무기」. 설명란에 7개 챕터(인트로 · 한 문장 · 변화 · 공감 · 진심 · 스토리 구조 · 캐릭터 소환)와 타임스탬프가 붙어 있다.",
        "도입부에서 발표자는 미스터비스트·라이언 트레이의 영상을 다 보고 나서 ‘최고의 유튜버들은 스토리텔링이 전부라고 한다’고 말한다. 그래서 픽사 스토리텔링 책으로 여섯 기법을 정리했고, ‘특히 캐릭터 소환 챕터는 꼭 보라’고 강조한다.",
    ],
    "kpis": [("9분 17초", "557.5초 · 1920×1080 · 30fps"), ("46컷", "평균 12.1초 · 분당 5.0컷"),
             ("91.7%", "말이 차지하는 시간"), ("6가지", "기법 · 챕터 7개")],
    "s1_note": "수치는 영상 파일 측정값과 화면·자막 판독값이다. 조회수 등 반응 수치는 수집 시점 기준.",
    "s2_t": "영상 해부",
    "s2_p": [
        "자동 분해는 컷을 46개로 잡는다(평균 12.1초, 중간값 4.1초, 최장 72.2초, 최단 0.2초). 화면은 크게 세 가지다 — 발표자 풀샷, 슬라이드 + 우측 상단 발표자 작은 창(PiP), 사진·영상 자료. 화면이 검은 질감 배경으로 바뀌고 하단 중앙에 검은 자막 바가 붙는다.",
        "음성 자동 받아쓰기(로컬 Whisper)는 구간 332개, 말한 시간 511.2초(영상의 91.7%), 어절 1,334개를 잡는다. 말 속도는 분당 157어절이다. −40 dB 기준 0.6초 이상 완전히 멈추는 구간은 없었다.",
    ],
    "s2_rows": [
        ("길이", "557.5초 (9:17) · 16,723프레임", "ffprobe"),
        ("화면", "1920×1080 · 30fps 고정", "ffprobe"),
        ("코덱 / 비트레이트", "h264 776 kbps + opus 123 kbps · 63.2 MB", "ffprobe"),
        ("컷", "46컷 · 평균 12.1초 · 중간값 4.1초 · 분당 5.0컷", "자동 분해"),
        ("제작 방식 (참고)", "코드/템플릿 45% · 3D 41% · AI 14% (확신도 0.456, 자동 분류)", "자동 분류 · 힌트"),
        ("말", "332구간 · 511.2초(91.7%) · 1,334어절 · 분당 157어절", "로컬 Whisper"),
        ("소리", "음성 위주 · 배경음악 없다고 판정 · 평균 −17.8 dBFS · 피크 0.0 dBFS", "오디오 분석"),
        ("주요 색", "#efc83d(강조) · #1c1c1c(배경) · #ffffff(글자) · #7f766c(벽)", "프레임 픽셀"),
        ("화면 틀", "발표자 작은 창 426×606px (좌측 74.8%, 상단 13.6%에서 시작)", "프레임 윤곽선 검출"),
    ],
    "s2_note": "자동 분류가 발표자 풀샷을 ‘AI 영상·3D’로 잡는 경우가 많다. 분해 결과 자체가 ‘유튜브 재인코딩으로 노이즈 단서가 사라져 판별이 어렵다’고 적어 둔 상태여서, 제작 방식 비율은 참고용으로만 둔다. 컷 수·길이·말 시간은 직접 측정값이다.",
    "s2_bar_t": "챕터별 길이와 말 분량",
    "ch_names": ["인트로", "한 문장", "변화", "공감", "진심", "스토리 구조", "캐릭터 소환"],
    "ch_desc": [
        "미스터비스트·라이언 트레이 → ‘스토리텔링이 전부’ · 픽사 책 소개",
        "「금연을 하기 위해서 흡연을 합니다」 · 굿다이노·인사이드 아웃 · 관점 뒤집기(조회 30만)",
        "뉴럴 커플링 · 개념 설명 대신 실제로 변한 사례 · ‘오프라인이 미래다’ 20배 → ‘유튜브가 미래다’ 10배",
        "존 스타인백 인용 · 픽사 6가지 보편적 욕망 · 제목에는 욕망, 썸네일에는 소재",
        "「1일 2영상」 일주일 만에 포기한 이야기 · 필터 없는 기록",
        "옛날에 / 그러던 어느 날 / 그래서 / 마침내 / 그날 이후 — ‘마케팅적 사고’ 사례(조회 1천 → 40~50만)",
        "인보케이션 · 욕망·두려움·장애물 · 문단마다 캐릭터에 빙의해 질문하고 답으로 문단을 잇는다",
    ],
    "s2_tl_note": "챕터 시작점은 설명란 타임스탬프, 어절 수는 자동 받아쓰기 결과를 구간별로 합산한 값이다.",
    "s3_t": "여섯 가지 기법 — 한 장 정리",
    "s3_p": [
        "영상의 뼈대는 여섯 항목이다. 각 항목마다 발표자가 실제로 쓴 예시가 붙는다 — 대부분은 자기 채널에서 실제로 실험한 숫자다.",
    ],
    "s3_cap": "여섯 기법을 카드로 정리. 문구는 강의에서 한 말을 줄여 옮긴 것.",
    "tech": [
        ("한 문장", "한 문장으로 정의되지 않으면 기획에서 진다.", "「금연을 하기 위해서 흡연을 합니다」"),
        ("변화를 보여줘라", "필요성은 알아도 85%는 안 변한다. 변한 이야기를 보여줘라.", "「오프라인이 미래다」 20배 → 「유튜브가 미래다」 10배"),
        ("공감", "자기와 상관없는 이야기는 아무도 듣지 않는다.", "픽사 6욕망 · 제목은 욕망, 썸네일은 소재"),
        ("진심", "느낀 것·겪은 것을 필터 없이 로우하게.", "「1일 2영상」 일주일 만에 포기한 영상"),
        ("스토리 구조", "다섯 단계. 사기꾼들이 쓰는 그 구조가 왜 10년째 먹히는지.", "조회 1천 → 40~50만 ‘마케팅적 사고’"),
        ("캐릭터 소환", "개념을 설명할 캐릭터 하나를 만들어 그 캐릭터로 리뷰한다.", "욕망·두려움·장애물 3가지를 먼저 정한다"),
    ],
    "s4_t": "5단계 스토리 구조 — 사기꾼과 같은 틀",
    "s4_p": [
        "발표자는 이 구조를 보면서 ‘사기꾼이 생각났다’고 말한다. 사기꾼들이 쓰는 화법이 픽사가 말하는 다섯 단계와 완벽히 같다는 것 — 옛날에 / 그러던 어느 날 / 그래서 / 마침내 / 그날 이후다.",
        "그래서 사기 예시와 자기 적용 사례를 나란히 놓는다. 같은 틀에 자기 경험을 넣으면 정보성 영상도 훨씬 와닿는다고 말한다.",
    ],
    "s4_cap": "5단계 구조와 두 가지 예시. 왼쪽은 발표가 인용한 ‘사기꾼 화법’, 오른쪽은 발표자의 ‘마케팅적 사고’ 영상에 쓴 문장이다.",
    "stages": [
        ("옛날에", "가는 핏하고 공부를 못했다", "영상을 잘 만들면 시청자들이 봐줄 줄 알았다"),
        ("그러던 어느 날", "돈 버는 원리를 깨달았다", "비즈카페 채널을 보고 ‘대가들의 영상’을 좋아하는 걸 깨달았다"),
        ("그래서", "그 원리로 돈을 벌었고", "수요를 따라 대가들의 인터뷰를 넣어 만들었다"),
        ("마침내", "부자가 되었다", "조회수가 1천에서 40만·50만까지 올랐다"),
        ("그날 이후", "선한 영향력을 베풀고 있다", "유튜브 기획을 할 때 항상 수요와 공급을 체크한다"),
    ],
    "s5_t": "캐릭터 소환 — 욕망·두려움·장애물",
    "s5_p": [
        "책에서 말하는 이름은 ‘인보케이션’이다. 개념을 설명할 때, 그 설명이 누구를 위한 것인지 하나의 캐릭터를 만들고 그 캐릭터를 통해 리뷰하면 몰입감이 올라간다는 것.",
        "중요한 건 캐릭터의 세 가지를 먼저 정하는 일이다 — 욕망, 두려움, 장애물. 발표자가 이 영상에 세운 캐릭터는 욕망이 ‘유튜브로 나를 알리는 것’, 두려움이 ‘조회수 1천을 못 넘고 그게 계속되는 것’, 장애물이 ‘유튜브 잘하는 법을 도저히 모르는 것’이다.",
        "그 캐릭터를 만들어 두고 문단 하나를 쓸 때마다 캐릭터에 빙의해 읽어 본다. 읽으면 질문이 생기고(‘내 상황이랑 다른데?’), 그 질문에 답하는 쪽으로 다음 문단을 이어 붙인다. 이 과정을 반복하면 시청자가 몰입하는 문단이 완성된다는 것이 발표자의 설명이다.",
    ],
    "s5_cap": "캐릭터 세 축과 ‘빙의 → 질문 → 답 → 다음 문단’ 순환.",
    "char3": [("욕망", "유튜브로 나를 알리는 것"),
              ("두려움", "조회수 1천을 못 넘고, 그게 계속되는 것"),
              ("장애물", "유튜브 잘하는 법을 도저히 모르는 것")],
    "loop": ["문단 하나를 쓴다", "캐릭터에 빙의해 읽는다", "질문이 나온다", "그 질문에 답하는 문단을 이어 쓴다"],
    "s6_t": "화면 연출 — 두 가지 틀과 색",
    "s6_p": [
        "화면은 크게 두 틀을 오간다. 발표자 풀샷, 그리고 슬라이드 위에 발표자 작은 창(PiP)을 우측 상단에 얹은 틀. 작은 창은 1920×1080 기준 426×606px이고, 왼쪽 74.8%·위 13.6% 지점에서 시작한다(가로 22.2%, 세로 56.1%).",
        "다크 질감 배경 위에서 강조에는 노란색(#efc83d), 본문에는 흰색을 쓴다. 상단에는 챕터 칩이 가로로 놓이고, 지금 챕터만 선명하고 나머지는 흐리게 처리된다. 하단 중앙에는 검은 자막 바가 붙는다.",
        "컷 46개, 분당 5컷. 말이 91.7%를 차지해 화면이 길게 머무는 구간이 많다(최장 72.2초).",
    ],
    "s6_cap": "두 가지 화면 틀과 색. 좌: 발표자 풀샷(챕터 칩 + 자막 바), 우: 슬라이드 + 우측 상단 발표자 창.",
    "palette": [("#efc83d", "강조 (옛날에 등)"), ("#ffffff", "본문 글자"),
                ("#1c1c1c", "배경"), ("#7f766c", "벽·배경 회색")],
    "s7_t": "출처 · 주의",
    "s7_items": [
        ("원본", "<a href=\"{u}\" target=\"_blank\" rel=\"noopener\">youtu.be/IWUdWl8Tv_I</a> · 채널 애드(ED) · 2026.12.25 공개 · 9분 17초."),
        ("인용", "강의 내용은 자동 받아쓰기(로컬 Whisper, 332구간)를 바탕으로 요약했다. 원어는 존댓말 구어체이고, 이 노트의 문장은 정리한 글이다."),
        ("발표 주장", "‘AI 때문에 전문직은 종말한다’는 담론의 반대로 ‘지금이 가장 좋은 기회’ 영상이 조회수 30만을 넘었다, ‘오프라인이 미래다’가 평소 20배, ‘유튜브가 미래다’가 평균 10배, ‘마케팅적 사고’에서 조회수가 1천에서 40~50만으로 올랐다는 수치는 모두 발표자가 영상에서 말한 값이며, 이 노트가 검증한 값이 아니다."),
        ("측정", "길이·해상도·프레임레이트·비트레이트는 ffprobe, 컷 수는 자동 분해, 말 시간과 어절 수는 로컬 Whisper, 색과 창 위치는 프레임 픽셀에서 잰 값이다."),
        ("권리", "화면 재현은 모두 SVG 재구성이다. 영상 파일, 캡처 이미지, 발표자 얼굴 사진은 싣지 않았다. 권리자가 요청하면 내린다."),
    ],
    "s7_note": "수치는 영상 파일과 자막에서 가져왔다. 발표자의 실적 수치는 발표자 주장이다.",
    "foot_left": "원본 영상",
    "foot_right": "측정값은 영상 파일과 프레임에서 직접 잰 값. 비공식 개인 노트.",
    "credit": "영상 해부 · 정리: dogebi",
    "svg": {
        "s3": "여섯 기법 카드: 한 문장, 변화를 보여줘라, 공감, 진심, 스토리 구조, 캐릭터 소환.",
        "s4": "5단계 스토리 구조 표: 옛날에, 그러던 어느 날, 그래서, 마침내, 그날 이후와 두 예시.",
        "s5": "캐릭터 소환: 욕망·두려움·장애물 세 상자와 빙의-질문-답-문단 순환.",
        "s6": "화면 틀 두 개: 발표자 풀샷과 슬라이드 위 우측 상단 발표자 창.",
        "s3head": "여섯 가지 스토리텔링 기법",
        "s4head": "5단계 구조",
        "scam": "사기꾼 화법", "mine": "내 적용",
        "s5head": "캐릭터 소환", "loop_t": "빙의 루프",
        "s6a": "발표자 풀샷", "s6b": "슬라이드 + PiP", "chips": "챕터 칩", "spk": "발표자", "pal": "색 팔레트",
        "sub": "자막 바", "pip": "426×606px · 우 74.8% / 하 13.6%",
    },
}

T["en"] = {
    "title": "The weapon for small channels in the AI era — a 9m17s storytelling lecture, torn down",
    "desc": "Teardown of 애드(ED)'s 9m17s lecture: 46 cuts, speech fills 91.7% of the runtime, and the content is six Pixar storytelling techniques (one sentence, change, empathy, sincerity, 5-stage structure, character invocation). Measured numbers and redrawn screens as SVG.",
    "kicker": "Video teardown note · YouTube 애드(ED) · 2026.12.31",
    "h1": "Not views —<br>storytelling is everything, says this<br><em>9m17s lecture with six techniques</em>",
    "lede": "A 9m17s lecture from a 26.1k-subscriber channel. The presenter stays on screen and speech fills 91.7% of the runtime. The content is six techniques taken from a Pixar storytelling book — one sentence, change, empathy, sincerity, the five-stage structure, character invocation — and the last one gets the closing pitch.",
    "meta": [
        ("Source", "YouTube · 애드(ED)<br>「AI 시대, 작은 채널을 폭발적으로 성장 시킬 가장 강력한 무기」"),
        ("Posted", "2026.12.25 · 9m17s<br>1920×1080 · 30fps"),
        ("Reach", "44,274 views · 694 likes · 80 comments (at capture) · 26,100 subscribers"),
        ("Audio", "voice only — no music bed · mean −17.8 dBFS"),
    ],
    "toc": ["At a glance", "Anatomy", "Six techniques", "Five-stage structure", "Character invocation", "On screen", "Sources & caveats"],
    "s1_t": "At a glance",
    "s1_p": [
        "A lecture video on the channel 애드(ED). The title reads 「AI 시대, 작은 채널을 폭발적으로 성장 시킬 가장 강력한 무기」 ('the most powerful weapon to grow a small channel explosively in the AI era'). The description carries seven chapters with timestamps: intro · one sentence · change · empathy · sincerity · story structure · character invocation.",
        "The opening says the presenter watched MrBeast and Ryan Trahan and kept hearing that the best YouTubers are all about storytelling. So the six techniques come from a Pixar storytelling book, and the presenter urges viewers not to skip the character-invocation chapter.",
    ],
    "kpis": [("9m 17s", "557.5 s · 1920×1080 · 30fps"), ("46 cuts", "mean 12.1 s · 5.0 cuts/min"),
             ("91.7%", "of runtime is speech"), ("six", "techniques · 7 chapters")],
    "s1_note": "Numbers are measured from the video file or read off the frames and captions. Reach figures are as captured.",
    "s2_t": "Anatomy",
    "s2_p": [
        "The automatic breakdown finds 46 cuts (mean 12.1 s, median 4.1 s, longest 72.2 s, shortest 0.2 s). Three looks dominate: the presenter full frame, a slide with a small presenter window (PiP) in the top-right, and photo/video inserts. On slide screens the background turns to a dark textured plate with a black subtitle bar at bottom centre.",
        "Local Whisper finds 332 speech segments, 511.2 s of talking (91.7% of the video) and 1,334 eojeol (Korean word units), i.e. 157 eojeol per minute. No silence of 0.6 s or longer under −40 dB was found.",
    ],
    "s2_rows": [
        ("Length", "557.5 s (9:17) · 16,723 frames", "ffprobe"),
        ("Frame", "1920×1080 · constant 30fps", "ffprobe"),
        ("Codec / bitrate", "h264 776 kbps + opus 123 kbps · 63.2 MB", "ffprobe"),
        ("Cuts", "46 · mean 12.1 s · median 4.1 s · 5.0 cuts/min", "auto breakdown"),
        ("Production (hint)", "code/template 45% · 3D 41% · AI 14% (confidence 0.456)", "classifier · hint only"),
        ("Speech", "332 segments · 511.2 s (91.7%) · 1,334 eojeol · 157/min", "local Whisper"),
        ("Audio", "voice-led · music judged absent · mean −17.8 dBFS · peak 0.0 dBFS", "audio analysis"),
        ("Key colours", "#efc83d (accent) · #1c1c1c (background) · #ffffff (text) · #7f766c (wall)", "frame pixels"),
        ("Frame layout", "presenter window 426×606 px starting at 74.8% across, 13.6% down", "frame edge detection"),
    ],
    "s2_note": "The classifier often labels the presenter's full-frame shots as 'AI video' or '3D' — the breakdown itself notes YouTube re-encoding erased the noise cues. So the production mix is a hint only; cuts, length and speech time are direct measurements.",
    "s2_bar_t": "Chapter length and speech volume",
    "ch_names": ["Intro", "One sentence", "Change", "Empathy", "Sincerity", "Story structure", "Character invocation"],
    "ch_desc": [
        "MrBeast and Ryan Trahan → 'storytelling is everything' · the Pixar book",
        "「금연을 하기 위해서 흡연을 합니다」 · Good Dinosaur, Inside Out · flipping the angle (300k views)",
        "Neural coupling · show a changed case instead of a concept · 20× and 10× views",
        "Stainbeck quote · Pixar's six universal desires · title carries desire, thumbnail carries the topic",
        "The two-videos-a-day attempt, abandoned after a week · unfiltered record",
        "옛날에 / 그러던 어느 날 / 그래서 / 마침내 / 그날 이후 — the 'marketing mindset' case (1k → 400–500k)",
        "Invocation · desire, fear, obstacle · reading each paragraph as the character and answering its questions",
    ],
    "s2_tl_note": "Chapter starts come from the description timestamps; eojeol counts are summed per chapter from the transcript.",
    "s3_t": "The six techniques on one page",
    "s3_p": [
        "Six items form the spine of the video. Each comes with an example the presenter actually used — most of them numbers from the presenter's own channel.",
    ],
    "s3_cap": "The six techniques as cards. Wording is shortened from what is said in the lecture.",
    "tech": [
        ("One sentence", "If it can't be said in one sentence, planning is lost.", "「금연을 하기 위해서 흡연을 합니다」 (smoke to quit smoking)"),
        ("Show the change", "Knowing you should change doesn't make 85% move. Show someone who did.", "20× → 10× views on two experiments"),
        ("Empathy", "Nobody listens to a story that isn't about them.", "Pixar's six desires · desire in the title, topic in the thumbnail"),
        ("Sincerity", "Say what you felt and went through, raw, unfiltered.", "The two-videos-a-day attempt abandoned after a week"),
        ("Story structure", "Five stages. The con-artist template that still works after ten years.", "1k → 400–500k views, 'marketing mindset'"),
        ("Character invocation", "Build one character the concept is for, and review through them.", "Fix desire, fear and obstacle first"),
    ],
    "s4_t": "The five-stage structure — the con artist's template",
    "s4_p": [
        "The presenter says this structure reminded them of con artists: the pitch scammers use is exactly the five Pixar stages — once upon a time / and then one day / so / finally / after that day.",
        "So the scam example is set beside the presenter's own use: same frame, own experience, and an informational video lands much harder.",
    ],
    "s4_cap": "Five stages with two examples: left, the 'scam pitch' quoted in the lecture; right, the lines used in the presenter's 'marketing mindset' video.",
    "stages": [
        ("Once upon a time", "I was poor and bad at studying", "I thought making good videos would get viewers"),
        ("And then one day", "I found the principle for making money", "Saw the Biz Cafe channel and realised people love the masters' videos"),
        ("So", "I earned money with that principle", "Followed demand and built videos with the masters' interviews"),
        ("Finally", "I became rich", "Views went from 1,000 to 400–500k"),
        ("After that day", "I am giving back; positive influence", "I always check supply and demand before planning a video"),
    ],
    "s5_t": "Character invocation — desire, fear, obstacle",
    "s5_p": [
        "The book calls this 'invocation'. When explaining a concept, invent one character the explanation is for and review through that character; immersion goes up.",
        "What matters is fixing three things about the character first — desire, fear and obstacle. For this video the presenter built: desire = getting known through YouTube; fear = stuck under 1,000 views and it staying that way; obstacle = not knowing how to do YouTube well.",
        "With the character in hand, read each finished paragraph as that character. A question appears ('but how does that apply to my situation?'), and the next paragraph is written as the answer to that question. Repeat and the paragraphs become things viewers can fall into, the presenter says.",
    ],
    "s5_cap": "The three axes of the character and the loop: possess → question → answer → next paragraph.",
    "char3": [("Desire", "getting known through YouTube"),
              ("Fear", "staying under 1,000 views, forever"),
              ("Obstacle", "not knowing how to do YouTube well")],
    "loop": ["Write one paragraph", "Read it as the character", "A question comes up", "Write the next paragraph as the answer"],
    "s6_t": "On screen — two layouts and a palette",
    "s6_p": [
        "The video moves between two layouts: presenter full frame, and a slide with a small presenter window (PiP) in the top-right. That window is 426×606 px at 1920×1080, starting at 74.8% across and 13.6% down (22.2% wide, 56.1% tall).",
        "On the dark textured plate the accent is yellow (#efc83d) and body text is white. Chapter chips run along the top, only the current chapter in focus and the rest blurred. A black subtitle bar sits at bottom centre.",
        "46 cuts, 5 per minute. Because speech fills 91.7%, screens often stay put — the longest hold is 72.2 s.",
    ],
    "s6_cap": "The two layouts and the palette. Left: presenter full frame (chapter chips + subtitle bar). Right: slide with the presenter window top-right.",
    "palette": [("#efc83d", "accent (stage labels)"), ("#ffffff", "body text"),
                ("#1c1c1c", "background"), ("#7f766c", "wall / grey")],
    "s7_t": "Sources · caveats",
    "s7_items": [
        ("Source", "<a href=\"{u}\" target=\"_blank\" rel=\"noopener\">youtu.be/IWUdWl8Tv_I</a> · channel 애드(ED) · posted 2026.12.25 · 9m17s."),
        ("Quotation", "The lecture is summarised from the automatic transcript (local Whisper, 332 segments). The original is spoken Korean; the sentences here are condensed."),
        ("Presenter's claims", "That a 'now is the best opportunity' video passed 300k views after the 'AI ends the professions' talk, that 'offline is the future' got 20× its usual views, 'YouTube is the future' 10×, and 'marketing mindset' went from 1,000 to 400–500k — all these are numbers the presenter states in the video and this note did not verify them."),
        ("Measurement", "Length, frame size, frame rate and bitrate from ffprobe; cut count from the automatic breakdown; speech time and eojeol count from local Whisper; colours and window position measured on frame pixels."),
        ("Rights", "Every redraw is an SVG reconstruction. The video file, captured stills and the presenter's face are not reproduced. The page comes down on the rights holder's request."),
    ],
    "s7_note": "Figures come from the video file and transcript. The channel-performance numbers are the presenter's own claims.",
    "foot_left": "Source video",
    "foot_right": "Figures measured from the video file and frames. An unofficial personal note.",
    "credit": "Teardown: dogebi",
    "svg": {
        "s3": "Six technique cards: one sentence, show the change, empathy, sincerity, story structure, character invocation.",
        "s4": "Five-stage structure table with two examples.",
        "s5": "Character invocation: desire, fear, obstacle boxes and the possess-question-answer loop.",
        "s6": "Two layouts: presenter full frame and slide with presenter window top-right.",
        "s3head": "Six storytelling techniques",
        "s4head": "Five-stage structure",
        "scam": "The scam pitch", "mine": "My version",
        "s5head": "Character invocation", "loop_t": "The loop",
        "s6a": "Presenter full frame", "s6b": "Slide + PiP", "chips": "chapter chips", "spk": "speaker", "pal": "palette",
        "sub": "subtitle bar", "pip": "426×606 px · left 74.8% / top 13.6%",
    },
}

T["zh"] = {
    "title": "AI 时代小频道最有力的武器 —— 9 分 17 秒讲故事课程拆解",
    "desc": "애드(ED) 的 9 分 17 秒课程拆解：46 个镜头，说话占 91.7%，内容为皮克斯讲故事六技法（一句话、变化、共情、真心、五段结构、召唤角色）。数值为实测，画面以 SVG 重绘。",
    "kicker": "视频拆解笔记 · YouTube 애드(ED) · 2026.12.31",
    "h1": "不是播放量——<br>他们说讲故事就是一切，<br><em>9 分 17 秒的六个技法</em>",
    "lede": "订阅 2.6 万频道的一段 9 分 17 秒课程。讲者一直在画面里，说话占全片时长的 91.7%。内容是取自皮克斯讲故事的六个技法——一句话、展示变化、共情、真心、五段结构、召唤角色——最后一个技法被重点压轴。",
    "meta": [
        ("出处", "YouTube · 애드(ED)<br>「AI 시대, 작은 채널을 폭발적으로 성장 시킬 가장 강력한 무기」"),
        ("发布", "2026.12.25 · 9 分 17 秒<br>1920×1080 · 30fps"),
        ("互动", "查看 44,274 · 喜欢 694 · 评论 80（采集时）· 订阅 26,100"),
        ("声音", "只有人声 — 无背景音乐 · 平均 −17.8 dBFS"),
    ],
    "toc": ["一览", "视频解剖", "六个技法", "五段结构", "召唤角色", "画面呈现", "来源与注意"],
    "s1_t": "一览",
    "s1_p": [
        "视频频道 애드(ED) 的课程。标题为「AI 시대, 작은 채널을 폭발적으로 성장 시킬 가장 강력한 무기」（AI 时代，让小频道爆发的武器）。简介里带 7 个章节与时间戳：开场 · 一句话 · 变化 · 共情 · 真心 · 故事结构 · 召唤角色。",
        "开头讲者说看完 MrBeast 和 Ryan Trahan 的视频后，发现顶级 YouTuber 反复强调“讲故事就是一切”。于是用一本皮克斯讲故事的书写出六个技法，并建议“召唤角色这一章一定要看”。",
    ],
    "kpis": [("9 分 17 秒", "557.5 秒 · 1920×1080 · 30fps"), ("46 个镜头", "平均 12.1 秒 · 每分钟 5.0"),
             ("91.7%", "说话占时长"), ("六个", "技法 · 7 章")],
    "s1_note": "数值来自视频文件实测与画面、字幕判读。互动数字为采集时点。",
    "s2_t": "视频解剖",
    "s2_p": [
        "自动分解检测出 46 个镜头（平均 12.1 秒，中位 4.1 秒，最长 72.2 秒，最短 0.2 秒）。画面主要是三种：讲者全屏、幻灯片加右上角讲者小窗（画中画）、照片或影片素材。放幻灯片时背景是深色纹理板，底部中央加黑色字幕条。",
        "本地 Whisper 识别出 332 段，说话 511.2 秒（占 91.7%），韩语词节（어절）1,334 个，即每分钟 157 词节。−40 dB 下没有 0.6 秒以上的完全停顿。",
    ],
    "s2_rows": [
        ("时长", "557.5 秒（9:17）· 16,723 帧", "ffprobe"),
        ("画面", "1920×1080 · 恒定 30fps", "ffprobe"),
        ("编码 / 码率", "h264 776 kbps + opus 123 kbps · 63.2 MB", "ffprobe"),
        ("镜头", "46 · 平均 12.1 秒 · 中位 4.1 秒 · 每分钟 5.0", "自动分解"),
        ("制作方式（参考）", "代码/模板 45% · 3D 41% · AI 14%（置信度 0.456）", "自动分类 · 仅提示"),
        ("说话", "332 段 · 511.2 秒（91.7%）· 1,334 词节 · 157/分", "本地 Whisper"),
        ("声音", "以人声为主 · 判定无背景音乐 · 平均 −17.8 dBFS · 峰值 0.0 dBFS", "音频分析"),
        ("主要颜色", "#efc83d（强调）· #1c1c1c（背景）· #ffffff（文字）· #7f766c（墙）", "帧像素"),
        ("画面版式", "讲者小窗 426×606px，起始于横向 74.8%、纵向 13.6%", "帧轮廓检测"),
    ],
    "s2_note": "自动分类常把讲者全屏镜头判成“AI 视频/3D”——分解结果本身也写明 YouTube 转码把噪声线索抹掉了。所以制作方式比例只作参考；镜头数、时长、说话时间都是直接实测。",
    "s2_bar_t": "各章长度与说话量",
    "ch_names": ["开场", "一句话", "变化", "共情", "真心", "故事结构", "召唤角色"],
    "ch_desc": [
        "MrBeast、Ryan Trahan → “讲故事就是一切” · 介绍皮克斯的书",
        "「금연을 하기 위해서 흡연을 합니다」 · 恐龙当家、头脑特工队 · 反转视角（30 万观看）",
        "神经耦合 · 用真实变化案例代替概念 · 20 倍 → 10 倍",
        "引用斯坦贝克 · 皮克斯六种普遍渴望 · 标题放渴望，封面放题材",
        "「一天两更」一周就放弃的故事 · 不加滤镜的记录",
        "옛날에 / 그러던 어느 날 / 그래서 / 마침내 / 그날 이후 —「营销思维」案例（1 千 → 40~50 万）",
        "invocation · 渴望·恐惧·障碍 · 每写一段就代入角色提问，用回答接下一段",
    ],
    "s2_tl_note": "章节起点取自简介时间戳，词节数为按章汇总的字幕统计。",
    "s3_t": "六个技法——一页看完",
    "s3_p": [
        "整节课的骨架是六项，每一项都配有讲者真正用过的例子——大多是讲者自己频道的数字。",
    ],
    "s3_cap": "六个技法卡片。文字是课程原话的压缩。",
    "tech": [
        ("一句话", "不能用一句话说清，企划就输在起跑线。", "「금연을 하기 위해서 흡연을 합니다」（为了戒烟而抽烟）"),
        ("展示变化", "知道该变，85% 的人还是不变。要展示变了的人。", "20 倍 → 10 倍 的两个实验"),
        ("共情", "与自己无关的故事，没人会听。", "皮克斯六渴望 · 标题放渴望，封面放题材"),
        ("真心", "把感受到的、经历过的，不加滤镜地摊开。", "「一天两更」一周就放弃的视频"),
        ("故事结构", "五个阶段。骗子用了十年不换的模板。", "1 千 → 40~50 万 的「营销思维」"),
        ("召唤角色", "为这个概念造一个角色，通过角色来评审。", "先定下渴望·恐惧·障碍三件事"),
    ],
    "s4_t": "五段故事结构——和骗子同一个模板",
    "s4_p": [
        "讲者说看这个结构想到的是骗子——骗子的话术和皮克斯说的五个阶段完全一致：옛날에 / 그러던 어느 날 / 그래서 / 마침내 / 그날 이후（从前 / 直到有一天 / 于是 / 终于 / 从那以后）。",
        "所以把骗子例子和自己的用法并排放：同样的框架装自己的经历，信息型视频也会更打动人。",
    ],
    "s4_cap": "五个阶段两个例子。左为课程引用的“骗子话术”，右为讲者自己「营销思维」视频里的句子。",
    "stages": [
        ("从前", "我很穷，学习也不好", "以为只要把视频做好，观众就会看"),
        ("直到有一天", "我悟出了赚钱的原理", "看到“Biz Cafe”频道，发现人们爱看大佬的视频"),
        ("于是", "用那个原理赚到了钱", "顺着需求，把大佬的采访放进视频里"),
        ("终于", "我成了富翁", "播放量从 1 千涨到 40~50 万"),
        ("从那以后", "我在传导善意的影响力", "做视频企划时始终检查需求与供给"),
    ],
    "s5_t": "召唤角色——渴望·恐惧·障碍",
    "s5_p": [
        "书里把这个叫“invocation”。讲一个概念时，为它造一个角色，通过这个角色来评审，代入感会更强。",
        "关键先定角色三件事：渴望、恐惧、障碍。讲者给这条视频设的角色是：渴望=通过 YouTube 让别人认识我；恐惧=播放量过不了 1 千，而且一直这样；障碍=完全不知道怎样做好 YouTube。",
        "角色定好后，每写完一段就代入角色读一遍。读会出现问题（“我的情况不一样怎么办？”），下一段就接着回答这个问题。反复下去，就写出了观众能沉进去的段落——这是讲者的说法。",
    ],
    "s5_cap": "角色的三个轴与“代入 → 提问 → 回答 → 下一段”的循环。",
    "char3": [("渴望", "通过 YouTube 让别人认识我"),
              ("恐惧", "播放量过不了 1 千，而且一直这样"),
              ("障碍", "完全不知道怎样做好 YouTube")],
    "loop": ["写下一段", "代入角色读", "冒出问题", "用下一段回答它"],
    "s6_t": "画面呈现——两种版式与配色",
    "s6_p": [
        "画面在两种版式之间切换：讲者全屏；幻灯片加右上角讲者小窗（画中画）。小窗在 1920×1080 下为 426×606px，起点为横向 74.8%、纵向 13.6%（宽 22.2%，高 56.1%）。",
        "深色纹理板上，强调用黄色（#efc83d），正文用白色。顶部横排章节标签，只有当前章节清晰，其余虚化。底部中央是黑色字幕条。",
        "46 个镜头，每分钟 5 个。因为说话占 91.7%，画面常长时间停留——最长一次 72.2 秒。",
    ],
    "s6_cap": "两种版式与配色。左：讲者全屏（章节标签 + 字幕条）；右：幻灯片 + 右上角讲者小窗。",
    "palette": [("#efc83d", "强调（阶段标签）"), ("#ffffff", "正文"),
                ("#1c1c1c", "背景"), ("#7f766c", "墙/背景灰")],
    "s7_t": "来源 · 注意",
    "s7_items": [
        ("原视频", "<a href=\"{u}\" target=\"_blank\" rel=\"noopener\">youtu.be/IWUdWl8Tv_I</a> · 频道 애드(ED) · 2026.12.25 发布 · 9 分 17 秒。"),
        ("引用", "课程内容依据自动字幕（本地 Whisper，332 段）摘写。原文是韩语口语，本笔记的句子是压缩后的表述。"),
        ("讲者主张", "「AI 让专业职业终结」的反向之作「现在是最好的机会」播放量破 30 万、「线下的未来」是平时的 20 倍、「YouTube 的未来」平均 10 倍、「营销思维」从 1 千涨到 40~50 万——这些都是讲者在视频里说的数字，本笔记未做验证。"),
        ("测量", "时长、分辨率、帧率、码率来自 ffprobe；镜头数来自自动分解；说话时间与词节数来自本地 Whisper；颜色与小窗位置在帧像素上实测。"),
        ("权利", "画面重绘全部为 SVG 重绘。未收录视频文件、截图与讲者面部照片。权利人提出即撤下本页。"),
    ],
    "s7_note": "数值取自视频文件与字幕；频道成绩数字是讲者本人的说法。",
    "foot_left": "原视频",
    "foot_right": "数值取自视频文件与帧的直接测量。非官方个人笔记。",
    "credit": "拆解整理：dogebi",
    "svg": {
        "s3": "六个技法卡片：一句话、展示变化、共情、真心、故事结构、召唤角色。",
        "s4": "五段结构表：从前、直到有一天、于是、终于、从那以后及两个例子。",
        "s5": "召唤角色：渴望、恐惧、障碍三个方框与代入-提问-回答-段落循环。",
        "s6": "两种版式：讲者全屏与幻灯片加右上角讲者小窗。",
        "s3head": "六个讲故事技法",
        "s4head": "五段结构",
        "scam": "骗子话术", "mine": "我的用法",
        "s5head": "召唤角色", "loop_t": "代入循环",
        "s6a": "讲者全屏", "s6b": "幻灯片 + 画中画", "chips": "章节标签", "spk": "讲者", "pal": "配色",
        "sub": "字幕条", "pip": "426×606 px · 左 74.8% / 上 13.6%",
    },
}

T["ja"] = {
    "title": "AI 時代に小さなチャンネルを伸ばす武器 —— 9分17秒のストーリーテリング講義を解剖",
    "desc": "애드(ED) の9分17秒講義を解剖：46ショット、発話が91.7%を占め、内容はピクサーのストーリーテリング6技法（一文・変化・共感・真心・5段構造・キャラクター召喚）。実測値と画面のSVG再構成。",
    "kicker": "動画解剖ノート · YouTube 애드(ED) · 2026.12.31",
    "h1": "再生数ではなく、<br>ストーリーテリングがすべてだと語る<br><em>9分17秒の6技法</em>",
    "lede": "登録者2.6万チャンネルの9分17秒の講義。話し手は画面に出続け、発話が動画時間の91.7%を占める。内容はピクサーのストーリーテリング本から取った6技法——一文、変化、共感、真心、5段構造、キャラクター召喚——で、最後の技法を強調して終わる。",
    "meta": [
        ("出典", "YouTube · 애드(ED)<br>「AI 시대, 작은 채널을 폭발적으로 성장 시킬 가장 강력한 무기」"),
        ("公開", "2026.12.25 · 9分17秒<br>1920×1080 · 30fps"),
        ("反応", "表示 44,274 · いいね 694 · コメント 80（取得時点）· 登録者 26,100"),
        ("音声", "人の声のみ — BGM なし · 平均 −17.8 dBFS"),
    ],
    "toc": ["一目で", "動画の解剖", "6つの技法", "5段構造", "キャラクター召喚", "画面の作り", "出典と注意"],
    "s1_t": "一目で",
    "s1_p": [
        "YouTube チャンネル 애드(ED) の講義動画。タイトルは「AI 시대, 작은 채널을 폭발적으로 성장 시킬 가장 강력한 무기」（AI 時代、小さなチャンネルを爆発的に伸ばす最強の武器）。概要欄に7章のタイムスタンプが付く——イントロ・一文・変化・共感・真心・ストーリー構造・キャラクター召喚。",
        "冒頭で話し手は、ミスタービーストとライアン・トレイの動画を見て「最高のYouTuberはストーリーテリングがすべてだと言う」と語る。そこでピクサーの本から6技法をまとめ、「特にキャラクター召喚の章は必ず見てほしい」と強調する。",
    ],
    "kpis": [("9分17秒", "557.5 秒 · 1920×1080 · 30fps"), ("46カット", "平均 12.1 秒 · 毎分 5.0"),
             ("91.7%", "発話が占める時間"), ("6つ", "技法 · 7章")],
    "s1_note": "数値は動画ファイルの実測と画面・字幕の判読。反応の数字は取得時点。",
    "s2_t": "動画の解剖",
    "s2_p": [
        "自動分解は46カット（平均12.1秒、中央値4.1秒、最長72.2秒、最短0.2秒）。画面は大きく3種——話し手のフルショット、スライド＋右上の話し手小窓（ピクチャ・イン・ピクチャ）、写真・映像素材。スライド画面では背景が暗い質感の板になり、下中央に黒い字幕バーが付く。",
        "ローカル Whisper は332セグメント、発話511.2秒（動画の91.7%）、어절（韓国語の語節）1,334、毎分157語節を検出した。−40 dB で0.6秒以上の完全な無音はなかった。",
    ],
    "s2_rows": [
        ("長さ", "557.5 秒（9:17）· 16,723 フレーム", "ffprobe"),
        ("画面", "1920×1080 · 30fps 固定", "ffprobe"),
        ("コーデック / ビットレート", "h264 776 kbps + opus 123 kbps · 63.2 MB", "ffprobe"),
        ("カット", "46 · 平均 12.1 秒 · 中央値 4.1 秒 · 毎分 5.0", "自動分解"),
        ("制作方式（参考）", "コード/テンプレート 45% · 3D 41% · AI 14%（確信度 0.456）", "自動分類 · ヒント"),
        ("発話", "332 セグメント · 511.2 秒（91.7%）· 1,334 語節 · 毎分 157", "ローカル Whisper"),
        ("音声", "音声中心 · BGM は無しと判定 · 平均 −17.8 dBFS · ピーク 0.0 dBFS", "音声解析"),
        ("主な色", "#efc83d（強調）· #1c1c1c（背景）· #ffffff（文字）· #7f766c（壁）", "フレーム画素"),
        ("画面の枠", "話し手の小窓 426×606px、左 74.8%・上 13.6% から開始", "フレーム輪郭の検出"),
    ],
    "s2_note": "自動分類は話し手のフルショットを「AI動画・3D」と判定しがちだ。分解結果自身が「YouTube の再エンコードでノイズの手がかりが消えた」と書いているため、制作方式の比率は参考に留める。カット数・長さ・発話時間は実測値。",
    "s2_bar_t": "章ごとの長さと発話量",
    "ch_names": ["イントロ", "一文", "変化", "共感", "真心", "ストーリー構造", "キャラクター召喚"],
    "ch_desc": [
        "ミスタービースト・ライアン・トレイ →「ストーリーテリングがすべて」· ピクサーの本",
        "「금연을 하기 위해서 흡연을 합니다」· グッド・ダイナソー、インサイド・ヘッド · 視点の反転（30万回）",
        "神経カップリング · 概念説明ではなく変化した事例 · 20倍 → 10倍",
        "スタインベックの引用 · ピクサーの6つの普遍的欲求 · タイトルは欲求、サムネは題材",
        "「1日2本」を一週間でやめた話 · フィルターなしの記録",
        "옛날에 / 그러던 어느 날 / 그래서 / 마침내 / 그날 이후 —「マーケティング的思考」事例（1千 → 40〜50万）",
        "インボケーション · 欲求・恐れ・障害 · 段落ごとに憑依して質問し、答えで次の段落を書く",
    ],
    "s2_tl_note": "章の開始点は概要欄のタイムスタンプ、語節数は文字起こしを章ごとに集計した値。",
    "s3_t": "6つの技法を1ページに",
    "s3_p": [
        "動画の背骨は6項目。それぞれに話し手が実際に使った例が付く——多くは自身のチャンネルの実測値だ。",
    ],
    "s3_cap": "6つの技法をカードに整理。文言は講義での発言を短くしたもの。",
    "tech": [
        ("一文", "一文で定義できなければ企画で負ける。", "「금연을 하기 위해서 흡연을 합니다」（禁煙のために喫煙する）"),
        ("変化を見せる", "必要性を知っても85%は変わらない。変わった話を見せろ。", "「オフラインが未来」20倍 →「YouTubeが未来」10倍"),
        ("共感", "自分と無関係な話は誰も聞かない。", "ピクサーの6欲求 · タイトルに欲求、サムネに題材"),
        ("真心", "感じたこと・経験したことをフィルターなしで。", "「1日2本」一週間でやめた動画"),
        ("ストーリー構造", "5段階。詐欺師が10年使うその型が効く理由。", "1千 → 40〜50万「マーケティング的思考」"),
        ("キャラクター召喚", "概念のためのキャラクターを1人作り、その人でレビューする。", "先に欲求・恐れ・障害の3つを決める"),
    ],
    "s4_t": "5段構造 —— 詐欺師と同じ枠",
    "s4_p": [
        "話し手はこの構造を見て「詐欺師を思い出した」と言う。詐欺の語り口がピクサーの5段階と完全に同じだという——옛날에 / 그러던 어느 날 / 그래서 / 마침내 / 그날 이후。",
        "そこで詐欺の例と自分の使い方を並べる。同じ枠に自分の経験を入れれば、情報系の動画もずっと届くという。",
    ],
    "s4_cap": "5段階と2つの例。左は講義が引いた「詐欺の語り口」、右は話し手の「マーケティング的思考」動画で使った文。",
    "stages": [
        ("昔は", "貧しくて勉強もできなかった", "動画を上手に作れば視聴者は見てくれると思っていた"),
        ("ある日", "お金を稼ぐ原理に気づいた", "ビズカフェというチャンネルを見て、達人の動画が好まれると気づいた"),
        ("そこで", "その原理でお金を稼ぎ", "需要に合わせて達人のインタビューを入れて作った"),
        ("ついに", "金持ちになった", "再生数が1千から40〜50万まで伸びた"),
        ("それ以来", "善い影響を与えている", "動画企画では常に需要と供給をチェックする"),
    ],
    "s5_t": "キャラクター召喚 —— 欲求・恐れ・障害",
    "s5_p": [
        "本での名前は「インボケーション」。概念を説明するとき、その説明が誰のためのものか、キャラクターを1人作りそのキャラクターを通してレビューすると没入感が上がるという。",
        "大事なのはキャラクターの3つを先に決めること——欲求、恐れ、障害。この動画のキャラクターは、欲求=YouTubeで自分を知ってもらうこと、恐れ=再生数1千を超えられずそれが続くこと、障害=YouTubeの上手なやり方がまったく分からないこと。",
        "キャラクターを作ったうえで、段落を1つ書き終えるたびにキャラクターに憑依して読む。読むと質問が出て（「自分の状況と違うが？」）、その質問に答える形で次の段落を書く。これを繰り返すと視聴者が入り込める段落になる、という説明だ。",
    ],
    "s5_cap": "キャラクターの3軸と「憑依 → 質問 → 回答 → 次の段落」の循環。",
    "char3": [("欲求", "YouTubeで自分を知ってもらうこと"),
              ("恐れ", "再生数1千を超えられず、それが続くこと"),
              ("障害", "YouTubeの上手なやり方がまったく分からないこと")],
    "loop": ["段落を1つ書く", "キャラクターに憑依して読む", "質問が出る", "その質問に答える段落を書く"],
    "s6_t": "画面の作り —— 2つの枠と配色",
    "s6_p": [
        "画面は大きく2つの枠を行き来する。話し手のフルショットと、スライドの右上に話し手の小窓（ピクチャ・イン・ピクチャ）を重ねた枠。小窓は1920×1080で426×606px、左74.8%・上13.6%から始まる（幅22.2%、高さ56.1%）。",
        "暗い質感の板の上で、強調は黄色（#efc83d）、本文は白。上部に章のチップが横並びし、いまの章だけ鮮明で他はぼかされる。下中央に黒い字幕バーが付く。",
        "カット46、毎分5カット。発話が91.7%を占めるため画面が長く留まる区間が多い（最長72.2秒）。",
    ],
    "s6_cap": "2つの枠と配色。左：話し手フルショット（章チップ＋字幕バー）。右：スライド＋右上の話し手小窓。",
    "palette": [("#efc83d", "強調（段階ラベル）"), ("#ffffff", "本文"),
                ("#1c1c1c", "背景"), ("#7f766c", "壁・背景のグレー")],
    "s7_t": "出典 · 注意",
    "s7_items": [
        ("元の動画", "<a href=\"{u}\" target=\"_blank\" rel=\"noopener\">youtu.be/IWUdWl8Tv_I</a> · チャンネル 애드(ED) · 2026.12.25 公開 · 9分17秒。"),
        ("引用", "講義の内容は自動文字起こし（ローカル Whisper、332セグメント）をもとに要約した。原文は韓国語の話し言葉で、本ノートの文は圧縮したものだ。"),
        ("話し手の主張", "「AI で専門職は終わる」の逆張りで「いまが最高の機会」が30万回を超えた、「オフラインが未来」が通常の20倍、「YouTubeが未来」が平均10倍、「マーケティング的思考」が1千から40〜50万へ——いずれも動画内で話し手が述べた数字で、本ノートは検証していない。"),
        ("計測", "長さ・解像度・フレームレート・ビットレートは ffprobe、カット数は自動分解、発話時間と語節数はローカル Whisper、色と小窓の位置はフレーム画素の実測。"),
        ("権利", "画面の再現はすべて SVG の描き直し。動画ファイル、キャプチャ画像、話し手の顔写真は載せていない。権利者の申し出があれば下げる。"),
    ],
    "s7_note": "数値は動画ファイルと文字起こしから。チャンネルの実績値は話し手本人の主張。",
    "foot_left": "元の動画",
    "foot_right": "数値は動画ファイルとフレームの実測。非公式の個人ノート。",
    "credit": "解剖・整理：dogebi",
    "svg": {
        "s3": "6つの技法カード：一文、変化を見せる、共感、真心、ストーリー構造、キャラクター召喚。",
        "s4": "5段構造の表：昔は、ある日、そこで、ついに、それ以来と2つの例。",
        "s5": "キャラクター召喚：欲求・恐れ・障害の3枠と憑依-質問-回答-段落の循環。",
        "s6": "2つの画面枠：話し手フルショットとスライド＋右上の話し手小窓。",
        "s3head": "6つのストーリーテリング技法",
        "s4head": "5段構造",
        "scam": "詐欺の語り口", "mine": "自分の応用",
        "s5head": "キャラクター召喚", "loop_t": "憑依ループ",
        "s6a": "話し手フルショット", "s6b": "スライド + 小窓", "chips": "章チップ", "spk": "話し手", "pal": "配色",
        "sub": "字幕バー", "pip": "426×606 px · 左 74.8% / 上 13.6%",
    },
}

FONT = 'font-family="system-ui,-apple-system,Segoe UI,Noto Sans CJK SC,Noto Sans CJK JP,Noto Sans CJK KR,sans-serif"'
MONO = 'font-family="ui-monospace,Consolas,monospace"'


def esc(x):
    return html.escape(str(x))


def tech_svg(lang):
    t = T[lang]
    S = t["svg"]
    s = [f'<svg viewBox="0 0 800 470" role="img" aria-label="{esc(S["s3"])}" xmlns="http://www.w3.org/2000/svg" {FONT}>']
    s.append(f'<text x="20" y="30" font-size="15" font-weight="700" fill="var(--ink)">{esc(S["s3head"])}</text>')
    tech = t["tech"]
    for i, (name, one, ex) in enumerate(tech):
        col = i % 2
        row = i // 2
        x = 20 + col * 388
        y = 46 + row * 140
        s.append(f'<rect x="{x}" y="{y}" width="372" height="126" rx="8" fill="var(--card)" stroke="var(--rule)" stroke-width="1.2"/>')
        s.append(f'<rect x="{x}" y="{y}" width="5" height="126" rx="2.5" fill="var(--accent)"/>')
        s.append(f'<text x="{x + 18}" y="{y + 28}" font-size="11.5" fill="var(--ink-3)">{i + 1:02d}</text>')
        s.append(f'<text x="{x + 40}" y="{y + 29}" font-size="14" font-weight="700" fill="var(--ink)">{esc(name)}</text>')
        # wrap "one" at ~34 chars
        ow = _wrap(one, 36)
        for j, line in enumerate(ow[:2]):
            s.append(f'<text x="{x + 18}" y="{y + 56 + j * 18}" font-size="12" fill="var(--ink-2)">{esc(line)}</text>')
        ey = y + (100 if len(ow) > 1 else 82)
        exw = _wrap("↳ " + ex, 40)
        s.append(f'<text x="{x + 18}" y="{ey}" font-size="11.5" fill="var(--accent)">{esc(exw[0])}</text>')
        if len(exw) > 1:
            s.append(f'<text x="{x + 30}" y="{ey + 15}" font-size="11.5" fill="var(--accent)">{esc(exw[1])}</text>')
    s.append("</svg>")
    return "".join(s)


def _wrap(text, n):
    """CJK-friendly wrap: break on spaces, and allow breaking between CJK chars."""
    out = []
    cur = ""
    for ch in text:
        cur += ch
        if len(cur) >= n and (ch in " ，,、。·)" or len(cur) >= n + 4):
            out.append(cur)
            cur = ""
    if cur:
        out.append(cur)
    return out or [""]


def stage_svg(lang):
    t = T[lang]
    S = t["svg"]
    s = [f'<svg viewBox="0 0 800 430" role="img" aria-label="{esc(S["s4"])}" xmlns="http://www.w3.org/2000/svg" {FONT}>']
    s.append(f'<text x="20" y="22" font-size="15" font-weight="700" fill="var(--ink)">{esc(S["s4head"])}</text>')
    s.append(f'<text x="232" y="46" font-size="11" fill="var(--ink-3)">{esc(S["scam"])}</text>')
    s.append(f'<text x="470" y="46" font-size="11" fill="var(--ink-3)">{esc(S["mine"])}</text>')
    for i, (stage, scam, mine) in enumerate(t["stages"]):
        y = 54 + i * 74
        s.append(f'<rect x="20" y="{y}" width="760" height="64" rx="8" fill="{"var(--paper-2)" if i % 2 == 0 else "var(--card)"}" stroke="var(--rule)" stroke-width="1"/>')
        s.append(f'<text x="34" y="{y + 30}" font-size="14" font-weight="700" fill="var(--accent)">{esc(stage)}</text>')
        s.append(f'<text x="34" y="{y + 50}" font-size="10.5" fill="var(--ink-3)">{i + 1} / 5</text>')
        sw = _wrap(scam, 22)
        s.append(f'<text x="232" y="{y + 27}" font-size="11.5" fill="var(--ink-3)">{esc(sw[0])}</text>')
        if len(sw) > 1:
            s.append(f'<text x="232" y="{y + 43}" font-size="11.5" fill="var(--ink-3)">{esc(sw[1])}</text>')
        mw = _wrap(mine, 26)
        s.append(f'<text x="470" y="{y + 27}" font-size="12" fill="var(--ink)">{esc(mw[0])}</text>')
        if len(mw) > 1:
            s.append(f'<text x="470" y="{y + 44}" font-size="12" fill="var(--ink)">{esc(mw[1])}</text>')
        if i < 4:
            s.append(f'<path d="M400,{y + 66} L400,{y + 72}" stroke="var(--accent)" stroke-width="1.4"/>')
    s.append("</svg>")
    return "".join(s)


def char_svg(lang):
    t = T[lang]
    S = t["svg"]
    s = [f'<svg viewBox="0 0 800 268" role="img" aria-label="{esc(S["s5"])}" xmlns="http://www.w3.org/2000/svg" {FONT}>']
    s.append(f'<text x="20" y="28" font-size="15" font-weight="700" fill="var(--ink)">{esc(S["s5head"])}</text>')
    for i, (k, v) in enumerate(t["char3"]):
        y = 44 + i * 72
        s.append(f'<rect x="20" y="{y}" width="360" height="60" rx="8" fill="var(--card)" stroke="var(--rule)" stroke-width="1.2"/>')
        s.append(f'<rect x="20" y="{y}" width="5" height="60" rx="2.5" fill="var(--accent)"/>')
        s.append(f'<text x="38" y="{y + 26}" font-size="13" font-weight="700" fill="var(--ink)">{esc(k)}</text>')
        s.append(f'<text x="38" y="{y + 46}" font-size="11.5" fill="var(--ink-2)">{esc(_wrap(v, 34)[0])}</text>')
        s.append(f'<path d="M382,{y + 30} L420,{y + 30}" stroke="var(--accent)" stroke-width="1.4"/>')
    # character box + loop
    s.append('<rect x="422" y="44" width="358" height="204" rx="8" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="1.2"/>')
    s.append(f'<text x="438" y="70" font-size="11.5" fill="var(--ink-3)">{esc(S["loop_t"])}</text>')
    for i, step in enumerate(t["loop"]):
        y = 104 + i * 30
        s.append(f'<circle cx="444" cy="{y - 4}" r="3.2" fill="var(--accent)"/>')
        s.append(f'<text x="456" y="{y}" font-size="12" fill="var(--ink)">{esc(step)}</text>')
        if i < len(t["loop"]) - 1:
            s.append(f'<path d="M444,{y} L444,{y + 18}" stroke="var(--rule)" stroke-width="1.2"/>')
    # return arrow from last step back to first
    s.append('<path d="M756,194 L756,222 L444,222 L444,200" fill="none" stroke="var(--accent)" stroke-width="1.3" stroke-dasharray="4 3"/>')
    s.append('<path d="M440,204 L444,196 L448,204 z" fill="var(--accent)"/>')
    s.append(f'<text x="592" y="238" font-size="10.5" text-anchor="middle" fill="var(--ink-3)">↻</text>')
    s.append("</svg>")
    return "".join(s)


def layout_svg(lang):
    t = T[lang]
    S = t["svg"]
    s = [f'<svg viewBox="0 0 800 480" role="img" aria-label="{esc(S["s6"])}" xmlns="http://www.w3.org/2000/svg" {FONT}>']
    # left frame: presenter full
    s.append(f'<text x="20" y="24" font-size="12.5" font-weight="700" fill="var(--ink)">{esc(S["s6a"])}</text>')
    s.append('<rect x="20" y="34" width="370" height="208" rx="6" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="1.2"/>')
    # chips
    s.append('<rect x="34" y="44" width="60" height="14" rx="4" fill="var(--ink)"/>')
    s.append('<rect x="98" y="44" width="88" height="14" rx="4" fill="var(--rule)"/>')
    s.append('<rect x="190" y="44" width="46" height="14" rx="4" fill="var(--rule)"/>')
    s.append('<rect x="240" y="44" width="46" height="14" rx="4" fill="var(--rule)"/>')
    s.append(f'<text x="46" y="55" font-size="8" fill="var(--paper)">1</text>')
    # presenter silhouette (abstract: box + shoulders) - no face
    s.append('<rect x="150" y="96" width="110" height="96" rx="6" fill="var(--rule)" opacity="0.55"/>')
    s.append('<path d="M160,192 q45,-40 90,0 z" fill="var(--rule)" opacity="0.8"/>')
    s.append(f'<text x="205" y="150" font-size="10.5" text-anchor="middle" fill="var(--ink-3)">{esc(S["spk"])}</text>')
    # subtitle bar
    s.append('<rect x="86" y="206" width="238" height="22" rx="6" fill="var(--ink)" opacity="0.9"/>')
    s.append(f'<text x="205" y="221" font-size="9" text-anchor="middle" fill="var(--paper)">{esc(S["sub"])}</text>')
    # right frame: slide + PiP
    s.append(f'<text x="420" y="24" font-size="12.5" font-weight="700" fill="var(--ink)">{esc(S["s6b"])}</text>')
    s.append('<rect x="420" y="34" width="360" height="203" rx="6" fill="var(--ink)" stroke="var(--rule)" stroke-width="1.2"/>')
    s.append('<rect x="440" y="60" width="120" height="16" rx="3" fill="var(--accent)" opacity="0.9"/>')
    s.append('<rect x="440" y="86" width="200" height="12" rx="3" fill="var(--paper)" opacity="0.75"/>')
    s.append('<rect x="440" y="106" width="170" height="12" rx="3" fill="var(--paper)" opacity="0.45"/>')
    s.append('<rect x="440" y="126" width="190" height="12" rx="3" fill="var(--paper)" opacity="0.45"/>')
    # PiP box: left 74.8% top 13.6% of frame (360x203)
    px = 420 + 0.748 * 360
    py = 34 + 0.136 * 203
    pw = 0.222 * 360
    ph = 0.561 * 203
    s.append(f'<rect x="{px:.1f}" y="{py:.1f}" width="{pw:.1f}" height="{ph:.1f}" rx="5" fill="var(--paper-2)" stroke="var(--paper)" stroke-width="1.8"/>')
    s.append(f'<text x="{px + pw / 2:.1f}" y="{py + ph / 2 + 3:.1f}" font-size="9" text-anchor="middle" fill="var(--ink-3)">PiP</text>')
    s.append('<rect x="490" y="206" width="200" height="22" rx="6" fill="var(--paper)" opacity="0.9"/>')
    s.append(f'<text x="590" y="221" font-size="9" text-anchor="middle" fill="var(--ink)">{esc(S["sub"])}</text>')
    s.append(f'<text x="420" y="256" font-size="10" fill="var(--ink-3)">{esc(S["pip"])}</text>')
    # palette strip
    pal = t["palette"]
    s.append(f'<text x="20" y="290" font-size="12.5" font-weight="700" fill="var(--ink)">{esc(S["pal"])}</text>')
    for i, (hexv, label) in enumerate(pal):
        x = 20 + i * 195
        s.append(f'<rect x="{x}" y="302" width="180" height="46" rx="6" fill="{hexv}" stroke="var(--rule)" stroke-width="1"/>')
        s.append(f'<text x="{x + 10}" y="326" font-size="11.5" {MONO} fill="{"var(--ink)" if hexv not in ("#1c1c1c",) else "var(--paper)"}">{hexv}</text>')
        s.append(f'<text x="{x}" y="366" font-size="11" fill="var(--ink-3)">{esc(label)}</text>')
    # chapter chip row sample
    s.append(f'<text x="20" y="404" font-size="12" font-weight="700" fill="var(--ink)">{esc(S["chips"])}</text>')
    cx = 20
    widths = [56, 96, 44, 44, 58, 78, 78]
    for i, w in enumerate(widths):
        fill = "var(--ink)" if i == 0 else "var(--rule)"
        s.append(f'<rect x="{cx}" y="416" width="{w}" height="20" rx="5" fill="{fill}"/>')
        s.append(f'<text x="{cx + 8}" y="430" font-size="9.5" fill="var(--paper)">{i + 1}</text>')
        cx += w + 8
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

    # 01
    h.append('<section id="s1">')
    h.append(f'<h2><span class="num">01</span>{esc(t["s1_t"])}</h2>')
    for p in t["s1_p"]:
        h.append(f"<p>{esc(p)}</p>")
    h.append('<div class="kpis">' + "".join(
        f'<div class="kpi"><span class="v">{esc(v)}</span><span class="k">{esc(k)}</span></div>'
        for v, k in t["kpis"]) + "</div>")
    h.append(f'<p class="note">{esc(t["s1_note"])}</p>')
    h.append("</section>")

    # 02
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

    mut_label = {"ko": "어절", "en": "eojeol", "zh": "词节", "ja": "語節"}[lang]
    sec_label = {"ko": "초", "en": "s", "zh": "秒", "ja": "秒"}[lang]
    h.append(f'<h3>{esc(t["s2_bar_t"])}</h3>')
    h.append('<div class="chartbar">')
    for i, (st, dur, words) in enumerate(CH):
        pct = dur / 105.0 * 100
        h.append(f'<div class="bar-row"><div class="label"><b>{esc(t["ch_names"][i])}</b> '
                 f'<span class="small">{st}</span></div>'
                 f'<div class="bar-track"><div class="bar-fill" style="width:{pct:.1f}%"></div></div>'
                 f'<div class="val">{dur:g}{sec_label} · {words}{mut_label}</div></div>')
    h.append("</div>")
    h.append('<div class="timeline">' + "".join(
        f'<div class="tl-row"><span class="tl-time">{ch[0]}</span><span class="tl-title">{esc(t["ch_names"][i])}</span>'
        f'<span class="tl-desc">{esc(t["ch_desc"][i])}</span></div>' for i, ch in enumerate(CH)) + "</div>")
    h.append(f'<p class="note">{esc(t["s2_tl_note"])}</p>')
    h.append("</section>")

    # 03
    h.append('<section id="s3">')
    h.append(f'<h2><span class="num">03</span>{esc(t["s3_t"])}</h2>')
    for p in t["s3_p"]:
        h.append(f"<p>{esc(p)}</p>")
    h.append(f'<div class="chartwrap">{tech_svg(lang)}</div>')
    h.append(f'<p class="note">{esc(t["s3_cap"])}</p>')
    h.append("</section>")

    # 04
    h.append('<section id="s4">')
    h.append(f'<h2><span class="num">04</span>{esc(t["s4_t"])}</h2>')
    for p in t["s4_p"]:
        h.append(f"<p>{esc(p)}</p>")
    h.append(f'<div class="chartwrap">{stage_svg(lang)}</div>')
    h.append(f'<p class="note">{esc(t["s4_cap"])}</p>')
    h.append("</section>")

    # 05
    h.append('<section id="s5">')
    h.append(f'<h2><span class="num">05</span>{esc(t["s5_t"])}</h2>')
    for p in t["s5_p"]:
        h.append(f"<p>{esc(p)}</p>")
    h.append(f'<div class="chartwrap">{char_svg(lang)}</div>')
    h.append(f'<p class="note">{esc(t["s5_cap"])}</p>')
    h.append("</section>")

    # 06
    h.append('<section id="s6">')
    h.append(f'<h2><span class="num">06</span>{esc(t["s6_t"])}</h2>')
    for p in t["s6_p"]:
        h.append(f"<p>{esc(p)}</p>")
    h.append(f'<div class="chartwrap">{layout_svg(lang)}</div>')
    h.append(f'<p class="note">{esc(t["s6_cap"])}</p>')
    h.append("</section>")

    # 07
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
          f'<a href="{SRC_URL}" target="_blank" rel="noopener">YouTube · 애드(ED)</a><br>'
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
