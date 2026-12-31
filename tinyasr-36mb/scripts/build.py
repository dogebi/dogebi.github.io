#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the 4-locale teardown page for the 2:50 vertical Short on TinyASR (Solostack).

Every visual is an inline <svg> drawn here — no photos, no video stills, no faces.
Run: python3 scripts/build.py
"""
import html
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SLUG = "tinyasr-36mb"
OWNER = "dogebi"
LANGS = ["ko", "en", "zh", "ja"]
DATE = "2026.12.31"
SRC_URL = "https://www.youtube.com/shorts/MpXxJuKWH40"

# act: start (s), end (s), eojeol
ACTS = [(0, 7, 25), (7, 31, 106), (31, 63, 212), (63, 79, 97),
        (79, 116, 236), (116, 133, 104), (133, 149, 111), (149, 170, 143)]

BD = {}
try:
    BD = json.loads((ROOT / "out" / "breakdown.json").read_text(encoding="utf-8"))
except Exception:
    BD = {}

T = {}

T["ko"] = {
    "title": "36MB 받아쓰기 AI, 1.6GB만큼 정확할까 — TinyASR 2분 50초 실측 해부",
    "desc": "Solostack 2분 50초 쇼츠 해부. 텔레그램 TinyASR 36MB가 FLEURS 한국어 120문장에서 2.96%, Whisper large-v3-turbo 1.6GB가 2.72% — 40분의 1 크기로 비슷한 정확도. 소음 10dB/5dB, 7분 13초 음성을 18.7초에, 라이선스 변경까지. 화면은 SVG 재구성.",
    "kicker": "영상 해부 노트 · YouTube Solostack · 2026.12.31",
    "h1": "36MB 받아쓰기 AI,<br>1.6GB만큼 정확할까 —<br><em>TinyASR 2분 50초 실측 해부</em>",
    "lede": "Solostack이 텔레그램이 공개한 36MB 받아쓰기 모델 TinyASR을 한국어 120문장으로 직접 재 봤다. 100글자에 3글자 틀림(2.96%) — 1.6GB Whisper turbo(2.72%)와 사실상 같고 크기는 40분의 1. 세로 화면은 밤의 3D 책상 위에 카드·폰·바 차트를 올리는 한 가지 틀을 반복한다.",
    "meta": [
        ("원본", "YouTube · Solostack<br>「36MB 받아쓰기 AI, 1.6GB만큼 정확할까」"),
        ("공개", "2026.12.30 · 2분 50초 (169.9초)<br>1080×1920 세로 · 30fps"),
        ("반응", "조회 7,027 · 좋아요 189 (2.7%) · 댓글 3 · 구독자 17,900 (수집 시점)"),
        ("소리", "남성 내레이션 + 음악(≈126 BPM) · 평균 −19.2 dBFS"),
    ],
    "toc": ["한눈에", "영상 해부", "8막 타임라인", "정확도 — 36MB vs 1.6GB", "소음 조건",
            "속도와 무게", "한계 셋과 라이선스", "출처와 주의"],
    "s1_t": "한눈에",
    "s1_p": [
        "Solostack이 12월 30일, 텔레그램이 공개한 36MB 받아쓰기 모델 TinyASR을 FLEURS 한국어 120문장으로 직접 재 봤다. 결과는 100글자당 3글자쯤 틀림(글자 오류율 2.96%). 1.6GB짜리 Whisper large-v3-turbo는 2.72%로 사실상 같은데 크기는 40분의 1이다.",
        "작은 모델끼리는 차이가 크다. Whisper tiny 78MB 18.03%, base 148MB 11.01%, small 488MB 5.22%. 말소리를 섞은 조건에서는 10dB에서 TinyASR 6.13% · small 21.2% · turbo 3.56%, 5dB에서는 24.5% · 56.5% · 17.8%로 벌어진다. 7분 13초 음성을 안드로이드 폰에서 18.7초, 맥 미니 코어 하나로 23.3초에 받아썼고, 12월 29일 라이선스가 Apache 2.0으로 바뀌었다(crates.io 0.1.0은 아직 GPL 표시).",
    ],
    "kpis": [
        ("36 MB", "TinyASR · Whisper turbo 1.6GB의 1/40"),
        ("2.96%", "FLEURS 한국어 120문장 CER (제작자 측정)"),
        ("18.7초", "7분 13초 음성을 안드로이드 폰에서"),
        ("3가지", "한계 — 5dB 소음 · 낯선 이름 · 화자 구분"),
    ],
    "s1_note": "정확도·속도 수치는 제작자가 직접 쟀다고 설명란에 적은 값이다. 조회·구독 숫자는 수집 시점 기준.",
    "s2_t": "영상 해부",
    "s2_p": [
        "화면 틀은 하나다. 어두운 방 3D 책상(스탠드 조명, 모니터, 소파) 위에 큰 제목이 두 줄로 뜨고, 그 아래 카드·폰·바 차트가 놓인다. 제목은 흰색 + 앰버(#ffc86a), 배경은 남색(#0e101d), 카드는 #151821, 강조 바는 앰버(#ffbe65)와 블루(#92a7e0) 두 가지다. 왼쪽 위에 'Solostack' 워터마크가 상시 고정된다.",
        "자막은 하단 중앙 약 77~79% 높이에 검은 박스 없이 흰 글씨로 깔린다. 그 위(약 73%)에 큰 한 줄 캡션이, 아래(81~83%)에 측정 조건과 수치를 작게 적은 출처 줄이 상시 붙는다. 말은 2분 50초 내내 한 사람의 내레이션, 분당 408자다.",
    ],
    "s2_rows": [
        ("길이", "{LEN} (2:50) · 1080×1920 세로 · 30fps", "ffprobe"),
        ("코덱 / 비트레이트", "VP9 + Opus · 1.44 Mbps · 30.6 MB (다운로드본)", "ffprobe"),
        ("컷", "{SHOTS}", "자동 분해"),
        ("제작 방식 (참고)", "{VERDICT}", "자동 분류 · 힌트"),
        ("말", "한 사람 내레이션 · 1,155자 · 분당 408자", "자막 json3"),
        ("소리", "평균 −19.2 dBFS · 피크 −1.5 dBFS · 음악 ≈126 BPM", "ffmpeg / 자동 분석"),
        ("주요 색", "#0e101d 남색 배경 · #ffbe62 앰버 바 · #92a7e0 블루 바 · #151821 카드", "프레임 픽셀"),
        ("화면 틀", "제목(10~17%) · 3D 책상 위 카드/폰 · 워터마크 Solostack(좌상단 2~4%)", "프레임 판독"),
        ("자막", "하단 중앙 y≈77~79% · 흰 글씨, 박스 없음", "프레임 판독"),
        ("출처 줄", "y≈81~83%에 측정 조건·수치를 작게 상시 표기", "프레임 판독"),
    ],
    "s2_note": "제작 방식 비율은 자동 분류의 추정이라 참고용이다. 길이·비트레이트·컷·음량·자막 위치는 직접 잰 값이다.",
    "s3_t": "8막 타임라인",
    "s3_p": [
        "설명란에 챕터가 없다. 자막의 화제 전환으로 끊으면 여덟 덩어리다 — 훅, 정확도 비교, 소음 섞기, 실시간·속도, 작은 이유와 옛 기기, 한계 셋, 라이선스 변경, 쓰임과 데모.",
        "가장 긴 막은 '작은 이유와 옛 기기'(37초)다. 훅(0:00)에서 던진 36MB가 0:07에 100칸 격자(3칸 빨강)로 증명되고, 0:31 소음, 1:03 실시간, 1:19 구조로 이어진다. 마지막 20초는 라이선스 예외 조건과 '설치 없이 데모' 링크 안내로 닫는다.",
    ],
    "s3_cap": "여덟 막의 길이와 어절 수, 한 줄 요약. 경계는 자막의 화제 전환에서 잡았다.",
    "act_names": ["훅", "정확도 비교", "소음 섞기", "실시간·속도", "작은 이유·옛 기기",
                  "한계 셋", "라이선스 변경", "쓰임·데모"],
    "act_desc": [
        "텔레그램 36MB TinyASR 공개 · 120문장에서 100글자에 3글자 · 1.6GB turbo도 3글자",
        "100칸 격자: TinyASR 3칸 vs Whisper 타이니 18칸 · small 5칸 · turbo 1.6GB 3칸",
        "여러 사람 말소리 섞기 · 10dB: 6/21/4글자 · '소방→초반' 예시 · 터보만 더 정확",
        "말하는 중에도 글자가 나오고 스스로 고침 · 7분 음성 19초 · 인터넷 불필요",
        "언어별 모델 10~17MB + 압축 · 메모리 200MB · 구형 ARM 코드 · 맥 미니 1코어 23초",
        "5dB 24.5%(터보 18) · 낯선 이름 티베트→티벡 · 화자 구분 기능 없음",
        "12월 29일 Apache 2.0으로 변경 · 앱에 넣어도 소스 공개 불필요 · crates.io 0.1.0은 GPL",
        "오프라인 강의·상담 녹음 · 글자별 시각으로 자막 제작 · 설치 없이 웹 데모에서 체험",
    ],
    "s3_note": "막 경계(초): 0 / 7 / 31 / 63 / 79 / 116 / 133 / 149 / 170. 어절 수는 자막 구간별 합산.",
    "s4_t": "정확도 — 36MB 대 1.6GB",
    "s4_p": [
        "제작자가 설명란에 공개한 표다. FLEURS 한국어 120문장, 12월 30일 직접 측정: TinyASR 36MB 2.96%, Whisper large-v3-turbo 1.6GB 2.72%. 조용한 조건에서 이 차이는 오차 범위 안이라고 영상은 말한다. 이어서 Whisper small 488MB 5.22%, base 148MB 11.01%, tiny 78MB 18.03%다.",
        "영상은 이를 100칸 격자로 보여준다. TinyASR 카드는 3칸이 빨갛고 Whisper 타이니는 18칸이 빨갛다 — '100글자에 3글자 대 18글자'. 아래 장면에서 모델을 바꿔 칸이 칠해지는 걸 다시 볼 수 있다.",
    ],
    "s4_cap": "설명란 표와 화면 숫자를 그대로 그린 가로 막대. 막대 길이는 글자 오류율(0~20%)에 비례하고, 오른쪽에 100글자당 오류 칸 수를 함께 적었다.",
    "s4_note": "수치는 모두 제작자 측정값이다. 이 노트가 FLEURS에서 다시 돌린 값이 아니다.",
    "s5_t": "소음 조건 — 10dB와 5dB",
    "s5_p": [
        "여러 사람 말소리를 섞은 조건이다. 10dB에서는 TinyASR 6.13%, Whisper small 21.2%, turbo 3.56%로 '작은 모델 중 앞선다'. 5dB로 더 크게 섞으면 TinyASR 24.5%, small 56.5%, turbo 17.8%로 벌어진다.",
        "화면은 한 문장을 예로 든다 — '소방 구조대원들이 결국 오후 11시 35분까지 불을 껐다'. TinyASR은 맞게 받아썼고, 두 배 크기의 Whisper 타이니는 소방을 '초반'으로, 껐다를 '건다'로 적었다고 영상은 말한다. 화면에는 TinyASR 카드에 '✓ 맞음' 표시가 붙는다.",
    ],
    "s5_cap": "10dB와 5dB 두 조건의 글자 오류율. 영상 바 차트에는 반올림한 100글자당 칸 수(6·21·4 / 24·18)가 크게 표시된다.",
    "s5_note": "10dB·5dB는 말소리와 배경음을 섞은 비율이다. 화면 자막은 자동 자막이라 고유명사가 틀릴 수 있다.",
    "s6_t": "속도와 무게",
    "s6_p": [
        "이미 녹음된 파일은 더 빠르다. 7분 13초(433초) 음성을 안드로이드 폰 크롬에서 18.7초, 맥 미니에서 최신 칩 기능을 끄고 코어 하나로 23.3초에 받아썼다(제작자 측정). 모델만 받아 두면 인터넷 없이 돌고 메모리는 200MB 수준, 구형 ARM용 코드도 들어 있다.",
        "작은 이유는 언어별 모델 분리와 압축이다. 화면의 언어 칩은 한국어 14.5MB, 日本語 17.2MB, Tiếng Việt 14.8MB, Français 10MB, Español 10MB, 中文 15MB, Türkçe 16MB, English 15.6MB다. 한국어만 쓸 거면 그 모델만 받으면 된다. 제목의 '36MB'는 영상이 모델을 소개한 숫자이고, 화면 한국어 칩은 14.5MB — 두 숫자는 서로 다른 코드를 가리키는 것으로 보인다.",
    ],
    "s6_cap": "왼쪽: 433초 음성을 처리한 시간(초). 오른쪽: 같은 조건에서 비교한 모델 크기 사다리(막대는 제곱근 눈금).",
    "s6_note": "속도는 안드로이드 폰 크롬과 맥 미니(최신 칩 기능 끔, 코어 하나)에서 잰 값이다. 구형 폰과 라즈베리 파이는 직접 재지 않았다고 영상은 밝힌다.",
    "s7_t": "한계 셋과 라이선스 변경",
    "s7_p": [
        "① 아주 시끄러운 5dB에서는 TinyASR도 100글자에 24글자를 틀린다(터보도 18글자). ② 낯선 이름에 약하다 — '티베트'를 '티벡'으로 적었다. ③ 여러 명이 말할 때 화자가 누구인지 나누는 기능은 없다.",
        "12월 29일 라이선스가 바뀌었다. 전에는 앱에 넣어 배포하면 앱 소스도 함께 공개해야 했지만, 이제 깃허브의 최신 코드는 Apache 2.0이라 조건을 지키면 소스를 공개하지 않고 유료 앱에 넣을 수 있다. 다만 crates.io의 0.1.0은 12월 30일 기준 GPL로 표시돼 있고 깃허브 최신 코드와 버전 번호가 같으니 확인하고 쓰라고 영상은 덧붙인다.",
    ],
    "s7_cap": "한계 셋과 라이선스 비교. 라이선스 문구는 영상이 설명한 내용을 요약한 것이고 법적 판단이 아니다.",
    "s7_note": "제작자는 설명란에서 '매출 자료는 예시이고, 폰과 맥 화면은 실제 기록을 바탕으로 재현했다'고 밝힌다.",
    "s8_t": "출처와 주의",
    "s8_items": [
        ("원본", "<a href=\"{u}\" target=\"_blank\" rel=\"noopener\">youtube.com/shorts/MpXxJuKWH40</a> · 채널 Solostack · 2026.12.30 공개 · 2분 50초."),
        ("링크", "데모(설치 없음) dkaraush.github.io/tinyasr/web · 깃허브 github.com/dkaraush/tinyasr · 모델 huggingface.co/TelegramMessenger/TinyASR · 라이선스 변경 커밋 ded454fb88."),
        ("인용", "내용은 한국어 자동 자막(json3, 81줄)과 화면 판독으로 요약했다. 인용부호 없는 문장은 요약·의역이다."),
        ("제작자 측정", "글자 오류율·소음 조건·속도 수치는 제작자가 직접 쟀다고 설명란에 적은 값이며 이 노트가 재현하지 않았다."),
        ("영상 고지", "설명란에 '매출 자료는 예시이고, 폰과 맥 화면은 실제 기록을 바탕으로 재현했습니다'라고 적혀 있다."),
        ("자료 출처", "시험 문장 FLEURS(Google, CC BY 4.0, 말소리를 섞어 편집) · 낭독 현진건 「술 권하는 사회」 LibriVox(퍼블릭 도메인) · 3D 재질 일부 Poly Haven(CC0)."),
        ("권리", "모든 시각물은 SVG 재구성이다. 영상 파일, 캡처, 폰 화면 이미지, 인물 이미지는 싣지 않았다. 권리자가 요청하면 내린다."),
    ],
    "s8_note": "숫자는 영상 자막·화면·설명란에서 가져왔다. 내레이션과 화면이 다른 곳은 본문에 표시했다.",
    "foot_left": "원본 영상",
    "foot_right": "측정값은 다운로드본과 프레임에서 직접 잰 값. 비공식 개인 노트.",
    "credit": "영상 해부 · 정리: dogebi",
    "svg": {
        "s3": "여덟 막 타임라인: 훅, 정확도 비교, 소음 섞기, 실시간·속도, 작은 이유와 옛 기기, 한계 셋, 라이선스 변경, 쓰임과 데모.",
        "s4": "글자 오류율 가로 막대: TinyASR 36MB 2.96%, Whisper large-v3-turbo 1.6GB 2.72%, small 5.22%, base 11.01%, tiny 18.03%.",
        "s5": "10dB와 5dB 소음 조건에서 TinyASR, Whisper small, Whisper turbo의 글자 오류율.",
        "s6": "433초 음성 처리 시간 18.7초와 23.3초, 그리고 모델 크기 사다리 36MB~1.6GB.",
        "s3head": "8막 타임라인",
        "s4head": "글자 오류율 — 낮을수록 정확",
        "s4legend1": "TinyASR", "s4legend2": "Whisper",
        "s4col": "100글자 중 틀린 칸",
        "s5head": "소음 조건별 오류",
        "s5a": "10dB 섞음", "s5b": "5dB 섞음",
        "s6head": "속도와 크기",
        "s6a": "7분 13초(433초) 음성 처리 시간", "s6rows": ["안드로이드 폰 크롬", "맥 미니 1코어"],
        "s6b": "모델 크기", "s6foot": "메모리 200MB · 인터넷 없이 동작 · 구형 ARM 코드 포함",
        "s7head": "한계와 라이선스",
    },
}

T["en"] = {
    "title": "A 36MB transcription model vs 1.6GB — TinyASR, a 2m50s Short torn down",
    "desc": "Teardown of Solostack's 2m50s Short. Telegram's 36MB TinyASR scores 2.96% CER on FLEURS Korean 120 sentences; Whisper large-v3-turbo (1.6GB) scores 2.72% — 1/40 the size, same accuracy. Noisy 10dB/5dB mixes, 7m13s audio in 18.7s, and a licence change. Visuals are SVG redraws.",
    "kicker": "Video teardown note · YouTube Solostack · 2026.12.31",
    "h1": "A 36MB transcriber,<br>as accurate as 1.6GB? —<br><em>TinyASR in 2m50s, torn down</em>",
    "lede": "Solostack tested Telegram's 36MB TinyASR on 120 Korean sentences: about 3 characters wrong per 100 (2.96%), essentially level with 1.6GB Whisper large-v3-turbo (2.72%) at 1/40 the size. The vertical frame repeats one template — a 3D night desk with cards, phones and bar charts under a two-line headline.",
    "meta": [
        ("Source", "YouTube · Solostack<br>「36MB 받아쓰기 AI, 1.6GB만큼 정확할까」"),
        ("Posted", "2026.12.30 · 2m50s (169.9 s)<br>1080×1920 vertical · 30fps"),
        ("Reach", "7,027 views · 189 likes (2.7%) · 3 comments · 17,900 subscribers (at capture)"),
        ("Audio", "male narrator + music (≈126 BPM) · mean −19.2 dBFS"),
    ],
    "toc": ["At a glance", "Anatomy", "Eight acts", "Accuracy — 36MB vs 1.6GB", "Noise conditions",
            "Speed and size", "Three limits & the licence", "Sources & caveats"],
    "s1_t": "At a glance",
    "s1_p": [
        "On December 30 Solostack tested Telegram's 36MB transcription model TinyASR on 120 FLEURS Korean sentences. Result: about three characters wrong per hundred (2.96% character error rate). Whisper large-v3-turbo at 1.6GB scores 2.72% — essentially the same, at 1/40 the size.",
        "Among small models the gap is wide: Whisper tiny 78MB 18.03%, base 148MB 11.01%, small 488MB 5.22%. With voices mixed together it is 6.13% / 21.2% / 3.56% at 10dB and 24.5% / 56.5% / 17.8% at 5dB. Seven minutes of audio took 18.7 s on an Android phone and 23.3 s on a single Mac mini core; the licence changed to Apache 2.0 on Dec 29 (crates.io 0.1.0 still shows GPL).",
    ],
    "kpis": [
        ("36 MB", "TinyASR · 1/40 of Whisper turbo's 1.6GB"),
        ("2.96%", "CER on FLEURS Korean 120 sentences (author-measured)"),
        ("18.7 s", "for 7m13s of audio on an Android phone"),
        ("3 limits", "5dB noise · unfamiliar names · no speaker split"),
    ],
    "s1_note": "Accuracy and speed figures are the author's own measurements as stated in the description. Reach numbers are as captured.",
    "s2_t": "Anatomy",
    "s2_p": [
        "One layout throughout: a dark 3D desk (lamp, monitor, sofa) with a two-line headline on top and cards, phones and bar charts below it. Headline is white + amber (#ffc86a); background is navy (#0e101d), cards #151821, bars amber (#ffbe65) and blue (#92a7e0). A 'Solostack' watermark sits top-left the whole time.",
        "Subtitles sit at about 77–79% height, white on no box. A large single-line caption sits above them (~73%) and a small credit strip with test conditions and numbers runs at 81–83%. One narrator talks for all 2m50s at about 408 characters per minute.",
    ],
    "s2_rows": [
        ("Length", "{LEN} (2:50) · 1080×1920 vertical · 30fps", "ffprobe"),
        ("Codec / bitrate", "VP9 + Opus · 1.44 Mbps · 30.6 MB (downloaded copy)", "ffprobe"),
        ("Cuts", "{SHOTS}", "auto breakdown"),
        ("Production (hint)", "{VERDICT}", "classifier · hint only"),
        ("Speech", "single narrator · 1,155 chars · 408 chars/min", "caption json3"),
        ("Audio", "mean −19.2 dBFS · peak −1.5 dBFS · music ≈126 BPM", "ffmpeg / auto analysis"),
        ("Key colours", "#0e101d navy · #ffbe62 amber bar · #92a7e0 blue bar · #151821 card", "frame pixels"),
        ("Layout", "headline (10–17%) · cards/phones on a 3D desk · Solostack watermark (top-left 2–4%)", "frame read"),
        ("Subtitles", "bottom centre y≈77–79% · white text, no box", "frame read"),
        ("Credit strip", "y≈81–83%, test conditions and numbers in small type", "frame read"),
    ],
    "s2_note": "The production mix is an automatic estimate and only a hint here. Length, bitrate, cuts, loudness and subtitle position are measured.",
    "s3_t": "Eight acts",
    "s3_p": [
        "No chapters in the description. Cutting the captions at topic turns gives eight blocks: hook, accuracy, noise, live speed, why it is small and old devices, three limits, the licence change, uses and demo.",
        "The longest block is 'why it is small and old devices' (37 s). The 36MB claim from 0:00 is proved at 0:07 with a 100-cell grid (3 red cells), then noise at 0:31, live text at 1:03, architecture at 1:19. The last 20 s close with the licence exception and the no-install demo link.",
    ],
    "s3_cap": "Length, word-blocks and a one-line summary of the eight acts. Boundaries come from topic turns in the captions.",
    "act_names": ["Hook", "Accuracy", "Noise mix", "Live · speed", "Why small · old devices",
                  "Three limits", "Licence change", "Uses · demo"],
    "act_desc": [
        "Telegram's 36MB TinyASR · 3 chars wrong per 100 · 1.6GB turbo also 3 chars",
        "100-cell grid: TinyASR 3 cells vs Whisper tiny 18 · small 5 · turbo 1.6GB 3",
        "Voices mixed · 10dB: 6 / 21 / 4 chars · '소방→초반' example · only turbo better",
        "Text appears live and self-corrects · 7-minute audio in 19 s · no internet needed",
        "per-language models 10–17MB + compression · 200MB RAM · old ARM code · Mac mini 1 core 23 s",
        "5dB 24.5% (turbo 18) · unfamiliar names Tibet→티벡 · no speaker separation",
        "Dec 29 licence → Apache 2.0 · embed in apps without publishing source · crates.io 0.1.0 GPL",
        "Offline lectures and counselling recordings · per-character timestamps for subtitles · web demo",
    ],
    "s3_note": "Act boundaries (seconds): 0 / 7 / 31 / 63 / 79 / 116 / 133 / 149 / 170. Word-blocks are summed per act from the captions.",
    "s4_t": "Accuracy — 36MB against 1.6GB",
    "s4_p": [
        "The table the author published in the description. FLEURS Korean, 120 sentences, measured on Dec 30: TinyASR 36MB 2.96%, Whisper large-v3-turbo 1.6GB 2.72%. The video says that gap in quiet conditions is inside the error margin. Then Whisper small 488MB 5.22%, base 148MB 11.01%, tiny 78MB 18.03%.",
        "The video shows this as a 100-cell grid: the TinyASR card has 3 red cells, Whisper tiny has 18 — '3 characters wrong per 100 against 18'. The scene below lets you switch models and watch the cells fill.",
    ],
    "s4_cap": "Horizontal bars redrawn from the description's table and the on-screen numbers. Bar length is the character error rate (0–20%); the right column is wrong cells per 100.",
    "s4_note": "All figures are the author's measurements, not a re-run of FLEURS for this note.",
    "s5_t": "Noise conditions — 10dB and 5dB",
    "s5_p": [
        "Several voices mixed together. At 10dB: TinyASR 6.13%, Whisper small 21.2%, turbo 3.56% — 'ahead among small models'. At 5dB: TinyASR 24.5%, small 56.5%, turbo 17.8%.",
        "The screen works one sentence: '소방 구조대원들이 결국 오후 11시 35분까지 불을 껐다'. TinyASR got it right, while twice-as-large Whisper tiny wrote 소방 as '초반' and 껐다 as '건다', the video says. The TinyASR card gets a '✓ correct' mark.",
    ],
    "s5_cap": "Character error rate at 10dB and 5dB. The on-screen bars show rounded cells per 100 (6·21·4 / 24·18).",
    "s5_note": "10dB and 5dB are the mix levels of speech against background. Screen captions are auto-captions and can mishear names.",
    "s6_t": "Speed and size",
    "s6_p": [
        "Recorded files are faster. 7m13s (433 s) of audio took 18.7 s on an Android phone in Chrome and 23.3 s on a Mac mini with the newest-chip features off and one core (author's measurements). With the model on disk it runs without internet, needs about 200MB of memory, and ships code for older ARM.",
        "It is small because models are split per language and compressed. The language chips on screen: Korean 14.5MB, 日本語 17.2MB, Tiếng Việt 14.8MB, Français 10MB, Español 10MB, 中文 15MB, Türkçe 16MB, English 15.6MB. Korean-only users need only that model. The title's '36MB' is the model figure the video opens with while the Korean chip reads 14.5MB — two different builds, apparently.",
    ],
    "s6_cap": "Left: time to process 433 s of audio (seconds). Right: the model-size ladder compared in the same segment (bars on a square-root scale).",
    "s6_note": "Timings are from an Android phone in Chrome and a Mac mini (newest-chip features off, one core). Older phones and a Raspberry Pi were not measured, the video says.",
    "s7_t": "Three limits and the licence change",
    "s7_p": [
        "① At a very noisy 5dB TinyASR gets 24 characters wrong per 100 (turbo 18). ② Unfamiliar names fail — Tibet came out as '티벡'. ③ When several people talk, there is no speaker separation.",
        "The licence changed on Dec 29. Before, shipping an app with the model meant publishing the app's source too; now the latest GitHub code is Apache 2.0, so you can put it in a paid app without releasing source if you keep the conditions. But crates.io 0.1.0 still showed GPL as of Dec 30 and shares the same version number — check before you ship, the video adds.",
    ],
    "s7_cap": "The three limits and the licence comparison. The licence wording summarises what the video says and is not legal advice.",
    "s7_note": "The description states that the revenue data is illustrative and that the phone and Mac screens recreate real recordings.",
    "s8_t": "Sources & caveats",
    "s8_items": [
        ("Source", "<a href=\"{u}\" target=\"_blank\" rel=\"noopener\">youtube.com/shorts/MpXxJuKWH40</a> · channel Solostack · posted 2026.12.30 · 2m50s."),
        ("Links", "demo (no install) dkaraush.github.io/tinyasr/web · GitHub github.com/dkaraush/tinyasr · model huggingface.co/TelegramMessenger/TinyASR · licence commit ded454fb88."),
        ("Quotation", "Summarised from Korean auto-captions (json3, 81 lines) and the slides. Sentences without quote marks are paraphrase."),
        ("Author's measurements", "CER, noise and speed numbers are what the author reports measuring on Dec 30; this note did not reproduce them."),
        ("Disclosure", "The description states that revenue data is illustrative and that phone and Mac screens are recreated from real recordings."),
        ("Sources of material", "Test sentences FLEURS (Google, CC BY 4.0, voices mixed) · narration of 현진건 「술 권하는 사회」 via LibriVox (public domain) · some 3D materials Poly Haven (CC0)."),
        ("Rights", "Every visual is an SVG redraw. No video file, capture, phone screenshot or person's image is reproduced. The page comes down on request."),
    ],
    "s8_note": "Figures come from the captions, frames and description. Where narration and screen disagree, the body says so.",
    "foot_left": "Source video",
    "foot_right": "Figures measured from the downloaded copy and frames. An unofficial personal note.",
    "credit": "Teardown: dogebi",
    "svg": {
        "s3": "Eight-act timeline: hook, accuracy, noise mix, live speed, why small and old devices, three limits, licence change, uses and demo.",
        "s4": "Character error rate bars: TinyASR 36MB 2.96%, Whisper large-v3-turbo 1.6GB 2.72%, small 5.22%, base 11.01%, tiny 18.03%.",
        "s5": "Character error rate at 10dB and 5dB for TinyASR, Whisper small and Whisper turbo.",
        "s6": "Time to process 433 s of audio: 18.7 s and 23.3 s; plus the model size ladder 36MB–1.6GB.",
        "s3head": "Eight acts",
        "s4head": "Character error rate — lower is better",
        "s4legend1": "TinyASR", "s4legend2": "Whisper",
        "s4col": "wrong cells per 100",
        "s5head": "Error by noise condition",
        "s5a": "10dB mix", "s5b": "5dB mix",
        "s6head": "Speed and size",
        "s6a": "Processing 7m13s (433 s) of audio", "s6rows": ["Android phone, Chrome", "Mac mini, 1 core"],
        "s6b": "Model size", "s6foot": "200MB memory · offline · old ARM code included",
        "s7head": "Limits and licence",
    },
}

T["zh"] = {
    "title": "36MB 语音识别模型，能和 1.6GB 一样准吗 —— TinyASR 2分50秒实测拆解",
    "desc": "Solostack 2 分 50 秒短视频拆解。Telegram 的 36MB TinyASR 在 FLEURS 韩语 120 句上字符错误率 2.96%，Whisper large-v3-turbo 1.6GB 为 2.72% —— 体积只有 1/40，准确度相当。含 10dB/5dB 噪声、7 分 13 秒音频 18.7 秒跑完、许可证变更。画面均为 SVG 重绘。",
    "kicker": "视频拆解笔记 · YouTube Solostack · 2026.12.31",
    "h1": "36MB 语音识别模型，<br>能和 1.6GB 一样准吗 ——<br><em>TinyASR 2 分 50 秒实测拆解</em>",
    "lede": "Solostack 用 120 句韩语实测了 Telegram 公开的 36MB 语音识别模型 TinyASR：每 100 个字符错约 3 个（2.96%），与 1.6GB 的 Whisper large-v3-turbo（2.72%）基本持平，体积却只有 1/40。竖屏画面反复用同一套版式：夜间 3D 桌面，上方两行大标题，下方卡片、手机与柱状图。",
    "meta": [
        ("出处", "YouTube · Solostack<br>「36MB 받아쓰기 AI, 1.6GB만큼 정확할까」"),
        ("发布", "2026.12.30 · 2 分 50 秒（169.9 秒）<br>1080×1920 竖屏 · 30fps"),
        ("互动", "查看 7,027 · 喜欢 189（2.7%）· 评论 3 · 订阅 17,900（采集时）"),
        ("声音", "男声解说 + 音乐（≈126 BPM）· 平均 −19.2 dBFS"),
    ],
    "toc": ["一览", "视频解剖", "八幕时间线", "准确度 —— 36MB 对 1.6GB", "噪声条件",
            "速度与体积", "三个局限与许可证", "来源与注意"],
    "s1_t": "一览",
    "s1_p": [
        "12 月 30 日，Solostack 用 FLEURS 韩语 120 句实测了 Telegram 公开的 36MB 语音识别模型 TinyASR。结果是每 100 个字符错约 3 个（字符错误率 2.96%）。1.6GB 的 Whisper large-v3-turbo 是 2.72%，几乎相同，体积却是它的 40 倍。",
        "小模型之间差距很大：Whisper tiny 78MB 18.03%、base 148MB 11.01%、small 488MB 5.22%。混入多人说话时，10dB 为 6.13% / 21.2% / 3.56%，5dB 为 24.5% / 56.5% / 17.8%。7 分 13 秒音频在安卓手机 Chrome 上用了 18.7 秒，Mac mini 单核 23.3 秒；12 月 29 日许可证改为 Apache 2.0（crates.io 0.1.0 仍标 GPL）。",
    ],
    "kpis": [
        ("36 MB", "TinyASR · 是 Whisper turbo 1.6GB 的 1/40"),
        ("2.96%", "FLEURS 韩语 120 句字符错误率（作者自测）"),
        ("18.7 秒", "7 分 13 秒音频在安卓手机上处理"),
        ("3 个局限", "5dB 噪声 · 陌生名字 · 无说话人区分"),
    ],
    "s1_note": "准确度与速度数字是作者在简介中说明自行测得的值；互动数字为采集时点。",
    "s2_t": "视频解剖",
    "s2_p": [
        "版式只有一个：暗色 3D 桌面（台灯、显示器、沙发）上方两行大标题，下方放卡片、手机与柱状图。标题为白色加琥珀色（#ffc86a），背景深蓝（#0e101d），卡片 #151821，柱为琥珀（#ffbe65）与蓝（#92a7e0）。左上角全程固定「Solostack」水印。",
        "字幕在画面高度约 77~79% 处居中，白字无底框；上方约 73% 有一行大字幕，下方 81~83% 常驻小字来源行，写着测试条件与数值。解说由一人读完 2 分 50 秒，每分钟约 408 字。",
    ],
    "s2_rows": [
        ("时长", "{LEN}（2:50）· 1080×1920 竖屏 · 30fps", "ffprobe"),
        ("编码 / 码率", "VP9 + Opus · 1.44 Mbps · 30.6 MB（下载版）", "ffprobe"),
        ("镜头", "{SHOTS}", "自动分解"),
        ("制作方式（参考）", "{VERDICT}", "自动分类 · 仅提示"),
        ("说话", "单人解说 · 1,155 字 · 每分钟 408 字", "字幕 json3"),
        ("声音", "平均 −19.2 dBFS · 峰值 −1.5 dBFS · 音乐 ≈126 BPM", "ffmpeg / 自动分析"),
        ("主要颜色", "#0e101d 深蓝背景 · #ffbe62 琥珀柱 · #92a7e0 蓝柱 · #151821 卡片", "帧像素"),
        ("画面版式", "标题（10~17%）· 3D 桌面上的卡片/手机 · Solostack 水印（左上 2~4%）", "帧判读"),
        ("字幕", "底部居中 y≈77~79% · 白字无框", "帧判读"),
        ("来源行", "y≈81~83%，小字常驻测试条件与数值", "帧判读"),
    ],
    "s2_note": "制作方式比例来自自动分类，仅供参考。时长、码率、镜头数、音量与字幕位置为实测。",
    "s3_t": "八幕时间线",
    "s3_p": [
        "简介里没有章节。按字幕话题转折切开，正好八块：钩子、准确度对比、混入噪声、实时与速度、为何这么小与旧设备、三个局限、许可证变更、用途与演示。",
        "最长一幕是「为何这么小与旧设备」（37 秒）。0:00 抛出的 36MB 在 0:07 用 100 格网格（3 格变红）证明，随后 0:31 噪声、1:03 实时、1:19 结构一路推进。最后 20 秒以许可证例外条件和「免安装演示」链接收尾。",
    ],
    "s3_cap": "八幕的时长、语节数与一句话摘要。边界取自字幕的话题转折。",
    "act_names": ["钩子", "准确度对比", "混入噪声", "实时·速度", "为何小·旧设备",
                  "三个局限", "许可证变更", "用途·演示"],
    "act_desc": [
        "Telegram 36MB TinyASR · 100 字符错 3 个 · 1.6GB turbo 也错 3 个",
        "100 格网格：TinyASR 3 格 vs Whisper tiny 18 格 · small 5 格 · turbo 3 格",
        "混合多人语音 · 10dB：6 / 21 / 4 格 · 「소방→초반」例子 · 只有 turbo 更准",
        "说话中实时出字并自我纠正 · 7 分钟音频 19 秒 · 无需联网",
        "按语言分模型 10~17MB + 压缩 · 内存 200MB · 含旧 ARM 代码 · Mac mini 单核 23 秒",
        "5dB 24.5%（turbo 18）· 陌生名字 西藏→티벡 · 无说话人区分",
        "12 月 29 日改为 Apache 2.0 · 可放入付费应用不必开源 · crates.io 0.1.0 仍 GPL",
        "离线讲座与咨询录音 · 逐字时间戳可做字幕 · 免安装网页演示",
    ],
    "s3_note": "幕边界（秒）：0 / 7 / 31 / 63 / 79 / 116 / 133 / 149 / 170。语节数按字幕区间汇总。",
    "s4_t": "准确度 —— 36MB 对 1.6GB",
    "s4_p": [
        "作者在简介里公开的表：FLEURS 韩语 120 句，12 月 30 日实测 —— TinyASR 36MB 2.96%，Whisper large-v3-turbo 1.6GB 2.72%。视频说安静条件下这个差别在误差范围内。接着是 Whisper small 488MB 5.22%、base 148MB 11.01%、tiny 78MB 18.03%。",
        "视频用 100 格网格来演示：TinyASR 卡片 3 格变红，Whisper tiny 18 格变红 —— 「每 100 字符错 3 个对 18 个」。下方场景可以切换模型重看格子填色。",
    ],
    "s4_cap": "按简介表格与画面数字重绘的横向柱。柱长为字符错误率（0~20%），右侧为每 100 字符的错误格数。",
    "s4_note": "数字都是作者自测值，本笔记没有重新跑 FLEURS。",
    "s5_t": "噪声条件 —— 10dB 与 5dB",
    "s5_p": [
        "把多人语音混在一起的测试。10dB 时 TinyASR 6.13%、Whisper small 21.2%、turbo 3.56%，「小模型里领先」。5dB 更嘈杂时为 24.5%、56.5%、17.8%。",
        "画面举了一句：『소방 구조대원들이 결국 오후 11시 35분까지 불을 껐다』。TinyASR 听对了，而两倍大的 Whisper tiny 把 소방 写成「초반」、껐다 写成「건다」（视频说法）。画面上 TinyASR 卡片带「✓ 正确」标记。",
    ],
    "s5_cap": "10dB 与 5dB 两个条件的字符错误率。画面柱状图显示取整后的每 100 字符格数（6·21·4 / 24·18）。",
    "s5_note": "10dB、5dB 是语音与背景声的混合比例。画面字幕为自动字幕，专有名词可能出错。",
    "s6_t": "速度与体积",
    "s6_p": [
        "已录好的文件更快。7 分 13 秒（433 秒）音频，安卓手机 Chrome 用 18.7 秒，Mac mini 关闭最新芯片特性、只用单核用 23.3 秒（作者自测）。把模型放在本地就能离线运行，内存约 200MB，还包含旧 ARM 代码。",
        "体积小的原因是按语言拆分模型并压缩。画面语言芯片：韩语 14.5MB、日本語 17.2MB、Tiếng Việt 14.8MB、Français 10MB、Español 10MB、中文 15MB、Türkçe 16MB、English 15.6MB。只用韩语就只下载韩语模型。标题的「36MB」是视频开头介绍的数字，而画面韩语芯片是 14.5MB —— 看起来指的是不同构建。",
    ],
    "s6_cap": "左：处理 433 秒音频的耗时（秒）。右：同一段比较的模型体积阶梯（柱长用平方根刻度）。",
    "s6_note": "速度是在安卓手机 Chrome 与 Mac mini（关闭最新芯片特性、单核）上的值。视频说明未测旧手机和树莓派。",
    "s7_t": "三个局限与许可证变更",
    "s7_p": [
        "① 5dB 非常嘈杂时 TinyASR 每 100 字符错 24 个（turbo 也错 18 个）。② 陌生名字容易错 —— 把西藏（티베트）写成「티벡」。③ 多人说话时没有说话人区分功能。",
        "12 月 29 日许可证变更：以前把模型放进应用发布就要公开应用源码；现在 GitHub 最新代码是 Apache 2.0，遵守条件即可放进付费应用而不开源。但视频提醒，crates.io 的 0.1.0 截至 12 月 30 日仍标 GPL，且版本号与 GitHub 最新代码相同，使用前请确认。",
    ],
    "s7_cap": "三个局限与许可证对比。许可证表述是对视频内容的摘要，不是法律意见。",
    "s7_note": "作者在简介中说明：营收数据为示例，手机与 Mac 画面是按真实记录重演的。",
    "s8_t": "来源与注意",
    "s8_items": [
        ("原视频", "<a href=\"{u}\" target=\"_blank\" rel=\"noopener\">youtube.com/shorts/MpXxJuKWH40</a> · 频道 Solostack · 2026.12.30 发布 · 2 分 50 秒。"),
        ("链接", "免安装演示 dkaraush.github.io/tinyasr/web · GitHub github.com/dkaraush/tinyasr · 模型 huggingface.co/TelegramMessenger/TinyASR · 许可证提交 ded454fb88。"),
        ("引用", "内容依据韩语自动字幕（json3，81 行）与画面判读压缩写成；无引号的句子是转述。"),
        ("作者自测", "字符错误率、噪声条件与速度都是作者在 12 月 30 日说明自行测量的值，本笔记没有复现。"),
        ("视频声明", "简介写明「营收数据为示例，手机与 Mac 画面按真实记录重演」。"),
        ("素材来源", "测试句 FLEURS（Google，CC BY 4.0，语音经混编）· 朗读 현진건《술 권하는 사회》LibriVox（公有领域）· 部分 3D 材质 Poly Haven（CC0）。"),
        ("权利", "所有画面均为 SVG 重绘。未收录视频文件、截图、手机画面与人物图像。权利人提出即撤下。"),
    ],
    "s8_note": "数字取自字幕、画面与简介；解说与画面不一致处已在正文注明。",
    "foot_left": "原视频",
    "foot_right": "数值测自下载文件与帧。非官方个人笔记。",
    "credit": "拆解整理：dogebi",
    "svg": {
        "s3": "八幕时间线：钩子、准确度对比、混入噪声、实时与速度、为何小与旧设备、三个局限、许可证变更、用途与演示。",
        "s4": "字符错误率横柱：TinyASR 36MB 2.96%、Whisper large-v3-turbo 1.6GB 2.72%、small 5.22%、base 11.01%、tiny 18.03%。",
        "s5": "10dB 与 5dB 噪声条件下 TinyASR、Whisper small、Whisper turbo 的字符错误率。",
        "s6": "处理 433 秒音频的 18.7 秒与 23.3 秒，以及 36MB~1.6GB 的模型体积阶梯。",
        "s3head": "八幕时间线",
        "s4head": "字符错误率 —— 越低越准",
        "s4legend1": "TinyASR", "s4legend2": "Whisper",
        "s4col": "每 100 字符错误格数",
        "s5head": "各噪声条件错误",
        "s5a": "10dB 混合", "s5b": "5dB 混合",
        "s6head": "速度与体积",
        "s6a": "处理 7 分 13 秒（433 秒）音频", "s6rows": ["安卓手机 Chrome", "Mac mini 单核"],
        "s6b": "模型体积", "s6foot": "内存 200MB · 离线运行 · 含旧 ARM 代码",
        "s7head": "局限与许可证",
    },
}

T["ja"] = {
    "title": "36MB の文字起こし AI、1.6GB と同じ精度か —— TinyASR 2分50秒の実測解剖",
    "desc": "Solostack の 2 分 50 秒ショートを解剖。Telegram の 36MB TinyASR は FLEURS 韓国語 120 文で文字誤り率 2.96%、Whisper large-v3-turbo 1.6GB は 2.72% —— 1/40 のサイズでほぼ同じ精度。10dB/5dB の雑音条件、7分13秒の音声を 18.7 秒、ライセンス変更まで。画面はすべて SVG 再構成。",
    "kicker": "動画解剖ノート · YouTube Solostack · 2026.12.31",
    "h1": "36MB の文字起こし AI、<br>1.6GB と同等の精度か ——<br><em>TinyASR 2分50秒の実測解剖</em>",
    "lede": "Solostack が Telegram の 36MB 文字起こしモデル TinyASR を韓国語 120 文で実測した。100 文字に約 3 文字の誤り（2.96%）——1.6GB の Whisper large-v3-turbo（2.72%）と実質同じで、サイズは 1/40。縦画面は夜の 3D デスクにカード・スマホ・棒グラフを乗せる同じ型を繰り返す。",
    "meta": [
        ("出典", "YouTube · Solostack<br>「36MB 받아쓰기 AI, 1.6GB만큼 정확할까」"),
        ("公開", "2026.12.30 · 2 分 50 秒（169.9 秒）<br>1080×1920 縦 · 30fps"),
        ("反応", "表示 7,027 · いいね 189（2.7%）· コメント 3 · 登録者 17,900（取得時点）"),
        ("音声", "男性ナレーション + 音楽（≈126 BPM）· 平均 −19.2 dBFS"),
    ],
    "toc": ["一目で", "動画の解剖", "8幕のタイムライン", "精度 —— 36MB 対 1.6GB", "雑音条件",
            "速度とサイズ", "3つの弱点とライセンス", "出典と注意"],
    "s1_t": "一目で",
    "s1_p": [
        "12 月 30 日、Solostack は Telegram の 36MB 文字起こしモデル TinyASR を FLEURS 韓国語 120 文で実測した。100 文字に約 3 文字の誤り（文字誤り率 2.96%）。1.6GB の Whisper large-v3-turbo は 2.72% でほぼ同じ、サイズは 40 分の 1 だ。",
        "小さいモデル同士では差が大きい。Whisper tiny 78MB 18.03%、base 148MB 11.01%、small 488MB 5.22%。声を混ぜた条件では 10dB で 6.13% / 21.2% / 3.56%、5dB で 24.5% / 56.5% / 17.8% に広がる。7分13秒の音声を Android スマホで 18.7 秒、Mac mini の 1 コアで 23.3 秒。12 月 29 日にライセンスが Apache 2.0 に変わった（crates.io 0.1.0 は GPL 表示のまま）。",
    ],
    "kpis": [
        ("36 MB", "TinyASR · Whisper turbo 1.6GB の 1/40"),
        ("2.96%", "FLEURS 韓国語 120 文の文字誤り率（作者実測）"),
        ("18.7 秒", "7分13秒の音声を Android スマホで"),
        ("3つ", "弱点 —— 5dB 雑音 · 知らない名前 · 話者分離なし"),
    ],
    "s1_note": "精度と速度の数値は作者が概要欄で自作測定と記した値。反応の数字は取得時点。",
    "s2_t": "動画の解剖",
    "s2_p": [
        "画面の型は 1 つ。暗い部屋の 3D デスク（照明・モニター・ソファ）の上に大きな 2 行見出しが乗り、その下にカード・スマホ・棒グラフが置かれる。見出しは白 + アンバー（#ffc86a）、背景は紺（#0e101d）、カード #151821、棒はアンバー（#ffbe65）と青（#92a7e0）。左上に「Solostack」のウォーターマークが常時固定される。",
        "字幕は高さ約 77〜79% の下中央、白文字で枠なし。その上（約 73%）に大きな 1 行キャプション、下（81〜83%）に測定条件と数値を小さく書いた出典行が常時付く。発話は 2 分 50 秒ずっと 1 人のナレーション、毎分 408 字。",
    ],
    "s2_rows": [
        ("長さ", "{LEN}（2:50）· 1080×1920 縦 · 30fps", "ffprobe"),
        ("コーデック / ビットレート", "VP9 + Opus · 1.44 Mbps · 30.6 MB（ダウンロード版）", "ffprobe"),
        ("カット", "{SHOTS}", "自動分解"),
        ("制作方式（参考）", "{VERDICT}", "自動分類 · ヒント"),
        ("発話", "1 人ナレーション · 1,155 字 · 毎分 408 字", "字幕 json3"),
        ("音声", "平均 −19.2 dBFS · ピーク −1.5 dBFS · 音楽 ≈126 BPM", "ffmpeg / 自動分析"),
        ("主な色", "#0e101d 紺背景 · #ffbe62 アンバー棒 · #92a7e0 青棒 · #151821 カード", "フレーム画素"),
        ("画面型", "見出し（10〜17%）· 3D デスク上のカード/スマホ · Solostack 透かし（左上 2〜4%）", "フレーム判読"),
        ("字幕", "下中央 y≈77〜79% · 白文字・枠なし", "フレーム判読"),
        ("出典行", "y≈81〜83% に測定条件・数値を小さく常時表示", "フレーム判読"),
    ],
    "s2_note": "制作方式の比率は自動分類の推定で参考程度。長さ・ビットレート・カット数・音量・字幕位置は実測値。",
    "s3_t": "8幕のタイムライン",
    "s3_p": [
        "概要欄にチャプターはない。字幕の話題が切り替わる点で切ると 8 つの塊になる——フック、精度比較、声を混ぜる、リアルタイムと速度、小さい理由と旧機種、3 つの弱点、ライセンス変更、用途とデモ。",
        "最長の幕は「小さい理由と旧機種」（37 秒）。0:00 の 36MB が 0:07 に 100 マス格子（赤 3 マス）で示され、0:31 雑音、1:03 リアルタイム、1:19 構造へと続く。最後の 20 秒はライセンス例外と「インストール不要デモ」の案内で締める。",
    ],
    "s3_cap": "8 幕の長さと語節数、一行要約。境界は字幕の話題の切り替わりから。",
    "act_names": ["フック", "精度比較", "声を混ぜる", "リアルタイム・速度", "小さい理由・旧機種",
                  "3つの弱点", "ライセンス変更", "用途・デモ"],
    "act_desc": [
        "Telegram 36MB TinyASR · 100文字に約3文字の誤り · 1.6GB turbo も 3文字",
        "100マス格子：TinyASR 3マス vs Whisper tiny 18マス · small 5 · turbo 3",
        "複数の声を混合 · 10dB：6/21/4文字 · 「소방→초반」例 · turbo のみより正確",
        "話している途中で文字が出て自己修正 · 7分音声を19秒 · ネット不要",
        "言語別モデル 10〜17MB + 圧縮 · メモリ 200MB · 旧 ARM コード · Mac mini 1コア 23秒",
        "5dB 24.5%（turbo 18）· 知らない名前 チベット→티벡 · 話者分離なし",
        "12月29日 Apache 2.0 へ · 有料アプリに同梱しソース非公開可 · crates.io 0.1.0 は GPL",
        "オフライン講座・相談録音 · 文字ごとの時刻で字幕作成 · インストール不要のウェブデモ",
    ],
    "s3_note": "幕の境界（秒）：0 / 7 / 31 / 63 / 79 / 116 / 133 / 149 / 170。語節数は字幕区間ごとに合算。",
    "s4_t": "精度 —— 36MB 対 1.6GB",
    "s4_p": [
        "作者が概要欄に載せた表。FLEURS 韓国語 120 文、12 月 30 日実測：TinyASR 36MB 2.96%、Whisper large-v3-turbo 1.6GB 2.72%。静かな条件でのこの差は誤差の範囲だと動画は言う。続いて Whisper small 488MB 5.22%、base 148MB 11.01%、tiny 78MB 18.03%。",
        "動画はこれを 100 マス格子で見せる。TinyASR カードは 3 マス、Whisper tiny は 18 マスが赤——「100 文字に 3 文字対 18 文字」。下のシーンでモデルを切り替えて塗られる様子を見られる。",
    ],
    "s4_cap": "概要欄の表と画面の数字から描いた横棒。棒の長さは文字誤り率（0〜20%）、右側は 100 文字あたりの誤りマス数。",
    "s4_note": "数値はすべて作者の実測値で、本ノートが FLEURS で再実行したものではない。",
    "s5_t": "雑音条件 —— 10dB と 5dB",
    "s5_p": [
        "複数の声を混ぜた条件。10dB では TinyASR 6.13%、Whisper small 21.2%、turbo 3.56% で「小さいモデルの中では先行」。5dB に上がると TinyASR 24.5%、small 56.5%、turbo 17.8% に広がる。",
        "画面は 1 文を例に出す——「소방 구조대원들이 결국 오후 11시 35분까지 불을 껐다」。TinyASR は正しく書き、2 倍サイズの Whisper tiny は 소방 を「초반」、껐다 を「건다」と書いたと動画は言う。TinyASR カードには「✓ 正解」マークが付く。",
    ],
    "s5_cap": "10dB と 5dB の 2 条件の文字誤り率。画面の棒グラフは丸めた 100 文字あたりのマス数（6·21·4 / 24·18）。",
    "s5_note": "10dB・5dB は音声と背景音を混ぜた比率。画面の字幕は自動字幕なので固有名詞は誤る可能性がある。",
    "s6_t": "速度とサイズ",
    "s6_p": [
        "録音済みのファイルはもっと速い。7 分 13 秒（433 秒）の音声を Android スマホ Chrome で 18.7 秒、Mac mini で最新チップ機能を切り 1 コアにして 23.3 秒（作者実測）。モデルを置けばネットなしで動き、メモリは 200MB 程度、旧 ARM 向けコードも含む。",
        "小さい理由は言語ごとのモデル分割と圧縮。画面の言語チップは韓国語 14.5MB、日本語 17.2MB、Tiếng Việt 14.8MB、Français 10MB、Español 10MB、中文 15MB、Türkçe 16MB、English 15.6MB。韓国語だけ使うならそのモデルだけ落とせばよい。見出しの「36MB」は動画が紹介した数字で、画面の韓国語チップは 14.5MB —— 別のビルドを指しているようだ。",
    ],
    "s6_cap": "左：433 秒の音声を処理した時間（秒）。右：同じ区間で比べたモデルサイズのはしご（棒は平方根目盛り）。",
    "s6_note": "速度は Android スマホ Chrome と Mac mini（最新チップ機能オフ・1 コア）での値。旧機種と Raspberry Pi は測っていないと動画は明記している。",
    "s7_t": "3つの弱点とライセンス変更",
    "s7_p": [
        "① 非常にうるさい 5dB では TinyASR も 100 文字に 24 文字誤る（turbo も 18 文字）。② 知らない名前に弱く、チベットを「티벡」と書いた。③ 複数の人が話すとき、誰の発話かを分ける機能はない。",
        "12 月 29 日にライセンスが変わった。以前はアプリに同梱して配布するならアプリのソースも公開が必要だったが、今は GitHub の最新コードが Apache 2.0 で、条件を守ればソース非公開の有料アプリに組み込める。ただし crates.io の 0.1.0 は 12 月 30 日時点で GPL 表示で、GitHub の最新コードとバージョン番号が同じなので確認してから使うよう動画は添える。",
    ],
    "s7_cap": "3 つの弱点とライセンスの比較。ライセンスの記述は動画の説明を要約したもので法的判断ではない。",
    "s7_note": "作者は概要欄で「売上データは例示で、スマホと Mac の画面は実際の記録をもとに再現した」と明記している。",
    "s8_t": "出典と注意",
    "s8_items": [
        ("元の動画", "<a href=\"{u}\" target=\"_blank\" rel=\"noopener\">youtube.com/shorts/MpXxJuKWH40</a> · チャンネル Solostack · 2026.12.30 公開 · 2 分 50 秒。"),
        ("リンク", "デモ（インストール不要）dkaraush.github.io/tinyasr/web · GitHub github.com/dkaraush/tinyasr · モデル huggingface.co/TelegramMessenger/TinyASR · ライセンス変更コミット ded454fb88。"),
        ("引用", "内容は韓国語自動字幕（json3、81 行）と画面の読み取りから要約した。引用符のない文は要約・言い換え。"),
        ("作者の実測", "文字誤り率・雑音条件・速度は作者が 12 月 30 日に自作測定と記した値で、本ノートは再現していない。"),
        ("動画の告知", "概要欄に「売上データは例示、スマホと Mac の画面は実際の記録をもとに再現」とある。"),
        ("素材", "試験文 FLEURS（Google、CC BY 4.0、音声を混合編集）· 朗読 현진건「술 권하는 사회」LibriVox（パブリックドメイン）· 3D 素材の一部 Poly Haven（CC0）。"),
        ("権利", "画面はすべて SVG の描き直し。動画ファイル、キャプチャ、スマホ画面、人物の画像は載せていない。権利者の申し出があれば下げる。"),
    ],
    "s8_note": "数値は字幕・画面・概要欄から。ナレーションと画面が違う箇所は本文に記した。",
    "foot_left": "元の動画",
    "foot_right": "数値はダウンロード版とフレームの実測。非公式の個人ノート。",
    "credit": "解剖・整理：dogebi",
    "svg": {
        "s3": "8幕のタイムライン：フック、精度比較、声を混ぜる、リアルタイムと速度、小さい理由と旧機種、3つの弱点、ライセンス変更、用途とデモ。",
        "s4": "文字誤り率の横棒：TinyASR 36MB 2.96%、Whisper large-v3-turbo 1.6GB 2.72%、small 5.22%、base 11.01%、tiny 18.03%。",
        "s5": "10dB と 5dB の雑音条件における TinyASR、Whisper small、Whisper turbo の文字誤り率。",
        "s6": "433 秒の音声処理時間 18.7 秒と 23.3 秒、および 36MB〜1.6GB のモデルサイズのはしご。",
        "s3head": "8幕のタイムライン",
        "s4head": "文字誤り率 —— 低いほど正確",
        "s4legend1": "TinyASR", "s4legend2": "Whisper",
        "s4col": "100文字あたりの誤りマス",
        "s5head": "雑音条件ごとの誤り",
        "s5a": "10dB 混合", "s5b": "5dB 混合",
        "s6head": "速度とサイズ",
        "s6a": "7分13秒（433秒）の音声処理時間", "s6rows": ["Android スマホ Chrome", "Mac mini 1コア"],
        "s6b": "モデルサイズ", "s6foot": "メモリ 200MB · オフライン動作 · 旧 ARM コードを含む",
        "s7head": "弱点とライセンス",
    },
}

SCENES = {
    "ko": {
        "cells": {
            "kicker": "장면 재생",
            "title": "100글자 중 몇 글자 틀릴까",
            "sub": "영상이 100칸 격자로 보여준 오류 수. 모델을 바꿔 칸이 칠해지는 걸 본다 (FLEURS 한국어 120문장, 제작자 측정).",
            "counter": "100글자 중 {n}글자",
            "play": "▶ 재생", "pause": "⏸ 정지", "reset": "⟲ 처음으로",
            "models": [
                {"name": "TinyASR 36MB", "err": 3, "pct": "2.96%"}, 
                {"name": "Whisper large-v3-turbo 1.6GB", "err": 3, "pct": "2.72%"},
                {"name": "Whisper small 488MB", "err": 5, "pct": "5.22%"},
                {"name": "Whisper base 148MB", "err": 11, "pct": "11.01%"},
                {"name": "Whisper tiny 78MB", "err": 18, "pct": "18.03%"},
            ],
        }
    },
    "en": {
        "cells": {
            "kicker": "Scene",
            "title": "How many characters wrong per 100?",
            "sub": "The 100-cell grid from the video. Switch models and watch the wrong cells fill (FLEURS Korean 120 sentences, author-measured).",
            "counter": "{n} wrong per 100",
            "play": "▶ Play", "pause": "⏸ Pause", "reset": "⟲ Reset",
            "models": [
                {"name": "TinyASR 36MB", "err": 3, "pct": "2.96%"},
                {"name": "Whisper large-v3-turbo 1.6GB", "err": 3, "pct": "2.72%"},
                {"name": "Whisper small 488MB", "err": 5, "pct": "5.22%"},
                {"name": "Whisper base 148MB", "err": 11, "pct": "11.01%"},
                {"name": "Whisper tiny 78MB", "err": 18, "pct": "18.03%"},
            ],
        }
    },
    "zh": {
        "cells": {
            "kicker": "场景播放",
            "title": "100 个字符里错几个？",
            "sub": "视频里的 100 格网格。切换模型，看错误格子被填红（FLEURS 韩语 120 句，作者自测）。",
            "counter": "每 100 字符错 {n} 个",
            "play": "▶ 播放", "pause": "⏸ 暂停", "reset": "⟲ 重置",
            "models": [
                {"name": "TinyASR 36MB", "err": 3, "pct": "2.96%"},
                {"name": "Whisper large-v3-turbo 1.6GB", "err": 3, "pct": "2.72%"},
                {"name": "Whisper small 488MB", "err": 5, "pct": "5.22%"},
                {"name": "Whisper base 148MB", "err": 11, "pct": "11.01%"},
                {"name": "Whisper tiny 78MB", "err": 18, "pct": "18.03%"},
            ],
        }
    },
    "ja": {
        "cells": {
            "kicker": "シーン再生",
            "title": "100文字に何文字の誤りか",
            "sub": "動画の100マス格子。モデルを切り替えて、誤りマスが赤く塗られるのを見る（FLEURS韓国語120文・作者実測）。",
            "counter": "100文字あたり {n} 文字",
            "play": "▶ 再生", "pause": "⏸ 停止", "reset": "⟲ 最初へ",
            "models": [
                {"name": "TinyASR 36MB", "err": 3, "pct": "2.96%"},
                {"name": "Whisper large-v3-turbo 1.6GB", "err": 3, "pct": "2.72%"},
                {"name": "Whisper small 488MB", "err": 5, "pct": "5.22%"},
                {"name": "Whisper base 148MB", "err": 11, "pct": "11.01%"},
                {"name": "Whisper tiny 78MB", "err": 18, "pct": "18.03%"},
            ],
        }
    },
}

FILL = {
    "ko": {"wu": "어절",
           "s4foot": "출처: 설명란 표(12월 30일 · FLEURS 한국어 120문장 · 제작자 측정)",
           "s5foot": "10dB: 6.13% · 21.2% · 3.56% — 5dB: 24.5% · 56.5% · 17.8% (제작자 측정)"},
    "en": {"wu": "wb",
           "s4foot": "Source: description table (30 Dec · FLEURS Korean 120 sentences · author-measured)",
           "s5foot": "10dB: 6.13% · 21.2% · 3.56% — 5dB: 24.5% · 56.5% · 17.8% (author-measured)"},
    "zh": {"wu": "语节",
           "s4foot": "出处：简介表格（12 月 30 日 · FLEURS 韩语 120 句 · 作者自测）",
           "s5foot": "10dB：6.13% · 21.2% · 3.56% — 5dB：24.5% · 56.5% · 17.8%（作者自测）"},
    "ja": {"wu": "語節",
           "s4foot": "出典：概要欄の表（12月30日 · FLEURS 韓国語 120 文 · 作者実測）",
           "s5foot": "10dB：6.13% · 21.2% · 3.56% — 5dB：24.5% · 56.5% · 17.8%（作者実測）"},
}
for _l in LANGS:
    T[_l]["svg"].update(FILL[_l])

FONT = 'font-family="system-ui,-apple-system,Segoe UI,Noto Sans CJK SC,Noto Sans CJK JP,Noto Sans CJK KR,sans-serif"'
MONO = 'font-family="ui-monospace,Consolas,monospace"'


def esc(x):
    return html.escape(str(x))


def scene_json(lang, key):
    raw = json.dumps(SCENES[lang][key], ensure_ascii=False)
    return raw.replace("</", "<\\/")


def cw(ch):
    o = ord(ch)
    if (0x2E80 <= o <= 0x9FFF) or (0xAC00 <= o <= 0xD7AF) or (0xF900 <= o <= 0xFAFF) \
            or (0xFF00 <= o <= 0xFF60) or (0x3000 <= o <= 0x303F):
        return 1.0
    return 0.56


def wrap_px(text, max_px, size):
    tokens, cur_tok = [], ""
    for ch in text:
        if cw(ch) >= 1.0 or ch == " ":
            if cur_tok:
                tokens.append(cur_tok)
                cur_tok = ""
            tokens.append(ch)
        else:
            cur_tok += ch
    if cur_tok:
        tokens.append(cur_tok)
    lines, cur, curw = [], "", 0.0
    for tk in tokens:
        w = sum(cw(c) for c in tk) * size
        if curw + w > max_px and cur.strip():
            lines.append(cur.rstrip())
            cur, curw = "", 0.0
            if tk == " ":
                continue
        cur += tk
        curw += w
    if cur.strip():
        lines.append(cur.rstrip())
    return lines or [""]


def fit_lines(text, max_px, size, max_lines):
    lines = wrap_px(text, max_px, size)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        last = lines[-1]
        while last and sum(cw(c) for c in last) * size > max_px - size:
            last = last[:-1]
        lines[-1] = last.rstrip() + "…"
    return lines


def mmss(s):
    return f"{int(s // 60)}:{int(s % 60):02d}"


def acts_svg(lang):
    t = T[lang]
    S = t["svg"]
    n = len(ACTS)
    row_h = 60
    top = 44
    h = top + n * row_h + 12
    s = [f'<svg viewBox="0 0 800 {h}" role="img" aria-label="{esc(S["s3"])}" xmlns="http://www.w3.org/2000/svg" {FONT}>']
    s.append(f'<text x="18" y="26" font-size="14.5" font-weight="700" fill="var(--ink)">{esc(S["s3head"])}</text>')
    for i, (a, b, w) in enumerate(ACTS):
        y = top + i * row_h
        dur = b - a
        s.append(f'<rect x="16" y="{y}" width="768" height="{row_h - 8}" rx="7" fill="{"var(--paper-2)" if i % 2 == 0 else "var(--card)"}" stroke="var(--rule)" stroke-width="1"/>')
        s.append(f'<text x="30" y="{y + 20}" font-size="11" {MONO} fill="var(--accent)">{mmss(a)}</text>')
        s.append(f'<text x="30" y="{y + 36}" font-size="10" {MONO} fill="var(--ink-3)">{dur}s · {w}{esc(S["wu"])}</text>')
        s.append(f'<text x="140" y="{y + 21}" font-size="12.6" font-weight="700" fill="var(--ink)">{esc(t["act_names"][i])}</text>')
        for j, ln in enumerate(fit_lines(t["act_desc"][i], 600, 10.4, 2)):
            s.append(f'<text x="140" y="{y + 37 + j * 13}" font-size="10.4" fill="var(--ink-2)">{esc(ln)}</text>')
    s.append("</svg>")
    return "".join(s)


def accuracy_svg(lang):
    t = T[lang]
    S = t["svg"]
    rows = [
        ("TinyASR 36MB", 2.96, "2.96%", "3", "var(--accent)"),
        ("Whisper large-v3-turbo 1.6GB", 2.72, "2.72%", "3", "var(--accent-2)"),
        ("Whisper small 488MB", 5.22, "5.22%", "5", "var(--ink-3)"),
        ("Whisper base 148MB", 11.01, "11.01%", "11", "var(--ink-3)"),
        ("Whisper tiny 78MB", 18.03, "18.03%", "18", "var(--ink-3)"),
    ]
    s = [f'<svg viewBox="0 0 800 350" role="img" aria-label="{esc(S["s4"])}" xmlns="http://www.w3.org/2000/svg" {FONT}>']
    s.append(f'<text x="18" y="26" font-size="14.5" font-weight="700" fill="var(--ink)">{esc(S["s4head"])}</text>')
    s.append(f'<text x="782" y="26" font-size="10.5" text-anchor="end" fill="var(--ink-3)">{esc(S["s4col"])}</text>')
    x0, wmax = 16, 600.0
    for i, (name, val, pct, cells, col) in enumerate(rows):
        y = 54 + i * 56
        s.append(f'<text x="{x0}" y="{y + 4}" font-size="11.6" font-weight="700" fill="var(--ink)">{esc(name)}</text>')
        s.append(f'<text x="782" y="{y + 4}" font-size="10.5" text-anchor="end" {MONO} fill="var(--ink-3)">{cells} / 100</text>')
        s.append(f'<rect x="{x0}" y="{y + 12}" width="{wmax}" height="16" rx="3" fill="var(--card)" stroke="var(--rule)" stroke-width="0.8"/>')
        w = max(4.0, val / 20.0 * wmax)
        s.append(f'<rect class="mbar" x="{x0}" y="{y + 12}" width="{w:.1f}" height="16" rx="3" fill="{col}"/>')
        s.append(f'<text x="{x0 + w + 8:.1f}" y="{y + 25}" font-size="11.5" font-weight="700" {MONO} fill="var(--ink)">{pct}</text>')
    s.append(f'<text x="18" y="336" font-size="10.2" fill="var(--ink-3)">{esc(S["s4foot"])}</text>')
    s.append("</svg>")
    return "".join(s)


def noise_svg(lang):
    t = T[lang]
    S = t["svg"]
    panels = [
        (S["s5a"], [("TinyASR", 6.13, "6.13%", "var(--accent)"), ("Whisper small", 21.2, "21.2%", "var(--ink-3)"), ("Whisper turbo", 3.56, "3.56%", "var(--accent-2)")]),
        (S["s5b"], [("TinyASR", 24.5, "24.5%", "var(--accent)"), ("Whisper small", 56.5, "56.5%", "var(--ink-3)"), ("Whisper turbo", 17.8, "17.8%", "var(--accent-2)")]),
    ]
    s = [f'<svg viewBox="0 0 800 330" role="img" aria-label="{esc(S["s5"])}" xmlns="http://www.w3.org/2000/svg" {FONT}>']
    s.append(f'<text x="18" y="26" font-size="14.5" font-weight="700" fill="var(--ink)">{esc(S["s5head"])}</text>')
    for pi, (title, rows) in enumerate(panels):
        px = 18 + pi * 392
        s.append(f'<rect x="{px}" y="44" width="372" height="250" rx="8" fill="var(--card)" stroke="var(--rule)" stroke-width="1"/>')
        s.append(f'<text x="{px + 14}" y="70" font-size="12" font-weight="700" fill="var(--ink)">{esc(title)}</text>')
        for ri, (nm, val, pct, col) in enumerate(rows):
            y = 92 + ri * 64
            s.append(f'<text x="{px + 14}" y="{y + 4}" font-size="10.6" fill="var(--ink-2)">{esc(nm)}</text>')
            s.append(f'<rect x="{px + 14}" y="{y + 12}" width="300" height="14" rx="3" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="0.7"/>')
            w = max(3.0, val / 60.0 * 300)
            s.append(f'<rect class="mbar" x="{px + 14}" y="{y + 12}" width="{w:.1f}" height="14" rx="3" fill="{col}"/>')
            s.append(f'<text x="{px + 14 + w + 8:.1f}" y="{y + 24}" font-size="11" font-weight="700" {MONO} fill="var(--ink)">{pct}</text>')
    s.append(f'<text x="18" y="316" font-size="10.2" fill="var(--ink-3)">{esc(S["s5foot"])}</text>')
    s.append("</svg>")
    return "".join(s)


def speed_svg(lang):
    t = T[lang]
    S = t["svg"]
    times = [(S["s6rows"][0], 18.7, "18.7s", "var(--accent)"), (S["s6rows"][1], 23.3, "23.3s", "var(--accent-2)")]
    sizes = [("TinyASR", 36, "36MB", "var(--accent)"), ("Whisper tiny", 78, "78MB", "var(--ink-3)"),
             ("Whisper base", 148, "148MB", "var(--ink-3)"), ("Whisper small", 488, "488MB", "var(--ink-3)"),
             ("Whisper turbo", 1600, "1.6GB", "var(--accent-2)")]
    s = [f'<svg viewBox="0 0 800 380" role="img" aria-label="{esc(S["s6"])}" xmlns="http://www.w3.org/2000/svg" {FONT}>']
    s.append(f'<text x="18" y="26" font-size="14.5" font-weight="700" fill="var(--ink)">{esc(S["s6head"])}</text>')
    s.append(f'<text x="18" y="52" font-size="11" fill="var(--ink-3)">{esc(S["s6a"])}</text>')
    for i, (nm, val, lab, col) in enumerate(times):
        y = 64 + i * 46
        s.append(f'<text x="18" y="{y + 12}" font-size="11" fill="var(--ink)">{esc(nm)}</text>')
        s.append(f'<rect x="18" y="{y + 20}" width="330" height="14" rx="3" fill="var(--card)" stroke="var(--rule)" stroke-width="0.8"/>')
        w = val / 25.0 * 330
        s.append(f'<rect class="mbar" x="18" y="{y + 20}" width="{w:.1f}" height="14" rx="3" fill="{col}"/>')
        s.append(f'<text x="{18 + w + 8:.1f}" y="{y + 32}" font-size="11" font-weight="700" {MONO} fill="var(--ink)">{lab}</text>')
    s.append(f'<text x="18" y="182" font-size="10.4" fill="var(--ink-3)">{esc(S["s6b"])}</text>')
    smax = max(sz[1] for sz in sizes)
    for i, (nm, mb, lab, col) in enumerate(sizes):
        y = 194 + i * 32
        s.append(f'<text x="18" y="{y + 11}" font-size="10.6" fill="var(--ink-2)">{esc(nm)}</text>')
        w = (mb / smax) ** 0.5 * 330
        s.append(f'<rect class="mbar" x="190" y="{y}" width="{max(3.0, w):.1f}" height="14" rx="3" fill="{col}" opacity="0.85"/>')
        s.append(f'<text x="{190 + max(3.0, w) + 8:.1f}" y="{y + 12}" font-size="10.6" {MONO} fill="var(--ink-3)">{lab}</text>')
    s.append(f'<text x="18" y="360" font-size="10.2" fill="var(--ink-3)">{esc(S["s6foot"])}</text>')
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


def breakdown_cells(lang):
    shots = BD.get("shots") or []
    summary = BD.get("summary") or {}
    dur = summary.get("duration")
    if not dur:
        try:
            dur = 169.9
        except Exception:
            dur = None
    len_txt = {"ko": f"{dur:.1f}초", "en": f"{dur:.1f} s", "zh": f"{dur:.1f} 秒", "ja": f"{dur:.1f} 秒"}[lang] if dur else "—"
    if shots:
        d = [s.get("duration") or 0 for s in shots]
        mean = sum(d) / len(d)
        shots_txt = {
            "ko": f"{len(shots)}컷 · 평균 {mean:.1f}초 · 최장 {max(d):.1f}초 · 최단 {min(d):.1f}초",
            "en": f"{len(shots)} cuts · mean {mean:.1f}s · longest {max(d):.1f}s · shortest {min(d):.1f}s",
            "zh": f"{len(shots)} 个镜头 · 平均 {mean:.1f} 秒 · 最长 {max(d):.1f} 秒 · 最短 {min(d):.1f} 秒",
            "ja": f"{len(shots)} カット · 平均 {mean:.1f} 秒 · 最長 {max(d):.1f} 秒 · 最短 {min(d):.1f} 秒",
        }[lang]
    else:
        shots_txt = {"ko": "자동 분해 미완료", "en": "automatic breakdown not completed",
                     "zh": "自动分解未完成", "ja": "自動分解は未完了"}[lang]
    verdict = str(summary.get("verdict") or "").strip()
    v = verdict.split(";")[0].strip()[:120] if verdict else {
        "ko": "분류 미완료", "en": "not classified", "zh": "未分类", "ja": "未分類"}[lang]
    conf = summary.get("confidence")
    if conf is not None:
        v = v + f" · conf {conf}"
    return len_txt, shots_txt, v


def page(lang):
    t = T[lang]
    S = t["svg"]
    pre = "" if lang == "ko" else "../"
    url = f"https://{OWNER}.github.io/{SLUG}/"
    lang_href = {"ko": "", "en": "en/", "zh": "zh/", "ja": "ja/"}
    toc_label = {"ko": "목차", "en": "INDEX", "zh": "目录", "ja": "目次"}[lang]
    heads = {"ko": ["항목", "측정값", "도구"], "en": ["Item", "Measured", "Tool"],
             "zh": ["项目", "实测", "工具"], "ja": ["項目", "実測", "手段"]}[lang]
    len_txt, shots_txt, verdict_txt = breakdown_cells(lang)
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
                  ["s1", "s2", "s3", "s4", "s5", "s6", "s7", "s8"], t["toc"])) + "</aside>",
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
    h.append("<table><thead><tr>" + "".join(f"<th>{esc(x)}</th>" for x in heads) + "</tr></thead><tbody>")
    for a, b, c in t["s2_rows"]:
        b = b.replace("{LEN}", len_txt).replace("{SHOTS}", shots_txt).replace("{VERDICT}", verdict_txt)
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
    h.append(f'<div class="chartwrap">{accuracy_svg(lang)}</div>')
    h.append(f'<p class="note">{esc(t["s4_cap"])}</p>')
    h.append(f'<p class="note">{esc(t["s4_note"])}</p>')
    h.append(f'<div class="scene" data-scene="cells"><script type="application/json">{scene_json(lang, "cells")}</script></div>')
    h.append("</section>")

    h.append('<section id="s5">')
    h.append(f'<h2><span class="num">05</span>{esc(t["s5_t"])}</h2>')
    for p in t["s5_p"]:
        h.append(f"<p>{esc(p)}</p>")
    h.append(f'<div class="chartwrap">{noise_svg(lang)}</div>')
    h.append(f'<p class="note">{esc(t["s5_cap"])}</p>')
    h.append(f'<p class="note">{esc(t["s5_note"])}</p>')
    h.append("</section>")

    h.append('<section id="s6">')
    h.append(f'<h2><span class="num">06</span>{esc(t["s6_t"])}</h2>')
    for p in t["s6_p"]:
        h.append(f"<p>{esc(p)}</p>")
    h.append(f'<div class="chartwrap">{speed_svg(lang)}</div>')
    h.append(f'<p class="note">{esc(t["s6_cap"])}</p>')
    h.append(f'<p class="note">{esc(t["s6_note"])}</p>')
    h.append("</section>")

    h.append('<section id="s7">')
    h.append(f'<h2><span class="num">07</span>{esc(t["s7_t"])}</h2>')
    for p in t["s7_p"]:
        h.append(f"<p>{esc(p)}</p>")
    h.append(f'<p class="note">{esc(t["s7_cap"])}</p>')
    h.append(f'<p class="note">{esc(t["s7_note"])}</p>')
    h.append("</section>")

    h.append('<section id="s8">')
    h.append(f'<h2><span class="num">08</span>{esc(t["s8_t"])}</h2>')
    h.append("<dl>")
    for k, v in t["s8_items"]:
        h.append(f"<dt><b>{esc(k)}</b></dt><dd>{v.format(u=SRC_URL)}</dd>")
    h.append("</dl>")
    h.append(f'<p class="note">{esc(t["s8_note"])}</p>')
    h.append("</section>")

    h += ["</main></div></div>",
          "<footer><div class='wrap'>",
          f'<div><span>{esc(t["foot_left"])}</span>: '
          f'<a href="{SRC_URL}" target="_blank" rel="noopener">YouTube · Solostack</a><br>'
          f'{esc(t["credit"])} · {DATE}</div>',
          f'<div>{esc(t["foot_right"])}<br>{DATE}</div>',
          "</div></footer>",
          f"<script>window.LANG='{lang}';</script>",
          f'<script src="{pre}theme.js" defer></script>',
          f'<script src="{pre}motion.js" defer></script>',
          f'<script src="{pre}scenes.js" defer></script>',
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
