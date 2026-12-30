#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the 4-locale teardown page for the 13 s X clip 「How KV caching works」 (@techNmak).

Every visual is an inline <svg> drawn here (no photos, no frames, no people).
Run: python3 scripts/build.py
"""
import html
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SLUG = "kv-cache-explained-1230"
OWNER = "dogebi"
LANGS = ["ko", "en", "zh", "ja"]
DATE = "2026.12.30"
SRC_URL = "https://x.com/techNmak/status/2138222016285319215"

# --------------------------------------------------------------------------- #
#  measured numbers (ffprobe, the shot breakdown, and a direct pixel read)
# --------------------------------------------------------------------------- #
DUR = 13.0
W, H = 1600, 1200
FPS = 60
FRAMES = 780
VBR = "1.36 Mbps"
SIZE = "2.11 MiB"
SHOTS = 2
CONF = 0.582
# per-0.5 s mean absolute frame delta, 10 fps, 160x120 RGB (ffmpeg + numpy)
DELTAS = [0.15, 0.15, 0.09, 0.08, 0.47, 0.53, 0.47, 1.33, 1.01, 0.38, 0.36, 0.95,
          0.37, 2.55, 0.16, 0.37, 0.72, 2.58, 0.79, 1.27, 0.55, 2.16, 0.03, 0.06,
          0.98, 0.48]
MEAN_DELTA = 0.73
PEAK_DELTA = 5.70
PEAK_T = 10.8

# --------------------------------------------------------------------------- #
#  copy — one dict per locale, same numbers everywhere
# --------------------------------------------------------------------------- #
T = {}

T["ko"] = {
    "title": "KV 캐시는 이렇게 동작한다 — 13초 슬라이드 해부",
    "desc": "X @techNmak의 13초 무음 애니메이션 「How KV caching works」 해부: 토큰 D가 캐시에 붙고, 토큰 E가 A~D를 재사용한다. 슬라이드를 SVG로 다시 그리고 측정값을 정리했다.",
    "kicker": "영상 해부 노트 · X @techNmak · 2026.12.30",
    "h1": "새 토큰이 오면<br>무엇을 다시 계산하고<br><em>무엇을 그대로 쓰는가</em>",
    "lede": "X에 올라온 13초짜리 무음 애니메이션이다. 슬라이드 한 장 위에서 토큰 D가 들어와 Q·K·V로 투영되고, 캐시에 있던 A·B·C의 키와 값을 그대로 다시 써서 가중치 6.5 · 0.5 · 30.0 · 63.0%를 만든 뒤 가중합으로 어텐션 출력을 낸다. 이어서 토큰 E가 오면 A~D를 재사용하고 E 한 열만 새로 붙는다 — 캐시는 커지고, 옛 항목은 남는다.",
    "meta": [
        ("원본", "X · Tech with Mak (@techNmak)<br>「How KV caching works」 (13초)"),
        ("공개", "2026.12.30 · 13.0초<br>1600×1200 (4:3) · 60fps"),
        ("반응", "조회 2,956 · 좋아요 69 · 리포스트 11 (수집 시점)"),
        ("소리", "없음 — 오디오 트랙이 없는 무음 슬라이드"),
    ],
    "toc": ["한눈에", "영상 해부", "토큰 D", "토큰 E", "왜 캐시인가", "색과 움직임", "출처와 주의"],
    "s1_t": "한눈에",
    "s1_p": [
        "이 영상은 설명이 아니라 시연이다. 말도 소리도 없이, 다이어그램이 다음 토큰의 계산 과정을 스스로 보여 준다. 화면 제목은 「How KV caching works」, 부제는 「Old keys and values are reused as new tokens arrive.」다.",
    ],
    "kpis": [("13.0초", "영상 길이"), ("5", "토큰 A–E"),
             ("63.0%", "가장 큰 가중치 (토큰 D)"), ("60fps", "프레임 레이트")],
    "s1_note": "수치는 영상 파일을 직접 측정한 값과 화면에 찍힌 숫자에서만 가져왔다. 화면 판독은 단일 프레임을 눈으로 읽은 것이며, 원본 작성자의 공식 설명이 아니다.",
    "s2_t": "영상 해부",
    "s2_p": [
        "13초짜리 슬라이드 한 장을 애니메이션한 클립이다. 카메라도 인물도 없고, 컷은 슬라이드가 처음 상태로 되돌아가는 12.3초 지점 한 번뿐이다. 배경은 순백, 글자는 검정, 강조는 파랑 한 가지 색만 쓴다.",
    ],
    "s2_rows": [
        ("길이 / 해상도", "13.0초 · 1600×1200 (4:3) · 60fps 고정 · 780프레임", "ffprobe"),
        ("코덱 / 비트레이트", "h264 · 1.36 Mbps · 2.11 MiB · 오디오 스트림 없음", "ffprobe"),
        ("자동 검출 샷", "2개 (0.0–12.3초 · 12.3–13.0초) · 평균 6.5초 · 디졸브 1", "자동 분해 결과"),
        ("제작 방식", "코드/템플릿 렌더 100% (확신도 0.582 — 픽셀 통계 추정)", "자동 분류"),
        ("화면 텍스트", "제목 1줄 + 부제 2줄 (0–11.0초 / 11.0–12.3초)", "단일 프레임 육안 판독"),
        ("색", "배경 #ffffff 91% · 검정 글자 · 파랑 강조 ≈ #2440d8", "프레임 색 분포 측정"),
        ("움직임", "평균 프레임 델타 0.73 · 최대 5.70 (10.8초)", "10fps 160×120 RGB"),
    ],
    "s2_note": "자동 분류(코드/템플릿 렌더 100%, 확신도 0.582)는 픽셀 통계로 추정한 참고용 힌트다. 슬라이드를 손으로 그린 것인지 생성 도구가 뽑은 것인지는 영상만으로 알 수 없다.",
    "s2_tl_t": "장면 흐름 (시간순)",
    "tl": [
        ("0.0", "도입", "제목·부제, 「New token」 상자 D 등장"),
        ("2.5", "투영", "Project 노드에서 Q_D · K_D · V_D 세 갈래로 나뉜다"),
        ("4.0", "추가", "K_D · V_D가 캐시 D열에 붙고 「Reused」 괄호가 A·B·C를 감싼다"),
        ("6.0", "가중치", "6.5 · 0.5 · 30.0 · 63.0% → Σ 가중합 → 어텐션 출력"),
        ("7.0", "리셋", "토큰 E로 같은 과정을 한 번 더 보여 주려 되돌아간다"),
        ("8.0", "두 번째 토큰", "E 추가 · A–D 재사용 → 19.4 · 10.2 · 22.9 · 39.2 · 8.2%"),
        ("11.0", "자막 교체", "「The cache grows. Old entries stay.」 → 출력 상자"),
        ("12.3", "반복", "첫 프레임으로 되돌아가 다시 시작"),
    ],
    "s2_tl_note": "타임코드는 0.5초 간격 단일 프레임을 눈으로 확인해 잡았다(±0.3초).",
    "s3_t": "토큰 D — 새 토큰 하나가 들어와 캐시에 붙는다",
    "s3_p": [
        "0초에서 2.5초까지는 도입이다. 왼쪽에 「New token」 상자가 생기고, 그 토큰이 「Project」 노드로 들어가 Q·K·V 세 갈래로 나뉜다. 2.5초에서 4초 사이에 K_D와 V_D, 그리고 질문 쪽의 Q_D가 동시에 그려진다.",
        "4초 무렵 K_D와 V_D가 오른쪽 표로 들어가 D 열이 된다. 이 순간 「Reused」 묶음이 A·B·C 세 열을 감싸고, D는 「Appended」로 따로 표시된다. 표의 위쪽 행은 키(K), 아래쪽 행은 값(V)이다 — 각 칸의 작은 막대는 벡터를 흉내 낸 그림이다(실제 값이 적혀 있지 않다).",
    ],
    "s3_cap": "영상 6.5초 지점 화면을 SVG로 다시 그린 것. 원본은 흰 배경·검정 글자·파랑 한 가지 강조이며, 여기서는 사이트 색 토큰으로 다시 칠해 다크 모드가 따라오게 했다. 원본 왼쪽 아래의 작성자 아바타 워터마크는 그리지 않았다.",
    "s3_p2": [
        "6초 무렵 Q_D가 A·B·C·D의 키와 비교되어 네 개의 가중치로 바뀐다 — 6.5% · 0.5% · 30.0% · 63.0%. 합은 100.0%다. 가장 오른쪽 D가 63.0%로 가장 큰데, 방금 들어온 토큰이 자기 자신과 비교한 몫이 가장 크다. 이어서 가중치는 값(V)에 곱해져 Σ에서 합쳐지고, 오른쪽 「Attention output」으로 나간다.",
    ],
    "gloss": "화면 용어 — New token 새 토큰 · Project 투영 · Reused 재사용 · Appended 새로 추가 · Compare keys 키 비교 · Scale + softmax 스케일 조정 후 소프트맥스 · Weights 가중치 · Weighted sum 가중합 · Attention output 어텐션 출력",
    "s4_t": "토큰 E — 캐시가 네 열로 커지고, 옛 항목은 남는다",
    "s4_p": [
        "7초에 슬라이드가 리셋된다. 같은 과정을 토큰 E로 한 번 더 보여 주기 위해서다. 8초에 E가 등장하고, 이번에는 재사용 묶음이 A·B·C·D 네 열을 감싼다. 새로 붙는 것은 E 한 열뿐이다.",
    ],
    "s4_cap": "영상 11.5초 지점 화면을 SVG로 다시 그린 것. 「Reused」 괄호가 D까지 넓어진 것이 첫 장과 다른 점이고, 출력 상자에 값 벡터가 들어와 있다.",
    "s4_p2": [
        "가중치는 19.4% · 10.2% · 22.9% · 39.2% · 8.2%로 바뀌었다. 합은 99.9%인데 표기 반올림 때문이다. 첫 토큰 때와 달리 가장 큰 몫이 D(39.2%)로 옮겨 갔고, 새로 들어온 E는 8.2%로 가장 작다. 가중치가 토큰마다 다시 계산된다는 점이 이 장면의 핵심이다 — 재사용되는 것은 키와 값이고, 질문과 가중치는 매번 새로 만들어진다.",
    ],
    "s4_p3": "11.0초에 부제가 바뀐다 — 「The cache grows. Old entries stay.」 캐시는 커지고, 옛 항목은 그대로 남는다.",
    "s5_t": "왜 캐시인가 — 다시 계산하지 않는 계산",
    "s5_p": [
        "여기까지가 영상이 보여 주는 전부다. 아래 도해는 영상에 없는, 정리를 위해 이 노트가 덧붙인 해설이다.",
    ],
    "s5_cap": "해설 도해 — 영상 화면이 아니다. n번째 토큰이 들어오면 캐시의 앞선 열은 다시 계산하지 않고 그대로 읽고, 새 열 하나만 추가된다.",
    "s5_p2": [
        "원래 어텐션은 매 토큰마다 앞선 모든 토큰의 키와 값을 다시 계산해야 한다. 캐시는 그 계산을 한 번만 해 두고 재사용하는 장치다. 그래서 새 토큰 하나에 필요한 투영은 질문 하나와 키·값 한 쌍뿐이고, 대신 키 비교는 캐시 길이만큼 늘어난다.",
        "대가도 분명하다. 캐시는 토큰 수에 비례해 커지고, 옛 항목을 지우지 않는 이상 계속 남는다. 영상의 마지막 문장이 그 말을 그대로 한다: 「The cache grows. Old entries stay.」",
    ],
    "s5_note": "이 절의 문장은 슬라이드에 적힌 것이 아니라 화면 구성을 해설한 것이다. 영상에는 수식도 추가 수치도 나오지 않는다.",
    "s6_t": "색과 움직임",
    "s6_p": [
        "슬라이드는 흰 바탕에 검정 글자, 강조는 파랑 한 가지 색만 쓴다. 회색 상자와 회색 선은 아직 쓰이지 않은 부분을 흐리게 두는 용도다.",
    ],
    "s6_cap": "위: 영상 프레임에서 잰 팔레트(16단계로 묶은 뒤 최빈값). 아래: 10fps로 뽑은 프레임 사이 평균 차이를 0.5초씩 묶은 것 — 소리 없이 화면이 얼마나 움직였는지 보여 준다.",
    "s6_p2": [
        "움직임은 고르지 않다. 0~2초는 거의 정지(델타 0.1 이하), 4.5~6초와 8.5~11초에 값이 크게 뛴다 — 가중치 상자와 연결선이 한꺼번에 그려지는 구간이다. 가장 큰 단일 프레임 변화는 10.8초(5.70)로, E의 출력이 완성되는 순간이다.",
    ],
    "s7_t": "출처와 주의",
    "s7_items": [
        ("원본 게시물", "<a href=\"{u}\" target=\"_blank\" rel=\"noopener\">x.com/techNmak/status/2138222016285319215</a> · 작성자 Tech with Mak (@techNmak) · 2026.12.30. 설명란 원문은 「Holy shit. KV cache finally makes sense.」다(설명란의 t.co 링크는 이 게시물 자신으로 되돌아온다)."),
        ("화면 문장 (그대로 인용)", "「How KV caching works」 / 「Old keys and values are reused as new tokens arrive.」 (0–11.0초) / 「The cache grows. Old entries stay.」 (11.0–12.3초)"),
        ("측정", "길이·해상도·프레임레이트·비트레이트는 ffprobe, 샷 수와 제작 방식 분류는 자동 분해 결과, 팔레트와 프레임 델타는 프레임 픽셀 측정값이다. 자동 분류는 참고용 힌트다."),
        ("권리", "화면 재현은 모두 SVG 재구성이며 원본 영상 파일, 프레임 이미지, 작성자 아바타와 얼굴은 싣지 않았다(초상권). 권리자가 요청하면 이 페이지를 내린다."),
        ("검증", "발화가 없는 클립이므로 인용은 화면 텍스트뿐이다. 이 노트는 독립 검증되지 않았고, 수치는 원본 프레임에서 눈으로 판독한 것이다."),
    ],
    "s7_note": "수치는 영상 안에서만 가져왔다. 영상 밖의 수치나 외부 출처는 이 페이지에 없다.",
    "foot_left": "원본 영상",
    "foot_right": "수치는 영상 프레임과 파일에서 직접 잰 값이다. 비공식 개인 노트.",
    "credit": "영상 해부 · 정리: dogebi",
    "svg": {
        "s1": "슬라이드 재구성: 새 토큰 D가 Q·K·V로 투영되고, 캐시의 A·B·C 키와 값에 D가 추가된다. Q_D가 네 키와 비교되어 가중치 6.5, 0.5, 30.0, 63.0퍼센트가 되고 가중합이 어텐션 출력으로 간다.",
        "s2": "슬라이드 재구성: 새 토큰 E가 추가되고, A·B·C·D 네 열이 재사용된다. 가중치는 19.4, 10.2, 22.9, 39.2, 8.2퍼센트이고 가중합이 어텐션 출력이 된다.",
        "s3": "해설 도해: 토큰 단계별로 캐시 열이 하나씩 추가되고 앞선 열은 재사용되는 표.",
        "s4": "팔레트 막대와 0.5초 단위 프레임 변화 그래프.",
        "reuse": "재사용", "append": "추가", "empty": "—",
        "col": "캐시 열", "step": "들어온 토큰", "proj": "투영", "cmp": "비교",
        "pal": "영상 팔레트 (측정)", "mot": "프레임 변화 (0.5초 평균, 최대 2.58)",
        "sec": "초",
    },
}

T["en"] = {
    "title": "How KV caching works — a 13-second slide, taken apart",
    "desc": "Teardown of @techNmak's 13-second silent X clip 「How KV caching works」: token D is appended to the cache, token E reuses A–D. The slide is redrawn as SVG and the measured numbers are tabled.",
    "kicker": "Video teardown note · X @techNmak · 2026.12.30",
    "h1": "A new token arrives —<br>what gets recomputed<br><em>and what is reused</em>",
    "lede": "A 13-second silent animation posted to X. On a single slide, token D is projected into Q, K and V; the keys and values already sitting in the cache for A, B and C are read back, turned into weights of 6.5 · 0.5 · 30.0 · 63.0%, and summed into an attention output. Then token E arrives, reuses A–D and appends one column — the cache grows, old entries stay.",
    "meta": [
        ("Source", "X · Tech with Mak (@techNmak)<br>「How KV caching works」 (13 s)"),
        ("Posted", "2026.12.30 · 13.0 s<br>1600×1200 (4:3) · 60fps"),
        ("Reach", "2,956 views · 69 likes · 11 reposts (at capture)"),
        ("Audio", "none — a silent slide with no audio track"),
    ],
    "toc": ["At a glance", "Anatomy", "Token D", "Token E", "Why a cache", "Colour & motion", "Sources"],
    "s1_t": "At a glance",
    "s1_p": [
        "This clip demonstrates rather than explains. With no voice and no sound, the diagram walks through the next token's arithmetic on its own. The on-screen title is 「How KV caching works」 and the subtitle is 「Old keys and values are reused as new tokens arrive.」",
    ],
    "kpis": [("13.0 s", "length"), ("5", "tokens A–E"),
             ("63.0%", "largest weight (token D)"), ("60 fps", "frame rate")],
    "s1_note": "Every figure comes either from measuring the video file or from numbers printed on screen. The screen text was read off single frames by eye; it is not the author's own documentation.",
    "s2_t": "Anatomy of the clip",
    "s2_p": [
        "One slide, animated for 13 seconds. No camera, no person, and only a single cut at 12.3 s where the slide resets to its opening state. Pure white background, black type, and one accent colour: blue.",
    ],
    "s2_rows": [
        ("Length / frame size", "13.0 s · 1600×1200 (4:3) · constant 60 fps · 780 frames", "ffprobe"),
        ("Codec / bitrate", "h264 · 1.36 Mbps · 2.11 MiB · no audio stream", "ffprobe"),
        ("Detected shots", "2 (0.0–12.3 s · 12.3–13.0 s) · 6.5 s average · 1 dissolve", "automatic breakdown"),
        ("Production", "code/template render 100% (confidence 0.582 — pixel statistics)", "classifier"),
        ("On-screen text", "1 title line + 2 subtitle lines (0–11.0 s / 11.0–12.3 s)", "single-frame read"),
        ("Colour", "background #ffffff 91% · black type · blue accent ≈ #2440d8", "frame colour histogram"),
        ("Motion", "mean frame delta 0.73 · peak 5.70 (10.8 s)", "10 fps, 160×120 RGB"),
    ],
    "s2_note": "The automatic split (code/template render 100%, confidence 0.582) is a pixel-statistics estimate and only a hint. Whether the slide was drawn by hand or pulled from a generator cannot be told from the video.",
    "s2_tl_t": "Timeline (in seconds)",
    "tl": [
        ("0.0", "Cold open", "title and subtitle, the 「New token」 box D appears"),
        ("2.5", "Projection", "the Project node fans out into Q_D · K_D · V_D"),
        ("4.0", "Append", "K_D · V_D take column D, the 「Reused」 bracket wraps A·B·C"),
        ("6.0", "Weights", "6.5 · 0.5 · 30.0 · 63.0% → Σ weighted sum → attention output"),
        ("7.0", "Reset", "the slide rewinds to run the same path for token E"),
        ("8.0", "Second token", "E appended · A–D reused → 19.4 · 10.2 · 22.9 · 39.2 · 8.2%"),
        ("11.0", "New subtitle", "「The cache grows. Old entries stay.」 → output box"),
        ("12.3", "Loop", "back to the first frame"),
    ],
    "s2_tl_note": "Timestamps were read off single frames sampled every 0.5 s (±0.3 s).",
    "s3_t": "Token D — one new token lands in the cache",
    "s3_p": [
        "From 0 to 2.5 s it is the setup. A 「New token」 box appears on the left and the token enters a 「Project」 node that fans out into three branches: Q, K and V. Between 2.5 s and 4 s the three are drawn at once — K_D and V_D, and Q_D on the query side.",
        "Around 4 s K_D and V_D move into the table on the right as column D. At that moment a 「Reused」 bracket closes around the A, B and C columns while D is marked 「Appended」 separately. The top row of the table is keys (K) and the bottom row is values (V); the little bars in each cell are a sketch of a vector, not printed values.",
    ],
    "s3_cap": "The 6.5 s frame, redrawn as SVG. The original is a white page with black type and a single blue accent; here it is recoloured with the site's colour tokens so dark mode follows. The author's avatar watermark in the lower-left corner is not drawn.",
    "s3_p2": [
        "Around 6 s Q_D is compared against the keys of A, B, C and D and becomes four weights — 6.5% · 0.5% · 30.0% · 63.0%. They add up to 100.0%. The rightmost column, D, holds the biggest share at 63.0%: the token that just arrived takes the largest slice when it compares with itself. The weights then multiply the values (V), Σ sums them, and an arrow carries the result to 「Attention output」.",
    ],
    "gloss": "On-screen terms — New token · Project · Reused · Appended · Compare keys · Scale + softmax · Weights · Weighted sum · Attention output",
    "s4_t": "Token E — the cache grows to four columns",
    "s4_p": [
        "At 7 s the slide resets so the same path can be run once more for token E. E appears at 8 s, and this time the reuse bracket wraps four columns, A through D. Only the E column is new.",
    ],
    "s4_cap": "The 11.5 s frame, redrawn as SVG. The 「Reused」 bracket reaching D is what differs from the first slide, and the output box now holds a value vector.",
    "s4_p2": [
        "The weights change to 19.4% · 10.2% · 22.9% · 39.2% · 8.2%. They sum to 99.9% because of rounding. The largest share has moved to D (39.2%) and the new token E takes the smallest, 8.2%. That the weights are recomputed for every token is the point of the scene — what gets reused is keys and values; the query and the weights are built fresh each time.",
    ],
    "s4_p3": "At 11.0 s the subtitle changes — 「The cache grows. Old entries stay.」",
    "s5_t": "Why call it a cache — the arithmetic that is skipped",
    "s5_p": [
        "That is everything the clip shows. The diagram below is not in the video; it is a note added here to make the point plain.",
    ],
    "s5_cap": "Explanatory diagram — not a video frame. When the n-th token arrives, the earlier cache columns are read rather than recomputed, and one new column is appended.",
    "s5_p2": [
        "Plain attention recomputes the keys and values of every earlier token at every step. A cache computes them once and reuses them. So a new token needs only three projections — one query and one key-value pair — and in exchange the key comparison grows with the length of the cache.",
        "There is a cost too: the cache grows in proportion to the number of tokens, and nothing leaves unless it is evicted. The clip's closing line says exactly that: 「The cache grows. Old entries stay.」",
    ],
    "s5_note": "The prose in this section is an explanation of the diagram, not something written on the slide. The video shows no formula and no further numbers.",
    "s6_t": "Colour and motion",
    "s6_p": [
        "White ground, black type, and a single blue accent. Grey boxes and grey lines are there to push the parts not yet in play into the background.",
    ],
    "s6_cap": "Top: the palette measured from the frames (quantised to 16 levels, modal values). Bottom: mean difference between frames sampled at 10 fps, bucketed into 0.5 s — how much the picture moved with no sound at all.",
    "s6_p2": [
        "The motion is uneven. 0–2 s is almost still (delta under 0.1), then 4.5–6 s and 8.5–11 s jump — those are the stretches where the weight boxes and the connector arcs are drawn in one go. The single largest frame change is 5.70 at 10.8 s, the moment E's output completes.",
    ],
    "s7_t": "Sources and caveats",
    "s7_items": [
        ("Source post", "<a href=\"{u}\" target=\"_blank\" rel=\"noopener\">x.com/techNmak/status/2138222016285319215</a> · author Tech with Mak (@techNmak) · 2026.12.30. The post text reads 「Holy shit. KV cache finally makes sense.」 (its t.co link resolves back to this same post)."),
        ("On-screen text (quoted verbatim)", "「How KV caching works」 / 「Old keys and values are reused as new tokens arrive.」 (0–11.0 s) / 「The cache grows. Old entries stay.」 (11.0–12.3 s)"),
        ("Measurement", "length, frame size, frame rate and bitrate from ffprobe; shot count and production split from the automatic breakdown; palette and frame deltas from pixel measurements. The automatic classifier is only a hint."),
        ("Rights", "Every reconstruction is an SVG redraw; the source file, frame images and the author's avatar and face are not reproduced (portrait rights). This page comes down if the rights holder asks."),
        ("Verification", "There is no speech in the clip, so the only quotations are on-screen text. This note is not independently verified; the figures were read off the original frames by eye."),
    ],
    "s7_note": "No figure on this page comes from outside the video.",
    "foot_left": "Source video",
    "foot_right": "Figures are measured from the video file and frames. An unofficial personal note.",
    "credit": "Teardown: dogebi",
    "svg": {
        "s1": "Slide reconstruction: new token D is projected into Q, K and V; the A, B and C keys and values in the cache are reused and D is appended. Q_D is compared against four keys, giving weights 6.5, 0.5, 30.0 and 63.0 percent, and the weighted sum becomes the attention output.",
        "s2": "Slide reconstruction: new token E is appended; columns A, B, C and D are reused. Weights are 19.4, 10.2, 22.9, 39.2 and 8.2 percent, and the weighted sum becomes the attention output.",
        "s3": "Explanatory table: one cache column is appended per token step while the earlier columns are reused.",
        "s4": "Palette swatches and a frame-change graph in 0.5 second buckets.",
        "reuse": "reuse", "append": "append", "empty": "—",
        "col": "cache column", "step": "incoming token", "proj": "projection", "cmp": "compare",
        "pal": "measured palette", "mot": "frame change (0.5 s mean, max 2.58)",
        "sec": "s",
    },
}

T["zh"] = {
    "title": "KV 缓存是怎么工作的 — 13 秒幻灯片拆解",
    "desc": "X 用户 @techNmak 的 13 秒无声动画「How KV caching works」拆解：token D 追加进缓存，token E 复用 A~D。画面用 SVG 重绘，并附实测数值。",
    "kicker": "视频拆解笔记 · X @techNmak · 2026.12.30",
    "h1": "新 token 到来时<br>重算什么<br><em>又直接复用什麼</em>",
    "lede": "一条 13 秒的无声动画。在同一张幻灯片上，token D 投影成 Q、K、V，缓存里 A、B、C 的 key 与 value 被直接读回，算出 6.5 · 0.5 · 30.0 · 63.0% 四个权重，再经加权求和得到注意力输出。接着 token E 进来，复用 A~D，只新加一列 —— 缓存变大，旧条目留着。",
    "meta": [
        ("出处", "X · Tech with Mak (@techNmak)<br>「How KV caching works」（13 秒）"),
        ("发布", "2026.12.30 · 13.0 秒<br>1600×1200（4:3）· 60fps"),
        ("互动", "查看 2,956 · 喜欢 69 · 转发 11（采集时）"),
        ("声音", "无 —— 没有音轨的无声幻灯片"),
    ],
    "toc": ["一览", "视频解剖", "token D", "token E", "为什么是缓存", "颜色与动态", "来源与注意"],
    "s1_t": "一览",
    "s1_p": [
        "这条片子在演示，不是讲解。没有旁白也没有声音，图自己把下一个 token 的计算过程走一遍。画面标题是「How KV caching works」，副标题是「Old keys and values are reused as new tokens arrive.」。",
    ],
    "kpis": [("13.0 秒", "时长"), ("5", "token A–E"),
             ("63.0%", "最大权重（token D）"), ("60fps", "帧率")],
    "s1_note": "所有数值都来自对视频文件的直接测量或画面上的数字。画面文字是单帧肉眼读出的，不是作者本人的说明文档。",
    "s2_t": "视频解剖",
    "s2_p": [
        "一张幻灯片做了 13 秒动画。没有镜头也没有人物，唯一的切换在 12.3 秒处 —— 幻灯片回到起始状态。纯白底、黑字，强调色只有一种蓝。",
    ],
    "s2_rows": [
        ("时长 / 分辨率", "13.0 秒 · 1600×1200（4:3）· 恒定 60fps · 780 帧", "ffprobe"),
        ("编码 / 码率", "h264 · 1.36 Mbps · 2.11 MiB · 无音轨", "ffprobe"),
        ("自动检测镜头", "2 个（0.0–12.3 秒 · 12.3–13.0 秒）· 平均 6.5 秒 · 叠化 1", "自动分解结果"),
        ("制作方式", "代码/模板渲染 100%（置信度 0.582 —— 像素统计估计）", "自动分类"),
        ("画面文字", "标题 1 行 + 副标题 2 行（0–11.0 秒 / 11.0–12.3 秒）", "单帧肉眼判读"),
        ("颜色", "背景 #ffffff 占 91% · 黑字 · 蓝色强调 ≈ #2440d8", "帧颜色分布测量"),
        ("动态", "平均帧差 0.73 · 峰值 5.70（10.8 秒）", "10fps 160×120 RGB"),
    ],
    "s2_note": "自动分类（代码/模板渲染 100%，置信度 0.582）是按像素统计做的估算，只能当提示。幻灯片是手绘还是生成工具导出的，仅凭视频判断不了。",
    "s2_tl_t": "时间线（秒）",
    "tl": [
        ("0.0", "开场", "标题与副标题，「New token」框 D 出现"),
        ("2.5", "投影", "Project 节点分出 Q_D · K_D · V_D 三支"),
        ("4.0", "追加", "K_D · V_D 落到缓存 D 列，「Reused」括号圈住 A·B·C"),
        ("6.0", "权重", "6.5 · 0.5 · 30.0 · 63.0% → Σ 加权和 → 注意力输出"),
        ("7.0", "重置", "幻灯片回到开头，用 token E 再走一遍"),
        ("8.0", "第二个 token", "追加 E · 复用 A–D → 19.4 · 10.2 · 22.9 · 39.2 · 8.2%"),
        ("11.0", "换字幕", "「The cache grows. Old entries stay.」 → 输出框"),
        ("12.3", "循环", "回到第一帧重新开始"),
    ],
    "s2_tl_note": "时间码按 0.5 秒间隔取单帧肉眼确认（±0.3 秒）。",
    "s3_t": "token D —— 一个新 token 落进缓存",
    "s3_p": [
        "0 到 2.5 秒是开头。左边出现「New token」框，这个 token 进入「Project」节点后分成 Q、K、V 三支。2.5 到 4 秒之间，K_D、V_D 和查询侧的 Q_D 同时画出来。",
        "4 秒左右 K_D、V_D 落到右侧表格成为 D 列。此时「Reused」括号把 A、B、C 三列圈住，D 单独标成「Appended」。表格上面一行是 key（K），下面一行是 value（V）；每格里的短竖条只是向量的示意，并没有写出具体数值。",
    ],
    "s3_cap": "把 6.5 秒处的画面重绘成 SVG。原片是白底黑字加一种蓝色强调，这里改用站点的颜色变量重新上色，以便跟随深色模式。原片左下角的作者头像水印没有画。",
    "s3_p2": [
        "6 秒左右 Q_D 与 A、B、C、D 的 key 比较，变成四个权重 —— 6.5% · 0.5% · 30.0% · 63.0%，合计 100.0%。最右边的 D 占 63.0%：刚到的 token 和自己的 key 比较时得分最大。随后权重乘到 value（V）上，在 Σ 处相加，再由箭头送到「Attention output」。",
    ],
    "gloss": "画面用词 —— New token 新 token · Project 投影 · Reused 复用 · Appended 追加 · Compare keys 比较 key · Scale + softmax 缩放后做 softmax · Weights 权重 · Weighted sum 加权和 · Attention output 注意力输出",
    "s4_t": "token E —— 缓存长到四列",
    "s4_p": [
        "7 秒时幻灯片重置，好让 token E 再走一遍同样的路。8 秒 E 出现，这次复用括号圈住 A、B、C、D 四列，新增的只有 E 一列。",
    ],
    "s4_cap": "把 11.5 秒处的画面重绘成 SVG。「Reused」括号扩到 D 是与第一张图的区别，输出框里也多了一个向量。",
    "s4_p2": [
        "权重变成 19.4% · 10.2% · 22.9% · 39.2% · 8.2%，合计 99.9% 是四舍五入所致。最大一份移到了 D（39.2%），新来的 E 只有 8.2%。这一段的要点是：权重每个 token 都要重算 —— 复用的只是 key 和 value，query 和权重每次重新做。",
    ],
    "s4_p3": "11.0 秒副标题换成「The cache grows. Old entries stay.」缓存变大，旧条目留着。",
    "s5_t": "为什么叫缓存 —— 省掉的那部分计算",
    "s5_p": [
        "以上是视频给出的全部内容。下面这张图不在视频里，是本笔记为讲清楚而补的示意图。",
    ],
    "s5_cap": "示意图 —— 不是视频画面。第 n 个 token 到来时，缓存里前面的列不再重算，直接读取，只追加一列。",
    "s5_p2": [
        "普通注意力每一步都要把前面所有 token 的 key 和 value 重算一遍。缓存把它们算一次就留下复用。于是新 token 只需要一次 query 和一对 key、value 的投影，代价是比较 key 的次数随缓存长度增长。",
        "代价也很清楚：缓存随 token 数量线性变大，不清就一直在。片尾那句说得很直接：「The cache grows. Old entries stay.」",
    ],
    "s5_note": "本节的文字是对画面的解读，不是幻灯片上写的；视频里没有公式，也没有更多数字。",
    "s6_t": "颜色与动态",
    "s6_p": [
        "白底、黑字，强调只用一种蓝。灰框和灰线用来把还没参与的部分压到背景里。",
    ],
    "s6_cap": "上：从帧里测出的调色板（16 级量化后取众数）。下：以 10fps 取帧算平均帧差，再按 0.5 秒合并 —— 完全无声道时画面动了多少。",
    "s6_p2": [
        "动得不均匀。0~2 秒几乎静止（帧差低于 0.1），4.5~6 秒和 8.5~11 秒明显跳高，那是权重框和连线一次画出来的区间。单帧最大变化出现在 10.8 秒（5.70），正是 E 的输出完成的一刻。",
    ],
    "s7_t": "来源与注意",
    "s7_items": [
        ("原帖", "<a href=\"{u}\" target=\"_blank\" rel=\"noopener\">x.com/techNmak/status/2138222016285319215</a> · 作者 Tech with Mak（@techNmak）· 2026.12.30。帖子原文是「Holy shit. KV cache finally makes sense.」（帖中的 t.co 链接指回这条帖子本身）。"),
        ("画面文字（原样引用）", "「How KV caching works」/「Old keys and values are reused as new tokens arrive.」（0–11.0 秒）/「The cache grows. Old entries stay.」（11.0–12.3 秒）"),
        ("测量", "时长、分辨率、帧率、码率来自 ffprobe；镜头数与制作方式分类来自自动分解；调色板与帧差来自像素测量。自动分类只作提示。"),
        ("权利", "所有画面重绘都是 SVG，不收录原视频文件、帧图片、作者头像和面部（肖像权）。权利人提出即撤下本页。"),
        ("验证", "片中没有人声，所以引用只有画面文字。本笔记未做独立验证，数值是看着原始帧读出来的。"),
    ],
    "s7_note": "本页所有数值都只取自视频本身。",
    "foot_left": "原视频",
    "foot_right": "数值取自视频文件与帧的直接测量。非官方个人笔记。",
    "credit": "拆解整理：dogebi",
    "svg": {
        "s1": "幻灯片重绘：新 token D 投影为 Q、K、V，复用缓存里 A、B、C 的 key 与 value 并追加 D。Q_D 与四个 key 比较，得到 6.5、0.5、30.0、63.0 四个权重，加权和成为注意力输出。",
        "s2": "幻灯片重绘：追加新 token E，复用 A、B、C、D 四列。权重为 19.4、10.2、22.9、39.2、8.2 百分比，加权和成为注意力输出。",
        "s3": "示意图：每一步追加一列缓存，之前的列被复用。",
        "s4": "调色板色块与按 0.5 秒合并的帧变化图。",
        "reuse": "复用", "append": "追加", "empty": "—",
        "col": "缓存列", "step": "到来的 token", "proj": "投影", "cmp": "比较",
        "pal": "实测调色板", "mot": "帧变化（0.5 秒平均，最大 2.58）",
        "sec": "秒",
    },
}

T["ja"] = {
    "title": "KV キャッシュはこう動く — 13 秒スライドの解剖",
    "desc": "X @techNmak の 13 秒の無音アニメ「How KV caching works」の解剖：トークン D がキャッシュに追記され、トークン E が A〜D を再利用する。スライドは SVG で描き直し、実測値を整理した。",
    "kicker": "動画解剖ノート · X @techNmak · 2026.12.30",
    "h1": "新しいトークンが来たら<br>何を計算し直し<br><em>何を使い回すのか</em>",
    "lede": "X に投稿された 13 秒の無音アニメーション。1 枚のスライドの上で、トークン D が Q・K・V に射影され、キャッシュにある A・B・C のキーと値をそのまま読み戻して重み 6.5・0.5・30.0・63.0% を作り、加重和としてアテンション出力を出す。続いてトークン E が来ると A〜D を再利用し、E の 1 列だけを追記する — キャッシュは育ち、古い項目は残る。",
    "meta": [
        ("出典", "X · Tech with Mak (@techNmak)<br>「How KV caching works」（13 秒）"),
        ("公開", "2026.12.30 · 13.0 秒<br>1600×1200（4:3）· 60fps"),
        ("反応", "表示 2,956 · いいね 69 · リポスト 11（取得時点）"),
        ("音声", "なし — 音声トラックの無い無音スライド"),
    ],
    "toc": ["一目で", "動画の解剖", "トークン D", "トークン E", "なぜキャッシュ", "色と動き", "出典と注意"],
    "s1_t": "一目で",
    "s1_p": [
        "この動画は説明ではなく実演だ。声も音も無く、図が次のトークンの計算をそのまま辿る。画面のタイトルは「How KV caching works」、サブタイトルは「Old keys and values are reused as new tokens arrive.」。",
    ],
    "kpis": [("13.0 秒", "長さ"), ("5", "トークン A–E"),
             ("63.0%", "最大の重み（トークン D）"), ("60fps", "フレームレート")],
    "s1_note": "数値は動画ファイルの実測と画面に出ている数字だけから取った。画面の読み取りは単一フレームを目で読んだもので、作者の公式な説明ではない。",
    "s2_t": "動画の解剖",
    "s2_p": [
        "1 枚のスライドを 13 秒だけ動かした動画だ。カメラも人物も無く、カットはスライドが初期状態に戻る 12.3 秒の 1 回だけ。背景は純白、文字は黒、アクセントは青 1 色だけ。",
    ],
    "s2_rows": [
        ("長さ / 解像度", "13.0 秒 · 1600×1200（4:3）· 60fps 固定 · 780 フレーム", "ffprobe"),
        ("コーデック / ビットレート", "h264 · 1.36 Mbps · 2.11 MiB · 音声ストリームなし", "ffprobe"),
        ("自動検出ショット", "2（0.0–12.3 秒 · 12.3–13.0 秒）· 平均 6.5 秒 · ディゾルブ 1", "自動分解の結果"),
        ("制作方式", "コード/テンプレート描画 100%（確信度 0.582 — ピクセル統計による推定）", "自動分類"),
        ("画面の文字", "タイトル 1 行 + サブタイトル 2 行（0–11.0 秒 / 11.0–12.3 秒）", "単一フレームの目視"),
        ("色", "背景 #ffffff 91% · 黒文字 · 青のアクセント ≈ #2440d8", "フレームの色分布"),
        ("動き", "平均フレーム差分 0.73 · 最大 5.70（10.8 秒）", "10fps 160×120 RGB"),
    ],
    "s2_note": "自動分類（コード/テンプレート描画 100%、確信度 0.582）はピクセル統計からの推定で、参考のヒントにすぎない。手描きか生成ツールの出力かは動画だけでは分からない。",
    "s2_tl_t": "場面の流れ（秒）",
    "tl": [
        ("0.0", "導入", "タイトルとサブタイトル、「New token」の箱 D が現れる"),
        ("2.5", "射影", "Project ノードから Q_D · K_D · V_D の三本に分かれる"),
        ("4.0", "追記", "K_D · V_D がキャッシュの D 列に入り、「Reused」の括弧が A・B・C を包む"),
        ("6.0", "重み", "6.5 · 0.5 · 30.0 · 63.0% → Σ の加重和 → アテンション出力"),
        ("7.0", "リセット", "トークン E でもう一度なぞるため先頭に戻る"),
        ("8.0", "2 つ目のトークン", "E を追記 · A–D を再利用 → 19.4 · 10.2 · 22.9 · 39.2 · 8.2%"),
        ("11.0", "字幕が替わる", "「The cache grows. Old entries stay.」 → 出力の箱"),
        ("12.3", "ループ", "最初のフレームに戻って繰り返す"),
    ],
    "s2_tl_note": "タイムコードは 0.5 秒ごとの単一フレームを目で確認して付けた（±0.3 秒）。",
    "s3_t": "トークン D — 新しいトークンが 1 列ぶんキャッシュに入る",
    "s3_p": [
        "0 秒から 2.5 秒は導入。左に「New token」の箱が現れ、そのトークンが「Project」ノードに入って Q・K・V の三本に分かれる。2.5 秒から 4 秒の間に K_D と V_D、そしてクエリ側の Q_D が同時に描かれる。",
        "4 秒ごろ K_D と V_D が右の表に入って D 列になる。このとき「Reused」の括弧が A・B・C の 3 列を包み、D は「Appended」として別に示される。表の上段はキー（K）、下段は値（V）で、各マスの中の短い棒はベクトルの見立てであって数値は書かれていない。",
    ],
    "s3_cap": "6.5 秒地点の画面を SVG で描き直したもの。原画は白地・黒文字・青 1 色のアクセントで、ここではサイトの色トークンで塗り直してダークモードに追随させた。左下の作者アバターの透かしは描いていない。",
    "s3_p2": [
        "6 秒ごろ Q_D が A・B・C・D のキーと比べられ、4 つの重みになる — 6.5% · 0.5% · 30.0% · 63.0%。合計は 100.0%。いちばん右の D が 63.0% で最大で、入ったばかりのトークンが自分自身と比べた分が最も大きい。続いて重みは値（V）に掛けられ、Σ で足されて右の「Attention output」へ出ていく。",
    ],
    "gloss": "画面の用語 — New token 新しいトークン · Project 射影 · Reused 再利用 · Appended 追記 · Compare keys キー比較 · Scale + softmax スケール調整と softmax · Weights 重み · Weighted sum 加重和 · Attention output アテンション出力",
    "s4_t": "トークン E — キャッシュが 4 列に育つ",
    "s4_p": [
        "7 秒でスライドがリセットされる。同じ流れをトークン E でもう一度見せるためだ。8 秒に E が現れ、今回は再利用の括弧が A・B・C・D の 4 列を包む。新しく付くのは E の 1 列だけ。",
    ],
    "s4_cap": "11.5 秒地点の画面を SVG で描き直したもの。「Reused」の括弧が D まで広がったのが 1 枚目との違いで、出力の箱には値のベクトルが入っている。",
    "s4_p2": [
        "重みは 19.4% · 10.2% · 22.9% · 39.2% · 8.2% に変わる。合計 99.9% は表示の丸めによるものだ。最大の取り分は D（39.2%）へ移り、新しく入った E は 8.2% で最小。重みはトークンごとに計算し直される、というのがこの場面の要点だ — 再利用されるのはキーと値で、クエリと重みは毎回作り直される。",
    ],
    "s4_p3": "11.0 秒でサブタイトルが替わる —「The cache grows. Old entries stay.」キャッシュは育ち、古い項目は残る。",
    "s5_t": "なぜキャッシュと呼ぶのか — 省かれている計算",
    "s5_p": [
        "動画が示すのはここまでだ。下の図は動画には無い、筋を通すために足した解説図である。",
    ],
    "s5_cap": "解説図 — 動画の画面ではない。n 番目のトークンが来ると、キャッシュの前の列は計算し直さずに読み、新しい列を 1 つだけ足す。",
    "s5_p2": [
        "素のアテンションは、どのステップでもそれまでの全トークンのキーと値を計算し直す。キャッシュはそれを一度だけ計算して残す仕組みだ。だから新しいトークンに必要な射影はクエリ 1 つとキー・値の 1 対だけになり、代わりにキーの比較はキャッシュの長さぶん増える。",
        "代償もはっきりしている。キャッシュはトークン数に比例して大きくなり、捨てない限り残り続ける。動画の最後の一文がそれをそのまま言う。「The cache grows. Old entries stay.」",
    ],
    "s5_note": "この節の文はスライドに書かれたものではなく、画面の構成を解説したものだ。動画に式も追加の数値も出てこない。",
    "s6_t": "色と動き",
    "s6_p": [
        "白地に黒文字、アクセントは青 1 色だけ。灰色の箱と線は、まだ使われていない部分を奥に下げるためのものだ。",
    ],
    "s6_cap": "上：フレームから測ったパレット（16 段階に丸めて最頻値）。下：10fps で抜いたフレーム間の平均差分を 0.5 秒ごとに束ねたもの — 音が無いのに画面がどれだけ動いたか。",
    "s6_p2": [
        "動きは均一ではない。0〜2 秒はほぼ静止（差分 0.1 未満）、4.5〜6 秒と 8.5〜11 秒で大きく跳ねる — 重みの箱と接続線が一度に描かれる区間だ。単一フレームの最大変化は 10.8 秒（5.70）で、E の出力が完成する瞬間にあたる。",
    ],
    "s7_t": "出典と注意",
    "s7_items": [
        ("元の投稿", "<a href=\"{u}\" target=\"_blank\" rel=\"noopener\">x.com/techNmak/status/2138222016285319215</a> · 作者 Tech with Mak（@techNmak）· 2026.12.30。投稿文は「Holy shit. KV cache finally makes sense.」（投稿内の t.co リンクはこの投稿自身に戻る）。"),
        ("画面の文章（原文どおり）", "「How KV caching works」/「Old keys and values are reused as new tokens arrive.」（0–11.0 秒）/「The cache grows. Old entries stay.」（11.0–12.3 秒）"),
        ("計測", "長さ・解像度・フレームレート・ビットレートは ffprobe、ショット数と制作方式の分類は自動分解、パレットとフレーム差分はピクセルの実測。自動分類は参考のヒントだ。"),
        ("権利", "画面の再現はすべて SVG の描き直しで、元の動画ファイル、フレーム画像、作者のアバターと顔は載せていない（肖像権）。権利者の申し出があればこのページは下げる。"),
        ("検証", "声の無いクリップなので引用は画面の文章だけ。このノートは独立検証しておらず、数値は元のフレームから目で読み取ったものだ。"),
    ],
    "s7_note": "このページの数値はすべて動画の中からのみ取っている。",
    "foot_left": "元の動画",
    "foot_right": "数値は動画ファイルとフレームの実測。非公式の個人ノート。",
    "credit": "解剖・整理：dogebi",
    "svg": {
        "s1": "スライドの再構成：新しいトークン D が Q・K・V に射影され、キャッシュの A・B・C のキーと値を再利用しつつ D を追記する。Q_D が 4 つのキーと比較され、重み 6.5・0.5・30.0・63.0 パーセントになり、加重和がアテンション出力になる。",
        "s2": "スライドの再構成：新しいトークン E を追記し、A・B・C・D の 4 列を再利用する。重みは 19.4・10.2・22.9・39.2・8.2 パーセントで、加重和がアテンション出力になる。",
        "s3": "解説図：トークンが進むたびにキャッシュの列が 1 つ増え、前の列は再利用される表。",
        "s4": "パレットの色見本と 0.5 秒ごとのフレーム変化グラフ。",
        "reuse": "再利用", "append": "追記", "empty": "—",
        "col": "キャッシュ列", "step": "来たトークン", "proj": "射影", "cmp": "比較",
        "pal": "実測パレット", "mot": "フレーム変化（0.5 秒平均、最大 2.58）",
        "sec": "秒",
    },
}

# --------------------------------------------------------------------------- #
#  inline SVG — every fill comes from a CSS variable so dark mode follows
# --------------------------------------------------------------------------- #
FONT = 'font-family="system-ui,-apple-system,Segoe UI,Noto Sans CJK SC,Noto Sans CJK JP,Noto Sans CJK KR,sans-serif"'
MONO = 'font-family="ui-monospace,Consolas,monospace"'
PAT = [[18, 26, 12, 22], [22, 16, 26, 10], [14, 24, 20, 16], [20, 12, 24, 16], [16, 22, 10, 26]]


def vec(x, y, w, h, pat, colour):
    """Four tiny bars inside a box — a stand-in for a vector cell."""
    out = []
    base = y + h - 6
    for i, hv in enumerate(pat):
        bx = x + 10 + i * 10
        out.append(f'<rect x="{bx}" y="{base - hv}" width="5" height="{hv}" rx="1" fill="{colour}"/>')
    return "".join(out)


def arrow_defs(name="arr", colour="var(--accent)"):
    return (f'<defs><marker id="{name}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" '
            f'markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{colour}"/></marker></defs>')


def slide_svg(lang, stage):
    """stage 'd' → the 6.5 s frame (4 cache columns), 'e' → the 11.5 s frame (5 columns)."""
    L = T[lang]["svg"]
    cols = ["A", "B", "C", "D"] if stage == "d" else ["A", "B", "C", "D", "E"]
    xs = [326, 410, 493, 584, 680] if stage == "e" else [326, 420, 506, 600]
    weights = ["6.5%", "0.5%", "30.0%", "63.0%"] if stage == "d" else \
              ["19.4%", "10.2%", "22.9%", "39.2%", "8.2%"]
    pcts = [6.5, 0.5, 30.0, 63.0] if stage == "d" else [19.4, 10.2, 22.9, 39.2, 8.2]
    tail = "D" if stage == "d" else "E"
    sub = ("Old keys and values are reused as new tokens arrive." if stage == "d"
           else "The cache grows. Old entries stay.")
    bw = 72
    bx = [x - 36 + 29 for x in xs]  # centre the weight box under each V cell
    label = L["s1"] if stage == "d" else L["s2"]
    s = [f'<svg viewBox="0 0 800 600" role="img" aria-label="{html.escape(label)}" '
         f'xmlns="http://www.w3.org/2000/svg" {FONT}>', arrow_defs()]
    # header
    s.append('<text x="30" y="50" font-size="26" font-weight="700" fill="var(--ink)">How KV caching works</text>')
    s.append(f'<text x="30" y="80" font-size="13.5" fill="var(--ink-3)">{html.escape(sub)}</text>')
    # left rail (faded in the finished state)
    s.append(f'<text x="14" y="196" font-size="12.5" fill="var(--ink-3)">New token</text>')
    s.append('<rect x="50" y="212" width="46" height="42" rx="5" fill="var(--card)" stroke="var(--rule)" stroke-width="1.4"/>')
    s.append(f'<text x="73" y="240" font-size="15" text-anchor="middle" fill="var(--ink-3)">{tail}</text>')
    s.append(f'<text x="140" y="196" font-size="12.5" fill="var(--ink-3)">Project</text>')
    s.append('<circle cx="183" cy="234" r="18" fill="var(--card)" stroke="var(--rule)" stroke-width="1.4"/>')
    s.append('<path d="M176,240 L192,234 L176,228" fill="none" stroke="var(--ink-3)" stroke-width="1.4" stroke-linejoin="round"/>')
    s.append('<path d="M96,233 L163,233" fill="none" stroke="var(--rule)" stroke-width="1.4"/>')
    s.append('<path d="M201,226 Q240,180 314,178" fill="none" stroke="var(--rule)" stroke-width="1.2" stroke-dasharray="4 4"/>')
    s.append('<path d="M201,242 Q240,268 314,270" fill="none" stroke="var(--rule)" stroke-width="1.2" stroke-dasharray="4 4"/>')
    # cache panel
    x0, x1 = xs[0] - 10, xs[-1] + 68
    s.append(f'<path d="M{x0},146 L{x0},140 L{x1},140 L{x1},146" fill="none" stroke="var(--rule)" stroke-width="1.4"/>')
    s.append(f'<path d="M{x0},150 L{x0},302 L{x1},302 L{x1},150" fill="none" stroke="var(--ink-3)" stroke-width="1.2"/>')
    s.append(f'<text x="{x0 + 8}" y="128" font-size="13" fill="var(--ink-2)" font-weight="700">Reused</text>')
    s.append(f'<text x="{xs[-1] - 4}" y="126" font-size="13" fill="var(--accent)" font-weight="700">Appended</text>')
    s.append(f'<text x="{x0 - 18}" y="180" font-size="13" fill="var(--ink-2)">K</text>')
    s.append(f'<text x="{x0 - 18}" y="272" font-size="13" fill="var(--ink-2)">V</text>')
    for i, cx in enumerate(xs):
        is_new = i == len(xs) - 1
        edge = "var(--accent)" if is_new else "var(--rule)"
        s.append(f'<rect x="{cx}" y="152" width="58" height="46" rx="3" fill="var(--card)" stroke="{edge}" stroke-width="1.4"/>')
        s.append(vec(cx, 152, 58, 46, PAT[i % 5], "var(--accent)" if is_new else "var(--ink-3)"))
        s.append(f'<text x="{cx + 29}" y="226" font-size="12.5" text-anchor="middle" fill="var(--ink-2)">{cols[i]}</text>')
        s.append(f'<rect x="{cx}" y="244" width="58" height="46" rx="3" fill="var(--card)" stroke="{edge}" stroke-width="1.4"/>')
        s.append(vec(cx, 244, 58, 46, list(reversed(PAT[i % 5])), "var(--accent)" if is_new else "var(--ink-3)"))
    # query node
    qcy = 404
    s.append(f'<text x="14" y="{qcy + 4}" font-size="12.5" fill="var(--ink-2)">Compare keys</text>')
    s.append(f'<text x="108" y="{qcy + 58}" font-size="12.5" fill="var(--ink-2)">Scale + softmax</text>')
    s.append(f'<circle cx="185" cy="{qcy}" r="17" fill="var(--card)" stroke="var(--accent)" stroke-width="1.8"/>')
    s.append(f'<text x="185" y="{qcy + 5}" font-size="12.5" text-anchor="middle" fill="var(--ink)">Q_{tail}</text>')
    s.append(f'<path d="M183,296 L183,386" fill="none" stroke="var(--rule)" stroke-width="1.2" stroke-dasharray="4 4"/>')
    # weight boxes
    s.append(f'<text x="222" y="360" font-size="12.5" fill="var(--ink-2)">Weights</text>')
    # connectors first, so boxes cover any crossing
    for i, wx in enumerate(bx):
        cx = wx + bw / 2
        s.append(f'<path d="M{cx},294 L{cx},372" fill="none" stroke="var(--rule)" stroke-width="1.2"/>')
        s.append(f'<path d="M202,{qcy} Q{(202 + cx) / 2},470 {cx},438" fill="none" stroke="var(--accent)" stroke-width="1.2" opacity="0.75"/>')
    for i, wx in enumerate(bx):
        cx = wx + bw / 2
        s.append(f'<rect x="{wx}" y="372" width="{bw}" height="66" rx="4" fill="var(--card)" stroke="var(--rule)" stroke-width="1.4"/>')
        bwid = max(4, round(52 * pcts[i] / 63.0, 1))
        s.append(f'<rect x="{wx + 10}" y="388" width="52" height="6" rx="2" fill="var(--track)"/>')
        s.append(f'<rect x="{wx + 10}" y="388" width="{bwid}" height="6" rx="2" fill="var(--accent)"/>')
        s.append(f'<text x="{cx}" y="424" font-size="14" text-anchor="middle" fill="var(--ink)" font-weight="700">{weights[i]}</text>')
    # sigma + output
    s.append('<text x="452" y="574" font-size="12.5" fill="var(--ink-2)">Weighted sum</text>')
    s.append('<circle cx="505" cy="528" r="16" fill="var(--card)" stroke="var(--accent)" stroke-width="1.6"/>')
    s.append('<text x="505" y="534" font-size="15" text-anchor="middle" fill="var(--accent)">&#931;</text>')
    for i, wx in enumerate(bx):
        cx = wx + bw / 2
        s.append(f'<path d="M{cx},438 Q{cx},512 505,512" fill="none" stroke="var(--accent)" stroke-width="1.2" opacity="0.75"/>')
    if stage == "d":
        s.append('<path d="M523,528 L700,528" fill="none" stroke="var(--ink-3)" stroke-width="1.2" marker-end="url(#arr)"/>')
        s.append('<text x="640" y="574" font-size="12.5" fill="var(--ink-2)">Attention output</text>')
    else:
        s.append('<path d="M523,528 L648,528" fill="none" stroke="var(--ink-3)" stroke-width="1.2" marker-end="url(#arr)"/>')
        s.append('<rect x="654" y="498" width="62" height="60" rx="4" fill="var(--card)" stroke="var(--ink-3)" stroke-width="1.4"/>')
        s.append(vec(654, 498, 62, 60, PAT[3], "var(--ink-3)"))
        s.append('<text x="628" y="574" font-size="12.5" fill="var(--ink-2)">Attention output</text>')
    s.append("</svg>")
    return "".join(s)


def cache_table_svg(lang):
    L = T[lang]["svg"]
    cols = ["A", "B", "C", "D", "E"]
    x0, cw, rh, top = 190, 92, 50, 96
    width = x0 + cw * 5 + 40
    s = [f'<svg viewBox="0 0 {width} 420" role="img" aria-label="{html.escape(L["s3"])}" '
         f'xmlns="http://www.w3.org/2000/svg" {FONT}>']
    s.append(f'<text x="20" y="34" font-size="15" font-weight="700" fill="var(--ink)">'
             f'{"캐시에 열이 하나씩 붙는다" if lang == "ko" else ("one column appended per token" if lang == "en" else ("每个 token 追加一列" if lang == "zh" else "トークンごとに 1 列ずつ増える"))}</text>')
    s.append(f'<text x="20" y="56" font-size="11.5" fill="var(--ink-3)">{html.escape(L["col"])} A–E · {html.escape(L["step"])}</text>')
    for j, c in enumerate(cols):
        s.append(f'<text x="{x0 + cw * j + cw / 2}" y="{top - 8}" font-size="13" text-anchor="middle" fill="var(--ink-2)" font-weight="700">{c}</text>')
    for i in range(5):
        y = top + i * (rh + 4)
        s.append(f'<text x="{x0 - 14}" y="{y + 30}" font-size="12.5" text-anchor="end" fill="var(--ink)">'
                 f'{"토큰" if lang == "ko" else ("token" if lang == "en" else ("token" if lang == "zh" else "トークン"))} {cols[i]}</text>')
        for j in range(5):
            x = x0 + cw * j
            if j < i:
                s.append(f'<rect x="{x}" y="{y}" width="{cw - 8}" height="{rh}" rx="5" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="1"/>')
                s.append(f'<text x="{x + (cw - 8) / 2}" y="{y + 30}" font-size="12" text-anchor="middle" fill="var(--ink-3)">{L["reuse"]}</text>')
            elif j == i:
                s.append(f'<rect x="{x}" y="{y}" width="{cw - 8}" height="{rh}" rx="5" fill="var(--card)" stroke="var(--accent)" stroke-width="1.6"/>')
                s.append(f'<text x="{x + (cw - 8) / 2}" y="{y + 30}" font-size="12" text-anchor="middle" fill="var(--accent)" font-weight="700">{L["append"]}</text>')
            else:
                s.append(f'<text x="{x + (cw - 8) / 2}" y="{y + 30}" font-size="12" text-anchor="middle" fill="var(--ink-3)">{L["empty"]}</text>')
    fy = top + 5 * (rh + 4) + 26
    s.append(f'<text x="20" y="{fy}" font-size="12" fill="var(--ink-3)">'
             f'{"단계마다 새로 뽑는 K/V는 1쌍, 비교하는 키는 캐시 길이만큼." if lang == "ko" else ("one new K/V pair projected per step; comparisons grow with the cache." if lang == "en" else ("每步只射影 1 对新 K/V，比较次数随缓存增长。" if lang == "zh" else "各段で射影する K/V は 1 対、比較はキャッシュの長さぶん。"))}</text>')
    s.append("</svg>")
    return "".join(s)


def palette_svg(lang):
    L = T[lang]["svg"]
    pal = [("#ffffff", "#ffffff", "91%"), ("#1b1b1b", "#1b1b1b", "ink"), ("#2440d8", "#2440d8", "accent"),
           ("#b0b0b0", "#b0b0b0", "borders"), ("#f2f2f2", "#f2f2f2", "cells")]
    s = [f'<svg viewBox="0 0 760 420" role="img" aria-label="{html.escape(L["s4"])}" '
         f'xmlns="http://www.w3.org/2000/svg" {FONT}>']
    s.append(f'<text x="20" y="30" font-size="14" font-weight="700" fill="var(--ink)">{html.escape(L["pal"])}</text>')
    for i, (hexv, _, tag) in enumerate(pal):
        x = 20 + i * 144
        s.append(f'<rect x="{x}" y="44" width="124" height="46" rx="6" fill="{hexv}" stroke="var(--rule)" stroke-width="1"/>')
        s.append(f'<text x="{x}" y="106" font-size="11.5" fill="var(--ink-2)" {MONO}>{hexv}</text>')
    s.append(f'<text x="20" y="158" font-size="14" font-weight="700" fill="var(--ink)">{html.escape(L["mot"])}</text>')
    base, top, maxv = 360, 178, 2.6
    bw, gap = 21, 6
    s.append(f'<line x1="20" y1="{base}" x2="740" y2="{base}" stroke="var(--rule)" stroke-width="1.2"/>')
    for i, d in enumerate(DELTAS):
        h = round((base - top) * min(d, maxv) / maxv, 1)
        x = 20 + i * (bw + gap)
        col = "var(--accent)" if d >= 1.3 else "var(--rule)"
        s.append(f'<rect x="{x}" y="{round(base - h, 1)}" width="{bw}" height="{h}" rx="2" fill="{col}"/>')
        if i % 4 == 0:
            s.append(f'<text x="{x + bw / 2}" y="{base + 16}" font-size="10.5" text-anchor="middle" fill="var(--ink-3)">{i * 0.5:g}</text>')
    s.append(f'<text x="740" y="{base + 32}" font-size="11" text-anchor="end" fill="var(--ink-3)">{L["sec"]} · 0.5</text>')
    s.append(f'<text x="20" y="404" font-size="11.5" fill="var(--ink-3)">'
             + ("평균 0.73 · 최대 5.70 (10.8초)" if lang == "ko" else
                ("mean 0.73 · peak 5.70 (10.8 s)" if lang == "en" else
                 ("平均 0.73 · 峰值 5.70（10.8 秒）" if lang == "zh" else "平均 0.73 · 最大 5.70（10.8 秒）")))
             + '</text>')
    s.append("</svg>")
    return "".join(s)


# --------------------------------------------------------------------------- #
#  page assembly
# --------------------------------------------------------------------------- #
def toc_html(t, ids):
    out = ['<aside class="toc"><div class="toc-title">'
           + ("목차" if t is T["ko"] else ("INDEX" if t is T["en"] else ("目录" if t is T["zh"] else "目次")))
           + "</div>"]
    for href, label in zip(ids, t["toc"]):
        out.append(f'<a href="#{href}">{html.escape(label)}</a>')
    out.append("</aside>")
    return "".join(out)


def lang_switch(lang):
    pre = "" if lang == "ko" else "../"
    out = ['<span class="langs">']
    for code, label in [("ko", "KO"), ("en", "EN"), ("zh", "中文"), ("ja", "日本語")]:
        href = ("../" if lang != "ko" else "") + ("" if code == "ko" else code + "/")
        cls = ' class="on"' if code == lang else ""
        out.append(f'<a{cls} href="{href}">{label}</a>')
    out.append("</span>")
    return "".join(out)


IDS = ["s1", "s2", "s3", "s4", "s5", "s6", "s7"]


def page(lang):
    t = T[lang]
    pre = "" if lang == "ko" else "../"
    url = f"https://{OWNER}.github.io/{SLUG}/"
    lang_href = {"ko": "", "en": "en/", "zh": "zh/", "ja": "ja/"}
    h = []
    h.append("<!doctype html>")
    h.append(f'<html lang="{lang}">')
    h.append("<head>")
    h.append('<meta charset="utf-8">')
    h.append('<meta name="viewport" content="width=device-width, initial-scale=1">')
    h.append(f"<title>{html.escape(t['title'])}</title>")
    h.append(f'<meta name="description" content="{html.escape(t["desc"])}">')
    h.append('<meta name="theme-color" content="#ebf0ed" media="(prefers-color-scheme: light)">')
    h.append('<meta name="theme-color" content="#111b22" media="(prefers-color-scheme: dark)">')
    h.append('<script>(function(){try{var r=document.documentElement;var s=localStorage.getItem(\'theme\');'
             'if(s===\'light\'||s===\'dark\'){r.dataset.theme=s;return;}'
             'var o=!!(window.matchMedia&&window.matchMedia(\'(prefers-color-scheme: dark)\').matches);'
             'r.dataset.theme=o?\'dark\':\'light\';}catch(e){}})();</script>')
    h.append(f'<link rel="stylesheet" href="{pre}styles.css">')
    h.append(f'<link rel="canonical" href="{url}{lang_href[lang]}">')
    for code in LANGS:
        h.append(f'<link rel="alternate" hreflang="{code}" href="{url}{lang_href[code]}">')
    h.append(f'<link rel="alternate" hreflang="x-default" href="{url}">')
    h.append("</head>")
    h.append("<body>")
    # topbar
    h.append('<div class="topbar"><div class="wrap">')
    h.append(f"<span>{html.escape(t['kicker'])}</span>")
    h.append('<span class="right"><button class="themebtn" type="button" data-theme-toggle '
             'aria-label="Toggle dark mode"><span class="moon" aria-hidden="true"></span>'
             '<span class="sun" aria-hidden="true"></span></button>' + lang_switch(lang) + "</span>")
    h.append("</div></div>")
    # hero
    h.append('<header class="wrap"><div class="hero"><div>')
    h.append(f'<p class="kicker">{html.escape(t["kicker"])}</p>')
    h.append(f"<h1>{t['h1']}</h1>")
    h.append(f'<p class="lede">{html.escape(t["lede"])}</p>')
    h.append("</div>")
    h.append('<dl class="hero-meta">')
    for dt, dd in t["meta"]:
        h.append(f"<dt>{html.escape(dt)}</dt><dd>{dd}</dd>")
    h.append("</dl></div></header>")
    h.append('<div class="wrap"><div class="shell">')
    h.append(toc_html(t, IDS))
    h.append("<main>")
    # 01
    h.append('<section id="s1">')
    h.append(f'<h2><span class="num">01</span>{html.escape(t["s1_t"])}</h2>')
    for p in t["s1_p"]:
        h.append(f"<p>{html.escape(p)}</p>")
    h.append('<div class="kpis">')
    for v, k in t["kpis"]:
        h.append(f'<div class="kpi"><span class="v">{html.escape(v)}</span><span class="k">{html.escape(k)}</span></div>')
    h.append("</div>")
    h.append(f'<p class="note">{html.escape(t["s1_note"])}</p>')
    h.append("</section>")
    # 02
    h.append('<section id="s2">')
    h.append(f'<h2><span class="num">02</span>{html.escape(t["s2_t"])}</h2>')
    for p in t["s2_p"]:
        h.append(f"<p>{html.escape(p)}</p>")
    h.append("<table><thead><tr>"
             + "".join(f"<th>{x}</th>" for x in (["항목", "측정값", "도구"] if lang == "ko" else
                                                 ["Item", "Measured", "Tool"] if lang == "en" else
                                                 ["项目", "实测", "工具"] if lang == "zh" else
                                                 ["項目", "実測", "手段"]))
             + "</tr></thead><tbody>")
    for a, b, c in t["s2_rows"]:
        h.append(f'<tr><td>{html.escape(a)}</td><td>{html.escape(b)}</td><td class="small">{html.escape(c)}</td></tr>')
    h.append("</tbody></table>")
    h.append(f'<p class="small">{html.escape(t["s2_note"])}</p>')
    h.append(f'<h3>{html.escape(t["s2_tl_t"])}</h3>')
    h.append('<div class="timeline">')
    for ts, title, desc in t["tl"]:
        h.append(f'<div class="tl-row"><span class="tl-time">{ts}</span>'
                 f'<span class="tl-title">{html.escape(title)}</span>'
                 f'<span class="tl-desc">{html.escape(desc)}</span></div>')
    h.append("</div>")
    h.append(f'<p class="note">{html.escape(t["s2_tl_note"])}</p>')
    h.append("</section>")
    # 03
    h.append('<section id="s3">')
    h.append(f'<h2><span class="num">03</span>{html.escape(t["s3_t"])}</h2>')
    h.append(f"<p>{html.escape(t['s3_p'][0])}</p>")
    h.append(f"<p>{html.escape(t['s3_p'][1])}</p>")
    h.append(f'<div class="chartwrap">{slide_svg(lang, "d")}</div>')
    h.append(f'<p class="note">{html.escape(t["s3_cap"])}</p>')
    h.append(f"<p>{html.escape(t['s3_p2'][0])}</p>")
    h.append(f'<p class="small">{html.escape(t["gloss"])}</p>')
    h.append("</section>")
    # 04
    h.append('<section id="s4">')
    h.append(f'<h2><span class="num">04</span>{html.escape(t["s4_t"])}</h2>')
    h.append(f"<p>{html.escape(t['s4_p'][0])}</p>")
    h.append(f'<div class="chartwrap">{slide_svg(lang, "e")}</div>')
    h.append(f'<p class="note">{html.escape(t["s4_cap"])}</p>')
    h.append(f"<p>{html.escape(t['s4_p2'][0])}</p>")
    h.append(f"<p>{html.escape(t['s4_p3'])}</p>")
    h.append("</section>")
    # 05
    h.append('<section id="s5">')
    h.append(f'<h2><span class="num">05</span>{html.escape(t["s5_t"])}</h2>')
    h.append(f"<p>{html.escape(t['s5_p'][0])}</p>")
    h.append(f'<div class="chartwrap">{cache_table_svg(lang)}</div>')
    h.append(f'<p class="note">{html.escape(t["s5_cap"])}</p>')
    for p in t["s5_p2"]:
        h.append(f"<p>{html.escape(p)}</p>")
    h.append(f'<p class="small">{html.escape(t["s5_note"])}</p>')
    h.append("</section>")
    # 06
    h.append('<section id="s6">')
    h.append(f'<h2><span class="num">06</span>{html.escape(t["s6_t"])}</h2>')
    h.append(f"<p>{html.escape(t['s6_p'][0])}</p>")
    h.append(f'<div class="chartwrap">{palette_svg(lang)}</div>')
    h.append(f'<p class="note">{html.escape(t["s6_cap"])}</p>')
    h.append(f"<p>{html.escape(t['s6_p2'][0])}</p>")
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
    h.append("</main></div></div>")
    # footer
    h.append('<footer><div class="wrap">')
    h.append(f'<div><span>{html.escape(t["foot_left"])}</span>: '
             f'<a href="{SRC_URL}" target="_blank" rel="noopener">X · Tech with Mak (@techNmak)</a><br>'
             f'{html.escape(t["credit"])} · {DATE}</div>')
    h.append(f'<div>{html.escape(t["foot_right"])}<br>{DATE}</div>')
    h.append("</div></footer>")
    h.append(f"<script>window.LANG='{lang}';</script>")
    h.append(f'<script src="{pre}theme.js" defer></script>')
    h.append("</body>")
    h.append("</html>")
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
