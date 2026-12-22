#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the 4-locale teardown page for 「FP16 · FP8 · FP4 — 同一张 5090」 (阿悟学徒, 视频号).

All visuals are inline SVG drawn here (no video frames, no photos, no people).
Run: python3 scripts/build.py
"""
import html, re, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SLUG = "fp-precision-explained"
OWNER = "dogebi"
DATE = "2026.12.22"
SRC_URL = "https://weixin.qq.com/sph/Apy7HZ131m"

LANGS = ["ko", "en", "zh", "ja"]
T = {}

T["ko"] = dict(
    title="FP16 · FP8 · FP4 — 같은 5090, 4배 차이 (영상 해부)",
    kicker="영상 해부 노트 · 阿悟学徒 (视频号) · 2026.12.21",
    h1a="같은 5090,", h1b="정밀도만 바꿨는데", h1em="4배 차이",
    lede="FP16 419 → FP8 838 → FP4 1676 (초당 1조 회). 카드는 그대로다. 4분 54초 중국어 설명 영상의 주장을 화면 수치와 자막 142줄로 다시 세웠다 — 비트 수, 원주율 반올림, 희소(sparsity), BF16, VRAM, 그리고 5090 vs 4090 비교 규칙까지.",
    mt_src_l="원본", mt_src="阿悟学徒 (WeChat 视频号)<br>「同一张 5090，FP16→FP4 算力翻 4 倍」",
    mt_pub_l="게시 · 길이", mt_pub="2026.12.21 08:00 · 4분 54초 (1280×720, 24fps · 8.24MB)",
    mt_who_l="인용한 출처", mt_who="NVIDIA《RTX Blackwell GPU 架构》백서 부록 A (영상 화면 표기)<br>원주율 값은 형식 규칙으로 직접 계산했다고 작성자가 명시",
    toc_title="목차",
    toc=[("s1", "한 줄 결론"), ("s2", "같은 5090, 4배"), ("s3", "FP 뒤 숫자 = 비트 수"),
         ("s4", "원주율로 보는 정밀도"), ("s5", "왜 굵으면 빠른가"),
         ("s6", "공식 3352의 정체"), ("s7", "BF16 vs FP16"),
         ("s8", "어느 칸을 볼까 + VRAM"), ("s9", "5090 vs 4090"),
         ("s10", "해석 주의"), ("anatom", "영상 해부"), ("script", "자막 원문"), ("refs", "출처")],
    s1_t="한 줄 결론",
    s1_p1="영상은 ‘같은 카드에서 FP 뒤 숫자만 바꾸면 왜 4배 빨라지는가’를 다섯 축으로 설명한다. ① 비트 수 ② 반올림 오차 ③ 같은 회로에 더 많이 넣기 ④ 공식 수치에 섞인 희소(sparsity) ⑤ 어느 칸을 봐야 하는가.",
    s1_p2="마지막에 비교 규칙 하나로 수렴한다 — “어느 정밀도인가, 희소가 붙었는가”를 먼저 묻고 같은 칸끼리 보라. 그렇게 FP8로 맞추면 5090 838 vs 4090 660, 차이는 약 27%다.",
    kpis=[("4:54", "길이 · 293.75초"), ("9", "자동 검출 샷 · 평균 32.6초"),
          ("142", "화면 자막(버닝) 줄"), ("+27%", "FP8 같은 칸 비교 시 5090 vs 4090")],
    s1_note="수치는 영상 화면과 자막에서 읽었다. 백서 수치는 영상이 인용한 값이고, 백서 원문과의 대조는 하지 않았다.",
    chap_h="영상 구간 (정리자 재구성 — 원본에 챕터 없음)",
    s2_t="같은 5090, 4배",
    s2_p1="첫 화면은 CRT 모니터에 계단 그래프를 띄운다. RTX 5090 — FP16 419, FP8 838, FP4 1676. 단위는 万亿次/秒, 즉 초당 1조 회(TFLOPS)다. 카드는 그대로, 숫자만 바꿨다.",
    s2_p2="그 위에 공식 스펙의 3352가 점선으로 한 칸 더 얹힌다. 1676에서 한 번 더 2배 — 영상은 그 2배가 희소(sparsity)에서 온다고 말한다.",
    s3_t="FP 뒤 숫자 = 전체 비트 수",
    s3_p1="FP 뒤 숫자는 그 수를 담는 비트 수다. FP16=16비트, FP8=8비트, FP4=4비트. 소수점 아래 자릿수가 아니다 — 영상은 3.1415926535897932를 띄우고 “소수점 아래 16자리가 아니다”라고 못 박는다.",
    s3_p2="16비트 안에 부호 1비트, 지수 5비트(수의 크기), 가수 10비트(얼마나 촘촘한가)가 전부 들어간다. 8비트·4비트는 그 접시가 더 작다.",
    s4_t="원주율로 보는 정밀도",
    s4_p1="같은 3.14159를 넣으면 이렇게 돌아온다: FP32 3.1415927 (거의 그대로) · FP16 3.140625 (앞 세 자리만 맞음) · FP8 3.25 · FP4 3.",
    s4_p2="3.140625의 뒤 0625는 오류가 아니라 표현 가능한 위치의 모양이다. FP16이 3 근처에서 만들 수 있는 값은 약 0.002 간격 — 3.1387 · 3.1406 · 3.1426 — 이고, 3.14159는 그 사이에 떨어져 가까운 쪽으로 옮겨진다.",
    s4_p3="FP4는 0 · 0.5 · 1 · 1.5 · 2 · 3 · 4 · 6. 3 다음이 바로 4다. “정밀도”란 넣었다가 꺼냈을 때 얼마나 닮아 있느냐는 뜻이다.",
    s4_note="검산: 16비트의 3 부근 간격은 2⁻⁹ = 0.001953… 로 영상의 ‘약 0.002’와 맞는다. 3.140625 ± 0.001953 → 3.1387 / 3.1426.",
    s5_t="왜 굵게 기억하면 빠른가",
    s5_p1="회로 한 벌에 들어가는 수가 두 배가 되기 때문이다. 16비트씩 넣으면 4개, 8비트면 8개, 4비트면 16개. 같은 회로·같은 면적·같은 전력에서 처리량만 2배씩 오른다.",
    s6_t="공식 3352의 정체",
    s6_p1="백서 부록 A의 계단(419 / 838 / 1676)은 희소 없음 기준이다. 공식 스펙의 3352는 FP4 1676에 희소 2배를 얹은 값. 영상은 419 대비 8배를 이렇게 분해한다 — 비트 절감 4배 × 희소 2배.",
    s6_p2="희소는 공짜가 아니다. 모델 안에 0이 절반쯤 있을 때만 쓸 수 있어서, 평소 추론에서는 거의 못 받는다고 영상은 말한다.",
    s7_t="BF16 vs FP16",
    s7_p1="둘 다 16비트, 다른 건 배분이다. FP16 = 부호 1 · 지수 5 · 가수 10 → 정밀하지만 최댓값이 65504, 넘으면 무한대가 되어 그 스텝 계산이 통째로 날아간다.",
    s7_p2="BF16 = 부호 1 · 지수 8 · 가수 7 → 뭉툭하지만 최댓값이 약 3.4×10³⁸. 영상은 이를 ‘구글의 배분’이라고 소개한다. 그래서 대규모 학습은 BF16을 쓴다.",
    s7_p3="5090에서는 둘의 텐서 처리량이 같다 — 화면 표기: RTX 5090: FP16 = BF16 = 209.5万亿次/秒 (백서, 같은 FP32 누산 기준).",
    s7_note="<b>연결되지 않는 두 숫자.</b> 02장의 FP16 419와 여기의 209.5는 같은 카드의 FP16 값이다(419 = 209.5×2). 영상은 두 값을 각각 제시할 뿐 관계를 설명하지 않는다 — 해석 주의 표 참조.",
    s8_t="어느 칸을 볼까 + VRAM",
    s8_p1="학습이면 BF16, 추론·대화면 FP8·FP4. 여기에 VRAM이 붙는다. 320억 파라미터 모델은 FP16으로 64GB, FP4로 16GB. 5090은 32GB라 FP16으로는 못 넣고 FP4로는 들어간다.",
    s8_p2="영상은 “이 계산은 모델 자체만 센 것”이라고 명시한다 — 대화할 때는 여유분이 더 필요하다. 그리고 4090 백서의 FP4 칸은 “미지원”으로 적혀 있다.",
    s9_t="5090 vs 4090 — 어떤 칸에서 비교했나",
    s9_p1="공식 숫자를 나란히 두면 5090 3352 vs 4090 1321 — 약 2.5배. 그러나 5090은 FP4+희소, 4090은 FP8+희소다. 다른 수를 비교한 것이다.",
    s9_p2="FP8(희소 없음)으로 맞추면 5090 838 vs 4090 660. 차이는 약 27%다. 영상의 결론은 규칙 하나 — “이건 어느 정밀도인가, 희소가 붙었나”, 그리고 같은 칸끼리 비교.",
    s9_note="검산: 838 ÷ 660 = 1.2697 (+27.0%) · 3352 ÷ 1321 = 2.537 (약 2.5배).",
    s10_t="해석 주의 — 측정·인용·미확인",
    s10_th=["항목", "영상에서 본 것", "확인·비고"],
    s10_rows=[
        ("FP16 = 419 vs 209.5", "도입 그래프 419 · BF16 구간 카드 209.5 (FP32 누산)", "같은 카드의 FP16 값이 두 개 다 나온다(419 = 209.5×2). 영상이 둘의 관계를 설명하지 않음. 백서 원문 미대조."),
        ("3352의 근거", "화면에 ‘RTX 5090 · 白皮书附录 A · 每秒能算多少万亿次（不算稀疏）’ 표기", "백서 원문은 확인하지 않았고, 영상 인용값만 옮김."),
        ("4090 FP4", "4090 백서 FP4 칸이 ‘不支持’", "세대 차이. 영상 서술 그대로."),
        ("32B 모델 64GB / 16GB", "FP16 64GB · FP4 16GB (32GB 카드와 비교)", "가중치만 계산(영상 자체 명시). 32B×2B=64GB, 32B×0.5B=16GB — 계산 일치."),
        ("샷 자동 분류", "9샷 · 코드 98% + AI 1% + 3D 0.1% (신뢰도 0.91)", "실제 편집은 CRT 3D 렌더 · 모션그래픽 · 우주/AI 배경 · 3D 몽키 엔딩의 혼합. 자동 분류는 참고용."),
        ("자막 OCR", "142줄 자동 인식", "OCR 오인식 예: 「一张卡」→「-张卡」, 화면 라벨(3.14…, 838)이 자막 줄로 섞임."),
        ("오디오", "음성 있음 · 음악 없음 · 효과음 후보 95개", "효과음은 저신뢰 후보(음성 사이 과도 신호)."),
        ("엔딩 마스코트", "3D 원숭이 캐릭터 + 关注·点赞·评论", "인물/캐릭터 그림은 페이지에 넣지 않았다(초상권). 텍스트로만 기록."),
    ],
    anatom_t="영상 해부",
    anatom_p="다운로드한 파일을 직접 측정한 값. 구간 목록은 자막 타임스탬프로 재구성했다(원본에 챕터 없음).",
    m_th=["측정 항목", "값", "방법·비고"],
    m_rows=[
        ("길이", "293.75초 (4:54)", "컨테이너 메타데이터"),
        ("해상도 · 프레임레이트", "1280×720 · 24fps · 235 kbps", "리졸버 ‘高清’ 라벨과 별개로 ffprobe 실측"),
        ("파일 크기", "8.24MB (8,639,253 bytes)", "CDN 재개 다운로드 후 크기 일치"),
        ("샷", "9개 · 평균 32.6초 · 컷 4 / 디졸브 4 / 시작 1", "자동 분해"),
        ("화면 유형 (자동 추정)", "코드/템플릿 98.5% · AI 1.4% · 3D 0.1%", "픽셀 통계 추정 — 실제는 모션그래픽+3D 혼합"),
        ("오버레이", "자막 · 花字 1 · 라벨 2", "패키징 분석"),
        ("음성 · 음악", "음성 있음 · 음악 없음 · 무음 4.2% · RMS −16.0 dBFS", "오디오 분석"),
        ("효과음 후보", "95개 · 저신뢰", "음성 사이 과도 신호"),
        ("자막", "142줄 (화면에 버닝된 중국어 자막, OCR)", "패키징 OCR 타임라인"),
        ("캡션 트랙", "없음 (视频号에는 자막 파일이 없다)", "플랫폼 특성"),
    ],
    script_t="화면 자막 원문",
    script_p="영상에 버닝된 중국어 자막을 OCR 타임라인 순서로 문단화한 원문이다. 자동 인식이라 오인식이 있고, 화면 라벨 문구가 섞여 있다.",
    script_sum="자막 펼치기",
    refs_t="출처와 권리",
    refs_p="원본 영상은 阿悟学徒의 것이다. 이 페이지는 영상의 주장·수치·화면 구성을 인용해 재구성한 해설이며, 영상 파일이나 프레임 캡처, 인물·캐릭터 이미지는 싣지 않았다. 모든 그림은 SVG로 다시 그렸다. 권리자가 원하면 내리겠다.",
    refs_li=["원본 — 阿悟学徒, WeChat 视频号 (2026-12-21 08:00, 4:54)",
             "원본 설명 — “出处：英伟达《RTX Blackwell GPU 架构》白皮书附录 A（5090、4090 的算力数字）”",
             "원본 해시태그 — #AI #显卡 #RTX5090 #大模型 #AI科普",
             "자막 — 화면 버닝 자막 OCR 142줄"],
    footer_l="원본 영상", footer_c="영상 해부 · 정리: dogebi", footer_n="수치는 다운로드 파일과 자막 OCR에서 측정. 백서 원문 대조는 하지 않았다.",
    cand="인용 시 출처를 남겨 주세요.",
    cap_step="RTX 5090의 계단 그래프를 SVG로 다시 그림. 화면 문구 ‘不算稀疏’ 표기와 점선 3352(희소)까지 옮겼다.",
    cap_bits="비트 배치를 SVG로 다시 그림. 부호 1 · 지수 5 · 가수 10.",
    cap_pi="원주율 비교 4행을 표 형태 SVG로 다시 그림.",
    cap_line="3 근처의 FP16 격자와 3.14159의 위치, 그리고 FP4의 값 목록.",
    cap_pack="회로 한 벌에 들어가는 수 개수 비교(같은 16비트 폭).",
    cap_eight="419 → 1676 → 3352의 배수 분해.",
    cap_bf16="FP16·BF16의 비트 배분과 표현 범위.",
    cap_mem="320억 파라미터 모델의 가중치 크기와 5090 32GB의 관계.",
    cap_cmp="공식 숫자 비교와 같은 칸(FP8) 비교.",
    # svg labels
    svg=dict(
        dense="희소 없음", official_lbl="공식 스펙", tflops="万亿次/秒",
        bits_l=["부호 1", "지수 5", "가수 10"], sign="부호", exp="지수", man="가수",
        pi_head="같은 3.14159를 저장하면", pi_rows=[("FP32", "3.1415927", "거의 그대로"),
                                                   ("FP16", "3.140625", "앞 세 자리만 맞음"),
                                                   ("FP8", "3.25", ""), ("FP4", "3", "")],
        pi_src="들어간 값: 3.14159",
        line_head="FP16이 3 근처에서 만들 수 있는 값", line_gap="약 0.002", line_pi="3.14159 → 3.1406로 이동",
        fp4_head="FP4가 만들 수 있는 값 (양수)", fp4_note="3 다음은 바로 4",
        pack_l=["FP16 · 4개", "FP8 · 8개", "FP4 · 16개"], pack_note="같은 회로 · 같은 면적",
        eight_l=["비트 절감 ×4", "희소 ×2"], eight_n=["419 · FP16", "1676 · FP4", "3352 · FP4 + 희소"],
        bf16_legend=["부호", "지수", "가수"], range_fp16="FP16 최대 65504", range_bf16="BF16 최대 약 3.4×10³⁸",
        bf16_note="5090: FP16 = BF16 = 209.5 (백서, 같은 FP32 누산)",
        mem_l="320억 파라미터 모델", vram_l="5090 VRAM 32GB", mem_ok="들어감", mem_no="안 들어감",
        cmp_a=["RTX 5090", "3352", "공식: FP4 + 희소"], cmp_b=["RTX 4090", "1321", "공식: FP8 + 희소"],
        cmp_note="보기엔 2.5배 — 다른 칸", cmp2_a=["RTX 5090", "838", "FP8, 희소 없음"], cmp2_b=["RTX 4090", "660", "FP8, 희소 없음"],
        cmp2_note="같은 칸 비교: 약 +27%",
    ),
)

T["en"] = dict(
    title="FP16 · FP8 · FP4 — one RTX 5090, 4× the throughput (teardown)",
    kicker="Video teardown notes · 阿悟学徒 (WeChat Channels) · 2026-12-21",
    h1a="One RTX 5090,", h1b="change only the precision", h1em="4× the throughput",
    lede="FP16 419 → FP8 838 → FP4 1676 trillion ops per second. The card never changes. This is the 4:54 Chinese explainer, rebuilt from its on-screen numbers and 142 subtitle lines — bits, π rounding, sparsity, BF16, VRAM, and the rule for comparing two cards.",
    mt_src_l="Source", mt_src="阿悟学徒 (WeChat Channels / 视频号)<br>“同一张 5090，FP16→FP4 算力翻 4 倍”",
    mt_pub_l="Published · length", mt_pub="2026-12-21 08:00 · 4:54 (1280×720, 24 fps · 8.24 MB)",
    mt_who_l="Cited inside", mt_who="NVIDIA RTX Blackwell GPU Architecture whitepaper, appendix A (as shown on screen)<br>π values computed from the format rules, per the author's description",
    toc_title="Contents",
    toc=[("s1", "One-line verdict"), ("s2", "One card, 4×"), ("s3", "The number after FP = bits"),
         ("s4", "Precision via π"), ("s5", "Why coarser is faster"),
         ("s6", "Where 3352 comes from"), ("s7", "BF16 vs FP16"),
         ("s8", "Which column + VRAM"), ("s9", "5090 vs 4090"),
         ("s10", "Reading notes"), ("anatom", "Anatomy"), ("script", "Subtitles"), ("refs", "Sources")],
    s1_t="One-line verdict",
    s1_p1="The video answers one question — why does changing only the number after FP make the same card 4× faster — along five axes: bits, rounding, packing more numbers into the same circuit, sparsity mixed into the official figure, and which column to read.",
    s1_p2="It lands on one rule: ask “which precision, and does it include sparsity?”, then compare within the same column. Line the two cards up on FP8 and you get 5090 838 vs 4090 660 — about 27%.",
    kpis=[("4:54", "runtime · 293.75 s"), ("9", "auto shots · 32.6 s avg"),
          ("142", "burned-in subtitle lines"), ("+27%", "5090 vs 4090 in the FP8 column")],
    s1_note="Figures are read off the video's screen and subtitles. Whitepaper numbers are the video's own quotation; the whitepaper itself was not checked.",
    chap_h="Chapters (analyst reconstruction — the source video has none)",
    s2_t="One card, 4×",
    s2_p1="The opening frame is a CRT monitor drawing a step chart: RTX 5090 — FP16 419, FP8 838, FP4 1676, in 万亿次/秒 (trillion ops per second). The card is unchanged; only the number moved.",
    s2_p2="One more step is added as a dashed line: the official 3352. Another ×2 on top of 1676 — and the video says that extra ×2 is sparsity.",
    s3_t="The number after FP is the total bit count",
    s3_p1="FP16 means 16 bits, FP8 eight, FP4 four — not “digits after the decimal point”. The video puts 3.1415926535897932 on screen and states it again: it is not 16 decimal places.",
    s3_p2="Inside those 16 bits sit sign (1), exponent (5, how big), and mantissa (10, how fine). FP8 and FP4 get a much smaller plate.",
    s4_t="Precision, shown with π",
    s4_p1="Store the same 3.14159 and you get back: FP32 3.1415927 (almost exact) · FP16 3.140625 (first three digits right) · FP8 3.25 · FP4 3.",
    s4_p2="That 0625 tail is not an error — it is the shape of the representable grid. Near 3, FP16 can only land on values about 0.002 apart (3.1387 · 3.1406 · 3.1426); 3.14159 falls between them and is moved to the nearest.",
    s4_p3="FP4 has 0 · 0.5 · 1 · 1.5 · 2 · 3 · 4 · 6 — the next value after 3 is 4. “Precision” means how much a number still looks like itself after a round trip.",
    s4_note="Check: the FP16 spacing near 3 is 2⁻⁹ = 0.001953, which matches the video's “about 0.002”; 3.140625 ± 0.001953 → 3.1387 / 3.1426.",
    s5_t="Why coarser is faster",
    s5_p1="Because twice as many numbers fit into one circuit. At 16 bits you pack 4, at 8 bits 8, at 4 bits 16 — same circuit, same area, same power, throughput doubles each step.",
    s6_t="Where the official 3352 comes from",
    s6_p1="The appendix-A ladder (419 / 838 / 1676) excludes sparsity. The official 3352 is FP4's 1676 with 2× sparsity on top. The video decomposes the 8× over 419 as 4× from fewer bits times 2× from sparsity.",
    s6_p2="Sparsity is not free: it only applies when about half the weights are zero, so ordinary inference rarely gets it, the video says.",
    s7_t="BF16 vs FP16",
    s7_p1="Both are 16 bits; the difference is the split. FP16 = sign 1 · exponent 5 · mantissa 10 → fine, but the maximum is 65504 and anything larger becomes infinity, throwing the whole training step away.",
    s7_p2="BF16 = sign 1 · exponent 8 · mantissa 7 → blunt, but the maximum is about 3.4×10³⁸. The video calls this “Google's split”, and says large-scale training therefore uses BF16.",
    s7_p3="On the 5090 both have the same tensor throughput — on screen: RTX 5090: FP16 = BF16 = 209.5 万亿次/秒 (whitepaper, both with FP32 accumulation).",
    s7_note="<b>Two numbers that are never joined up.</b> FP16 419 in section 02 and 209.5 here are both the 5090's FP16 figure (419 = 209.5×2). The video presents them separately without reconciling them — see the reading notes.",
    s8_t="Which column to read + VRAM",
    s8_p1="Training: read BF16. Inference and chat: FP8 / FP4. Then VRAM: a 32-billion-parameter model is 64 GB in FP16 and 16 GB in FP4 — the 5090's 32 GB cannot hold the first and does hold the second.",
    s8_p2="The video notes the arithmetic covers the weights only — chat needs headroom on top. And the RTX 4090 whitepaper lists FP4 as “not supported”.",
    s9_t="5090 vs 4090 — which column did you compare?",
    s9_p1="Side by side the official numbers read 5090 3352 vs 4090 1321 — about 2.5×. But 5090 is FP4 + sparsity while 4090 is FP8 + sparsity: different quantities.",
    s9_p2="Line both up on FP8 (no sparsity) and it is 5090 838 vs 4090 660 — about 27%. The video's rule: ask which precision and whether sparsity is included, then compare like for like.",
    s9_note="Check: 838 ÷ 660 = 1.2697 (+27.0%) · 3352 ÷ 1321 = 2.537 (≈2.5×).",
    s10_t="Reading notes — measured, quoted, unchecked",
    s10_th=["Item", "On screen in the video", "Check / note"],
    s10_rows=[
        ("FP16 = 419 vs 209.5", "Opening chart uses 419; the BF16 card uses 209.5 (FP32 accumulate)", "Both are the 5090's FP16 figure (419 = 209.5×2). The video never links them. Whitepaper not checked."),
        ("Source of 3352", "Screen label: “RTX 5090 · 白皮书附录 A · 每秒能算多少万亿次（不算稀疏）”", "Whitepaper not opened; only the video's quotation is reproduced."),
        ("4090 FP4", "4090 whitepaper FP4 row reads 不支持", "Generation gap, as the video states."),
        ("32B model 64 GB / 16 GB", "FP16 64 GB · FP4 16 GB against a 32 GB card", "Weights only (video says so). 32B×2B = 64 GB, 32B×0.5B = 16 GB — arithmetic holds."),
        ("Shot classifier", "9 shots · code 98% + AI 1% + 3D 0.1% (confidence 0.91)", "Real edit mixes CRT 3D render, motion graphics, AI/cosmic backdrop and a 3D monkey ending. Treat the split as a hint."),
        ("Subtitle OCR", "142 auto-recognised lines", "OCR artifacts: 「一张卡」→「-张卡」, on-screen labels (3.14…, 838) mixed in as subtitle lines."),
        ("Audio", "voice present · no music · 95 SFX candidates", "SFX are low-confidence candidates (transients between speech)."),
        ("Ending mascot", "3D monkey character + 关注/点赞/评论", "Not drawn here (portrait rights) — recorded in text only."),
    ],
    anatom_t="Anatomy",
    anatom_p="Measured from the downloaded file. The chapter list was rebuilt from subtitle timestamps; the source has no chapters.",
    m_th=["Measurement", "Value", "Method / note"],
    m_rows=[
        ("Length", "293.75 s (4:54)", "container metadata"),
        ("Resolution · fps", "1280×720 · 24 fps · 235 kbps", "ffprobe — the resolver's “高清” label is a gear label"),
        ("File size", "8.24 MB (8,639,253 bytes)", "resumed CDN download, final size matched"),
        ("Shots", "9 · 32.6 s average · cut 4 / dissolve 4 / start 1", "automatic breakdown"),
        ("Screen type (auto)", "code/template 98.5% · AI 1.4% · 3D 0.1%", "pixel-statistics hint; the real edit is motion graphics + 3D"),
        ("Overlays", "burned-in subtitles · 1 huazi · 2 labels", "packaging analysis"),
        ("Voice · music", "voice present · no music · silence 4.2% · RMS −16.0 dBFS", "audio analysis"),
        ("SFX candidates", "95 · low confidence", "transients between speech"),
        ("Subtitles", "142 lines (burned-in Chinese, OCR)", "packaging OCR timeline"),
        ("Caption track", "none (视频号 ships no caption files)", "platform"),
    ],
    script_t="On-screen subtitles",
    script_p="The Chinese subtitles burned into the picture, grouped into paragraphs in OCR order. It is machine-recognised, so expect misreads and stray on-screen labels.",
    script_sum="Open the subtitles",
    refs_t="Sources and rights",
    refs_p="The source video belongs to 阿悟学徒. This page is commentary quoting its claims, figures and screen layout; it hosts no video file, no frame capture and no image of any person or character. Every drawing is an SVG redrawn here. Takedown on request.",
    refs_li=["Source — 阿悟学徒, WeChat Channels (2026-12-21 08:00, 4:54)",
             "Description — “出处：英伟达《RTX Blackwell GPU 架构》白皮书附录 A（5090、4090 的算力数字）”",
             "Hashtags — #AI #显卡 #RTX5090 #大模型 #AI科普",
             "Subtitles — 142 OCR lines of burned-in captions"],
    footer_l="Source video", footer_c="Teardown · notes: dogebi", footer_n="Figures measured from the downloaded file and OCR subtitles; the whitepaper itself was not checked.",
    cand="Please keep the credit when quoting.",
    cap_step="RTX 5090 step chart redrawn as SVG, including the “不算稀疏” header and the dashed 3352 via sparsity.",
    cap_bits="Bit layout redrawn as SVG: sign 1 · exponent 5 · mantissa 10.",
    cap_pi="The four π rows as an SVG table.",
    cap_line="The FP16 grid near 3, where 3.14159 lands, and FP4's own grid.",
    cap_pack="How many numbers fit in one circuit at a fixed 16-bit width.",
    cap_eight="The 419 → 1676 → 3352 multiplication chain.",
    cap_bf16="FP16 vs BF16 bit allocation and representable range.",
    cap_mem="A 32-billion parameter model's weights against the 5090's 32 GB.",
    cap_cmp="Official-number comparison vs like-for-like FP8 comparison.",
    svg=dict(
        dense="no sparsity", official_lbl="official spec", tflops="万亿次/秒",
        bits_l=["sign 1", "exp 5", "mantissa 10"], sign="sign", exp="exp", man="mantissa",
        pi_head="Store the same 3.14159", pi_rows=[("FP32", "3.1415927", "almost exact"),
                                                   ("FP16", "3.140625", "first three digits only"),
                                                   ("FP8", "3.25", ""), ("FP4", "3", "")],
        pi_src="input: 3.14159",
        line_head="Values FP16 can make near 3", line_gap="≈ 0.002", line_pi="3.14159 → moves to 3.1406",
        fp4_head="Values FP4 can make (positive half)", fp4_note="after 3 comes 4",
        pack_l=["FP16 · 4", "FP8 · 8", "FP4 · 16"], pack_note="same circuit · same area",
        eight_l=["bits ×4", "sparsity ×2"], eight_n=["419 · FP16", "1676 · FP4", "3352 · FP4 + sparsity"],
        bf16_legend=["sign", "exp", "mantissa"], range_fp16="FP16 max 65504", range_bf16="BF16 max ≈ 3.4×10³⁸",
        bf16_note="5090: FP16 = BF16 = 209.5 (whitepaper, FP32 accumulate)",
        mem_l="32-billion-parameter model", vram_l="5090 VRAM 32 GB", mem_ok="fits", mem_no="does not fit",
        cmp_a=["RTX 5090", "3352", "official: FP4 + sparsity"], cmp_b=["RTX 4090", "1321", "official: FP8 + sparsity"],
        cmp_note="looks like 2.5× — different column", cmp2_a=["RTX 5090", "838", "FP8, no sparsity"], cmp2_b=["RTX 4090", "660", "FP8, no sparsity"],
        cmp2_note="same column: about +27%",
    ),
)

T["zh"] = dict(
    title="FP16 · FP8 · FP4 — 同一张 5090，算力差 4 倍（视频拆解）",
    kicker="视频拆解笔记 · 阿悟学徒（视频号）· 2026-12-21",
    h1a="同一张 5090", h1b="只换了精度", h1em="算力差 4 倍",
    lede="FP16 419 → FP8 838 → FP4 1676 万亿次/秒。卡没换。这是那条 4 分 54 秒中文科普的逐段重排 —— 位数、圆周率取整、稀疏、BF16、显存，以及两张卡怎么比。",
    mt_src_l="原片", mt_src="阿悟学徒（微信视频号）<br>《同一张 5090，FP16→FP4 算力翻 4 倍》",
    mt_pub_l="发布 · 时长", mt_pub="2026-12-21 08:00 · 4 分 54 秒（1280×720，24fps · 8.24MB）",
    mt_who_l="片中引用", mt_who="英伟达《RTX Blackwell GPU 架构》白皮书附录 A（画面标注）<br>圆周率数值按格式规则实算（作者说明）",
    toc_title="目录",
    toc=[("s1", "一句话结论"), ("s2", "同一张 5090，4 倍"), ("s3", "FP 后面的数字是位数"),
         ("s4", "用圆周率看精度"), ("s5", "为什么记得粗反而快"),
         ("s6", "官方 3352 的来源"), ("s7", "BF16 与 FP16"),
         ("s8", "该盯哪一栏 + 显存"), ("s9", "5090 对 4090"),
         ("s10", "解读注意"), ("anatom", "视频解剖"), ("script", "字幕原文"), ("refs", "来源")],
    s1_t="一句话结论",
    s1_p1="视频只回答一个问题：同一张卡，只改 FP 后面的数字，为什么就快 4 倍。它分五条轴讲 —— 位数、取整误差、同一块电路塞进更多的数、官方数字里混进来的稀疏、以及该看哪一栏。",
    s1_p2="最后收成一条规则：先问“这是哪个精度、带没带稀疏”，然后同栏相比。按 FP8 对齐，5090 是 838，4090 是 660，只差约 27%。",
    kpis=[("4:54", "时长 · 293.75 秒"), ("9", "自动检测镜头 · 平均 32.6 秒"),
          ("142", "画面硬字幕行数"), ("+27%", "同栏 FP8 对比 5090 对 4090")],
    s1_note="数值读自画面与字幕。白皮书数字为片中引用，未与白皮书原文核对。",
    chap_h="视频分段（整理者重建——原片没有章节）",
    s2_t="同一张 5090，4 倍",
    s2_p1="开篇是一台 CRT 显示器画出的阶梯图：RTX 5090 —— FP16 419，FP8 838，FP4 1676，单位 万亿次/秒。卡没换，只是数字在动。",
    s2_p2="阶梯上面再用虚线加一级：官方 3352。1676 再翻一倍 —— 片中把这一倍归给“稀疏”。",
    s3_t="FP 后面的数字 = 总位数",
    s3_p1="FP16 就是 16 位，FP8 是 8 位，FP4 是 4 位，不是小数点后几位。片中把 3.1415926535897932 摆出来，又强调了一次：不是小数点后面 16 位。",
    s3_p2="这 16 位里装着：1 位正负、5 位管大小、10 位管多细。FP8 和 FP4 的盘子小得多。",
    s4_t="用圆周率看精度",
    s4_p1="把同一个 3.14159 存进去再取出来：FP32 3.1415927（几乎不差）· FP16 3.140625（只有前三位对）· FP8 3.25 · FP4 3。",
    s4_p2="那串 0625 不是算错，而是可表示位置本来的样子。3 附近，FP16 只能落在间隔约 0.002 的位置上（3.1387 · 3.1406 · 3.1426），3.14159 正好夹在中间，被挪到最近的那一个。",
    s4_p3="FP4 只有 0 · 0.5 · 1 · 1.5 · 2 · 3 · 4 · 6 —— 3 的下一个直接是 4。所谓精度，就是一个数存进去再拿出来还剩几分像。",
    s4_note="验算：16 位在 3 附近的间隔为 2⁻⁹ = 0.001953，与片中的“约 0.002”一致；3.140625 ± 0.001953 → 3.1387 / 3.1426。",
    s5_t="为什么记得粗反而快",
    s5_p1="因为同一块电路一次能塞进两倍的数。16 位一组塞 4 个，8 位塞 8 个，4 位塞 16 个 —— 同样的电路、面积和功耗，吞吐量每档翻倍。",
    s6_t="官方 3352 的来源",
    s6_p1="白皮书附录 A 的阶梯（419 / 838 / 1676）是不算稀疏的。官方 3352 是 FP4 的 1676 再叠一倍稀疏。片中把相对 419 的 8 倍拆成：位数砍掉 4 倍 × 稀疏 2 倍。",
    s6_p2="稀疏不是白给的：要模型里有一半的数是零才用得上，平时跑模型基本吃不到。",
    s7_t="BF16 与 FP16",
    s7_p1="都是 16 位，差别在怎么分。FP16 = 1 位正负 · 5 位指数 · 10 位尾数 → 细，但最大只能到 65504，再大就变成无穷大，这一轮就白算了。",
    s7_p2="BF16 = 1 位正负 · 8 位指数 · 7 位尾数 → 粗一点，但最大约 3.4×10³⁸。片中称之为“谷歌的分法”，所以大模型训练基本都用 BF16。",
    s7_p3="在 5090 上两者算力相同 —— 画面标注：RTX 5090: FP16 = BF16 = 209.5 万亿次/秒（白皮书，同用 FP32 累加）。",
    s7_note="<b>两个没有对齐的数字。</b>第 02 节的 419 与这里的 209.5 都是 5090 的 FP16（419 = 209.5×2），片中分别给出却没有解释关系 —— 见“解读注意”。",
    s8_t="该盯哪一栏 + 显存",
    s8_p1="训练看 BF16，跑模型、聊天看 FP8 / FP4。接着是显存：320 亿参数的模型，FP16 要 64GB，FP4 只要 16GB。5090 只有 32GB —— 前者装不下，后者放得下。",
    s8_p2="片中说明这算的只是模型本身，聊天还要再留一点。另外 4090 白皮书的 FP4 一栏写着“不支持”。",
    s9_t="5090 对 4090 —— 你在哪一栏比的",
    s9_p1="官网数字并排：5090 是 3352，4090 是 1321，看着快 2.5 倍。但 5090 是 FP4+稀疏，4090 是 FP8+稀疏 —— 比的不是同一种数。",
    s9_p2="都换到 FP8（不算稀疏）：5090 838，4090 660，只多了约 27%。片尾给的规则就两句：哪个精度、带没带稀疏，然后同栏相比。",
    s9_note="验算：838 ÷ 660 = 1.2697（+27.0%）· 3352 ÷ 1321 = 2.537（约 2.5 倍）。",
    s10_t="解读注意 —— 测量、引用、未核实",
    s10_th=["项目", "片中看到", "核对 · 备注"],
    s10_rows=[
        ("FP16 = 419 与 209.5", "开头图表用 419；BF16 段用 209.5（FP32 累加）", "两者都是 5090 的 FP16（419 = 209.5×2），片中未解释关系；白皮书原文未核对。"),
        ("3352 的出处", "画面标注“RTX 5090 · 白皮书附录 A · 每秒能算多少万亿次（不算稀疏）”", "未打开白皮书，仅转写片中引用值。"),
        ("4090 的 FP4", "4090 白皮书 FP4 一栏写着“不支持”", "代际差异，按片中原话。"),
        ("32B 模型 64GB / 16GB", "FP16 64GB · FP4 16GB，对照 32GB 卡", "只算权重（片中已说明）。32B×2B=64GB、32B×0.5B=16GB，算术一致。"),
        ("镜头自动分类", "9 镜头 · 代码 98% + AI 1% + 3D 0.1%（置信度 0.91）", "实际是 CRT 3D 渲染、动效、AI/宇宙背景、3D 猴子结尾的混合，分类仅供参考。"),
        ("字幕 OCR", "142 行自动识别", "OCR 误认：如“一张卡”识别成“-张卡”，画面标签（3.14…、838）也混进字幕行。"),
        ("音频", "有人声 · 无音乐 · 音效候选 95 个", "音效为低置信度候选（人声间隙的瞬态）。"),
        ("结尾吉祥物", "3D 猴子形象 + 关注/点赞/评论", "未在本页绘制（肖像权），仅文字记录。"),
    ],
    anatom_t="视频解剖",
    anatom_p="数值直接测自下载文件。分段表由整理者按字幕时间戳重建（原片没有章节）。",
    m_th=["测量项", "数值", "方法 · 备注"],
    m_rows=[
        ("时长", "293.75 秒（4:54）", "容器元数据"),
        ("分辨率 · 帧率", "1280×720 · 24fps · 235 kbps", "ffprobe 实测，解析器的“高清”只是档位标签"),
        ("文件大小", "8.24MB（8,639,253 字节）", "断点续传下载，最终字节数一致"),
        ("镜头", "9 个 · 平均 32.6 秒 · 切 4 / 叠化 4 / 起始 1", "自动分解"),
        ("画面类型（自动估计）", "代码/模板 98.5% · AI 1.4% · 3D 0.1%", "像素统计参考值；实际为动效+3D 混合"),
        ("叠加层", "硬字幕 · 花字 1 · 文字标注 2", "包装分析"),
        ("人声 · 音乐", "有人声 · 无音乐 · 静音 4.2% · RMS −16.0 dBFS", "音频分析"),
        ("音效候选", "95 个 · 低置信度", "人声之间的瞬态"),
        ("字幕", "142 行（画面硬字幕，OCR）", "包装 OCR 时间线"),
        ("字幕轨", "无（视频号不提供字幕文件）", "平台特性"),
    ],
    script_t="画面字幕原文",
    script_p="按 OCR 时间线整理的画面硬字幕原文。自动识别存在误认，也混有画面标签字样。",
    script_sum="展开字幕",
    refs_t="来源与权利",
    refs_p="原片版权属于 阿悟学徒。本页是引用其主张、数值与画面结构的解说，不托管视频文件，也不使用画面截图或人物、角色图像；所有图均为 SVG 重绘。权利人如有异议即下架。",
    refs_li=["原片 —— 阿悟学徒，微信视频号（2026-12-21 08:00，4:54）",
             "原片说明 —— “出处：英伟达《RTX Blackwell GPU 架构》白皮书附录 A（5090、4090 的算力数字）”",
             "原片话题 —— #AI #显卡 #RTX5090 #大模型 #AI科普",
             "字幕 —— 画面硬字幕 OCR 142 行"],
    footer_l="原片", footer_c="视频拆解 · 整理：dogebi", footer_n="数值测自下载文件与 OCR 字幕；未与白皮书原文核对。",
    cand="引用时请保留出处。",
    cap_step="把 RTX 5090 的阶梯图重绘为 SVG，保留画面上的“不算稀疏”标注与虚线 3352（稀疏）。",
    cap_bits="位数分配重绘为 SVG：正负 1 · 指数 5 · 尾数 10。",
    cap_pi="四行圆周率对照，以表格 SVG 重绘。",
    cap_line="3 附近的 FP16 网格、3.14159 的位置，以及 FP4 的取值表。",
    cap_pack="同样 16 位宽度下，一块电路能塞进几个数。",
    cap_eight="419 → 1676 → 3352 的倍数拆解。",
    cap_bf16="FP16 与 BF16 的位数分配与表示范围。",
    cap_mem="320 亿参数模型的权重与 5090 32GB 的关系。",
    cap_cmp="官网数字对比与同栏（FP8）对比。",
    svg=dict(
        dense="不算稀疏", official_lbl="官网", tflops="万亿次/秒",
        bits_l=["1 位", "5 位", "10 位"], sign="正负", exp="大小", man="多细",
        pi_head="同样存进 3.14159", pi_rows=[("FP32", "3.1415927", "几乎不差"),
                                              ("FP16", "3.140625", "只有前三位对"),
                                              ("FP8", "3.25", ""), ("FP4", "3", "")],
        pi_src="存进去的：3.14159",
        line_head="FP16 在 3 附近能存的数", line_gap="每隔约 0.002", line_pi="3.14159 → 挪到 3.1406",
        fp4_head="FP4 能存的数（正的一半）", fp4_note="3 的下一个直接是 4",
        pack_l=["FP16 · 4 个", "FP8 · 8 个", "FP4 · 16 个"], pack_note="同一块电路 · 同样面积",
        eight_l=["位数砍半 ×4", "稀疏 ×2"], eight_n=["419 · FP16", "1676 · FP4", "3352 · FP4 + 稀疏"],
        bf16_legend=["正负", "大小", "多细"], range_fp16="FP16 最大 65504", range_bf16="BF16 最大约 3.4×10³⁸",
        bf16_note="5090：FP16 = BF16 = 209.5（白皮书，同用 FP32 累加）",
        mem_l="320 亿参数的模型", vram_l="5090 显存 32GB", mem_ok="放得下", mem_no="装不下",
        cmp_a=["RTX 5090", "3352", "官网：FP4 + 稀疏"], cmp_b=["RTX 4090", "1321", "官网：FP8 + 稀疏"],
        cmp_note="看着快了 2.5 倍 —— 比的不是同一种数", cmp2_a=["RTX 5090", "838", "FP8，不算稀疏"], cmp2_b=["RTX 4090", "660", "FP8，不算稀疏"],
        cmp2_note="同一栏比：只快约 27%",
    ),
)

T["ja"] = dict(
    title="FP16・FP8・FP4 — 同じ 5090、4 倍の差（動画分解）",
    kicker="動画分解ノート · 阿悟学徒（WeChat 動画チャンネル）· 2026-12-21",
    h1a="同じ 5090、", h1b="精度を変えるだけで", h1em="4 倍の差",
    lede="FP16 419 → FP8 838 → FP4 1676（毎秒 1 兆回）。カードはそのまま。4分54秒の中国語解説を、画面の数値と字幕 142 行から組み直した —— ビット数、円周率の丸め、スパース、BF16、VRAM、そして 2 枚のカードの比べ方まで。",
    mt_src_l="原動画", mt_src="阿悟学徒（WeChat 動画チャンネル）<br>「同一张 5090，FP16→FP4 算力翻 4 倍」",
    mt_pub_l="公開 · 長さ", mt_pub="2026-12-21 08:00 · 4分54秒（1280×720、24fps · 8.24MB）",
    mt_who_l="動画内の引用", mt_who="NVIDIA『RTX Blackwell GPU アーキテクチャ』白書 付録 A（画面表記）<br>円周率の値は形式規則から実算（作者の説明）",
    toc_title="目次",
    toc=[("s1", "一行結論"), ("s2", "同じ 5090、4 倍"), ("s3", "FP の後の数字 = ビット数"),
         ("s4", "円周率で見る精度"), ("s5", "粗いほど速い理由"),
         ("s6", "公式 3352 の正体"), ("s7", "BF16 と FP16"),
         ("s8", "どの列を見る + VRAM"), ("s9", "5090 対 4090"),
         ("s10", "読解の注意"), ("anatom", "動画の解剖"), ("script", "字幕原文"), ("refs", "出典")],
    s1_t="一行結論",
    s1_p1="動画が答えるのは一つ —— 同じカードで FP の後の数字だけ変えると、なぜ 4 倍速くなるのか。軸は五つ：ビット数、丸め誤差、同じ回路に多くの数を詰めること、公式値に混ざるスパース、そしてどの列を見るか。",
    s1_p2="最後は一つのルールに収束する ——「どの精度か、スパース付きか」を先に尋ね、同じ列どうしで比べる。FP8 で揃えると 5090 が 838、4090 が 660 で差は約 27%。",
    kpis=[("4:54", "長さ · 293.75 秒"), ("9", "自動検出ショット · 平均 32.6 秒"),
          ("142", "画面の焼き込み字幕行"), ("+27%", "FP8 の同じ列での 5090 対 4090")],
    s1_note="数値は画面と字幕から読んだもの。白書の数字は動画の引用値で、白書原文との照合はしていない。",
    chap_h="動画の区間（整理者による再構成——原動画にチャプターなし）",
    s2_t="同じ 5090、4 倍",
    s2_p1="冒頭は CRT モニターに描かれる階段グラフ。RTX 5090 —— FP16 419、FP8 838、FP4 1676（単位は 万亿次/秒、毎秒 1 兆回）。カードは同じまま、数字だけが動く。",
    s2_p2="そこに公式の 3352 が破線でもう一段乗る。1676 のさらに 2 倍 —— 動画はこの 2 倍をスパース由来だと言う。",
    s3_t="FP の後の数字 = 全体のビット数",
    s3_p1="FP16 は 16 ビット、FP8 は 8、FP4 は 4。小数点以下の桁数ではない —— 3.1415926535897932 を映して「小数点以下 16 桁ではない」と念を押す。",
    s3_p2="16 ビットの中に、符号 1・指数 5（大きさ）・仮数 10（細かさ）が全部入る。FP8 と FP4 はその皿がずっと小さい。",
    s4_t="円周率で見る精度",
    s4_p1="同じ 3.14159 を入れると：FP32 3.1415927（ほぼそのまま）· FP16 3.140625（上三桁だけ合う）· FP8 3.25 · FP4 3。",
    s4_p2="末尾の 0625 は誤りではなく、表せる位置の形そのもの。3 の近くで FP16 が作れる値は約 0.002 間隔（3.1387 · 3.1406 · 3.1426）で、3.14159 はその間に落ちて近い側へ動かされる。",
    s4_p3="FP4 は 0 · 0.5 · 1 · 1.5 · 2 · 3 · 4 · 6 —— 3 の次はもう 4。精度とは、入れて出したときにどれだけ似ているかという意味だ。",
    s4_note="検算：16 ビットの 3 付近の間隔は 2⁻⁹ = 0.001953 で、動画の「約 0.002」と合う。3.140625 ± 0.001953 → 3.1387 / 3.1426。",
    s5_t="粗いほど速い理由",
    s5_p1="同じ回路に一度に入る数が 2 倍になるから。16 ビットなら 4 個、8 ビットなら 8 個、4 ビットなら 16 個 —— 回路も面積も消費電力も同じで、処理量だけ 2 倍ずつ上がる。",
    s6_t="公式 3352 の正体",
    s6_p1="白書付録 A の階段（419 / 838 / 1676）はスパース無しの値。公式の 3352 は FP4 の 1676 にスパース 2 倍を乗せたもの。動画は 419 比 8 倍を「ビット削減 4 倍 × スパース 2 倍」に分解する。",
    s6_p2="スパースは無料ではない。モデルの重みの約半分が 0 のときしか使えず、ふつうの推論ではほとんど効かない、と動画は言う。",
    s7_t="BF16 と FP16",
    s7_p1="どちらも 16 ビット、違いは配分。FP16 = 符号 1・指数 5・仮数 10 → 細かいが最大は 65504、超えると無限大になり、そのステップの計算が丸ごと消える。",
    s7_p2="BF16 = 符号 1・指数 8・仮数 7 → 粗いが最大は約 3.4×10³⁸。動画はこれを「Google の配分」と呼び、大規模学習は BF16 を使うと言う。",
    s7_p3="5090 では両者の演算量は同じ —— 画面表記：RTX 5090: FP16 = BF16 = 209.5 万亿次/秒（白書、同じ FP32 累算）。",
    s7_note="<b>つながっていない二つの数字。</b>第 02 節の 419 と ここの 209.5 は同じ 5090 の FP16（419 = 209.5×2）。動画は別々に示すだけで関係を説明しない —— 「読解の注意」参照。",
    s8_t="どの列を見る + VRAM",
    s8_p1="学習なら BF16、推論や会話なら FP8・FP4。そのうえで VRAM：320 億パラメータのモデルは FP16 で 64GB、FP4 で 16GB。5090 は 32GB なので前者は入らず、後者は入る。",
    s8_p2="動画は「これは重みだけを数えた値」と断っている。会話には余裕が要る。そして 4090 の白書の FP4 欄は「非対応」と書かれている。",
    s9_t="5090 対 4090 —— どの列で比べたか",
    s9_p1="公式の数字を並べると 5090 3352 対 4090 1321 で約 2.5 倍に見える。しかし 5090 は FP4+スパース、4090 は FP8+スパース。別の数を比べている。",
    s9_p2="FP8（スパース無し）で揃えると 5090 838 対 4090 660 で約 27%。動画のルールは「どの精度か、スパース付きか」を聞き、同じ列どうしで比べること。",
    s9_note="検算：838 ÷ 660 = 1.2697（+27.0%）· 3352 ÷ 1321 = 2.537（約 2.5 倍）。",
    s10_t="読解の注意 —— 測定・引用・未確認",
    s10_th=["項目", "動画での表示", "確認・備考"],
    s10_rows=[
        ("FP16 = 419 と 209.5", "冒頭グラフは 419、BF16 の段は 209.5（FP32 累算）", "どちらも 5090 の FP16（419 = 209.5×2）。動画は関係を説明しない。白書は未確認。"),
        ("3352 の根拠", "画面表記「RTX 5090 · 白皮书附录 A · 每秒能算多少万亿次（不算稀疏）」", "白書は開いていない。動画の引用値のみ転記。"),
        ("4090 の FP4", "4090 白書の FP4 欄が「不支持」", "世代差。動画の記述どおり。"),
        ("32B モデル 64GB / 16GB", "FP16 64GB · FP4 16GB を 32GB カードと比較", "重みのみ計算（動画が明記）。32B×2B=64GB、32B×0.5B=16GB で算術も一致。"),
        ("ショット自動分類", "9 ショット · コード 98% + AI 1% + 3D 0.1%（信頼度 0.91）", "実際は CRT 3D 描画、モーショングラフィック、AI/宇宙背景、3D サルのエンディングの混合。参考値。"),
        ("字幕 OCR", "142 行の自動認識", "OCR 誤認例：「一张卡」→「-张卡」、画面ラベル（3.14…、838）が字幕行に混入。"),
        ("音声", "人声あり · 音楽なし · 効果音候補 95", "効果音は低信頼度の候補（音声の合間の過渡信号）。"),
        ("エンディングのマスコット", "3D のサル + 关注/点赞/评论", "肖像権のため本ページには描いていない。文章記録のみ。"),
    ],
    anatom_t="動画の解剖",
    anatom_p="ダウンロードしたファイルから直接測った値。区間表は字幕タイムスタンプから再構成した（原動画にチャプターなし）。",
    m_th=["測定項目", "値", "方法・備考"],
    m_rows=[
        ("長さ", "293.75 秒（4:54）", "コンテナのメタデータ"),
        ("解像度 · fps", "1280×720 · 24fps · 235 kbps", "ffprobe 実測。解析器の「高清」はただのラベル"),
        ("ファイルサイズ", "8.24MB（8,639,253 バイト）", "再開ダウンロードで最終サイズ一致"),
        ("ショット", "9 · 平均 32.6 秒 · カット 4 / ディゾルブ 4 / 開始 1", "自動分解"),
        ("画面種別（自動推定）", "コード/テンプレート 98.5% · AI 1.4% · 3D 0.1%", "ピクセル統計の参考値。実際は動效+3D の混合"),
        ("オーバーレイ", "焼き込み字幕 · 花字 1 · ラベル 2", "パッケージング解析"),
        ("音声 · 音楽", "人声あり · 音楽なし · 無音 4.2% · RMS −16.0 dBFS", "音声分析"),
        ("効果音候補", "95 · 低信頼度", "音声の合間の過渡信号"),
        ("字幕", "142 行（焼き込み中国語、OCR）", "パッケージング OCR タイムライン"),
        ("字幕トラック", "なし（视频号は字幕ファイルを配信しない）", "プラットフォーム仕様"),
    ],
    script_t="画面字幕の原文",
    script_p="画面に焼き込まれた中国語字幕を OCR タイムライン順に段落化した原文。自動認識なので誤認と画面ラベルの混入がある。",
    script_sum="字幕を開く",
    refs_t="出典と権利",
    refs_p="原動画の権利は 阿悟学徒 にあります。本ページは動画の主張・数値・画面構成を引用して再構成した解説で、動画ファイルやフレームキャプチャ、人物・キャラクターの画像は掲載していません。図はすべて SVG で描き直しています。権利者の申し出があれば取り下げます。",
    refs_li=["原動画 —— 阿悟学徒、WeChat 動画チャンネル（2026-12-21 08:00、4:54）",
             "原動画の説明 ——「出处：英伟达《RTX Blackwell GPU 架构》白皮书附录 A（5090、4090 的算力数字）」",
             "ハッシュタグ —— #AI #显卡 #RTX5090 #大模型 #AI科普",
             "字幕 —— 焼き込み字幕の OCR 142 行"],
    footer_l="原動画", footer_c="動画分解 · 整理：dogebi", footer_n="数値はダウンロードファイルと OCR 字幕から測定。白書原文は未確認。",
    cand="引用の際は出典を残してください。",
    cap_step="RTX 5090 の階段グラフを SVG で描き直し。画面の「不算稀疏」表記と破線の 3352（スパース）も再現。",
    cap_bits="ビット配分を SVG で描き直し：符号 1・指数 5・仮数 10。",
    cap_pi="円周率 4 行の比較を表形式の SVG に。",
    cap_line="3 付近の FP16 格子と 3.14159 の位置、そして FP4 の値一覧。",
    cap_pack="同じ 16 ビット幅で、一つの回路に入る数の個数。",
    cap_eight="419 → 1676 → 3352 の倍数分解。",
    cap_bf16="FP16 と BF16 のビット配分と表現範囲。",
    cap_mem="320 億パラメータの重みと 5090 の 32GB の関係。",
    cap_cmp="公式数字の比較と、同じ列（FP8）での比較。",
    svg=dict(
        dense="スパース無し", official_lbl="公式", tflops="万亿次/秒",
        bits_l=["符号 1", "指数 5", "仮数 10"], sign="正負", exp="大きさ", man="細かさ",
        pi_head="同じ 3.14159 を入れると", pi_rows=[("FP32", "3.1415927", "ほぼそのまま"),
                                                    ("FP16", "3.140625", "上三桁だけ合う"),
                                                    ("FP8", "3.25", ""), ("FP4", "3", "")],
        pi_src="入力: 3.14159",
        line_head="FP16 が 3 の近くで作れる値", line_gap="約 0.002 間隔", line_pi="3.14159 → 3.1406 へ移動",
        fp4_head="FP4 が作れる値（正の半分）", fp4_note="3 の次は 4",
        pack_l=["FP16 · 4 個", "FP8 · 8 個", "FP4 · 16 個"], pack_note="同じ回路 · 同じ面積",
        eight_l=["ビット削減 ×4", "スパース ×2"], eight_n=["419 · FP16", "1676 · FP4", "3352 · FP4 + スパース"],
        bf16_legend=["符号", "指数", "仮数"], range_fp16="FP16 最大 65504", range_bf16="BF16 最大 約 3.4×10³⁸",
        bf16_note="5090: FP16 = BF16 = 209.5（白書、同じ FP32 累算）",
        mem_l="320 億パラメータのモデル", vram_l="5090 VRAM 32GB", mem_ok="入る", mem_no="入らない",
        cmp_a=["RTX 5090", "3352", "公式: FP4 + スパース"], cmp_b=["RTX 4090", "1321", "公式: FP8 + スパース"],
        cmp_note="2.5 倍に見える —— 別の列", cmp2_a=["RTX 5090", "838", "FP8、スパース無し"], cmp2_b=["RTX 4090", "660", "FP8、スパース無し"],
        cmp2_note="同じ列での比較: 約 +27%",
    ),
)

# --------------------------------------------------------------------------- #
#  SVG helpers
# --------------------------------------------------------------------------- #
def esc(s):
    return html.escape(str(s), quote=False)


def char_w(ch, size):
    o = ord(ch)
    if o >= 0x2E80:
        return size * 1.0
    if ch == " ":
        return size * 0.3
    if ch.isupper() or ch in "mwMW@%":
        return size * 0.68
    return size * 0.55


def wrap(text, maxw, size):
    out, line, cur = [], "", 0.0
    for tk in re.findall(r"[A-Za-z0-9’'\"“”‘’().,:;!?\-—–/+×%&°]+|\s|.", text):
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


def tl(lines, x, y, size, lh, fill="var(--ink)", weight="400", anchor="start"):
    spans = "".join(f'<tspan x="{x}" dy="{0 if i == 0 else lh}">{esc(l)}</tspan>' for i, l in enumerate(lines))
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}">{spans}</text>')


def svg_open(w, h, aria):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{esc(aria)}" '
            f'xmlns="http://www.w3.org/2000/svg" style="font-family:var(--sans);width:100%;height:auto">')


def card(w, h):
    return f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="10" fill="var(--card)" stroke="var(--rule)"/>'


def chartwrap(inner, cap):
    return f'<div class="chartwrap">{inner}<p class="chartcap">{esc(cap)}</p></div>'


# ---- A. step chart 419 / 838 / 1676 (+3352 dashed) ------------------------ #
def svg_step(d, aria):
    W, H = 980, 400
    s = d["svg"]
    x0, y0, x1, ytop = 70, 300, 900, 60
    # value -> y : log-ish linear with max 3600
    def vy(v):
        return y0 - (y0 - ytop) * (v / 3600.0)
    xs = [150, 420, 690]
    vals = [419, 838, 1676]
    p = [card(W, H)]
    p.append(f'<line x1="{x0}" y1="{ytop-10}" x2="{x0}" y2="{y0}" stroke="var(--rule)"/>')
    p.append(f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}" stroke="var(--rule)"/>')
    p.append(f'<text x="16" y="{ytop-18}" font-size="13" font-weight="700" fill="var(--accent)">RTX 5090 · {esc(s["dense"])}</text>')
    p.append(f'<text x="16" y="{ytop}" font-size="12.5" fill="var(--ink-3)">{esc(s["tflops"])}</text>')
    # step line
    pts = [(xs[0], y0)]
    for i, (x, v) in enumerate(zip(xs, vals)):
        pts.append((x, vy(v)))
        nx = xs[i + 1] if i + 1 < 3 else x + 150
        pts.append((nx, vy(v)))
    path = "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in pts)
    p.append(f'<path d="{path}" fill="none" stroke="var(--accent)" stroke-width="3"/>')
    for x, v in zip(xs, vals):
        p.append(f'<text x="{x}" y="{vy(v)-16}" font-size="20" font-weight="650" fill="var(--accent)">{v}</text>')
    for x, lab in zip(xs, ["FP16", "FP8", "FP4"]):
        p.append(f'<text x="{x+25}" y="{y0+24}" font-size="13.5" fill="var(--ink-2)">{lab}</text>')
    # sparse step
    p.append(f'<path d="M{x+150},{vy(1676):.1f} V{vy(3352):.1f} H900" fill="none" stroke="var(--accent-2)" stroke-width="2.5" stroke-dasharray="6 5"/>')
    p.append(f'<text x="900" y="{vy(3352)-14}" font-size="20" font-weight="650" fill="var(--accent-2)" text-anchor="end">3352</text>')
    p.append(f'<text x="900" y="{vy(3352)-40}" font-size="12.5" fill="var(--accent-2)" text-anchor="end">{esc(s["official_lbl"])}</text>')
    p.append(f'<text x="{x-12}" y="{(vy(3352)+vy(1676))/2+4}" font-size="13" fill="var(--accent-2)">×2</text>')
    p.append(f'<text x="70" y="{H-22}" font-size="12.5" fill="var(--ink-3)">{esc(s["tflops"])} — 419 → 838 → 1676 → 3352</text>')
    return svg_open(W, H, aria) + "".join(p) + "</svg>"


# ---- B. bit layout rows --------------------------------------------------- #
def svg_bits(d, aria):
    W, H = 980, 290
    s = d["svg"]
    p = [card(W, H)]
    rows = [("FP16", 16, 5, 10), ("FP8", 8, 4, 3), ("FP4", 4, 2, 1)]
    y = 80
    for name, n, e, m in rows:
        cw = 34
        x = 150
        p.append(f'<text x="40" y="{y+18}" font-size="16" font-weight="650" fill="var(--ink)">{name}</text>')
        p.append(f'<text x="40" y="{y+38}" font-size="11.5" fill="var(--ink-3)">{n} bit</text>')
        for i in range(n):
            if i == 0:
                fill, stroke = "var(--accent-2)", "var(--accent-2)"
            elif i <= e:
                fill, stroke = "var(--accent)", "var(--accent)"
            else:
                fill, stroke = "var(--ink-2)", "var(--ink-2)"
            p.append(f'<rect x="{x + i*cw + 2}" y="{y}" width="{cw-4}" height="34" rx="4" '
                     f'fill="{fill}" fill-opacity="0.16" stroke="{stroke}"/>')
        if n == 16:
            p.append(f'<text x="{x+4}" y="{y+54}" font-size="12" fill="var(--accent-2)">{esc(s["bits_l"][0])}</text>')
            p.append(f'<text x="{x+cw+4}" y="{y+54}" font-size="12" fill="var(--accent)">{esc(s["bits_l"][1])}</text>')
            p.append(f'<text x="{x+cw*6+4}" y="{y+54}" font-size="12" fill="var(--ink-2)">{esc(s["bits_l"][2])}</text>')
        y += 84
    # legend
    lx = 800
    for i, (lab, col) in enumerate(zip(s["bf16_legend"], ["var(--accent-2)", "var(--accent)", "var(--ink-2)"])):
        p.append(f'<rect x="{lx}" y="{84 + i*30}" width="12" height="12" rx="2" fill="{col}"/>')
        p.append(f'<text x="{lx+20}" y="{95 + i*30}" font-size="13" fill="var(--ink-2)">{esc(lab)}</text>')
    return svg_open(W, H, aria) + "".join(p) + "</svg>"


# ---- C. pi table ---------------------------------------------------------- #
def svg_pi(d, aria):
    W = 980
    s = d["svg"]
    size, lh = 15, 26
    p = []
    y = 62
    p.append(f'<text x="34" y="40" font-size="14" font-weight="650" fill="var(--accent)">{esc(s["pi_head"])}</text>')
    p.append(f'<text x="{W-34}" y="40" font-size="12.5" fill="var(--ink-3)" text-anchor="end">{esc(s["pi_src"])}</text>')
    for name, val, note in s["pi_rows"]:
        p.append(f'<line x1="34" y1="{y-20}" x2="{W-34}" y2="{y-20}" stroke="var(--rule)"/>')
        p.append(f'<text x="34" y="{y+4}" font-size="16" font-weight="650" fill="var(--ink)">{name}</text>')
        p.append(f'<text x="150" y="{y+4}" font-size="21" font-weight="600" fill="var(--accent)">{esc(val)}</text>')
        if note:
            nl = wrap(note, 380, size)
            p.append(tl(nl[:2], 360, y, size, lh, "var(--ink-3)"))
        y += 46
    H = y + 6
    return svg_open(W, H, aria) + card(W, H) + "".join(p) + "</svg>"


# ---- D. number line near 3 + FP4 grid ------------------------------------ #
def svg_line(d, aria):
    W, H = 980, 360
    s = d["svg"]
    p = [card(W, H)]
    p.append(f'<text x="34" y="40" font-size="14" font-weight="650" fill="var(--ink)">{esc(s["line_head"])}</text>')
    # FP16 axis from 3.134 to 3.148
    x0, x1, ax = 60, 920, 120
    def pos(v):
        return x0 + (x1 - x0) * (v - 3.134) / (3.148 - 3.134)
    p.append(f'<line x1="{x0}" y1="{ax}" x2="{x1}" y2="{ax}" stroke="var(--ink-3)" stroke-width="1.5"/>')
    ticks = [3.138672, 3.140625, 3.142578]
    labels = ["3.1387", "3.1406", "3.1426"]
    for v, lab in zip(ticks, labels):
        x = pos(v)
        p.append(f'<line x1="{x:.1f}" y1="{ax-10}" x2="{x:.1f}" y2="{ax+10}" stroke="var(--accent)" stroke-width="2"/>')
        p.append(f'<text x="{x:.1f}" y="{ax+32}" font-size="13" fill="var(--ink-2)" text-anchor="middle">{lab}</text>')
    # spacing bracket
    xa, xb = pos(3.140625), pos(3.142578)
    p.append(f'<path d="M{xa:.1f} {ax-26} H{xb:.1f}" stroke="var(--accent-2)" stroke-width="2"/>')
    p.append(f'<text x="{(xa+xb)/2:.1f}" y="{ax-34}" font-size="12.5" fill="var(--accent-2)" text-anchor="middle">{esc(s["line_gap"])}</text>')
    # pi marker
    xp = pos(3.14159)
    p.append(f'<line x1="{xp:.1f}" y1="{ax-14}" x2="{xp:.1f}" y2="{ax+14}" stroke="var(--accent-2)" stroke-width="2" stroke-dasharray="3 3"/>')
    p.append(f'<circle cx="{xp:.1f}" cy="{ax}" r="5" fill="var(--accent-2)"/>')
    p.append(f'<text x="{xp:.1f}" y="{ax+56}" font-size="13" fill="var(--accent-2)" text-anchor="middle">{esc(s["line_pi"])}</text>')
    # FP4 grid
    y2 = 268
    p.append(f'<text x="34" y="{y2-40}" font-size="14" font-weight="650" fill="var(--ink)">{esc(s["fp4_head"])}</text>')
    p.append(f'<line x1="{x0}" y1="{y2}" x2="{x1}" y2="{y2}" stroke="var(--ink-3)" stroke-width="1.5"/>')
    fv = [0, 0.5, 1, 1.5, 2, 3, 4, 6]
    def pos2(v):
        return x0 + (x1 - x0) * (v / 6.4)
    for v in fv:
        x = pos2(v)
        p.append(f'<line x1="{x:.1f}" y1="{y2-9}" x2="{x:.1f}" y2="{y2+9}" stroke="var(--accent)" stroke-width="2"/>')
        p.append(f'<text x="{x:.1f}" y="{y2+28}" font-size="12.5" fill="var(--ink-2)" text-anchor="middle">{v}</text>')
    p.append(f'<text x="{x1}" y="{y2-22}" font-size="12.5" fill="var(--accent-2)" text-anchor="end">{esc(s["fp4_note"])}</text>')
    return svg_open(W, H, aria) + "".join(p) + "</svg>"


# ---- E. packing per circuit ----------------------------------------------- #
def svg_pack(d, aria):
    W, H = 980, 300
    s = d["svg"]
    p = [card(W, H)]
    y = 76
    for lab, n, bits in zip(s["pack_l"], [4, 8, 16], [4, 2, 1]):
        p.append(f'<text x="34" y="{y+26}" font-size="15" font-weight="650" fill="var(--ink)">{esc(lab)}</text>')
        x = 200
        for i in range(n):
            p.append(f'<rect x="{x + i*bits*44 + 2}" y="{y}" width="{bits*44-4}" height="36" rx="4" '
                     f'fill="var(--accent)" fill-opacity="0.14" stroke="var(--accent)"/>')
            p.append(f'<text x="{x + i*bits*44 + bits*22}" y="{y+24}" font-size="12" fill="var(--ink-2)" text-anchor="middle">'
                     f'{"16b" if bits == 4 else ("8b" if bits == 2 else "4b")}</text>')
        y += 72
    p.append(f'<text x="34" y="{H-24}" font-size="12.5" fill="var(--ink-3)">{esc(s["pack_note"])}</text>')
    return svg_open(W, H, aria) + "".join(p) + "</svg>"


# ---- F. 419 -> 1676 -> 3352 ----------------------------------------------- #
def svg_eight(d, aria):
    W, H = 980, 220
    s = d["svg"]
    p = [card(W, H)]
    cols = ["var(--ink-2)", "var(--accent)", "var(--accent-2)"]
    xs = [60, 420, 780]
    for x, lab, col in zip(xs, s["eight_n"], cols):
        v, sub = lab.split(" · ")
        p.append(f'<rect x="{x}" y="56" width="190" height="86" rx="8" fill="var(--paper-2)" stroke="var(--rule)"/>')
        p.append(f'<text x="{x+95}" y="100" font-size="26" font-weight="650" fill="{col}" text-anchor="middle">{esc(v)}</text>')
        p.append(f'<text x="{x+95}" y="126" font-size="12.5" fill="var(--ink-3)" text-anchor="middle">{esc(sub)}</text>')
    for i in range(2):
        ax = xs[i] + 200
        p.append(f'<path d="M{ax} 98 h40" stroke="var(--rule)" stroke-width="2"/>')
        p.append(f'<path d="M{ax+40} 92 l10 6 l-10 6 z" fill="var(--rule)"/>')
        p.append(f'<text x="{ax+45}" y="86" font-size="13" font-weight="600" fill="var(--accent-2)">{esc(s["eight_l"][i])}</text>')
    return svg_open(W, H, aria) + "".join(p) + "</svg>"


# ---- G. BF16 vs FP16 ------------------------------------------------------ #
def svg_bf16(d, aria):
    W, H = 980, 330
    s = d["svg"]
    p = [card(W, H)]
    rows = [("FP16", 5, 10), ("BF16", 8, 7)]
    y = 64
    for name, e, m in rows:
        cw, x = 38, 120
        p.append(f'<text x="34" y="{y+24}" font-size="16" font-weight="650" fill="var(--ink)">{name}</text>')
        for i in range(16):
            if i == 0:
                col = "var(--accent-2)"
            elif i <= e:
                col = "var(--accent)"
            else:
                col = "var(--ink-2)"
            p.append(f'<rect x="{x + i*cw + 2}" y="{y}" width="{cw-4}" height="32" rx="4" fill="{col}" fill-opacity="0.16" stroke="{col}"/>')
        p.append(f'<text x="{x+4}" y="{y+50}" font-size="12" fill="var(--accent-2)">1</text>')
        p.append(f'<text x="{x+cw+4}" y="{y+50}" font-size="12" fill="var(--accent)">{e}</text>')
        p.append(f'<text x="{x+(e+1)*cw+4}" y="{y+50}" font-size="12" fill="var(--ink-2)">{m}</text>')
        y += 78
    # range bars (log-ish)
    yb = 236
    p.append(f'<text x="34" y="{yb-14}" font-size="12.5" fill="var(--ink-3)">{esc(s["bf16_note"])}</text>')
    bx, bw = 120, 700
    p.append(f'<line x1="{bx}" y1="{yb}" x2="{bx+bw}" y2="{yb}" stroke="var(--rule)"/>')
    p.append(f'<rect x="{bx}" y="{yb+14}" width="110" height="16" rx="3" fill="var(--accent)" fill-opacity="0.55"/>')
    p.append(f'<text x="{bx+120}" y="{yb+27}" font-size="13" fill="var(--ink-2)">{esc(s["range_fp16"])}</text>')
    p.append(f'<rect x="{bx}" y="{yb+42}" width="{bw}" height="16" rx="3" fill="var(--accent-2)" fill-opacity="0.55"/>')
    p.append(f'<text x="{bx+bw}" y="{yb+78}" font-size="13" fill="var(--ink-2)" text-anchor="end">{esc(s["range_bf16"])}</text>')
    return svg_open(W, H, aria) + "".join(p) + "</svg>"


# ---- H. VRAM -------------------------------------------------------------- #
def svg_mem(d, aria):
    W, H = 980, 260
    s = d["svg"]
    p = [card(W, H)]
    p.append(f'<text x="34" y="40" font-size="14" font-weight="650" fill="var(--ink)">{esc(s["mem_l"])}</text>')
    p.append(f'<text x="{W-34}" y="40" font-size="12.5" fill="var(--accent-2)" text-anchor="end">{esc(s["vram_l"])}</text>')
    bx, bw = 34, 912
    scale = bw / 64.0
    # FP16 bar 64GB
    p.append(f'<rect x="{bx}" y="76" width="{64*scale}" height="34" rx="4" fill="var(--accent)" fill-opacity="0.45"/>')
    p.append(f'<text x="{bx+10}" y="99" font-size="14" font-weight="650" fill="var(--ink)">FP16 · 64 GB</text>')
    p.append(f'<text x="{bx+64*scale-8}" y="99" font-size="12.5" fill="var(--accent-2)" text-anchor="end">{esc(s["mem_no"])}</text>')
    # FP4 bar 16GB
    p.append(f'<rect x="{bx}" y="126" width="{16*scale}" height="34" rx="4" fill="var(--accent)" fill-opacity="0.45"/>')
    p.append(f'<text x="{bx+10}" y="149" font-size="14" font-weight="650" fill="var(--ink)">FP4 · 16 GB</text>')
    p.append(f'<text x="{bx+16*scale+10}" y="149" font-size="12.5" fill="var(--accent)">{esc(s["mem_ok"])}</text>')
    # VRAM line at 32GB
    vx = bx + 32 * scale
    p.append(f'<line x1="{vx}" y1="62" x2="{vx}" y2="180" stroke="var(--accent-2)" stroke-width="2" stroke-dasharray="5 4"/>')
    p.append(f'<text x="{vx}" y="196" font-size="12.5" fill="var(--accent-2)" text-anchor="middle">32 GB</text>')
    p.append(f'<text x="34" y="{H-22}" font-size="12" fill="var(--ink-3)">{esc(s["mem_l"])} — 32B × 2B / 0.5B</text>')
    return svg_open(W, H, aria) + "".join(p) + "</svg>"


# ---- I. card comparison --------------------------------------------------- #
def svg_cmp(d, aria):
    W, H = 980, 380
    s = d["svg"]
    p = [card(W, H)]
    blocks = [((s["cmp_a"], s["cmp_b"], s["cmp_note"]), 50, 3352), ((s["cmp2_a"], s["cmp2_b"], s["cmp2_note"]), 210, 900)]
    for (a, b, note), y, vmax in blocks:
        bw_max = 520
        p.append(f'<text x="34" y="{y-16}" font-size="12.5" fill="var(--ink-3)">{esc(note)}</text>')
        for i, row in enumerate((a, b)):
            name, val, sub = row
            v = float(val.replace(",", ""))
            w = bw_max * v / vmax
            yy = y + i * 62
            p.append(f'<text x="34" y="{yy+22}" font-size="13.5" font-weight="650" fill="var(--ink)">{esc(name)}</text>')
            p.append(f'<rect x="150" y="{yy+4}" width="{w:.1f}" height="24" rx="4" fill="var(--accent)" fill-opacity="{0.45 if i == 0 else 0.7}"/>')
            p.append(f'<text x="{150+w+10:.1f}" y="{yy+22}" font-size="17" font-weight="650" fill="var(--ink)">{esc(val)}</text>')
            p.append(f'<text x="150" y="{yy+46}" font-size="12" fill="var(--ink-3)">{esc(sub)}</text>')
    return svg_open(W, H, aria) + "".join(p) + "</svg>"


# --------------------------------------------------------------------------- #
#  chapters (analyst reconstruction)
# --------------------------------------------------------------------------- #
CH = [
    ("00:00", {"ko": "훅 — 같은 5090, 4배", "en": "Hook — one 5090, 4×", "zh": "开场 — 同一张 5090，4 倍", "ja": "フック — 同じ 5090、4 倍"},
     {"ko": "FP16 419 · FP8 838 · FP4 1676 (万亿次/秒)", "en": "FP16 419 · FP8 838 · FP4 1676 trillion ops/s", "zh": "FP16 419 · FP8 838 · FP4 1676 万亿次/秒", "ja": "FP16 419 · FP8 838 · FP4 1676 兆回/秒"}),
    ("00:29", {"ko": "FP 뒤 숫자란? — 비트 수", "en": "What the number after FP means", "zh": "FP 后面的数字是什么", "ja": "FP の後の数字とは"},
     {"ko": "소수점 아래 자릿수가 아니다", "en": "Not decimal places", "zh": "不是小数点后的位数", "ja": "小数点以下の桁数ではない"}),
    ("00:32", {"ko": "원주율로 보는 정밀도", "en": "Precision via π", "zh": "用圆周率看精度", "ja": "円周率で見る精度"},
     {"ko": "FP32 / FP16 / FP8 / FP4로 저장", "en": "Stored as FP32 / FP16 / FP8 / FP4", "zh": "分别用 FP32 / FP16 / FP8 / FP4 存", "ja": "FP32 / FP16 / FP8 / FP4 で保存"}),
    ("01:23", {"ko": "3 근처 격자 간격 0.002", "en": "The 0.002 grid near 3", "zh": "3 附近间隔约 0.002", "ja": "3 付近の格子は約 0.002"},
     {"ko": "3.1387·3.1406·3.1426 사이로 3.14159가 떨어진다", "en": "3.14159 falls between 3.1387 / 3.1406 / 3.1426", "zh": "3.14159 夹在 3.1387 / 3.1406 / 3.1426 之间", "ja": "3.14159 は 3.1387 / 3.1406 / 3.1426 の間に落ちる"}),
    ("01:57", {"ko": "왜 굵으면 빠른가 — 2배", "en": "Why coarser is faster — ×2", "zh": "为什么粗反而快 — 翻一倍", "ja": "粗いほど速い理由 — 2 倍"},
     {"ko": "같은 회로에 4 / 8 / 16개", "en": "4 / 8 / 16 numbers per circuit", "zh": "同一电路塞 4 / 8 / 16 个", "ja": "同じ回路に 4 / 8 / 16 個"}),
    ("02:06", {"ko": "백서 부록 A: 419 / 838 / 1676", "en": "Appendix A: 419 / 838 / 1676", "zh": "白皮书附录 A：419 / 838 / 1676", "ja": "白書付録 A：419 / 838 / 1676"},
     {"ko": "희소 없음 기준", "en": "without sparsity", "zh": "不算稀疏", "ja": "スパース無し"}),
    ("02:14", {"ko": "공식 3352 = FP4 + 희소", "en": "Official 3352 = FP4 + sparsity", "zh": "官网 3352 = FP4 + 稀疏", "ja": "公式 3352 = FP4 + スパース"},
     {"ko": "419 대비 8배 = 4배 × 2배", "en": "8× over 419 = 4× × 2×", "zh": "比 419 大 8 倍 = 4 倍 × 2 倍", "ja": "419 比 8 倍 = 4 倍 × 2 倍"}),
    ("02:36", {"ko": "BF16 vs FP16", "en": "BF16 vs FP16", "zh": "BF16 与 FP16", "ja": "BF16 と FP16"},
     {"ko": "1/5/10 vs 1/8/7 · 65504 vs 3.4×10³⁸", "en": "1/5/10 vs 1/8/7 · 65504 vs 3.4×10³⁸", "zh": "1/5/10 对 1/8/7 · 65504 对 3.4×10³⁸", "ja": "1/5/10 対 1/8/7 · 65504 対 3.4×10³⁸"}),
    ("03:17", {"ko": "5090: FP16 = BF16 = 209.5", "en": "5090: FP16 = BF16 = 209.5", "zh": "5090：FP16 = BF16 = 209.5", "ja": "5090: FP16 = BF16 = 209.5"},
     {"ko": "백서, 같은 FP32 누산 기준", "en": "whitepaper, FP32 accumulate", "zh": "白皮书，同用 FP32 累加", "ja": "白書、同じ FP32 累算"}),
    ("03:20", {"ko": "어느 칸을 볼까 — 학습/추론", "en": "Which column — training vs inference", "zh": "该盯哪一栏 — 训练/推理", "ja": "どの列を見る — 学習/推論"},
     {"ko": "학습 BF16 · 추론 FP8·FP4", "en": "training BF16 · inference FP8/FP4", "zh": "训练 BF16 · 推理 FP8/FP4", "ja": "学習 BF16 · 推論 FP8/FP4"}),
    ("03:34", {"ko": "32B 모델: 64GB → 32GB → 16GB", "en": "32B model: 64 GB → 32 GB → 16 GB", "zh": "320 亿参数：64GB → 32GB → 16GB", "ja": "320 億パラメータ：64GB → 32GB → 16GB"},
     {"ko": "FP16은 안 들어가고 FP4는 들어간다", "en": "FP16 does not fit, FP4 does", "zh": "FP16 装不下，FP4 放得下", "ja": "FP16 は入らず、FP4 は入る"}),
    ("03:54", {"ko": "4090 백서 FP4 ‘미지원’", "en": "4090 whitepaper: FP4 unsupported", "zh": "4090 白皮书 FP4「不支持」", "ja": "4090 白書の FP4 は「非対応」"},
     {"ko": "세대 차이", "en": "a generation gap", "zh": "代际差异", "ja": "世代差"}),
    ("04:00", {"ko": "3352 vs 1321 — 다른 칸", "en": "3352 vs 1321 — different columns", "zh": "3352 对 1321 — 不同栏", "ja": "3352 対 1321 — 別の列"},
     {"ko": "FP4+희소 vs FP8+희소", "en": "FP4+sparsity vs FP8+sparsity", "zh": "FP4+稀疏 对 FP8+稀疏", "ja": "FP4+スパース 対 FP8+スパース"}),
    ("04:24", {"ko": "FP8 같은 칸: 838 vs 660 (+27%)", "en": "FP8 same column: 838 vs 660 (+27%)", "zh": "同栏 FP8：838 对 660（+27%）", "ja": "同じ列 FP8：838 対 660（+27%）"},
     {"ko": "두 질문 후 같은 칸 비교", "en": "ask two questions, then compare like for like", "zh": "先问两句，再放同一栏比", "ja": "二つ尋ねてから同じ列で比べる"}),
    ("04:39", {"ko": "정리 — 두 질문 규칙", "en": "Wrap-up — the two-question rule", "zh": "收束 — 两个问题", "ja": "まとめ — 二つの質問"},
     {"ko": "어느 정밀도? 희소는? 같은 칸으로", "en": "which precision? sparsity? same column", "zh": "哪个精度？带稀疏吗？同一栏", "ja": "どの精度？スパース？同じ列で"}),
]


def chapters_html(l):
    return "".join(
        f'<div class="tl-row"><span class="tl-time">{t}</span><span class="tl-title">{esc(v[l])}</span>'
        f'<span class="tl-desc">{esc(desc[l])}</span></div>' for t, v, desc in CH)


def td_tr(rows):
    return "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)


def page(l):
    d = T[l]
    pre = "" if l == "ko" else "../"
    toc = "".join(f'<a href="#{i}">{esc(t)}</a>' for i, t in d["toc"])
    kpis = "".join(f'<div class="kpi"><span class="v">{esc(v)}</span><span class="k">{esc(k)}</span></div>' for v, k in d["kpis"])

    sv1 = chartwrap(svg_step(d, d["cap_step"]), d["cap_step"])
    sv2 = chartwrap(svg_bits(d, d["cap_bits"]), d["cap_bits"])
    sv3 = chartwrap(svg_pi(d, d["cap_pi"]), d["cap_pi"])
    sv4 = chartwrap(svg_line(d, d["cap_line"]), d["cap_line"])
    sv5 = chartwrap(svg_pack(d, d["cap_pack"]), d["cap_pack"])
    sv6 = chartwrap(svg_eight(d, d["cap_eight"]), d["cap_eight"])
    sv7 = chartwrap(svg_bf16(d, d["cap_bf16"]), d["cap_bf16"])
    sv8 = chartwrap(svg_mem(d, d["cap_mem"]), d["cap_mem"])
    sv9 = chartwrap(svg_cmp(d, d["cap_cmp"]), d["cap_cmp"])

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
  <div class="timeline">{chapters_html(l)}</div>
</section>

<section id="s2">
  <h2><span class="num">02</span>{esc(d['s2_t'])}</h2>
  <p>{esc(d['s2_p1'])}</p>
  {sv1}
  <p>{esc(d['s2_p2'])}</p>
</section>

<section id="s3">
  <h2><span class="num">03</span>{esc(d['s3_t'])}</h2>
  <p>{esc(d['s3_p1'])}</p>
  {sv2}
  <p>{esc(d['s3_p2'])}</p>
</section>

<section id="s4">
  <h2><span class="num">04</span>{esc(d['s4_t'])}</h2>
  <p>{esc(d['s4_p1'])}</p>
  {sv3}
  <p>{esc(d['s4_p2'])}</p>
  {sv4}
  <p>{esc(d['s4_p3'])}</p>
  <div class="note">{esc(d['s4_note'])}</div>
</section>

<section id="s5">
  <h2><span class="num">05</span>{esc(d['s5_t'])}</h2>
  <p>{esc(d['s5_p1'])}</p>
  {sv5}
</section>

<section id="s6">
  <h2><span class="num">06</span>{esc(d['s6_t'])}</h2>
  <p>{esc(d['s6_p1'])}</p>
  {sv6}
  <p>{esc(d['s6_p2'])}</p>
</section>

<section id="s7">
  <h2><span class="num">07</span>{esc(d['s7_t'])}</h2>
  <p>{esc(d['s7_p1'])}</p>
  <p>{esc(d['s7_p2'])}</p>
  {sv7}
  <p>{esc(d['s7_p3'])}</p>
  <div class="note">{d['s7_note']}</div>
</section>

<section id="s8">
  <h2><span class="num">08</span>{esc(d['s8_t'])}</h2>
  <p>{esc(d['s8_p1'])}</p>
  {sv8}
  <p>{esc(d['s8_p2'])}</p>
</section>

<section id="s9">
  <h2><span class="num">09</span>{esc(d['s9_t'])}</h2>
  <p>{esc(d['s9_p1'])}</p>
  {sv9}
  <p>{esc(d['s9_p2'])}</p>
  <div class="note">{esc(d['s9_note'])}</div>
</section>

<section id="s10">
  <h2><span class="num">10</span>{esc(d['s10_t'])}</h2>
  <div class="tablewrap"><table>
    <thead><tr>{''.join(f'<th>{esc(h)}</th>' for h in d['s10_th'])}</tr></thead>
    <tbody>{td_tr(d['s10_rows'])}</tbody>
  </table></div>
</section>

<section id="anatom">
  <h2><span class="num">11</span>{esc(d['anatom_t'])}</h2>
  <p>{esc(d['anatom_p'])}</p>
  <div class="tablewrap"><table>
    <thead><tr>{''.join(f'<th>{esc(h)}</th>' for h in d['m_th'])}</tr></thead>
    <tbody>{''.join('<tr>' + f'<td>{esc(r[0])}</td><td class="num">{esc(r[1])}</td><td>{esc(r[2])}</td>' + '</tr>' for r in d['m_rows'])}</tbody>
  </table></div>
</section>

<section id="script">
  <h2><span class="num">12</span>{esc(d['script_t'])}</h2>
  <p>{esc(d['script_p'])}</p>
  <details class="script">
    <summary>{esc(d['script_sum'])}</summary>
    <div id="scriptBody"></div>
  </details>
</section>

<section id="refs">
  <h2><span class="num">13</span>{esc(d['refs_t'])}</h2>
  <p>{esc(d['refs_p'])}</p>
  <p><a href="{SRC_URL}" target="_blank" rel="noopener">{SRC_URL}</a></p>
  <ul>{''.join(f'<li>{esc(x)}</li>' for x in d['refs_li'])}</ul>
  <p class="small">{esc(d['cand'])}</p>
</section>

</main>
</div>
</div>

<footer>
  <div class="wrap">
    <div>{esc(d['footer_l'])}: <a href="{SRC_URL}" target="_blank" rel="noopener">阿悟学徒 (视频号)</a><br>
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


def main():
    rows = [{"ts": t, "l": v, "d": desc} for t, v, desc in CH]
    js = "window.VIDEO_ID = '';\nwindow.CONTENT = %s;\n" % json.dumps(
        {l: {"chapters": [[r["ts"], r["l"][l]] for r in rows], "frames": [], "models": {}} for l in LANGS},
        ensure_ascii=False, indent=1)
    (ROOT / "content.js").write_text(js, encoding="utf-8")
    for l in LANGS:
        out = ROOT / ("index.html" if l == "ko" else f"{l}/index.html")
        out.write_text(page(l), encoding="utf-8")
        print("wrote", out)


if __name__ == "__main__":
    main()
