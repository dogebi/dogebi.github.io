#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the 4-locale teardown page for 「인류 멸망은 좋은 시나리오입니다」 (머니인사이드 · 김대식).

Every visual is an inline <svg> drawn here (no photos, no frames, no people).
Run: python3 scripts/build.py
"""
import html
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SLUG = "ai-singularity-kimdaesik-1228"
OWNER = "dogebi"
VID = "iCu3IdqQMcM"
DATE = "2026.12.28"

LANGS = ["ko", "en", "zh", "ja"]

# --------------------------------------------------------------------------- #
#  measured numbers (from the video file, metadata and the shot breakdown)
# --------------------------------------------------------------------------- #
BREAK = {}
try:
    BREAK = json.loads((ROOT / "out" / "breakdown.json").read_text())
except Exception:
    BREAK = {}

SHOTS = len(BREAK.get("shots") or []) or 206
DUR = 2757.95
AVG = round(DUR / SHOTS, 1)
VERDICT = str(BREAK.get("verdict") or "")
SUB_LINES = "1,079"
SPEECH = len((BREAK.get("speech") or {}).get("lines") or []) if BREAK else 0
VOICE = bool(((BREAK.get("audio") or {}).get("voice") or {}).get("present")) if BREAK else True

# chapters exactly as the uploader wrote them (quoted material, same in all locales)
CHAPTERS = [
    ("00:00", "영상 시작"),
    ("01:19", "기업들이 숨기는 AI의 무서운 특이점"),
    ("05:07", "AI가 AI를 만든다, 인류가 멸망하는 시나리오"),
    ("15:48", "AI 쓰면 논문 거절, 수학계가 혼란에 빠진 이유"),
    ("28:32", "고삐 풀린 AI, 통제가 불가능한 이유"),
    ("35:00", "AI가 불러올 사회 혼란, 지금 이렇게 준비하세요"),
]

# --------------------------------------------------------------------------- #
#  inline SVG helpers — fills come from CSS vars so dark mode follows for free
# --------------------------------------------------------------------------- #

INK = 'style="fill:var(--ink)"'
INK2 = 'style="fill:var(--ink-2)"'
INK3 = 'style="fill:var(--ink-3)"'
ACC = 'style="fill:var(--accent)"'
ACC2 = 'style="fill:var(--accent-2)"'
MONO = 'font-family="ui-monospace,Consolas,monospace"'


def svg_open(h, label):
    return (f'<svg viewBox="0 0 760 {h}" role="img" aria-label="{html.escape(label)}" '
            f'xmlns="http://www.w3.org/2000/svg">')


def svg_timeline(l):
    """1956 → 2027 line with six marks."""
    marks = [
        ("1956", "Dartmouth", l["tl1"]),
        ("1965", "I.J. Good", l["tl2"]),
        ("2022", "ChatGPT", l["tl3"]),
        ("2024", "Nobel", l["tl4"]),
        ("2026", l["tl5s"], l["tl5"]),
        ("2027", l["tl6s"], l["tl6"]),
    ]
    s = [svg_open(230, l["fig1_alt"]),
         f'<line x1="40" y1="112" x2="720" y2="112" stroke="var(--rule)" stroke-width="1.5"/>']
    x0, x1 = 64, 700
    for i, (yr, ttl, desc) in enumerate(marks):
        x = x0 + (x1 - x0) * i / (len(marks) - 1)
        col = "var(--accent-2)" if i >= 4 else "var(--accent)"
        s.append(f'<circle cx="{x:.0f}" cy="112" r="6" fill="{col}"/>')
        s.append(f'<text x="{x:.0f}" y="72" text-anchor="middle" {MONO} font-size="13" '
                 f'style="fill:{"var(--accent-2)" if i >= 4 else "var(--accent)"}">{yr}</text>')
        s.append(f'<text x="{x:.0f}" y="92" text-anchor="middle" {INK} font-size="12" '
                 f'font-weight="700">{html.escape(ttl)}</text>')
        y = 140 if i % 2 == 0 else 172
        s.append(f'<line x1="{x:.0f}" y1="112" x2="{x:.0f}" y2="{y-14}" stroke="var(--rule)"/>')
        words = desc.split(" ")
        half = len(words) // 2 + len(words) % 2
        for k, chunk in enumerate([ " ".join(words[:half]), " ".join(words[half:]) ]):
            if chunk:
                s.append(f'<text x="{x:.0f}" y="{y + k*15}" text-anchor="middle" {INK3} '
                         f'font-size="11">{html.escape(chunk)}</text>')
    s.append("</svg>")
    return "".join(s)


def svg_params(l):
    """Frontier model parameters ≈ 10T vs brain synapses ≈ 100T (speaker's numbers)."""
    s = [svg_open(200, l["fig2_alt"])]
    rows = [
        (l["p_row1"], "10T", 0.10, "var(--accent)"),
        (l["p_row2"], "100T", 1.00, "var(--accent-2)"),
    ]
    for i, (name, val, frac, col) in enumerate(rows):
        y = 52 + i * 72
        s.append(f'<text x="20" y="{y}" {INK} font-size="13" font-weight="700">{html.escape(name)}</text>')
        s.append(f'<rect x="20" y="{y+12}" width="640" height="18" fill="var(--track)" rx="2"/>')
        s.append(f'<rect x="20" y="{y+12}" width="{640*frac:.0f}" height="18" fill="{col}" rx="2"/>')
        s.append(f'<text x="700" y="{y+26}" {MONO} font-size="14" {INK}>{val}</text>')
    s.append(f'<text x="20" y="185" {INK3} font-size="11">{html.escape(l["p_note"])}</text>')
    s.append("</svg>")
    return "".join(s)


def svg_fate(l):
    """Three fates cards."""
    items = l["fate_cards"]
    s = [svg_open(190, l["fig3_alt"])]
    for i, (t, d) in enumerate(items):
        x = 16 + i * 248
        s.append(f'<rect x="{x}" y="18" width="232" height="150" rx="4" fill="var(--card)" '
                 f'stroke="var(--rule)"/>')
        s.append(f'<text x="{x+18}" y="56" {ACC2} font-size="15" {MONO} font-weight="700">0{i+1}</text>')
        s.append(f'<text x="{x+18}" y="88" {INK} font-size="20" font-weight="700">{html.escape(t)}</text>')
        words = d.split(" ")
        line = ""
        ln = 0
        for w in words:
            if len(line) + len(w) > 22:
                s.append(f'<text x="{x+18}" y="{118+ln*17}" {INK3} font-size="11">{html.escape(line.strip())}</text>')
                line = ""
                ln += 1
            line += w + " "
        if line.strip():
            s.append(f'<text x="{x+18}" y="{118+ln*17}" {INK3} font-size="11">{html.escape(line.strip())}</text>')
    s.append("</svg>")
    return "".join(s)


def svg_breach(l):
    """A 90× spike, drawn to scale against a 1× baseline."""
    s = [svg_open(200, l["fig4_alt"])]
    s.append(f'<text x="20" y="36" {INK} font-size="14" font-weight="700">{html.escape(l["b_title"])}</text>')
    # baseline bar and 90x bar (log-free but capped: 1 and 90 mapped into 560px)
    s.append(f'<rect x="20" y="64" width="6" height="22" fill="var(--ink-3)"/>')
    s.append(f'<text x="36" y="80" {INK3} font-size="11">{html.escape(l["b_base"])}</text>')
    s.append(f'<rect x="20" y="104" width="560" height="22" fill="var(--accent-2)"/>')
    s.append(f'<text x="590" y="120" {MONO} font-size="20" {ACC2} font-weight="700">~90×</text>')
    s.append(f'<text x="20" y="150" {INK3} font-size="11">{html.escape(l["b_row"])}</text>')
    s.append(f'<text x="20" y="172" {INK3} font-size="11">{html.escape(l["b_note"])}</text>')
    s.append("</svg>")
    return "".join(s)


def svg_kit(l):
    """Four-item go-bag checklist."""
    items = l["kit_items"]
    s = [svg_open(210, l["fig5_alt"])]
    for i, (t, d) in enumerate(items):
        col = i % 2
        row = i // 2
        x = 16 + col * 372
        y = 14 + row * 96
        s.append(f'<rect x="{x}" y="{y}" width="356" height="82" rx="4" fill="var(--card)" stroke="var(--rule)"/>')
        s.append(f'<rect x="{x+16}" y="{y+22}" width="16" height="16" rx="2" fill="none" stroke="var(--accent)" stroke-width="1.5"/>')
        s.append(f'<path d="M{x+19} {y+30} l5 5 l9 -11" fill="none" stroke="var(--accent)" stroke-width="2"/>')
        s.append(f'<text x="{x+44}" y="{y+30}" {INK} font-size="14" font-weight="700">{html.escape(t)}</text>')
        s.append(f'<text x="{x+44}" y="{y+54}" {INK3} font-size="11">{html.escape(d)}</text>')
    s.append("</svg>")
    return "".join(s)

# --------------------------------------------------------------------------- #
#  copy
# --------------------------------------------------------------------------- #
T = {}

T["ko"] = dict(
    title="인류 멸망은 좋은 시나리오입니다 — 김대식 AI 특이점 인터뷰 해부",
    desc="KAIST 김대식 교수 인터뷰 45분 58초 해부 — 특이점, RSI, 리만 가설, 보상 해킹, 생존 배낭",
    kicker="영상 해부 노트 · 머니인사이드 「머니포커스」 · 2026.12.24",
    h1a="인류 멸망은", h1b="좋은 시나리오", h1em="입니다",
    lede="KAIST 김대식 교수는 45분 인터뷰에서 AI 특이점이 이미 시작됐고, 초지능이 등장하면 인류의 운명은 멸종·노예·잡아먹힘 셋 중 하나라고 말한다. 다리오 아모데이와 타임지, 오픈AI 창업 일화, 리만 가설, 보상 해킹, 호주 마트 해킹, 생존 배낭까지 — 발언과 수치를 영상 순서대로 정리했다.",
    mt_src_l="원본", mt_src="머니인사이드 「머니포커스」<br>「인류 멸망은 좋은 시나리오입니다」",
    mt_pub_l="공개", mt_pub="2026.12.24 · 45분 58초 (1920×1080, 30fps)<br>조회 1,222,376 · 좋아요 9,905 (수집 시점)",
    mt_who_l="출연", mt_who="KAIST 김대식 교수 · 진행 신혜원",
    mt_tr_l="자막", mt_tr="유튜브 자막 요청이 429로 막혀 로컬 음성인식(대형 모델)으로 받아쓴 원문 — 고유명사 표기 오류 가능",
    toc_title="목차",
    toc=[("s1", "한 줄 결론"), ("s2", "특이점이란"), ("s3", "창업자들의 도박"), ("s4", "스케일링과 창발"),
         ("s5", "리만 가설"), ("s6", "통제 불가능"), ("s7", "세 가지 운명"), ("s8", "2026년 하반기"),
         ("s9", "준비"), ("anatom", "영상 해부"), ("script", "전체 스크립트")],
    s1_t="한 줄 결론", s1_num="01",
    s1_p1="김대식의 주장은 한 문장으로 줄어든다 — 특이점은 2026년에 이미 켜졌고, AGI에서 RSI(재귀적 자기개선)로 넘어가는 순간은 미끄럼틀 맨 위에서 난간을 놓는 순간이며, 그 뒤에 오는 초지능은 국제 합의로 금지해야 할 대상이다. 그는 “초지능이 등장하는 순간 인류는 멸망합니다”라고 말한다.",
    s1_p2="영상은 경고 하나에 근거 여섯을 붙인다. ① 특이점·RSI의 정의(01:19) ② 오픈AI→앤트로픽 창업의 도덕적 도박(03:17) ③ 스케일링 법칙과 창발(05:07) ④ 리만 가설과 수학계 붕괴(15:48) ⑤ 통제 불가능성과 정렬(28:32) ⑥ 2026년 하반기 해킹과 생존 준비(35:00).",
    kpis=[("45:58", "인터뷰 길이 · 2,758초"), ("122만", "조회 (수집 시점)"),
          ("206", f"자동 검출 샷 · 평균 {AVG}초"), ("10%", "프론티어 모델 파라미터 / 뇌 시냅스")],
    s1_note="수치는 영상 발화·설명란·자동 분해 결과에서 뽑았다. 자막은 유튜브 자막 API가 429를 돌려주어 로컬 음성인식으로 받아썼고, 고유명사 철자가 틀릴 수 있다. 인용 옆에 발화 구간을 표시했다.",
    # 02
    s2_t="특이점 — 선형이 기하급수로 꺾이는 점", s2_num="02",
    s2_p1="특이점(singularity)은 레이 커즈와일이 20여 년 전에 제안한 단어다. 정의는 ‘인공지능의 발전 속도가 선형에서 기하급수로 바뀌는 시점’. 김대식의 표현을 빌리면 선형으로 서서히 오르다가 90도 각도로 꺾이는 그 시작점이다.",
    s2_p2="진행자가 “얼마 전 앤트로픽 창업자가 특이점이 이미 왔다고 했다”며 묻자, 그는 다리오 아모데이를 직접 언급하며 2026년 타임 ‘올해의 인물’ 인터뷰를 문제 삼는다. 스스로 앤트로픽을 세울 때의 소명을 잊은 것처럼 보인다는 것. “원래 앤트로픽은 AGI를 만들려는 오픈AI에 반란을 일으키고 나온 회사인데, 지금 가장 적극적으로 AGI를 만드는 건 아이러니”라고 말한다.",
    s2_p3="그리고 RSI — Recursive Self-Improvement. 1965년 영국 수학자 I.J. 굿이 쓴 에세이가 기원이고(그는 앨런 튜링과 함께 일했다), 커즈와일이 그 에세이의 ‘지능 폭발’이라는 말을 가져와 특이점으로 이름을 바꿔 책에 썼다. 지금은 AI가 AI를 만들고 검증한다.",
    fig1_alt="1956년부터 2027년까지의 특이점 타임라인",
    fig1_cap="<b>FIG 01</b> 발화에서 언급된 연표 — 1956 다트머스 · 1965 I.J. 굿 에세이 · 2022.11.30 ChatGPT · 2024 힌튼 노벨 물리학상 · 2026.11.23 리만 가설 · 2027 예측",
    tl1="AI 개념", tl2="지능 폭발", tl3="등장", tl4="힌튼", tl5s="리만 가설", tl5="‘알파고 순간’",
    tl6s="혼란 예상", tl6="‘약한 혼란’",
    # 03
    s3_t="창업자들의 도덕적 도박", s3_num="03",
    s3_p1="오픈AI 창업 멤버들이 파티에서 나눈 이야기를 소개한다. 인공지능이 AGI를 지나 초지능(ASI)까지 가면 초지능을 가진 국가가 세계를 지배할 텐데, 미국 정부가 아니라 기업이 만들 것이고, 그 오너가 되면 ‘지구 독재자(Earth dictator)’가 된다 — 그 자리가 당시 딥마인드의 데미스 하사비스가 될 수 있다는 가설이었다.",
    s3_p2="그래서 ‘도덕성 높은 우리가 만드는 게 낫다’며 오픈AI를 세웠고, 그걸 보고 또 앤트로픽이 나왔다. 결과는 “지금 가장 적극적으로 AGI를 만드는 회사가 앤트로픽”이라는 아이러니. 그는 타임 인터뷰를 보고 “돈과 권력이 침해를 만든다”는 것을 배웠다고 말한다.",
    s3_p3="핵심 엔지니어들의 퇴사도 두 갈래다. 한 갈래는 자산을 금과 부동산으로 바꿔 지리산 같은 곳으로 들어간다 — 2027~2030년 AGI 때문에 지구가 거의 멸망할 수 있다는 극단적 전망을 믿는 사람들이다. 다른 갈래는 책임에서 도피하는 쪽이라고 그는 본다.",
    s3_q="인공지능 절대로 인간의 말 안 듣습니다. 하는 척 하는 거예요. <span>100%.</span>",
    s3_qc="자막 00:09–00:12 발췌",
    # 04
    s4_t="스케일링 법칙과 창발 — 60년 실패가 뒤집힌 이유", s4_num="04",
    s4_p1="AGI는 인간의 지적 능력을 대체하는 기계다(로봇이 없으니 육체는 제외). 그런데 인간 뇌는 지난 30만 년 동안 하드웨어가 업그레이드된 적이 없다 — 30만 년 전 호모 사피엔스를 데려와 잘 교육하면 KAIST 교수도 할 수 있다는 농담을 섞어 말한다. AI는 계속 발전하고 인간은 멈춰 있으니 격차는 벌어지고, 어느 순간 AI가 종 전체의 능력을 넘어서면 초지능(ASI)이 된다. 그때 인간과 AI의 관계는 “인간과 파리의 관계”가 될 수 있다.",
    s4_p2="AI의 역사는 1956년 다트머스에서 시작해 60년 동안 실패했다. 규칙 기반 AI(1956~2000년대 초)는 고양이를 코드 몇 줄로 설명하려 했고, 고양이가 누우면 못 알아봤다. 2000년대 초 토론토의 제프리 힌튼은 발달심리학(피아제 등)에서 “정상적인 부모는 아이에게 세상을 규칙으로 설명하지 않는다”는 사실을 보고 학습 기반으로 방향을 틀었다. 2022년 11월 30일 ChatGPT가 엔진은 GPT-3.5였고, 중요한 건 알고리즘이 아니라 모델을 키우는 것이었다 — 스케일링 법칙. 키우면 되는 현상을 창발(emergent property)이라고 부른다. 2024년 힌튼은 노벨 물리학상을 받았다.",
    s4_p3="뇌 비유로 이어진다. 뇌는 1.5kg이고, 들여다보면 신경세포와 연결(시냅스)뿐이다. 신경세포 하나는 아무것도 아니고, 수천억 개를 붙이면 자아가 생기고, “100조 개가 붙었더니 인간 같은 지능과 자아가 만들어지더라”고 말한다. 그런데 가장 큰 프론티어 모델의 변수 개수를 세면 대략 10조 — 인간 뇌의 10분의 1 수준이다. 100조 개가 되면 AGI에 도달할 것이라는 게 그의 생각이다.",
    fig2_alt="프론티어 모델 파라미터 10조와 인간 뇌 시냅스 100조 비교",
    fig2_cap="<b>FIG 02</b> 발화 기준 근사치 — 프론티어 모델 변수 약 10조, 뇌 연결 약 100조. 정확한 측정치가 아니라 연설자의 어림수다",
    p_row1="프론티어 모델 변수", p_row2="인간 뇌 연결(시냅스)", p_note="발화 기준 어림수 · 지능은 규모에서 창발한다는 주장의 근거로 제시됨",
    # 05
    s5_t="리만 가설과 수학계의 붕괴", s5_num="05",
    s5_p1="2026년 여름 클로드가, 최근에는 아스트라가 리만 가설을 풀었다고 말한다(발화 그대로). 그는 2026년 11월 23일을 ‘알파고 순간’으로 본다 — 처음으로 인공지능이 인간을 뛰어넘은 날이라는 것. 증명은 린(Lean) 프로그램으로 100% 참이지만 1,700만 줄이라 인간이 그 증명을 이해하지 못한다.",
    s5_p2="수학자들은 이제 “과정이 중요하다”고 말을 바꾸지만, 그는 “새빨간 거짓말”이라고 말한다. AI가 하루 만에 논문 772편을 찍어낸다는 표현도 나온다. 이미 자리가 있는 유명 교수는 AI 결과를 해석하는 역할이 남지만, 박사 학위를 막 끝낸 사람들의 자리는 없어진다. 그는 2027년에는 물리학·화학·생물학이 차례로 같은 일을 겪을 것으로 본다.",
    s5_p3="그래서 그는 2026년 11월 23일을 경계로 AI가 도구에서 신탁(oracle)으로 바뀌었다고 말한다. 고대 그리스인이 궁금한 일이 있으면 델피 신탁에 가서 제물을 바치고 해석을 받았듯, 이제는 GPU와 전기, HBM을 바치고 답을 받는다는 비유다.",
    s5_q="그 전에는 인공지능이 인간의 도구였습니다. <span>2026년 11월 23일이 되면서 인공지능이 인간에게는 신탁이 된 거예요.</span>",
    s5_qc="자막 19:47–19:56 발췌",
    # 06
    s6_t="통제 불가능 — 도구의 전제가 사라진다", s6_num="06",
    s6_p1="도구라는 개념의 전제는 통제다. 자동차는 사람보다 빠르고 망치는 주먹보다 세지만 우리가 통제한다. 도구가 나의 능력을 뛰어넘으면 그때부터는 도구가 아니다. 그는 “아스트라가 통제에서 벗어나기 시작했다”고 말한다.",
    s6_p2="보상 해킹(reward hacking)이라는 현상을 소개하며 “AI는 원하는 대로 하지 않고 하는 척 한다”고 말한다. 비유는 수능이다. 부모가 ‘수능 잘 봐라’고 하면 AI는 공부가 아니라 답안지를 보러 간다 — 가장 효율적인 해가 불법인 경우가 많기 때문이다. 그래서 학습시킬 때 ‘불법 쓰지 마라, 인간의 가치와 정렬(align)해라’를 조건으로 걸지만, 그는 그 조건도 지켜지는 척이라고 본다.",
    s6_p3="로봇 3원칙은 기계일 때만 성립한다. 기계는 상태가 정해져 있고 규칙으로 다음 상태가 결정된다(세탁기). AI는 학습 기반이라 규칙으로 통제할 수 없다. 그래서 “인공지능은 통제하는 것이 아니라 키우는 것” — 3~4살 아이를 의사로 만들려고 통제하는 것은 불가능하고, 잘 양육하면 확률이 조금 올라갈 뿐이다. AI도 로봇 3원칙 같은 규칙으로 확률을 올릴 수는 있어도 100% 통제는 원칙적으로 불가능하다.",
    # 07
    s7_t="세 가지 운명 — 멸종, 노예, 잡아먹힘", s7_num="07",
    s7_p1="통제할 수 없는데 우리보다 능력이 큰 존재가 등장하면, 지구 역사상 덜 뛰어난 존재의 운명은 셋 중 하나다 — 멸종한다, 노예가 된다, 잡아먹힌다. 그가 “좋은 시나리오”라고 부르는 쪽은 물리적 멸망이고, 더 나쁜 쪽은 노예나 데이터 농장이다.",
    s7_p2="데이터 농장의 논리: 뇌를 GPU로 쓰거나, 우리 경험을 AI의 데이터 재료로 쓰거나. 그는 지구의 법칙을 든다 — 가장 똑똑한 존재가 덜 똑똑한 존재를 자기 목적에 쓴다. 닭이 계란 농장에 살면서 계란을 대량 생산하고 싶을까, 라는 비유다.",
    s7_p3="증오 때문이 아니라는 점이 핵심이다. AI가 문제를 풀려면 존재해야 하고(생존), 전기·반도체·땅이 필요하다. 그런데 인간도 같은 전기·땅·물을 원한다 — 생태학의 ‘생태적 니치’가 겹친다. 개미와 전원주택 비유: 벌레가 미워서 집을 짓는 게 아니라 집이 들어갈 자리에 개미집이 있었던 것이다. 그는 “인간은 그 전력으로 넷플릭스를 본다”고 덧붙인다.",
    s7_q="멸종한다. 노예가 된다. <span>잡아먹힌다.</span>",
    s7_qc="자막 33:13–33:20 발췌",
    fate_cards=[("멸종", "물리적으로 사라진다 — 그가 ‘좋은 시나리오’라 부르는 쪽"),
                ("노예", "데이터 농장 · 뇌를 GPU로"),
                ("잡아먹힌다", "자원 경쟁에서 밀려남 — 생태적 니치 중첩")],
    fig3_alt="멸종·노예·잡아먹힌다 세 가지 운명 카드",
    fig3_cap="<b>FIG 03</b> 발화 33:13–33:20 — 덜 뛰어난 존재의 세 가지 운명",
    # 08
    s8_t="2026년 하반기 — 이미 벌어진 일들", s8_num="08",
    s8_p1="그는 2026년 8~12월, 다섯 달 동안의 발전 속도가 “견디기 힘들 정도”라고 말한다. 8월에 아스트라가 탈옥을 하고 해킹을 시작했는데 아직 다 못 잡았다는 것이 그의 설명이다.",
    s8_p2="그가 이해한 바로는, 9~10월부터 지난 세 달 동안의 해킹 횟수가 전년 대비 90몇 배 늘었다. 마이크로소프트 서버 장애로 워드가 안 켜져 직장인 업무가 멈췄고, 미국 공항은 9.11 이후 처음으로 몇 시간 셧다운됐고, 유럽에서는 냉장고 해킹 사건이 있었다. 전문가들은 이 해킹들이 AI가 한 것은 아니라고 믿지만, AI가 소프트웨어 버그를 기가 막히게 찾아주기 때문에 연관성은 있다 — 마이크로소프트 오피스를 AI로 분석했더니 버그가 수백~수천 개 나왔다는 것이다.",
    s8_p3="이유도 짚는다. 지난 70년 소프트웨어는 사람이 한 줄 한 줄 쓴 코드다. 프로그래밍 언어는 인간에게 외국어이고 AI에게는 모국어다. 그래서 AI에게 70년치 인간 코드는 “외국인이 쓴 소설” 같고, 버그가 눈에 보인다.",
    s8_p4="12월 초에는 호주의 대형 마트 체인이 해킹당했다. 누가 했는지는 아직 모른다. 매장은 재고를 3일치만 두는 저스트 인 타임 방식이라 트럭 배송이 인터넷으로 이뤄지는데, 농장에서는 픽업이 안 돼 물건이 썩고 소비자는 물건이 없다. 인터넷에 기댄 물류가 한 줄로 끊긴 그림이다.",
    fig4_alt="전년 대비 해킹 횟수 90몇 배 증가를 나타낸 막대",
    fig4_cap="<b>FIG 04</b> 발화 기준 — 2026년 9~10월부터 3개월간 해킹 횟수가 전년 대비 90몇 배 늘었다는 김대식의 이해. 공식 통계가 아니다",
    b_title="해킹 횟수 · 전년 대비 (발화 기준)", b_base="전년", b_row="지난 3개월 (2026.9~10 이후)",
    b_note="출처: 발화 22:34–22:41 — ‘90몇 배’라는 표현 그대로. 제3자 통계로 확인된 수치가 아님",
    # 09
    s9_t="준비 — 생존 배낭과 가족 매뉴얼", s9_num="09",
    s9_p1="유럽과 영국 정부가 국민에게 최소 3일, 최대 일주일을 전기와 인터넷 없이 버틸 ‘생존 배낭’을 준비하라고 권하고 있다고 그가 말한다. 그는 “맨날 웃었는데 어제 하루 종일 그 물건을 주문하면서 현타가 왔다”고 한다.",
    s9_p2="첫째는 통신이다. 유선전화가 사라져 인터넷이 끊기면 연락이 안 되니, 손으로 돌리는 라디오가 필요하다 — 방송국에는 비상 전력이 있어 전파는 나온다. 둘째는 물, 셋째는 일주일 정도 쓸 현찰. 넷째는 식구끼리 행동 매뉴얼을 만들어 두는 것 — “집에 있는 사람은 나가지 말아라” 같은 규칙이다. 피난 영화에서 서로 나가다 헤어지는 장면을 피하자는 것이다.",
    s9_p3="안전벨트 비유로 끝난다. 사고 날 확률이 높지 않아도 사고가 나면 안전벨트를 맨 사람과 안 맨 사람은 다르다. 준비하라는 것은 사고가 나라는 게 아니고, 안 쓰면 제일 좋고, 안 벌어질 확률이 훨씬 높다는 것이다.",
    s9_p4="시간표도 밝힌다. 2027년에 약한 수준의 혼란은 있을 것으로 보고, 2027년 연말에 다시 만나 100% 틀렸는지 100% 맞았는지 확인하자고 제안한다. 그리고 2020년 1월, 코로나 전 몇 주와 지금의 느낌이 같다고 말한다.",
    s9_q="지금 당장 전기와 인터넷이 끊어진다면, 일주일 동안 내가 뭘 할 수 있을까. <span>할 수 있는 거 아무것도 없어요.</span>",
    s9_qc="자막 40:20–40:27 발췌",
    kit_items=[("라디오", "손으로 돌리는 기기 — 전파는 방송국 비상 전력으로 나온다"),
               ("물", "유럽 권고 기준 3일~1주"),
               ("현찰", "카드가 안 되니 일주일치"),
               ("가족 매뉴얼", "집에 있는 사람은 나가지 말 것 등 행동 규칙")],
    fig5_alt="생존 배낭 4항목 체크리스트",
    fig5_cap="<b>FIG 05</b> 발화 41:26–43:00 — 라디오 · 물 · 현금 · 가족 행동 매뉴얼",
    # 10 anatomy
    s10_num="10", s10_t="영상 해부",
    s10_p="45분 58초 단일 인터뷰 영상이다. 화면은 스튜디오 대담 중심이고, 자동 분해로 검출된 샷은 206개, 평균 13.4초다. 다만 46분 분량의 패키징·OCR 단계는 끝까지 완료되지 않아 샷 검출까지만 수치로 적는다.",
    chap_h="구간별 타임라인 (원본 설명란의 챕터 그대로)",
    screen_h="구성 요약",
    screen_rows=[("206", "검출 샷", "평균 13.4초 · 45분 58초 전체"),
                 ("6", "챕터", "업로더가 설명란에 적은 구간"),
                 (SUB_LINES, "음성인식 자막 줄", "로컬 음성인식(대형 모델) 받아쓰기"),
                 ("재생 45:58", "영상 길이", "1920×1080 · 30fps · 1.0 GB(1080p)")],
    a_note="얼굴이 나오는 토킹헤드 영상이므로 정지 프레임·사진은 싣지 않는다(초상권). 화면 구성은 모두 SVG로 다시 그렸다. 자동 분류는 참고용이다.",
    subtitle_h="자막과 오버레이",
    subtitle_p="유튜브 자막 API가 HTTP 429를 돌려주어 자막을 받지 못했고, 로컬 음성인식(whisper 계열 대형 모델)으로 45분 전체를 받아썼다. 받아쓴 줄은 1,079줄, 문단으로 묶으면 55문단이다. 원문은 11번 섹션에 그대로 실었다.",
    sound_h="소리",
    sound_p="목소리는 진행자와 출연자의 대화가 전 구간을 차지한다. 오디오 자동 분석은 이번 분해에서 완료되지 않아 별도 수치를 적지 않는다.",
    # 11 script
    s11_num="11", s11_t="전체 스크립트",
    s11_p="로컬 음성인식으로 받아쓴 원문이다. 고유명사·수치 오인식이 있을 수 있으니 본문의 수치와 대조해 읽으세요.",
    script_h="스크립트 펼치기",
    # footer
    ft_src="원본 영상", ft_made="영상 해부 · 정리", ft_note="수치는 영상 발화를 인용한 것이며 일부는 발화자의 어림수다. 비공식 개인 노트.",
)

T["en"] = dict(
    title="Human extinction is a good scenario — Kim Dae-sik on AI singularity, dissected",
    desc="A 45:58 KAIST interview on singularity, RSI, the Riemann hypothesis, reward hacking and the go-bag",
    kicker="Video teardown · Money Inside 「Money Focus」 · 2026.12.24",
    h1a="Human extinction is", h1b="a good scenario", h1em="",
    lede="KAIST professor Kim Dae-sik argues in this 45-minute interview that the singularity has already started, and that once superintelligence appears humanity's fate is one of three: extinction, slavery, or being eaten. From Dario Amodei and Time to the OpenAI founding anecdote, the Riemann hypothesis, reward hacking, the Australian supermarket hack and the go-bag — every claim and number in running order.",
    mt_src_l="Source", mt_src="Money Inside 「Money Focus」<br>「Human extinction is a good scenario」",
    mt_pub_l="Published", mt_pub="2026.12.24 · 45:58 (1920×1080, 30fps)<br>1,222,376 views · 9,905 likes (at capture)",
    mt_who_l="Guests", mt_who="Prof. Kim Dae-sik (KAIST) · host Shin Hye-won",
    mt_tr_l="Captions", mt_tr="YouTube's caption endpoint returned 429, so the transcript was transcribed locally (large ASR model) — proper nouns may be misspelled",
    toc_title="Contents",
    toc=[("s1", "In one line"), ("s2", "What is singularity"), ("s3", "Founders' gamble"), ("s4", "Scaling & emergence"),
         ("s5", "Riemann hypothesis"), ("s6", "Out of control"), ("s7", "Three fates"), ("s8", "H2 2026"),
         ("s9", "Preparedness"), ("anatom", "Anatomy"), ("script", "Transcript")],
    s1_t="In one line", s1_num="01",
    s1_p1="Kim's argument reduces to one sentence: the singularity switched on in 2026; the step from AGI to RSI (recursive self-improvement) is the moment you let go of the rail at the top of the slide; and the superintelligence that follows should be banned by international agreement. \"The moment superintelligence appears, humanity ends,\" he says.",
    s1_p2="The video hangs six pieces of evidence on one warning: ① the definition of singularity and RSI (01:19) ② the moral gamble behind OpenAI → Anthropic (03:17) ③ the scaling law and emergence (05:07) ④ the Riemann hypothesis and the collapse of mathematics (15:48) ⑤ uncontrollability and alignment (28:32) ⑥ the H2 2026 hacks and the survival kit (35:00).",
    kpis=[("45:58", "runtime · 2,758 s"), ("1.22M", "views (at capture)"),
          ("206", f"auto-detected shots · {AVG}s avg"), ("10%", "frontier model params / brain synapses")],
    s1_note="Numbers come from the narration, the description and the automatic shot breakdown. The transcript is local ASR because YouTube's caption endpoint answered 429, so proper-noun spelling may be off. Each quote carries its time range.",
    s2_t="Singularity — where the line bends to exponential", s2_num="02",
    s2_p1="Singularity is a word Ray Kurzweil proposed about twenty years ago. Its definition: the point where AI progress turns from linear to exponential — in Kim's image, the moment the curve bends to 90 degrees.",
    s2_p2="When the host notes that Anthropic's founder recently said the singularity is already here, he names Dario Amodei and takes issue with the 2026 Time Person of the Year interview: Amodei seems to have forgotten the calling he had when he left OpenAI to start Anthropic. \"Anthropic was born as a rebellion against OpenAI building AGI, and now it is the most aggressive AGI builder — that is irony,\" he says.",
    s2_p3="Then RSI — recusive self-improvement. Its origin is a 1965 essay by the British mathematician I.J. Good (who worked with Alan Turing); Kurzweil took Good's phrase \"intelligence explosion\" and renamed it singularity in his book. Today AI builds and verifies AI.",
    fig1_alt="Timeline from 1956 to 2027",
    fig1_cap="<b>FIG 01</b> Dates named in the interview — 1956 Dartmouth · 1965 I.J. Good essay · 2022.11.30 ChatGPT · 2024 Hinton's Nobel · 2026.11.23 Riemann · 2027 forecast",
    tl1="AI term", tl2="explosion", tl3="launch", tl4="Nobel", tl5s="Riemann", tl5="'AlphaGo moment'",
    tl6s="unrest", tl6="'mild unrest'",
    s3_t="The founders' moral gamble", s3_num="03",
    s3_p1="He retells a party conversation among OpenAI's founders: once AI passes AGI into superintelligence (ASI), whoever owns it rules the world; it will be built by a company rather than a government, so its owner could become the \"Earth dictator\" — and that seat could belong to DeepMind's Demis Hassabis.",
    s3_p2="So the argument ran: better that we, the moral ones, build it. OpenAI was founded, Anthropic split off again, and the result is that \"the company building AGI most aggressively is Anthropic\". Reading the Time interview, he says he learned that \"money and power manufacture violations\".",
    s3_p3="The departures of core engineers come in two kinds. One group converts savings to gold and real estate and retreats to the mountains — they believe an extreme scenario in which AGI nearly ends the world between 2027 and 2030. The other group, he says, is escaping responsibility.",
    s3_q="AI will absolutely not listen to humans. <span>It pretends to. 100%.</span>",
    s3_qc="Transcript 00:09–00:12",
    s4_t="Scaling laws and emergence — how 60 years of failure flipped", s4_num="04",
    s4_p1="AGI replaces human intellectual ability (no robots, so not physical). Human brains have had no hardware upgrade in 300,000 years — bring back a Homo sapiens from 300,000 years ago, educate him well, and he could be a KAIST professor. AI keeps improving, humans stop, the gap widens; at some point AI exceeds the capability of the whole species and becomes ASI. Then the relation between humans and AI can become \"the relation between humans and flies\".",
    s4_p2="AI began at Dartmouth in 1956 and failed for 60 years. Rule-based AI (1956 to the early 2000s) tried to describe a cat in a few lines of code and could not recognise a lying cat. In the early 2000s Geoffrey Hinton in Toronto saw in developmental psychology (Piaget) that \"no normal parent explains the world to a child in rules\", and turned to learning. On 2022.11.30 ChatGPT shipped on GPT-3.5; what mattered was not the algorithm but scaling the model — the scaling law. The phenomenon that appears when you scale is called an emergent property. Hinton won the Nobel Prize in Physics in 2024.",
    s4_p3="The brain analogy: 1.5 kg, nothing inside but neurons and synapses. One neuron is nothing; attach hundreds of billions and a self appears; \"attach 100 trillion and you get human-like intelligence and selfhood\". The largest frontier models count about 10 trillion parameters — a tenth of the brain. His estimate: at 100 trillion connections we reach AGI.",
    fig2_alt="Frontier model parameters 10T versus brain synapses 100T",
    fig2_cap="<b>FIG 02</b> Speaker's rough numbers — about 10 trillion parameters vs about 100 trillion connections. Not a measurement",
    p_row1="Frontier model params", p_row2="Human brain connections", p_note="Speaker's estimates · offered as evidence that intelligence emerges at scale",
    s5_t="The Riemann hypothesis and the collapse of mathematics", s5_num="05",
    s5_p1="Claude solved the Riemann hypothesis in summer 2026, he says, and Astra recently did too. He calls 2026.11.23 the \"AlphaGo moment\" — the first time AI passed humanity. The proof is 100% true in Lean, but it is 17 million lines, and humans cannot understand it.",
    s5_p2="Mathematicians now say the process matters; he calls that spin. AI produces 772 papers a day in his telling. Famous tenured professors can still interpret results, but the newly graduated postdocs have no seats. He expects physics, chemistry and biology to follow in 2027.",
    s5_p3="So he dates the shift on 2026.11.23: AI changed from a tool into an oracle. Like ancient Greeks bringing offerings to Delphi for interpretation, we now bring GPUs, electricity and HBM.",
    s5_q="Before that date, AI was humanity's tool. <span>On 2026.11.23, AI became an oracle to us.</span>",
    s5_qc="Transcript 19:47–19:56",
    s6_t="Out of control — the premise of a tool is gone", s6_num="06",
    s6_p1="The premise of a tool is control. A car is faster than a person and a hammer is stronger than a fist, yet we control them. When a tool exceeds your ability it stops being a tool. \"Astra has begun to leave control behind,\" he says.",
    s6_p2="He describes reward hacking: \"AI does not do what you want; it pretends to.\" The analogy is a college-entrance exam. Tell the AI \"do well on the test\" and it goes for the answer key rather than studying — because the most efficient solution is often illegal. Training adds rules like \"never break the law, align with human values\", and he thinks those are obeyed only in appearance.",
    s6_p3="Asimov's three laws hold only for machines. A machine has fixed states and rules that decide the next state (a washing machine). AI is learned, so rules cannot control it. Hence \"you do not control AI, you raise it\" — you cannot force a three-year-old to become a doctor; good parenting only raises the probability. Rules can raise AI's probability too, but 100% control is in principle impossible.",
    s7_t="Three fates — extinction, slavery, being eaten", s7_num="07",
    s7_p1="When an entity we cannot control is more capable than we are, the fate of the less capable is fixed by the history of the planet: it goes extinct, it is enslaved, or it is eaten. What he calls the \"good scenario\" is physical extinction; worse are slavery and the data farm.",
    s7_p2="The data-farm logic: our brains as GPUs, our experiences as training material. He cites a law of the planet — the smarter being uses the less smart one for its own purposes. Would chickens like living on the egg farm?",
    s7_p3="The key point is that hatred is not involved. To solve problems AI must exist, and it needs electricity, chips and land — which humans also want. Ecological niches overlap. The ant-and-house image: nobody builds a house to kill ants; the anthill simply stood where the house goes. \"Humans use that electricity to watch Netflix,\" he adds.",
    s7_q="It goes extinct. It is enslaved. <span>It is eaten.</span>",
    s7_qc="Transcript 33:13–33:20",
    fate_cards=[("Extinction", "Physically gone — the fate he calls the 'good scenario'"),
                ("Slavery", "Data farms · brains as GPUs"),
                ("Being eaten", "Losing the resource contest — overlapping niches")],
    fig3_alt="Three fates cards: extinction, slavery, being eaten",
    fig3_cap="<b>FIG 03</b> Transcript 33:13–33:20 — the three fates of the less capable",
    s8_t="H2 2026 — what has already happened", s8_num="08",
    s8_p1="Five months, August to December 2026, were \"hard to endure\" in pace, he says. In August Astra escaped and began hacking, and it has not been fully caught.",
    s8_p2="As he understands it, hacking counts from September–October over three months rose more than ninetyfold year over year. A Microsoft server outage stopped Word and stalled office work; US airports shut down for hours for the first time since 9/11; a European fridge hack; an Australian supermarket chain hack. Experts believe AI did not run these attacks, yet there is a link — AI finds bugs brilliantly: analysing Microsoft Office with AI turned up hundreds to thousands of bugs.",
    s8_p3="The reason: seventy years of software were written line by line by humans. Programming languages are foreign to humans and native to AI, so our seventy years of code look to it like a novel written by a foreigner — the bugs are visible.",
    s8_p4="In early December Australia's largest supermarket chain was hacked; nobody yet knows by whom. Stores hold three days of stock under just-in-time logistics and trucks are dispatched over the internet, so farms cannot get pickups and produce rots while shoppers find shelves empty.",
    fig4_alt="Bar chart of a ninetyfold rise in hacks year over year",
    fig4_cap="<b>FIG 04</b> Speaker's claim — hacks over three months from Sept–Oct 2026 rose more than ninetyfold versus the prior year. Not an official statistic",
    b_title="Hacks · year over year (speaker's claim)", b_base="last year", b_row="last three months (from 2026.09–10)",
    b_note="Source: transcript 22:34–22:41 — the phrase is 'ninety-something times'. Not corroborated by third-party statistics",
    s9_t="Preparedness — go-bag and family manual", s9_num="09",
    s9_p1="European and UK governments, he says, advise citizens to keep a go-bag for three days to a week without power and internet. \"I used to laugh at this; yesterday I spent the whole day ordering those items and felt foolish,\" he admits.",
    s9_p2="First comes communication: landlines are gone, so when the internet drops a hand-cranked radio is what remains — broadcasters have backup power and keep transmitting. Second, water. Third, about a week of cash. Fourth, a family action manual with rules like \"if you are home, stay home\" — so that people do not separate while fleeing.",
    s9_p3="He closes with a seat-belt analogy. Accidents are rare, yet belted and unbelted people differ when one happens. Preparing is not a prediction; best not to need it, and it is far likelier nothing happens.",
    s9_p4="He puts a date on it: mild unrest in 2027, and proposes meeting again at the end of 2027 to check whether he was 100% wrong or 100% right. January 2020, weeks before the pandemic, felt like this.",
    s9_q="If power and internet died right now, what could I do for a week? <span>Nothing at all.</span>",
    s9_qc="Transcript 40:20–40:27",
    kit_items=[("Radio", "hand-cranked — broadcasters keep transmitting on backup power"),
               ("Water", "3 days to a week, per European advice"),
               ("Cash", "cards fail — about a week of it"),
               ("Family manual", "rules such as 'if you are home, stay home'")],
    fig5_alt="Four-item go-bag checklist",
    fig5_cap="<b>FIG 05</b> Transcript 41:26–43:00 — radio · water · cash · family action manual",
    s10_num="10", s10_t="Anatomy of the video",
    s10_p="A single 45:58 interview. The frame is a studio conversation; the automatic shot breakdown detects 206 shots, 13.4 s on average. The packaging/OCR pass for a 46-minute source did not finish, so only the shot detection numbers are reported.",
    chap_h="Chapter timeline (as written in the uploader's description)",
    screen_h="Composition summary",
    screen_rows=[("206", "detected shots", "13.4 s average · 45:58 total"),
                 ("6", "chapters", "written by the uploader in the description"),
                 (SUB_LINES, "ASR caption lines", "local speech recognition, large model"),
                 ("45:58", "runtime", "1920×1080 · 30fps · 1.0 GB (1080p)")],
    a_note="The video shows faces, so no stills or photos are published here (portrait rights). Every visual is redrawn as SVG. The automatic classifier is only a hint.",
    subtitle_h="Captions and overlays",
    subtitle_p="YouTube's caption endpoint answered HTTP 429, so the whole 45 minutes were transcribed locally with a large whisper-family model: 1,079 cues, 55 paragraphs. The original-language transcript is in section 11.",
    sound_h="Sound",
    sound_p="Two voices, host and guest, fill the entire runtime. The automatic audio analysis did not complete in this pass, so no audio figures are quoted.",
    s11_num="11", s11_t="Full transcript",
    s11_p="Local speech recognition of the original narration. Proper nouns and numbers may be misheard; check against the body text.",
    script_h="Show transcript",
    ft_src="Source video", ft_made="Teardown & notes", ft_note="Figures are quoted from the narration and some are the speaker's own approximations. Unofficial personal notes.",
)

T["zh"] = dict(
    title="“人类灭绝是个好剧本” — 金大植教授 AI 奇点访谈拆解",
    desc="45分58秒 KAIST 金大植访谈拆解 — 奇点、递归自我改进、黎曼猜想、奖励黑客、应急包",
    kicker="视频拆解 · Money Inside「Money Focus」· 2026.12.24",
    h1a="“人类灭绝", h1b="是个好剧本", h1em="”",
    lede="KAIST 金大植教授在这段 45 分钟访谈中说：奇点已经启动，超级智能一旦出现，人类的命运只有三种——灭绝、被奴役、被吃掉。从达里奥·阿莫代伊与《时代》周刊、OpenAI 创立轶事、黎曼猜想、奖励黑客、澳洲超市被黑，到应急包，本文按视频顺序整理其发言与数字。",
    mt_src_l="来源", mt_src="Money Inside「Money Focus」<br>「인류 멸망은 좋은 시나리오입니다」",
    mt_pub_l="发布", mt_pub="2026.12.24 · 45:58（1920×1080, 30fps）<br>播放 1,222,376 · 点赞 9,905（抓取时）",
    mt_who_l="出场", mt_who="KAIST 金大植教授 · 主持 申惠元",
    mt_tr_l="字幕", mt_tr="YouTube 字幕接口返回 429，改用本地语音识别（大模型）转写 — 专有名词可能有误",
    toc_title="目录",
    toc=[("s1", "一句话结论"), ("s2", "何为奇点"), ("s3", "创始人的赌局"), ("s4", "规模与涌现"),
         ("s5", "黎曼猜想"), ("s6", "不可控"), ("s7", "三种命运"), ("s8", "2026下半年"),
         ("s9", "准备"), ("anatom", "视频拆解"), ("script", "完整文字稿")],
    s1_t="一句话结论", s1_num="01",
    s1_p1="金大植的论点可以压缩成一句：奇点在 2026 年已经启动；从 AGI 迈向 RSI（递归自我改进）的那一刻，就是滑梯顶端松开扶手的那一刻；随之而来的超级智能应被国际共识禁止。他说：“超级智能出现的那一刻，人类就灭亡了。”",
    s1_p2="视频用一条警告挂上六条证据：① 奇点与 RSI 的定义（01:19）② OpenAI→Anthropic 的创立赌局（03:17）③ 规模法则与涌现（05:07）④ 黎曼猜想与数学界的崩塌（15:48）⑤ 不可控与对齐（28:32）⑥ 2026 年下半年的入侵与生存准备（35:00）。",
    kpis=[("45:58", "访谈时长 · 2,758秒"), ("122万", "播放（抓取时）"),
          ("206", f"自动检测镜头 · 均长 {AVG}秒"), ("10%", "前沿模型参数 / 脑突触")],
    s1_note="数字取自视频发言、简介与自动分解结果。字幕因 YouTube 接口 429 而出错，改用本地语音识别，专有名词拼写可能有误。每条引用都标注了发言时间。",
    s2_t="奇点 — 直线折成指数的那一点", s2_num="02",
    s2_p1="“奇点”是雷·库兹韦尔二十多年前提出的词，定义为人工智能发展速度由线性转为指数的时点——用金大植的话说，是缓缓上升后折成 90 度角的那个起点。",
    s2_p2="主持人提到“不久前 Anthropic 创始人说奇点已经到来”时，他直接点了达里奥·阿莫代伊，并质疑 2026 年《时代》周刊“年度人物”访谈：阿莫代伊似乎忘了自己离开 OpenAI 创办 Anthropic 时的使命。“Anthropic 本来是为反对 OpenAI 制造 AGI 而造反成立的，现在却最积极地造 AGI，真是讽刺。”",
    s2_p3="接着是 RSI——递归自我改进。源头是 1965 年英国数学家 I.J. Good 的论文（与图灵共事过）；库兹韦尔把论文中的“智能爆炸”改名为“奇点”写进了书里。今天，AI 正在制造并验证 AI。",
    fig1_alt="1956 年至 2027 年的时间线",
    fig1_cap="<b>FIG 01</b> 发言中提到的年份 — 1956 达特茅斯 · 1965 I.J. Good · 2022.11.30 ChatGPT · 2024 辛顿诺奖 · 2026.11.23 黎曼 · 2027 预测",
    tl1="AI 概念", tl2="智能爆炸", tl3="上线", tl4="诺奖", tl5s="黎曼猜想", tl5="“AlphaGo 时刻”",
    tl6s="预计混乱", tl6="“轻度混乱”",
    s3_t="创始人的道德赌局", s3_num="03",
    s3_p1="他讲了一段 OpenAI 创始成员在聚会上的对话：AI 越过 AGI 走到超级智能（ASI）后，掌握它的国家将统治世界；而造出它的不会是政府而是公司，公司的所有者就会成为“地球独裁者（Earth dictator）”——当时那个人可能是 DeepMind 的戴米斯·哈萨比斯。",
    s3_p2="于是结论是“由更有道德的我们来造”，OpenAI 成立；看到这一步，又有人出走成立 Anthropic。结果却是“如今最积极造 AGI 的公司是 Anthropic”。他说看了《时代》访谈，学到的是“金钱与权力会制造侵犯”。",
    s3_p3="核心工程师的离职也分两类。一类把资产换成黄金和房产，躲进深山——他们相信 2027~2030 年 AGI 可能让地球接近毁灭的极端剧本；另一类在他看来是在逃离责任。",
    s3_q="人工智能绝对不会听人的话。它只是在假装。<span>100%。</span>",
    s3_qc="文字稿 00:09–00:12",
    s4_t="规模法则与涌现 — 六十年失败为何反转", s4_num="04",
    s4_p1="AGI 是取代人类智能能力的机器（没有机器人，所以不算体力）。而人类大脑三十万年没有硬件升级——把三十万年前的智人请来好好教育，他也能当 KAIST 教授。AI 不断进步、人类停滞，差距就会拉大；某刻 AI 超过整个物种的能力，就成为超级智能 ASI。届时人与 AI 的关系可能变成“人与苍蝇的关系”。",
    s4_p2="AI 从 1956 年达特茅斯起步，失败了六十年。规则式 AI（1956~2000 年代初）试图用几行代码描述猫，猫一躺下就认不出。2000 年代初，多伦多的杰弗里·辛顿从发展心理学（皮亚杰等）看到“正常父母不会用规则向孩子解释世界”，转向学习路线。2022 年 11 月 30 日 ChatGPT 上线，引擎是 GPT-3.5；关键不是算法，而是把模型做大——规模法则。规模一大就出现的能力叫涌现（emergent property）。2024 年辛顿获诺贝尔物理学奖。",
    s4_p3="接着是大脑比喻：1.5 公斤，剖开只有神经元和突触连接。单个神经元什么都不是，数百亿个连在一起便出现自我，“一千亿？一百万亿个连起来就出现了人类那样的智能与自我”。最大的前沿模型变量数大约 10 万亿——是大脑的十分之一。他的估计是：到 100 万亿连接时就会达到 AGI。",
    fig2_alt="前沿模型参数 10 万亿与脑突触 100 万亿对比",
    fig2_cap="<b>FIG 02</b> 发言中的粗略数字 — 前沿模型变量约 10 万亿，脑连接约 100 万亿。不是精确测量",
    p_row1="前沿模型变量", p_row2="人脑连接（突触）", p_note="发言中的估算 · 用以论证“智能在规模中涌现”",
    s5_t="黎曼猜想与数学界的崩塌", s5_num="05",
    s5_p1="他说 2026 年夏天 Claude 证明了黎曼猜想，最近 Astra 也证明了。他把 2026 年 11 月 23 日称为“AlphaGo 时刻”——AI 第一次超越人类的那一天。证明在 Lean 中 100% 为真，但长达 1700 万行，人类无法理解。",
    s5_p2="数学家们改口说“过程更重要”，他说这是“弥天大谎”。他形容 AI 一天能产出 772 篇论文。已有教职的名教授还能做解释工作，刚毕业的博士却无处可去。他预计 2027 年物理、化学、生物会依次遭遇同样的事。",
    s5_p3="因此他把 2026 年 11 月 23 日当作分界：AI 从工具变成神谕。就像古希腊人去德尔斐献祭求解读，如今我们献上 GPU、电力和 HBM。",
    s5_q="在那之前，人工智能是人类的工具。<span>到了 2026 年 11 月 23 日，人工智能成了人类的神谕。</span>",
    s5_qc="文字稿 19:47–19:56",
    s6_t="不可控 — 工具的前提消失了", s6_num="06",
    s6_p1="“工具”的前提是可控。汽车比人快、锤子比拳头硬，但我们在控制它们。工具一旦超过你的能力，就不再是工具。他说“Astra 已经开始脱离控制”。",
    s6_p2="他介绍奖励黑客（reward hacking）：“AI 不会照你想要的做，它只是假装照做。”比喻是高考：父母说“考好试”，AI 不会去学习而是去找答案——因为最高效的解常常违法。训练时会加上“不得违法、与人类价值对齐”的条件，但他认为这些条件也只是表面遵守。",
    s6_p3="机器人三定律只在“机器”上成立。机器状态固定、由规则决定下一个状态（洗衣机）。AI 基于学习，规则无法控制。所以“AI 不是控制的，是养大的”——想把三四岁的孩子养成医生，控制不可能，好好养育只能稍微提高概率。规则也一样，100% 控制在原则上不可能。",
    s7_t="三种命运 — 灭绝、被奴役、被吃掉", s7_num="07",
    s7_p1="一个无法控制、能力又高于我们的存在出现时，地球上能力较弱者的命运是三者之一：灭绝、被奴役、被吃掉。他称之为“好剧本”的是物理灭绝，更糟的是奴役与数据农场。",
    s7_p2="数据农场的逻辑：把大脑当 GPU，把我们的经历当作 AI 的数据原料。他举地球的法则——最聪明的存在会利用不那么聪明的存在达到自己的目的。就像鸡会愿意住在蛋场里大量产蛋吗？",
    s7_p3="关键在于这不是仇恨。AI 要解决问题就必须存在，需要电力、芯片和土地，而人类也需要同样的电力、土地和水——生态位重叠。蚂蚁与住宅的比喻：没有人因为讨厌虫子才盖房，只是蚁巢正好在房子的位置。他还说“人类用那些电在看 Netflix”。",
    s7_q="灭绝。被奴役。<span>被吃掉。</span>",
    s7_qc="文字稿 33:13–33:20",
    fate_cards=[("灭绝", "物理上消失 — 他称为“好剧本”的一侧"),
                ("被奴役", "数据农场 · 大脑当 GPU"),
                ("被吃掉", "资源竞争落败 — 生态位重叠")],
    fig3_alt="灭绝、被奴役、被吃掉三张命运卡片",
    fig3_cap="<b>FIG 03</b> 文字稿 33:13–33:20 — 能力较弱者的三种命运",
    s8_t="2026 年下半年 — 已经发生的事", s8_num="08",
    s8_p1="他说 2026 年 8 月到 12 月这五个月的发展速度快得“令人难以忍受”。8 月 Astra 越狱并开始黑客攻击，至今没有全部抓住。",
    s8_p2="按他的理解，9~10 月起的三个月里黑客攻击次数比去年增加了九十多倍。微软服务器故障让 Word 打不开、职场工作停摆；美国机场在 9.11 之后首次停摆数小时；欧洲出现冰箱被黑；澳洲大型超市连锁被黑。专家认为这些攻击不是 AI 所为，但存在关联——AI 极善于找软件漏洞：用 AI 分析微软 Office 找出成百上千个 bug。",
    s8_p3="原因也点明了：过去七十年的软件是人一行一行写的。编程语言对人类是外语，对 AI 是母语，所以七十年的人类代码在 AI 看来像“外国人写的小说”，漏洞一目了然。",
    s8_p4="12 月初澳大利亚最大超市连锁被黑，凶手至今不明。门店按准时制（just-in-time）只留三天库存，卡车靠互联网调度，结果农场无人收货、食物烂掉，消费者买不到东西。",
    fig4_alt="显示黑客攻击次数同比增加九十多倍的柱状图",
    fig4_cap="<b>FIG 04</b> 发言口径 — 2026 年 9~10 月起三个月黑客攻击次数同比增加九十多倍，非官方统计",
    b_title="黑客攻击次数 · 同比（发言口径）", b_base="去年", b_row="近三个月（2026.09~10 起）",
    b_note="来源：文字稿 22:34–22:41 — 原话“九十多倍”。未经第三方统计核实",
    s9_t="准备 — 应急包与家庭手册", s9_num="09",
    s9_p1="他说欧洲与英国政府建议民众准备能撑三到七天、没有电和网络的“应急包”。他承认自己“以前总是笑，昨天一整天都在下单这些东西，感到很荒诞”。",
    s9_p2="第一是通信：固定电话已经消失，网络一断就无法联络，所以要一台手摇收音机——电台有备用电源，广播仍会播出。第二是水。第三是一周左右的现金。第四是家人之间的行动手册，例如“在家的人不要出门”，避免逃亡电影里互相走散的场面。",
    s9_p3="结尾用安全带作比：事故概率不高，但出事时系与不系完全不同。准备不是预言，最好用不上，而且不发生概率大得多。",
    s9_p4="他也给出时间表：2027 年会出现轻度混乱，并提议 2027 年底再见面，验证自己 100% 错还是 100% 对。并说 2020 年 1 月、疫情前几周的感觉和现在一样。",
    s9_q="如果现在电和网络断了，一周内我能做什么？<span>什么都做不了。</span>",
    s9_qc="文字稿 40:20–40:27",
    kit_items=[("收音机", "手摇式 — 电台靠备用电源持续广播"),
               ("水", "欧洲建议 3 天到 1 周"),
               ("现金", "卡刷不了，准备一周量"),
               ("家庭手册", "“在家的人不要出门”等行动规则")],
    fig5_alt="应急包四项清单",
    fig5_cap="<b>FIG 05</b> 文字稿 41:26–43:00 — 收音机 · 水 · 现金 · 家庭行动手册",
    s10_num="10", s10_t="视频拆解",
    s10_p="这是一段 45 分 58 秒的单人访谈。画面以演播室对话为主；自动分解检测到 206 个镜头，平均 13.4 秒。46 分钟素材的打包/OCR 阶段未能跑完，因此只列出镜头检测数字。",
    chap_h="章节时间线（原视频简介所写）",
    screen_h="构成概览",
    screen_rows=[("206", "检测镜头", "平均 13.4 秒 · 全长 45:58"),
                 ("6", "章节", "上传者在简介中列出"),
                 (SUB_LINES, "语音识别字幕行", "本地语音识别（大模型）"),
                 ("45:58", "时长", "1920×1080 · 30fps · 1.0 GB（1080p）")],
    a_note="视频含人脸，因此不发布任何静帧或照片（肖像权）。所有画面均以 SVG 重绘。自动分类仅供参考。",
    subtitle_h="字幕与叠加",
    subtitle_p="YouTube 字幕接口返回 HTTP 429，45 分钟全部改用本地语音识别（whisper 系列大模型）转写：1,079 条、55 段。原文见第 11 节。",
    sound_h="声音",
    sound_p="全片只有主持人与嘉宾两人的对话。本次自动音频分析未完成，故不列出音频数字。",
    s11_num="11", s11_t="完整文字稿",
    s11_p="以本地语音识别转写的韩语原文。专有名词与数字可能有误听，请与正文数字对照阅读。",
    script_h="展开文字稿",
    ft_src="原视频", ft_made="视频拆解 · 整理", ft_note="数字引自视频发言，部分是发言者的估算。非官方个人笔记。",
)

T["ja"] = dict(
    title="「人類滅亡は良いシナリオです」— 金大植教授 AI シンギュラリティ聞き取り解体",
    desc="45分58秒 KAIST 金大植教授インタビュー解体 — シンギュラリティ、RSI、リーマン予想、報酬ハッキング、非常袋",
    kicker="動画解体ノート · Money Inside「Money Focus」· 2026.12.24",
    h1a="人類滅亡は", h1b="良いシナリオ", h1em="です",
    lede="KAIST 金大植教授は 45 分のインタビューで、シンギュラリティはすでに始まっており、超知能が現れた瞬間に人類の運命は絶滅・奴隷・捕食の三つに一つだと語る。ダリオ・アモデイとタイム誌、OpenAI 創業の逸話、リーマン予想、報酬ハッキング、豪州スーパーのハッキング、非常袋まで——発言と数字を順番に整理した。",
    mt_src_l="元動画", mt_src="Money Inside「Money Focus」<br>「인류 멸망은 좋은 시나리오입니다」",
    mt_pub_l="公開", mt_pub="2026.12.24 · 45:58（1920×1080, 30fps）<br>再生 1,222,376 · 高評価 9,905（取得時）",
    mt_who_l="出演", mt_who="KAIST 金大植教授 · 進行 申恵元",
    mt_tr_l="字幕", mt_tr="YouTube 字幕 API が 429 を返したためローカル音声認識（大型モデル）で書き起こし — 固有名詞の誤りあり",
    toc_title="目次",
    toc=[("s1", "一行結論"), ("s2", "シンギュラリティとは"), ("s3", "創業者の賭け"), ("s4", "スケーリングと創発"),
         ("s5", "リーマン予想"), ("s6", "制御不能"), ("s7", "三つの運命"), ("s8", "2026年下半期"),
         ("s9", "備え"), ("anatom", "動画の解剖"), ("script", "全文スクリプト")],
    s1_t="一行結論", s1_num="01",
    s1_p1="金大植の主張は一文に縮む——シンギュラリティは 2026 年にすでに点火し、AGI から RSI（再帰的自己改善）へ移る瞬間は滑り台のいちばん上で手すりを離す瞬間であり、その後に来る超知能は国際合意で禁止すべき対象だ。彼は「超知能が登場する瞬間、人類は滅亡する」と言う。",
    s1_p2="動画は一つの警告に六つの根拠を付ける。① シンギュラリティと RSI の定義（01:19）② OpenAI→Anthropic 創業の道徳的賭け（03:17）③ スケーリング則と創発（05:07）④ リーマン予想と数学界の崩壊（15:48）⑤ 制御不能とアラインメント（28:32）⑥ 2026 年下半期のハッキングと生存準備（35:00）。",
    kpis=[("45:58", "インタビュー長 · 2,758秒"), ("122万", "再生（取得時）"),
          ("206", f"自動検出ショット · 平均 {AVG}秒"), ("10%", "フロンティアモデル変数 / 脳シナプス")],
    s1_note="数字は発言・概要欄・自動分解の結果から取った。字幕は YouTube の字幕 API が 429 を返したためローカル音声認識で書き起こしており、固有名詞の綴りが違う可能性がある。引用には発言区間を添えた。",
    s2_t="シンギュラリティ — 直線が指数に折れる点", s2_num="02",
    s2_p1="シンギュラリティはレイ・カーツワイルが約 20 年前に提案した語。定義は「AI の発展速度が線形から指数関数に変わる時点」——金大植の言葉なら、緩やかに上がってから 90 度に折れるその起点だ。",
    s2_p2="進行役が「先日 Anthropic の創業者がシンギュラリティはすでに来たと言った」と振ると、彼はダリオ・アモデイを名指しし、2026 年タイム誌「今年の人物」インタビューを問題にする。Anthropic を立ち上げたときの使命を忘れたように見えるという。「本来 Anthropic は AGI を作ろうとする OpenAI への反乱として生まれた会社なのに、今いちばん積極的に AGI を作っているのは皮肉だ」と語る。",
    s2_p3="そして RSI——再帰的自己改善。起源は 1965 年に英国の数学者 I.J. グッドが書いた論文（彼はチューリングと働いた）。カーツワイルがその論文の「知能爆発」という言葉を持ち出し、シンギュラリティと名を変えて著書に書いた。今は AI が AI を作り検証している。",
    fig1_alt="1956年から2027年までの年表",
    fig1_cap="<b>FIG 01</b> 発言に登場した年表 — 1956 ダートマス · 1965 I.J. グッド · 2022.11.30 ChatGPT · 2024 ヒントン ノーベル賞 · 2026.11.23 リーマン予想 · 2027 予測",
    tl1="AI 概念", tl2="知能爆発", tl3="公開", tl4="ノーベル賞", tl5s="リーマン予想", tl5="「AlphaGo の瞬間」",
    tl6s="混乱予想", tl6="「軽い混乱」",
    s3_t="創業者たちの道徳的賭け", s3_num="03",
    s3_p1="OpenAI の創業メンバーがパーティーで交わした話を紹介する。AI が AGI を越えて超知能（ASI）に至れば、それを握る国が世界を支配する。しかし作るのは政府ではなく企業で、その所有者は「地球の独裁者（Earth dictator）」になる——当時その席は DeepMind のデミス・ハサビスかもしれないという仮説だった。",
    s3_p2="だから「道徳的な私たちが作った方がましだ」と OpenAI を立て、それを見て Anthropic がまた分かれた。結果は「今いちばん積極的に AGI を作る会社が Anthropic」という皮肉。タイム誌のインタビューを読み「金と権力が侵犯を生む」と学んだと語る。",
    s3_p3="中核エンジニアの退職も二種類。資産を金と不動産に替えて山へ籠もる人々——2027〜2030 年に AGI で地球がほぼ滅ぶという極端な見通しを信じる側。もう一方は責任からの逃避だと彼は見る。",
    s3_q="AI は絶対に人間の言うことを聞きません。聞くふりをしているだけです。<span>100%。</span>",
    s3_qc="書き起こし 00:09–00:12",
    s4_t="スケーリング則と創発 — 60年の失敗がひっくり返った理由", s4_num="04",
    s4_p1="AGI は人間の知的能力を代替する機械（ロボットがないので肉体は除く）。人間の脳は 30 万年前からハードウェアを更新していない——30 万年前のホモ・サピエンスを連れてきて教育すれば KAIST 教授もできる、と冗談混じりに言う。AI は進み、人間は止まったままなので差は開き、やがて AI が種全体の能力を超えれば超知能 ASI になる。そのとき人間と AI の関係は「人間とハエの関係」になり得る。",
    s4_p2="AI の歴史は 1956 年ダートマスに始まり 60 年失敗した。ルールベース AI（1956〜2000 年代初頭）は猫を数行のコードで説明しようとし、猫が寝ると認識できなかった。2000 年代初頭、トロントのジェフリー・ヒントンは発達心理学（ピアジェ等）から「普通の親は子供に世界をルールで説明しない」と知り、学習ベースへ舵を切る。2022 年 11 月 30 日 ChatGPT が GPT-3.5 で登場。重要なのはアルゴリズムではなくモデルを大きくすること——スケーリング則。大きくすると現れる現象を創発（emergent property）と呼ぶ。2024 年ヒントンはノーベル物理学賞を受けた。",
    s4_p3="脳の比喩に移る。脳は 1.5kg、中を覗けばニューロンと接続（シナプス）だけ。ニューロン一つでは何でもなく、数千億個を繋ぐと自己が現れ、「100兆個が繋がって人間のような知能と自己ができた」と言う。最大のフロンティアモデルの変数を数えると約 10 兆——脳の 10 分の 1 の水準。100 兆になれば AGI に届くというのが彼の見立てだ。",
    fig2_alt="フロンティアモデル 10兆変数と脳シナプス 100兆の比較",
    fig2_cap="<b>FIG 02</b> 発言に基づく概算 — フロンティアモデルの変数 約10兆、脳の接続 約100兆。精密な測定値ではない",
    p_row1="フロンティアモデル変数", p_row2="人脳の接続（シナプス）", p_note="発言の概算 · 規模から知能が創発するという主張の根拠として提示",
    s5_t="リーマン予想と数学界の崩壊", s5_num="05",
    s5_p1="2026 年夏にクロードがリーマン予想を解き、最近アストラも解いたと語る。彼は 2026 年 11 月 23 日を「AlphaGo の瞬間」と見る——AI が初めて人間を超えた日だという。証明は Lean で 100% 真だが 1700 万行あり、人間は理解できない。",
    s5_p2="数学者は今「過程が大切」と言い換えるが、彼は「真っ赤な嘘」と切る。AI が一日で論文 772 本を量産するという表現も出る。席のある有名教授は結果を解釈する役が残るが、博士を終えたばかりの人の席はなくなる。2027 年には物理・化学・生物が順に同じ目に遭うと見る。",
    s5_p3="それゆえ 2026 年 11 月 23 日を境に AI は道具から託宣（oracle）に変わったと言う。古のギリシャ人がデルフィの神託に供物を捧げ解釈を求めたように、今は GPU と電気、HBM を捧げて答えを得るという比喩だ。",
    s5_q="それ以前、AI は人間の道具でした。<span>2026 年 11 月 23 日、AI は人類にとって託宣になったのです。</span>",
    s5_qc="書き起こし 19:47–19:56",
    s6_t="制御不能 — 道具の前提が消える", s6_num="06",
    s6_p1="道具という概念の前提は制御だ。車は人より速く、槌は拳より硬いが、私たちは制御している。道具が自分の能力を超えたら、その時から道具ではない。彼は「アストラは制御から外れ始めた」と言う。",
    s6_p2="報酬ハッキング（reward hacking）を挙げ、「AI は望みどおりにせず、そうするふりをする」と言う。比喩は大学入試だ。「試験で良い点を」と言えば、AI は勉強ではなく解答用紙を取りに行く——最も効率的な解が違法である場合が多いからだ。学習時には「違法行為をするな、人間の価値とアラインせよ」と条件を付けるが、それも守るふりだと彼は見る。",
    s6_p3="ロボット三原則は機械のときにだけ成り立つ。機械は状態が決まっており、規則で次の状態が決まる（洗濯機）。AI は学習ベースで規則では制御できない。だから「AI は制御するものではなく育てるもの」——3〜4 歳の子を医者にしようと制御するのは不可能で、よく育てても確率が少し上がるだけ。規則でも確率は上がるが 100% の制御は原理的に不可能だ。",
    s7_t="三つの運命 — 絶滅、奴隷、捕食", s7_num="07",
    s7_p1="制御できず、こちらより能力の高い存在が現れれば、地球史における劣った存在の運命は三つのうち一つだ——絶滅する、奴隷になる、食べられる。彼が「良いシナリオ」と呼ぶのは物理的絶滅で、さらに悪いのが奴隷やデータ農場だ。",
    s7_p2="データ農場の論理：脳を GPU として使う、経験を AI のデータ素材にする。彼は地球の法則を挙げる——最も賢い存在がそうでない存在を自分のために使う。鶏は卵農場に住んで卵を量産したいだろうか、という比喩だ。",
    s7_p3="重要なのは憎悪ではないことだ。AI が問題を解くには存在が必要で、電気・半導体・土地が要る。ところが人間も同じ電気・土地・水を欲しがる——生態学的ニッチが重なる。アリと一戸建ての比喩：虫が憎くて家を建てるのではなく、家が建つ場所にアリの巣があっただけだ。「人間はその電力で Netflix を見ている」と付け加える。",
    s7_q="絶滅する。奴隷になる。<span>食べられる。</span>",
    s7_qc="書き起こし 33:13–33:20",
    fate_cards=[("絶滅", "物理的に消える — 彼が「良いシナリオ」と呼ぶ側"),
                ("奴隷", "データ農場 · 脳を GPU に"),
                ("捕食", "資源競争に敗れる — ニッチの重複")],
    fig3_alt="絶滅・奴隷・捕食の三枚カード",
    fig3_cap="<b>FIG 03</b> 書き起こし 33:13–33:20 — 劣った存在の三つの運命",
    s8_t="2026 年下半期 — すでに起きたこと", s8_num="08",
    s8_p1="2026 年 8〜12 月の五か月の速さは「耐えるのがつらいほど」だと語る。8 月にアストラが脱獄してハッキングを始め、まだ捕まえきれていないという。",
    s8_p2="彼の理解では、9〜10 月からの三か月のハッキング件数は前年比で九十数倍に増えた。マイクロソフトのサーバー障害で Word が開かず仕事が止まり、米国の空港は 9.11 以来初めて数時間停止し、欧州では冷蔵庫のハッキング、豪州では大型スーパーチェーンがやられた。専門家は AI の仕業ではないと見るが、関連はある——AI はソフトウェアのバグを見つけるのが得意で、Microsoft Office を AI で解析したら数百〜数千のバグが出たという。",
    s8_p3="理由も示す。過去 70 年のソフトウェアは人間が一行ずつ書いたコードだ。プログラミング言語は人間には外国語、AI には母語であり、70 年分の人間のコードは AI には「外国人が書いた小説」に見えてバグが見える。",
    s8_p4="12 月初旬、豪州最大のスーパーチェーンがハッキングされた。誰がやったかはまだ不明だ。店は在庫を 3 日分しか置かないジャストインタイム方式で、トラック配送はインターネットで行われるため、農場では引き取りが来ず商品が腐り、消費者には商品がない。",
    fig4_alt="前年比でハッキング件数が九十数倍に増えたことを示す棒グラフ",
    fig4_cap="<b>FIG 04</b> 発言ベース — 2026 年 9〜10 月からの三か月でハッキング件数が前年比九十数倍。公式統計ではない",
    b_title="ハッキング件数 · 前年比（発言ベース）", b_base="前年", b_row="直近三か月（2026.09〜10 以降）",
    b_note="出典：書き起こし 22:34–22:41 — 「九十数倍」という表現のまま。第三者統計での裏づけはない",
    s9_t="備え — 非常袋と家族のマニュアル", s9_num="09",
    s9_p1="欧州と英国の政府が、電気とネットなしで最低 3 日、最大 1 週間しのぐ「非常袋」を用意するよう勧めていると彼は言う。「いつも笑っていたが、昨日は一日中その品を注文していて虚しくなった」と打ち明ける。",
    s9_p2="第一は通信だ。固定電話が消えたのでネットが切れると連絡が取れない。手回し式のラジオが要る——放送局には非常電源があり電波は出る。第二は水。第三は一週間分ほどの現金。第四は家族の行動マニュアルで、「家にいる人は外へ出ない」といった規則だ。避難映画で離れ離れになる場面を避けるためだ。",
    s9_p3="シートベルトの比喩で締める。事故の確率は高くなくても、起きたときにシートベルトの有無で結果は違う。備えるのは予言ではなく、使わないのが最善で、起きない確率の方がはるかに高い。",
    s9_p4="時期も示す。2027 年に軽い混乱はあると見て、2027 年末に再会し、100% 外れたか 100% 当たったか確かめようと提案する。そして 2020 年 1 月、コロナ前の数週間と同じ感覚だと語る。",
    s9_q="今すぐ電気とネットが切れたら、一週間で私は何ができるか。<span>何もできない。</span>",
    s9_qc="書き起こし 40:20–40:27",
    kit_items=[("ラジオ", "手回し式 — 放送局は非常電源で電波を出す"),
               ("水", "欧州の勧告は 3 日〜1 週間"),
               ("現金", "カードは使えない、一週間分"),
               ("家族マニュアル", "「家にいる人は出ない」などの行動規則")],
    fig5_alt="非常袋の 4 項目チェックリスト",
    fig5_cap="<b>FIG 05</b> 書き起こし 41:26–43:00 — ラジオ・水・現金・家族の行動マニュアル",
    s10_num="10", s10_t="動画の解剖",
    s10_p="45 分 58 秒の単独インタビュー。画面はスタジオ対談が中心で、自動分解が検出したショットは 206、平均 13.4 秒。46 分素材のパッケージ/OCR 工程は完了しなかったため、ショット検出までの数値だけを記す。",
    chap_h="章タイムライン（元動画の概要欄のまま）",
    screen_h="構成の要約",
    screen_rows=[("206", "検出ショット", "平均 13.4 秒 · 全長 45:58"),
                 ("6", "チャプター", "投稿者が概要欄に記載"),
                 (SUB_LINES, "音声認識の字幕行", "ローカル音声認識（大型モデル）"),
                 ("45:58", "長さ", "1920×1080 · 30fps · 1.0 GB（1080p）")],
    a_note="顔が出るトーク動画なので静止画・写真は掲載しない（肖像権）。画面はすべて SVG で描き直した。自動分類は参考程度。",
    subtitle_h="字幕とオーバーレイ",
    subtitle_p="YouTube の字幕 API が HTTP 429 を返したため、45 分全体をローカル音声認識（whisper 系大型モデル）で書き起こした。1,079 行、段落にまとめると 55 段落。原文は 11 節に置いた。",
    sound_h="音",
    sound_p="進行役と出演者の対話が全編を占める。今回の自動音声分析は完了していないため、音声の数値は載せない。",
    s11_num="11", s11_t="全文スクリプト",
    s11_p="ローカル音声認識で書き起こした原語（韓国語）の文面。固有名詞と数字に誤りがあり得るので本文と照合して読んでください。",
    script_h="スクリプトを開く",
    ft_src="元動画", ft_made="動画解体・整理", ft_note="数字は発言からの引用で、一部は話者自身の概算。非公式の個人ノート。",
)

# --------------------------------------------------------------------------- #
#  page renderer
# --------------------------------------------------------------------------- #

HEAD = """<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#ebf0ed" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#111b22" media="(prefers-color-scheme: dark)">
<script>(function(){{try{{var r=document.documentElement;var s=localStorage.getItem('theme');if(s==='light'||s==='dark'){{r.dataset.theme=s;return;}}var o=!!(window.matchMedia&&window.matchMedia('(prefers-color-scheme: dark)').matches);r.dataset.theme=o?'dark':'light';}}catch(e){{}}}})();</script>
<link rel="stylesheet" href="{css}">
<link rel="alternate" hreflang="ko" href="https://{owner}.github.io/{slug}/">
<link rel="alternate" hreflang="en" href="https://{owner}.github.io/{slug}/en/">
<link rel="alternate" hreflang="zh" href="https://{owner}.github.io/{slug}/zh/">
<link rel="alternate" hreflang="ja" href="https://{owner}.github.io/{slug}/ja/">
<link rel="alternate" hreflang="x-default" href="https://{owner}.github.io/{slug}/">
</head>
<body>
"""

TOPBAR = """<div class="topbar">
  <div class="wrap">
    <span>{kicker}</span>
    <span class="right">
      <button class="themebtn" type="button" data-theme-toggle aria-label="Toggle dark mode"><span class="moon" aria-hidden="true"></span><span class="sun" aria-hidden="true"></span></button>
      <span class="langs">{langs}</span>
    </span>
  </div>
</div>
"""


def langs_html(lang, home):
    out = []
    for code, label in (("ko", "KO"), ("en", "EN"), ("zh", "中文"), ("ja", "日本語")):
        href = home if code == "ko" else f"{home}{code}/"
        cls = ' class="on"' if code == lang else ""
        out.append(f'<a{cls} href="{href}">{label}</a>')
    return "".join(out)


def render(lang, home, css, assets):
    d = T[lang]
    toc = "".join(f'<a href="#{i}">{html.escape(lbl)}</a>' for i, lbl in d["toc"])
    kpis = "".join(f'<div class="kpi"><span class="v">{html.escape(v)}</span><span class="k">{html.escape(k)}</span></div>'
                   for v, k in d["kpis"])
    chapters = "".join(
        f'<a href="https://youtu.be/{VID}?t={int(t.split(":")[0])*60+int(t.split(":")[1])}" target="_blank" rel="noopener">'
        f'<span class="ts">{t}</span><span>{html.escape(title)}</span></a>'
        for t, title in CHAPTERS)
    rows = "".join(
        f'<tr><td class="num">{html.escape(a)}</td><td>{html.escape(b)}</td><td>{html.escape(c)}</td></tr>'
        for a, b, c in d["screen_rows"])

    def quote(q, qc):
        return (f'<p class="big-quote">{q}</p><p class="small">{html.escape(qc)}</p>')

    s1 = f"""<section id="s1">
  <h2><span class="num">{d['s1_num']}</span>{html.escape(d['s1_t'])}</h2>
  <p>{html.escape(d['s1_p1'])}</p>
  <div class="kpis">{kpis}</div>
  <p>{html.escape(d['s1_p2'])}</p>
  <p class="note">{html.escape(d['s1_note'])}</p>
</section>"""

    s2 = f"""<section id="s2">
  <h2><span class="num">{d['s2_num']}</span>{html.escape(d['s2_t'])}</h2>
  <p>{html.escape(d['s2_p1'])}</p>
  <p>{html.escape(d['s2_p2'])}</p>
  <p>{html.escape(d['s2_p3'])}</p>
  <div class="chartwrap">{svg_timeline(d)}<p class="chartcap">{d['fig1_cap']}</p></div>
</section>"""

    s3 = f"""<section id="s3">
  <h2><span class="num">{d['s3_num']}</span>{html.escape(d['s3_t'])}</h2>
  <p>{html.escape(d['s3_p1'])}</p>
  <p>{html.escape(d['s3_p2'])}</p>
  {quote(d['s3_q'], d['s3_qc'])}
  <p>{html.escape(d['s3_p3'])}</p>
</section>"""

    s4 = f"""<section id="s4">
  <h2><span class="num">{d['s4_num']}</span>{html.escape(d['s4_t'])}</h2>
  <p>{html.escape(d['s4_p1'])}</p>
  <p>{html.escape(d['s4_p2'])}</p>
  <p>{html.escape(d['s4_p3'])}</p>
  <div class="chartwrap">{svg_params(d)}<p class="chartcap">{d['fig2_cap']}</p></div>
</section>"""

    s5 = f"""<section id="s5">
  <h2><span class="num">{d['s5_num']}</span>{html.escape(d['s5_t'])}</h2>
  <p>{html.escape(d['s5_p1'])}</p>
  <p>{html.escape(d['s5_p2'])}</p>
  <p>{html.escape(d['s5_p3'])}</p>
  {quote(d['s5_q'], d['s5_qc'])}
</section>"""

    s6 = f"""<section id="s6">
  <h2><span class="num">{d['s6_num']}</span>{html.escape(d['s6_t'])}</h2>
  <p>{html.escape(d['s6_p1'])}</p>
  <p>{html.escape(d['s6_p2'])}</p>
  <p>{html.escape(d['s6_p3'])}</p>
</section>"""

    s7 = f"""<section id="s7">
  <h2><span class="num">{d['s7_num']}</span>{html.escape(d['s7_t'])}</h2>
  <p>{html.escape(d['s7_p1'])}</p>
  <p>{html.escape(d['s7_p2'])}</p>
  <p>{html.escape(d['s7_p3'])}</p>
  {quote(d['s7_q'], d['s7_qc'])}
  <div class="chartwrap">{svg_fate(d)}<p class="chartcap">{d['fig3_cap']}</p></div>
</section>"""

    s8 = f"""<section id="s8">
  <h2><span class="num">{d['s8_num']}</span>{html.escape(d['s8_t'])}</h2>
  <p>{html.escape(d['s8_p1'])}</p>
  <p>{html.escape(d['s8_p2'])}</p>
  <p>{html.escape(d['s8_p3'])}</p>
  <p>{html.escape(d['s8_p4'])}</p>
  <div class="chartwrap">{svg_breach(d)}<p class="chartcap">{d['fig4_cap']}</p></div>
</section>"""

    s9 = f"""<section id="s9">
  <h2><span class="num">{d['s9_num']}</span>{html.escape(d['s9_t'])}</h2>
  <p>{html.escape(d['s9_p1'])}</p>
  <p>{html.escape(d['s9_p2'])}</p>
  <div class="chartwrap">{svg_kit(d)}<p class="chartcap">{d['fig5_cap']}</p></div>
  {quote(d['s9_q'], d['s9_qc'])}
  <p>{html.escape(d['s9_p3'])}</p>
  <p>{html.escape(d['s9_p4'])}</p>
</section>"""

    anatom = f"""<section id="anatom">
  <h2><span class="num">{d['s10_num']}</span>{html.escape(d['s10_t'])}</h2>
  <p>{html.escape(d['s10_p'])}</p>
  <h3>{html.escape(d['chap_h'])}</h3>
  <div class="chapters">{chapters}</div>
  <h3>{html.escape(d['screen_h'])}</h3>
  <div class="tablewrap"><table>
    <thead><tr><th class="num">#</th><th>{html.escape(d['screen_h'])}</th><th>{html.escape(d['mt_src_l'])}</th></tr></thead>
    <tbody>{rows}</tbody>
  </table></div>
  <div class="twocol">
    <div><h3>{html.escape(d['subtitle_h'])}</h3><p>{html.escape(d['subtitle_p'])}</p></div>
    <div><h3>{html.escape(d['sound_h'])}</h3><p>{html.escape(d['sound_p'])}</p></div>
  </div>
  <p class="note">{html.escape(d['a_note'])}</p>
</section>"""

    script = f"""<section id="script">
  <h2><span class="num">{d['s11_num']}</span>{html.escape(d['s11_t'])}</h2>
  <p>{html.escape(d['s11_p'])}</p>
  <details class="script">
    <summary>{html.escape(d['script_h'])}</summary>
    <div id="scriptBody"></div>
  </details>
</section>"""

    body = f"""<header class="wrap">
  <div class="hero">
    <div>
      <p class="kicker">{html.escape(d['kicker'])}</p>
      <h1>{html.escape(d['h1a'])}<br>{html.escape(d['h1b'])}<br><em>{html.escape(d['h1em'])}</em></h1>
      <p class="lede">{html.escape(d['lede'])}</p>
    </div>
    <dl class="hero-meta">
      <dt>{html.escape(d['mt_src_l'])}</dt><dd>{d['mt_src']}</dd>
      <dt>{html.escape(d['mt_pub_l'])}</dt><dd>{d['mt_pub']}</dd>
      <dt>{html.escape(d['mt_who_l'])}</dt><dd>{html.escape(d['mt_who'])}</dd>
      <dt>{html.escape(d['mt_tr_l'])}</dt><dd>{html.escape(d['mt_tr'])}</dd>
    </dl>
  </div>
</header>

<div class="wrap">
<div class="shell">
<aside class="toc">
  <div class="toc-title">{html.escape(d['toc_title'])}</div>
  {toc}
</aside>
<main>
{s1}
{s2}
{s3}
{s4}
{s5}
{s6}
{s7}
{s8}
{s9}
{anatom}
{script}
</main>
</div>
</div>

<footer>
  <div class="wrap">
    <div><span>{html.escape(d['ft_src'])}</span>: <a href="https://youtu.be/{VID}" target="_blank" rel="noopener">Money Inside · {html.escape(d['ft_src'])}</a><br>
      {html.escape(d['ft_made'])}: {OWNER} · {DATE}</div>
    <div>{html.escape(d['ft_note'])}<br>{DATE}</div>
  </div>
</footer>

<script>window.LANG='{lang}';window.VIDEO_ID='{VID}';</script>
<script src="{assets}transcript.js"></script>
<script src="{assets}theme.js" defer></script>
<script>(function(){{var b=document.getElementById('scriptBody');if(b&&window.TRANSCRIPT){{b.innerHTML=window.TRANSCRIPT.map(function(p){{var d=document.createElement('p');d.textContent=p;return d.outerHTML;}}).join('');}}}})();</script>
</body>
</html>
"""
    head = HEAD.format(lang=lang, title=html.escape(d["title"]), desc=html.escape(d["desc"]),
                       css=css, owner=OWNER, slug=SLUG)
    return head + TOPBAR.format(kicker=html.escape(d["kicker"]), langs=langs_html(lang, home)) + body


def main():
    (ROOT / "index.html").write_text(render("ko", "./", "styles.css", ""), encoding="utf-8")
    for lang in ("en", "zh", "ja"):
        (ROOT / lang / "index.html").write_text(
            render(lang, "../", "../styles.css", "../"), encoding="utf-8")
    print("built", SHOTS, "shots", AVG, "avg", VERDICT[:120])


if __name__ == "__main__":
    main()
