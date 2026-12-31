#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the 4-locale teardown page for the 14:12 YouTube explainer on KV cache / LastKV (안될공학).

Every visual is an inline <svg> drawn here — no photos, no video stills, no faces.
Run: python3 scripts/build.py
"""
import html
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SLUG = "lastkv-kv-cache"
OWNER = "dogebi"
LANGS = ["ko", "en", "zh", "ja"]
DATE = "2026.12.31"
SRC_URL = "https://youtu.be/oBLTCmi7ffg"

# act: start (s), end (s), eojeol
ACTS = [(0, 78, 170), (78, 156, 191), (156, 250, 232), (250, 326, 186), (326, 359, 84),
        (359, 439, 192), (439, 609, 381), (609, 715, 258), (715, 852, 314)]

# breakdown summary, filled from out/breakdown.json when present
BD = {}
try:
    BD = json.loads((ROOT / "out" / "breakdown.json").read_text(encoding="utf-8"))
except Exception:
    BD = {}

T = {}

T["ko"] = {
    "title": "AI 기억의 32층을 1층으로 — KV 캐시 36 GiB → 3.75 GiB, LastKV 해부",
    "desc": "안될공학 14분 12초 해설 영상 해부. 3B 모델 128K 문맥의 KV 캐시 36 GiB를 3.75 GiB로 줄인 LastKV 연구를 포스트잇 비유, 다섯 손잡이, 벤치마크, 트레이드오프, HBM·제본스의 역설까지 정리. 모든 화면은 SVG 재구성.",
    "kicker": "영상 해부 노트 · YouTube 안될공학 · 2026.12.31",
    "h1": "AI 기억의 32층을<br>1층으로 줄이면 —<br><em>36 GiB가 3.75 GiB가 된다</em>",
    "lede": "안될공학(패치)이 14분 12초 동안 KV 캐시와 새 연구 LastKV를 설명한다. 3B 모델 128K 문맥에서 KV 캐시가 36 GiB를 차지하는데, 오래된 대화 구간에서는 32개 레이어가 각자 보관하던 KV를 버리고 마지막 레이어의 노트 하나만 공유해 3.75 GiB(89.6% 감소)로 줄였다는 주장이다. 자막·슬라이드·화면 숫자를 직접 판독해 정리했다.",
    "meta": [
        ("원본", "YouTube · 안될공학 — IT 테크 신기술<br>「AI판 초전도체 논란인가, AI 메모리 10분의 1로도 가능...」"),
        ("공개", "2026.12.29 · 14분 12초<br>1920×1080 · 29.97fps"),
        ("반응", "조회 102,675 · 좋아요 979 (0.95%) · 댓글 137 · 구독자 446,000 (수집 시점)"),
        ("소리", "AI 아바타 내레이션 1인 · 평균 −17.7 dBFS · 피크 −3.5 dBFS"),
    ],
    "toc": ["한눈에", "영상 해부", "아홉 막 타임라인", "36 GiB의 정체", "다섯 손잡이",
            "LastKV 구조", "벤치마크", "대가", "HBM은 줄어들까", "출처와 주의"],
    "s1_t": "한눈에",
    "s1_p": [
        "안될공학의 패치가 14분 12초에 걸쳐 KV 캐시와 논문 LastKV를 설명한다. 출발점은 숫자 하나다. 3B 모델(가중치 약 5.6 GiB)이 128K 문맥을 처리할 때, 앞 대화를 기억하는 KV 캐시가 36 GiB를 차지한다. 모델 자체보다 여섯 배 큰 메모리다.",
        "LastKV는 오래된 대화 구간에서 32개 레이어가 각자 보관하던 KV를 버리고, 마지막(32번째) 레이어의 것 하나만 공유한다. 같은 실험에서 36 GiB가 3.75 GiB로 줄었다(89.6% 감소). 별도로 1조 7,000억 토큰을 추가 학습한 8B 모델에서는 17개 벤치마크 평균이 46.21에서 48.62로, HumanEval이 36.46에서 50.30으로 올랐다. 마지막에는 HBM 수요와 제본스의 역설까지 질문을 던진다.",
    ],
    "kpis": [
        ("14분 12초", "852.2초 · 1920×1080 · 29.97fps"),
        ("36 → 3.75 GiB", "KV 캐시 · 89.6% 감소 (영상 주장)"),
        ("32 → 1 층", "오래된 구간에서 남기는 KV 레이어"),
        ("+10~13%", "학습 스텝 시간 (논문 수치)"),
    ],
    "s1_note": "메모리·벤치마크 숫자는 영상 내레이션과 슬라이드 화면에서 판독한 값이다. 조회·구독 숫자는 수집 시점 기준.",
    "s2_t": "영상 해부",
    "s2_p": [
        "화면은 두 가지 틀이다. AI 아바타가 책장과 문이 있는 방에서 말하는 풀프레임 토킹헤드, 그리고 문장 사이에 끼어드는 슬라이드. 슬라이드는 크림색(개념·벤치마크), 남색·보라색(공식·구조), 노란색(포스트잇 비유)으로 나뉜다. 자막은 하단 중앙의 검은 라운드 박스에 흰 글씨로 고정되고, 워터마크나 로고는 없다.",
        "소리는 14분 12초 내내 한 사람의 내레이션이다. 분당 약 412자(초당 6.9자)로 또박또박 읽고, 화면은 자막 문장이 바뀔 때마다 아바타와 슬라이드를 오간다.",
    ],
    "s2_rows": [
        ("길이", "852.2초 (14:12) · 1920×1080 · 29.97fps", "ffprobe"),
        ("코덱 / 비트레이트", "VP9 1.74 Mbps + Opus 106 kbps · 197 MB (다운로드본)", "ffprobe"),
        ("컷", "{SHOTS}", "자동 분해"),
        ("제작 방식 (참고)", "{VERDICT}", "자동 분류 · 힌트"),
        ("말", "한 사람 내레이션 · 2,008어절 · 분당 412자", "자막 json3"),
        ("소리", "평균 −17.7 dBFS · 피크 −3.5 dBFS", "ffmpeg volumedetect"),
        ("주요 색", "#f0e9d9 크림 · #111d33 남색 · #2a1e42 보라 · #f4c762 노랑", "프레임 픽셀"),
        ("자막", "하단 중앙 y≈956~1016 (1080 기준 88~94%) · 검은 라운드 박스 + 흰 글씨", "프레임 판독"),
        ("워터마크", "없음 (자막 외 고정 텍스트 없음)", "프레임 판독"),
        ("자막 트랙", "한국어 자동 자막(json3) 411줄 · 설명란에 요약과 출처 표기", "yt-dlp"),
    ],
    "s2_note": "제작 방식 비율은 영상 분류기의 자동 추정이라 아바타+슬라이드 영상에서는 참고용이다. 길이·비트레이트·컷 수·음량·자막 위치는 직접 잰 값이다.",
    "s3_t": "아홉 막 타임라인",
    "s3_p": [
        "설명란에 챕터가 없다. 자막의 화제 전환 지점으로 끊으면 아홉 덩어리다 — 훅, KV 캐시 기본, 36 GiB의 정체, 다섯 손잡이, 레이어 트릭, LastKV 작동, 피드백 경로와 벤치마크, 대가, HBM과 제본스의 역설.",
        "가장 긴 덩어리는 '피드백 경로와 벤치마크'(170초)다. 0:36에 던진 36 GiB가 6:00대에 다시 나와 3.75 GiB로 계산되고, 8:25부터 결과(46.21→48.62, 36.46→50.30, 68.4→100)가 쏟아진다. 마지막 2분은 HBM 시장 질문으로 열어 댓글 참여로 닫는다.",
    ],
    "s3_cap": "아홉 막의 길이와 어절 수, 한 줄 요약. 경계는 자막의 화제 전환에서 잡았다.",
    "act_names": ["훅", "KV 캐시 기본", "36 GiB의 정체", "다섯 손잡이", "레이어 트릭",
                  "LastKV 작동", "피드백 경로·벤치마크", "대가", "HBM과 제본스"],
    "act_desc": [
        "모델 약 6GB vs KV 캐시 36GB · 3.75GB로 90% 감소 · 코딩 성적 상승 · HBM은?",
        "토큰 · 매번 처음부터 다시 읽기 · 포스트잇(키·밸류) · 큰 책상이 필요한 트레이드오프",
        "32명(레이어)이 각자 포스트잇 · 1 토큰 × 32 레이어 · A100 80GB에서 가중치 5.6 GiB + KV 36 GiB",
        "2 × Layers × KV Heads × Head Dim × Context × Bytes · MQA/GQA · MLA · 양자화 · 슬라이딩 윈도우",
        "남는 건 Layers뿐 · CLA(층 간 공유) · YOCO · 32명 중 31명 노트를 지우면?",
        "청크 단위 · 최근 구간은 32층 유지 · 오래된 구간은 L32만 · 36 → 3.75 GiB · 토큰은 그대로",
        "깊은 레이어 → 다음 시점 얕은 레이어 경로 · 8B 1.7조 토큰 · HumanEval 36.46 → 50.30 · MQAR 68.4 → 100",
        "메모리 ≠ 대역폭 ≠ 연산 · O(N²) · 학습 시간 +10~13% · 구조 변경+추가 학습 필요 · 워크숍 단계",
        "L2 캐시는 수십~수백 MB · 타일링·재사용 · SSD 오프로드 · 제본스의 역설 · 요청당 100→10 × 1건→10건",
    ],
    "s3_note": "막 경계(초): 0 / 78 / 156 / 250 / 326 / 359 / 439 / 609 / 715 / 852. 어절 수는 자막 구간별 합산.",
    "s4_t": "36 GiB의 정체 — 포스트잇 32장",
    "s4_p": [
        "AI는 다음 토큰 하나를 만들 때 앞의 내용을 처음부터 다시 계산하지 않는다. 대신 한 번 계산한 키(K)와 밸류(V)를 메모리에 붙여 둔다. 이것이 KV 캐시다. 아무것도 저장하지 않으면 100페이지짜리 보고서의 마지막 단어 하나를 쓰려고 1페이지부터 99페이지까지 매번 다시 읽어야 한다는 것이 영상의 비유다.",
        "문제는 레이어 수다. 영상은 32개 레이어를 '서류를 차례로 넘겨받는 32명'에 비유한다. 지금 구조에서는 32명이 각자 자기 포스트잇을 따로 써 붙인다. 토큰 하나마다 32장, 대화가 길어지면 책상이 포스트잇으로 덮인다. 화면의 실험 조건은 A100 80GB, 3B 모델, 128K 문맥 — 가중치 약 5.6 GiB, KV 캐시 36 GiB다.",
    ],
    "s4_cap": "영상 슬라이드(3:45, 6:50)의 재구성. 모델 가중치 5.6 GiB와 KV 캐시 36 GiB를 같은 자로 비교했고, 32개 레이어가 토큰마다 포스트잇을 하나씩 붙이는 구조를 옆에 그렸다.",
    "s5_t": "줄이는 다섯 손잡이 — 공식 한 줄",
    "s5_p": [
        "영상 4:04에 공식을 띄운다: 2 × Layers × KV Heads × Head Dim × Context × Bytes. 맨 앞의 2는 키와 밸류가 두 개라서다. 업계는 이 식의 나머지 항목을 하나씩 줄여 왔다.",
        "KV Heads는 여러 헤드가 노트 하나를 공유하는 MQA, 몇 개씩 묶는 GQA(Llama 3에 사용)다. Head Dim은 DeepSeek의 MLA처럼 작은 잠재 벡터(latent vector)로 압축한다. Bytes는 16비트를 8·4비트로 줄이는 양자화. Context는 오래된 토큰을 버리는 슬라이딩 윈도우에 맨 앞 몇 토큰을 남기는 어텐션 싱크를 더한 방식이다. 마지막으로 남는 항목이 Layers다.",
    ],
    "s5_cap": "공식 6항과 각 손잡이를 매핑한 재구성. 마지막 Layers에 LastKV가 붙는다(32 → 1).",
    "s5_note": "MQA·GQA·MLA·양자화·슬라이딩 윈도우는 영상이 언급한 순서와 예시 그대로다. 페이지드 어텐션은 영상이 오늘 다루지 않는다고 밝힌 다른 축이다.",
    "s6_t": "LastKV 구조 — 32층을 1층으로",
    "s6_p": [
        "5:59부터 해법이 나온다. 대화를 청크 단위로 자른다. 바로 직전 청크까지는 지금처럼 32개 레이어가 각자 노트를 쓰지만, 시간이 지나 오래된 청크가 되면 1~31번 레이어의 노트를 지우고 32번 노트만 남긴다. 그러면 32명 전원이 그 노트 하나를 같이 본다. 공식에서 Layers 32가 들어가던 자리에 오래된 구간은 1이 들어간다.",
        "최근 구간은 32층을 그대로 두므로 정확히 1/32가 되지는 않는다. 영상의 실험에서 36 GiB가 3.75 GiB로 줄어 89.6% 감소였다. 중요한 구분: 요약이 아니다. 책의 토큰은 전부 살아 있고, 오래된 구간의 KV를 32층이 각자 보관하던 것을 마지막 층 기록 하나로 공유하는 것만 달라진다.",
    ],
    "s6_cap": "화면 7:25의 LastKV 구조 재구성. 왼쪽은 같은 레이어끼리 이어지는 기존 Transformer, 오른쪽은 L32 하나가 L1~L32 전부로 내려주는 LastKV. 아래는 청크별 규칙이다.",
    "s6_note": "레이어 수 32는 영상이 예시로 든 값이다(공식 슬라이드의 32명·L1~L32).",
    "s7_t": "피드백 경로와 벤치마크",
    "s7_p": [
        "영상이 더 눈여겨본 것은 메모리 절감보다 그림이었다(7:19). 과거의 깊은 레이어(L32)에서 계산한 결과가 다음 시점의 얕은 레이어(L1)로 다시 들어오는 화살표, 일종의 패스가 생긴다. 신호처리의 피드백처럼 읽히는 경로다.",
        "별도 실험: 8B 모델에 1조 7,000억 토큰을 추가 학습했다. 17개 벤치마크 평균 46.21 → 48.62(자막은 48.61), HumanEval 36.46 → 50.30, MQAR(상태 추적) 68.4 → 100.0. RULER는 124M에서 16.52 → 20.05였고 760M에서는 34.2 → 34.3으로 거의 그대로였다. 14B 영상 생성 모델의 VBench는 80.3 → 81.6. 제작자는 공식 코드를 RTX Spark에서 돌려 메모리 사용량 비교 화면도 직접 찍었지만, 가중치를 무작위로 초기화한 모델이라 구조 차이만 보여준다고 밝혔다.",
    ],
    "s7_cap": "영상 슬라이드에서 읽은 숫자. 회색이 Transformer, 파랑이 LastKV. 2K 문맥의 연관 기억(MQAR)과 긴 문맥 검색(RULER)은 서로 다른 실험이다.",
    "s7_note": "8B 평균은 자막에서 48.61, 화면에서 48.62로 읽힌다. 화면 값을 따랐다. 8B 실험(1.7조 토큰)과 3B 36 GiB 실험은 서로 다른 실험이다.",
    "s8_t": "대가 — 메모리만 줄었지 속도는 아니다",
    "s8_p": [
        "10:09부터 네 가지 단서. ① 저장 용량·대역폭·연산량은 다르다. 가중치 5.6 GiB는 그대로 GPU에 올라가 있고, 노트를 읽어야 하는 레이어는 여전히 32개다. 전체 입력 처리(prefill)는 길이의 제곱 O(N²), 토큰 하나 생성은 O(N)이다. ② 학습은 오히려 느려졌다. 스텝 시간이 760M 2.91 → 3.28초(+12.7%), 1.5B 4.31 → 4.89초(+13.5%), 3B 7.12 → 7.81초(+9.7%)다. ③ 기존 모델에 옵션처럼 켜는 기능이 아니다. 1번 레이어가 32번 레이어의 노트를 읽는 법을 다시 배워야 해서 구조 변경과 추가 학습이 필요하다. ④ 설명란 기준 COLM 2026 워크숍 단계의 초기 연구다. GPT·제미나이 규모에서 통할지는 모르고, vLLM 같은 서빙 엔진에서 최근·오래된 구간을 어떻게 최적화할지도 남았다.",
    ],
    "s8_cap": "왼쪽: 학습 스텝 시간(Transformer 대비 LastKV). 오른쪽: 메모리를 줄여도 남는 가중치·계산.",
    "s8_note": "자막은 워크숍을 'COLM 2024'로 받아쓰지만 설명란은 'COLM 2026 워크숍'이고 영상 공개일은 2026.12.29다. 설명란 표기를 따랐다.",
    "s9_t": "HBM은 줄어들까 — 제본스의 역설",
    "s9_p": [
        "11:55부터 원래 질문으로 돌아간다. 32명이 노트 한 권을 같이 본다면 HBM에서 한 번 가져온 데이터를 옆으로 넘겨 재사용하면 되는 것 아니냐는 관점이다. 다만 3.75 GiB는 GPU L2 캐시(보통 수십~수백 MB)에 통째로 들어가지 않는다. 그래서 데이터를 작게 쪼개 가져오는 타일링과, 다음 레이어가 쓰기 전에 다른 데이터가 덮어쓰지 않는지가 중요해진다. 온칩 SRAM 설계, 100만~1000만 토큰 문맥에서 일부 KV를 SSD로 내리는 경우에도 이동량이 줄어드는 효과가 있다.",
        "그런데 HBM을 덜 살까? 영상은 제본스의 역설을 든다. 요청당 KV가 100에서 10으로 줄어도, 남는 공간에 사용자를 더 받거나(1건 → 10건) 문서를 더 길게 넣으면 전체 소비는 그대로일 수 있다. 마지막에 '여러분이 운영한다면 어떻겠나'를 묻고 댓글 참여로 닫는다.",
    ],
    "s9_cap": "화면 13:35와 12:25의 재구성. 요청당 KV 100→10에 이용량 1→10을 곱하면 총량은 같다는 계산, 그리고 HBM → L2 → SRAM 계층에 대한 메모.",
    "s9_note": "제본스의 역설과 L2 캐시 크기 범위는 영상이 말한 일반 설명이며 특정 제품 사양이 아니다.",
    "s10_t": "출처와 주의",
    "s10_items": [
        ("원본", "<a href=\"{u}\" target=\"_blank\" rel=\"noopener\">youtu.be/oBLTCmi7ffg</a> · 채널 안될공학 — IT 테크 신기술 · 2026.12.29 공개 · 14분 12초. 설명란에 연구 요약, 제작 정보(글 패치·편집 이주현), 이메일이 붙는다."),
        ("연구", "영상이 다룬 연구는 LastKV. 화면 9:40에 'Source: LastKV (Zefan Cai et al.)'가 표기된다. 논문·코드는 이 노트가 직접 확인한 것이 아니라 영상에서 소개된 내용이다."),
        ("인용", "내용은 한국어 자동 자막(json3, 411줄)과 슬라이드 판독으로 요약했다. 인용부호 없는 문장은 요약·의역이다."),
        ("영상 주장", "36 GiB → 3.75 GiB, 벤치마크 점수, 학습 시간 증가 폭은 모두 영상이 논문을 인용해 말한 값이며 이 노트가 재현한 값이 아니다."),
        ("측정", "길이·해상도·fps·비트레이트는 ffprobe, 음량은 ffmpeg volumedetect, 컷 수는 자동 분해, 색과 자막 위치는 프레임 픽셀, 어절 수는 자막에서 셈."),
        ("권리", "모든 시각물은 SVG 재구성이다. 영상 파일, 캡처 이미지, 아바타·인물 이미지는 싣지 않았다. 권리자가 요청하면 내린다."),
    ],
    "s10_note": "숫자는 영상 자막·슬라이드·설명란에서 가져왔다. 내레이션과 화면 숫자가 다른 곳은 본문에 표시했다.",
    "foot_left": "원본 영상",
    "foot_right": "측정값은 다운로드본과 프레임에서 직접 잰 값. 비공식 개인 노트.",
    "credit": "영상 해부 · 정리: dogebi",
    "svg": {
        "s3": "아홉 막 타임라인: 훅, KV 캐시 기본, 36 GiB의 정체, 다섯 손잡이, 레이어 트릭, LastKV 작동, 피드백 경로와 벤치마크, 대가, HBM과 제본스.",
        "s4": "모델 가중치 5.6 GiB와 KV 캐시 36 GiB의 길이 비교, 그리고 32개 레이어가 토큰마다 포스트잇을 하나씩 붙이는 구조.",
        "s5": "KV 캐시 크기 공식 2 × Layers × KV Heads × Head Dim × Context × Bytes와 각 항목을 줄이는 다섯 가지 방법.",
        "s6": "LastKV 구조: 오래된 구간은 L32 하나로 공유하고 최근 구간은 32층을 유지하는 규칙, 그리고 Transformer와 LastKV의 레이어 연결 비교.",
        "s7": "벤치마크 비교: 17개 평균, HumanEval, MQAR, RULER, VBench에서 Transformer와 LastKV.",
        "s8": "학습 스텝 시간 비교와 메모리를 줄여도 남는 가중치·계산 항목.",
        "s9": "제본스의 역설 계산과 HBM·L2 캐시·SRAM 계층.",
        "s3head": "아홉 막 타임라인",
        "s4head": "36 GiB는 어디에 있나",
        "s4a": "모델 가중치", "s4b": "KV 캐시", "s4c": "1 토큰 × 32 레이어 = 포스트잇 32장",
        "s4d": "실험 조건: A100 80GB · 3B · 128K 문맥",
        "s5head": "공식과 다섯 손잡이",
        "s5note": "K + V = 2개",
        "knobs": ["K · V", "LastKV · 32 → 1", "MQA / GQA · Llama 3", "MLA · latent vector", "슬라이딩 윈도우 + 어텐션 싱크", "양자화 · 16 → 8 → 4비트"],
        "s6head": "LastKV — 오래된 구간은 L32 하나로",
        "chunks": ["청크 1 (오래됨)", "청크 2 (오래됨)", "최근 청크", "새 토큰"],
        "chunk_old": "L32만 공유", "chunk_recent": "32층 모두",
        "s6a": "Transformer — 같은 층끼리", "s6b": "LastKV — L32가 전 층으로",
        "past": "과거", "now": "현재", "loop": "깊은 층 → 다음 시점 얕은 층",
        "s7head": "벤치마크 — Transformer vs LastKV",
        "s7legend1": "Transformer", "s7legend2": "LastKV",
        "s7groups": ["8B · 1.7조 토큰 추가 학습", "RULER · 긴 문맥 검색", "14B 영상 생성"],
        "s7rows": ["17개 벤치마크 평균", "HumanEval", "MQAR (2K 문맥)", "RULER 124M", "RULER 760M", "VBench"],
        "s8head": "대가 — 메모리만 줄었지 속도가 아니다",
        "s8a": "학습 스텝 시간 (초)", "s8rows": ["760M", "1.5B", "3B"],
        "s8b": "줄여도 남는 것",
        "s8left": ["가중치 5.6 GiB는 그대로", "레이어 32개가 모두 계산", "prefill O(N²) · 생성 O(N)"],
        "s9head": "HBM은 줄어들까 — 제본스의 역설",
        "s9a": "요청당 KV 100 → 10", "s9b": "이용량 1건 → 10건", "s9c": "총 HBM 소요 = 그대로일 수 있음",
        "s9d": "HBM", "s9e": "L2 캐시", "s9f": "SRAM",
        "s9g": "L2는 수십~수백 MB — KV 3.75 GiB는 통째로 못 넣음", "s9h": "타일링 · 재사용",
    },
}

T["en"] = {
    "title": "32 layers down to 1 — cutting the KV cache from 36 GiB to 3.75 GiB (LastKV), torn down",
    "desc": "Teardown of a 14m12s Korean explainer. A 3B model at 128K context spends 36 GiB on its KV cache; LastKV keeps only the last layer's notes for old chunks and claims 3.75 GiB (89.6% less), with benchmarks, trade-offs and the HBM / Jevons question. All visuals are SVG redraws.",
    "kicker": "Video teardown note · YouTube 안될공학 · 2026.12.31",
    "h1": "Cut the AI's memory from<br>32 layers to one —<br><em>36 GiB becomes 3.75 GiB</em>",
    "lede": "안될공학 (host: 패치) spends 14 minutes on the KV cache and a new study called LastKV. In the 3B / 128K experiment the KV cache takes 36 GiB while the weights take 5.6 GiB. LastKV throws away the per-layer notes for old chunks and shares only the 32nd layer's note, cutting it to 3.75 GiB — an 89.6% reduction. Everything here is read off the captions, slides and on-screen numbers.",
    "meta": [
        ("Source", "YouTube · 안될공학 — IT 테크 신기술<br>「AI판 초전도체 논란인가, AI 메모리 10분의 1로도 가능...」"),
        ("Posted", "2026.12.29 · 14m12s<br>1920×1080 · 29.97fps"),
        ("Reach", "102,675 views · 979 likes (0.95%) · 137 comments · 446,000 subscribers (at capture)"),
        ("Audio", "one AI-avatar narrator · mean −17.7 dBFS · peak −3.5 dBFS"),
    ],
    "toc": ["At a glance", "Anatomy", "Nine acts", "What the 36 GiB is", "Five knobs",
            "LastKV structure", "Benchmarks", "The cost", "Does HBM shrink?", "Sources & caveats"],
    "s1_t": "At a glance",
    "s1_p": [
        "In 14m12s, 안될공학's host explains the KV cache and a paper called LastKV. It starts with one number: a 3B model (about 5.6 GiB of weights) processing a 128K context spends 36 GiB on the KV cache that remembers the conversation. Six times the size of the model itself.",
        "LastKV drops the per-layer KV that 32 layers each kept for old chunks and shares only the last (32nd) layer's note. In that experiment 36 GiB became 3.75 GiB — an 89.6% cut. In a separate 8B model further trained on 1.7 trillion tokens, the 17-benchmark average rose from 46.21 to 48.62 and HumanEval from 36.46 to 50.30. The last two minutes ask what this does to HBM demand and to Jevons' paradox.",
    ],
    "kpis": [
        ("14m 12s", "852.2 s · 1920×1080 · 29.97fps"),
        ("36 → 3.75 GiB", "KV cache · 89.6% less (video's claim)"),
        ("32 → 1 layers", "KV layers kept for old chunks"),
        ("+10–13%", "training step time (as stated)"),
    ],
    "s1_note": "Memory and benchmark figures are read from the narration and slides. Reach numbers are as captured.",
    "s2_t": "Anatomy",
    "s2_p": [
        "Two layouts alternate: a full-frame talking head in which an AI avatar sits in a room with a bookshelf and a door, and slides that drop in between sentences. Slides come in cream (concepts, benchmarks), navy and purple (formula, structure) and yellow (the post-it analogy). Subtitles are a black rounded box with white text, fixed at bottom centre; there is no watermark or logo.",
        "Audio is a single narrator for the whole 14 minutes, reading about 412 characters per minute (6.9 per second). The picture cuts between the avatar and a slide whenever the caption sentence changes.",
    ],
    "s2_rows": [
        ("Length", "852.2 s (14:12) · 1920×1080 · 29.97fps", "ffprobe"),
        ("Codec / bitrate", "VP9 1.74 Mbps + Opus 106 kbps · 197 MB (downloaded copy)", "ffprobe"),
        ("Cuts", "{SHOTS}", "auto breakdown"),
        ("Production (hint)", "{VERDICT}", "classifier · hint only"),
        ("Speech", "single narrator · 2,008 word-blocks · 412 chars/min", "caption json3"),
        ("Audio", "mean −17.7 dBFS · peak −3.5 dBFS", "ffmpeg volumedetect"),
        ("Key colours", "#f0e9d9 cream · #111d33 navy · #2a1e42 indigo · #f4c762 yellow", "frame pixels"),
        ("Subtitles", "bottom centre, y≈956–1016 (88–94% of 1080) · black rounded box, white text", "frame read"),
        ("Watermark", "none (no fixed text beyond subtitles)", "frame read"),
        ("Caption track", "Korean auto-captions (json3), 411 lines · description carries the summary", "yt-dlp"),
    ],
    "s2_note": "The production-mix percentages are an automatic estimate and only a hint on an avatar-plus-slides video. Length, bitrate, cut count, loudness and subtitle position are measured directly.",
    "s3_t": "Nine acts",
    "s3_p": [
        "The description has no chapters. Cut the captions where the topic turns and nine blocks appear: hook, KV cache basics, where 36 GiB comes from, the five knobs, layer tricks, how LastKV works, feedback path and benchmarks, the cost, and HBM plus Jevons' paradox.",
        "The longest block is 'feedback path and benchmarks' (170 s). The 36 GiB raised at 0:36 returns in the 6-minute mark as 3.75 GiB, and from 8:25 the results land: 46.21→48.62, 36.46→50.30, 68.4→100. The last two minutes open with the HBM market question and close by asking for comments.",
    ],
    "s3_cap": "Length, word-blocks and a one-line summary for each of the nine acts. Boundaries come from topic turns in the captions.",
    "act_names": ["Hook", "KV cache basics", "What 36 GiB is", "Five knobs", "Layer tricks",
                  "How LastKV works", "Feedback path & benchmarks", "The cost", "HBM & Jevons"],
    "act_desc": [
        "model ~6 GB vs KV cache 36 GB · down to 3.75 GB, ~90% less · coding score up · what about HBM?",
        "token · re-reading from page one · post-it (key, value) · the trade-off of a bigger desk",
        "32 people (layers) each keep a post-it · 1 token × 32 layers · A100 80GB: weights 5.6 GiB + KV 36 GiB",
        "2 × Layers × KV Heads × Head Dim × Context × Bytes · MQA/GQA · MLA · quantization · sliding window",
        "only Layers is left · CLA (cross-layer sharing) · YOCO · what if 31 of 32 notes are erased?",
        "chunked · recent chunk keeps all 32 layers · old chunks keep L32 only · 36 → 3.75 GiB · tokens survive",
        "deep layer → next-step shallow layer path · 8B, 1.7T tokens · HumanEval 36.46 → 50.30 · MQAR 68.4 → 100",
        "memory ≠ bandwidth ≠ compute · O(N²) · training +10–13% · needs re-training · workshop stage",
        "L2 cache is tens to hundreds of MB · tiling and reuse · SSD offload · Jevons · 100→10 per request × 1→10 requests",
    ],
    "s3_note": "Act boundaries (seconds): 0 / 78 / 156 / 250 / 326 / 359 / 439 / 609 / 715 / 852. Word-blocks are summed per act from the captions.",
    "s4_t": "What the 36 GiB is — 32 post-its",
    "s4_p": [
        "The model does not recompute the past for every new token. It keeps the key (K) and value (V) it already computed in memory — that is the KV cache. The video's analogy: without storing anything, writing the last word of a 100-page report would mean reading pages 1 to 99 again, every single time.",
        "The problem is the layer count. The video likens 32 layers to 32 people passing a document down the row. In today's design each of the 32 writes their own post-it, 32 per token, and a long conversation buries the desk in paper. The on-screen setup: A100 80GB, a 3B model, 128K context — about 5.6 GiB of weights, 36 GiB of KV cache.",
    ],
    "s4_cap": "Redraw of the slides at 3:45 and 6:50. Weights 5.6 GiB and KV cache 36 GiB are drawn to one scale, with the 32-layer stack that writes one post-it per token beside it.",
    "s5_t": "Five knobs — one formula",
    "s5_p": [
        "At 4:04 the video puts up the formula: 2 × Layers × KV Heads × Head Dim × Context × Bytes. The leading 2 is there because K and V are two tensors. The industry has been shrinking the other terms one at a time.",
        "KV Heads: MQA, where many heads share one note, and GQA, where heads are grouped (used in Llama 3). Head Dim: MLA from DeepSeek compresses into a small latent vector. Bytes: quantization from 16 bits to 8 and 4. Context: a sliding window that drops old tokens, plus attention sinks that keep the first few. What is left at the end is Layers.",
    ],
    "s5_cap": "Redraw mapping the six formula terms to their knobs. LastKV attaches to Layers (32 → 1).",
    "s5_note": "MQA, GQA, MLA, quantization and sliding window follow the video's own order and examples. PagedAttention is named as a separate axis the video leaves aside.",
    "s6_t": "LastKV structure — 32 layers to one",
    "s6_p": [
        "The fix starts at 5:59. Split the conversation into chunks. Up to the most recent chunk, all 32 layers still write their own notes; once a chunk ages out, layers 1–31 have their notes erased and only layer 32's note is kept. Then all 32 look at that one note. In the formula, the old region gets 1 where Layers used to be 32.",
        "The recent region keeps all 32 layers, so it is not exactly 1/32 overall. In the video's experiment 36 GiB fell to 3.75 GiB, a reduction of 89.6%. The key distinction: this is not a summary. Every token survives; what changes is that old chunks share one last-layer record instead of 32 per-layer ones.",
    ],
    "s6_cap": "Redraw of the LastKV structure at 7:25. Left: a Transformer where each layer links to the same layer. Right: LastKV, where a single L32 fans out to L1–L32. Below: the chunk rule.",
    "s6_note": "32 layers is the example the video uses (32 people and L1–L32 on its formula slide).",
    "s7_t": "The feedback path and benchmarks",
    "s7_p": [
        "What the video finds more striking than the savings is the diagram at 7:19. A result computed by a deep layer (L32) in the past re-enters a shallow layer (L1) at the next step — a feedback-style path, familiar to anyone in signal processing.",
        "Separate experiment: an 8B model further trained on 1.7 trillion tokens. The 17-benchmark average went 46.21 → 48.62 (the captions say 48.61), HumanEval 36.46 → 50.30, MQAR (state tracking) 68.4 → 100.0. RULER moved 16.52 → 20.05 at 124M and sat almost flat at 760M (34.2 → 34.3). A 14B video model's VBench went 80.3 → 81.6. The host also ran the official code on an RTX Spark to film a memory-use comparison, but notes the weights were randomly initialised, so it shows structure only.",
    ],
    "s7_cap": "Figures read from the video slides. Grey is Transformer, blue is LastKV. MQAR (2K associative recall) and RULER (long-context retrieval) are different experiments.",
    "s7_note": "The 8B average reads 48.61 in the captions and 48.62 on screen; the screen value is used. The 8B study (1.7T tokens) and the 3B 36 GiB study are different experiments.",
    "s8_t": "The cost — memory fell, speed did not",
    "s8_p": [
        "From 10:09, four caveats. ① Capacity, bandwidth and compute are different things. The 5.6 GiB of weights still sits on the GPU, and all 32 layers still have to read the note. Prefill costs O(N²) in length; one new token costs O(N). ② Training got slower. Step time went 2.91 → 3.28 s at 760M (+12.7%), 4.31 → 4.89 s at 1.5B (+13.5%), 7.12 → 7.81 s at 3B (+9.7%). ③ It is not a switch you flip on an existing model: layer 1 must learn to read layer 32's note, which means an architecture change plus further training. ④ It is an early workshop-stage result (the description says COLM 2026 workshop). Whether it holds at GPT or Gemini scale is unknown, and how a serving engine like vLLM should treat recent and old regions is still open.",
    ],
    "s8_cap": "Left: training step time (LastKV vs Transformer). Right: what stays even when memory shrinks.",
    "s8_note": "The captions transcribe the workshop as 'COLM 2024', while the description says 'COLM 2026 workshop' and the video was published 2026.12.29. The description's wording is used.",
    "s9_t": "Does HBM shrink? — Jevons' paradox",
    "s9_p": [
        "From 11:55 the video returns to its opening question. If 32 layers read one note together, the data fetched from HBM once could be handed to the next layer and reused. But 3.75 GiB does not fit whole in a GPU's L2 cache, which is usually tens to hundreds of megabytes. So tiling — fetching data in small pieces — and not letting another layer overwrite it before use start to matter, as does on-chip SRAM sizing. Offloading part of the KV to SSD at 1M–10M token context also moves less data.",
        "Will anyone buy less HBM? The video invokes Jevons' paradox: if per-request KV drops from 100 to 10 but the freed space takes 10× the requests (1 → 10) or much longer documents, total consumption can stay flat. It ends by asking what the viewer would do running such a service, and calls for comments.",
    ],
    "s9_cap": "Redraw of the 13:35 and 12:25 slides: 100→10 per-request KV times 1→10 usage leaves the total unchanged, and the HBM → L2 → SRAM hierarchy with L2 sized in tens to hundreds of MB.",
    "s9_note": "Jevons' paradox and the L2 cache range are general remarks the video makes, not product specifications.",
    "s10_t": "Sources & caveats",
    "s10_items": [
        ("Source", "<a href=\"{u}\" target=\"_blank\" rel=\"noopener\">youtu.be/oBLTCmi7ffg</a> · channel 안될공학 — IT 테크 신기술 · posted 2026.12.29 · 14m12s. The description carries the study summary, credits (written by 패치, edited by 이주현) and an email."),
        ("Study", "The paper discussed is LastKV; the frame at 9:40 credits 'Source: LastKV (Zefan Cai et al.)'. The paper and code were not independently checked for this note."),
        ("Quotation", "Summarised from the Korean auto-captions (json3, 411 lines) and the slides. Sentences without quote marks are paraphrase."),
        ("Video's claims", "36 GiB → 3.75 GiB, the benchmark scores and the training-time penalty are all numbers the video cites from the paper; this note did not reproduce them."),
        ("Measurement", "Length, frame size, fps and bitrate from ffprobe; loudness from ffmpeg volumedetect; cut count from the automatic breakdown; colours and subtitle position from frame pixels; word-blocks counted from the captions."),
        ("Rights", "Every visual is an SVG redraw. No video file, captured still, avatar or person's image is reproduced. The page comes down on the rights holder's request."),
    ],
    "s10_note": "Figures come from the captions, slides and description. Where the narration and the screen disagree, the body says so.",
    "foot_left": "Source video",
    "foot_right": "Figures measured from the downloaded copy and frames. An unofficial personal note.",
    "credit": "Teardown: dogebi",
    "svg": {
        "s3": "Nine-act timeline: hook, KV cache basics, what 36 GiB is, five knobs, layer tricks, how LastKV works, feedback path and benchmarks, the cost, HBM and Jevons.",
        "s4": "Comparison of model weights 5.6 GiB and KV cache 36 GiB, and the 32-layer stack that writes one post-it per token.",
        "s5": "KV cache size formula 2 × Layers × KV Heads × Head Dim × Context × Bytes and the five ways each term is shrunk.",
        "s6": "LastKV structure: old chunks share a single L32, recent chunks keep all 32 layers; Transformer vs LastKV layer wiring.",
        "s7": "Benchmark comparison: 17-benchmark average, HumanEval, MQAR, RULER and VBench for Transformer and LastKV.",
        "s8": "Training step time comparison and what remains after memory is cut.",
        "s9": "Jevons' paradox arithmetic and the HBM, L2 cache and SRAM hierarchy.",
        "s3head": "Nine acts",
        "s4head": "Where the 36 GiB is",
        "s4a": "Model weights", "s4b": "KV cache", "s4c": "1 token × 32 layers = 32 post-its",
        "s4d": "Setup: A100 80GB · 3B · 128K context",
        "s5head": "Formula and five knobs",
        "s5note": "K + V = 2",
        "knobs": ["K · V", "LastKV · 32 → 1", "MQA / GQA · Llama 3", "MLA · latent vector", "Sliding window + attention sinks", "Quantization · 16 → 8 → 4 bit"],
        "s6head": "LastKV — old chunks share L32",
        "chunks": ["Chunk 1 (old)", "Chunk 2 (old)", "Recent chunk", "New token"],
        "chunk_old": "L32 only", "chunk_recent": "all 32 layers",
        "s6a": "Transformer — same layer to same layer", "s6b": "LastKV — L32 to every layer",
        "past": "past", "now": "now", "loop": "deep layer → next-step shallow layer",
        "s7head": "Benchmarks — Transformer vs LastKV",
        "s7legend1": "Transformer", "s7legend2": "LastKV",
        "s7groups": ["8B · +1.7T training tokens", "RULER · long-context retrieval", "14B video generation"],
        "s7rows": ["17-benchmark average", "HumanEval", "MQAR (2K context)", "RULER 124M", "RULER 760M", "VBench"],
        "s8head": "The cost — memory fell, speed did not",
        "s8a": "training step time (s)", "s8rows": ["760M", "1.5B", "3B"],
        "s8b": "What remains",
        "s8left": ["weights: 5.6 GiB stay", "all 32 layers still compute", "prefill O(N²) · decode O(N)"],
        "s9head": "Does HBM shrink? — Jevons' paradox",
        "s9a": "KV per request 100 → 10", "s9b": "usage 1 → 10 requests", "s9c": "total HBM demand: may stay flat",
        "s9d": "HBM", "s9e": "L2 cache", "s9f": "SRAM",
        "s9g": "L2 is tens to hundreds of MB — 3.75 GiB does not fit whole", "s9h": "tiling · reuse",
    },
}

T["zh"] = {
    "title": "把 AI 的记忆从 32 层压到 1 层 —— KV 缓存 36 GiB → 3.75 GiB，LastKV 拆解",
    "desc": "안될공학 14 分 12 秒解说视频拆解：3B 模型 128K 上下文的 KV 缓存占 36 GiB，LastKV 对旧区块只保留最后一层的记录，降到 3.75 GiB（减少 89.6%）。含便利贴比喻、五个旋钮、基准测试、代价以及 HBM 与杰文斯悖论。全部画面为 SVG 重绘。",
    "kicker": "视频拆解笔记 · YouTube 안될공학 · 2026.12.31",
    "h1": "把 AI 记忆的 32 层<br>压成 1 层 ——<br><em>36 GiB 变成 3.75 GiB</em>",
    "lede": "안될공학（主持人 패치）用 14 分 12 秒讲 KV 缓存与一篇新研究 LastKV。在 3B 模型、128K 上下文的实验里，KV 缓存占用 36 GiB，而权重只占 5.6 GiB。LastKV 丢掉旧对话中各层各自保存的 KV，只共享第 32 层的记录，降到 3.75 GiB（减少 89.6%）。本文内容取自字幕、幻灯片与画面数字。",
    "meta": [
        ("出处", "YouTube · 안될공학 — IT 테크 신기술<br>「AI판 초전도체 논란인가, AI 메모리 10분의 1로도 가능...」"),
        ("发布", "2026.12.29 · 14 分 12 秒<br>1920×1080 · 29.97fps"),
        ("互动", "查看 102,675 · 喜欢 979（0.95%）· 评论 137 · 订阅 446,000（采集时）"),
        ("声音", "AI 虚拟形象单人解说 · 平均 −17.7 dBFS · 峰值 −3.5 dBFS"),
    ],
    "toc": ["一览", "视频解剖", "九幕时间线", "36 GiB 是什么", "五个旋钮", "LastKV 结构", "基准测试", "代价", "HBM 会减少吗", "来源与注意"],
    "s1_t": "一览",
    "s1_p": [
        "안될공학 的 패치 用 14 分 12 秒讲解 KV 缓存与论文 LastKV。起点是一个数字：3B 模型（权重约 5.6 GiB）处理 128K 上下文时，用来记住对话的 KV 缓存占了 36 GiB —— 比模型本身大六倍。",
        "LastKV 对旧对话区间，丢掉 32 个层各自保存的 KV，只共享最后一层（第 32 层）的记录。同一实验中 36 GiB 降到 3.75 GiB（减少 89.6%）。另外，在追加训练了 1.7 万亿 token 的 8B 模型上，17 项基准平均从 46.21 升到 48.62，HumanEval 从 36.46 升到 50.30。最后两分钟抛出 HBM 需求与杰文斯悖论的问题。",
    ],
    "kpis": [
        ("14 分 12 秒", "852.2 秒 · 1920×1080 · 29.97fps"),
        ("36 → 3.75 GiB", "KV 缓存 · 减少 89.6%（视频说法）"),
        ("32 → 1 层", "旧区间保留的 KV 层数"),
        ("+10~13%", "训练步时间（论文数字）"),
    ],
    "s1_note": "内存与基准数字取自解说与幻灯片画面；互动数字为采集时点。",
    "s2_t": "视频解剖",
    "s2_p": [
        "画面只有两种版式：AI 虚拟形象在带书架和门的房间里的全屏口播，以及句子之间插入的幻灯片。幻灯片分奶油色（概念、基准）、藏青与紫色（公式、结构）、黄色（便利贴比喻）。字幕固定在下中央的黑色圆角框内，白字，无水印或台标。",
        "声音是 14 分 12 秒全程一人的解说，每分钟约 412 字（每秒 6.9 字），节奏平稳。字幕句子一换，画面就在虚拟形象和幻灯片之间切换。",
    ],
    "s2_rows": [
        ("时长", "852.2 秒（14:12）· 1920×1080 · 29.97fps", "ffprobe"),
        ("编码 / 码率", "VP9 1.74 Mbps + Opus 106 kbps · 197 MB（下载版）", "ffprobe"),
        ("镜头", "{SHOTS}", "自动分解"),
        ("制作方式（参考）", "{VERDICT}", "自动分类 · 仅提示"),
        ("说话", "单人解说 · 2,008 语节 · 每分钟 412 字", "字幕 json3"),
        ("声音", "平均 −17.7 dBFS · 峰值 −3.5 dBFS", "ffmpeg volumedetect"),
        ("主要颜色", "#f0e9d9 奶油 · #111d33 藏青 · #2a1e42 紫 · #f4c762 黄", "帧像素"),
        ("字幕", "下中央 y≈956~1016（1080 的 88~94%）· 黑色圆角框 + 白字", "帧判读"),
        ("水印", "无（除字幕外无固定文字）", "帧判读"),
        ("字幕轨", "韩语自动字幕（json3）411 行 · 简介含摘要与出处", "yt-dlp"),
    ],
    "s2_note": "制作方式比例来自自动分类器，对虚拟形象+幻灯片视频仅供参考。时长、码率、镜头数、音量与字幕位置均为实测。",
    "s3_t": "九幕时间线",
    "s3_p": [
        "简介里没有章节。按字幕的话题转折切开，正好九块：钩子、KV 缓存基础、36 GiB 的来源、五个旋钮、层间技巧、LastKV 的机制、反馈路径与基准、代价、HBM 与杰文斯悖论。",
        "最长的一块是“反馈路径与基准”（170 秒）。0:36 抛出的 36 GiB 在 6 分多钟的位置再次出现并算出 3.75 GiB，8:25 起结果接连出现：46.21→48.62、36.46→50.30、68.4→100。最后两分钟以 HBM 市场提问开场，并以引导评论收尾。",
    ],
    "s3_cap": "九幕的时长、语节数与一句话摘要。边界取自字幕的话题转折。",
    "act_names": ["钩子", "KV 缓存基础", "36 GiB 的来源", "五个旋钮", "层间技巧",
                  "LastKV 机制", "反馈路径·基准", "代价", "HBM 与杰文斯"],
    "act_desc": [
        "模型约 6GB vs KV 缓存 36GB · 降到 3.75GB，减约 90% · 代码成绩上升 · HBM 呢？",
        "token · 每次从头重读 · 便利贴（键·值）· 需要更大书桌的取舍",
        "32 个人（层）各写便利贴 · 1 token × 32 层 · A100 80GB 上权重 5.6 GiB + KV 36 GiB",
        "2 × Layers × KV Heads × Head Dim × Context × Bytes · MQA/GQA · MLA · 量化 · 滑动窗口",
        "只剩下 Layers · CLA（跨层共享）· YOCO · 删掉 32 人里 31 人的记录会怎样？",
        "按块切分 · 最近区块保留 32 层 · 旧区块只留 L32 · 36 → 3.75 GiB · token 全部保留",
        "深层 → 下一步浅层的路径 · 8B 1.7 万亿 token · HumanEval 36.46 → 50.30 · MQAR 68.4 → 100",
        "内存 ≠ 带宽 ≠ 算力 · O(N²) · 训练 +10~13% · 需改结构并追加训练 · 工作坊阶段",
        "L2 缓存数十至数百 MB · 分块传输与复用 · SSD 卸载 · 杰文斯悖论 · 每请求 100→10 × 1 件→10 件",
    ],
    "s3_note": "幕边界（秒）：0 / 78 / 156 / 250 / 326 / 359 / 439 / 609 / 715 / 852。语节数按字幕区间汇总。",
    "s4_t": "36 GiB 是什么 —— 32 张便利贴",
    "s4_p": [
        "生成下一个 token 时，模型不会从头重算前面的内容，而是把算过的键（K）与值（V）贴在内存里，这就是 KV 缓存。视频的比喻是：如果什么都不存，要写一百页报告的最后一句，就得每次从第 1 页读到第 99 页。",
        "问题在层数。视频把 32 个层比作依次传递文件的 32 个人。现在的结构里，32 人各自写自己的便利贴，每个 token 32 张，对话一长书桌就被贴满。画面给出的实验条件：A100 80GB、3B 模型、128K 上下文——权重约 5.6 GiB，KV 缓存 36 GiB。",
    ],
    "s4_cap": "对 3:45 与 6:50 幻灯片的重绘。权重 5.6 GiB 与 KV 缓存 36 GiB 按同一比例画出，旁边是 32 个层为每个 token 各写一张便利贴的结构。",
    "s5_t": "五个旋钮 —— 一行公式",
    "s5_p": [
        "4:04 画面给出公式：2 × Layers × KV Heads × Head Dim × Context × Bytes。最前面的 2 是因为键和值有两份。业界一直在逐项压缩这个式子。",
        "KV Heads 是多个头共享一份笔记的 MQA，以及几个头一组共享的 GQA（Llama 3 采用）。Head Dim 是用 DeepSeek 的 MLA 压成更小的潜在向量（latent vector）。Bytes 是把 16 位缩成 8 位、4 位的量化。Context 是丢掉旧 token 的滑动窗口，外加保留开头几个 token 的注意力汇。最后剩下的项就是 Layers。",
    ],
    "s5_cap": "公式六项与各旋钮的对应重绘。LastKV 落在最后的 Layers（32 → 1）。",
    "s5_note": "MQA、GQA、MLA、量化、滑动窗口按视频提及的顺序与例子列出。分页注意力是视频明确说今天不讲的另一条线。",
    "s6_t": "LastKV 结构 —— 32 层变 1 层",
    "s6_p": [
        "解法从 5:59 开始。先把对话切成块。紧邻的最近区块仍由 32 个层各自记录，但一旦区块变旧，就删掉第 1~31 层的记录，只留第 32 层的记录。于是 32 个人一起看这一张。公式里 Layers 32 的位置，在旧区间变成 1。",
        "最近区间仍保留 32 层，所以整体并不是精确的 1/32。视频中的实验从 36 GiB 掉到 3.75 GiB，减少 89.6%。关键区分：这不是摘要。书里的 token 全都还在，变化的只是旧区间的 KV 从 32 层各自保存变成共享最后一层的一份记录。",
    ],
    "s6_cap": "对 7:25 画面 LastKV 结构的重绘。左为同层相连的 Transformer，右为 L32 一个接到 L1~L32 的 LastKV；下方是分块规则。",
    "s6_note": "32 层是视频举例使用的数值（公式幻灯片上的 32 人、L1~L32）。",
    "s7_t": "反馈路径与基准测试",
    "s7_p": [
        "视频更在意的是 7:19 的那张图，而不是省下的内存：过去由深层（L32）算出的结果，在下一时刻重新进入浅层（L1），形成一条类似信号处理反馈的路径。",
        "另一个实验：8B 模型追加训练 1.7 万亿 token。17 项基准平均 46.21 → 48.62（字幕读作 48.61），HumanEval 36.46 → 50.30，MQAR（状态追踪）68.4 → 100.0。RULER 在 124M 上从 16.52 升到 20.05，在 760M 上几乎没动（34.2 → 34.3）。14B 视频生成模型的 VBench 从 80.3 升到 81.6。作者还用官方代码在 RTX Spark 上拍了内存占用的对比，但说明权重是随机初始化的模型，只能看结构差异。",
    ],
    "s7_cap": "数字读自视频幻灯片。灰色为 Transformer，蓝色为 LastKV。2K 上下文的关联记忆（MQAR）与长上下文检索（RULER）是不同实验。",
    "s7_note": "8B 平均值字幕为 48.61、画面为 48.62，本文取画面值。8B 实验（1.7 万亿 token）与 3B 的 36 GiB 实验是两个不同实验。",
    "s8_t": "代价 —— 只省了内存，没有变快",
    "s8_p": [
        "10:09 起给出四条提醒。① 容量、带宽、算力是三件事。5.6 GiB 权重仍在 GPU 上，要读笔记的层还是 32 个。整体输入处理（prefill）随长度平方 O(N²)，生成一个 token 是 O(N)。② 训练反而更慢：步时间 760M 2.91 → 3.28 秒（+12.7%）、1.5B 4.31 → 4.89 秒（+13.5%）、3B 7.12 → 7.81 秒（+9.7%）。③ 不能在现有模型上像开关一样打开：第 1 层要重新学会读第 32 层的笔记，需要改结构并继续训练。④ 按简介是 COLM 2026 工作坊阶段的早期研究。在 GPT、Gemini 那种规模是否成立还不知道，vLLM 这类推理引擎怎样优化新旧区间也还没有答案。",
    ],
    "s8_cap": "左：训练步时间（LastKV 对比 Transformer）。右：省了内存仍然留下的权重与计算。",
    "s8_note": "字幕把工作坊听写成“COLM 2024”，但简介写的是“COLM 2026 工作坊”，且视频发布于 2026.12.29；本文按简介表述。",
    "s9_t": "HBM 会减少吗 —— 杰文斯悖论",
    "s9_p": [
        "11:55 回到开头的问题。既然 32 层一起看一份笔记，从 HBM 取一次的数据是不是可以传给下一层复用？但 3.75 GiB 装不进 GPU 的 L2 缓存（通常几十到几百 MB）。于是把数据切小块取的“分块传输（tiling）”、以及避免下一层用之前被别的数据覆盖，变得重要；片上 SRAM 要留多大也同样关键。上下文到 100 万~1000 万 token、部分 KV 卸载到 SSD 时，搬运量也会减少。",
        "那 HBM 会少买吗？视频搬出杰文斯悖论：每个请求的 KV 从 100 降到 10，但只要空出来的空间接了 10 倍用户（1 件 → 10 件）或塞进更长的文档，总消耗可能不变。结尾问观众“如果你是运营方会怎么做”，并引导留言。",
    ],
    "s9_cap": "对 13:35 与 12:25 幻灯片的重绘：每请求 KV 100→10 乘以用量 1→10，总量可能相同；以及 HBM → L2 → SRAM 的层级与 L2 只有几十到几百 MB 的提示。",
    "s9_note": "杰文斯悖论与 L2 缓存容量范围是视频的一般性说明，不是具体产品参数。",
    "s10_t": "来源与注意",
    "s10_items": [
        ("原视频", "<a href=\"{u}\" target=\"_blank\" rel=\"noopener\">youtu.be/oBLTCmi7ffg</a> · 频道 안될공학 — IT 테크 신기술 · 2026.12.29 发布 · 14 分 12 秒。简介附研究摘要、制作信息（文 패치、编辑 이주현）与邮箱。"),
        ("研究", "视频讨论的研究是 LastKV，9:40 画面标注「Source: LastKV (Zefan Cai et al.)」。本笔记未独立核对论文与代码。"),
        ("引用", "内容依据韩语自动字幕（json3，411 行）与幻灯片判读压缩写成；没有引号的句子是转述。"),
        ("视频主张", "36 GiB → 3.75 GiB、各项基准分数、训练时间增加幅度都是视频引用论文的说法，不是本笔记复现的结果。"),
        ("测量", "时长、分辨率、fps、码率用 ffprobe；音量用 ffmpeg volumedetect；镜头数来自自动分解；颜色与字幕位置测自帧像素；语节数从字幕统计。"),
        ("权利", "所有画面都是 SVG 重绘。未收录视频文件、截图与虚拟形象或人物图像。权利人提出即撤下。"),
    ],
    "s10_note": "数字取自字幕、幻灯片与简介；解说与画面数字不一致处已在正文注明。",
    "foot_left": "原视频",
    "foot_right": "数值测自下载文件与帧。非官方个人笔记。",
    "credit": "拆解整理：dogebi",
    "svg": {
        "s3": "九幕时间线：钩子、KV 缓存基础、36 GiB 的来源、五个旋钮、层间技巧、LastKV 机制、反馈路径与基准、代价、HBM 与杰文斯。",
        "s4": "模型权重 5.6 GiB 与 KV 缓存 36 GiB 的长度对比，以及 32 个层为每个 token 各贴一张便利贴的结构。",
        "s5": "KV 缓存大小公式 2 × Layers × KV Heads × Head Dim × Context × Bytes 与五项压缩手段。",
        "s6": "LastKV 结构：旧区块共享单个 L32，最近区块保留 32 层；以及 Transformer 与 LastKV 的层连接对比。",
        "s7": "基准对比：17 项平均、HumanEval、MQAR、RULER、VBench 上 Transformer 与 LastKV。",
        "s8": "训练步时间对比与省内存后仍留下的权重和计算。",
        "s9": "杰文斯悖论的计算与 HBM、L2 缓存、SRAM 的层级。",
        "s3head": "九幕时间线",
        "s4head": "36 GiB 在哪里",
        "s4a": "模型权重", "s4b": "KV 缓存", "s4c": "1 token × 32 层 = 32 张便利贴",
        "s4d": "实验条件：A100 80GB · 3B · 128K 上下文",
        "s5head": "公式与五个旋钮",
        "s5note": "K + V = 2 份",
        "knobs": ["K · V", "LastKV · 32 → 1", "MQA / GQA · Llama 3", "MLA · latent vector", "滑动窗口 + 注意力汇", "量化 · 16 → 8 → 4 位"],
        "s6head": "LastKV —— 旧区块共享 L32",
        "chunks": ["区块 1（旧）", "区块 2（旧）", "最近区块", "新 token"],
        "chunk_old": "仅 L32", "chunk_recent": "32 层全部",
        "s6a": "Transformer —— 同层相连", "s6b": "LastKV —— L32 通向所有层",
        "past": "过去", "now": "现在", "loop": "深层 → 下一步的浅层",
        "s7head": "基准测试 —— Transformer vs LastKV",
        "s7legend1": "Transformer", "s7legend2": "LastKV",
        "s7groups": ["8B · 追加训练 1.7 万亿 token", "RULER · 长上下文检索", "14B 视频生成"],
        "s7rows": ["17 项基准平均", "HumanEval", "MQAR（2K 上下文）", "RULER 124M", "RULER 760M", "VBench"],
        "s8head": "代价 —— 只省内存，不变快",
        "s8a": "训练步时间（秒）", "s8rows": ["760M", "1.5B", "3B"],
        "s8b": "仍然留下的",
        "s8left": ["权重 5.6 GiB 仍在", "32 个层都要计算", "prefill O(N²) · 生成 O(N)"],
        "s9head": "HBM 会减少吗 —— 杰文斯悖论",
        "s9a": "每请求 KV 100 → 10", "s9b": "用量 1 件 → 10 件", "s9c": "HBM 总需求：可能不变",
        "s9d": "HBM", "s9e": "L2 缓存", "s9f": "SRAM",
        "s9g": "L2 只有几十到几百 MB —— 3.75 GiB 装不下", "s9h": "分块传输 · 复用",
    },
}

T["ja"] = {
    "title": "AI の記憶を 32 層から 1 層へ —— KV キャッシュ 36 GiB → 3.75 GiB、LastKV 解剖",
    "desc": "안될공학 の 14 分 12 秒解説動画を解剖。3B モデル・128K 文脈の KV キャッシュは 36 GiB、LastKV は古いチャンクで最終層の記録だけを共有して 3.75 GiB（89.6% 減）に。ポストイットの比喩、5 つのつまみ、ベンチマーク、代償、HBM とジェボンズのパラドックスまで。画面はすべて SVG 再構成。",
    "kicker": "動画解剖ノート · YouTube 안될공학 · 2026.12.31",
    "h1": "AI の記憶を 32 層から<br>1 層にすると ——<br><em>36 GiB が 3.75 GiB になる</em>",
    "lede": "안될공학（패치）が 14 分 12 秒にわたって KV キャッシュと新研究 LastKV を解説する。3B モデル・128K 文脈の実験では KV キャッシュが 36 GiB、重みは 5.6 GiB。LastKV は古い区間で 32 層がそれぞれ持っていた KV を捨て、第 32 層の記録だけを共有して 3.75 GiB（89.6% 減）にした。字幕・スライド・画面上の数字を読み取ってまとめた。",
    "meta": [
        ("出典", "YouTube · 안될공학 — IT 테크 신기술<br>「AI판 초전도체 논란인가, AI 메모리 10분의 1로도 가능...」"),
        ("公開", "2026.12.29 · 14 分 12 秒<br>1920×1080 · 29.97fps"),
        ("反応", "表示 102,675 · いいね 979（0.95%）· コメント 137 · 登録者 446,000（取得時点）"),
        ("音声", "AI アバター 1 人のナレーション · 平均 −17.7 dBFS · ピーク −3.5 dBFS"),
    ],
    "toc": ["一目で", "動画の解剖", "9 幕のタイムライン", "36 GiB の正体", "5 つのつまみ", "LastKV の構造", "ベンチマーク", "代償", "HBM は減るか", "出典と注意"],
    "s1_t": "一目で",
    "s1_p": [
        "안될공학 の 패치 が 14 分 12 秒で KV キャッシュと論文 LastKV を語る。出発点はひとつの数字だ。3B モデル（重み約 5.6 GiB）が 128K 文脈を処理するとき、会話を覚える KV キャッシュが 36 GiB を占める。モデル本体の 6 倍だ。",
        "LastKV は古い区間について、32 層がそれぞれ保管していた KV を捨て、最後（第 32）層の記録ひとつを共有する。同じ実験で 36 GiB が 3.75 GiB に減った（89.6% 減）。別に 1.7 兆トークンを追加学習した 8B モデルでは、17 ベンチ平均が 46.21 から 48.62、HumanEval が 36.46 から 50.30 に上がった。最後の 2 分は HBM 需要とジェボンズのパラドックスを問いかける。",
    ],
    "kpis": [
        ("14 分 12 秒", "852.2 秒 · 1920×1080 · 29.97fps"),
        ("36 → 3.75 GiB", "KV キャッシュ · 89.6% 減（動画の主張）"),
        ("32 → 1 層", "古い区間で残す KV の層"),
        ("+10〜13%", "学習ステップ時間（論文の数値）"),
    ],
    "s1_note": "メモリとベンチマークの数値はナレーションとスライド画面から読み取った。反応の数字は取得時点。",
    "s2_t": "動画の解剖",
    "s2_p": [
        "画面は 2 つの型だ。本棚と扉のある部屋で AI アバターが話すフルフレームのトーキングヘッドと、文の間に差し込まれるスライド。スライドはクリーム色（概念・ベンチ）、紺と紫（公式・構造）、黄色（ポストイットの比喩）に分かれる。字幕は下中央の黒い角丸枠に白文字で固定、ウォーターマークやロゴはない。",
        "音声は 14 分 12 秒ずっと 1 人のナレーション。毎分約 412 字（毎秒 6.9 字）で落ち着いて読む。字幕の一文が変わると、画面はアバターとスライドを行き来する。",
    ],
    "s2_rows": [
        ("長さ", "852.2 秒（14:12）· 1920×1080 · 29.97fps", "ffprobe"),
        ("コーデック / ビットレート", "VP9 1.74 Mbps + Opus 106 kbps · 197 MB（ダウンロード版）", "ffprobe"),
        ("カット", "{SHOTS}", "自動分解"),
        ("制作方式（参考）", "{VERDICT}", "自動分類 · ヒント"),
        ("発話", "1 人ナレーション · 2,008 語節 · 毎分 412 字", "字幕 json3"),
        ("音声", "平均 −17.7 dBFS · ピーク −3.5 dBFS", "ffmpeg volumedetect"),
        ("主な色", "#f0e9d9 クリーム · #111d33 紺 · #2a1e42 紫 · #f4c762 黄", "フレーム画素"),
        ("字幕", "下中央 y≈956〜1016（1080 の 88〜94%）· 黒の角丸枠 + 白文字", "フレーム判読"),
        ("ウォーターマーク", "なし（字幕以外の固定文字なし）", "フレーム判読"),
        ("字幕トラック", "韓国語自動字幕（json3）411 行 · 概要欄に要約と出典", "yt-dlp"),
    ],
    "s2_note": "制作方式の比率は自動分類器による推定で、アバター＋スライド動画では参考程度。長さ・ビットレート・カット数・音量・字幕位置は実測値。",
    "s3_t": "9 幕のタイムライン",
    "s3_p": [
        "概要欄にチャプターはない。字幕の話題が切り替わる点で切ると 9 つの塊になる——フック、KV キャッシュの基本、36 GiB の正体、5 つのつまみ、層のトリック、LastKV の仕組み、フィードバック経路とベンチマーク、代償、HBM とジェボンズのパラドックス。",
        "最長の塊は「フィードバック経路とベンチマーク」（170 秒）。0:36 の 36 GiB が 6 分台で再登場して 3.75 GiB と計算され、8:25 から結果（46.21→48.62、36.46→50.30、68.4→100）が並ぶ。最後の 2 分は HBM 市場の問いから始まり、コメント参加で締める。",
    ],
    "s3_cap": "9 幕の長さと語節数、一行要約。境界は字幕の話題の切り替わりから。",
    "act_names": ["フック", "KV キャッシュの基本", "36 GiB の正体", "5 つのつまみ", "層のトリック",
                  "LastKV の仕組み", "フィードバック経路・ベンチ", "代償", "HBM とジェボンズ"],
    "act_desc": [
        "モデル約 6GB vs KV キャッシュ 36GB · 3.75GB へ約 90% 減 · コード成績上昇 · HBM は？",
        "トークン · 毎回最初から読み直し · ポストイット（キー・バリュー）· 大きな机のトレードオフ",
        "32 人（層）が各自ポストイット · 1 トークン × 32 層 · A100 80GB で重み 5.6 GiB + KV 36 GiB",
        "2 × Layers × KV Heads × Head Dim × Context × Bytes · MQA/GQA · MLA · 量子化 · スライディングウィンドウ",
        "残るのは Layers だけ · CLA（層間共有）· YOCO · 32 人中 31 人の記録を消したら？",
        "チャンク分割 · 直近は 32 層を維持 · 古い区間は L32 だけ · 36 → 3.75 GiB · トークンは全部残る",
        "深い層 → 次の時刻の浅い層への経路 · 8B 1.7 兆トークン · HumanEval 36.46 → 50.30 · MQAR 68.4 → 100",
        "メモリ ≠ 帯域 ≠ 演算 · O(N²) · 学習 +10〜13% · 構造変更と追加学習が必要 · ワークショップ段階",
        "L2 は数十〜数百 MB · タイル化・再利用 · SSD オフロード · ジェボンズのパラドックス · 1 リクエスト 100→10 × 1 件→10 件",
    ],
    "s3_note": "幕の境界（秒）：0 / 78 / 156 / 250 / 326 / 359 / 439 / 609 / 715 / 852。語節数は字幕区間ごとに合算。",
    "s4_t": "36 GiB の正体 —— ポストイット 32 枚",
    "s4_p": [
        "次のトークンを 1 つ作るとき、モデルは前の内容を最初から計算し直さない。一度計算したキー（K）とバリュー（V）をメモリに貼っておく。これが KV キャッシュだ。何も保存しなければ、100 ページの報告書の最後の 1 語を書くために 1 ページ目から 99 ページ目まで毎回読み直すことになる、というのが動画の比喩。",
        "問題は層の数だ。動画は 32 の層を「書類を順に回していく 32 人」に例える。いまの構造では 32 人がそれぞれ自分のポストイットを書く。トークン 1 つで 32 枚、会話が長くなれば机が紙で埋まる。画面の実験条件は A100 80GB、3B モデル、128K 文脈——重み約 5.6 GiB、KV キャッシュ 36 GiB。",
    ],
    "s4_cap": "3:45 と 6:50 のスライドの再構成。重み 5.6 GiB と KV キャッシュ 36 GiB を同じ物差しで比べ、トークンごとにポストイットを 1 枚ずつ貼る 32 層の構造を横に描いた。",
    "s5_t": "5 つのつまみ —— 一行の公式",
    "s5_p": [
        "4:04 に公式が出る：2 × Layers × KV Heads × Head Dim × Context × Bytes。先頭の 2 はキーとバリューが 2 つあるため。業界はこの式の残りの項を 1 つずつ削ってきた。",
        "KV Heads は、多くのヘッドが 1 枚のメモを共有する MQA、いくつかずつまとめる GQA（Llama 3 で採用）。Head Dim は DeepSeek の MLA のように小さな潜在ベクトル（latent vector）へ圧縮する。Bytes は 16 ビットを 8・4 ビットに落とす量子化。Context は古いトークンを捨てるスライディングウィンドウに、先頭数トークンを残すアテンションシンクを足したもの。最後に残る項が Layers だ。",
    ],
    "s5_cap": "公式 6 項と各つまみの対応を再構成。最後の Layers に LastKV が付く（32 → 1）。",
    "s5_note": "MQA・GQA・MLA・量子化・スライディングウィンドウは動画が挙げた順と例のまま。ページドアテンションは動画が今日は扱わないと述べた別軸。",
    "s6_t": "LastKV の構造 —— 32 層を 1 層に",
    "s6_p": [
        "5:59 から解決策。会話をチャンクに切る。直前のチャンクまでは今まで通り 32 層がそれぞれ記録を書くが、古くなったチャンクは 1〜31 層の記録を消し、32 層の記録だけを残す。すると 32 人全員がその 1 枚を一緒に見る。公式で Layers 32 だった位置が、古い区間では 1 になる。",
        "直近の区間は 32 層のままなので、全体でちょうど 1/32 にはならない。動画の実験で 36 GiB が 3.75 GiB になり 89.6% 減。重要な区別：要約ではない。本のトークンは全部生きており、変わるのは古い区間の KV を 32 層が各自保管していたのを、最終層の記録 1 つで共有することだけだ。",
    ],
    "s6_cap": "7:25 の LastKV 構造の再構成。左は同じ層どうしがつながる Transformer、右は L32 ひとつが L1〜L32 すべてへ下ろす LastKV。下はチャンクの規則。",
    "s6_note": "層数 32 は動画が例として使った値（公式スライドの 32 人・L1〜L32）。",
    "s7_t": "フィードバック経路とベンチマーク",
    "s7_p": [
        "動画がメモリ削減より注目したのは 7:19 の図だ。過去の深い層（L32）で計算した結果が、次の時刻の浅い層（L1）へ再び入る矢印——信号処理のフィードバックに似た経路が生まれる。",
        "別の実験：8B モデルに 1.7 兆トークンを追加学習。17 ベンチ平均 46.21 → 48.62（字幕は 48.61）、HumanEval 36.46 → 50.30、MQAR（状態追跡）68.4 → 100.0。RULER は 124M で 16.52 → 20.05、760M ではほぼ横ばい（34.2 → 34.3）。14B 動画生成モデルの VBench は 80.3 → 81.6。制作者は公式コードを RTX Spark で動かしメモリ使用量の比較も撮影したが、重みを無作為に初期化したモデルなので構造の違いだけを見せるものだと述べた。",
    ],
    "s7_cap": "動画のスライドから読み取った数字。灰色が Transformer、青が LastKV。2K 文脈の連合記憶（MQAR）と長文脈検索（RULER）は別の実験。",
    "s7_note": "8B 平均は字幕 48.61、画面 48.62。画面の値を採用。8B 実験（1.7 兆トークン）と 3B の 36 GiB 実験は別の実験。",
    "s8_t": "代償 —— メモリだけ減り、速度は上がらない",
    "s8_p": [
        "10:09 から 4 つの注意。① 容量・帯域・演算は別物。重み 5.6 GiB はそのまま GPU に載り、記録を読む層は依然 32 個。入力全体の処理（prefill）は長さの二乗 O(N²)、トークン 1 個の生成は O(N)。② 学習はむしろ遅くなった。ステップ時間は 760M 2.91 → 3.28 秒（+12.7%）、1.5B 4.31 → 4.89 秒（+13.5%）、3B 7.12 → 7.81 秒（+9.7%）。③ 既存モデルのオプションではない。1 層目が 32 層目の記録を読む方法を覚え直す必要があり、構造変更と追加学習がいる。④ 概要欄基準で COLM 2026 ワークショップ段階の初期研究。GPT や Gemini の規模で成り立つかは不明で、vLLM のようなサービングエンジンで新旧区間をどう最適化するかも残っている。",
    ],
    "s8_cap": "左：学習ステップ時間（Transformer 対 LastKV）。右：メモリを減らしても残る重みと計算。",
    "s8_note": "字幕はワークショップを「COLM 2024」と聞き取るが、概要欄は「COLM 2026 ワークショップ」で、公開日は 2026.12.29。概要欄の表記に従った。",
    "s9_t": "HBM は減るか —— ジェボンズのパラドックス",
    "s9_p": [
        "11:55 から最初の問いに戻る。32 人が 1 冊のメモを一緒に見るなら、HBM から一度取ったデータを隣へ渡して再利用すればよいのでは？ ただ 3.75 GiB は GPU の L2 キャッシュ（通常数十〜数百 MB）に丸ごとは入らない。そこでデータを小さく切って取るタイル化や、次の層が使う前に別データで上書きされないことが重要になる。オンチップ SRAM の設計、100 万〜1000 万トークン文脈で KV の一部を SSD へ下ろす場合も移動量が減る。",
        "では HBM を買わなくなるのか。動画はジェボンズのパラドックスを持ち出す。1 リクエストあたりの KV が 100 から 10 に減っても、空いた分で利用者を 10 倍受けたり（1 件 → 10 件）より長い文書を入れれば、総消費はそのままかもしれない。最後に「運営する立場ならどうか」と問い、コメントを促して閉じる。",
    ],
    "s9_cap": "13:35 と 12:25 のスライドの再構成。1 リクエストの KV 100→10 に利用量 1→10 を掛けると総量は同じになりうる計算と、HBM → L2 → SRAM の階層で L2 が数十〜数百 MB という注記。",
    "s9_note": "ジェボンズのパラドックスと L2 キャッシュの範囲は動画が述べた一般的な説明で、特定製品の仕様ではない。",
    "s10_t": "出典と注意",
    "s10_items": [
        ("元の動画", "<a href=\"{u}\" target=\"_blank\" rel=\"noopener\">youtu.be/oBLTCmi7ffg</a> · チャンネル 안될공학 — IT 테크 신기술 · 2026.12.29 公開 · 14 分 12 秒。概要欄に研究の要約、制作情報（文 패치・編集 이주현）、メールが付く。"),
        ("研究", "題材は LastKV。9:40 の画面に「Source: LastKV (Zefan Cai et al.)」の記載。論文とコードは本ノートが独自に確認したものではない。"),
        ("引用", "内容は韓国語自動字幕（json3、411 行）とスライドの読み取りから要約した。引用符のない文は要約・言い換え。"),
        ("動画の主張", "36 GiB → 3.75 GiB、各ベンチの点数、学習時間の増加分はすべて動画が論文を引いて述べた値で、本ノートが再現した値ではない。"),
        ("計測", "長さ・解像度・fps・ビットレートは ffprobe、音量は ffmpeg volumedetect、カット数は自動分解、色と字幕位置はフレーム画素、語節数は字幕から。"),
        ("権利", "画面はすべて SVG の描き直し。動画ファイル、キャプチャ画像、アバターや人物の画像は載せていない。権利者の申し出があれば下げる。"),
    ],
    "s10_note": "数値は字幕・スライド・概要欄から。ナレーションと画面の数字が違う箇所は本文に記した。",
    "foot_left": "元の動画",
    "foot_right": "数値はダウンロード版とフレームの実測。非公式の個人ノート。",
    "credit": "解剖・整理：dogebi",
    "svg": {
        "s3": "9 幕のタイムライン：フック、KV キャッシュの基本、36 GiB の正体、5 つのつまみ、層のトリック、LastKV の仕組み、フィードバック経路とベンチ、代償、HBM とジェボンズ。",
        "s4": "モデルの重み 5.6 GiB と KV キャッシュ 36 GiB の長さ比較、およびトークンごとにポストイットを 1 枚貼る 32 層の構造。",
        "s5": "KV キャッシュの式 2 × Layers × KV Heads × Head Dim × Context × Bytes と 5 つの削減手段。",
        "s6": "LastKV の構造：古い区間は L32 ひとつを共有、直近は 32 層を維持。Transformer と LastKV の層のつながり比較。",
        "s7": "ベンチマーク比較：17 ベンチ平均、HumanEval、MQAR、RULER、VBench の Transformer と LastKV。",
        "s8": "学習ステップ時間の比較と、メモリを削っても残るもの。",
        "s9": "ジェボンズのパラドックスの計算と HBM、L2 キャッシュ、SRAM の階層。",
        "s3head": "9 幕のタイムライン",
        "s4head": "36 GiB はどこにあるか",
        "s4a": "モデルの重み", "s4b": "KV キャッシュ", "s4c": "1 トークン × 32 層 = ポストイット 32 枚",
        "s4d": "実験条件：A100 80GB · 3B · 128K 文脈",
        "s5head": "公式と 5 つのつまみ",
        "s5note": "K + V = 2 つ",
        "knobs": ["K · V", "LastKV · 32 → 1", "MQA / GQA · Llama 3", "MLA · latent vector", "スライディングウィンドウ + アテンションシンク", "量子化 · 16 → 8 → 4 bit"],
        "s6head": "LastKV —— 古い区間は L32 を共有",
        "chunks": ["チャンク 1（古い）", "チャンク 2（古い）", "直近チャンク", "新しいトークン"],
        "chunk_old": "L32 のみ", "chunk_recent": "32 層すべて",
        "s6a": "Transformer —— 同じ層どうし", "s6b": "LastKV —— L32 から全層へ",
        "past": "過去", "now": "現在", "loop": "深い層 → 次の時刻の浅い層",
        "s7head": "ベンチマーク —— Transformer vs LastKV",
        "s7legend1": "Transformer", "s7legend2": "LastKV",
        "s7groups": ["8B · 1.7 兆トークン追加学習", "RULER · 長文脈検索", "14B 動画生成"],
        "s7rows": ["17 ベンチ平均", "HumanEval", "MQAR（2K 文脈）", "RULER 124M", "RULER 760M", "VBench"],
        "s8head": "代償 —— メモリだけ減る",
        "s8a": "学習ステップ時間（秒）", "s8rows": ["760M", "1.5B", "3B"],
        "s8b": "残るもの",
        "s8left": ["重み 5.6 GiB はそのまま", "32 層すべてが計算", "prefill O(N²) · 生成 O(N)"],
        "s9head": "HBM は減るか —— ジェボンズのパラドックス",
        "s9a": "1 リクエストの KV 100 → 10", "s9b": "利用量 1 件 → 10 件", "s9c": "HBM 総需要：そのままかも",
        "s9d": "HBM", "s9e": "L2 キャッシュ", "s9f": "SRAM",
        "s9g": "L2 は数十〜数百 MB —— 3.75 GiB は丸ごと入らない", "s9h": "タイル化 · 再利用",
    },
}

FILL = {
    "ko": {
        "wu": "어절",
        "s4e": "같은 실험(3B · 128K)에서",
        "s4f": "89.6% 감소 — 요약이 아니라 기록 공유 방식만 바꿈",
        "s4g": "한 토큰마다 32장 — 대화가 길어지면 책상이 포스트잇으로 덮인다",
        "s5bot": "남는 항목은 Layers — 오래된 구간에서 32 → 1 (LastKV)",
        "s5bar": "같은 실험에서 KV 캐시",
        "s6foot": "오래된 구간은 L32 하나만 공유, 최근 구간은 32층 유지 — 토큰은 그대로 남는다",
        "s7foot": "출처: 영상 슬라이드(8:30·9:20·9:40) · 8B는 1.7조 토큰 추가 학습 · 3B 실험과는 별개",
        "s8bar": "학습 스텝 시간 비교",
        "s9foot": "출처: 영상 슬라이드(12:25·13:35)",
    },
    "en": {
        "wu": "wb",
        "s4e": "In the same 3B · 128K experiment",
        "s4f": "89.6% less — not a summary, only how notes are shared changes",
        "s4g": "32 sheets per token — a long conversation buries the desk",
        "s5bot": "What is left is Layers — 32 → 1 for old chunks (LastKV)",
        "s5bar": "KV cache in the same experiment",
        "s6foot": "Old chunks share a single L32, recent chunks keep all 32 layers — every token remains",
        "s7foot": "Source: slides at 8:30, 9:20 and 9:40 · 8B = +1.7T training tokens, separate from the 3B run",
        "s8bar": "training step time, Transformer vs LastKV",
        "s9foot": "Source: slides at 12:25 and 13:35",
    },
    "zh": {
        "wu": "语节",
        "s4e": "同一实验（3B · 128K）中",
        "s4f": "减少 89.6% —— 不是摘要，只改变了记录共享方式",
        "s4g": "每个 token 32 张 —— 对话一长书桌就被贴满",
        "s5bot": "剩下的项是 Layers —— 旧区间 32 → 1（LastKV）",
        "s5bar": "同一实验中的 KV 缓存",
        "s6foot": "旧区块只共享 L32，最近区块保留 32 层 —— token 全部保留",
        "s7foot": "出处：画面 8:30、9:20、9:40 · 8B 为追加 1.7 万亿 token 训练，与 3B 实验不同",
        "s8bar": "训练步时间对比",
        "s9foot": "出处：画面 12:25、13:35",
    },
    "ja": {
        "wu": "語節",
        "s4e": "同じ実験（3B · 128K）で",
        "s4f": "89.6% 減 —— 要約ではなく共有の方法だけ変わる",
        "s4g": "1 トークンごとに 32 枚 —— 会話が長いと机が埋まる",
        "s5bot": "残る項は Layers —— 古い区間で 32 → 1（LastKV）",
        "s5bar": "同じ実験での KV キャッシュ",
        "s6foot": "古い区間は L32 ひとつを共有、直近は 32 層を維持 —— トークンはすべて残る",
        "s7foot": "出典：画面 8:30・9:20・9:40 · 8B は 1.7 兆トークン追加学習で 3B 実験とは別",
        "s8bar": "学習ステップ時間の比較",
        "s9foot": "出典：画面 12:25・13:35",
    },
}
SCENES = {
  "ko": {
    "kv": {
      "kicker": "장면 재생 1",
      "title": "KV 캐시 — 포스트잇이 쌓이는 과정",
      "sub": "토큰이 하나 들어올 때마다 32개 레이어가 각자 포스트잇(키·밸류)을 하나씩 붙인다. 캐시가 없으면 매번 1번째 토큰부터 다시 읽는다.",
      "tokens": "생성된 토큰",
      "sheets": "포스트잇",
      "unit": "장",
      "mode_cache": "KV 캐시 있음",
      "mode_nocache": "캐시 없음 (매번 다시 읽기)",
      "cacheTitle": "저장된 포스트잇에서 꺼내 쓴다",
      "cacheHint": "앞 토큰에서 만든 32장을 그대로 재사용 — 토큰마다 각 층에 1장씩만 추가된다.",
      "nocacheTitle": "1번째 토큰부터 다시 읽는다",
      "nocacheHint": "지금까지 {n}개 토큰을 다시 읽었다 — 100쪽 보고서를 매번 처음부터 읽는 셈.",
      "tokDone": "토큰 {n}개",
      "play": "▶ 재생", "pause": "⏸ 정지", "reset": "⟲ 처음으로",
    },
    "lastkv": {
      "kicker": "장면 재생 2",
      "title": "LastKV — 오래된 구간은 L32 노트 하나로",
      "sub": "최근 청크는 32층이 모두 기록하고, 오래된 청크는 L1~L31을 지워 L32만 남긴다. 같은 실험에서 KV 캐시는 36 GiB에서 3.75 GiB로 내려간다(89.6% 감소).",
      "memory": "KV 캐시 메모리",
      "chunks": ["청크 1 (오래됨)", "최근 청크", "새 토큰"],
      "chunkOld": "L32만 공유", "chunkRecent": "32층 모두",
      "stateRecent": "최근 청크: 32층 모두 기록",
      "stateOld": "오래된 청크: L1~L31 삭제 · L32만 공유",
      "savedLabel": "−89.6% · 3.75 GiB",
      "play": "▶ 재생", "pause": "⏸ 정지", "reset": "⟲ 처음으로",
    },
  },
  "en": {
    "kv": {
      "kicker": "Scene 1",
      "title": "KV cache — post-its piling up",
      "sub": "Every new token makes 32 layers write their own post-it (key and value). Without a cache the model re-reads from token one each time.",
      "tokens": "generated tokens",
      "sheets": "post-its",
      "unit": "sheets",
      "mode_cache": "KV cache on",
      "mode_nocache": "no cache (re-read every time)",
      "cacheTitle": "Reads from the saved post-its",
      "cacheHint": "Reuses the 32 sheets earlier tokens produced — one new sheet per layer per token.",
      "nocacheTitle": "Re-reads from the first token",
      "nocacheHint": "Tokens re-read so far: {n} — like re-reading a 100-page report from page one every time.",
      "tokDone": "{n} tokens",
      "play": "▶ Play", "pause": "⏸ Pause", "reset": "⟲ Reset",
    },
    "lastkv": {
      "kicker": "Scene 2",
      "title": "LastKV — old chunks share a single L32 note",
      "sub": "The recent chunk keeps all 32 layers; an old chunk drops L1–L31 and shares only L32. In the experiment the KV cache falls from 36 GiB to 3.75 GiB (89.6% less).",
      "memory": "KV cache memory",
      "chunks": ["chunk 1 (old)", "recent chunk", "new token"],
      "chunkOld": "L32 only", "chunkRecent": "all 32 layers",
      "stateRecent": "recent chunk: all 32 layers",
      "stateOld": "old chunk: L1–L31 removed · L32 shared",
      "savedLabel": "−89.6% · 3.75 GiB",
      "play": "▶ Play", "pause": "⏸ Pause", "reset": "⟲ Reset",
    },
  },
  "zh": {
    "kv": {
      "kicker": "场景播放 1",
      "title": "KV 缓存 —— 便利贴逐张累积",
      "sub": "每进来一个 token，32 个层各自写一张便利贴（键与值）。没有缓存，就要每次从第 1 个 token 重新读。",
      "tokens": "已生成的 token",
      "sheets": "便利贴",
      "unit": "张",
      "mode_cache": "开启 KV 缓存",
      "mode_nocache": "无缓存（每次重读）",
      "cacheTitle": "直接从已存的便利贴读取",
      "cacheHint": "复用前面 token 写好的 32 张 —— 每个 token 每层只加一张。",
      "nocacheTitle": "从第 1 个 token 重新读",
      "nocacheHint": "已经重读了 {n} 个 token —— 像每次都从第一页重读一百页报告。",
      "tokDone": "token {n} 个",
      "play": "▶ 播放", "pause": "⏸ 暂停", "reset": "⟲ 重置",
    },
    "lastkv": {
      "kicker": "场景播放 2",
      "title": "LastKV —— 旧区块只共享 L32 一份记录",
      "sub": "最近区块保留 32 层，旧区块删掉 L1~L31 只共享 L32。同一实验中 KV 缓存从 36 GiB 降到 3.75 GiB（减少 89.6%）。",
      "memory": "KV 缓存内存",
      "chunks": ["区块 1（旧）", "最近区块", "新 token"],
      "chunkOld": "仅 L32", "chunkRecent": "32 层全部",
      "stateRecent": "最近区块：32 层全部记录",
      "stateOld": "旧区块：L1~L31 删除 · 只共享 L32",
      "savedLabel": "−89.6% · 3.75 GiB",
      "play": "▶ 播放", "pause": "⏸ 暂停", "reset": "⟲ 重置",
    },
  },
  "ja": {
    "kv": {
      "kicker": "シーン再生 1",
      "title": "KV キャッシュ —— ポストイットが積み上がる",
      "sub": "トークンが 1 つ入るたび、32 の層がそれぞれポストイット（キー・バリュー）を 1 枚貼る。キャッシュが無ければ毎回 1 番目のトークンから読み直す。",
      "tokens": "生成されたトークン",
      "sheets": "ポストイット",
      "unit": "枚",
      "mode_cache": "KV キャッシュあり",
      "mode_nocache": "キャッシュなし（毎回読み直し）",
      "cacheTitle": "保存済みのポストイットから読む",
      "cacheHint": "前のトークンが作った 32 枚を再利用 —— トークンごとに各層 1 枚だけ追加。",
      "nocacheTitle": "1 番目のトークンから読み直す",
      "nocacheHint": "これまでに {n} 個のトークンを読み直した —— 100 ページの報告書を毎回 1 ページ目から読むようなもの。",
      "tokDone": "トークン {n} 個",
      "play": "▶ 再生", "pause": "⏸ 停止", "reset": "⟲ 最初へ",
    },
    "lastkv": {
      "kicker": "シーン再生 2",
      "title": "LastKV —— 古いチャンクは L32 のメモ 1 枚を共有",
      "sub": "直近チャンクは 32 層すべてが記録し、古いチャンクは L1〜L31 を消して L32 だけを共有する。同じ実験で KV キャッシュは 36 GiB から 3.75 GiB に下がる（89.6% 減）。",
      "memory": "KV キャッシュのメモリ",
      "chunks": ["チャンク 1（古い）", "直近チャンク", "新しいトークン"],
      "chunkOld": "L32 のみ", "chunkRecent": "32 層すべて",
      "stateRecent": "直近チャンク：32 層すべて記録",
      "stateOld": "古いチャンク：L1〜L31 削除 · L32 を共有",
      "savedLabel": "−89.6% · 3.75 GiB",
      "play": "▶ 再生", "pause": "⏸ 停止", "reset": "⟲ 最初へ",
    },
  },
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
    """Greedy wrap by estimated pixel width; CJK 1.0 em, Latin 0.56 em.
    Latin words stay whole; CJK breaks per character."""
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
    row_h = 62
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
        bw = max(3.0, dur / 170.0 * 46.0)
        s.append(f'<rect x="{758 - bw:.1f}" y="{y + 12}" width="{bw:.1f}" height="8" rx="2" fill="var(--accent)" opacity="0.75"/>')
        nm = t["act_names"][i]
        s.append(f'<text x="140" y="{y + 21}" font-size="12.6" font-weight="700" fill="var(--ink)">{esc(nm)}</text>')
        dl = fit_lines(t["act_desc"][i], 500, 10.4, 2)
        for j, ln in enumerate(dl):
            s.append(f'<text x="140" y="{y + 37 + j * 13}" font-size="10.4" fill="var(--ink-2)">{esc(ln)}</text>')
    s.append("</svg>")
    return "".join(s)


def memory_svg(lang):
    t = T[lang]
    S = t["svg"]
    s = [f'<svg viewBox="0 0 800 380" role="img" aria-label="{esc(S["s4"])}" xmlns="http://www.w3.org/2000/svg" {FONT}>']
    s.append(f'<text x="18" y="26" font-size="14.5" font-weight="700" fill="var(--ink)">{esc(S["s4head"])}</text>')
    # bars: scale 36 GiB = 540 px ; weights 5.6 -> 84
    x0, scale = 160, 540 / 36.0
    s.append(f'<text x="18" y="62" font-size="11" fill="var(--ink-3)">{esc(S["s4a"])}</text>')
    s.append(f'<rect class="mbar" x="{x0}" y="50" width="{5.6 * scale:.1f}" height="20" rx="3" fill="var(--ink-2)" opacity="0.75"/>')
    s.append(f'<text x="{x0 + 5.6 * scale + 8:.1f}" y="65" font-size="12.5" font-weight="700" fill="var(--ink)">5.6 GiB</text>')
    s.append(f'<text x="18" y="104" font-size="11" fill="var(--ink-3)">{esc(S["s4b"])}</text>')
    s.append(f'<rect class="mbar" x="{x0}" y="92" width="{36 * scale:.1f}" height="20" rx="3" fill="var(--accent)"/>')
    s.append(f'<text x="{x0 + 36 * scale - 8:.1f}" y="107" font-size="12.5" font-weight="700" text-anchor="end" fill="var(--paper)">36 GiB</text>')
    s.append(f'<text x="{x0}" y="132" font-size="10.5" fill="var(--ink-3)">{esc(S["s4d"])}</text>')
    # 32 post-its grid 8 x 4
    s.append(f'<text x="18" y="172" font-size="11.5" fill="var(--ink-3)">{esc(S["s4c"])}</text>')
    for r in range(4):
        for c in range(8):
            px = 18 + c * 44
            py = 184 + r * 40
            s.append(f'<rect x="{px}" y="{py}" width="34" height="28" rx="3" fill="{"var(--accent-2)" if False else "var(--paper-2)"}" stroke="var(--rule)" stroke-width="1"/>')
            s.append(f'<line x1="{px + 6}" y1="{py + 9}" x2="{px + 26}" y2="{py + 9}" stroke="var(--ink-3)" stroke-width="1.4"/>')
            s.append(f'<line x1="{px + 6}" y1="{py + 16}" x2="{px + 21}" y2="{py + 16}" stroke="var(--ink-3)" stroke-width="1.4" opacity="0.7"/>')
            if c == 0 and r == 0:
                s.append(f'<text x="{px + 8}" y="{py + 5}" font-size="7" {MONO} fill="var(--accent)"></text>')
    # right column: ratio + chips
    s.append('<rect x="470" y="176" width="314" height="96" rx="8" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="1"/>')
    s.append(f'<text x="486" y="198" font-size="11" fill="var(--ink-3)">{esc(S["s4e"])}</text>')
    s.append(f'<text x="486" y="226" font-size="22" font-weight="700" fill="var(--accent)">36 GiB → 3.75 GiB</text>')
    _sub = fit_lines(S["s4f"], 284, 10.5, 2)
    for _j, _ln in enumerate(_sub):
        s.append(f'<text x="486" y="{246 + _j * 14}" font-size="10.5" fill="var(--ink-3)">{esc(_ln)}</text>')
    s.append('<rect x="470" y="284" width="150" height="42" rx="8" fill="var(--ink)"/>')
    s.append(f'<text x="545" y="310" font-size="12" font-weight="700" text-anchor="middle" fill="var(--paper)">A100 80GB</text>')
    s.append('<rect x="634" y="284" width="150" height="42" rx="8" fill="var(--card)" stroke="var(--rule)" stroke-width="1"/>')
    s.append(f'<text x="709" y="310" font-size="12" font-weight="700" text-anchor="middle" fill="var(--ink)">3B · 128K</text>')
    s.append(f'<text x="470" y="352" font-size="10.5" fill="var(--ink-3)">{esc(fit_lines(S["s4g"], 314, 10.5, 2)[0])}</text>')
    s.append("</svg>")
    return "".join(s)


def formula_svg(lang):
    t = T[lang]
    S = t["svg"]
    s = [f'<svg viewBox="0 0 800 420" role="img" aria-label="{esc(S["s5"])}" xmlns="http://www.w3.org/2000/svg" {FONT}>']
    s.append(f'<text x="18" y="26" font-size="14.5" font-weight="700" fill="var(--ink)">{esc(S["s5head"])}</text>')
    terms = ["2", "Layers", "KV Heads", "Head Dim", "Context", "Bytes"]
    knobs = S["knobs"]
    # 6 columns: width 118, gap 16; start x 18
    colw, gap, x0 = 118, 15, 18
    for i, term in enumerate(terms):
        x = x0 + i * (colw + gap)
        hot = i > 0
        fill = "var(--accent)" if hot else "var(--card)"
        tcol = "var(--paper)" if hot else "var(--ink)"
        s.append(f'<rect x="{x}" y="54" width="{colw}" height="44" rx="7" fill="{fill}" stroke="var(--rule)" stroke-width="1"/>')
        fs = 12.5 if i != 3 else 12.0
        s.append(f'<text x="{x + colw / 2}" y="81" font-size="{fs}" font-weight="700" text-anchor="middle" fill="{tcol}">{esc(term)}</text>')
        if i < len(terms) - 1:
            s.append(f'<text x="{x + colw + gap / 2}" y="81" font-size="13" text-anchor="middle" fill="var(--ink-3)">×</text>')
        # card below
        cy = 128
        s.append(f'<rect x="{x}" y="{cy}" width="{colw}" height="112" rx="7" fill="{"var(--paper-2)" if i > 0 else "var(--card)"}" stroke="var(--rule)" stroke-width="1"/>')
        kl = fit_lines(knobs[i], colw - 16, 10.6, 4)
        for j, ln in enumerate(kl):
            fw = "700" if i > 0 else "400"
            s.append(f'<text x="{x + 8}" y="{cy + 24 + j * 15}" font-size="10.6" font-weight="{fw}" fill="var(--ink)">{esc(ln)}</text>')
        if i == 0:
            nl = fit_lines(S["s5note"], colw - 16, 9.6, 3)
            for j, ln in enumerate(nl):
                s.append(f'<text x="{x + 8}" y="{cy + 80 + j * 13}" font-size="9.6" fill="var(--ink-3)">{esc(ln)}</text>')
        if i == 1:
            s.append(f'<rect x="{x + 12}" y="{cy + 86}" width="{colw - 24}" height="16" rx="3" fill="var(--accent-2)"/>')
            s.append(f'<text x="{x + colw / 2}" y="{cy + 98}" font-size="10" font-weight="700" text-anchor="middle" fill="var(--paper)">32 → 1</text>')
    # bottom: what is left / what is added
    s.append('<rect x="18" y="268" width="764" height="52" rx="8" fill="var(--ink)"/>')
    s.append(f'<text x="400" y="299" font-size="12.5" text-anchor="middle" fill="var(--paper)">{esc(S["s5bot"])}</text>')
    # mini bars: 36 -> 3.75
    s.append(f'<text x="18" y="352" font-size="11" fill="var(--ink-3)">{esc(S["s5bar"])}</text>')
    s.append('<rect class="mbar" x="18" y="364" width="600" height="18" rx="3" fill="var(--accent)" opacity="0.9"/>')
    s.append('<text x="628" y="378" font-size="12" font-weight="700" fill="var(--accent)">36 GiB</text>')
    s.append('<rect class="mbar" x="18" y="388" width="62.5" height="18" rx="3" fill="var(--accent)" opacity="0.9"/>')
    s.append('<text x="90" y="402" font-size="12" font-weight="700" fill="var(--accent)">3.75 GiB</text>')
    s.append("</svg>")
    return "".join(s)


def lastkv_svg(lang):
    t = T[lang]
    S = t["svg"]
    s = [f'<svg viewBox="0 0 800 470" role="img" aria-label="{esc(S["s6"])}" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" {FONT}>']
    s.append(f'<text x="18" y="26" font-size="14.5" font-weight="700" fill="var(--ink)">{esc(S["s6head"])}</text>')
    # chunk strip
    cw_, gap = 170, 14
    for i, lab in enumerate(S["chunks"]):
        x = 18 + i * (cw_ + gap)
        old = i < 2
        s.append(f'<rect class="mcell" x="{x}" y="44" width="{cw_}" height="52" rx="7" fill="{"var(--paper-2)" if old else "var(--card)"}" stroke="var(--rule)" stroke-width="1"/>')
        s.append(f'<text x="{x + 10}" y="64" font-size="10.8" font-weight="700" fill="var(--ink)">{esc(lab)}</text>')
        sub = S["chunk_old"] if old else S["chunk_recent"]
        s.append(f'<text x="{x + 10}" y="82" font-size="10.2" fill="{("var(--accent)" if old else "var(--ink-3)")}">{esc(sub)}</text>')
    # panel A transformer
    s.append(f'<text x="18" y="128" font-size="11.5" font-weight="700" fill="var(--ink)">{esc(S["s6a"])}</text>')
    s.append('<rect x="18" y="136" width="374" height="196" rx="8" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="1"/>')
    layers = [32, 31, 30, 4, 3, 2, 1]
    ys = [160 + i * 24 for i in range(7)]
    for i, l in enumerate(layers):
        y = ys[i]
        s.append(f'<rect x="36" y="{y}" width="46" height="16" rx="3" fill="var(--accent-2)" opacity="{0.9 if i < 3 else 0.55}"/>')
        s.append(f'<text x="59" y="{y + 12}" font-size="9" text-anchor="middle" fill="var(--paper)">L{l}</text>')
        s.append(f'<rect x="326" y="{y}" width="46" height="16" rx="3" fill="var(--accent-2)" opacity="{0.9 if i < 3 else 0.55}"/>')
        s.append(f'<text x="349" y="{y + 12}" font-size="9" text-anchor="middle" fill="var(--paper)">L{l}</text>')
        s.append(f'<line x1="82" y1="{y + 8}" x2="326" y2="{y + 8}" stroke="var(--ink-3)" stroke-width="1.2" opacity="0.7"/>')
        s.append(f'<circle cx="204" cy="{y + 8}" r="2.6" fill="var(--accent)"/>')
    s.append(f'<text x="36" y="342" font-size="10" fill="var(--ink-3)">{esc(S["past"])}</text>')
    s.append(f'<text x="326" y="342" font-size="10" fill="var(--ink-3)">{esc(S["now"])}</text>')
    # panel B lastkv
    s.append(f'<text x="408" y="128" font-size="11.5" font-weight="700" fill="var(--ink)">{esc(S["s6b"])}</text>')
    s.append('<rect x="408" y="136" width="374" height="196" rx="8" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="1"/>')
    s.append('<rect x="426" y="160" width="46" height="16" rx="3" fill="var(--accent)"/>')
    s.append(f'<text x="449" y="172" font-size="9" text-anchor="middle" fill="var(--paper)">L32</text>')
    for i, l in enumerate(layers):
        y = ys[i]
        s.append(f'<rect x="716" y="{y}" width="46" height="16" rx="3" fill="var(--accent-2)" opacity="{0.9 if i < 3 else 0.55}"/>')
        s.append(f'<text x="739" y="{y + 12}" font-size="9" text-anchor="middle" fill="var(--paper)">L{l}</text>')
        s.append(f'<path id="arc{i}" class="marc" pathLength="1" d="M472,168 C 560,{168 + (y - 168) * 0.35:.0f} 620,{y + 8} 716,{y + 8}" fill="none" stroke="var(--accent)" stroke-width="1.1" opacity="0.85"/>')
        s.append(f'<circle r="2.4" fill="var(--accent)" opacity="0.95"><animateMotion dur="{2.2 + i * 0.12:.2f}s" repeatCount="indefinite" begin="{i * 0.18:.2f}s"><mpath href="#arc{i}" xlink:href="#arc{i}"/></animateMotion></circle>')
    s.append(f'<text x="426" y="342" font-size="10" fill="var(--ink-3)">{esc(S["past"])}</text>')
    s.append(f'<text x="716" y="342" font-size="10" fill="var(--ink-3)">{esc(S["now"])}</text>')
    # feedback path
    s.append('<rect x="18" y="352" width="764" height="46" rx="8" fill="var(--ink)"/>')
    s.append(f'<text x="400" y="380" font-size="12" text-anchor="middle" fill="var(--paper)">{esc(S["loop"])}</text>')
    s.append(f'<text x="18" y="432" font-size="11" fill="var(--ink-3)">{esc(S["s6foot"])}</text>')
    s.append("</svg>")
    return "".join(s)


def bench_svg(lang):
    t = T[lang]
    S = t["svg"]
    rows = [
        (0, 46.21, 48.62, "46.21", "48.62"),
        (1, 36.46, 50.30, "36.46", "50.30"),
        (2, 68.4, 100.0, "68.4", "100.0"),
        (3, 16.52, 20.05, "16.52", "20.05"),
        (4, 34.2, 34.3, "34.2", "34.3"),
        (5, 80.3, 81.6, "80.3", "81.6"),
    ]
    s = [f'<svg viewBox="0 0 800 470" role="img" aria-label="{esc(S["s7"])}" xmlns="http://www.w3.org/2000/svg" {FONT}>']
    s.append(f'<text x="18" y="26" font-size="14.5" font-weight="700" fill="var(--ink)">{esc(S["s7head"])}</text>')
    # legend
    s.append('<circle cx="502" cy="21" r="4" fill="var(--ink-3)"/>')
    s.append(f'<text x="512" y="25" font-size="10.5" fill="var(--ink-3)">{esc(S["s7legend1"])}</text>')
    s.append('<circle cx="596" cy="21" r="4" fill="var(--accent)"/>')
    s.append(f'<text x="606" y="25" font-size="10.5" fill="var(--ink-3)">{esc(S["s7legend2"])}</text>')
    x0, bw_max = 176, 500.0
    y = 56
    for idx, a, b, alab, blab in rows:
        if idx in (0, 3, 5):
            gi = {0: 0, 3: 1, 5: 2}[idx]
            s.append(f'<text x="18" y="{y + 4}" font-size="10.5" font-weight="700" fill="var(--accent)">{esc(S["s7groups"][gi])}</text>')
            y += 20
        s.append(f'<text x="18" y="{y + 20}" font-size="11.5" fill="var(--ink)">{esc(S["s7rows"][idx])}</text>')
        wa = max(2.0, a / 100.0 * bw_max)
        wb = max(2.0, b / 100.0 * bw_max)
        s.append(f'<rect x="{x0}" y="{y + 4}" width="{bw_max:.0f}" height="14" rx="3" fill="var(--card)" stroke="var(--rule)" stroke-width="0.8"/>')
        s.append(f'<rect class="mbar" x="{x0}" y="{y + 4}" width="{wa:.1f}" height="14" rx="3" fill="var(--ink-3)" opacity="0.75"/>')
        s.append(f'<text x="{x0 + wa + 6:.1f}" y="{y + 15}" font-size="10.5" {MONO} fill="var(--ink-3)">{alab}</text>')
        s.append(f'<rect x="{x0}" y="{y + 22}" width="{bw_max:.0f}" height="14" rx="3" fill="var(--card)" stroke="var(--rule)" stroke-width="0.8"/>')
        s.append(f'<rect class="mbar" x="{x0}" y="{y + 22}" width="{wb:.1f}" height="14" rx="3" fill="var(--accent)"/>')
        s.append(f'<text x="{x0 + wb + 6:.1f}" y="{y + 33}" font-size="10.5" {MONO} fill="var(--accent)">{blab}</text>')
        y += 52
    s.append(f'<text x="18" y="{y + 12}" font-size="10" fill="var(--ink-3)">{esc(S["s7foot"])}</text>')
    s.append("</svg>")
    return "".join(s)


def cost_svg(lang):
    t = T[lang]
    S = t["svg"]
    rows = [(760, 2.91, 3.28, "+12.7%"), (1500, 4.31, 4.89, "+13.5%"), (3000, 7.12, 7.81, "+9.7%")]
    s = [f'<svg viewBox="0 0 800 380" role="img" aria-label="{esc(S["s8"])}" xmlns="http://www.w3.org/2000/svg" {FONT}>']
    s.append(f'<text x="18" y="26" font-size="14.5" font-weight="700" fill="var(--ink)">{esc(S["s8head"])}</text>')
    s.append(f'<text x="18" y="52" font-size="11" fill="var(--ink-3)">{esc(S["s8a"])}</text>')
    x0, wmax = 86, 220.0
    scale = wmax / 7.81
    for i, (m, a, b, pct) in enumerate(rows):
        y = 70 + i * 74
        s.append(f'<text x="18" y="{y + 12}" font-size="11" font-weight="700" fill="var(--ink)">{esc(S["s8rows"][i])}</text>')
        s.append(f'<rect class="mbar" x="{x0}" y="{y}" width="{a * scale:.1f}" height="16" rx="3" fill="var(--ink-3)" opacity="0.75"/>')
        s.append(f'<text x="{x0 + a * scale + 6:.1f}" y="{y + 12}" font-size="10.5" {MONO} fill="var(--ink-3)">{a:.2f}</text>')
        s.append(f'<rect class="mbar" x="{x0}" y="{y + 20}" width="{b * scale:.1f}" height="16" rx="3" fill="var(--accent)"/>')
        s.append(f'<text x="{x0 + b * scale + 6:.1f}" y="{y + 32}" font-size="10.5" {MONO} fill="var(--accent)">{b:.2f}</text>')
        s.append(f'<text x="{x0 + wmax + 54:.1f}" y="{y + 24}" font-size="11.5" font-weight="700" fill="var(--accent-2)">{pct}</text>')
    # right: what remains
    s.append(f'<text x="440" y="52" font-size="11" fill="var(--ink-3)">{esc(S["s8b"])}</text>')
    for i, txt in enumerate(S["s8left"]):
        y = 68 + i * 58
        s.append(f'<rect x="440" y="{y}" width="342" height="46" rx="7" fill="{"var(--paper-2)" if i % 2 == 0 else "var(--card)"}" stroke="var(--rule)" stroke-width="1"/>')
        s.append(f'<text x="456" y="{y + 28}" font-size="11.5" font-weight="700" fill="var(--ink)">{esc(txt)}</text>')
    s.append(f'<text x="18" y="330" font-size="10.5" fill="var(--ink-3)">{esc(S["s8bar"])}</text>')
    s.append('<rect x="18" y="340" width="300" height="14" rx="3" fill="var(--ink-3)" opacity="0.75"/>')
    s.append(f'<text x="326" y="351" font-size="10.5" fill="var(--ink-3)">Transformer</text>')
    s.append('<rect x="430" y="340" width="300" height="14" rx="3" fill="var(--accent)"/>')
    s.append(f'<text x="738" y="351" font-size="10.5" fill="var(--ink-3)">LastKV</text>')
    s.append("</svg>")
    return "".join(s)


def hbm_svg(lang):
    t = T[lang]
    S = t["svg"]
    s = [f'<svg viewBox="0 0 800 300" role="img" aria-label="{esc(S["s9"])}" xmlns="http://www.w3.org/2000/svg" {FONT}>']
    s.append(f'<text x="18" y="26" font-size="14.5" font-weight="700" fill="var(--ink)">{esc(S["s9head"])}</text>')
    # left: Jevons board
    s.append(f'<text x="18" y="56" font-size="11" fill="var(--ink-3)">{esc(S["s9a"])}</text>')
    for i in range(10):
        s.append(f'<rect class="mcell" x="{18 + i * 20}" y="64" width="14" height="14" rx="2" fill="var(--accent)"/>')
    s.append(f'<text x="18" y="108" font-size="11" fill="var(--ink-3)">{esc(S["s9b"])}</text>')
    for g in range(10):
        gx = 18 + g * 20
        for r in range(4):
            s.append(f'<rect class="mcell" x="{gx}" y="{118 + r * 14}" width="12" height="10" rx="2" fill="var(--accent-2)" opacity="0.85"/>')
    s.append('<rect x="18" y="184" width="330" height="38" rx="7" fill="var(--ink)"/>')
    s.append(f'<text x="183" y="208" font-size="11.5" text-anchor="middle" fill="var(--paper)">{esc(S["s9c"])}</text>')
    # right: hierarchy
    for j, ln in enumerate(fit_lines(S["s9g"], 372, 10.5, 2)):
        s.append(f'<text x="390" y="{52 + j * 14}" font-size="10.5" fill="var(--ink-3)">{esc(ln)}</text>')
    box = [("HBM", "var(--accent)"), (S["s9e"], "var(--ink)"), (S["s9f"], "var(--accent-2)")]
    for i, (lab, fill) in enumerate(box):
        x = 390 + i * 130
        for j in range(4):
            s.append(f'<rect class="mcell" x="{x}" y="{118 - j * 15}" width="112" height="11" rx="2" fill="{fill}" opacity="{0.9 - j * 0.16:.2f}"/>')
        s.append(f'<text x="{x + 56}" y="138" font-size="10.8" font-weight="700" text-anchor="middle" fill="var(--ink)">{esc(lab)}</text>')
        if i < 2:
            s.append(f'<line x1="{x + 114}" y1="112" x2="{x + 128}" y2="112" stroke="var(--ink-3)" stroke-width="1.2"/>')
    s.append('<rect x="390" y="160" width="372" height="40" rx="7" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="1"/>')
    s.append(f'<text x="576" y="185" font-size="11" text-anchor="middle" fill="var(--ink)">{esc(S["s9h"])}</text>')
    s.append(f'<text x="18" y="258" font-size="10.5" fill="var(--ink-3)">{esc(S["s9foot"])}</text>')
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
    """shots + verdict strings from out/breakdown.json, with per-lang fallbacks."""
    shots = BD.get("shots") or []
    summary = BD.get("summary") or {}
    dur = [sh.get("duration") or 0 for sh in shots]
    if shots and dur:
        mean = sum(dur) / len(dur)
        longest = max(dur)
        shots_txt = {
            "ko": f"{len(shots)}컷 · 평균 {mean:.1f}초 · 최장 {longest:.1f}초",
            "en": f"{len(shots)} cuts · mean {mean:.1f}s · longest {longest:.1f}s",
            "zh": f"{len(shots)} 个镜头 · 平均 {mean:.1f} 秒 · 最长 {longest:.1f} 秒",
            "ja": f"{len(shots)} カット · 平均 {mean:.1f} 秒 · 最長 {longest:.1f} 秒",
        }[lang]
    else:
        shots_txt = {
            "ko": "자동 분해 미완료", "en": "automatic breakdown not completed",
            "zh": "自动分解未完成", "ja": "自動分解は未完了",
        }[lang]
    verdict = str(summary.get("verdict") or "").strip()
    if verdict:
        # keep the leading sentence only, strip the long caveat tail
        v = verdict.split(";")[0].strip()
        v = v[:120]
    else:
        v = {"ko": "분류 미완료", "en": "not classified", "zh": "未分类", "ja": "未分類"}[lang]
    conf = summary.get("confidence")
    if conf is not None:
        v = v + f" · conf {conf}"
    return shots_txt, v


def page(lang):
    t = T[lang]
    S = t["svg"]
    pre = "" if lang == "ko" else "../"
    url = f"https://{OWNER}.github.io/{SLUG}/"
    lang_href = {"ko": "", "en": "en/", "zh": "zh/", "ja": "ja/"}
    toc_label = {"ko": "목차", "en": "INDEX", "zh": "目录", "ja": "目次"}[lang]
    heads = {"ko": ["항목", "측정값", "도구"], "en": ["Item", "Measured", "Tool"],
             "zh": ["项目", "实测", "工具"], "ja": ["項目", "実測", "手段"]}[lang]
    shots_txt, verdict_txt = breakdown_cells(lang)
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
                  ["s1", "s2", "s3", "s4", "s5", "s6", "s7", "s8", "s9", "s10"], t["toc"])) + "</aside>",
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
    h.append("<table><thead><tr>" + "".join(f"<th>{esc(x)}</th>" for x in heads) + "</tr></thead><tbody>")
    for a, b, c in t["s2_rows"]:
        b = b.replace("{SHOTS}", shots_txt).replace("{VERDICT}", verdict_txt)
        h.append(f'<tr><td>{esc(a)}</td><td>{esc(b)}</td><td class="small">{esc(c)}</td></tr>')
    h.append("</tbody></table>")
    h.append(f'<p class="small">{esc(t["s2_note"])}</p>')
    h.append("</section>")

    # 03
    h.append('<section id="s3">')
    h.append(f'<h2><span class="num">03</span>{esc(t["s3_t"])}</h2>')
    for p in t["s3_p"]:
        h.append(f"<p>{esc(p)}</p>")
    h.append(f'<div class="chartwrap">{acts_svg(lang)}</div>')
    h.append(f'<p class="note">{esc(t["s3_cap"])}</p>')
    h.append(f'<p class="note">{esc(t["s3_note"])}</p>')
    h.append("</section>")

    # 04
    h.append('<section id="s4">')
    h.append(f'<h2><span class="num">04</span>{esc(t["s4_t"])}</h2>')
    for p in t["s4_p"]:
        h.append(f"<p>{esc(p)}</p>")
    h.append(f'<div class="chartwrap">{memory_svg(lang)}</div>')
    h.append(f'<p class="note">{esc(t["s4_cap"])}</p>')
    h.append(f'<div class="scene" data-scene="kv"><script type="application/json">{scene_json(lang, "kv")}</script></div>')
    h.append("</section>")

    # 05
    h.append('<section id="s5">')
    h.append(f'<h2><span class="num">05</span>{esc(t["s5_t"])}</h2>')
    for p in t["s5_p"]:
        h.append(f"<p>{esc(p)}</p>")
    h.append(f'<div class="chartwrap">{formula_svg(lang)}</div>')
    h.append(f'<p class="note">{esc(t["s5_cap"])}</p>')
    h.append(f'<p class="note">{esc(t["s5_note"])}</p>')
    h.append("</section>")

    # 06
    h.append('<section id="s6">')
    h.append(f'<h2><span class="num">06</span>{esc(t["s6_t"])}</h2>')
    for p in t["s6_p"]:
        h.append(f"<p>{esc(p)}</p>")
    h.append(f'<div class="chartwrap">{lastkv_svg(lang)}</div>')
    h.append(f'<p class="note">{esc(t["s6_cap"])}</p>')
    h.append(f'<p class="note">{esc(t["s6_note"])}</p>')
    h.append(f'<div class="scene" data-scene="lastkv"><script type="application/json">{scene_json(lang, "lastkv")}</script></div>')
    h.append("</section>")

    # 07
    h.append('<section id="s7">')
    h.append(f'<h2><span class="num">07</span>{esc(t["s7_t"])}</h2>')
    for p in t["s7_p"]:
        h.append(f"<p>{esc(p)}</p>")
    h.append(f'<div class="chartwrap">{bench_svg(lang)}</div>')
    h.append(f'<p class="note">{esc(t["s7_cap"])}</p>')
    h.append(f'<p class="note">{esc(t["s7_note"])}</p>')
    h.append("</section>")

    # 08
    h.append('<section id="s8">')
    h.append(f'<h2><span class="num">08</span>{esc(t["s8_t"])}</h2>')
    for p in t["s8_p"]:
        h.append(f"<p>{esc(p)}</p>")
    h.append(f'<div class="chartwrap">{cost_svg(lang)}</div>')
    h.append(f'<p class="note">{esc(t["s8_cap"])}</p>')
    h.append(f'<p class="note">{esc(t["s8_note"])}</p>')
    h.append("</section>")

    # 09
    h.append('<section id="s9">')
    h.append(f'<h2><span class="num">09</span>{esc(t["s9_t"])}</h2>')
    for p in t["s9_p"]:
        h.append(f"<p>{esc(p)}</p>")
    h.append(f'<div class="chartwrap">{hbm_svg(lang)}</div>')
    h.append(f'<p class="note">{esc(t["s9_cap"])}</p>')
    h.append(f'<p class="note">{esc(t["s9_note"])}</p>')
    h.append("</section>")

    # 10
    h.append('<section id="s10">')
    h.append(f'<h2><span class="num">10</span>{esc(t["s10_t"])}</h2>')
    h.append("<dl>")
    for k, v in t["s10_items"]:
        h.append(f"<dt><b>{esc(k)}</b></dt><dd>{v.format(u=SRC_URL)}</dd>")
    h.append("</dl>")
    h.append(f'<p class="note">{esc(t["s10_note"])}</p>')
    h.append("</section>")

    h += ["</main></div></div>",
          "<footer><div class='wrap'>",
          f'<div><span>{esc(t["foot_left"])}</span>: '
          f'<a href="{SRC_URL}" target="_blank" rel="noopener">YouTube · 안될공학</a><br>'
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
