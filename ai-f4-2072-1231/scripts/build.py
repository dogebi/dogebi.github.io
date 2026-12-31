#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the 4-locale teardown page for the 13 s X clip 「硅谷AI巨头F4 差点带我们去了2072年」 (@0x_Jay7).

Every visual is an inline <svg> drawn here (no photos, no frames, no faces).
Run: python3 scripts/build.py
"""
import html
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SLUG = "ai-f4-2072-1231"
OWNER = "dogebi"
LANGS = ["ko", "en", "zh", "ja"]
DATE = "2026.12.31"
SRC_URL = "https://x.com/0x_Jay7/status/2138473839751553075"

# measured (ffprobe, the automatic breakdown, pixel + audio measurement)
DUR = "13.0"
FPS = 24
FRAMES = 312
MEAN_DELTA = 2.11
PEAK_DELTA = 5.53
PEAK_T = 7.2
# per-0.5 s mean absolute frame diff, 10 fps, 90x160 RGB
DELTAS = [1.35, 2.13, 2.87, 2.67, 3.19, 3.08, 2.19, 1.80, 0.81, 0.64, 1.43, 3.23,
          4.20, 3.59, 4.26, 2.92, 2.46, 1.67, 0.56, 0.92, 1.22, 1.83, 1.46, 1.92,
          1.45, 0.75]
# per-0.5 s RMS level in dBFS (16 kHz mono)
LEVELS = [-38.4, -24.6, -25.8, -26.6, -26.3, -23.2, -24.5, -32.9, -53.8, -56.6,
          -47.5, -44.3, -43.5, -41.6, -40.3, -41.6, -47.7, -55.7, -65.2, -51.8,
          -51.3, -26.3, -26.6, -42.7, -60.2, -65.1]

T = {}

T["ko"] = {
    "title": "실리콘밸리 AI 거물 F4, 하마터면 2072년 — 13초 X 클립 해부",
    "desc": "X @0x_Jay7의 13초 AI 영상 해부: 파자마 차림의 네 사람이 초 숫자 2072를 들고 있다가 한 사람이 자리를 옮겨 2027이 된다. 장면을 SVG로 다시 그리고 측정값을 정리했다.",
    "kicker": "영상 해부 노트 · X @0x_Jay7 · 2026.12.31",
    "h1": "촛불 숫자가<br>2072에서 2027로,<br><em>한 사람이 옮겨 앉는 걸음에</em>",
    "lede": "13초짜리 세로 영상이다. 호텔 침대 위에 파자마 차림의 남자 넷이 무릎을 꿇고 앉아 각자 촛불 숫자를 하나씩 들고 있다 — 2, 0, 7, 2. 잠시 서로를 쳐다보다가, 오른쪽 끝에 있던 사람이 네 발로 기어와 셋째 자리와 몸을 바꾼다. 숫자는 2, 0, 2, 7이 된다. 넷이 함께 촛불을 불고 연기가 오른다.",
    "meta": [
        ("원본", "X · 勇敢牛牛 (@0x_Jay7)<br>「硅谷AI巨头F4 差点带我们去了2072年」"),
        ("공개", "2026.12.31 · 13.0초<br>720×1280 (9:16 세로) · 24fps"),
        ("반응", "조회 2,780 · 좋아요 27 · 리포스트 3 (수집 시점)"),
        ("소리", "배경 음악 + 짧은 허밍·입김 — 나레이션 없음"),
    ],
    "toc": ["한눈에", "영상 해부", "장면 ① 2072", "장면 ② 2027", "움직임과 소리", "무엇을 말하나", "생성 흔적과 출처"],
    "s1_t": "한눈에",
    "s1_p": ["설명도 자막도 없는 한 장면짜리 소품극이다. 말은 없고, 무릎 꿇은 네 사람이 촛불 숫자 네 개로 연도를 만들고, 그중 한 명이 자리를 옮기는 것으로 연도를 바꾼다. 게시물의 설명은 한 줄이다 — 「硅谷AI巨头F4 差点带我们去了2072年」(실리콘밸리 AI 거물 F4, 하마터면 우리를 2072년으로 데려갈 뻔했다)."],
    "kpis": [("13.0초", "영상 길이"), ("720×1280", "9:16 세로 · 24fps"),
             ("1컷", "자동 검출 샷 (무편집)"), ("2072→2027", "촛불 숫자")],
    "s1_note": "수치는 영상 파일을 직접 측정한 값과 화면에 보이는 숫자에서만 가져왔다. 인물의 이름은 게시물이 밝히지 않아 이 노트에서도 단정하지 않는다.",
    "s2_t": "영상 해부",
    "s2_p": ["세로형 한 장면이다. 카메라는 고정, 컷은 없다. 호텔 침실 풍의 따뜻한 조명 — 침대 헤드보드와 벽등, 협탁, 그리고 흰 침구 이외에는 배경이 거의 없다. 등장인물 넷 모두 파란 줄무늬 파자마 차림이다."],
    "s2_rows": [
        ("길이 / 해상도", "13.0초 · 720×1280 (9:16) · 24fps 고정 · 312프레임", "ffprobe"),
        ("코덱 / 비트레이트", "h264 791 kbps + aac 128 kbps · 1.50 MB", "ffprobe"),
        ("자동 검출 샷", "1개 (0.0–13.0초) · 컷·전환 없음", "자동 분해 결과"),
        ("제작 방식", "AI 생성 영상 100% (확신도 0.699)", "자동 분류"),
        ("화면 텍스트", "없음 — 자막·제목·로고 없음", "단일 프레임 육안 판독"),
        ("색", "따뜻한 베이지 계열 · 평균 RGB (173,141,128) · 파자마 파랑 ≈ #8888a8", "프레임 색 분포"),
        ("움직임", "평균 프레임 델타 2.11 · 최대 5.53 (7.2초)", "10fps 90×160 RGB"),
        ("소리", "평균 −30.2 dBFS · 최대 −7.9 dBFS · 무음 비율 9.8%", "ffmpeg volumedetect"),
    ],
    "s2_note": "자동 분류(AI 생성 영상 100%, 확신도 0.699)는 픽셀 통계 기반 추정이다. 인물의 얼굴 생김새·조명·동선이 모두 AI 티를 내지만, 그것은 자동 수치가 아니라 본 노트의 육안 관찰이다.",
    "s2_tl_t": "장면 흐름 (시간순)",
    "tl": [
        ("0.0", "셋업", "네 사람이 무릎 꿇고 촛불 숫자 2·0·7·2를 든다"),
        ("3.0", "눈치", "서로를 쳐다보고, 오른쪽 끝 사람이 자기 숫자를 내려다본다"),
        ("5.0", "이동", "오른쪽 끝 사람이 기어서 셋째 자리로 넘어간다 (최대 움직임 7.2초)"),
        ("8.0", "스왑 완료", "자리 교환 — 숫자가 2·0·2·7로 읽힌다"),
        ("10.5", "촛불", "넷이 함께 몸을 기울여 촛불을 분다 (소리 레벨 상승)"),
        ("12.0", "연기", "촛불이 꺼지고 연기가 오르며 카메라를 보고 웃는다"),
    ],
    "s2_tl_note": "타임코드는 0.5초 간격 단일 프레임을 눈으로 확인해 잡았다(±0.3초).",
    "s3_t": "장면 ① — 숫자 2072",
    "s3_p": [
        "0초에서 5초까지 네 사람은 어깨를 맞대고 나란히 무릎을 꿇고 있다. 왼쪽부터 숫자 2, 0, 7, 2. 각자 숫자를 양손으로 조심스레 잡고 있고, 숫자 위에는 작은 촛불이 하나씩 붙어 있다.",
        "숫자는 흰색 입체 객체이고 좌우 순서대로 읽으면 2072년이 된다. 네 사람 얼굴은 모두 실존 공인을 닮은 AI 생성 초상인데, 게시물은 이들을 '硅谷AI巨头F4'(실리콘밸리 AI 거물 4인)라고만 부른다.",
    ],
    "s3_cap": "0~5초 화면의 재구성(정면 배치). 인물의 얼굴과 손은 그리지 않았고(초상권), 자리와 숫자만 블록과 타일로 옮겼다.",
    "s4_t": "장면 ② — 한 사람이 옮겨 앉으면 2027",
    "s4_p": [
        "3초 무렵부터 네 사람은 서로를 살피기 시작한다. 오른쪽 끝(2를 든 사람)이 자기 숫자를 한번 내려다보더니, 5초를 넘기며 침대 위를 기어서 셋째 자리로 들어간다. 이 구간에서 화면 움직임이 가장 크다 — 프레임 델타 최대 5.53(7.2초).",
        "그 사람이 셋째 자리에 앉고 원래 셋째였던 사람(7을 든 사람)이 오른쪽 끝으로 밀리면서, 숫자 순서가 2·0·2·7로 바뀐다. 같은 네 개의 숫자 타일이, 사람 두 명의 자리만 바꿔서 다른 연도가 되는 셈이다.",
        "10초를 넘기면 넷이 함께 몸을 기울여 촛불을 분다. 숫자 위의 촛불이 모두 꺼지고, 12초부터는 연기가 위로 길게 오른다. 마지막 프레임까지 네 사람은 카메라를 향해 웃는다.",
    ],
    "s4_cap": "자리 교환 전후의 배치. 3번과 4번이 바뀌고, 그 결과 읽히는 숫자가 2072 → 2027이 된다.",
    "s5_t": "움직임과 소리",
    "s5_p": ["움직임은 세 덩어리다. 0~3초(서로 눈치), 5~8초(자리 이동), 10~12초(촛불 끄기). 그 사이 4~5초와 9~10초는 거의 정지에 가깝다."],
    "s5_cap": "10fps로 뽑은 프레임 사이 평균 차이를 0.5초씩 묶은 그래프. 가장 큰 값은 7.2초(단일 최대 5.53) — 자리 이동이 끝나는 순간이다.",
    "s5_p2": ["소리는 배경 음악이 깔리고, 시작 부분에 짧은 허밍 같은 소리('嗯嗯嗯'로 자동 인식)가 붙는다. 10~11초에 다시 레벨이 올라가는데, 촛불을 부는 소리·웃음으로 보인다. 나레이션은 없다 — 음성 인식 결과도 '*music*'과 짧은 감탄뿐이다."],
    "s5_cap2": "위: 영상에서 잰 팔레트(24단계로 묶은 뒤 최빈값). 아래: 0.5초 단위 오디오 레벨(dBFS) — 시작 3초와 10~11초가 뾰족하다.",
    "s6_t": "무엇을 말하나 — 두 가지 읽기",
    "s6_p": [
        "게시물의 문장은 「硅谷AI巨头F4 差点带我们去了2072年」 — '실리콘밸리 AI 거물 F4, 하마터면 우리를 2072년으로 데려갈 뻔했다'. 여기까지가 원문이고, 아래 두 해석은 이 노트의 풀이다.",
        "① 연도 타일을 두 사람이 바꿔 드는 것만으로 2072가 2027로 바뀐다 — 거대한 예측도 자리 하나만 옮기면 다음 해가 된다는 말장난. 2072와 2027은 같은 네 글자를 순서만 바꾼 수다.",
        "② '거물 F4'가 우리를 데려간 해가 2072년, 즉 아득한 미래였는데, 한 사람이 한 걸음 옮기자 2027년(바로 내년)이 된다. AI 일정이 얼마든지 당겨질 수 있다는, 혹은 아직 손 안에 있는 '내년'이라는 양면으로 읽힌다.",
    ],
    "s6_note": "게시물은 해석을 적지 않았다. ①과 ②는 이 노트가 촛불 숫자와 동선에서 읽어 낸 해설이며, 원작자의 의도로 단정하지 않는다.",
    "s7_t": "생성 흔적과 출처",
    "s7_items": [
        ("원본 게시물", "<a href=\"{u}\" target=\"_blank\" rel=\"noopener\">x.com/0x_Jay7/status/2138473839751553075</a> · 작성자 勇敢牛牛 (@0x_Jay7) · 2026.12.31. 설명란 원문: 「硅谷AI巨头F4  差点带我们去了2072年」."),
        ("인물", "네 사람의 얼굴은 실존 공인의 얼굴을 닮은 AI 생성 이미지다. 게시물은 인물의 이름을 적지 않았고, 이 노트도 이름을 단정하지 않았으며 얼굴·초상은 그리지 않았다."),
        ("AI 흔적 (육안)", "컷 없이 13초 한 장면(자동 검출 1샷) · 6초 무렵 기어가는 사람의 촛불 숫자가 글자 형태를 잃고 흰 덩어리로 뭉개짐 · 네 사람이 같은 파자마·같은 조명으로 만들어짐 · 자동 분류 AI 생성 영상 100%(0.699)."),
        ("측정", "길이·해상도·프레임레이트·비트레이트는 ffprobe, 샷 수와 제작 방식 분류는 자동 분해 결과, 팔레트·프레임 델타·오디오 레벨은 프레임/오디오 측정값이다."),
        ("권리", "화면 재현은 모두 SVG 재구성이며 원본 영상 파일, 프레임 이미지, 인물의 얼굴은 싣지 않았다(초상권). 권리자가 요청하면 이 페이지를 내린다."),
        ("검증", "나레이션이 없는 클립이라 인용은 게시물 설명과 화면 숫자뿐이다. 이 노트는 독립 검증되지 않았다."),
    ],
    "s7_note": "수치는 영상 안에서만 가져왔다.",
    "foot_left": "원본 영상",
    "foot_right": "측정값은 영상 파일과 프레임·오디오에서 직접 잰 값. 비공식 개인 노트.",
    "credit": "영상 해부 · 정리: dogebi",
    "svg": {
        "s1": "재구성: 네 사람이 무릎 꿇고 촛불 숫자 2, 0, 7, 2를 들어 2072년을 만든다.",
        "s2": "재구성: 3번과 4번 자리가 바뀌어 숫자가 2, 0, 2, 7이 된다.",
        "s3": "0.5초 단위 프레임 변화 막대 그래프, 최대는 7.2초.",
        "s4": "팔레트 막대와 0.5초 단위 오디오 레벨 막대.",
        "who": "인물", "digit": "숫자", "bed": "침대",
        "before": "교환 전", "after": "교환 후",
        "pal": "영상 팔레트 (측정)", "aud": "오디오 레벨 (dBFS, 0.5초 평균)",
        "mot": "프레임 변화 (0.5초 평균)", "sec": "초",
    },
}

T["en"] = {
    "title": "Four Silicon Valley AI giants nearly took us to 2072 — a 13-second X clip, taken apart",
    "desc": "Teardown of @0x_Jay7's 13-second AI clip: four men in pajamas hold candle digits 2-0-7-2, then one crawls over and swaps places so it reads 2027. The scenes are redrawn as SVG with measured numbers.",
    "kicker": "Video teardown note · X @0x_Jay7 · 2026.12.31",
    "h1": "The candle digits go<br>from 2072 to 2027 —<br><em>in one man's move</em>",
    "lede": "A 13-second vertical clip. Four men in striped pajamas kneel on a hotel bed, each holding one candle digit: 2, 0, 7, 2. They glance at each other, then the man on the far right crawls over and swaps seats with the third. The digits now read 2, 0, 2, 7. All four lean in and blow the candles out together; smoke rises.",
    "meta": [
        ("Source", "X · 勇敢牛牛 (@0x_Jay7)<br>「硅谷AI巨头F4 差点带我们去了2072年」"),
        ("Posted", "2026.12.31 · 13.0 s<br>720×1280 (9:16 vertical) · 24 fps"),
        ("Reach", "2,780 views · 27 likes · 3 reposts (at capture)"),
        ("Audio", "background music plus a short hum/blow — no narration"),
    ],
    "toc": ["At a glance", "Anatomy", "Scene ① 2072", "Scene ② 2027", "Motion & sound", "What it says", "Tells & sources"],
    "s1_t": "At a glance",
    "s1_p": ["A one-set sight gag with no captions and no words. Four kneeling men build a year out of four candle digits, and one of them changes seats to change the year. The post's whole caption is one line — 「硅谷AI巨头F4 差点带我们去了2072年」 (\"Silicon Valley AI giants F4 nearly took us to the year 2072\")."],
    "kpis": [("13.0 s", "length"), ("720×1280", "9:16 vertical · 24 fps"),
             ("1 shot", "automatic shot count (uncut)"), ("2072 → 2027", "candle digits")],
    "s1_note": "Every figure comes from measuring the video file or from the digits on screen. The post does not name the people, so this note does not either.",
    "s2_t": "Anatomy of the clip",
    "s2_p": ["One vertical set-up. The camera is locked off and there is no cut. Warm hotel-bedroom lighting, a padded headboard, bedside lamps and white linen — little else in frame. All four wear blue striped pajamas."],
    "s2_rows": [
        ("Length / frame size", "13.0 s · 720×1280 (9:16) · constant 24 fps · 312 frames", "ffprobe"),
        ("Codec / bitrate", "h264 791 kbps + aac 128 kbps · 1.50 MB", "ffprobe"),
        ("Detected shots", "1 (0.0–13.0 s) · no cuts or transitions", "automatic breakdown"),
        ("Production", "AI-generated video 100% (confidence 0.699)", "classifier"),
        ("On-screen text", "none — no captions, title or logo", "single-frame read"),
        ("Colour", "warm beige, mean RGB (173,141,128) · pajama blue ≈ #8888a8", "frame colour histogram"),
        ("Motion", "mean frame delta 2.11 · peak 5.53 (7.2 s)", "10 fps, 90×160 RGB"),
        ("Audio", "mean −30.2 dBFS · peak −7.9 dBFS · silence 9.8%", "ffmpeg volumedetect"),
    ],
    "s2_note": "The automatic split (AI-generated video 100%, confidence 0.699) is a pixel-statistics estimate. The faces, the lighting and the movement all read as AI by eye, but that last part is this note's observation, not a measured number.",
    "s2_tl_t": "Timeline (in seconds)",
    "tl": [
        ("0.0", "Set-up", "four men kneel holding candle digits 2 · 0 · 7 · 2"),
        ("3.0", "Sizing up", "they look at each other; the far-right man looks down at his digit"),
        ("5.0", "The move", "he crawls over to the third seat (peak motion 7.2 s)"),
        ("8.0", "Swapped", "the reading becomes 2 · 0 · 2 · 7"),
        ("10.5", "Blowing", "all four lean in and blow the candles out (audio level rises)"),
        ("12.0", "Smoke", "the candles are out, smoke rises, they smile at camera"),
    ],
    "s2_tl_note": "Timestamps were read off single frames sampled every 0.5 s (±0.3 s).",
    "s3_t": "Scene ① — the digits read 2072",
    "s3_p": [
        "From 0 to 5 seconds the four kneel shoulder to shoulder. Left to right the digits are 2, 0, 7, 2. Each man holds his digit carefully in both hands, and a small flame sits on top of each.",
        "The digits are white three-dimensional objects; read left to right they spell the year 2072. All four faces are AI-generated likenesses of real public figures, and the post calls them only 「硅谷AI巨头F4」 (\"the Silicon Valley AI giants, four of them\").",
    ],
    "s3_cap": "Reconstruction of the 0–5 s frame (frontal arrangement). Faces and hands are not drawn (portrait rights); only seats and digits are translated into blocks and tiles.",
    "s4_t": "Scene ② — one man moves and it reads 2027",
    "s4_p": [
        "From about 3 seconds the four start checking on each other. The man on the far right (holding the 2) looks down at his digit once, then past 5 seconds crawls across the bed into the third seat. This is where the picture moves most — peak frame delta 5.53 at 7.2 s.",
        "He settles into the third seat and the man who was third (holding the 7) ends up on the far right, so the digits read 2 · 0 · 2 · 7. Same four tiles, two people changed seats, and the year becomes a different year.",
        "Past 10 seconds all four lean in and blow the candles out together. Every flame goes out and from 12 seconds the smoke rises in long threads. To the last frame they are smiling at the camera.",
    ],
    "s4_cap": "The arrangement before and after the swap: seats 3 and 4 trade places, and the number read off the tiles changes from 2072 to 2027.",
    "s5_t": "Motion and sound",
    "s5_p": ["The motion comes in three bursts: 0–3 s (glancing at each other), 5–8 s (the seat change), 10–12 s (blowing out the candles). In between, 4–5 s and 9–10 s are nearly still."],
    "s5_cap": "Mean difference between frames sampled at 10 fps, bucketed into 0.5 s. The largest value is at 7.2 s (single-frame max 5.53) — the moment the seat change lands.",
    "s5_p2": ["The audio is background music plus a short hum at the head of the clip (auto-transcribed as 嗯嗯嗯). The level rises again at 10–11 s — the blowing and laughter. There is no narration: speech recognition returns only '*music*' and a short interjection."],
    "s5_cap2": "Top: the palette measured from the frames (quantised to 24 levels, modal values). Bottom: audio level in dBFS per 0.5 s — sharp at the first three seconds and again at 10–11 s.",
    "s6_t": "What it is saying — two readings",
    "s6_p": [
        "The post's line is 「硅谷AI巨头F4 差点带我们去了2072年」 — \"Silicon Valley AI giants F4 nearly took us to the year 2072\". That is the whole text; the two readings below are this note's.",
        "① Two men trading places is enough to turn 2072 into 2027 — a pun: grand predictions move one seat and become next year. 2072 and 2027 are the same four digits in a different order.",
        "② The year the 'F4' nearly took us to, 2072, is the far future; one man steps over and it becomes 2027, i.e. next year. It reads either as an AI timeline being pulled forward, or as 'next year is still in our hands'.",
    ],
    "s6_note": "The post gives no interpretation. Readings ① and ② are this note's reading of the candle digits and the movement; they are not asserted as the author's intent.",
    "s7_t": "Tells and sources",
    "s7_items": [
        ("Source post", "<a href=\"{u}\" target=\"_blank\" rel=\"noopener\">x.com/0x_Jay7/status/2138473839751553075</a> · author 勇敢牛牛 (@0x_Jay7) · 2026.12.31. Post text: 「硅谷AI巨头F4  差点带我们去了2072年」."),
        ("People", "The four faces are AI-generated images resembling real public figures. The post does not name them, so this note does not either, and no face or likeness is drawn here."),
        ("AI tells (by eye)", "one unbroken 13-second shot (automatic count: 1) · around 6 s the crawling man's candle digit loses its shape and smears into a white blob · all four share the same pajamas and the same lighting · automatic classifier: AI-generated video 100% (0.699)."),
        ("Measurement", "length, frame size, frame rate and bitrate from ffprobe; shot count and production split from the automatic breakdown; palette, frame deltas and audio levels from pixel/audio measurements."),
        ("Rights", "Every reconstruction is an SVG redraw; the source file, frame images and the people's faces are not reproduced (portrait rights). This page comes down if the rights holder asks."),
        ("Verification", "There is no narration, so the only quotations are the post text and the digits on screen. This note is not independently verified."),
    ],
    "s7_note": "No figure on this page comes from outside the video.",
    "foot_left": "Source video",
    "foot_right": "Figures measured from the video file, frames and audio. An unofficial personal note.",
    "credit": "Teardown: dogebi",
    "svg": {
        "s1": "Reconstruction: four men kneel holding candle digits 2, 0, 7, 2, spelling the year 2072.",
        "s2": "Reconstruction: seats 3 and 4 swap, so the digits read 2, 0, 2, 7.",
        "s3": "Bar graph of frame change per 0.5 seconds; the peak is at 7.2 s.",
        "s4": "Palette swatches and audio level bars per 0.5 seconds.",
        "who": "person", "digit": "digit", "bed": "bed",
        "before": "before the swap", "after": "after the swap",
        "pal": "measured palette", "aud": "audio level (dBFS, 0.5 s mean)",
        "mot": "frame change (0.5 s mean)", "sec": "s",
    },
}

T["zh"] = {
    "title": "硅谷AI巨头F4 差点带我们去了2072年 — 13 秒 X 视频拆解",
    "desc": "X @0x_Jay7 的 13 秒 AI 视频拆解：四个穿睡衣的人举着蜡烛数字 2-0-7-2，其中一人挪了位置，数字变成 2-0-2-7。画面用 SVG 重绘，并附实测数值。",
    "kicker": "视频拆解笔记 · X @0x_Jay7 · 2026.12.31",
    "h1": "蜡烛数字从 2072 变成 2027，<br><em>只靠一个人挪了位置</em>",
    "lede": "一条 13 秒的竖屏短片。酒店床上，四个穿条纹睡衣的男人并排跪着，各自举一个蜡烛数字：2、0、7、2。互相看了几眼之后，最右边的人爬过去和第三个人换了位置，数字于是读成 2、0、2、7。四个人一起凑过去吹灭蜡烛，烟往上升。",
    "meta": [
        ("出处", "X · 勇敢牛牛（@0x_Jay7）<br>「硅谷AI巨头F4 差点带我们去了2072年」"),
        ("发布", "2026.12.31 · 13.0 秒<br>720×1280（9:16 竖屏）· 24fps"),
        ("互动", "查看 2,780 · 喜欢 27 · 转发 3（采集时）"),
        ("声音", "背景音乐 + 开头一小段哼声、吹蜡烛声 — 无旁白"),
    ],
    "toc": ["一览", "视频解剖", "场景 ① 2072", "场景 ② 2027", "动态与声音", "它在说什么", "生成痕迹与来源"],
    "s1_t": "一览",
    "s1_p": ["一镜到底的小品，没有字幕也没有台词。四个跪着的人用四个蜡烛数字拼出一个年份，其中一个人换了座位，年份就换了一个。帖子的文字只有一行：「硅谷AI巨头F4 差点带我们去了2072年」。"],
    "kpis": [("13.0 秒", "时长"), ("720×1280", "9:16 竖屏 · 24fps"),
             ("1 个镜头", "自动检测镜头（无剪辑）"), ("2072 → 2027", "蜡烛数字")],
    "s1_note": "数值都来自对视频文件的直接测量和画面上的数字。帖子没有点出人物姓名，本笔记也不做断定。",
    "s2_t": "视频解剖",
    "s2_p": ["竖屏单场景。机位固定，没有剪辑。暖色酒店卧室光——床头板、壁灯、床头柜和白色床品，除此之外背景几乎没有别的东西。四个人都穿蓝色条纹睡衣。"],
    "s2_rows": [
        ("时长 / 分辨率", "13.0 秒 · 720×1280（9:16）· 恒定 24fps · 312 帧", "ffprobe"),
        ("编码 / 码率", "h264 791 kbps + aac 128 kbps · 1.50 MB", "ffprobe"),
        ("自动检测镜头", "1 个（0.0–13.0 秒）· 无切换", "自动分解结果"),
        ("制作方式", "AI 生成视频 100%（置信度 0.699）", "自动分类"),
        ("画面文字", "无 — 无字幕、标题、水印", "单帧肉眼判读"),
        ("颜色", "暖米色为主 · 平均 RGB (173,141,128) · 睡衣蓝 ≈ #8888a8", "帧颜色分布"),
        ("动态", "平均帧差 2.11 · 峰值 5.53（7.2 秒）", "10fps 90×160 RGB"),
        ("声音", "平均值 −30.2 dBFS · 峰值 −7.9 dBFS · 静音占比 9.8%", "ffmpeg volumedetect"),
    ],
    "s2_note": "自动分类（AI 生成视频 100%，置信度 0.699）是按像素统计的估计。人脸、打光和动线肉眼一看就是 AI，但那属于本笔记的观察，不是测出来的数值。",
    "s2_tl_t": "时间线（秒）",
    "tl": [
        ("0.0", "开场", "四人跪着，举起蜡烛数字 2 · 0 · 7 · 2"),
        ("3.0", "互相看", "面面相觑，最右边的人低头看自己的数字"),
        ("5.0", "移动", "最右边的人爬过去换到第三个位置（运动峰值 7.2 秒）"),
        ("8.0", "换位完成", "数字读成 2 · 0 · 2 · 7"),
        ("10.5", "吹蜡烛", "四人一起前倾吹灭蜡烛（音量升高）"),
        ("12.0", "烟", "蜡烛熄灭，烟升起，四人对着镜头笑"),
    ],
    "s2_tl_note": "时间码按 0.5 秒间隔取单帧肉眼确认（±0.3 秒）。",
    "s3_t": "场景 ① — 数字读到 2072",
    "s3_p": [
        "0 到 5 秒，四人肩并肩跪着。从左到右的数字是 2、0、7、2。每人双手小心地举着自己的数字，每个数字上方都有一个小火苗。",
        "数字是白色的立体物件，从左往右读就是 2072 年。四张脸都是按真人公众人物生成的 AI 肖像，帖子里只称他们为「硅谷AI巨头F4」。",
    ],
    "s3_cap": "0~5 秒画面的重绘（正面排位）。人物面部和手没有画（肖像权），只把位置和数字换成了方块与数字牌。",
    "s4_t": "场景 ② — 一个人挪了位置，数字变成 2027",
    "s4_p": [
        "3 秒左右开始，四个人互相打量。最右边那位（举着 2）先低头看了眼自己的数字，过 5 秒后爬过床挪到第三个位置。这一段画面动得最厉害 —— 帧差峰值 5.53（7.2 秒）。",
        "他坐进第三个位置，原本第三位（举着 7）的人被挤到最右边，数字顺序变成 2 · 0 · 2 · 7。同样的四块数字牌，只换了两人的座位，年份就变了。",
        "过了 10 秒，四个人一起前倾吹蜡烛，所有火苗熄灭；从 12 秒起，烟往上拖成细线。直到最后一帧，四人都在对着镜头笑。",
    ],
    "s4_cap": "换位前后的排位：3 号和 4 号互换，读出来的数字从 2072 变成 2027。",
    "s5_t": "动态与声音",
    "s5_p": ["动势分三段：0~3 秒（互相看）、5~8 秒（换位）、10~12 秒（吹蜡烛）。中间 4~5 秒和 9~10 秒几乎静止。"],
    "s5_cap": "以 10fps 取帧算平均帧差，按 0.5 秒合并。最大值在 7.2 秒（单帧最大 5.53）—— 换位落定的那一刻。",
    "s5_p2": ["声音是背景音乐，开头还有一小段哼声（自动转写为“嗯嗯嗯”）。10~11 秒音量再次升高，应该是吹蜡烛和笑声。没有旁白：语音识别只给出 *music* 和一句短促的声音。"],
    "s5_cap2": "上：从帧里测出的调色板（24 级量化后取众数）。下：0.5 秒单位的音频电平（dBFS）—— 开头三秒和 10~11 秒最高。",
    "s6_t": "它在说什么 — 两种读法",
    "s6_p": [
        "帖子的句子是「硅谷AI巨头F4 差点带我们去了2072年」。原文到此为止，下面两种读法是本笔记的解读。",
        "① 两个人换个座位，2072 就成了 2027 —— 文字游戏：再宏大的预言，挪一个位置就变成明年。2072 和 2027 是同样四个数字换了个顺序。",
        "② F4 差点把我们带去的 2072 年是遥远的未来，一个人走过来就变成 2027（就是明年）。既可以读成 AI 时间线被提前，也可以读成“明年还在我们手里”。",
    ],
    "s6_note": "帖子没有写任何解读。①② 是本笔记从蜡烛数字和走位里读出来的，不代表原作者的本意。",
    "s7_t": "生成痕迹与来源",
    "s7_items": [
        ("原帖", "<a href=\"{u}\" target=\"_blank\" rel=\"noopener\">x.com/0x_Jay7/status/2138473839751553075</a> · 作者 勇敢牛牛（@0x_Jay7）· 2026.12.31。帖子原文：「硅谷AI巨头F4  差点带我们去了2072年」。"),
        ("人物", "四张脸都是仿照真实公众人物生成的 AI 影像。帖子没有写名字，本笔记也不断定；页面不绘制任何面部。"),
        ("AI 痕迹（肉眼）", "13 秒一镜到底（自动检测 1 个镜头）· 6 秒左右爬过去的人手里，蜡烛数字失去字形糊成一团白块 · 四人睡衣与打光高度一致 · 自动分类：AI 生成视频 100%（0.699）。"),
        ("测量", "时长、分辨率、帧率、码率来自 ffprobe；镜头数与制作方式分类来自自动分解；调色板、帧差与音频电平来自像素/音频实测。"),
        ("权利", "所有画面重绘都是 SVG，不收录原视频文件、帧图片和人物面部（肖像权）。权利人提出即撤下本页。"),
        ("验证", "片中没有人声旁白，引用只有帖子文字和画面数字。本笔记未做独立验证。"),
    ],
    "s7_note": "本页数值只取自视频本身。",
    "foot_left": "原视频",
    "foot_right": "数值取自视频文件、帧与音频的直接测量。非官方个人笔记。",
    "credit": "拆解整理：dogebi",
    "svg": {
        "s1": "重绘：四人跪着举蜡烛数字 2、0、7、2，拼出 2072 年。",
        "s2": "重绘：3 号与 4 号换位，数字变成 2、0、2、7。",
        "s3": "0.5 秒单位帧差柱状图，峰值在 7.2 秒。",
        "s4": "调色板色块与 0.5 秒单位音频电平柱。",
        "who": "人物", "digit": "数字", "bed": "床",
        "before": "换位前", "after": "换位后",
        "pal": "实测调色板", "aud": "音频电平（dBFS，0.5 秒平均）",
        "mot": "帧差（0.5 秒平均）", "sec": "秒",
    },
}

T["ja"] = {
    "title": "シリコンバレーAI巨頭F4、あやうく2072年へ — 13 秒 X 動画の解剖",
    "desc": "X @0x_Jay7 の 13 秒 AI 動画を解剖：パジャマ姿の4人がキャンドル数字 2-0-7-2 を持ち、1人が場所を移ると 2-0-2-7 になる。画面は SVG で描き直し、実測値を整理した。",
    "kicker": "動画解剖ノート · X @0x_Jay7 · 2026.12.31",
    "h1": "キャンドルの数字が<br>2072 から 2027 へ、<br><em>1人が席を移しただけで</em>",
    "lede": "13 秒の縦型クリップ。ホテルのベッドの上で、縞パジャマの男4人が並んでひざまずき、キャンドル数字を1つずつ持っている — 2、0、7、2。互いに顔を見合わせたあと、右端の男が這って3番目の席と入れ替わる。数字は 2、0、2、7 になる。4人そろって前のめりになりロウソクを吹き消すと、煙が立ちのぼる。",
    "meta": [
        ("出典", "X · 勇敢牛牛（@0x_Jay7）<br>「硅谷AI巨头F4 差点带我们去了2072年」"),
        ("公開", "2026.12.31 · 13.0 秒<br>720×1280（9:16 縦）· 24fps"),
        ("反応", "表示 2,780 · いいね 27 · リポスト 3（取得時点）"),
        ("音声", "BGM + 冒頭のハミング・息 — ナレーションなし"),
    ],
    "toc": ["一目で", "動画の解剖", "場面 ① 2072", "場面 ② 2027", "動きと音", "何を言っているか", "生成の痕跡と出典"],
    "s1_t": "一目で",
    "s1_p": ["字幕も台詞もない一発勝負の寸劇。ひざまずいた4人がキャンドル数字4つで年号を作り、うち1人が席を移すことで年号が変わる。投稿の文章は一行だけ —「硅谷AI巨头F4 差点带我们去了2072年」（シリコンバレーAI巨頭F4、あやうく我々を2072年へ連れて行きそうになった）。"],
    "kpis": [("13.0 秒", "長さ"), ("720×1280", "9:16 縦 · 24fps"),
             ("1 ショット", "自動検出ショット（無編集）"), ("2072 → 2027", "キャンドル数字")],
    "s1_note": "数値は動画ファイルの実測と画面に出ている数字だけから取った。投稿は人物名を挙げていないので、このノートも断定しない。",
    "s2_t": "動画の解剖",
    "s2_p": ["縦型のワンシーン。カメラは固定でカットはない。ホテルの寝室風の暖色照明 — ヘッドボード、壁灯、ベッドサイドテーブル、白い寝具で、背景はほとんど他にない。4人とも青い縞パジャマ姿。"],
    "s2_rows": [
        ("長さ / 解像度", "13.0 秒 · 720×1280（9:16）· 24fps 固定 · 312 フレーム", "ffprobe"),
        ("コーデック / ビットレート", "h264 791 kbps + aac 128 kbps · 1.50 MB", "ffprobe"),
        ("自動検出ショット", "1（0.0–13.0 秒）· カットなし", "自動分解の結果"),
        ("制作方式", "AI 生成動画 100%（確信度 0.699）", "自動分類"),
        ("画面の文字", "なし — 字幕・タイトル・ロゴなし", "単一フレームの目視"),
        ("色", "暖かいベージュ系 · 平均 RGB (173,141,128) · パジャマの青 ≈ #8888a8", "フレームの色分布"),
        ("動き", "平均フレーム差分 2.11 · 最大 5.53（7.2 秒）", "10fps 90×160 RGB"),
        ("音声", "平均 −30.2 dBFS · 最大 −7.9 dBFS · 無音 9.8%", "ffmpeg volumedetect"),
    ],
    "s2_note": "自動分類（AI 生成動画 100%、確信度 0.699）はピクセル統計からの推定だ。顔つき・照明・動きは目で見ても AI だが、それは本ノートの観察であって実測値ではない。",
    "s2_tl_t": "場面の流れ（秒）",
    "tl": [
        ("0.0", "セットアップ", "4人がひざまずき、キャンドル数字 2 · 0 · 7 · 2 を持つ"),
        ("3.0", "顔色を伺う", "互いを見合い、右端の男が自分の数字を見下ろす"),
        ("5.0", "移動", "右端の男が這って3番目の席へ（動きの最大は 7.2 秒）"),
        ("8.0", "入れ替え完了", "数字が 2 · 0 · 2 · 7 になる"),
        ("10.5", "ロウソク", "4人そろって前のめりで吹き消す（音量が上がる）"),
        ("12.0", "煙", "火が消え、煙が立ちのぼり、カメラを見て笑う"),
    ],
    "s2_tl_note": "タイムコードは 0.5 秒ごとの単一フレームを目で確認して付けた（±0.3 秒）。",
    "s3_t": "場面 ① — 数字は 2072",
    "s3_p": [
        "0 秒から 5 秒、4人は肩を並べてひざまずいている。左から数字は 2、0、7、2。各自、数字を両手で大事に持ち、数字の上には小さな炎が一つずつ載っている。",
        "数字は白い立体の小道具で、左から読むと 2072 年になる。4人の顔はいずれも実在の公人に似せた AI 生成の肖像で、投稿は彼らを「硅谷AI巨头F4」（シリコンバレーAI巨頭の4人）とだけ呼ぶ。",
    ],
    "s3_cap": "0〜5 秒の画面の再構成（正面の並び）。人物の顔と手は描いていない（肖像権）。席と数字だけをブロックとタイルに置き換えた。",
    "s4_t": "場面 ② — 1人が移っただけで 2027",
    "s4_p": [
        "3 秒ごろから4人は互いを窺い始める。右端（2 を持つ人）が自分の数字を一度見下ろし、5 秒を過ぎるとベッドの上を這って3番目の席へ入る。この区間が画面の動きが最大 — フレーム差分の最大は 5.53（7.2 秒）。",
        "彼が3番目に収まり、もと3番目だった人（7 を持つ人）が右端に押し出されると、数字の並びは 2 · 0 · 2 · 7 になる。同じ4枚のタイルのまま、2人の席が入れ替わっただけで別の年号になる。",
        "10 秒を過ぎると4人そろって身を寄せてロウソクを吹き消す。炎はすべて消え、12 秒からは煙が長く立ちのぼる。最後のフレームまで4人はカメラに向かって笑っている。",
    ],
    "s4_cap": "入れ替え前後の並び。3番と4番が入れ替わり、読める数字は 2072 → 2027 になる。",
    "s5_t": "動きと音",
    "s5_p": ["動きは3つの山に分かれる。0〜3 秒（顔色を伺う）、5〜8 秒（席の移動）、10〜12 秒（ロウソクを消す）。その間の 4〜5 秒と 9〜10 秒はほぼ静止に近い。"],
    "s5_cap": "10fps で抜いたフレーム間の平均差分を 0.5 秒ごとに束ねたグラフ。最大は 7.2 秒（単一フレームの最大 5.53）— 席の入れ替えが決まる瞬間。",
    "s5_p2": ["音は BGM に、冒頭の短いハミング（自動転写で「嗯嗯嗯」）が重なる。10〜11 秒でもう一度レベルが上がるが、ロウソクを吹く音と笑い声と見られる。ナレーションはない — 音声認識が返すのは *music* と短い掛け声だけだ。"],
    "s5_cap2": "上：フレームから測ったパレット（24 段階に丸めて最頻値）。下：0.5 秒ごとの音声レベル（dBFS）— 最初の3秒と 10〜11 秒が尖っている。",
    "s6_t": "何を言っているか — 2つの読み",
    "s6_p": [
        "投稿の一文は「硅谷AI巨头F4 差点带我们去了2072年」— シリコンバレーAI巨頭F4、あやうく我々を2072年へ連れて行きそうになった。原文はここまでで、下の2つは本ノートの読みだ。",
        "① 2人が席を替わるだけで 2072 は 2027 になる — 言葉遊び。どんな大きな予言も、席を1つ動かせば来年になる。2072 と 2027 は同じ4つの数字の順番違いだ。",
        "② F4 が連れて行きかけた 2072 年は遠い未来だったが、1人が歩いて来ると 2027 年（つまり来年）になる。AI のロードマップが前倒しされる話とも、来年はまだ手の中にあるという話とも読める。",
    ],
    "s6_note": "投稿は解釈を書いていない。①② は本ノートがキャンドル数字と動きから読み取ったもので、作者の意図だと断定はしない。",
    "s7_t": "生成の痕跡と出典",
    "s7_items": [
        ("元の投稿", "<a href=\"{u}\" target=\"_blank\" rel=\"noopener\">x.com/0x_Jay7/status/2138473839751553075</a> · 作者 勇敢牛牛（@0x_Jay7）· 2026.12.31。投稿文：「硅谷AI巨头F4  差点带我们去了2072年」。"),
        ("人物", "4人の顔は実在の公人に似せて生成された AI の肖像だ。投稿は名前を書いておらず、本ノートも断定しない。ページには顔を描いていない。"),
        ("AI の痕跡（目視）", "13 秒ワンカット（自動検出 1 ショット）· 6 秒ごろ這う人のキャンドル数字が字形を失い白い塊に潰れる · 4人のパジャマと照明がほぼ同一 · 自動分類：AI 生成動画 100%（0.699）。"),
        ("計測", "長さ・解像度・フレームレート・ビットレートは ffprobe、ショット数と制作方式は自動分解、パレット・フレーム差分・音声レベルは画素/音声の実測。"),
        ("権利", "画面の再現はすべて SVG の描き直しで、元の動画ファイル、フレーム画像、人物の顔は載せていない（肖像権）。権利者の申し出があればこのページは下げる。"),
        ("検証", "ナレーションの無いクリップなので、引用は投稿の文章と画面の数字だけ。このノートは独立検証していない。"),
    ],
    "s7_note": "このページの数値はすべて動画の中からのみ取っている。",
    "foot_left": "元の動画",
    "foot_right": "数値は動画ファイル・フレーム・音声の実測。非公式の個人ノート。",
    "credit": "解剖・整理：dogebi",
    "svg": {
        "s1": "再構成：4人がひざまずきキャンドル数字 2、0、7、2 を持ち、2072 年を作る。",
        "s2": "再構成：3番と4番が入れ替わり、数字が 2、0、2、7 になる。",
        "s3": "0.5 秒ごとのフレーム変化の棒グラフ。最大は 7.2 秒。",
        "s4": "パレットの色見本と 0.5 秒ごとの音声レベル棒。",
        "who": "人物", "digit": "数字", "bed": "ベッド",
        "before": "入れ替え前", "after": "入れ替え後",
        "pal": "実測パレット", "aud": "音声レベル（dBFS、0.5 秒平均）",
        "mot": "フレーム変化（0.5 秒平均）", "sec": "秒",
    },
}

# ── inline SVG ───────────────────────────────────────────────────────────
FONT = 'font-family="system-ui,-apple-system,Segoe UI,Noto Sans CJK SC,Noto Sans CJK JP,Noto Sans CJK KR,sans-serif"'
MONO = 'font-family="ui-monospace,Consolas,monospace"'

DIGITS_A = ["2", "0", "7", "2"]
DIGITS_B = ["2", "0", "2", "7"]


def layout_svg(lang, digits, title, chip_hi=None, swap=False):
    L = T[lang]["svg"]
    s = [f'<svg viewBox="0 0 760 420" role="img" aria-label="{html.escape(title)}" '
         f'xmlns="http://www.w3.org/2000/svg" {FONT}>']
    s.append(f'<text x="20" y="34" font-size="15" font-weight="700" fill="var(--ink)">{html.escape(title)}</text>')
    s.append(f'<text x="20" y="56" font-size="11.5" fill="var(--ink-3)">{html.escape(L["who"])} 1–4 · {html.escape(L["digit"])} · {html.escape(L["bed"])}</text>')
    # bed
    s.append('<rect x="20" y="286" width="720" height="104" rx="10" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="1.4"/>')
    s.append(f'<text x="34" y="376" font-size="11" fill="var(--ink-3)">{html.escape(L["bed"])}</text>')
    s.append('<path d="M20,300 Q380,282 740,300" fill="none" stroke="var(--rule)" stroke-width="1.2"/>')
    xs = [70, 240, 410, 580]
    for i, x in enumerate(xs):
        cy = 244
        hi = chip_hi is not None and i in chip_hi
        edge = "var(--accent)" if hi else "var(--rule)"
        fill = "var(--card)" if not hi else "var(--card)"
        # holder block (no face, no limbs)
        s.append(f'<rect x="{x}" y="150" width="110" height="120" rx="14" fill="{fill}" stroke="{edge}" stroke-width="{2.2 if hi else 1.4}"/>')
        s.append(f'<text x="{x + 55}" y="222" font-size="26" font-weight="700" text-anchor="middle" fill="var(--ink-2)">{i + 1}</text>')
        # digit tile
        dx = x + 36
        s.append(f'<rect x="{dx}" y="88" width="38" height="54" rx="6" fill="var(--card)" stroke="{edge}" stroke-width="{2.0 if hi else 1.3}"/>')
        s.append(f'<text x="{dx + 19}" y="128" font-size="34" font-weight="700" text-anchor="middle" fill="{"var(--accent)" if hi else "var(--ink)"}">{digits[i]}</text>')
        # flame
        s.append(f'<path d="M{dx + 19},86 q-6,-12 0,-20 q6,8 0,20" fill="{"var(--accent)" if hi else "var(--ink-3)"}" opacity="0.9"/>')
    if swap:
        s.append('<path d="M520,60 Q540,10 600,60" fill="none" stroke="var(--accent)" stroke-width="2" stroke-dasharray="5 4"/>')
        s.append('<text x="560" y="14" font-size="11.5" text-anchor="middle" fill="var(--accent)">3 ⇄ 4</text>')
    # read-out row
    s.append(f'<text x="34" y="360" font-size="26" font-weight="700" fill="var(--ink)" {MONO}>{"".join(digits)}</text>')
    s.append("</svg>")
    return "".join(s)


def motion_svg(lang):
    L = T[lang]["svg"]
    w, h = 760, 340
    base, top, maxv = 300, 70, 4.4
    bw, gap = 21, 6
    s = [f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{html.escape(L["s3"])}" '
         f'xmlns="http://www.w3.org/2000/svg" {FONT}>']
    s.append(f'<text x="20" y="30" font-size="14" font-weight="700" fill="var(--ink)">{html.escape(L["mot"])}</text>')
    # phase bands
    for a, b, lbl in [(0, 3.0, "①"), (5.0, 8.0, "②"), (10.0, 12.0, "③")]:
        x0 = 20 + a * 28.0
        x1 = 20 + b * 28.0 - gap
        s.append(f'<rect x="{x0}" y="{top - 14}" width="{x1 - x0}" height="{base - top + 14}" fill="var(--paper-2)" opacity="0.75"/>')
        s.append(f'<text x="{(x0 + x1) / 2}" y="{top - 20}" font-size="12" text-anchor="middle" fill="var(--ink-3)">{lbl}</text>')
    s.append(f'<line x1="20" y1="{base}" x2="740" y2="{base}" stroke="var(--rule)" stroke-width="1.2"/>')
    for i, d in enumerate(DELTAS):
        hh = round((base - top) * min(d, maxv) / maxv, 1)
        x = 20 + i * (bw + gap)
        col = "var(--accent)" if d >= 2.5 else "var(--rule)"
        s.append(f'<rect x="{x}" y="{round(base - hh, 1)}" width="{bw}" height="{hh}" rx="2" fill="{col}"/>')
        if i % 4 == 0:
            s.append(f'<text x="{x + bw / 2}" y="{base + 16}" font-size="10.5" text-anchor="middle" fill="var(--ink-3)">{i * 0.5:g}</text>')
    s.append(f'<text x="740" y="{base + 32}" font-size="11" text-anchor="end" fill="var(--ink-3)">{L["sec"]} · 0.5</text>')
    s.append(f'<text x="20" y="332" font-size="11.5" fill="var(--ink-3)">'
             + ("평균 2.11 · 최대 5.53 (7.2초)" if lang == "ko" else
                ("mean 2.11 · peak 5.53 (7.2 s)" if lang == "en" else
                 ("平均 2.11 · 峰值 5.53（7.2 秒）" if lang == "zh" else "平均 2.11 · 最大 5.53（7.2 秒）")))
             + "</text>")
    s.append("</svg>")
    return "".join(s)


def palette_audio_svg(lang):
    L = T[lang]["svg"]
    pal = [("#d8c0c0", "8.7%"), ("#a87860", "8.7%"), ("#906048", "5.8%"),
           ("#c0a8a8", "5.5%"), ("#8888a8", "pajama"), ("#f2ece6", "candle")]
    s = [f'<svg viewBox="0 0 760 440" role="img" aria-label="{html.escape(L["s4"])}" '
         f'xmlns="http://www.w3.org/2000/svg" {FONT}>']
    s.append(f'<text x="20" y="28" font-size="14" font-weight="700" fill="var(--ink)">{html.escape(L["pal"])}</text>')
    for i, (hexv, tag) in enumerate(pal):
        x = 20 + i * 120
        s.append(f'<rect x="{x}" y="42" width="104" height="42" rx="6" fill="{hexv}" stroke="var(--rule)" stroke-width="1"/>')
        s.append(f'<text x="{x}" y="100" font-size="10.5" fill="var(--ink-3)" {MONO}>{hexv}</text>')
    s.append(f'<text x="20" y="142" font-size="14" font-weight="700" fill="var(--ink)">{html.escape(L["aud"])}</text>')
    base, top, lo, hi = 392, 168, -70, -20
    bw, gap = 21, 6
    s.append(f'<line x1="20" y1="{top}" x2="740" y2="{top}" stroke="var(--rule)" stroke-width="1" stroke-dasharray="3 4"/>')
    s.append(f'<text x="20" y="{top - 6}" font-size="10" fill="var(--ink-3)">−20 dBFS</text>')
    s.append(f'<line x1="20" y1="{base}" x2="740" y2="{base}" stroke="var(--rule)" stroke-width="1.2"/>')
    for i, lv in enumerate(LEVELS):
        hh = round((base - top) * max(0.0, min(1.0, (lv - lo) / (hi - lo))), 1)
        x = 20 + i * (bw + gap)
        col = "var(--accent)" if lv > -30 else "var(--rule)"
        s.append(f'<rect x="{x}" y="{round(base - hh, 1)}" width="{bw}" height="{hh}" rx="2" fill="{col}"/>')
        if i % 4 == 0:
            s.append(f'<text x="{x + bw / 2}" y="{base + 16}" font-size="10.5" text-anchor="middle" fill="var(--ink-3)">{i * 0.5:g}</text>')
    s.append(f'<text x="740" y="{base + 32}" font-size="11" text-anchor="end" fill="var(--ink-3)">{L["sec"]} · 0.5</text>')
    s.append("</svg>")
    return "".join(s)


# ── page ────────────────────────────────────────────────────────────────
def lang_switch(lang):
    out = ['<span class="langs">']
    for code, label in [("ko", "KO"), ("en", "EN"), ("zh", "中文"), ("ja", "日本語")]:
        href = ("../" if lang != "ko" else "") + ("" if code == "ko" else code + "/")
        cls = ' class="on"' if code == lang else ""
        out.append(f'<a{cls} href="{href}">{label}</a>')
    out.append("</span>")
    return "".join(out)


def toc_html(t, lang):
    label = {"ko": "목차", "en": "INDEX", "zh": "目录", "ja": "目次"}[lang]
    out = [f'<aside class="toc"><div class="toc-title">{label}</div>']
    for href, txt in zip(["s1", "s2", "s3", "s4", "s5", "s6", "s7"], t["toc"]):
        out.append(f'<a href="#{href}">{html.escape(txt)}</a>')
    out.append("</aside>")
    return "".join(out)


def page(lang):
    t = T[lang]
    pre = "" if lang == "ko" else "../"
    url = f"https://{OWNER}.github.io/{SLUG}/"
    lang_href = {"ko": "", "en": "en/", "zh": "zh/", "ja": "ja/"}
    h = ["<!doctype html>", f'<html lang="{lang}">', "<head>",
         '<meta charset="utf-8">', '<meta name="viewport" content="width=device-width, initial-scale=1">',
         f"<title>{html.escape(t['title'])}</title>",
         f'<meta name="description" content="{html.escape(t["desc"])}">',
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
          f"<span>{html.escape(t['kicker'])}</span>",
          '<span class="right"><button class="themebtn" type="button" data-theme-toggle '
          'aria-label="Toggle dark mode"><span class="moon" aria-hidden="true"></span>'
          '<span class="sun" aria-hidden="true"></span></button>' + lang_switch(lang) + "</span>",
          "</div></div>",
          '<header class="wrap"><div class="hero"><div>',
          f'<p class="kicker">{html.escape(t["kicker"])}</p>',
          f"<h1>{t['h1']}</h1>",
          f'<p class="lede">{html.escape(t["lede"])}</p>',
          "</div>", '<dl class="hero-meta">']
    for dt, dd in t["meta"]:
        h.append(f"<dt>{html.escape(dt)}</dt><dd>{dd}</dd>")
    h += ["</dl></div></header>", '<div class="wrap"><div class="shell">', toc_html(t, lang), "<main>"]

    # 01
    h.append('<section id="s1">')
    h.append(f'<h2><span class="num">01</span>{html.escape(t["s1_t"])}</h2>')
    h.append(f"<p>{html.escape(t['s1_p'][0])}</p>")
    h.append('<div class="kpis">' + "".join(
        f'<div class="kpi"><span class="v">{html.escape(v)}</span><span class="k">{html.escape(k)}</span></div>'
        for v, k in t["kpis"]) + "</div>")
    h.append(f'<p class="note">{html.escape(t["s1_note"])}</p>')
    h.append("</section>")

    # 02
    h.append('<section id="s2">')
    h.append(f'<h2><span class="num">02</span>{html.escape(t["s2_t"])}</h2>')
    h.append(f"<p>{html.escape(t['s2_p'][0])}</p>")
    heads = {"ko": ["항목", "측정값", "도구"], "en": ["Item", "Measured", "Tool"],
             "zh": ["项目", "实测", "工具"], "ja": ["項目", "実測", "手段"]}[lang]
    h.append("<table><thead><tr>" + "".join(f"<th>{x}</th>" for x in heads) + "</tr></thead><tbody>")
    for a, b, c in t["s2_rows"]:
        h.append(f'<tr><td>{html.escape(a)}</td><td>{html.escape(b)}</td><td class="small">{html.escape(c)}</td></tr>')
    h.append("</tbody></table>")
    h.append(f'<p class="small">{html.escape(t["s2_note"])}</p>')
    h.append(f'<h3>{html.escape(t["s2_tl_t"])}</h3>')
    h.append('<div class="timeline">' + "".join(
        f'<div class="tl-row"><span class="tl-time">{ts}</span><span class="tl-title">{html.escape(ti)}</span>'
        f'<span class="tl-desc">{html.escape(de)}</span></div>' for ts, ti, de in t["tl"]) + "</div>")
    h.append(f'<p class="note">{html.escape(t["s2_tl_note"])}</p>')
    h.append("</section>")

    # 03
    h.append('<section id="s3">')
    h.append(f'<h2><span class="num">03</span>{html.escape(t["s3_t"])}</h2>')
    for p in t["s3_p"]:
        h.append(f"<p>{html.escape(p)}</p>")
    h.append(f'<div class="chartwrap">{layout_svg(lang, DIGITS_A, t["svg"]["s1"])}</div>')
    h.append(f'<p class="note">{html.escape(t["s3_cap"])}</p>')
    h.append("</section>")

    # 04
    h.append('<section id="s4">')
    h.append(f'<h2><span class="num">04</span>{html.escape(t["s4_t"])}</h2>')
    for p in t["s4_p"]:
        h.append(f"<p>{html.escape(p)}</p>")
    h.append(f'<div class="chartwrap">{layout_svg(lang, DIGITS_B, t["svg"]["s2"], chip_hi=(2, 3), swap=True)}</div>')
    h.append(f'<p class="note">{html.escape(t["s4_cap"])}</p>')
    h.append("</section>")

    # 05
    h.append('<section id="s5">')
    h.append(f'<h2><span class="num">05</span>{html.escape(t["s5_t"])}</h2>')
    h.append(f"<p>{html.escape(t['s5_p'][0])}</p>")
    h.append(f'<div class="chartwrap">{motion_svg(lang)}</div>')
    h.append(f'<p class="note">{html.escape(t["s5_cap"])}</p>')
    h.append(f"<p>{html.escape(t['s5_p2'][0])}</p>")
    h.append(f'<div class="chartwrap">{palette_audio_svg(lang)}</div>')
    h.append(f'<p class="note">{html.escape(t["s5_cap2"])}</p>')
    h.append("</section>")

    # 06
    h.append('<section id="s6">')
    h.append(f'<h2><span class="num">06</span>{html.escape(t["s6_t"])}</h2>')
    for p in t["s6_p"]:
        h.append(f"<p>{html.escape(p)}</p>")
    h.append(f'<p class="note">{html.escape(t["s6_note"])}</p>')
    h.append("</section>")

    # 07
    h.append('<section id="s7">')
    h.append(f'<h2><span class="num">07</span>{html.escape(t["s7_t"])}</h2>')
    h.append("<dl>")
    for k, v in t["s7_items"]:
        h.append(f"<dt><b>{html.escape(k)}</b></dt><dd>{v.format(u=SRC_URL)}</dd>")
    h.append("</dl>")
    h.append(f'<p class="note">{html.escape(t["s7_note"])}</p>')
    h.append("</section>")

    h += ["</main></div></div>",
          '<footer><div class="wrap">',
          f'<div><span>{html.escape(t["foot_left"])}</span>: '
          f'<a href="{SRC_URL}" target="_blank" rel="noopener">X · 勇敢牛牛 (@0x_Jay7)</a><br>'
          f'{html.escape(t["credit"])} · {DATE}</div>',
          f'<div>{html.escape(t["foot_right"])}<br>{DATE}</div>',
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
