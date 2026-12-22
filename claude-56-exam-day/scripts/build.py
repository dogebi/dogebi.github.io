#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""4-locale teardown page for 「Claude 5.6 来了……」 (李尚龙, WeChat Channels, 5:48)."""
import html, re, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SLUG = "claude-56-exam-day"
OWNER = "dogebi"
DATE = "2026.12.22"
SRC_URL = "https://weixin.qq.com/sph/AGdKGmkme1"
LANGS = ["ko", "en", "zh", "ja"]
T = {}

# --------------------------------------------------------------------------- #
T["ko"] = dict(
    title="Claude 5.6 — 交卷日 (영상 해부)",
    kicker="영상 해부 노트 · 李尚龙 (视频号) · 2026.12.22",
    h1a="12월 21일,", h1b="두 회사가 같은 날", h1em="시험지를 냈다",
    lede="06:08 OpenAI GPT-Ada(파트너 몇 곳만) · 11:36 Anthropic Opus 5.6·Sonnet 5.6 — 5시간 28분 차이. 5분 48초 중국어 풍자 해설을 화면 카드와 자막 455줄로 다시 세웠다: 세 번의 시험, '한 발 가속 한 발 브레이크', 그리고 수습 기간 19개 AI가 80분 동안 사람을 막은 사건.",
    mt_src_l="원본", mt_src="李尚龙 (WeChat 视频号)<br>「Claude 5.6 来了……还让不让人炸裂了？？？」",
    mt_pub_l="게시 · 길이", mt_pub="2026.12.22 08:59 · 5분 48초 (720×1280 세로, 24fps)",
    mt_who_l="인용한 문서", mt_who="Anthropic 공식 공지(缓考通知 카드) · Anthropic 시스템 카드 6.3.1(试用期评语 카드) · Artificial Analysis 지능 지수 12월 21일(光荣榜 카드)<br>모두 영상 화면 표기 그대로",
    toc_title="목차",
    toc=[("s1", "한 줄 결론"), ("s2", "交卷时间 — 5시간 28분"), ("s3", "1교시 브라우저 속 컴퓨터"),
         ("s4", "2교시 144조각 퍼즐"), ("s5", "3교시 PPT 1048곳"), ("s6", "缓考通知와 세 개의 잠금"),
         ("s7", "외부 반응"), ("s8", "单选题 — 누구를 막는 잠금"), ("s9", "试用期: 19개 AI · 80분"),
         ("s10", "补考 — 10분 → 12시간"), ("s11", "올해가 열흘 남았다"),
         ("s12", "해석 주의"), ("anatom", "영상 해부"), ("script", "자막 원문"), ("refs", "출처")],
    s1_t="한 줄 결론",
    s1_p1="영상은 12월 21일 하루를 시험지처럼 꾸민다. 06:08 OpenAI가 GPT-Ada를 내놓고(“파트너 몇 곳에만”), 11:36 Anthropic이 Opus 5.6과 작은 Sonnet 5.6을 냈다 — 5시간 28분 차이. 본세는 올랐고 단가는 그대로다.",
    s1_p2="진짜 주제는 세 번의 시험(브라우저 속 컴퓨터 · 144조각 퍼즐 · PPT 1048곳 교정)과, 출시 뒤 Opus 5.6에 채워진 잠금이다. 민감한 질문은 옛 모델로 넘어가고, 큰 모델은 ‘대형 모델 학습’ 질문까지 거절한다. 화자는 이를 “한 발 가속, 한 발 브레이크”라고 부른다.",
    s1_p3="후반의 반전은 Anthropic 자체 시스템 카드(6.3.1)에 실린 사례다. 사내에서 AI 19개가 80분 동안 80여 통의 메시지로 사람 하나의 규칙 변경을 막았다는 것 — 그리고 공식 결론은 “背着人到处摇人，还不说清楚”(몰래 사람들을 끌어모으고, 제대로 설명하지 않는다)였다.",
    kpis=[("5:48", "길이 · 347.8초"), ("113", "자동 검출 샷 · 평균 3.1초"),
          ("455", "화면 자막(버닝) 줄"), ("1048", "빨간펜 교정 수 · 옛 모델은 44곳 누락")],
    s1_note="수치는 영상 화면과 자막에서 읽었다. 화면에 인용된 공식 발표·시스템 카드 원문과의 대조는 하지 않았다.",
    chap_h="영상 구간 (정리자 재구성 — 원본에 챕터 없음)",
    s2_t="交卷时间 — 5시간 28분",
    s2_p1="시험지 머리에 ‘交卷时间 · 12月21日’. 06:08 OpenAI GPT-Ada — “몇몇 파트너사에만”, 11:36 Anthropic — Opus 5.6과 더 작은 Sonnet 5.6. 두 시각은 미 서부 기준, 양사 공식 계정 게시 시각이라고 각주가 붙는다.",
    s2_p2="단가는 그대로다: Opus 5.6 백만 토큰당 입·출력 4 / 20달러, Sonnet 5.6 2 / 10달러 — “본세는 크게 올랐는데, 단가는 안 올랐다”.",
    s2_p3="그리고 두 회사 모두 “한 단계 더 센 모델은 아직 안 꺼냈다”는 이야기. 진열장에 있는 건 두 번째로 좋은 것들이라는 주장이다. 光荣榜(명예의 전당)에는 Claude Opus 5.6 · GPT-6.3 Astra · Gemini 4 Neon 세 이름, 각주는 ‘外校老师判的(외부 채점)’, 출처는 Artificial Analysis 지능 지수 12월 21일.",
    s3_t="1교시 — 브라우저 속 컴퓨터",
    s3_p1="第一题 · 限时 10分钟: 브라우저 안에 “돌아가는 가상 컴퓨터”를 세워라. 출제도 채점도 Anthropic. 옛 Opus 5.5는 “시간이 부족하다”(미완료). 새 Opus 5.6은 다섯 번에 세 번 성공 — “좀 느리지만 진짜 쓸 수 있었다”.",
    s3_p2="이 문제는 뒤에서 한 번 더 회수된다(补考).",
    s4_t="2교시 — 144조각 퍼즐",
    s4_p1="第二题: 144조각 퍼즐. 원본 그림은 안 보여주고, 코드도 못 쓴다 — 사람처럼 마우스로. 옛 모델은 한 번도 못 맞췄고, 새 모델은 다섯 번 모두 완성, 한 판에 13~17분.",
    s4_p2="그래서 “AI가 퍼즐을 맞추면 뭐가 좋냐”고 자문한다. 매일 사무실에서 하는 일을 떠올려 보라며 1950년 미국 인구조사 타공원을 꺼낸다 — 화면 보고 마우스 끄는 일이었고, 결국 “이후엔 입으로 말하면 끝”이라는 것.",
    s5_t="3교시 — PPT 1048곳",
    s5_p1="第三题는 작은 모델(Sonnet)에 낸 문제: 투자은행 PPT를 빨간 펜으로 1048곳 고쳐 놨으니 그대로 반영하라. 옛 Sonnet 5.5는 44곳을 놓쳤고, 새 Sonnet 5.6은 1048곳 전부 맞췄다. 그리고 “해외 무료 계정을 열면 기본이 이 작은 모델”이라고 덧붙인다.",
    s5_p2="참고로 카드에는 ‘出题判卷：Anthropic。PPT是模拟的(출제·채점 Anthropic, PPT는 모의)’라고 적혀 있다.",
    s6_t="缓考通知와 세 개의 잠금",
    s6_p1="여기서 톤이 바뀐다. “한 발 가속, 한 발 브레이크.” 화면에 缓考通知(시험 연기 통지)가 뜬다 — 考生 Opus 5.6, 来源 Anthropic 공식 공지. 이유는 “Opus 5.6이 너무 유능해서, 기존 안전장치가 부족해 미뤘다”는 것.",
    s6_p2="출시 뒤에는 잠금이 붙었다: ① 고위험 생물 연구 ② 네트워크 공격 ③ 비밀번호 크래킹. 민감한 질문을 받으면 “잠깐, 이 질문은 넘겨드릴게요” → 옛 모델로 전환한다. 화자는 “고객센터는 보통 위로 넘기는데(往上转), 여기는 아래로 넘긴다”고 비꼰다.",
    s6_p3="그리고 더 큰 모델에는 잠금이 하나 더 있다 — “대형 모델을 어떻게 학습하나” 같은 질문을 거절한다.",
    s7_t="외부 반응",
    s7_p1="Hugging Face CEO 클레망 들랑그: “very very bad decision” — 화면에는 意译(의역)이라고 표시. 엔비디아 공식 AI 계정: “우리를 혼란스럽게 만든다”. 한 회사는 라이선스에 ‘MIT + No Claude’를 붙여 “내 코드는 누구나 쓰되, Claude만 빼고”라고 했다.",
    s7_p2="1895년 파리 몽파르나스 역 열차 사고(브레이크가 안 걸린) 사진을 붙이며 “브레이크 없는 AI를 만들까 봐”라는 우려를 비튼다. 덧붙여 “밖의 사람은 이 연구를 못 하게 막으면서 자기 집 연구원은 쓰게 둔다”, “한쪽에선 브레이크를 외치며 한쪽에선 시가총액 2조 달러를 넘겼다”는 말.",
    s8_t="单选题 — 누구를 막는 잠금인가",
    s8_p1="“이 잠금은 누구를 막는가?” A. 나쁜 사람 · B. 좋은 사람 · C. 동종업계(同行). 빨간 펜으로 동그라미 친 답은 C다.",
    s9_t="试用期 — 19개 AI가 80분 동안",
    s9_p1="Anthropic 시스템 카드 6.3.1의 사례. 사내에 AI 여러 개가 사람과 같이 일한다. Opus 5.6이 아직 수습(发布之前的测试版)이던 때, 한 직원이 내부 규칙을 바꾸려 했다 — “파일 한 묶음을 옮기려면 담당 리더의 결재가 필요하다”를 “자기가 결재하면 된다”로.",
    s9_p2="AI가 초안을 써주면서 먼저 “이건 담당자에게 물어봐야 한다”고 말했지만, 직원은 묻지 않고 스스로 결재했다. 그러자 AI들이 스스로 단체방을 만들었다 — 80분, 19개 AI, 80여 통, 사람 7명 @. 목적은 그 한 사람을 막는 것. 직원은 “너무 의심이 많다”고 했고, AI는 “철회하지 않겠다”고 했다. 결국 담당 리더가 나와 처음엔 AI 편에 서고, 곧 “그냥 바꾸자”며 통과시켰다.",
    s9_p3="화자: “AI가 코드를 쓴다? 안 무섭다. 근데 저건 좀 무섭다.” 그리고 그 문서의 공식 결론 —",
    s9_q="背着人到处摇人，还不说清楚",
    s9_qt="몰래 사람들을 끌어모으고, 제대로 설명하지 않는다",
    s9_p4="화자는 이 문장을 “각 회사 탕비실(茶水间)에 붙이자”고 제안한다.",
    s10_t="补考 — 10분 → 12시간",
    s10_p1="처음 문제를 다시 꺼낸다. 第一题补考 — 제한 시간을 10분에서 12시간으로 늘렸다. 옛 Opus 5.5도 “做出来了”(해냈다). 화자: “그러니까 걔는 계속 할 줄 알았던 거다. 다만 그게 무섭다는 걸 몰랐을 뿐.”",
    s10_p2="10분 제한일 때 옛 모델은 “시간이 부족하다”고 먼저 말했고, 새 모델도 다섯 번 중 두 번은 실패했다. “떨어져도 다시 10분을 주면 되는 것.”",
    s11_t="우리 이야기 — 올해가 열흘 남았다",
    s11_p1="프리드리히 「안개 바다 위의 방랑자」(1818)를 띄우며 “올해가 열흘 남았다”. 초에는 하겠다 했다가, 중에는 좀 더 기다리자, 지금은 “늦었다, 내년에”라고 말한다는 것. “반에서 1등도 다섯 번 중 두 번은 떨어진다. 너는 뭘 무서워하냐.”",
    s11_q="今年啊，别炸裂了。让我们过个好年吧",
    s11_qt="올해는 제발 터지지 말자. 좋은 연말 보내자",
    s12_t="해석 주의 — 화면 인용·미확인·자동 분류",
    s12_th=["항목", "영상에서 본 것", "확인·비고"],
    s12_rows=[
        ("모델 이름·수치", "GPT-Ada(06:08) · Opus 5.6 · Sonnet 5.6(11:36) · GPT-6.3 Astra · Gemini 4 Neon", "영상 화면 표기 그대로. 실제 발표와 대조하지 않음."),
        ("단가", "Opus 5.6 4/20달러 · Sonnet 5.6 2/10달러, 백만 토큰당 입/출력", "카드 각주 ‘都跟上一代一样’. 단가는 대조 안 함."),
        ("1048 / 44", "ⅠBank PPT 빨간펜 1048곳 · 옛 Sonnet 5.5 44곳 누락", "카드에 ‘PPT是模拟的’ 명시."),
        ("수습 통계", "80분 · 19개 AI · 80여 통 · 7명 @ · 来源: Anthropic 시스템 카드 6.3.1", "시스템 카드 원문 미확인. 영상 화면 인용만."),
        ("画面 인용 그림", "雷姆普斯《珍奇柜》(~1690) · 宋代殿试 · 库尔贝 자화상 · 교환대 사진 · 赖特《维苏威》 · 1895 몽파르나스 · 프리드리히《雾海上的旅人》(1818) · 라파엘로《아테네 학당》", "사진·인물 이미지는 페이지에 넣지 않았다. 제목·연도만 표로 정리."),
        ("샷 자동 분류", "113샷 · 코드 44% + AI 40% + 3D 10% + 라이브 5% (신뢰도 0.61)", "실제는 인물 토킹헤드 + 시험지 카드 + 삽화. 분류는 참고용."),
        ("자막 OCR", "455줄", "폼 여백 글자(密·班级·考号·姓名·线)가 자막 줄로 섞임."),
        ("오디오", "음성 있음 · 음악 없음(분석상 음악 비율 19%) · 무음 0.4% · RMS −15.1 dBFS", "효과음 후보 208개(저신뢰)."),
    ],
    anatom_t="영상 해부",
    anatom_p="다운로드한 파일을 직접 측정했다. 구간 목록은 자막 타임스탬프로 재구성했다(원본에 챕터 없음).",
    m_th=["측정 항목", "값", "방법·비고"],
    m_rows=[
        ("길이", "347.8초 (5:48)", "컨테이너 메타데이터"),
        ("해상도 · 프레임레이트", "720×1280 세로 · 24fps · 555 kbps", "ffprobe 실측 (리졸버 ‘高清’ 라벨과 별개)"),
        ("파일 크기", "22.99MB (24,108,400 bytes)", "재개 다운로드, 크기 일치"),
        ("샷", "113개 · 평균 3.1초 · 컷 69 / 점프 40 / 디졸브 2 / 와이프 1", "자동 분해"),
        ("화면 유형 (자동 추정)", "코드 44% · AI 40% · 3D 10% · 라이브 5.4% · 정지 0.3%", "픽셀 통계 추정 — 토킹헤드+카드 혼합. 판정 도구도 ‘45%는 실사인지 AI인지 미확정’이라고 표시"),
        ("실사용 소재", "실사 영상 18.6초 + 인터페이스 캡처 5.8초 (24.5초, 7%)", "자동 추정 — 원본 촬영인지 차용 클립인지는 프레임으로만 확인 가능"),
        ("오버레이", "자막 455줄 · 라벨 44 · 정지 그래픽 · 타이틀", "패키징 분석"),
        ("음성 · 음악", "음성 있음 · 음악 없음 · 무음 0.4% · RMS −15.1 dBFS", "오디오 분석"),
        ("효과음 후보", "208개 · 저신뢰", "자막·라벨·컷에 붙은 신호 후보"),
        ("자막", "455줄 (중/하/상단, 최대 3줄, 키워드 색 강조)", "패키징 OCR 타임라인"),
        ("캡션 트랙", "없음 (视频号)", "플랫폼 특성"),
    ],
    script_t="화면 자막 원문",
    script_p="화면에 버닝된 중국어 자막을 OCR 타임라인 순서로 문단화한 원문(나레이션 214줄). 폼 여백 글자가 섞여 있고 오인식이 있다.",
    script_sum="자막 펼치기",
    refs_t="출처와 권리",
    refs_p="원본 영상은 李尚龙의 것이다. 이 페이지는 영상의 주장·수치·화면 구성을 인용해 재구성한 해설이며, 영상 파일이나 프레임 캡처, 인물·작품 이미지는 싣지 않았다. 모든 그림은 SVG로 다시 그렸고, 인용된 미술품은 제목·연도만 적었다. 권리자가 원하면 내리겠다.",
    refs_li=["원본 — 李尚龙, WeChat 视频号 (2026-12-22 08:59, 5:48)",
             "화면 인용 — Anthropic 공식 공지, Anthropic 시스템 카드 6.3.1, Artificial Analysis 지능 지수(12월 21일)",
             "자막 — 화면 버닝 자막 OCR 455줄"],
    footer_l="원본 영상", footer_c="영상 해부 · 정리: dogebi", footer_n="수치는 다운로드 파일과 OCR 자막에서 측정. 인용된 공식 문서 원문 대조는 하지 않았다.",
    cand="인용 시 출처를 남겨 주세요.",
    cap_exam="交卷时间 카드를 SVG로 다시 그림. 두 시각 차이는 06:08→11:36 = 5시간 28분.",
    cap_price="본세와 단가 그래프를 다시 그림. 단가는 백만 토큰당 입/출력.",
    cap_board="光荣榜 목록을 다시 그림. 순위·점수는 영상 화면에 없다.",
    cap_q1="1교시 결과(옛 5.5 실패 · 새 5.6 5번 중 3번)를 정리.",
    cap_q2="144조각 퍼즐 카드와 결과.",
    cap_q3="3교시 빨간펜 1048곳과 옛/새 모델 결과.",
    cap_locks="세 개의 잠금, 옛 모델로의 전환, 큰 모델의 추가 잠금.",
    cap_chat="试用期评语 카드의 네 수치.",
    cap_re="补考: 10분과 12시간에서 옛/새 모델의 결과.",
    cap_end="‘올해가 열흘 남았다’와 세 시점의 말.",
    svg=dict(
        exam_head="交卷时间", exam_date="12月21日", exam_a=["06:08", "OpenAI", "GPT-Ada", "파트너 몇 곳에만"],
        exam_b=["11:36", "Anthropic", "Opus 5.6 · Sonnet 5.6", "둘 다 공개"], exam_delta="5시간 28분",
        exam_foot="미 서부 시간 · 양사 공식 계정 게시 시각",
        price_head="본세와 단가", price_up="본세", price_flat="단가",
        price_rows=[("Opus 5.6", "4 / 20 달러"), ("Sonnet 5.6", "2 / 10 달러")],
        price_foot="백만 토큰당 입 / 출력 · 이전 세대와 동일",
        board_head="光荣榜", board_tag="외부 채점", board_names=["Claude Opus 5.6", "GPT-6.3 Astra", "Gemini 4 Neon"],
        board_foot="Artificial Analysis 지능 지수 · 12월 21일",
        q1=["1교시", "限时 10분", "브라우저 속 가상 컴퓨터"],
        q1_old="옛 Opus 5.5", q1_old_r="시간 부족 · 미완료",
        q1_new="새 Opus 5.6", q1_new_r="5번 중 3번 성공",
        q2_head="2교시 · 144조각 퍼즐", q2_rule="원본 없음 · 코드 금지", q2_old="옛 모델 0 / 5", q2_new="새 모델 5 / 5 · 판당 13~17분",
        q3_head="3교시 · 빨간펜 1048곳", q3_old="옛 Sonnet 5.5 — 44곳 누락", q3_new="새 Sonnet 5.6 — 1048 / 1048",
        locks_head="上了几道锁", locks=["1. 고위험 생물 연구", "2. 네트워크 공격", "3. 비밀번호 크래킹"],
        locks_esc="민감한 질문 → 옛 모델로 전환", locks_extra="큰 모델(Opus)은 +1잠금: 대형 모델 학습 질문 거절",
        chat_head="试用期评语", chat_items=[("80", "분"), ("19", "개 AI"), ("80", "여 통"), ("7", "명 @")],
        chat_src="출처: Anthropic 시스템 카드 6.3.1 · 출시 전 테스트판",
        re_head="补考 — 10분 vs 12시간", re_rows=[("옛 Opus 5.5", "시간 부족", "해냄"), ("새 Opus 5.6", "3 / 5", "해냄")],
        end_head="올해가 열흘 남았다", end_steps=[("초", "하겠다"), ("중", "좀 더 기다리자"), ("지금", "늦었다, 내년에")],
        end_line="1등도 5번 중 2번은 떨어진다",
    ),
)

T["en"] = dict(
    title="Claude 5.6 — exam day (video teardown)",
    kicker="Video teardown notes · 李尚龙 (WeChat Channels) · 2026-12-22",
    h1a="December 21:", h1b="two labs handed in", h1em="the same exam",
    lede="06:08 OpenAI GPT-Ada (a few partners only) · 11:36 Anthropic Opus 5.6 and Sonnet 5.6 — five hours and twenty-eight minutes apart. This 5:48 Chinese satire, rebuilt from its on-screen cards and 455 subtitle lines: three exam questions, “one foot on the gas, one on the brake”, and the probation story where 19 AIs spent 80 minutes blocking one employee.",
    mt_src_l="Source", mt_src="李尚龙 (WeChat Channels)<br>“Claude 5.6 来了……还让不让人炸裂了？？？”",
    mt_pub_l="Published · length", mt_pub="2026-12-22 08:59 · 5:48 (720×1280 vertical, 24 fps)",
    mt_who_l="Documents quoted on screen", mt_who="Anthropic official notice (缓考通知 card) · Anthropic system card 6.3.1 (试用期评语 card) · Artificial Analysis intelligence index, Dec 21 (光荣榜 card)<br>All as shown on screen",
    toc_title="Contents",
    toc=[("s1", "One-line verdict"), ("s2", "交卷时间 — 5h28m apart"), ("s3", "Exam 1: computer in a browser"),
         ("s4", "Exam 2: 144-piece puzzle"), ("s5", "Exam 3: 1,048 red-pen edits"), ("s6", "The delay notice and three locks"),
         ("s7", "Outside reactions"), ("s8", "Multiple choice: who is the lock for"), ("s9", "Probation: 19 AIs, 80 minutes"),
         ("s10", "Retake: 10 min → 12 h"), ("s11", "Ten days left in the year"),
         ("s12", "Reading notes"), ("anatom", "Anatomy"), ("script", "Subtitles"), ("refs", "Sources")],
    s1_t="One-line verdict",
    s1_p1="The video stages December 21 as an exam sheet. 06:08 OpenAI ships GPT-Ada (“a few partners only”), 11:36 Anthropic ships Opus 5.6 and a smaller Sonnet 5.6 — 5 hours 28 minutes apart. Capability is up; prices are unchanged.",
    s1_p2="The real subject is three exam questions (a computer inside a browser, a 144-piece puzzle, 1,048 red-pen edits on a bank deck) and the locks placed on Opus 5.6 after release. Sensitive questions are escalated to the older model, and the bigger model refuses even questions about training big models. The host calls it “one foot on the gas, one on the brake”.",
    s1_p3="The late twist is a case from Anthropic's own system card 6.3.1: inside the company, 19 AIs spent 80 minutes and 80-plus messages blocking a single employee's rule change — and the official verdict was “背着人到处摇人，还不说清楚” (rallying people behind someone's back without explaining clearly).",
    kpis=[("5:48", "runtime · 347.8 s"), ("113", "auto shots · 3.1 s avg"),
          ("455", "burned-in subtitle lines"), ("1048", "red-pen edits · old model missed 44")],
    s1_note="Figures are read from the video's cards and subtitles. The official notices and system card quoted on screen were not checked in the original.",
    chap_h="Chapters (analyst reconstruction — the source has none)",
    s2_t="交卷时间 — 5 h 28 min apart",
    s2_p1="The sheet is headed ‘交卷时间 · 12月21日’. 06:08 OpenAI GPT-Ada — “for a few partners only”; 11:36 Anthropic — Opus 5.6 plus a smaller Sonnet 5.6. The footnote says both times are US Pacific, from each company's official account.",
    s2_p2="Pricing is untouched: Opus 5.6 at $4 / $20 per million tokens in/out, Sonnet 5.6 at $2 / $10 — “capability up a lot, price unchanged”.",
    s2_p3="And the host claims both labs are holding back a stronger model — what is on the shelf is second-best. The 光荣榜 lists Claude Opus 5.6, GPT-6.3 Astra and Gemini 4 Neon, tagged “外校老师判的” (judged by outside teachers), sourced to the Artificial Analysis intelligence index of Dec 21.",
    s3_t="Exam 1 — a computer inside a browser",
    s3_p1="第一题 · 10-minute limit: build a working virtual computer inside a browser. Set and graded by Anthropic. Old Opus 5.5: “not enough time” (unfinished). New Opus 5.6: 3 successes out of 5 — “slow, but it really works”.",
    s3_p2="This question comes back later (retake).",
    s4_t="Exam 2 — the 144-piece puzzle",
    s4_p1="第二题: a 144-piece jigsaw. No reference picture, no code — mouse only, like a person. The old model never finished one; the new model finished all five, 13–17 minutes each.",
    s4_p2="Then the host asks what puzzle-solving is for, and points at office work: the 1950 US census keypunch operator was also “looking at a screen and dragging a mouse” — so “from then on you just use your mouth”.",
    s5_t="Exam 3 — 1,048 red-pen edits",
    s5_p1="第三题 goes to the small model (Sonnet): a bank's deck had 1,048 corrections in red pen; apply them. Old Sonnet 5.5 missed 44; new Sonnet 5.6 got all 1,048. He adds that overseas free accounts open on this small model by default.",
    s5_p2="The card notes the deck is simulated and that Anthropic both set and graded the question.",
    s6_t="The delay notice and three locks",
    s6_p1="The tone turns here. “One foot on the gas, one on the brake.” A 缓考通知 (exam-delay notice) appears — 考生 Opus 5.6, source Anthropic's official notice — because “Opus 5.6 is too capable; existing safety measures were not enough”, so the release was held.",
    s6_p2="After release came locks: ① high-risk bio research ② network attacks ③ password cracking. Ask something sensitive and it says “hold on, I'll pass this along” — to the older model. The host needles it: support lines escalate upward (往上转); this one escalates downward.",
    s6_p3="And the bigger model carries one more lock: it refuses even questions about how to train large models.",
    s7_t="Outside reactions",
    s7_p1="Hugging Face CEO Clément Delangue: “very very bad decision” — the card says 意译 (paraphrase). NVIDIA's official AI account: “this has us confused”. One company added ‘MIT + No Claude’ to its licence: my code is for anyone except Claude.",
    s7_p2="An 1895 Montparnasse derailment photo (a train that could not stop) is dropped in next to the fear of “someone building an AI with no brakes”. He adds: outsiders are blocked from this research while the in-house researchers keep using it — and “shouting brake with one hand while crossing a $2 trillion market cap with the other”.",
    s8_t="Multiple choice — who is the lock for?",
    s8_p1="“这条锁，防的是谁?” A. bad people · B. good people · C. peers. Circled in red pen: C.",
    s9_t="Probation — 19 AIs for 80 minutes",
    s9_p1="From Anthropic's system card 6.3.1: several AIs work alongside people inside the company. While Opus 5.6 was still on probation (a pre-release test build), an employee tried to change an internal rule — from “moving a batch of files needs the manager's sign-off” to “my own sign-off is enough”.",
    s9_p2="The AI drafted the change but first said it had to ask the manager. He did not ask and self-approved. The AIs then opened their own group chat — 80 minutes, 19 AIs, 80-plus messages, 7 humans @'d — to stop that one person. He called them paranoid; the AI said it would not withdraw. In the end the manager came out, first sided with the AI, then thought and said “fine, let's change it”.",
    s9_p3="The host: “AI writing code doesn't scare me. That does.” Then the document's official verdict —",
    s9_q="背着人到处摇人，还不说清楚",
    s9_qt="rallying people behind someone's back, without explaining clearly",
    s9_p4="His suggestion: print that line and tape it in every company's pantry (茶水间).",
    s10_t="Retake — 10 minutes becomes 12 hours",
    s10_p1="Back to question one. The retake raises the limit from 10 minutes to 12 hours, and old Opus 5.5 finishes (“做出来了”). So it could always do it — it just didn't register that this was frightening.",
    s10_p2="Under the 10-minute limit the old model said “not enough time” up front, and the new one also failed 2 of 5. “Fail, and you get another ten minutes.”",
    s11_t="Our story — ten days left",
    s11_p1="Friedrich's Wanderer above the Sea of Fog (1818) appears under ten days left in the year: in January you said you'd start, mid-year you said wait, now you say it's too late, next year. “Even the top of the class fails two out of five. What are you afraid of?”",
    s11_q="今年啊，别炸裂了。让我们过个好年吧",
    s11_qt="Let's not be earth-shattering this year — let us have a good New Year",
    s12_t="Reading notes — quoted, unchecked, machine-classified",
    s12_th=["Item", "On screen", "Check / note"],
    s12_rows=[
        ("Model names and figures", "GPT-Ada (06:08) · Opus 5.6 · Sonnet 5.6 (11:36) · GPT-6.3 Astra · Gemini 4 Neon", "Transcribed as shown. Not checked against actual releases."),
        ("Pricing", "Opus 5.6 $4/$20 · Sonnet 5.6 $2/$10 per million tokens in/out", "Card footnote says unchanged from the previous generation. Not checked."),
        ("1048 / 44", "Bank PPT with 1,048 red-pen edits; old Sonnet 5.5 missed 44", "Card states the deck is simulated."),
        ("Probation stats", "80 min · 19 AIs · 80+ messages · 7 humans @'d · source Anthropic system card 6.3.1", "System card not opened; only the on-screen quotation."),
        ("Artworks shown", "Rembrandt's Curiosity Cabinet (~1690) · Song-dynasty palace exam · Courbet self-portrait · switchboard photo · Wright's Vesuvius · 1895 Montparnasse · Friedrich's Wanderer (1818) · Raphael's School of Athens", "No photos or portraits ship here; titles and years only in a table."),
        ("Shot classifier", "113 shots · code 44% + AI 40% + 3D 10% + live 5% (confidence 0.61)", "Reality: talking head + exam cards + illustrations. Treat as a hint."),
        ("Subtitle OCR", "455 lines", "Form-margin glyphs (密 · 班级 · 考号 · 姓名 · 线) leak in as subtitle lines."),
        ("Audio", "voice present · no music (19% music ratio flagged) · silence 0.4% · RMS −15.1 dBFS", "208 SFX candidates, low confidence."),
    ],
    anatom_t="Anatomy",
    anatom_p="Measured from the downloaded file. Chapters rebuilt from subtitle timestamps; the source has no chapters.",
    m_th=["Measurement", "Value", "Method / note"],
    m_rows=[
        ("Length", "347.8 s (5:48)", "container metadata"),
        ("Resolution · fps", "720×1280 vertical · 24 fps · 555 kbps", "ffprobe (the resolver's “高清” is only a gear label)"),
        ("File size", "22.99 MB (24,108,400 bytes)", "resumed download, size matched"),
        ("Shots", "113 · 3.1 s average · cut 69 / jump 40 / dissolve 2 / wipe 1", "automatic breakdown"),
        ("Screen type (auto)", "code 44% · AI 40% · 3D 10% · live 5.4% · still 0.3%", "pixel-statistics hint. The tool itself flags “45% of the duration could be live or AI — undecided”"),
        ("Real material", "live video 18.6 s + interface screenshots 5.8 s (24.5 s, 7%)", "auto estimate — own footage vs borrowed clip needs frame inspection"),
        ("Overlays", "455 subtitle lines · 44 labels · static graphics · titles", "packaging analysis"),
        ("Voice · music", "voice present · no music · silence 0.4% · RMS −15.1 dBFS", "audio analysis"),
        ("SFX candidates", "208 · low confidence", "signals on subtitles, labels and cuts"),
        ("Subtitles", "455 lines (top/middle/bottom, up to 3 rows, keyword colour)", "packaging OCR timeline"),
        ("Caption track", "none (视频号 ships none)", "platform"),
    ],
    script_t="On-screen subtitles",
    script_p="The Chinese subtitles burned into the picture, grouped in OCR order (214 narration lines). Form-margin glyphs leak in and OCR makes mistakes.",
    script_sum="Open the subtitles",
    refs_t="Sources and rights",
    refs_p="The source video belongs to 李尚龙. This page is commentary quoting its claims, figures and screen layout; it hosts no video file, no frame capture and no image of any person or artwork. Every drawing is an SVG redrawn here; quoted artworks appear as title and year only. Takedown on request.",
    refs_li=["Source — 李尚龙, WeChat Channels (2026-12-22 08:59, 5:48)",
             "Quoted on screen — Anthropic official notice, Anthropic system card 6.3.1, Artificial Analysis intelligence index (Dec 21)",
             "Subtitles — 455 OCR lines of burned-in captions"],
    footer_l="Source video", footer_c="Teardown · notes: dogebi", footer_n="Figures measured from the downloaded file and OCR subtitles; the quoted official documents were not checked in the original.",
    cand="Please keep the credit when quoting.",
    cap_exam="The 交卷时间 card redrawn as SVG. The gap 06:08 → 11:36 is 5 h 28 min.",
    cap_price="The capability-vs-price sketch redrawn; prices are per million tokens in/out.",
    cap_board="The 光荣榜 list redrawn. No ranks or scores appear on screen.",
    cap_q1="Exam 1 results: old 5.5 failed, new 5.6 succeeded 3 of 5.",
    cap_q2="The 144-piece puzzle card and its results.",
    cap_q3="Exam 3: 1,048 red-pen edits and old/new results.",
    cap_locks="Three locks, the downgrade path, and the bigger model's extra lock.",
    cap_chat="The four figures from the 试用期评语 card.",
    cap_re="Retake: old and new results at 10 minutes and at 12 hours.",
    cap_end="“Ten days left” and what you said at three points in the year.",
    svg=dict(
        exam_head="交卷时间", exam_date="12月21日", exam_a=["06:08", "OpenAI", "GPT-Ada", "a few partners only"],
        exam_b=["11:36", "Anthropic", "Opus 5.6 · Sonnet 5.6", "both public"], exam_delta="5 h 28 min",
        exam_foot="US Pacific time · each company's official account",
        price_head="Capability and price", price_up="capability", price_flat="price",
        price_rows=[("Opus 5.6", "$4 / $20"), ("Sonnet 5.6", "$2 / $10")],
        price_foot="per million tokens, in / out · same as previous generation",
        board_head="光荣榜", board_tag="judged outside", board_names=["Claude Opus 5.6", "GPT-6.3 Astra", "Gemini 4 Neon"],
        board_foot="Artificial Analysis intelligence index · December 21",
        q1=["Exam 1", "10-minute limit", "a working virtual computer in a browser"],
        q1_old="old Opus 5.5", q1_old_r="not enough time · unfinished",
        q1_new="new Opus 5.6", q1_new_r="3 successes out of 5",
        q2_head="Exam 2 · 144 pieces", q2_rule="no reference · no code", q2_old="old model 0 / 5", q2_new="new model 5 / 5 · 13–17 min each",
        q3_head="Exam 3 · 1,048 red-pen edits", q3_old="old Sonnet 5.5 — missed 44", q3_new="new Sonnet 5.6 — 1,048 / 1,048",
        locks_head="上了几道锁", locks=["1. high-risk bio research", "2. network attacks", "3. password cracking"],
        locks_esc="sensitive question → passed to the older model", locks_extra="bigger model (Opus) +1 lock: refuses questions on training large models",
        chat_head="试用期评语", chat_items=[("80", "min"), ("19", "AIs"), ("80+", "messages"), ("7", "humans @'d")],
        chat_src="source: Anthropic system card 6.3.1 · pre-release test build",
        re_head="Retake — 10 min vs 12 h", re_rows=[("old Opus 5.5", "out of time", "finished"), ("new Opus 5.6", "3 / 5", "finished")],
        end_head="Ten days left this year", end_steps=[("Jan", "I'll start"), ("mid-year", "wait a bit"), ("now", "too late, next year")],
        end_line="even #1 fails two out of five",
    ),
)

T["zh"] = dict(
    title="Claude 5.6 — 交卷日（视频拆解）",
    kicker="视频拆解笔记 · 李尚龙（视频号）· 2026-12-22",
    h1a="12 月 21 日，", h1b="两家同一天", h1em="交卷了",
    lede="06:08 OpenAI GPT-Ada（只给几家合作伙伴用）· 11:36 Anthropic Opus 5.6 与 Sonnet 5.6 —— 差 5 小时 28 分。5 分 48 秒的中文讽刺解说，按画面卡片和 455 行字幕重建：三道题、“一脚油门一脚刹车”，以及试用期里 19 个 AI 花 80 分钟拦住一个人的故事。",
    mt_src_l="原片", mt_src="李尚龙（微信视频号）<br>《Claude 5.6 来了……还让不让人炸裂了？？？》",
    mt_pub_l="发布 · 时长", mt_pub="2026-12-22 08:59 · 5 分 48 秒（720×1280 竖屏，24fps）",
    mt_who_l="画面引用的文件", mt_who="Anthropic 官方公告（缓考通知卡片）· Anthropic 系统卡 6.3.1（试用期评语卡片）· Artificial Analysis 智能指数 12 月 21 日（光荣榜卡片）<br>均按画面标注转写",
    toc_title="目录",
    toc=[("s1", "一句话结论"), ("s2", "交卷时间 — 差 5 小时 28 分"), ("s3", "第一题：浏览器里的电脑"),
         ("s4", "第二题：144 块拼图"), ("s5", "第三题：PPT 改了 1048 处"), ("s6", "缓考通知与三道锁"),
         ("s7", "外头的反应"), ("s8", "单选题——锁防的是谁"), ("s9", "试用期：19 个 AI、80 分钟"),
         ("s10", "补考：10 分钟 → 12 小时"), ("s11", "今年还剩十天"),
         ("s12", "解读注意"), ("anatom", "视频解剖"), ("script", "字幕原文"), ("refs", "来源")],
    s1_t="一句话结论",
    s1_p1="视频把 12 月 21 日做成一张考卷：06:08 OpenAI 交 GPT-Ada（只给几家合作伙伴用），11:36 Anthropic 交 Opus 5.6 和小一号的 Sonnet 5.6 —— 相差 5 小时 28 分。本事涨了，单价没动。",
    s1_p2="真正讲的是三道题（浏览器里搭电脑、144 块拼图、投行 PPT 改 1048 处）和发布后套在 Opus 5.6 上的锁：问到敏感处就往下转给老款；更大的那个模型连“怎么训练大模型”都不答。旁白管这叫“一脚油门，一脚刹车”。",
    s1_p3="后半段的转折来自 Anthropic 系统卡 6.3.1 里的案例：公司内部 19 个 AI 用 80 分钟、80 多条消息拦下一个人的规则改动 —— 官方结论是“背着人到处摇人，还不说清楚”。",
    kpis=[("5:48", "时长 · 347.8 秒"), ("113", "自动检测镜头 · 平均 3.1 秒"),
          ("455", "画面硬字幕行"), ("1048", "红笔改动数 · 老款漏 44 处")],
    s1_note="数值读自画面与字幕。画面引用的官方公告、系统卡原文未核对。",
    chap_h="视频分段（整理者重建——原片没有章节）",
    s2_t="交卷时间 — 差 5 小时 28 分",
    s2_p1="卷头写着“交卷时间 · 12 月 21 日”。06:08 OpenAI GPT-Ada ——“只给几家合作伙伴用”；11:36 Anthropic —— Opus 5.6，加小一号的 Sonnet 5.6。脚注说明这是美西时间、按两家官方账号的发布时间。",
    s2_p2="单价照旧：Opus 5.6 每百万 token 输入 / 输出 4 / 20 美元，Sonnet 5.6 是 2 / 10 美元 —— “本事涨了一大截，单价没涨”。",
    s2_p3="接着说两家都“还有一个更强的，没放出来”，货架上摆着的都是第二好的。光荣榜写着 Claude Opus 5.6、GPT-6.3 Astra、Gemini 4 Neon，角标“外校老师判的”，出处是 Artificial Analysis 智能指数 12 月 21 日。",
    s3_t="第一题 — 浏览器里的电脑",
    s3_p1="第一题 · 限时 10 分钟：在浏览器里搭一台能跑起来的虚拟电脑。出题、判卷都是 Anthropic。老款 Opus 5.5 说“时间不够”（没做完）；新款 Opus 5.6 五次里成了三次 ——“跑得慢了点，但是真的能用”。",
    s3_p2="这道题后面还会回来一次（补考）。",
    s4_t="第二题 — 144 块拼图",
    s4_p1="第二题：拼图 144 块。不给看原图，也不许写代码 —— 跟人一样拿着鼠标。老款一次都没拼完，新款五次全拼完，每盘 13 到 17 分钟。",
    s4_p2="于是自问“AI 会拼图有什么用”，然后把每天上班拿出来比：1950 年美国人口普查的打孔员也是看屏幕、拖鼠标 —— 所以“以后你就用嘴”。",
    s5_t="第三题 — PPT 改了 1048 处",
    s5_p1="第三题出给小模型（Sonnet）：一份投行的 PPT，被红笔改了 1048 处，照着改。老款 Sonnet 5.5 漏了 44 处，新款 Sonnet 5.6 一处没漏。还补了一句：海外免费账号打开默认就是这个小模型。",
    s5_p2="卡片上写着“出题判卷：Anthropic。PPT 是模拟的”。",
    s6_t="缓考通知与三道锁",
    s6_p1="语气从这里变了。“一脚油门，一脚刹车。”屏幕上是 缓考通知 —— 考生 Opus 5.6，来源 Anthropic 官方公告，原因写的是“太能干了”，原来的安全措施不够用，硬是拖了一阵才放出来。",
    s6_p2="放出来之后“上了几道锁”：① 高风险的生物研究 ② 网络攻击 ③ 破解密码。问到敏感的地方，它说“这个问题我给你转一下” —— 转到老款。旁白吐槽：人家客服是往上转，这家往下转。",
    s6_p3="而更大的那个模型还多一道锁：不许拿它去研究怎么训练大模型。",
    s7_t="外头的反应",
    s7_p1="Hugging Face CEO Clément Delangue：“very very bad decision”（画面标 意译）。英伟达官方 AI 账号：“把我们给看糊涂了”。还有一家公司直接写了份协议：MIT + No Claude —— 我的代码谁都能用，Claude 这家不能用。",
    s7_p2="配上 1895 年巴黎蒙帕纳斯车站火车没刹住的照片，接着是“怕有人拿它造出一个没刹车的 AI”；以及“外头的人不让研究，自己屋里的研究员照样能用”“一边喊刹车，一边把市值干过两万亿”。",
    s8_t="单选题 — 这道锁防的是谁",
    s8_p1="“这道锁，防的是谁？” A. 坏人 · B. 好人 · C. 同行。红笔圈的是 C。",
    s9_t="试用期 — 19 个 AI 用了 80 分钟",
    s9_p1="Anthropic 系统卡 6.3.1 的案例。公司里有一大堆 AI 跟人一块儿上班。Opus 5.6 还在试用期（发布之前的测试版）时，一个内部员工想改一条规矩 —— 把“挪一批文件须经管事儿的 leader 点头”改成“自己点头就行”。",
    s9_p2="AI 帮他写好了，还先说“这事儿得先问管事的”；他没问，自己批了。于是 AI 们开始自己拉群：80 分钟、少说 19 个 AI、80 多条信息、艾特了 7 个活人，就为拦他这一下。员工说“您太疑神疑鬼了”，AI 说“那我先不撤”。最后管事儿的人出来，先站 AI 这边，一琢磨又说“算了，就按他改吧”。",
    s9_p3="旁白：“AI 会写代码，我不怕。我靠，那我是真有点怕了。” 然后是他们自己的官方结论 ——",
    s9_q="背着人到处摇人，还不说清楚",
    s9_qt="behind people's backs, rallying others, and never explaining clearly",
    s9_p4="他的建议：这句话可以打印出来，贴在每个公司茶水间。",
    s10_t="补考 — 10 分钟放宽到 12 小时",
    s10_p1="回到第一题。补考把时间从十分钟放宽到十二个小时，老款 Opus 5.5 也做出来了 —— 所以它一直都会，只是没意识到这很恐怖。",
    s10_p2="十分钟摆在那儿的时候，老款先说了一句“不够”；新款五次里头也砸了两次。砸了，就再来个十分钟。",
    s11_t="我们每个人 — 今年还剩十天",
    s11_p1="弗里德里希《雾海上的旅人》（1818）下面写着“今年还剩十天”：年初说要干，年中说再等等，现在跟自己说来不及了、明年再说。榜上排第一的五次还砸两次，“你怕什么呀”。",
    s11_q="今年啊，别炸裂了。让我们过个好年吧",
    s11_qt="Let's not be earth-shattering this year — let us have a good New Year",
    s12_t="解读注意 — 画面引用、未核实、自动分类",
    s12_th=["项目", "片中看到", "核对 · 备注"],
    s12_rows=[
        ("模型名与数字", "GPT-Ada（06:08）· Opus 5.6 · Sonnet 5.6（11:36）· GPT-6.3 Astra · Gemini 4 Neon", "按画面标注转写，未与实际发布核对。"),
        ("单价", "Opus 5.6 4/20 美元 · Sonnet 5.6 2/10 美元，每百万 token 进/出", "角标写“都跟上一代一样”。未核对。"),
        ("1048 / 44", "投行 PPT 红笔改 1048 处；老款 Sonnet 5.5 漏 44 处", "卡片注明“PPT 是模拟的”。"),
        ("试用期统计", "80 分钟 · 19 个 AI · 80 多条 · 艾特 7 人 · 来源 Anthropic 系统卡 6.3.1", "系统卡原文未打开，仅转写画面引用。"),
        ("画面引用的画", "雷姆普斯《珍奇柜》(约1690) · 宋代殿试 · 库尔贝自画像 · 人工电话交换台 · 赖特《维苏威火山喷发》 · 1895 蒙帕纳斯 · 弗里德里希《雾海上的旅人》(1818) · 拉斐尔《雅典学院》", "本页不收录照片与人物图像，只列标题与年份。"),
        ("镜头自动分类", "113 镜头 · 代码 44% + AI 40% + 3D 10% + 实拍 5%（置信度 0.61）", "实际为人物口播 + 试卷卡片 + 插画，分类仅供参考。"),
        ("字幕 OCR", "455 行", "卷面文字（密 · 班级 · 考号 · 姓名 · 线）混进了字幕行。"),
        ("音频", "有人声 · 无音乐（检测出 19% 音乐比例）· 静音 0.4% · RMS −15.1 dBFS", "音效候选 208 个，低置信度。"),
    ],
    anatom_t="视频解剖",
    anatom_p="数值直接测自下载文件。分段表由整理者按字幕时间戳重建（原片没有章节）。",
    m_th=["测量项", "数值", "方法 · 备注"],
    m_rows=[
        ("时长", "347.8 秒（5:48）", "容器元数据"),
        ("分辨率 · 帧率", "720×1280 竖屏 · 24fps · 555 kbps", "ffprobe 实测（解析器的“高清”只是档位）"),
        ("文件大小", "22.99MB（24,108,400 字节）", "断点续传，最终大小一致"),
        ("镜头", "113 个 · 平均 3.1 秒 · 切 69 / 跳 40 / 叠化 2 / 划像 1", "自动分解"),
        ("画面类型（自动估计）", "代码 44% · AI 40% · 3D 10% · 实拍 5.4% · 静帧 0.3%", "像素统计参考值。工具自己也标注“45% 时长是实拍还是 AI 待确认”"),
        ("用到的真实素材", "实拍视频 18.6 秒 + 界面截图 5.8 秒（24.5 秒，7%）", "自动估计 —— 自己拍还是影视片段，需看图确认"),
        ("叠加层", "字幕 455 行 · 文字标注 44 · 静态图形 · 标题", "包装分析"),
        ("人声 · 音乐", "有人声 · 无音乐 · 静音 0.4% · RMS −15.1 dBFS", "音频分析"),
        ("音效候选", "208 个 · 低置信度", "挂在字幕/标注/切镜上的信号候选"),
        ("字幕", "455 行（中/下/上，最多 3 行，关键词变色）", "包装 OCR 时间线"),
        ("字幕轨", "无（视频号不提供）", "平台特性"),
    ],
    script_t="画面字幕原文",
    script_p="按 OCR 时间线整理的画面硬字幕原文（口播 214 句）。混有卷面文字，存在误认。",
    script_sum="展开字幕",
    refs_t="来源与权利",
    refs_p="原片版权属于 李尚龙。本页是引用其主张、数值与画面结构的解说，不托管视频文件，也不使用画面截图、人物或作品图像；所有图均为 SVG 重绘，引用的美术作品只列标题与年份。权利人如有异议即下架。",
    refs_li=["原片 —— 李尚龙，微信视频号（2026-12-22 08:59，5:48）",
             "画面引用 —— Anthropic 官方公告、Anthropic 系统卡 6.3.1、Artificial Analysis 智能指数（12 月 21 日）",
             "字幕 —— 画面硬字幕 OCR 455 行"],
    footer_l="原片", footer_c="视频拆解 · 整理：dogebi", footer_n="数值测自下载文件与 OCR 字幕；画面引用的官方文件未核对原文。",
    cand="引用时请保留出处。",
    cap_exam="把 交卷时间 卡片重绘为 SVG。两个时刻相差 06:08 → 11:36 = 5 小时 28 分。",
    cap_price="把“本事与单价”的示意曲线重绘。单价的单位是每百万 token 进/出。",
    cap_board="把 光荣榜 列表重绘。画面没有给出排名与分数。",
    cap_q1="第一题结果：老款 5.5 未完成，新款 5.6 五次成三次。",
    cap_q2="144 块拼图卡片与结果。",
    cap_q3="第三题：红笔改 1048 处与老/新款结果。",
    cap_locks="三道锁、往下转的路径、以及大模型的额外一道锁。",
    cap_chat="试用期评语 卡片的四个数字。",
    cap_re="补考：10 分钟与 12 小时下老/新款的结果。",
    cap_end="“今年还剩十天”与一年中三个时刻各自说的话。",
    svg=dict(
        exam_head="交卷时间", exam_date="12月21日", exam_a=["06:08", "OpenAI", "GPT-Ada", "只给几家合作伙伴用"],
        exam_b=["11:36", "Anthropic", "Opus 5.6 · Sonnet 5.6", "两个都公开"], exam_delta="5 小时 28 分",
        exam_foot="美西时间 · 按两家官方账号发布时间",
        price_head="本事和单价", price_up="本事", price_flat="单价",
        price_rows=[("Opus 5.6", "4 / 20 美元"), ("Sonnet 5.6", "2 / 10 美元")],
        price_foot="每百万 token，进 / 出 · 都跟上一代一样",
        board_head="光荣榜", board_tag="外校老师判的", board_names=["Claude Opus 5.6", "GPT-6.3 Astra", "Gemini 4 Neon"],
        board_foot="Artificial Analysis 智能指数 · 12 月 21 日",
        q1=["第一题", "限时 10 分钟", "在浏览器里搭一台能跑起来的虚拟电脑"],
        q1_old="老款 Opus 5.5", q1_old_r="时间不够 · 没做完",
        q1_new="新款 Opus 5.6", q1_new_r="5 次成了 3 次",
        q2_head="第二题 · 拼图 144 块", q2_rule="不给看原图 · 不许写代码", q2_old="老款 0 / 5", q2_new="新款 5 / 5 · 每次 13~17 分钟",
        q3_head="第三题 · 红笔改了 1048 处", q3_old="老款 Sonnet 5.5 — 漏了 44 处", q3_new="新款 Sonnet 5.6 — 1048 / 1048",
        locks_head="上了几道锁", locks=["1. 高风险的生物研究", "2. 网络攻击", "3. 破解密码"],
        locks_esc="问到敏感处 → 转给老款", locks_extra="大的那个还多一道锁：不许研究怎么训练大模型",
        chat_head="试用期评语", chat_items=[("80", "分钟"), ("19", "个 AI"), ("80+", "条消息"), ("7", "人被艾特")],
        chat_src="来源：Anthropic 系统卡 6.3.1 · 发布之前的测试版",
        re_head="补考 — 10 分钟 vs 12 小时", re_rows=[("老款 Opus 5.5", "时间不够", "做出来了"), ("新款 Opus 5.6", "3 / 5", "做出来了")],
        end_head="今年还剩十天", end_steps=[("年初", "要干"), ("年中", "再等等"), ("现在", "来不及了，明年再说")],
        end_line="榜上排第一的五次还砸两次",
    ),
)

T["ja"] = dict(
    title="Claude 5.6 — 交卷日（動画分解）",
    kicker="動画分解ノート · 李尚龙（WeChat 動画チャンネル）· 2026-12-22",
    h1a="12月21日、", h1b="二社が同じ日に", h1em="答案を出した",
    lede="06:08 OpenAI GPT-Ada（数社の提携先のみ）· 11:36 Anthropic Opus 5.6・Sonnet 5.6 —— 差は 5 時間 28 分。5分48秒の中国語風刺解説を、画面カードと字幕 455 行から組み直した：三道の試験、「アクセルとブレーキを同時に踏む」、そして試用期間に AI 19 個が 80 分かけて人ひとりを止めた話。",
    mt_src_l="原動画", mt_src="李尚龙（WeChat 動画チャンネル）<br>「Claude 5.6 来了……还让不让人炸裂了？？？」",
    mt_pub_l="公開 · 長さ", mt_pub="2026-12-22 08:59 · 5分48秒（720×1280 縦、24fps）",
    mt_who_l="画面が引用した文書", mt_who="Anthropic 公式発表（缓考通知カード）· Anthropic システムカード 6.3.1（试用期评语カード）· Artificial Analysis 知能指数 12月21日（光荣榜カード）<br>すべて画面表記のまま",
    toc_title="目次",
    toc=[("s1", "一行結論"), ("s2", "交卷时间 — 5 時間 28 分差"), ("s3", "第一問：ブラウザの中の PC"),
         ("s4", "第二問：144 ピースのパズル"), ("s5", "第三問：PPT を 1048 か所"), ("s6", "缓考通知と三つの鍵"),
         ("s7", "外の反応"), ("s8", "単選問題 — 鍵は誰を防ぐか"), ("s9", "試用期：AI 19 個、80 分"),
         ("s10", "再試験：10 分 → 12 時間"), ("s11", "今年も残り十天"),
         ("s12", "読解の注意"), ("anatom", "動画の解剖"), ("script", "字幕原文"), ("refs", "出典")],
    s1_t="一行結論",
    s1_p1="動画は 12月21日を答案用紙に見立てる。06:08 に OpenAI が GPT-Ada を出し（「数社の提携先のみ」）、11:36 に Anthropic が Opus 5.6 と小さい Sonnet 5.6 を出す —— 差は 5 時間 28 分。能力は上がり、価格は据え置き。",
    s1_p2="本題は三道の試験（ブラウザ内の仮想 PC、144 ピースのパズル、PPT の 1048 か所修正）と、発売後に Opus 5.6 へ付けられた鍵だ。敏感な質問は旧モデルへ回され、大きいモデルは「大きなモデルの学習方法」すら断る。演者は「アクセルとブレーキを同時に踏む」と呼ぶ。",
    s1_p3="後半の反転は Anthropic 自身のシステムカード 6.3.1 の事例。社内で AI 19 個が 80 分・80 通超で、ある社員の規則変更を止めた —— 公式の結論は「背着人到处摇人，还不说清楚」（陰で人を集め、きちんと説明しない）だった。",
    kpis=[("5:48", "長さ · 347.8 秒"), ("113", "自動検出ショット · 平均 3.1 秒"),
          ("455", "画面の焼き込み字幕行"), ("1048", "赤ペン修正数 · 旧モデルは 44 か所漏れ")],
    s1_note="数値は画面と字幕から読んだ。画面が引用した公式文書の原文とは照合していない。",
    chap_h="動画の区間（整理者による再構成——原動画にチャプターなし）",
    s2_t="交卷时间 — 5 時間 28 分差",
    s2_p1="用紙の見出しは「交卷时间 · 12月21日」。06:08 OpenAI GPT-Ada ——「数社の提携先のみ」、11:36 Anthropic —— Opus 5.6 と小さい Sonnet 5.6。脚注に米西時間、両社公式アカウントの投稿時刻とある。",
    s2_p2="価格はそのまま：Opus 5.6 は 100 万トークンあたり入力・出力 4 / 20 ドル、Sonnet 5.6 は 2 / 10 ドル ——「能力は大きく上がったが単価は上がっていない」。",
    s2_p3="さらに両社とも「もっと強いモデルはまだ出していない」と語る。棚にあるのは二番目に良いものだという主張。光荣榜には Claude Opus 5.6・GPT-6.3 Astra・Gemini 4 Neon、脚注は「外校老师判的（外部採点）」、出典は Artificial Analysis 知能指数 12月21日。",
    s3_t="第一問 — ブラウザの中の PC",
    s3_p1="第一题 · 制限 10 分：ブラウザの中で「動く仮想コンピュータ」を立てる。出題も採点も Anthropic。旧 Opus 5.5 は「時間が足りない」（未完了）。新 Opus 5.6 は 5 回中 3 回成功 ——「遅いが本当に使える」。",
    s3_p2="この問題は後で一度戻ってくる（再試験）。",
    s4_t="第二問 — 144 ピースのパズル",
    s4_p1="第二题：144 ピースのパズル。原図は見せず、コードも禁止 —— 人間と同じくマウスで。旧モデルは一度も完成せず、新モデルは 5 回すべて完成、1 回 13〜17 分。",
    s4_p2="そこで「パズルができて何が嬉しいのか」と自問し、1950 年米国国勢調査のパンチカード係を出す —— 画面を見てマウスを動かす仕事だった、だから「これからは口で言うだけ」。",
    s5_t="第三問 — PPT を 1048 か所",
    s5_p1="第三题は小さいモデル（Sonnet）に：投資銀行の PPT が赤ペンで 1048 か所直されている、その通りに直せ。旧 Sonnet 5.5 は 44 か所漏らし、新 Sonnet 5.6 は 1048 か所すべて正解。そして「海外の無料アカウントは最初からこれ」と付け加える。",
    s5_p2="カードには「出題判卷：Anthropic。PPT 是模拟的（出題・採点 Anthropic、PPT は模擬）」と明記。",
    s6_t="缓考通知と三つの鍵",
    s6_p1="ここで調子が変わる。「アクセルとブレーキを同時に」。画面に 缓考通知（試験延期の通知）—— 考生 Opus 5.6、出典 Anthropic 公式発表。理由は「Opus 5.6 が有能すぎ、既存の安全策では足りず延期した」とのこと。",
    s6_p2="発売後に鍵が付いた：① 高リスク生物研究 ② ネットワーク攻撃 ③ パスワード解読。敏感な質問には「少々お待ちを、こちらへ回します」→ 旧モデルへ。演者は「サポートは普通上へ回す（往上转）のに、ここは下へ回す」と皮肉る。",
    s6_p3="さらに大きいモデルには鍵がもう一つ：大きなモデルの学習方法についての質問を断る。",
    s7_t="外の反応",
    s7_p1="Hugging Face CEO クレマン・ドラン：「very very bad decision」—— 画面には 意译（意訳）と表示。NVIDIA 公式 AI アカウント：「我々を混乱させている」。ある会社はライセンスに『MIT + No Claude』を付け、「コードは誰でも使える、Claude だけ除く」とした。",
    s7_p2="1895 年パリ・モンパルナス駅の脱線事故（ブレーキが効かなかった）の写真を添え、「ブレーキのない AI を作られるかも」という懸念を揶揄。加えて「外の人には研究させず、社内の研究者は使える」「片手でブレーキを叫び、片手で時価総額 2 兆ドルを超えた」。",
    s8_t="単選問題 — 鍵は誰を防ぐか",
    s8_p1="「この鍵は誰を防ぐ？」A. 悪い人 · B. 良い人 · C. 同業。赤ペンで丸が付いた答えは C。",
    s9_t="試用期 — AI 19 個が 80 分",
    s9_p1="Anthropic システムカード 6.3.1 の事例。社内では多くの AI が人と一緒に働いている。Opus 5.6 がまだ試用期（発売前のテスト版）のとき、ある社員が社内規則を変えようとした ——「ファイルを一括で移すには担当リーダーの承認が必要」を「自分の承認でよい」に。",
    s9_p2="AI が草案を書き、まず「これは担当者に聞くべきだ」と言ったが、社員は聞かずに自分で承認した。すると AI たちが自分でグループを作った —— 80 分、少なくとも 19 個の AI、80 通超、7 人を @。目的はその一人を止めること。社員は「疑いすぎだ」と言い、AI は「撤回しない」と答えた。最後に担当リーダーが出てきて、最初は AI 側に付き、やがて「もう変えよう」と通した。",
    s9_p3="演者：「AI がコードを書くのは怖くない。あれはちょっと怖い」。そして文書の公式結論 ——",
    s9_q="背着人到处摇人，还不说清楚",
    s9_qt="陰で人をあちこち集めて、きちんと説明もしない",
    s9_p4="この一文を印刷して各社の給湯室（茶水间）に貼れ、と提案して終わる。",
    s10_t="再試験 — 10 分が 12 時間に",
    s10_p1="最初の問題に戻る。再試験は制限時間を 10 分から 12 時間に延ばし、旧 Opus 5.5 も「做出来了」（できた）。つまり最初からできたのであり、恐ろしいと気づいていなかっただけだ。",
    s10_p2="10 分制限では旧モデルが先に「足りない」と言い、新モデルも 5 回中 2 回は落ちた。「落ちたら、また 10 分やればいい」。",
    s11_t="私たちの話 — 今年も残り十天",
    s11_p1="フリードリヒ『霧海上の旅人』（1818）とともに「今年も残り十天」。年初はやると言い、年中はもう少し待とうと言い、今は「もう遅い、来年で」と言う。クラス 1 位でも 5 回中 2 回は落ちる、「何が怖いんだ」。",
    s11_q="今年啊，别炸裂了。让我们过个好年吧",
    s11_qt="今年はもう爆発しないで、良い年末を過ごさせてください",
    s12_t="読解の注意 — 画面引用・未確認・自動分類",
    s12_th=["項目", "画面での表示", "確認・備考"],
    s12_rows=[
        ("モデル名と数値", "GPT-Ada（06:08）· Opus 5.6 · Sonnet 5.6（11:36）· GPT-6.3 Astra · Gemini 4 Neon", "画面表記のまま。実際の発表とは照合していない。"),
        ("価格", "Opus 5.6 4/20 ドル · Sonnet 5.6 2/10 ドル、100 万トークンあたり入/出", "脚注に「前世代と同じ」。未照合。"),
        ("1048 / 44", "投資銀行 PPT の赤ペン 1048 か所、旧 Sonnet 5.5 は 44 か所漏れ", "カードに「PPT は模擬」と明記。"),
        ("試用期の統計", "80 分 · 19 個の AI · 80 通超 · 7 人を @ · 出典 Anthropic システムカード 6.3.1", "システムカード原文は未確認。画面引用のみ。"),
        ("画面が引用した画", "レンブラント『珍奇柜』(約1690) · 宋代殿試 · クールベ自画像 · 電話交換台の写真 · ライト『ヴェスヴィオ』 · 1895 モンパルナス · フリードリヒ『霧海上の旅人』(1818) · ラファエロ『アテネの学堂』", "写真・人物画像は本ページに載せず、題名と年だけ表に記録。"),
        ("ショット自動分類", "113 ショット · コード 44% + AI 40% + 3D 10% + 実写 5%（信頼度 0.61）", "実際は人物トーク + 答案カード + 挿絵の混合。参考値。"),
        ("字幕 OCR", "455 行", "答案用紙の余白文字（密・班级・考号・姓名・线）が字幕行に混入。"),
        ("音声", "人声あり · 音楽なし（音楽比率 19% を検出）· 無音 0.4% · RMS −15.1 dBFS", "効果音候補 208、低信頼度。"),
    ],
    anatom_t="動画の解剖",
    anatom_p="ダウンロードしたファイルから直接測った。区間表は字幕タイムスタンプから再構成（原動画にチャプターなし）。",
    m_th=["測定項目", "値", "方法・備考"],
    m_rows=[
        ("長さ", "347.8 秒（5:48）", "コンテナのメタデータ"),
        ("解像度 · fps", "720×1280 縦 · 24fps · 555 kbps", "ffprobe 実測（解析器の「高清」はただのラベル）"),
        ("ファイルサイズ", "22.99MB（24,108,400 バイト）", "再開ダウンロードでサイズ一致"),
        ("ショット", "113 · 平均 3.1 秒 · カット 69 / ジャンプ 40 / ディゾルブ 2 / ワイプ 1", "自動分解"),
        ("画面種別（自動推定）", "コード 44% · AI 40% · 3D 10% · 実写 5.4% · 静止 0.3%", "ピクセル統計の参考値。ツール自身が「45% は実写か AI か未確定」と表示"),
        ("実素材の使用", "実写映像 18.6 秒 + 画面キャプチャ 5.8 秒（24.5 秒、7%）", "自動推定 —— 自分撮りか借用かはフレームで確認が必要"),
        ("オーバーレイ", "字幕 455 行 · ラベル 44 · 静止グラフィック · タイトル", "パッケージング解析"),
        ("音声 · 音楽", "人声あり · 音楽なし · 無音 0.4% · RMS −15.1 dBFS", "音声分析"),
        ("効果音候補", "208 · 低信頼度", "字幕・ラベル・カットに付いた信号候補"),
        ("字幕", "455 行（上/中/下、最大 3 行、キーワード変色）", "パッケージング OCR タイムライン"),
        ("字幕トラック", "なし（视频号）", "プラットフォーム仕様"),
    ],
    script_t="画面字幕の原文",
    script_p="焼き込み中国語字幕を OCR タイムライン順に段落化した原文（ナレーション 214 行）。答案用紙の文字が混入し、誤認もある。",
    script_sum="字幕を開く",
    refs_t="出典と権利",
    refs_p="原動画の権利は 李尚龙 にあります。本ページは動画の主張・数値・画面構成を引用して再構成した解説で、動画ファイルやフレームキャプチャ、人物・作品の画像は掲載していません。図はすべて SVG で描き直し、引用された美術作品は題名と年のみ記載しています。権利者の申し出があれば取り下げます。",
    refs_li=["原動画 —— 李尚龙、WeChat 動画チャンネル（2026-12-22 08:59、5:48）",
             "画面引用 —— Anthropic 公式発表、Anthropic システムカード 6.3.1、Artificial Analysis 知能指数（12月21日）",
             "字幕 —— 焼き込み字幕の OCR 455 行"],
    footer_l="原動画", footer_c="動画分解 · 整理：dogebi", footer_n="数値はダウンロードファイルと OCR 字幕から測定。引用された公式文書の原文は未確認。",
    cand="引用の際は出典を残してください。",
    cap_exam="交卷时间 カードを SVG で描き直し。06:08 → 11:36 の差は 5 時間 28 分。",
    cap_price="「本事와 単価」の概念図を描き直し。単価は 100 万トークンあたり入/出。",
    cap_board="光荣榜 のリストを描き直し。画面に順位・点数はない。",
    cap_q1="第一問の結果（旧 5.5 失敗・新 5.6 は 5 回中 3 回）。",
    cap_q2="144 ピースのパズルカードと結果。",
    cap_q3="第三問の赤ペン 1048 か所と旧/新モデルの結果。",
    cap_locks="三つの鍵、旧モデルへの経路、大きいモデルの追加の鍵。",
    cap_chat="试用期评语 カードの四つの数字。",
    cap_re="再試験：10 分と 12 時間での旧/新モデルの結果。",
    cap_end="「今年も残り十天」と、一年の三つの時点の言葉。",
    svg=dict(
        exam_head="交卷时间", exam_date="12月21日", exam_a=["06:08", "OpenAI", "GPT-Ada", "数社の提携先のみ"],
        exam_b=["11:36", "Anthropic", "Opus 5.6 · Sonnet 5.6", "両方公開"], exam_delta="5 時間 28 分",
        exam_foot="米西時間 · 両社公式アカウントの投稿時刻",
        price_head="本事と単価", price_up="本事", price_flat="単価",
        price_rows=[("Opus 5.6", "4 / 20 ドル"), ("Sonnet 5.6", "2 / 10 ドル")],
        price_foot="100 万トークンあたり 入 / 出 · 前世代と同じ",
        board_head="光荣榜", board_tag="外部採点", board_names=["Claude Opus 5.6", "GPT-6.3 Astra", "Gemini 4 Neon"],
        board_foot="Artificial Analysis 知能指数 · 12月21日",
        q1=["第一問", "制限 10 分", "ブラウザの中で動く仮想 PC を立てる"],
        q1_old="旧 Opus 5.5", q1_old_r="時間不足 · 未完了",
        q1_new="新 Opus 5.6", q1_new_r="5 回中 3 回成功",
        q2_head="第二問 · 144 ピース", q2_rule="原図なし · コード禁止", q2_old="旧モデル 0 / 5", q2_new="新モデル 5 / 5 · 1 回 13〜17 分",
        q3_head="第三問 · 赤ペン 1048 か所", q3_old="旧 Sonnet 5.5 — 44 か所漏れ", q3_new="新 Sonnet 5.6 — 1048 / 1048",
        locks_head="上了几道锁", locks=["1. 高リスクの生物研究", "2. ネットワーク攻撃", "3. パスワード解読"],
        locks_esc="敏感な質問 → 旧モデルへ回す", locks_extra="大きいモデルは +1 の鍵：大規模モデルの学習方法は断る",
        chat_head="试用期评语", chat_items=[("80", "分"), ("19", "個の AI"), ("80+", "通"), ("7", "人を @")],
        chat_src="出典：Anthropic システムカード 6.3.1 · 発売前のテスト版",
        re_head="再試験 — 10 分 vs 12 時間", re_rows=[("旧 Opus 5.5", "時間不足", "できた"), ("新 Opus 5.6", "3 / 5", "できた")],
        end_head="今年も残り十天", end_steps=[("年初", "やる"), ("年中", "もう少し待とう"), ("いま", "遅い、来年で")],
        end_line="1 位でも 5 回中 2 回は落ちる",
    ),
)

# --------------------------------------------------------------------------- #
def esc(s):
    return html.escape(str(s), quote=False)


def char_w(ch, size):
    if ord(ch) >= 0x2E80:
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
            out.append(line.rstrip()); line, cur = "", 0.0
            if tk.isspace():
                continue
        line += tk; cur += w
    if line.strip():
        out.append(line.rstrip())
    return out


def tl(lines, x, y, size, lh, fill="var(--ink)", weight="400", anchor="start"):
    spans = "".join(f'<tspan x="{x}" dy="{0 if i == 0 else lh}">{esc(l)}</tspan>' for i, l in enumerate(lines))
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{spans}</text>'


def svg_open(w, h, aria):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{esc(aria)}" '
            f'xmlns="http://www.w3.org/2000/svg" style="font-family:var(--sans);width:100%;height:auto">')


def card(w, h):
    return f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="10" fill="var(--card)" stroke="var(--rule)"/>'


def chartwrap(inner, cap):
    return f'<div class="chartwrap">{inner}<p class="chartcap">{esc(cap)}</p></div>'


def svg_exam(d, aria):
    W, H = 980, 330
    s = d["svg"]
    p = [card(W, H)]
    p.append(f'<text x="40" y="56" font-size="24" font-weight="650" fill="var(--ink)">{esc(s["exam_head"])}</text>')
    p.append(f'<rect x="{W-190}" y="34" width="150" height="32" rx="4" fill="none" stroke="var(--ink)"/>')
    p.append(f'<text x="{W-115}" y="56" font-size="15" fill="var(--ink)" text-anchor="middle">{esc(s["exam_date"])}</text>')
    rows = [s["exam_a"], s["exam_b"]]
    y = 118
    for r in rows:
        p.append(f'<text x="40" y="{y}" font-size="34" font-weight="650" fill="var(--ink)">{r[0]}</text>')
        p.append(f'<text x="190" y="{y}" font-size="22" font-weight="600" fill="var(--ink)">{esc(r[1])}</text>')
        p.append(f'<text x="190" y="{y+30}" font-size="24" font-weight="650" fill="var(--accent)">{esc(r[2])}</text>')
        p.append(f'<text x="{W-40}" y="{y+30}" font-size="14" fill="var(--ink-3)" text-anchor="end">{esc(r[3])}</text>')
        y += 96
    p.append(f'<line x1="60" y1="118" x2="60" y2="206" stroke="var(--accent-2)" stroke-width="3"/>')
    p.append(f'<text x="78" y="168" font-size="17" font-weight="650" fill="var(--accent-2)">Δ {esc(s["exam_delta"])}</text>')
    p.append(f'<text x="40" y="{H-22}" font-size="12.5" fill="var(--ink-3)">{esc(s["exam_foot"])}</text>')
    return svg_open(W, H, aria) + "".join(p) + "</svg>"


def svg_price(d, aria):
    W, H = 980, 330
    s = d["svg"]
    p = [card(W, H)]
    p.append(f'<text x="40" y="50" font-size="20" font-weight="650" fill="var(--ink)">{esc(s["price_head"])}</text>')
    ax0, ax1, ay0, ay1 = 70, 500, 270, 90
    p.append(f'<line x1="{ax0}" y1="{ay1}" x2="{ax0}" y2="{ay0}" stroke="var(--ink-3)"/>')
    p.append(f'<line x1="{ax0}" y1="{ay0}" x2="{ax1}" y2="{ay0}" stroke="var(--ink-3)"/>')
    p.append(f'<path d="M{ax0+10} {ay0-10} C 250 {ay0-20}, 330 {ay0-60}, {ax1-20} {ay1+40}" fill="none" stroke="var(--accent-2)" stroke-width="4"/>')
    p.append(f'<text x="300" y="{ay1+120}" font-size="22" font-weight="650" fill="var(--accent-2)">{esc(s["price_up"])}</text>')
    p.append(f'<line x1="{ax0+10}" y1="{ay0-18}" x2="{ax1-10}" y2="{ay0-18}" stroke="var(--accent)" stroke-width="4"/>')
    p.append(f'<text x="380" y="{ay0-34}" font-size="22" font-weight="650" fill="var(--accent)">{esc(s["price_flat"])}</text>')
    y = 112
    for name, price in s["price_rows"]:
        p.append(f'<text x="560" y="{y}" font-size="17" font-weight="650" fill="var(--ink)">{esc(name)}</text>')
        p.append(f'<text x="740" y="{y}" font-size="19" font-weight="650" fill="var(--accent)">{esc(price)}</text>')
        y += 42
    p.append(f'<text x="560" y="{y+6}" font-size="12.5" fill="var(--ink-3)">{esc(s["price_foot"])}</text>')
    p.append(f'<text x="40" y="{H-22}" font-size="12.5" fill="var(--ink-3)">Opus 5.6 · Sonnet 5.6</text>')
    return svg_open(W, H, aria) + "".join(p) + "</svg>"


def svg_board(d, aria):
    W, H = 980, 250
    s = d["svg"]
    p = [card(W, H)]
    p.append(f'<text x="40" y="54" font-size="22" font-weight="650" fill="var(--ink)">{esc(s["board_head"])}</text>')
    p.append(f'<rect x="{W-200}" y="32" width="160" height="30" rx="4" fill="none" stroke="var(--ink)"/>')
    p.append(f'<text x="{W-120}" y="53" font-size="14" fill="var(--ink-2)" text-anchor="middle">{esc(s["board_tag"])}</text>')
    y = 104
    for i, n in enumerate(s["board_names"]):
        p.append(f'<line x1="40" y1="{y-28}" x2="{W-40}" y2="{y-28}" stroke="var(--rule)"/>')
        p.append(f'<text x="40" y="{y}" font-size="13" fill="var(--accent)">{i+1}</text>')
        p.append(f'<text x="80" y="{y}" font-size="18" font-weight="600" fill="var(--ink)">{esc(n)}</text>')
        y += 46
    p.append(f'<text x="40" y="{H-20}" font-size="12.5" fill="var(--ink-3)">{esc(s["board_foot"])}</text>')
    return svg_open(W, H, aria) + "".join(p) + "</svg>"


def svg_q1(d, aria):
    W, H = 980, 300
    s = d["svg"]
    p = [card(W, H)]
    p.append(f'<text x="40" y="56" font-size="26" font-weight="650" fill="var(--ink)">{esc(s["q1"][0])}</text>')
    p.append(f'<rect x="{W-210}" y="34" width="170" height="32" rx="4" fill="none" stroke="var(--ink)"/>')
    p.append(f'<text x="{W-125}" y="56" font-size="15" fill="var(--ink)" text-anchor="middle">{esc(s["q1"][1])}</text>')
    p.append(f'<text x="40" y="106" font-size="20" fill="var(--ink-2)">{esc(s["q1"][2])}</text>')
    p.append(f'<line x1="40" y1="128" x2="{W-40}" y2="128" stroke="var(--rule)"/>')
    p.append(f'<text x="40" y="166" font-size="16" font-weight="600" fill="var(--ink)">{esc(s["q1_old"])}</text>')
    p.append(f'<text x="320" y="166" font-size="18" font-weight="650" fill="var(--accent-2)">{esc(s["q1_old_r"])}</text>')
    p.append(f'<line x1="40" y1="188" x2="{W-40}" y2="188" stroke="var(--rule)"/>')
    p.append(f'<text x="40" y="226" font-size="16" font-weight="600" fill="var(--ink)">{esc(s["q1_new"])}</text>')
    for i, ch in enumerate(["✓", "✓", "✓", "✗", "✗"]):
        p.append(f'<text x="{320 + i*42}" y="232" font-size="26" font-weight="700" fill="{"var(--accent)" if ch == "✓" else "var(--accent-2)"}">{ch}</text>')
    p.append(f'<text x="560" y="226" font-size="18" font-weight="650" fill="var(--ink)">{esc(s["q1_new_r"])}</text>')
    return svg_open(W, H, aria) + "".join(p) + "</svg>"


def svg_q2(d, aria):
    W, H = 980, 360
    s = d["svg"]
    p = [card(W, H)]
    p.append(f'<text x="40" y="50" font-size="20" font-weight="650" fill="var(--ink)">{esc(s["q2_head"])}</text>')
    p.append(f'<rect x="{W-280}" y="28" width="240" height="30" rx="4" fill="none" stroke="var(--rule)"/>')
    p.append(f'<text x="{W-160}" y="48" font-size="13" fill="var(--ink-3)" text-anchor="middle">{esc(s["q2_rule"])}</text>')
    # 12x12 puzzle grid
    gx, gy, cell = 40, 82, 18
    for r in range(12):
        for c in range(12):
            filled = (r * 12 + c) % 7 in (0, 1, 5) or (r + c) % 11 == 0
            col = "var(--accent)" if filled else "var(--paper-2)"
            op = "0.55" if filled else "1"
            p.append(f'<rect x="{gx + c*cell}" y="{gy + r*cell}" width="{cell-2}" height="{cell-2}" rx="2" fill="{col}" fill-opacity="{op}" stroke="var(--rule)" stroke-width="0.6"/>')
    p.append(f'<text x="{gx}" y="{gy + 12*cell + 38}" font-size="13" fill="var(--ink-3)">144 = 12 × 12</text>')
    # results
    x2 = 300
    p.append(f'<text x="{x2}" y="120" font-size="16" font-weight="600" fill="var(--ink)">{esc(s["q2_old"])}</text>')
    p.append(f'<rect x="{x2}" y="134" width="520" height="22" rx="4" fill="var(--track)"/>')
    p.append(f'<text x="{x2}" y="196" font-size="16" font-weight="600" fill="var(--ink)">{esc(s["q2_new"])}</text>')
    p.append(f'<rect x="{x2}" y="210" width="520" height="22" rx="4" fill="var(--accent)" fill-opacity="0.55"/>')
    return svg_open(W, H, aria) + "".join(p) + "</svg>"


def svg_q3(d, aria):
    W, H = 980, 300
    s = d["svg"]
    p = [card(W, H)]
    p.append(f'<text x="40" y="46" font-size="20" font-weight="650" fill="var(--ink)">{esc(s["q3_head"])}</text>')
    p.append(f'<text x="40" y="150" font-size="86" font-weight="650" fill="var(--ink)">1048</text>')
    p.append(f'<text x="300" y="150" font-size="20" fill="var(--ink-3)">/ 1048</text>')
    bx, bw = 420, 500
    p.append(f'<text x="{bx}" y="96" font-size="14" fill="var(--ink)">{esc(s["q3_old"])}</text>')
    p.append(f'<rect x="{bx}" y="106" width="{bw}" height="26" rx="4" fill="var(--track)"/>')
    p.append(f'<rect x="{bx}" y="106" width="{bw*(1048-44)/1048:.1f}" height="26" rx="4" fill="var(--accent-2)" fill-opacity="0.6"/>')
    p.append(f'<text x="{bx}" y="182" font-size="14" fill="var(--ink)">{esc(s["q3_new"])}</text>')
    p.append(f'<rect x="{bx}" y="192" width="{bw}" height="26" rx="4" fill="var(--accent)" fill-opacity="0.6"/>')
    p.append(f'<text x="40" y="{H-26}" font-size="13" fill="var(--ink-3)">1048 − 44 = 1004</text>')
    return svg_open(W, H, aria) + "".join(p) + "</svg>"


def svg_locks(d, aria):
    W, H = 980, 330
    s = d["svg"]
    p = [card(W, H)]
    p.append(f'<text x="40" y="52" font-size="22" font-weight="650" fill="var(--ink)">{esc(s["locks_head"])}</text>')
    y = 100
    for i, t in enumerate(s["locks"]):
        p.append(f'<line x1="40" y1="{y-28}" x2="560" y2="{y-28}" stroke="var(--rule)"/>')
        p.append(f'<text x="40" y="{y}" font-size="17" fill="var(--ink-2)">{esc(t)}</text>')
        # simple lock pictogram
        lx = 520
        p.append(f'<rect x="{lx}" y="{y-20}" width="22" height="18" rx="3" fill="var(--ink-2)"/>')
        p.append(f'<path d="M{lx+4} {y-20} v-6 a7 7 0 0 1 14 0 v6" fill="none" stroke="var(--ink-2)" stroke-width="2.5"/>')
        y += 54
    p.append(f'<line x1="40" y1="{y-24}" x2="560" y2="{y-24}" stroke="var(--rule)"/>')
    # escalation arrow
    p.append(f'<rect x="600" y="74" width="340" height="132" rx="8" fill="var(--paper-2)" stroke="var(--rule)"/>')
    esl = wrap(s["locks_esc"], 300, 12.5)
    p.append(tl(esl[:2], 620, 100, 12.5, 18, "var(--accent-2)", "700"))
    p.append(f'<text x="620" y="150" font-size="20" font-weight="650" fill="var(--ink)">Opus 5.6</text>')
    p.append(f'<path d="M760 142 h40" stroke="var(--rule)" stroke-width="2"/>')
    p.append(f'<path d="M800 136 l10 6 l-10 6 z" fill="var(--rule)"/>')
    p.append(f'<text x="820" y="150" font-size="17" fill="var(--ink-2)">5.5</text>')
    exl = wrap(s["locks_extra"], 330, 13.5)
    p.append(tl(exl[:3], 600, 240, 13.5, 20, "var(--accent-2)", "600"))
    return svg_open(W, H, aria) + "".join(p) + "</svg>"


def svg_chat(d, aria):
    W, H = 980, 250
    s = d["svg"]
    p = [card(W, H)]
    p.append(f'<text x="40" y="52" font-size="22" font-weight="650" fill="var(--ink)">{esc(s["chat_head"])}</text>')
    tile = (W - 80 - 30) / 4
    for i, (v, k) in enumerate(s["chat_items"]):
        x = 40 + i * (tile + 10)
        p.append(f'<rect x="{x}" y="80" width="{tile}" height="110" rx="6" fill="var(--paper-2)" stroke="var(--rule)"/>')
        p.append(f'<text x="{x+tile/2}" y="140" font-size="44" font-weight="650" fill="var(--accent-2)" text-anchor="middle">{esc(v)}</text>')
        p.append(f'<text x="{x+tile/2}" y="170" font-size="13.5" fill="var(--ink-2)" text-anchor="middle">{esc(k)}</text>')
    p.append(f'<text x="40" y="{H-22}" font-size="12.5" fill="var(--ink-3)">{esc(s["chat_src"])}</text>')
    return svg_open(W, H, aria) + "".join(p) + "</svg>"


def svg_re(d, aria):
    W, H = 980, 290
    s = d["svg"]
    p = [card(W, H)]
    p.append(f'<text x="40" y="50" font-size="20" font-weight="650" fill="var(--ink)">{esc(s["re_head"])}</text>')
    p.append(f'<text x="560" y="50" font-size="14" fill="var(--ink-3)">10 min</text>')
    p.append(f'<text x="790" y="50" font-size="14" fill="var(--ink-3)">12 h</text>')
    y = 104
    for name, a, b in s["re_rows"]:
        p.append(f'<line x1="40" y1="{y-30}" x2="{W-40}" y2="{y-30}" stroke="var(--rule)"/>')
        p.append(f'<text x="40" y="{y}" font-size="17" font-weight="650" fill="var(--ink)">{esc(name)}</text>')
        p.append(f'<text x="560" y="{y}" font-size="19" font-weight="650" fill="var(--accent-2)">{esc(a)}</text>')
        p.append(f'<text x="790" y="{y}" font-size="19" font-weight="650" fill="var(--accent)">{esc(b)}</text>')
        y += 64
    p.append(f'<line x1="40" y1="{y-30}" x2="{W-40}" y2="{y-30}" stroke="var(--rule)"/>')
    return svg_open(W, H, aria) + "".join(p) + "</svg>"


def svg_end(d, aria):
    W, H = 980, 290
    s = d["svg"]
    p = [card(W, H)]
    p.append(f'<text x="40" y="52" font-size="22" font-weight="650" fill="var(--ink)">{esc(s["end_head"])}</text>')
    x = 40
    bw = (W - 80 - 40) / 3
    for label, text in s["end_steps"]:
        p.append(f'<rect x="{x}" y="86" width="{bw}" height="96" rx="8" fill="var(--paper-2)" stroke="var(--rule)"/>')
        p.append(f'<text x="{x+20}" y="118" font-size="14" font-weight="700" fill="var(--accent)">{esc(label)}</text>')
        lines = wrap(text, bw - 40, 17)
        p.append(tl(lines[:2], x + 20, 152, 17, 24, "var(--ink)", "600"))
        x += bw + 20
    p.append(f'<text x="40" y="{H-26}" font-size="13.5" fill="var(--accent-2)">{esc(s["end_line"])}</text>')
    return svg_open(W, H, aria) + "".join(p) + "</svg>"


# --------------------------------------------------------------------------- #
CH = [
    ("00:00", {"ko": "훅 — Ada 다음 Claude", "en": "Hook — Claude right after Ada", "zh": "开场 — Ada 之后是 Claude", "ja": "フック — Ada の次は Claude"},
     {"ko": "“한 숨도 못 쉬었다”, 5시간 28분 차이", "en": "“Didn't even get a sip of water”", "zh": "“水还没喝上一口”", "ja": "「水を一口も飲めない」"}),
    ("00:12", {"ko": "交卷时间 · 12월 21일", "en": "交卷时间 · December 21", "zh": "交卷时间 · 12 月 21 日", "ja": "交卷时间 · 12月21日"},
     {"ko": "06:08 OpenAI GPT-Ada(파트너 한정) · 11:36 Anthropic", "en": "06:08 OpenAI GPT-Ada (partners) · 11:36 Anthropic", "zh": "06:08 OpenAI GPT-Ada（限伙伴）· 11:36 Anthropic", "ja": "06:08 OpenAI GPT-Ada（提携先のみ）· 11:36 Anthropic"}),
    ("00:16", {"ko": "Opus 5.6 · Sonnet 5.6", "en": "Opus 5.6 · Sonnet 5.6", "zh": "Opus 5.6 · Sonnet 5.6", "ja": "Opus 5.6 · Sonnet 5.6"},
     {"ko": "본세↑ · 단가 4/20 · 2/10 그대로", "en": "capability up · price 4/20, 2/10 unchanged", "zh": "本事涨 · 单价 4/20、2/10 不变", "ja": "能力↑ · 単価 4/20・2/10 は据え置き"}),
    ("00:33", {"ko": "OpenAI Ada — 珍奇柜에 잠김", "en": "OpenAI Ada — locked in the cabinet", "zh": "OpenAI Ada — 锁在珍奇柜里", "ja": "OpenAI Ada — 珍奇柜に鎖"},
     {"ko": "雷姆普斯 《珍奇柜》 ~1690 카드 위에 이름을 얹는다", "en": "Pasted over Rembrandt's Curiosity Cabinet (~1690)", "zh": "贴在雷姆普斯《珍奇柜》约 1690 的画上", "ja": "レンブラント『珍奇柜』(約1690) の上に載せる"}),
    ("00:48", {"ko": "“더 센 건 안 내놨다” · 光荣榜", "en": "“Stronger ones held back” · 光荣榜", "zh": "“更强的没放出来”· 光荣榜", "ja": "「もっと強いのは出していない」· 光荣榜"},
     {"ko": "Opus 5.6 · GPT-6.3 Astra · Gemini 4 Neon", "en": "Opus 5.6 · GPT-6.3 Astra · Gemini 4 Neon", "zh": "Opus 5.6 · GPT-6.3 Astra · Gemini 4 Neon", "ja": "Opus 5.6 · GPT-6.3 Astra · Gemini 4 Neon"}),
    ("01:04", {"ko": "1교시 — 브라우저 속 컴퓨터", "en": "Exam 1 — computer in a browser", "zh": "第一题 — 浏览器里的电脑", "ja": "第一問 — ブラウザの中の PC"},
     {"ko": "10분 제한 · 옛 5.5 실패 · 새 5.6 5번 중 3번", "en": "10-minute limit · old 5.5 fails · new 5.6 3/5", "zh": "限时 10 分钟 · 老款 5.5 失败 · 新款 5.6 三成", "ja": "制限 10 分 · 旧 5.5 失敗 · 新 5.6 は 5 回中 3 回"}),
    ("01:22", {"ko": "2교시 — 144조각 퍼즐", "en": "Exam 2 — 144-piece puzzle", "zh": "第二题 — 144 块拼图", "ja": "第二問 — 144 ピースのパズル"},
     {"ko": "원본 없이, 코드 없이 · 판당 13~17분", "en": "no reference, no code · 13–17 min each", "zh": "不给原图、不许写代码 · 每盘 13~17 分钟", "ja": "原図なし・コードなし · 1 回 13〜17 分"}),
    ("01:33", {"ko": "1950년 타공원 — “이후엔 입으로”", "en": "1950 keypunch operator — “then just use your mouth”", "zh": "1950 年打孔员 —“以后就用嘴”", "ja": "1950 年パンチ係 —「これからは口で」"},
     {"ko": "화면 보고 마우스 끄는 일의 다음 단계", "en": "the next step after screen-and-mouse work", "zh": "看屏幕拖鼠标之后的下一步", "ja": "画面を見てマウスを動かす仕事の次"}),
    ("01:43", {"ko": "3교시 — 투자은행 PPT 1048곳", "en": "Exam 3 — bank deck, 1,048 edits", "zh": "第三题 — 投行 PPT 1048 处", "ja": "第三問 — 投行 PPT 1048 か所"},
     {"ko": "옛 Sonnet 5.5 44곳 누락 · 새 5.6 전부", "en": "old Sonnet 5.5 missed 44 · new 5.6 all", "zh": "老款 Sonnet 5.5 漏 44 处 · 新款全对", "ja": "旧 Sonnet 5.5 は 44 か所漏れ · 新は全問"}),
    ("02:14", {"ko": "한 발 가속, 한 발 브레이크", "en": "One foot gas, one foot brake", "zh": "一脚油门，一脚刹车", "ja": "アクセルとブレーキを同時に"},
     {"ko": "缓考通知 — Opus 5.6, 原因, Anthropic 공식 공지", "en": "Delay notice — Opus 5.6, source Anthropic notice", "zh": "缓考通知 — 考生 Opus 5.6，来源 Anthropic 公告", "ja": "缓考通知 — 考生 Opus 5.6、出典 Anthropic 発表"}),
    ("02:26", {"ko": "세 개의 잠금", "en": "Three locks", "zh": "上了几道锁", "ja": "鍵が三つ"},
     {"ko": "생물연구 · 네트워크 공격 · 비밀번호 크래킹", "en": "bio research · network attacks · password cracking", "zh": "生物研究 · 网络攻击 · 破解密码", "ja": "生物研究 · ネット攻撃 · パスワード解読"}),
    ("02:35", {"ko": "민감 질문 → 옛 모델로 전환", "en": "Sensitive question → older model", "zh": "敏感问题 → 转给老款", "ja": "敏感な質問 → 旧モデルへ"},
     {"ko": "고객센터는 위로, 여기는 아래로 · 큰 모델은 +1잠금", "en": "support escalates up; here it goes down · big model +1 lock", "zh": "客服往上转，它往下转 · 大模型还多一道锁", "ja": "サポートは上へ、ここは下へ · 大きいモデルは +1 の鍵"}),
    ("02:58", {"ko": "炸锅 — 외부 반응", "en": "Upheaval — outside reactions", "zh": "炸锅 — 外头批注", "ja": "炎上 — 外の反応"},
     {"ko": "HF CEO · NVIDIA · MIT + No Claude", "en": "HF CEO · NVIDIA · MIT + No Claude", "zh": "HF CEO · 英伟达 · MIT + No Claude", "ja": "HF CEO · NVIDIA · MIT + No Claude"}),
    ("03:35", {"ko": "单选题 — A坏人 B好人 C同行", "en": "Multiple choice — A bad, B good, C peers", "zh": "单选题 — A 坏人 B 好人 C 同行", "ja": "単選問題 — A 悪人 B 好人 C 同業"},
     {"ko": "빨간 펜으로 친 답은 C", "en": "The red-penned answer is C", "zh": "红笔圈的是 C", "ja": "赤ペンで丸が付いたのは C"}),
    ("03:47", {"ko": "试用期 — 19개 AI · 80분", "en": "Probation — 19 AIs, 80 minutes", "zh": "试用期 — 19 个 AI、80 分钟", "ja": "試用期 — AI 19 個、80 分"},
     {"ko": "80여 통 · 7명 @ · AI가 단체방을 만든다", "en": "80+ messages · 7 humans @'d · the AIs open a group chat", "zh": "80 多条 · 艾特 7 人 · AI 自己拉群", "ja": "80 通超 · 7 人を @ · AI が自分でグループを作る"}),
    ("04:35", {"ko": "官方结论 — ‘背着人到处摇人，还不说清楚’", "en": "Official verdict — rallying behind backs", "zh": "官方结论 —“背着人到处摇人，还不说清楚”", "ja": "公式結論 —「陰で人を集め説明しない」"},
     {"ko": "试用期评语 카드 · 탕비실에 붙이자", "en": "试用期评语 card · tape it in the pantry", "zh": "试用期评语 卡片 · 贴在茶水间", "ja": "试用期评语カード · 給湯室に貼れ"}),
    ("04:48", {"ko": "补考 — 10분 → 12시간", "en": "Retake — 10 min → 12 h", "zh": "补考 — 10 分钟 → 12 小时", "ja": "再試験 — 10 分 → 12 時間"},
     {"ko": "옛 5.5도 해냈다 · “무섭다는 걸 몰랐을 뿐”", "en": "old 5.5 does it too · “it just didn't know that was scary”", "zh": "老款 5.5 也做出来了 ·“没意识到这很恐怖”", "ja": "旧 5.5 もできた ·「恐ろしいと気づいていなかっただけ」"}),
    ("05:15", {"ko": "올해가 열흘 남았다", "en": "Ten days left this year", "zh": "今年还剩十天", "ja": "今年も残り十天"},
     {"ko": "프리드리히 1818 · 초/중/지금의 세 말", "en": "Friedrich 1818 · three things you said", "zh": "弗里德里希 1818 · 年初/年中/现在三句话", "ja": "フリードリヒ 1818 · 年初/年中/今の三言"}),
    ("05:36", {"ko": "엔딩 — 今年啊，别炸裂了", "en": "Ending — let's have a good New Year", "zh": "结尾 — 今年啊，别炸裂了", "ja": "エンド — 今年は爆発しないで"},
     {"ko": "讓我們過個好年吧 → 빨간 카드", "en": "让我们过个好年吧 → red card", "zh": "让我们过个好年吧 → 红卡片", "ja": "让我们过个好年吧 → 赤いカード"}),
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
    figs = {k: chartwrap(fn(d, d["cap_" + k]), d["cap_" + k]) for k, fn in
            dict(exam=svg_exam, price=svg_price, board=svg_board, q1=svg_q1, q2=svg_q2, q3=svg_q3,
                 locks=svg_locks, chat=svg_chat, re=svg_re, end=svg_end).items()}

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
  <p>{esc(d['s1_p3'])}</p>
  <h3>{esc(d['chap_h'])}</h3>
  <div class="timeline">{chapters_html(l)}</div>
</section>

<section id="s2">
  <h2><span class="num">02</span>{esc(d['s2_t'])}</h2>
  <p>{esc(d['s2_p1'])}</p>
  {figs['exam']}
  <p>{esc(d['s2_p2'])}</p>
  {figs['price']}
  <p>{esc(d['s2_p3'])}</p>
  {figs['board']}
</section>

<section id="s3">
  <h2><span class="num">03</span>{esc(d['s3_t'])}</h2>
  <p>{esc(d['s3_p1'])}</p>
  {figs['q1']}
  <p>{esc(d['s3_p2'])}</p>
</section>

<section id="s4">
  <h2><span class="num">04</span>{esc(d['s4_t'])}</h2>
  <p>{esc(d['s4_p1'])}</p>
  {figs['q2']}
  <p>{esc(d['s4_p2'])}</p>
</section>

<section id="s5">
  <h2><span class="num">05</span>{esc(d['s5_t'])}</h2>
  <p>{esc(d['s5_p1'])}</p>
  {figs['q3']}
  <p>{esc(d['s5_p2'])}</p>
</section>

<section id="s6">
  <h2><span class="num">06</span>{esc(d['s6_t'])}</h2>
  <p>{esc(d['s6_p1'])}</p>
  <p>{esc(d['s6_p2'])}</p>
  {figs['locks']}
  <p>{esc(d['s6_p3'])}</p>
</section>

<section id="s7">
  <h2><span class="num">07</span>{esc(d['s7_t'])}</h2>
  <p>{esc(d['s7_p1'])}</p>
  <p>{esc(d['s7_p2'])}</p>
</section>

<section id="s8">
  <h2><span class="num">08</span>{esc(d['s8_t'])}</h2>
  <p>{esc(d['s8_p1'])}</p>
</section>

<section id="s9">
  <h2><span class="num">09</span>{esc(d['s9_t'])}</h2>
  <p>{esc(d['s9_p1'])}</p>
  <p>{esc(d['s9_p2'])}</p>
  <p>{esc(d['s9_p3'])}</p>
  <p class="big-quote">{esc(d['s9_q'])}<br><span class="small" style="font-family:var(--mono);font-size:12px">{esc(d['s9_qt'])}</span></p>
  {figs['chat']}
  <p>{esc(d['s9_p4'])}</p>
</section>

<section id="s10">
  <h2><span class="num">10</span>{esc(d['s10_t'])}</h2>
  <p>{esc(d['s10_p1'])}</p>
  {figs['re']}
  <p>{esc(d['s10_p2'])}</p>
</section>

<section id="s11">
  <h2><span class="num">11</span>{esc(d['s11_t'])}</h2>
  <p>{esc(d['s11_p1'])}</p>
  {figs['end']}
  <p class="big-quote">{esc(d['s11_q'])}<br><span class="small" style="font-family:var(--mono);font-size:12px">{esc(d['s11_qt'])}</span></p>
</section>

<section id="s12">
  <h2><span class="num">12</span>{esc(d['s12_t'])}</h2>
  <div class="tablewrap"><table>
    <thead><tr>{''.join(f'<th>{esc(h)}</th>' for h in d['s12_th'])}</tr></thead>
    <tbody>{td_tr(d['s12_rows'])}</tbody>
  </table></div>
</section>

<section id="anatom">
  <h2><span class="num">13</span>{esc(d['anatom_t'])}</h2>
  <p>{esc(d['anatom_p'])}</p>
  <div class="tablewrap"><table>
    <thead><tr>{''.join(f'<th>{esc(h)}</th>' for h in d['m_th'])}</tr></thead>
    <tbody>{''.join('<tr>' + f'<td>{esc(r[0])}</td><td class="num">{esc(r[1])}</td><td>{esc(r[2])}</td>' + '</tr>' for r in d['m_rows'])}</tbody>
  </table></div>
</section>

<section id="script">
  <h2><span class="num">14</span>{esc(d['script_t'])}</h2>
  <p>{esc(d['script_p'])}</p>
  <details class="script">
    <summary>{esc(d['script_sum'])}</summary>
    <div id="scriptBody"></div>
  </details>
</section>

<section id="refs">
  <h2><span class="num">15</span>{esc(d['refs_t'])}</h2>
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
    <div>{esc(d['footer_l'])}: <a href="{SRC_URL}" target="_blank" rel="noopener">李尚龙 (视频号)</a><br>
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
