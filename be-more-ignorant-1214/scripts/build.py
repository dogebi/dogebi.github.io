#!/usr/bin/env python3
"""Build the 4-language teardown site for https://youtu.be/RQTlSnYSmKY.
Paper editorial sheet (yt-video-teardown-site v1.5 default)."""
import html
import pathlib
import re

BASE = pathlib.Path(__file__).resolve().parent.parent
DATE = "2026.12.18"
SLUG = "be-more-ignorant-1214"
VIDEO_ID = "RQTlSnYSmKY"
URL = f"https://youtu.be/{VIDEO_ID}"


def esc(s):
    return html.escape(str(s), quote=True)


def page_head(lang, theme_light, theme_dark):
    inline = (
        "(function(){try{var r=document.documentElement;var s=localStorage.getItem('theme');"
        "if(s==='light'||s==='dark'){r.dataset.theme=s;return;}"
        "var o=!!(window.matchMedia&&window.matchMedia('(prefers-color-scheme: dark)').matches);"
        "r.dataset.theme=o?'dark':'light';}catch(e){}})();"
    )
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{TITLE}}</title>
<meta name="description" content="{{DESC}}">
<meta name="theme-color" content="{theme_light}" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="{theme_dark}" media="(prefers-color-scheme: dark)">
<script>{inline}</script>
<link rel="stylesheet" href="__CSS__">
<link rel="alternate" hreflang="ko" href="https://dogebi.github.io/{SLUG}/">
<link rel="alternate" hreflang="en" href="https://dogebi.github.io/{SLUG}/en/">
<link rel="alternate" hreflang="zh" href="https://dogebi.github.io/{SLUG}/zh/">
<link rel="alternate" hreflang="ja" href="https://dogebi.github.io/{SLUG}/ja/">
<link rel="alternate" hreflang="x-default" href="https://dogebi.github.io/{SLUG}/">
</head>
<body>
'''


def pg_svg(d, aria):
    """Paul Graham thought experiment: 100/100 smart+determined, then subtract one axis."""
    W, H = 920, 330
    parts = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}" xmlns="http://www.w3.org/2000/svg">']
    parts.append(f'<text x="10" y="26" font-family="ui-monospace,Consolas,monospace" font-size="12.5" fill="var(--ink-3)">{esc(d["pg_sub"])}</text>')
    rows = [
        ("100", "0", d["pg_r1"], d["pg_o1"], "var(--accent-2)"),
        ("0", "100", d["pg_r2"], d["pg_o2"], "var(--accent)"),
    ]
    for i, (sm, det, label, outcome, color) in enumerate(rows):
        y = 56 + i * 136
        parts.append(f'<rect x="10" y="{y}" width="900" height="116" rx="8" fill="var(--card)" stroke="var(--rule)" stroke-width="1.4"/>')
        parts.append(f'<text x="30" y="{y+30}" font-family="system-ui,Malgun Gothic,sans-serif" font-size="14" font-weight="700" fill="var(--ink)">{esc(label)}</text>')
        # two bars: smart, determination
        for j, (name, val, col) in enumerate([(d["pg_smart"], sm, "var(--ink-3)"), (d["pg_det"], det, "var(--accent)")]):
            by = y + 44 + j * 30
            parts.append(f'<text x="30" y="{by+14}" font-family="ui-monospace,Consolas,monospace" font-size="11.5" fill="var(--ink-3)">{esc(name)}</text>')
            parts.append(f'<rect x="150" y="{by+2}" width="300" height="14" rx="3" fill="var(--track)" opacity="0.5"/>')
            fw = round(300 * int(val) / 100.0, 1)
            if fw > 0:
                parts.append(f'<rect x="150" y="{by+2}" width="{fw}" height="14" rx="3" fill="{col}"/>')
            parts.append(f'<text x="466" y="{by+14}" font-family="ui-monospace,Consolas,monospace" font-size="12" fill="var(--ink)">{val}/100</text>')
        parts.append(f'<text x="556" y="{y+62}" font-family="system-ui,Malgun Gothic,sans-serif" font-size="14.5" font-weight="700" fill="{color}">{esc(outcome)}</text>')
    parts.append('</svg>')
    return ''.join(parts)


def ab_svg(d, aria):
    """A/B tournament over five formats A-E: AB->A, AC->C, CD->C, CE->C."""
    W, H = 920, 300
    parts = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}" xmlns="http://www.w3.org/2000/svg">']
    parts.append(f'<text x="10" y="26" font-family="ui-monospace,Consolas,monospace" font-size="12.5" fill="var(--ink-3)">{esc(d["ab_sub"])}</text>')
    rounds = [("A", "B", "A", "1"), ("A", "C", "C", "2"), ("C", "D", "C", "3"), ("C", "E", "C", "4")]
    x0, y0, dy = 34, 52, 86
    for i, (p1, p2, win, num) in enumerate(rounds):
        x = x0 + i * 222
        y = y0
        parts.append(f'<text x="{x+10}" y="{y+14}" font-family="ui-monospace,Consolas,monospace" font-size="11.5" fill="var(--ink-3)">ROUND {num}</text>')
        # pair box
        parts.append(f'<rect x="{x}" y="{y+26}" width="84" height="52" rx="6" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="1.4"/>')
        parts.append(f'<text x="{x+42}" y="{y+60}" text-anchor="middle" font-family="ui-monospace,Consolas,monospace" font-size="22" font-weight="700" fill="var(--ink)" opacity="{0.45 if p1 != win else 1}">{p1}</text>')
        parts.append(f'<text x="{x+94}" y="{y+60}" text-anchor="middle" font-family="ui-monospace,Consolas,monospace" font-size="14" fill="var(--ink-3)">vs</text>')
        parts.append(f'<rect x="{x+104}" y="{y+26}" width="84" height="52" rx="6" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="1.4"/>')
        parts.append(f'<text x="{x+146}" y="{y+60}" text-anchor="middle" font-family="ui-monospace,Consolas,monospace" font-size="22" font-weight="700" fill="var(--ink)" opacity="{0.45 if p2 != win else 1}">{p2}</text>')
        # winner chip
        wy = y + 128
        parts.append(f'<path d="M{x+94} {y+80} V{wy-10} H{x+128}" fill="none" stroke="var(--accent)" stroke-width="1.6"/>')
        parts.append(f'<path d="M{x+134} {wy-10} l-7 -4 v8 z" fill="var(--accent)"/>')
        parts.append(f'<rect x="{x+142}" y="{wy-32}" width="66" height="44" rx="6" fill="var(--accent)" opacity="0.16"/>')
        parts.append(f'<rect x="{x+142}" y="{wy-32}" width="66" height="44" rx="6" fill="none" stroke="var(--accent)" stroke-width="2"/>')
        parts.append(f'<text x="{x+175}" y="{wy-1}" text-anchor="middle" font-family="ui-monospace,Consolas,monospace" font-size="20" font-weight="700" fill="var(--accent)">{win}</text>')
        if i < 3:
            parts.append(f'<path d="M{x+208} {y+40} h8" stroke="var(--rule)" stroke-width="1.4"/>')
    parts.append(f'<text x="{W/2}" y="270" text-anchor="middle" font-family="system-ui,Malgun Gothic,sans-serif" font-size="13" fill="var(--ink-2)">{esc(d["ab_note"])}</text>')
    parts.append('</svg>')
    return ''.join(parts)


def table(headers, rows):
    h = ''.join(f'<th scope="col">{x}</th>' for x in headers)
    body = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div class="tablewrap"><table><thead><tr>{h}</tr></thead><tbody>{body}</tbody></table></div>'



from redraw import scene

RESUF = {
    "ko": "— 사진 없이 SVG로 다시 그린 도면",
    "en": "— redrawn as SVG, no photo",
    "zh": "——无照片，改以 SVG 重绘",
    "ja": "— 写真なしの SVG 再描写",
}

SPECS = {
    "thesis": lambda code: {"items": [
        {"k": "label", "t": "OVERLAY · 0:16"},
        {"k": "h", "lines": ["사업 ="], "size": 46},
        {"k": "h", "lines": ["나를 알려야 된다", "나를 팔아야 된다"], "size": 54, "color": "var(--accent)"},
    ]},
    "pg-intro": lambda code: {"items": [
        {"k": "label", "t": "Y Combinator — A Conversation with Paul Graham (2018)"},
        {"k": "quote", "size": 30, "lines": [
            "“It turns out it's not that important to be smart.",
            "It's much more important to be determined.”"]},
    ]},
    "pg-brilliant": lambda code: {"items": [
        {"k": "label", "t": "PAUL GRAHAM · 0:52"},
        {"k": "quote", "size": 30, "lines": [
            "“It doesn't take very long before you have",
            "this sort of ineffectual but",
            "brilliant person.”"]},
    ]},
    "pg-rich": lambda code: {"items": [
        {"k": "label", "t": "PAUL GRAHAM · 1:00"},
        {"k": "quote", "size": 30, "lines": [
            "“You get to some guy who owns a lot of",
            "taxi medallions, but he's still rich.”"]},
    ]},
    "instagram": lambda code: {"items": [
        {"k": "label", "t": "BURBN · LOCATION CHECK-IN APP"},
        {"k": "panel", "head": "Burbn", "lines": [
            "Check in to a place  •  Coffee shop  •  Restaurant",
            "Photos  •  Comments  •  Friends nearby"]},
        {"k": "chips", "items": ["위치체크인 앱", "people used only the photo tab"]},
    ]},
    "youtube": lambda code: {"items": [
        {"k": "two",
         "l": {"head": "2005 · YouTube", "sub": "dating site", "lines": ["“Post a video about yourself”", "nobody uploaded any videos", "→ pivot"]},
         "r": {"head": "any video", "sub": "“Broadcast Yourself”", "lines": ["whatever you want goes up", "→ what YouTube became", "video sharing site"]}},
        {"k": "chips", "items": ["데이팅 사이트", "아무 영상"]},
    ]},
    "prehistoric": lambda code: {"items": [
        {"k": "label", "t": "PREHISTORIC FOREST"},
        {"k": "sketch", "kind": "forest", "h": 250},
    ]},
    "prehistoric2": lambda code: {"items": [
        {"k": "label", "t": "PREHISTORIC VILLAGE"},
        {"k": "sketch", "kind": "village", "h": 250},
    ]},
}


def redrawn(name, cap, code):
    return (f'<div class="chartwrap">{scene(SPECS[name](code), name)}'
            f'<p class="chartcap">{cap} {RESUF[code]}</p></div>')

# =============================== CONTENT ====================================
CONFIG = {
    "ko": {
        "lang": "ko", "name": "한국어", "home": "../", "prefix": "../",
        "title": "애드(ED) 「더 무식해 지세요」 — 3분 52초 해부",
        "desc": "애드(ED)의 3분 52초 영상을 장면별로 해부: 나를 알려야·팔아야 한다 = 사업, 폴 그레이엄의 ‘결정력’, 인스타그램·유튜브 피벗, A–E A/B 테스트, 선사시대 DNA와 불확실성.",
        "topbar": "영상 해부 노트 / 2026.12.18",
        "kicker": "영상 해부 · 실행력 · 불확실성",
        "h1": "똑똑해지지 말고,<br><em>더 무식하게</em><br>실행하라",
        "lede": "애드(ED)가 2026년 12월 14일 올린 3분 52초 영상입니다. “나를 알려야 된다, 나를 팔아야 된다”는 말이 곧 사업과 같다고 말하고, 사업에서 가장 중요한 건 <b>무식한 실행력</b>이라고 주장합니다. 폴 그레이엄의 인터뷰 클립, 인스타그램과 유튜브의 피벗 사례, A–E 포맷 A/B 테스트 그림, 선사시대 ‘호랑이’ 비유를 차례로 보여 줍니다.",
        "meta": [
            ("원본", "애드(ED)<br>「더 무식해 지세요」"),
            ("공개", "2026.12.14 · 조회 38,439 (캡처 시점)"),
            ("영상", "3:52 (232.2초) · 1920×1080 30fps · 가로 16:9"),
            ("인용 클립", "Y Combinator — A Conversation with Paul Graham (2018)"),
        ],
        "toc": ["한눈에", "폴 그레이엄: 결정력이 더 중요하다", "피벗 사례: 인스타그램과 유튜브", "정답은 올려 보기 전엔 모른다", "무식한 A/B 테스트", "AI 시대의 리스크", "선사시대 DNA", "큰 돈의 대가, 그리고 실행", "제작 방식·출처·원문 자막"],
        "kpis": [("3:52", "영상 길이 (232.2초)"), ("100/100", "폴 그레이엄 사고실험 — 스마트함과 결정력"), ("4라운드", "A–E 포맷 A/B 테스트"), ("3건", "피벗·불확실성 사례 (인스타·유튜브·선사시대)")],
        "s1_title": "한눈에",
        "s1_p": [
            "영상의 출발점은 요즘 자주 듣는 두 문장입니다. “이제는 진짜 <b>나를 알려야 된다. 나를 팔아야 된다.</b>” 그리고 “저는 이 두 문장을 보니까 이게 <b>사업이랑 완전히 똑같은 거예요</b>. 왜냐면 사업이라는 것도 결국엔 알리고 팔아야 되거든요.”",
            "이어서 “사업에서 가장 중요한 건 그냥 <b>무식한 실행력</b>”이라고 말합니다. “참고로 이건 제가 지어낸 말이 아니에요. YC의 창업자인 <b>폴 그레이엄</b>이 한 말이죠.” 영상은 폴 그레이엄 인터뷰 클립(2018)으로 그 말의 맥락을 보여 주고, 인스타그램·유튜브의 피벗, A–E 포맷 A/B 테스트, 선사시대 불확실성 비유로 이어집니다.",
        ],
        "s1_claims_title": "영상이 주장하는 것 · 확인 방법",
        "s1_claims": table(
            ["주장", "영상에서 확인되는 근거", "이 페이지의 태도"],
            [["‘나를 알려야·팔아야 한다’ = 사업", "0:07–0:20 화면 오버레이 “사업 = 나를 알려야 된다 / 나를 팔아야 된다”", "화면 인용"],
             ["사업의 핵심은 무식한 실행력", "0:22–0:26 “폴 그레이엄이 한 말” 예고", "나레이션 인용"],
             ["스마트함보다 결정력이 중요", "0:27–1:05 YC 인터뷰 클립 (2018) + 한국어 자막", "클립 인용 (원문 병기)"],
             ["인스타그램은 위치 기반 앱이었다", "1:16–1:21 Burbn 스크린샷 + “위치체크인 앱”", "화면·나레이션 인용"],
             ["유튜브는 데이팅 사이트로 시작했다", "1:22–1:28 “데이팅 사이트 → 아무 영상” 카드", "화면 인용"],
             ["정답은 시장에 던지기 전엔 모른다", "1:29–1:42 나레이션 (확률은 높일 수 있지만 100%는 없음)", "나레이션 인용"],
             ["A–E 전부 시장에 던져 A/B 테스트", "2:00–2:24 A·B·C·D·E 카드와 브래킷 다이어그램", "화면 인용 · SVG로 재작성"],
             ["AI 시대는 역사상 시도 리스크가 가장 작다", "2:26–2:42 나레이션", "나레이션 인용"],
             ["불확실성을 무서워하는 건 선사시대 DNA", "2:51–3:09 선사시대 애니메이션 장면", "화면·나레이션 인용"],
             ["사업 성공자는 불확실성을 견딘 대가로 큰 돈을 받는다", "3:15–3:26 나레이션", "주장으로 표시"]]
        ),
        "s2_title": "폴 그레이엄: 똑똑함보다 ‘결정력’",
        "s2_p": [
            "화면에는 <b>“Y Combinator — A Conversation with Paul Graham (2018)”</b>이라는 라벨이 붙은 인터뷰 클립이 나옵니다(0:27–1:05). 폴 그레이엄은 “사실 알고 보면 똑똑한 것은 별로 중요하지 않다. <b>결정력(determined)</b>이 훨씬 더 중요하다”고 말하며 사고실험을 합니다.",
            "“스마트함 100점, 결정력 100점인 사람을 상상해 보라. 여기서 결정력을 조금씩 빼 가면 금방 <b>똑똑하기만 하고 아무것도 못 해내는 사람(ineffectual but brilliant person)</b>이 된다. 반대로 <b>결정력이 엄청난 사람</b>에게서 스마트함을 조금씩 빼 가면, 결국 <b>택시 면허(medallion)를 잔뜩 가진 사람</b>이 되지만 <b>여전히 부자</b>다.”",
            "영상은 이 말을 “무식한 실행력”의 근거로 씁니다. 똑똑함만으로는 실행이 되지 않는다는 주장입니다.",
        ],
        "s2_diag_cap": "폴 그레이엄의 사고실험을 두 카드로 정리 — 스마트 100/결정력 100에서 결정력을 빼면 ‘똑똑하지만 무능한 사람’, 스마트함을 빼면 ‘택시 면허가 많은 부자’.",
        "s2_diag_aria": "사고실험 도식: 스마트 100, 결정력 100에서 결정력을 빼면 아무것도 못 하는 똑똑한 사람, 스마트함을 빼면 택시 면허를 많이 가진 부자",
        "pg_sub": "Paul Graham · 100/100 smart + 100/100 determined · subtract one axis",
        "pg_smart": "smart", "pg_det": "determined",
        "pg_r1": "결정력을 빼면…", "pg_o1": "똑똑하지만 아무것도 못 하는 사람",
        "pg_r2": "스마트함을 빼면…", "pg_o2": "택시 면허 많은 사람 — 여전히 부자",
        "s2_fig1_cap": "<b>0:30</b> 클립 첫 자막 — “사실 알고 보면, 똑똑한 것은 별로 중요하지 않아요.” 좌상단 원본 라벨: Y Combinator — A Conversation with Paul Graham (2018).",
        "s2_fig2_cap": "<b>0:52</b> “금방 똑똑하기만 하고 아무것도 못 해내는 사람이 됩니다” — ineffectual but brilliant person.",
        "s2_fig3_cap": "<b>1:00</b> “결국 택시 면허를 잔뜩 가진 사람이 되겠지만” — 자막 흐름상 “여전히 부자”로 이어집니다.",
        "s3_title": "피벗 사례: 인스타그램과 유튜브",
        "s3_p": [
            "“유튜브를 하든 결국 정확한 답을 아는 건 불가능합니다. 무식하게 실행을 하면서 시장의 반응을 보고 내 서비스나 영상을 개선하는 거 말고는 없죠.” 근거로 두 가지를 듭니다.",
            "인스타그램은 원래 <b>위치 기반 체크인 앱(Burbn)</b>이었는데 사람들이 <b>사진 기능만</b> 쓰니까 사진을 남긴 것입니다. 유튜브는 원래 <b>데이팅 사이트</b>로 시작했다가 사람들이 영상을 아무도 안 올리니까 <b>아무 영상이나 올리는 곳</b>으로 피벗했습니다.",
        ],
        "s3_fig1_cap": "<b>1:17</b> Burbn 체크인 화면 — “위치체크인 앱” 캡션. 당시 Burbn 앱 화면을 사진 없이 도식으로 재현했습니다.",
        "s3_fig2_cap": "<b>1:26</b> 데이팅 사이트 → 아무 영상 — 로그인 화면과 2005년 유튜브 홈 화면을 나란히 비교.",
        "s4_title": "정답은 올려 보기 전엔 모른다",
        "s4_p": [
            "“유튜브를 하고 SNS를 하는 거랑 똑같다는 거죠. 그러니까 어떤 영상이 터질지, 어떤 포맷이 터질지는 <b>내가 올려 보기 전까지는 아무도 모릅니다</b>. 물론 확률을 높이는 방법은 있지만 그게 100%는 절대 아닌 거죠. 일단 시장에 던져 봐야 돼요.”",
            "이어서 유튜브 챌린지 참가자들의 질문(“어떤 포맷으로 영상을 만들어야 할지 모르겠다”)에 대한 답을 소개합니다. “그냥 내가 생각하고 있는 <b>모든 포맷을 다 시장에 던져 봐라</b>.”",
        ],
        "s5_title": "무식한 A/B 테스트: A·B·C·D·E",
        "s5_p": [
            "포맷이 다섯 개(A, B, C, D, E)라고 해 봅시다. ① <b>A와 B</b>를 테스트해 반응을 봅니다. A가 더 잘 나왔다면 ② <b>A와 C</b>를 해 봅니다. C가 이겼다면 ③ <b>C와 D</b>를 해 봅니다. 여기서도 C가 이기면 ④ <b>C와 E</b>를 해 봅니다. “이런 식으로 시장에서 반응이 잘 나오는 걸 찾을 때까지 A/B 테스트를 계속하는 거예요. 그러니까 이게 <b>정석이고 이게 가장 빠른 방법</b>이에요, 정답을 찾는.”",
            "화면의 다이어그램도 같은 순서입니다: A/B 브래킷 → 승자 A, A/C → 승자 C, C/D → 승자 C, C/E → 승자 C. 다섯 개를 한꺼번에 다섯 번 비교하는 게 아니라 <b>현재 챔피언에게 도전자를 하나씩 붙이는</b> 방식입니다.",
        ],
        "s5_diag_cap": "영상의 A/B 테스트 다이어그램을 4라운드로 정리 — A vs B → A, A vs C → C, C vs D → C, C vs E → C. 최종 챔피언 C, 비교는 총 4회.",
        "s5_diag_aria": "A/B 테스트 4라운드 도식: A 대 B 승자 A, A 대 C 승자 C, C 대 D 승자 C, C 대 E 승자 C",
        "ab_sub": "A/B tournament over five formats (A–E)",
        "ab_note": "영상 다이어그램(2:00–2:24) 기준 · 5개 포맷을 찾는 데 비교 4회",
        "s5_fig_cap": "<b>2:16</b> 영상 속 다이어그램 — A·B·C·D·E 카드와 브래킷, 남은 승자(A, C)와 최종 C. 옅은 카드는 탈락한 후보입니다.",
        "s6_title": "AI 시대 = 역사상 시도 리스크가 가장 작은 시대",
        "s6_p": [
            "“그리고 저는 이게 AI 시대에 특히 더 좋은 방법이라고 생각을 해요. 왜냐하면 <b>AI 덕분에 영상이나 서비스를 만드는 그 시간은 완전 압축이 됐거든요</b>. 그래서 솔직히 저는 지금이 우리가 살아온 역사상 <b>가장 시도의 리스크가 작지만 리턴은 큰 시대</b>라고 생각을 해요.”",
        ],
        "s7_title": "선사시대 DNA: 불확실성이 무서운 이유",
        "s7_p": [
            "그런데도 많은 사람이 새로운 시도를 못 합니다. 유튜브나 사업에 따르는 불확실성이 무섭기 때문입니다. “근데 사실 그 불확실성이 무서운 게 당연하긴 합니다. 왜냐하면 <b>선사 시대</b>를 가보면 우리가 괜히 막 불확실한 숲을 들어갔다가 <b>호랑이</b>를 만나면 바로 죽는 거였단 말이에요.”",
            "그래서 생존한 대부분의 선조는 불확실성을 싫어하고 무서워하는 DNA를 각인했고, 우리가 그걸 그대로 이어받았습니다. “그래서 우리가 현대 사회에서 뭐 <b>실패해도 아무 일도 안 일어나는데</b> 이 불확실성에 막 겁을 벌벌 떠는 거죠.”",
        ],
        "s7_fig1_cap": "<b>2:54</b> 선사시대 장면 — 불확실한 숲(스캔라인 흑백 화풍)을 인물 없이 도식으로 재현.",
        "s7_fig2_cap": "<b>3:10</b> 마을 장면 — “실패해도 아무 일도 안 일어나는데” — 실패의 대가가 없다는 현대 사회와의 대비(인물 없이 도식으로 재현).",
        "s7_note": "선사시대 장면은 원본에서 애니메이션 스타일의 삽입 영상입니다. rea-video 자동 분류는 이 구간을 CG/3D로 읽었고(신뢰도 0.496), 실제 제작 도구는 영상에 표기되지 않습니다. 이 페이지의 도판은 프레임 대신 사진·인물 없는 SVG로 다시 그렸습니다.",
        "s8_title": "큰 돈의 대가, 그리고 실행",
        "s8_p": [
            "“그래서 저는 개인적으로 사업에서 성공하신 분들이 어마어마한 금액을 버는 이유가 이런 <b>불확실성을 견뎌낸 대가</b>라고 생각을 해요. 왜냐하면 대부분의 사람들은 이런 불확실성을 못 견뎌내니까.”",
            "“근데 아이러니하게도 지금 시대에는 그 어느 때보다 리스크는 적고 리턴이 높은 시대가 돼 버린 거예요. 그래서 그냥 <b>무식하게 바보처럼 실행</b>을 해야 돼요. 내가 상상하고 있는 것들을 다 시장에 던져 보고 테스트하고, 그걸 기반으로 개선하고 피벗하고, 이거를 계속 반복하는 거죠. 무식하게 말이죠. 물론 약간의 전략은 필요하겠지만 우리가 너무 불확실성을 겁낼 필요가 없다는 거예요. 무식하게 도전을 해 보셨으면 좋겠습니다.”",
        ],
        "s8_tbl": table(["단계", "영상의 표현"],
            [["던진다", "“내가 상상하고 있는 것들을 다 시장에 던져 보고”"],
             ["테스트한다", "A vs B → 챔피언 vs 다음 후보 (A/B 테스트 4라운드)"],
             ["개선·피벗", "“그걸 기반으로 개선하고 피벗하고” — 인스타그램·유튜브 사례"],
             ["반복", "“이거를 계속 반복하는 거죠, 무식하게”"]]),
        "s9_title": "제작 방식·출처·원문 자막",
        "s9_p": [
            "1920×1080 가로 토킹헤드입니다. 회색 배경에 마이크 앞 화자(짙은 청록 티셔츠, 안경)가 앉고, 화면 왼쪽에 텍스트 오버레이(노란 강조)나 삽입 자료가 붙습니다. 삽입 자료는 ① 폴 그레이엄 YC 인터뷰 클립(0:27–1:05, 영문 자막+한국어 자막), ② Burbn·유튜브 스크린샷 카드(1:16–1:30), ③ A/B 테스트 브래킷 다이어그램(2:00–2:24), ④ 선사시대 애니메이션(2:51–3:14)입니다.",
            "영상 설명란·태그·공개 챕터는 비어 있습니다. 하단에는 검은 자막 바가 고정됩니다.",
        ],
        "s9_metrics_title": "rea-video 자동 분해 결과",
        "s9_metrics": table(["항목", "값"],
            [["길이 · 해상도 · fps", "232.2초 · 1920×1080 · 30fps (16:9)"],
             ["샷 수", "16개"],
             ["자동 추정 제작 방식", "CG/3D 72% · 코드/템플릿 15% · 실사 12% — 신뢰도 0.496 (픽셀 통계만 사용, VLM 미사용)"],
             ["실제 소재", "실사 영상 22.4초 · 실사(자체 촬영 또는 영화/드라마 클립 추정) 6.2초 — 자동 추정"],
             ["오버레이 검출", "자막 · 타이틀 · 텍스트 라벨 · 정적 그래픽"],
             ["오디오", "라우드니스 -18.1 dBFS · 피크 -0.2 dBFS · 음성 53% 구간(피치 약 144.6Hz, 남성 쪽) · 지속 음악 없음 · SFX 후보 87개(모두 미확정 신호 후보)"]]),
        "s9_note": "<b>자동 분류는 참고용입니다.</b> 실제 영상은 실사 토킹헤드 + 인터뷰 클립 + 도식/스크린샷 + 애니메이션 삽입인데, 픽셀 통계 기반 분류기가 토킹헤드 대부분을 CG/3D로 읽었습니다(신뢰도 0.496). 폴 그레이엄 클립도 ‘실사 12%’로 잡혔습니다.",
        "s9_sources": [
            "원본 영상: <a href='https://youtu.be/RQTlSnYSmKY' target='_blank' rel='noopener'>https://youtu.be/RQTlSnYSmKY</a> — 애드(ED) 「더 무식해 지세요」, 2026.12.14 공개, 3:52.",
            "인용 클립: 화면 라벨 “Y Combinator — A Conversation with Paul Graham (2018)”. 인용문은 영상 클립의 영어 발화와 화면 한국어 자막을 옮긴 것입니다.",
            "이 페이지는 공부 목적의 비공식 해부이며 애드(ED)·Y Combinator·폴 그레이엄과 무관합니다. 수치·인용은 영상 발화와 화면에서 옮겼고 독립 검증하지 않았습니다.",
            "화면은 원본 영상의 슬라이드·자막·도식을 사진이나 인물 없이 SVG로 다시 그린 것입니다(초상권). 원본 mp4는 이 사이트에 호스팅하지 않으며, 권리자의 요청이 있으면 게시를 중단하겠습니다.",
        ],
        "transcript_title": "원문 자막 (한국어)",
        "transcript_note": "영상의 한국어 자동 자막을 문단 단위로 정리한 원문입니다. 폴 그레이엄 클립의 영어 구간은 자동 자막이 영어로 받아쓴 부분이 섞여 있을 수 있습니다.",
        "footer_left": "원본 영상: <a href='https://youtu.be/RQTlSnYSmKY' target='_blank' rel='noopener'>애드(ED)</a><br>영상 해부: rea-video · 정리: dogebi",
        "footer_right": "수치는 영상 화면 표시 인용이며 독립 검증하지 않았습니다.<br>2026.12.18 · 스냅샷",
    },
    "en": {
        "lang": "en", "name": "English", "home": "../", "prefix": "../",
        "title": "ED's “Be More Ignorant” — a 3:52 video torn down",
        "desc": "Teardown of ED's 3:52 Korean talking-head video: promoting and selling yourself is business, Paul Graham on determination over smarts, the Instagram and YouTube pivots, A–E A/B testing, and prehistoric fear of uncertainty.",
        "topbar": "Video teardown note / 2026.12.18",
        "kicker": "Video teardown · Execution · Uncertainty",
        "h1": "Don't get smarter.<br><em>Execute more</em><br>ignorantly.",
        "lede": "A 3:52 video published by ED (애드) on 14 December 2026. It argues that “you have to promote yourself, you have to sell yourself” is exactly what business is, and that the most important thing in business is <b>ignorant execution</b>. It backs this with a Paul Graham interview clip, the pivots of Instagram and YouTube, an A–E format A/B-test diagram, and a prehistoric ‘tiger’ analogy.",
        "meta": [
            ("Source", "애드(ED)<br>“더 무식해 지세요” (Be more ignorant)"),
            ("Published", "2026.12.14 · 38,439 views (at capture)"),
            ("Video", "3:52 (232.2 s) · 1920×1080 30 fps · 16:9"),
            ("Quoted clip", "Y Combinator — A Conversation with Paul Graham (2018)"),
        ],
        "toc": ["At a glance", "Paul Graham: determination beats smarts", "Pivot cases: Instagram and YouTube", "Nobody knows until you post it", "Ignorant A/B testing", "Risk in the AI era", "Prehistoric DNA", "The price of big money, and execution", "Production, sources, transcript"],
        "kpis": [("3:52", "Runtime (232.2 s)"), ("100/100", "Paul Graham thought experiment — smart and determined"), ("4 rounds", "A–E format A/B test"), ("3 cases", "Pivots & uncertainty (Instagram, YouTube, prehistory)")],
        "s1_title": "At a glance",
        "s1_p": [
            "The video starts from two lines you hear a lot lately: “Now you really have to <b>promote yourself, sell yourself</b>.” And: “when I look at those two sentences, they are <b>exactly like business</b> — because business is ultimately about promoting and selling.”",
            "Then: “the most important thing in business is just <b>ignorant execution</b>. By the way, I didn't make that up — <b>Paul Graham</b>, the founder of YC, said it.” The video uses a 2018 Paul Graham interview clip to give the quote its context, then moves through the Instagram and YouTube pivots, an A–E format A/B test, and a prehistoric uncertainty analogy.",
        ],
        "s1_claims_title": "What the video claims · how this page treats it",
        "s1_claims": table(
            ["Claim", "Evidence in the video", "How this page treats it"],
            [["“promote and sell yourself” = business", "0:07–0:20 on-screen overlay “사업 = 나를 알려야 된다 / 나를 팔아야 된다”", "Quoted from screen"],
             ["The core of business is ignorant execution", "0:22–0:26 “a line from Paul Graham”", "Narration quote"],
             ["Determination matters more than smarts", "0:27–1:05 YC interview clip (2018) + Korean subtitles", "Clip quote (English original given)"],
             ["Instagram started as a location app", "1:16–1:21 Burbn screenshot + “location check-in app”", "Narration + screen quote"],
             ["YouTube started as a dating site", "1:22–1:28 “dating site → any video” card", "Quoted from screen"],
             ["You can't know until you throw it at the market", "1:29–1:42 nobody knows which video or format pops; you can raise odds, never to 100%", "Narration quote"],
             ["Throw all formats A–E at the market and A/B test", "2:00–2:24 A·B·C·D·E cards and bracket diagram", "Quoted; redrawn as SVG"],
             ["The AI era has the lowest cost of trying in history", "2:26–2:42 narration", "Narration quote"],
             ["Fear of uncertainty is prehistoric DNA", "2:51–3:09 prehistoric animation", "Narration + screen quote"],
             ["Entrepreneurs earn big money as the price of bearing uncertainty", "3:15–3:26 narration", "Marked as a claim"]]
        ),
        "s2_title": "Paul Graham: determination over smarts",
        "s2_p": [
            "The clip is labelled <b>“Y Combinator — A Conversation with Paul Graham (2018)”</b> (0:27–1:05). Paul Graham says it turns out it is not that important to be smart — being <b>determined</b> matters much more — and runs a thought experiment.",
            "“Imagine a hypothetical person who's a hundred out of a hundred for smart and a hundred out of a hundred for determination. Start taking away determination and it doesn't take very long before you have this <b>ineffectual but brilliant person</b>. Whereas take someone who's super determined and start taking away smartness bit by bit: eventually you get some guy who owns a lot of <b>taxi medallions</b>, but <b>he's still rich</b>.”",
            "The video uses this as the basis for ‘ignorant execution’: smarts alone don't produce action.",
        ],
        "s2_diag_cap": "Paul Graham's thought experiment in two cards — smart 100 / determined 100, subtract determination → ‘ineffectual but brilliant’; subtract smartness → ‘rich guy with taxi medallions’.",
        "s2_diag_aria": "Thought-experiment diagram: from smart 100 and determined 100, subtracting determination leaves an ineffectual brilliant person; subtracting smartness leaves a rich owner of taxi medallions",
        "pg_sub": "Paul Graham · 100/100 smart + 100/100 determined · subtract one axis",
        "pg_smart": "smart", "pg_det": "determined",
        "pg_r1": "subtract determination…", "pg_o1": "ineffectual but brilliant",
        "pg_r2": "subtract smartness…", "pg_o2": "taxi medallions — still rich",
        "s2_fig1_cap": "<b>0:30</b> First caption of the clip — “it turns out it's not that important to be smart.” Source label top-left: Y Combinator — A Conversation with Paul Graham (2018).",
        "s2_fig2_cap": "<b>0:52</b> The Korean subtitle reads “you soon become someone smart who can't get anything done” — the ineffectual but brilliant person.",
        "s2_fig3_cap": "<b>1:00</b> “eventually some guy who owns a lot of taxi medallions” — the next subtitle line is “but he's still rich.”",
        "s3_title": "Pivot cases: Instagram and YouTube",
        "s3_p": [
            "“Whether it's YouTube or anything, knowing the right answer is impossible. There's no way other than executing ignorantly, watching the market's response and improving your service or videos.” Two examples:",
            "Instagram started as a <b>location-based check-in app (Burbn)</b>; when people only used the <b>photo</b> feature, it kept photos. YouTube started as a <b>dating site</b>; when nobody uploaded videos, it pivoted to <b>a place to upload any video</b>.",
        ],
        "s3_fig1_cap": "<b>1:17</b> The Burbn check-in screen — caption reads “location check-in app”. The early-2010s Burbn app is redrawn schematically; no screenshot.",
        "s3_fig2_cap": "<b>1:26</b> Dating site → any video — a login screen next to the 2005 YouTube home page.",
        "s4_title": "Nobody knows until you post it",
        "s4_p": [
            "“It's the same as doing YouTube or SNS. Which video will pop, which format will pop — <b>nobody knows until you post it</b>. Sure, there are ways to raise the odds, but it's never 100%. You have to throw it at the market first.”",
            "Then comes his stock answer to YouTube-challenge questions like “I want to start but don't know what format to make”: “<b>Throw every format you're thinking about at the market.</b>”",
        ],
        "s5_title": "Ignorant A/B testing: A·B·C·D·E",
        "s5_p": [
            "Say you have five formats: A, B, C, D, E. ① Test <b>A vs B</b>. If A does better, ② test <b>A vs C</b>. If C wins, ③ test <b>C vs D</b>. If C wins again, ④ test <b>C vs E</b>. “Keep A/B testing like this until you find what the market responds to. That's the textbook way and the fastest way to find the answer.”",
            "The on-screen diagram follows the same order: A/B bracket → winner A; A/C → winner C; C/D → winner C; C/E → winner C. Rather than comparing all five at once, each new candidate challenges the current champion.",
        ],
        "s5_diag_cap": "The video's A/B diagram in four rounds — A vs B → A, A vs C → C, C vs D → C, C vs E → C. Final champion C; four comparisons in total.",
        "s5_diag_aria": "Four-round A/B test diagram: A vs B winner A, A vs C winner C, C vs D winner C, C vs E winner C",
        "ab_sub": "A/B tournament over five formats (A–E)",
        "ab_note": "Based on the on-screen diagram (2:00–2:24) · four comparisons to settle five formats",
        "s5_fig_cap": "<b>2:16</b> The diagram in the video — A·B·C·D·E cards with brackets, surviving winners (A, C) and the final C. Faded cards are eliminated candidates.",
        "s6_title": "The AI era: the lowest cost of trying in history",
        "s6_p": [
            "“I think this is an especially good method in the AI era, because <b>AI has compressed the time it takes to make a video or a service</b>. Honestly, I think this is the era, in all of history, with the <b>smallest risk of trying and the biggest return</b>.”",
        ],
        "s7_title": "Prehistoric DNA: why uncertainty feels scary",
        "s7_p": [
            "Yet many people still don't try, because the uncertainty of YouTube or business is frightening. “It's natural that uncertainty is scary. Go back to <b>prehistoric times</b>: you walk into an uncertain forest for no reason, meet a <b>tiger</b>, and you die on the spot.”",
            "So most surviving ancestors carried DNA that hated and feared uncertainty, and we inherited it. “In modern society <b>nothing happens if you fail</b>, yet we tremble at uncertainty.”",
        ],
        "s7_fig1_cap": "<b>2:54</b> Prehistoric scene — an uncertain forest (scanline monochrome style), drawn schematically with no figure.",
        "s7_fig2_cap": "<b>3:10</b> The village scene — “nothing happens if you fail” — against modern society where failure costs nothing (redrawn with no figures).",
        "s7_note": "The prehistoric scenes are animated inserts. The rea-video automatic classifier read them as CG/3D (confidence 0.496); the actual tool used is not credited on screen.",
        "s8_title": "The price of big money, and execution",
        "s8_p": [
            "“Personally I think the reason people who succeed in business earn enormous amounts is that this is the <b>price for enduring uncertainty</b> — because most people can't endure it.”",
            "“Ironically, right now is the era with the least risk and highest return. So you just have to <b>execute ignorantly, like a fool</b>. Throw everything you imagine at the market, test it, improve and pivot on that basis, and repeat — ignorantly. Some strategy is needed, but we don't have to fear uncertainty this much. I hope you'll take ignorant challenges.”",
        ],
        "s8_tbl": table(["Step", "How the video puts it"],
            [["Throw", "“Throw everything you're imagining at the market”"],
             ["Test", "A vs B → champion vs next candidate (four A/B rounds)"],
             ["Improve & pivot", "“Improve and pivot on that basis” — the Instagram and YouTube cases"],
             ["Repeat", "“Keep repeating that, ignorantly”"]]),
        "s9_title": "Production, sources, transcript",
        "s9_p": [
            "A 1920×1080 horizontal talking head. The speaker (glasses, dark teal tee) sits at a mic against a grey wall, with text overlays (yellow emphasis) or insert material on the left. The inserts are ① the Paul Graham YC interview clip (0:27–1:05, English and Korean subtitles), ② Burbn and YouTube screenshot cards (1:16–1:30), ③ the A/B bracket diagram (2:00–2:24), ④ prehistoric animation (2:51–3:14).",
            "The YouTube description, tags and chapters are empty. A black caption bar is pinned at the bottom.",
        ],
        "s9_metrics_title": "rea-video automatic breakdown",
        "s9_metrics": table(["Item", "Value"],
            [["Runtime · size · fps", "232.2 s · 1920×1080 · 30 fps (16:9)"],
             ["Shots", "16"],
             ["Auto production guess", "CG/3D 72% · code/template 15% · live action 12% — confidence 0.496 (pixel statistics only, no VLM)"],
             ["Real material", "live footage 22.4 s · live footage (own or film/drama clip, to confirm) 6.2 s — auto estimate"],
             ["Overlay detection", "Subtitles · title · text labels · static graphics"],
             ["Audio", "loudness -18.1 dBFS · peak -0.2 dBFS · voice 53% of duration (pitch ~144.6 Hz, male-leaning) · no sustained music · 87 SFX candidates (all unconfirmed signal candidates)"]]),
        "s9_note": "<b>The automatic classification is only a hint.</b> The actual video is a live-action talking head plus an interview clip, diagrams/screenshots and animation inserts, yet the pixel-statistics classifier read most of the talking head as CG/3D (confidence 0.496). The Paul Graham clip was caught only in the ‘live action 12%’ bucket.",
        "s9_sources": [
            "Original video: <a href='https://youtu.be/RQTlSnYSmKY' target='_blank' rel='noopener'>https://youtu.be/RQTlSnYSmKY</a> — 애드(ED), “더 무식해 지세요”, published 2026.12.14, 3:52.",
            "Quoted clip: on-screen label “Y Combinator — A Conversation with Paul Graham (2018)”. The quotes are taken from the clip's English speech and the on-screen Korean subtitles.",
            "This page is an unofficial study teardown, unaffiliated with ED, Y Combinator or Paul Graham. Figures and quotes come from the video's speech and screen and were not independently verified.",
            "Every screen is an SVG redraw of the video's slides, captions and diagrams, with no photo or person in it (portrait rights). The original mp4 is not hosted here; the page will be taken down on a rights holder's request.",
        ],
        "transcript_title": "Original transcript (Korean)",
        "transcript_note": "The Korean auto-caption, split into paragraphs as the original text. The Paul Graham clip's English section may appear as auto-transcribed English lines.",
        "footer_left": "Source video: <a href='https://youtu.be/RQTlSnYSmKY' target='_blank' rel='noopener'>애드(ED)</a><br>Teardown: rea-video · Notes: dogebi",
        "footer_right": "Figures are quoted from the video and not independently verified.<br>2026.12.18 · snapshot",
    },
    "zh": {
        "lang": "zh", "name": "中文", "home": "../", "prefix": "../",
        "title": "ED「变得更无知一点」——3 分 52 秒视频拆解",
        "desc": "拆解 ED 的 3 分 52 秒韩语口播视频：推销自己就是做生意、保罗·格雷厄姆论决心比聪明重要、Instagram 与 YouTube 的转型、A–E A/B 测试、史前 DNA 与不确定性。",
        "topbar": "视频拆解笔记 / 2026.12.18",
        "kicker": "视频拆解 · 执行力 · 不确定性",
        "h1": "别只变聪明，<br>要<em>更无知地</em><br>去执行",
        "lede": "这是 애드(ED) 于 2026 年 12 月 14 日发布的 3 分 52 秒视频。它说“要把自己宣传出去、把自己卖出去”其实就是做生意，而生意最重要的就是<b>无知的执行力</b>。片中引用保罗·格雷厄姆的访谈片段、Instagram 和 YouTube 的转型、A–E 格式 A/B 测试图，以及史前“老虎”比喻。",
        "meta": [
            ("原视频", "애드(ED)<br>「더 무식해 지세요」（变得更无知一点）"),
            ("发布", "2026.12.14 · 38,439 次观看（抓取时）"),
            ("视频", "3:52（232.2 秒）· 1920×1080 30fps · 16:9"),
            ("引用片段", "Y Combinator — A Conversation with Paul Graham (2018)"),
        ],
        "toc": ["速览", "保罗·格雷厄姆：决心比聪明更重要", "转型案例：Instagram 与 YouTube", "发出去之前没人知道", "无知的 A/B 测试", "AI 时代的风险", "史前 DNA", "大钱的代价与执行", "制作方式·来源·原文"],
        "kpis": [("3:52", "片长（232.2 秒）"), ("100/100", "保罗·格雷厄姆思想实验——聪明与决心"), ("4 轮", "A–E 格式 A/B 测试"), ("3 个案例", "转型与不确定性（Instagram·YouTube·史前）")],
        "s1_title": "速览",
        "s1_p": [
            "视频从最近常听到的两句话开始：“现在真的要把<b>自己宣传出去、把自己卖出去</b>”。接着说：“我看到这两句话，发现它和<b>做生意完全一样</b>。因为生意说到底也是要宣传、要卖。”",
            "然后说：“做生意最重要的就是<b>无知的执行力</b>。顺便说，这不是我编的，是 YC 创始人<b>保罗·格雷厄姆</b>说的。”片中用 2018 年保罗·格雷厄姆访谈片段给出语境，随后是 Instagram 与 YouTube 的转型、A–E 格式 A/B 测试图，以及史前不确定性的比喻。",
        ],
        "s1_claims_title": "视频主张 · 本页处理方式",
        "s1_claims": table(
            ["主张", "片中依据", "本页处理"],
            [["“宣传并卖出自己”= 做生意", "0:07–0:20 画面叠加“사업 = 나를 알려야 된다 / 나를 팔아야 된다”", "引用画面"],
             ["生意的核心是无知的执行力", "0:22–0:26 “这是保罗·格雷厄姆说过的”", "引用旁白"],
             ["决心比聪明更重要", "0:27–1:05 YC 访谈片段（2018）+ 韩语字幕", "引用片段（附英文原话）"],
             ["Instagram 原先是位置应用", "1:16–1:21 Burbn 截图 +“位置签到应用”", "引用旁白与画面"],
             ["YouTube 原先是约会网站", "1:22–1:28 “约会网站 → 任何视频”卡片", "引用画面"],
             ["发到市场前没人知道答案", "1:29–1:42 旁白：能提高概率，但永远不是 100%", "引用旁白"],
             ["把 A–E 全部丢进市场做 A/B 测试", "2:00–2:24 A·B·C·D·E 卡片与括号图", "引用并重绘为 SVG"],
             ["AI 时代是史上试错成本最低的时代", "2:26–2:42 旁白", "引用旁白"],
             ["害怕不确定性来自史前 DNA", "2:51–3:09 史前动画", "引用旁白与画面"],
             ["创业者的大钱是承受不确定性的代价", "3:15–3:26 旁白", "标注为观点"]]
        ),
        "s2_title": "保罗·格雷厄姆：决心比聪明更重要",
        "s2_p": [
            "画面出现带标签 <b>“Y Combinator — A Conversation with Paul Graham (2018)”</b> 的访谈片段（0:27–1:05）。保罗·格雷厄姆说，其实聪明并没有那么重要，<b>有决心（determined）</b>重要得多，并做了个思想实验。",
            "“想象一个人，聪明 100 分、决心 100 分。把决心一点点拿走，很快就会变成一个<b>聪明但什么都做不成的人（ineffectual but brilliant person）</b>。反过来，一个<b>决心极强</b>的人，把聪明一点点拿走，最后会变成一个<b>拥有很多出租车牌照（medallion）的人，但他仍然富有</b>。”",
            "视频把这当作“无知的执行力”的论据：只有聪明不会带来行动。",
        ],
        "s2_diag_cap": "把保罗·格雷厄姆的思想实验整理成两张卡——聪明 100／决心 100，减掉决心 →“聪明但无能的人”；减掉聪明 →“牌照很多的有钱人”。",
        "s2_diag_aria": "思想实验图：聪明 100、决心 100，减掉决心剩下什么都做不成的聪明人，减掉聪明剩下拥有很多出租车牌照的富人",
        "pg_sub": "Paul Graham · 100/100 smart + 100/100 determined · subtract one axis",
        "pg_smart": "smart", "pg_det": "determined",
        "pg_r1": "减掉决心……", "pg_o1": "聪明但什么都做不成的人",
        "pg_r2": "减掉聪明……", "pg_o2": "牌照很多的人——仍然富有",
        "s2_fig1_cap": "<b>0:30</b> 片段第一句字幕——韩语字幕：“其实仔细想想，聪明并没有那么重要。”左上角原标签：Y Combinator — A Conversation with Paul Graham (2018)。",
        "s2_fig2_cap": "<b>0:52</b> “很快就会变成一个聪明但什么都做不成的人” — ineffectual but brilliant person。",
        "s2_fig3_cap": "<b>1:00</b> “最后会变成一个拥有很多出租车牌照的人”——下一句字幕是“但仍然富有”。",
        "s3_title": "转型案例：Instagram 与 YouTube",
        "s3_p": [
            "“做 YouTube 也好，最终都不可能知道正确答案。只能无知地执行，看市场反应，改进自己的服务或视频。”他举了两个例子。",
            "Instagram 原先是<b>基于位置的签到应用（Burbn）</b>，因为人们只用<b>照片功能</b>，就保留了照片。YouTube 原先是<b>约会网站</b>，因为没人上传视频，就转型成<b>什么视频都能上传的地方</b>。",
        ],
        "s3_fig1_cap": "<b>1:17</b> Burbn 签到界面——“位置签到应用”字幕。2010 年代初的 Burbn 应用以无照片示意图重绘。",
        "s3_fig2_cap": "<b>1:26</b> 约会网站 → 任何视频——登录界面与 2005 年 YouTube 首页并列对比。",
        "s4_title": "发出去之前没人知道",
        "s4_p": [
            "“做 YouTube 和做 SNS 是一样的。哪个视频会爆、哪个格式会爆，<b>在我发出去之前谁也不知道</b>。当然有提高概率的方法，但绝不是 100%。所以得先丢到市场里试试。”",
            "接着是他对 YouTube 挑战参与者常见提问（“不知道要用什么格式做视频”）的标准回答：“<b>把你脑子里想的所有格式都丢到市场里试试。</b>”",
        ],
        "s5_title": "无知的 A/B 测试：A·B·C·D·E",
        "s5_p": [
            "假设有五个格式：A、B、C、D、E。① 测 <b>A 和 B</b>，看市场反应。如果 A 更好，② 测 <b>A 和 C</b>。C 赢了，③ 测 <b>C 和 D</b>。C 又赢了，④ 测 <b>C 和 E</b>。“就这样一直 A/B 测试，直到找到市场反应好的为止。这是正路，也是找答案最快的方法。”",
            "画面里的图也是同样顺序：A/B 括号 → 胜者 A；A/C → 胜者 C；C/D → 胜者 C；C/E → 胜者 C。不是一次把五个都比一遍，而是让每个新候选逐个挑战当前冠军。",
        ],
        "s5_diag_cap": "把片中的 A/B 测试图按 4 轮整理——A 对 B → A，A 对 C → C，C 对 D → C，C 对 E → C。最终冠军 C，共比较 4 次。",
        "s5_diag_aria": "四轮 A/B 测试图：A 对 B 胜者 A，A 对 C 胜者 C，C 对 D 胜者 C，C 对 E 胜者 C",
        "ab_sub": "A/B tournament over five formats (A–E)",
        "ab_note": "依据画面图示（2:00–2:24）· 5 个格式共比较 4 次",
        "s5_fig_cap": "<b>2:16</b> 片中图示——A·B·C·D·E 卡片与括号，留下的胜者（A、C）和最终 C。浅色卡片是被淘汰的候选。",
        "s6_title": "AI 时代：史上试错成本最低的时代",
        "s6_p": [
            "“我觉得这在 AI 时代尤其好用，因为<b>AI 把做视频或服务的时间压缩了</b>。说实话，我认为现在是人类有史以来<b>尝试的风险最小、回报最大</b>的时代。”",
        ],
        "s7_title": "史前 DNA：为什么害怕不确定性",
        "s7_p": [
            "但很多人还是不敢尝试，因为做 YouTube 或做生意的<b>不确定性</b>很可怕。“其实害怕是正常的。回到<b>史前时代</b>看看，随便走进一片不确定的森林，遇到<b>老虎</b>就当场死了。”",
            "所以活下来的祖先大多带着讨厌、害怕不确定性的 DNA，我们原封不动地继承了。“所以在现代社会，<b>失败了什么事都不会发生</b>，我们却对不确定性怕得发抖。”",
        ],
        "s7_fig1_cap": "<b>2:54</b> 史前场景——不确定的森林（扫描线黑白画风），以无人物示意图重绘。",
        "s7_fig2_cap": "<b>3:10</b> 村庄场景——“失败了什么事都不会发生”——与现代社会失败的零代价对照（无人物示意图重绘）。",
        "s7_note": "史前场景是动画风格的插入视频。rea-video 自动分类把它读成 CG/3D（置信度 0.496），片中并未标注实际制作工具。",
        "s8_title": "大钱的代价与执行",
        "s8_p": [
            "“我个人认为，在生意上成功的人赚到巨额金钱，是因为这就是<b>承受不确定性的代价</b>。因为大多数人承受不了这种不确定性。”",
            "“但讽刺的是，现在这个时代是风险最小、回报最高的时代。所以就要<b>像傻瓜一样无知地执行</b>。把你能想到的都丢到市场里，测试，然后据此改进、转型，不断重复——无知地。当然需要一点策略，但我们没必要这么害怕不确定性。希望大家敢于无知地挑战。”",
        ],
        "s8_tbl": table(["阶段", "片中的说法"],
            [["丢出去", "“把你能想到的都丢到市场里”"],
             ["测试", "A 对 B → 冠军对下一个候选（四轮 A/B 测试）"],
             ["改进·转型", "“据此改进并转型”——Instagram、YouTube 案例"],
             ["重复", "“就这样无知地不断重复”"]]),
        "s9_title": "制作方式·来源·原文",
        "s9_p": [
            "1920×1080 横屏口播。灰墙前、麦克风前的讲述者（深青色 T 恤、戴眼镜），左侧放文字叠加（黄色强调）或插入素材。插入素材包括：① 保罗·格雷厄姆 YC 访谈片段（0:27–1:05，英文字幕+韩文字幕），② Burbn 与 YouTube 截图卡（1:16–1:30），③ A/B 括号图（2:00–2:24），④ 史前动画（2:51–3:14）。",
            "YouTube 简介、标签与公开章节均为空。底部固定黑色字幕条。",
        ],
        "s9_metrics_title": "rea-video 自动分解结果",
        "s9_metrics": table(["项目", "数值"],
            [["时长 · 分辨率 · 帧率", "232.2 秒 · 1920×1080 · 30fps（16:9）"],
             ["镜头数", "16 个"],
             ["自动推断制作方式", "CG/3D 72% · 代码/模板 15% · 实拍 12%——置信度 0.496（仅像素统计，未用 VLM）"],
             ["实际素材", "实拍 22.4 秒 · 实拍（推测为自拍或影视片段）6.2 秒——自动估计"],
             ["检测到的叠加层", "字幕 · 标题 · 文字标签 · 静态图形"],
             ["音频", "响度 -18.1 dBFS · 峰值 -0.2 dBFS · 人声占 53% 时长（音高约 144.6Hz，偏男声）· 无持续音乐 · 音效候选 87 个（均未确定）"]]),
        "s9_note": "<b>自动分类仅供参考。</b>实际是实拍口播 + 访谈片段 + 图示/截图 + 动画插入，但像素统计分类器把大部分口播判成了 CG/3D（置信度 0.496）；保罗·格雷厄姆片段也只被算进“实拍 12%”。",
        "s9_sources": [
            "原视频：<a href='https://youtu.be/RQTlSnYSmKY' target='_blank' rel='noopener'>https://youtu.be/RQTlSnYSmKY</a>——애드(ED)「더 무식해 지세요」，2026.12.14 发布，3:52。",
            "引用片段：画面标签 “Y Combinator — A Conversation with Paul Graham (2018)”。引语转述自片段中的英文发言与画面韩文字幕。",
            "本页为学习目的的非官方拆解，与 ED、Y Combinator、保罗·格雷厄姆无关。数值与引语转述自视频的发言与画面，未独立验证。",
            "所有画面都是将视频中的幻灯片、字幕与图示重绘的无照片、无人物 SVG（肖像权）。本网站不托管原 mp4；如权利方提出要求，将停止发布本页。",
        ],
        "transcript_title": "原文字幕（韩语）",
        "transcript_note": "视频的韩语自动字幕按段落整理的原文。保罗·格雷厄姆片段的英文部分可能以自动听写的英文行混在其中。",
        "footer_left": "原视频：<a href='https://youtu.be/RQTlSnYSmKY' target='_blank' rel='noopener'>애드(ED)</a><br>拆解：rea-video · 整理：dogebi",
        "footer_right": "数值引用自视频画面，未经独立验证。<br>2026.12.18 · 快照",
    },
    "ja": {
        "lang": "ja", "name": "日本語", "home": "../", "prefix": "../",
        "title": "ED「もっと無知になりなさい」— 3 分 52 秒の動画解剖",
        "desc": "ED の 3 分 52 秒韓国語トーキングヘッド動画を解剖：自分を宣伝し売ることがビジネス、ポール・グレアムの「決意」、Instagram と YouTube のピボット、A–E の A/B テスト、先史時代の DNA と不確実性。",
        "topbar": "動画解剖ノート / 2026.12.18",
        "kicker": "動画解剖 · 実行力 · 不確実性",
        "h1": "賢くなるより、<br><em>もっと無知に</em><br>実行しろ",
        "lede": "애드(ED) が 2026 年 12 月 14 日に公開した 3 分 52 秒の動画です。「自分を宣伝し、自分を売らなければならない」という言葉はビジネスとまったく同じだと説き、ビジネスで最も大事なのは<b>無知な実行力</b>だと主張します。ポール・グレアムのインタビュー映像、Instagram と YouTube のピボット、A–E フォーマットの A/B テスト図、先史時代の「虎」のたとえで構成されます。",
        "meta": [
            ("元動画", "애드(ED)<br>「더 무식해 지세요」（もっと無知になりなさい）"),
            ("公開", "2026.12.14 · 38,439 回視聴（取得時点）"),
            ("動画", "3:52（232.2 秒）· 1920×1080 30fps · 16:9"),
            ("引用クリップ", "Y Combinator — A Conversation with Paul Graham (2018)"),
        ],
        "toc": ["ひと目で", "ポール・グレアム：決意が知性より大事", "ピボット事例：Instagram と YouTube", "投稿するまで誰も知らない", "無知な A/B テスト", "AI 時代のリスク", "先史時代の DNA", "大金の対価と実行", "制作方法・出典・原文"],
        "kpis": [("3:52", "尺（232.2 秒）"), ("100/100", "ポール・グレアムの思考実験——知性と決意"), ("4 ラウンド", "A–E フォーマットの A/B テスト"), ("3 事例", "ピボットと不確実性（Instagram・YouTube・先史時代）")],
        "s1_title": "ひと目で",
        "s1_p": [
            "動画の出発点は最近よく聞く二つの言葉です。「今は本当に<b>自分を宣伝しなければならない。自分を売らなければならない</b>」。そして「この二つの文を見ると、これは<b>ビジネスとまったく同じ</b>だと思います。ビジネスも結局は宣伝して売るものですから」。",
            "続いて「ビジネスで最も大事なのは、ただ<b>無知な実行力</b>です。ちなみにこれは私が作った言葉ではなく、YC の創業者<b>ポール・グレアム</b>が言ったことです」。2018 年のポール・グレアムのインタビュー映像で文脈を示し、Instagram・YouTube のピボット、A–E の A/B テスト図、先史時代の不確実性のたとえへ進みます。",
        ],
        "s1_claims_title": "動画の主張 · 本ページでの扱い",
        "s1_claims": table(
            ["主張", "動画内の根拠", "本ページの扱い"],
            [["「自分を宣伝し売る」＝ビジネス", "0:07–0:20 画面オーバーレイ「사업 = 나를 알려야 된다 / 나를 팔아야 된다」", "画面を引用"],
             ["ビジネスの核心は無知な実行力", "0:22–0:26「ポール・グレアムが言った」", "ナレーションを引用"],
             ["知性より決意が大事", "0:27–1:05 YC インタビュー映像（2018）＋韓国語字幕", "映像を引用（英語原文併記）"],
             ["Instagram は元々位置アプリ", "1:16–1:21 Burbn スクリーンショット＋「位置チェックインアプリ」", "ナレーションと画面を引用"],
             ["YouTube は元々デーティングサイト", "1:22–1:28「デーティングサイト → どんな動画でも」カード", "画面を引用"],
             ["市場に出すまで答えは分からない", "1:29–1:42 確率は上げられるが 100% はない", "ナレーションを引用"],
             ["A–E を全部市場に投げて A/B テスト", "2:00–2:24 A・B・C・D・E カードとブラケット図", "引用し SVG で再作成"],
             ["AI 時代は史上最も試行リスクが小さい", "2:26–2:42 ナレーション", "ナレーションを引用"],
             ["不確実性への恐怖は先史時代の DNA", "2:51–3:09 先史時代アニメーション", "ナレーションと画面を引用"],
             ["実業家の大金は不確実性に耐えた対価", "3:15–3:26 ナレーション", "主張として表示"]]
        ),
        "s2_title": "ポール・グレアム：知性より「決意」",
        "s2_p": [
            "画面には <b>“Y Combinator — A Conversation with Paul Graham (2018)”</b> というラベルの付いたインタビュー映像が出ます（0:27–1:05）。ポール・グレアムは、実は賢いことはそれほど大事ではなく、<b>決意（determined）</b>のほうがずっと重要だと言い、思考実験をします。",
            "「知性 100 点、決意 100 点の人物を想像してみてほしい。決意を少しずつ削っていくと、すぐに<b>賢いだけで何も成し遂げられない人（ineffectual but brilliant person）</b>になる。逆に<b>決意がものすごい人</b>から知性を少しずつ削っていくと、結局<b>タクシーのメダリオン（営業許可）をたくさん持つ人</b>になり、それでも<b>金持ちのまま</b>だ。」",
            "動画はこれを「無知な実行力」の根拠に使います。知性だけでは実行につながらないという主張です。",
        ],
        "s2_diag_cap": "ポール・グレアムの思考実験を 2 枚のカードに整理——知性 100・決意 100 から決意を引くと「賢いが無能な人」、知性を引くと「タクシー許可を多く持つ金持ち」。",
        "s2_diag_aria": "思考実験の図：知性 100・決意 100 から決意を引くと何もできない賢い人、知性を引くとタクシーのメダリオンを多く持つ金持ち",
        "pg_sub": "Paul Graham · 100/100 smart + 100/100 determined · subtract one axis",
        "pg_smart": "smart", "pg_det": "determined",
        "pg_r1": "決意を引くと…", "pg_o1": "賢いが何も成し遂げられない人",
        "pg_r2": "知性を引くと…", "pg_o2": "メダリオンを持つ人——それでも金持ち",
        "s2_fig1_cap": "<b>0:30</b> 映像の最初の字幕——韓国語で「実はよく見ると、賢いことはそれほど重要ではない」。左上の元ラベル：Y Combinator — A Conversation with Paul Graham (2018)。",
        "s2_fig2_cap": "<b>0:52</b> 「すぐに賢いだけで何もできない人になります」— ineffectual but brilliant person。",
        "s2_fig3_cap": "<b>1:00</b> 「結局タクシーのメダリオンをたくさん持つ人になるが」——次の字幕は「それでも金持ち」。",
        "s3_title": "ピボット事例：Instagram と YouTube",
        "s3_p": [
            "「YouTube でも結局、正しい答えを知ることは不可能です。無知に実行しながら市場の反応を見て、自分のサービスや動画を改善するしかない。」根拠として二つを挙げます。",
            "Instagram は元々<b>位置ベースのチェックインアプリ（Burbn）</b>でしたが、人々が<b>写真機能だけ</b>を使うので写真を残しました。YouTube は元々<b>デーティングサイト</b>として始まり、誰も動画を上げないので<b>どんな動画でも上げられる場所</b>にピボットしました。",
        ],
        "s3_fig1_cap": "<b>1:17</b> Burbn のチェックイン画面——「位置チェックインアプリ」のキャプション。2010 年代初頭の Burbn を写真なしの模式図で再現。",
        "s3_fig2_cap": "<b>1:26</b> デーティングサイト → どんな動画でも——ログイン画面と 2005 年の YouTube ホームを並べて比較。",
        "s4_title": "投稿するまで誰も知らない",
        "s4_p": [
            "「YouTube も SNS も同じです。どの動画が当たるか、どのフォーマットが当たるかは、<b>自分が上げてみるまで誰も知りません</b>。確率を上げる方法はありますが、それが 100% になることは絶対にない。まず市場に投げてみるべきです。」",
            "続いて、YouTube チャレンジ参加者からの質問（「どんなフォーマットで作ればいいか分からない」）へのいつもの答えを紹介します。「<b>自分が考えているすべてのフォーマットを市場に投げてみろ。</b>」",
        ],
        "s5_title": "無知な A/B テスト：A・B・C・D・E",
        "s5_p": [
            "フォーマットが五つ（A, B, C, D, E）あるとします。① <b>A と B</b> をテストして反応を見ます。A が良ければ ② <b>A と C</b> をテスト。C が勝ったら ③ <b>C と D</b> をテスト。ここでも C が勝てば ④ <b>C と E</b> をテスト。「こうして市場の反応が良いものを見つけるまで A/B テストを続けるんです。これが正道で、答えを見つける最速の方法です。」",
            "画面の図も同じ順序です：A/B ブラケット → 勝者 A、A/C → 勝者 C、C/D → 勝者 C、C/E → 勝者 C。五つを一度に比べるのではなく、新しい候補が現在のチャンピオンに一人ずつ挑む形です。",
        ],
        "s5_diag_cap": "動画の A/B テスト図を 4 ラウンドに整理——A 対 B → A、A 対 C → C、C 対 D → C、C 対 E → C。最終チャンピオン C、比較は合計 4 回。",
        "s5_diag_aria": "A/B テスト 4 ラウンドの図：A 対 B 勝者 A、A 対 C 勝者 C、C 対 D 勝者 C、C 対 E 勝者 C",
        "ab_sub": "A/B tournament over five formats (A–E)",
        "ab_note": "画面の図（2:00–2:24）より · 5 フォーマットを確定するのに比較 4 回",
        "s5_fig_cap": "<b>2:16</b> 動画内の図——A・B・C・D・E カードとブラケット、残った勝者（A, C）と最終 C。薄いカードは脱落した候補。",
        "s6_title": "AI 時代：史上最も試行リスクが小さい時代",
        "s6_p": [
            "「これは AI 時代に特に良い方法だと思います。なぜなら <b>AI のおかげで動画やサービスを作る時間が完全に圧縮された</b>からです。正直、今は人類の歴史で<b>最も試行のリスクが小さく、リターンが大きい時代</b>だと思います。」",
        ],
        "s7_title": "先史時代の DNA：不確実性が怖い理由",
        "s7_p": [
            "それでも多くの人が新しい試みをしません。YouTube やビジネスに伴う<b>不確実性</b>が怖いからです。「でも実は不確実性が怖いのは当然です。<b>先史時代</b>を思い出すと、何となく不確実な森に入って<b>虎</b>に会ったら即死でした。」",
            "だから生き残った祖先のほとんどは不確実性を嫌い恐れる DNA を持ち、私たちはそれをそのまま受け継ぎました。「だから現代社会では<b>失敗しても何も起きないのに</b>、不確実性に震え上がるのです。」",
        ],
        "s7_fig1_cap": "<b>2:54</b> 先史時代の場面——不確実な森（スキャンラインのモノクロ画風）、人物なしの模式図で再現。",
        "s7_fig2_cap": "<b>3:10</b> 村の場面——「失敗しても何も起きないのに」——失敗の代償がゼロの現代社会との対比（人物なしの模式図）。",
        "s7_note": "先史時代の場面はアニメーション風の挿入映像です。rea-video の自動分類は CG/3D と読み（信頼度 0.496）、実際の制作ツールは画面に表示されていません。",
        "s8_title": "大金の対価、そして実行",
        "s8_p": [
            "「個人的には、ビジネスで成功した人が莫大な金額を稼ぐ理由は、この<b>不確実性に耐えた対価</b>だと思っています。大多数の人はこの不確実性に耐えられないからです。」",
            "「皮肉なことに、今の時代はどの時代よりもリスクが小さくリターンが大きい時代です。だからただ<b>無知に、馬鹿のように実行</b>するべきです。想像しているものを全部市場に投げてテストし、それを基に改善してピボットし、それを繰り返す。無知に。もちろん少しの戦略は必要ですが、不確実性をこれほど恐れる必要はない。無知に挑戦してみてほしいです。」",
        ],
        "s8_tbl": table(["段階", "動画での表現"],
            [["投げる", "「自分が想像しているものを全部市場に投げてみる」"],
             ["テストする", "A 対 B → チャンピオン対次の候補（A/B テスト 4 ラウンド）"],
             ["改善・ピボット", "「それを基に改善してピボット」——Instagram・YouTube の事例"],
             ["繰り返す", "「それを無知に繰り返す」"]]),
        "s9_title": "制作方法・出典・原文",
        "s9_p": [
            "1920×1080 の横長トーキングヘッドです。灰色の壁の前、マイクの前に話者（濃い青緑の T シャツ、眼鏡）が座り、左側にテキストオーバーレイ（黄色の強調）や挿入素材が付きます。挿入素材は ① ポール・グレアムの YC インタビュー映像（0:27–1:05、英語字幕＋韓国語字幕）、② Burbn・YouTube のスクリーンショットカード（1:16–1:30）、③ A/B ブラケット図（2:00–2:24）、④ 先史時代アニメーション（2:51–3:14）。",
            "YouTube の説明欄・タグ・公開チャプターは空です。下部に黒い字幕バーが固定されます。",
        ],
        "s9_metrics_title": "rea-video の自動分解結果",
        "s9_metrics": table(["項目", "値"],
            [["尺 · 解像度 · fps", "232.2 秒 · 1920×1080 · 30fps（16:9）"],
             ["ショット数", "16"],
             ["制作方法の自動推定", "CG/3D 72% · コード/テンプレート 15% · 実写 12% — 信頼度 0.496（画素統計のみ、VLM 未使用）"],
             ["実際の素材", "実写 22.4 秒 · 実写（自撮りまたは映画/ドラマクリップ推定）6.2 秒 — 自動推定"],
             ["検出したオーバーレイ", "字幕 · タイトル · テキストラベル · 静的グラフィック"],
             ["音声", "ラウドネス -18.1 dBFS · ピーク -0.2 dBFS · 音声 53% の区間（ピッチ約 144.6Hz、男性寄り）· 持続的な音楽なし · SFX 候補 87 件（すべて未確定）"]]),
        "s9_note": "<b>自動分類は参考値です。</b>実際は実写トーキングヘッド + インタビュー映像 + 図/スクリーンショット + アニメーション挿入ですが、画素統計の分類器はトーキングヘッドの大部分を CG/3D と判定しました（信頼度 0.496）。ポール・グレアムの映像も「実写 12%」に入っただけです。",
        "s9_sources": [
            "元動画：<a href='https://youtu.be/RQTlSnYSmKY' target='_blank' rel='noopener'>https://youtu.be/RQTlSnYSmKY</a> — 애드(ED)「더 무식해 지세요」、2026.12.14 公開、3:52。",
            "引用クリップ：画面ラベル “Y Combinator — A Conversation with Paul Graham (2018)”。引用は映像の英語発話と画面の韓国語字幕からの転記です。",
            "本ページは学習目的の非公式な解剖で、ED・Y Combinator・ポール・グレアムとは関係ありません。数値・引用は動画の発話と画面からの転記で、独自検証はしていません。",
            "すべての画面は動画のスライド・字幕・図を写真・人物なしで SVG に描き直したものです（肖像権）。元の mp4 は本サイトでホストしていません。権利者の要請があれば公開を停止します。",
        ],
        "transcript_title": "原文字幕（韓国語）",
        "transcript_note": "動画の韓国語自動字幕を段落に分けた原文です。ポール・グレアムのクリップ部分は英語の自動文字起こし行が混ざっている場合があります。",
        "footer_left": "元動画：<a href='https://youtu.be/RQTlSnYSmKY' target='_blank' rel='noopener'>애드(ED)</a><br>解剖：rea-video · 整理：dogebi",
        "footer_right": "数値は動画の画面表示を引用したもので、独自検証はしていません。<br>2026.12.18 · スナップショット",
    },
}


CAPS = {
    "ko": {"thesis_cap": "<b>0:16</b> 화면 오버레이 — “사업 = 나를 알려야 된다 / 나를 팔아야 된다”."},
    "en": {"thesis_cap": "<b>0:16</b> On-screen overlay — “business = you have to promote yourself / sell yourself”."},
    "zh": {"thesis_cap": "<b>0:16</b> 画面叠加——“사업 = 나를 알려야 된다 / 나를 팔아야 된다”（生意 = 要宣传自己／要卖出自己）。"},
    "ja": {"thesis_cap": "<b>0:16</b> 画面オーバーレイ——“사업 = 나를 알려야 된다 / 나를 팔아야 된다”（ビジネス＝自分を宣伝し、売らなければならない）。"},
}

ORDER = ["ko", "en", "zh", "ja"]
DIRS = {"ko": "", "en": "en/", "zh": "zh/", "ja": "ja/"}


def transcript_paras():
    s = (BASE / "transcript.js").read_text(encoding="utf-8")
    paras = re.findall(r'"((?:[^"\\]|\\.)*)"', s)
    return [p.replace('\\"', '"') for p in paras]


def build_page(code):
    d = CONFIG[code]
    prefix = "" if code == "ko" else "../"
    tparas = transcript_paras()
    tr_html = ''.join(f'<p>{esc(p)}</p>' for p in tparas)
    toc = ''.join(f'<a href="#s{i+1}">{esc(t)}</a>' for i, t in enumerate(d["toc"]))
    kpis = ''.join(f'<div class="kpi"><span class="v">{esc(v)}</span><span class="k">{esc(k)}</span></div>' for v, k in d["kpis"])
    meta = ''.join(f'<dt>{esc(dt)}</dt><dd>{dd}</dd>' for dt, dd in d["meta"])

    s1 = f'''<section id="s1">
<p class="kicker">01</p>
<h2>{esc(d["s1_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s1_p"])}
<div class="kpis">{kpis}</div>
<h3>{esc(d["s1_claims_title"])}</h3>
{d["s1_claims"]}
{redrawn("thesis", CAPS[code]["thesis_cap"], code)}
</section>'''

    s2 = f'''<section id="s2">
<p class="kicker">02</p>
<h2>{esc(d["s2_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s2_p"])}
<div class="chartwrap">{pg_svg(d, d["s2_diag_aria"])}<p class="chartcap">{esc(d["s2_diag_cap"])}</p></div>
{redrawn("pg-intro", d["s2_fig1_cap"], code)}
{redrawn("pg-brilliant", d["s2_fig2_cap"], code)}
{redrawn("pg-rich", d["s2_fig3_cap"], code)}
</section>'''

    s3 = f'''<section id="s3">
<p class="kicker">03</p>
<h2>{esc(d["s3_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s3_p"])}
{redrawn("instagram", d["s3_fig1_cap"], code)}
{redrawn("youtube", d["s3_fig2_cap"], code)}
</section>'''

    s4 = f'''<section id="s4">
<p class="kicker">04</p>
<h2>{esc(d["s4_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s4_p"])}
</section>'''

    s5 = f'''<section id="s5">
<p class="kicker">05</p>
<h2>{esc(d["s5_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s5_p"])}
<div class="chartwrap">{ab_svg(d, d["s5_diag_aria"])}<p class="chartcap">{esc(d["s5_diag_cap"])}</p></div>

</section>'''

    s6 = f'''<section id="s6">
<p class="kicker">06</p>
<h2>{esc(d["s6_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s6_p"])}
</section>'''

    s7 = f'''<section id="s7">
<p class="kicker">07</p>
<h2>{esc(d["s7_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s7_p"])}
{redrawn("prehistoric", d["s7_fig1_cap"], code)}
{redrawn("prehistoric2", d["s7_fig2_cap"], code)}
<p class="note">{d["s7_note"]}</p>
</section>'''

    s8 = f'''<section id="s8">
<p class="kicker">08</p>
<h2>{esc(d["s8_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s8_p"])}
{d["s8_tbl"]}
</section>'''

    s9 = f'''<section id="s9">
<p class="kicker">09</p>
<h2>{esc(d["s9_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s9_p"])}
<h3>{esc(d["s9_metrics_title"])}</h3>
{d["s9_metrics"]}
<p class="small">{d["s9_note"]}</p>
{''.join(f'<p class="small">{p}</p>' for p in d["s9_sources"])}
<h3>{esc(d["transcript_title"])}</h3>
<p class="small">{esc(d["transcript_note"])}</p>
<details class="script"><summary>{esc(d["transcript_title"])}</summary><div id="scriptBody">{tr_html}</div></details>
</section>'''

    body = f'''<div class="topbar"><div class="wrap">
  <span>{esc(d["topbar"])}</span>
  <span class="right">
    <span class="langs">
      <a class="{'on' if code=='ko' else ''}" href="{prefix}">KO</a>
      <a class="{'on' if code=='en' else ''}" href="{prefix}en/">EN</a>
      <a class="{'on' if code=='zh' else ''}" href="{prefix}zh/">中文</a>
      <a class="{'on' if code=='ja' else ''}" href="{prefix}ja/">日本語</a>
    </span>
    <button class="themebtn" type="button" data-theme-toggle aria-label="Toggle dark mode"><span class="moon" aria-hidden="true"></span><span class="sun" aria-hidden="true"></span></button>
  </span>
</div></div>

<header class="wrap">
  <div class="hero">
    <div class="hero-copy">
      <p class="kicker">{esc(d["kicker"])}</p>
      <h1>{d["h1"]}</h1>
      <p class="lede">{d["lede"]}</p>
    </div>
    <dl class="hero-meta">{meta}</dl>
  </div>
</header>

<div class="wrap">
<div class="shell">
<aside class="toc" aria-label="Contents">
  <div class="toc-title">{'목차' if code=='ko' else ('Contents' if code=='en' else ('目录' if code=='zh' else '目次'))}</div>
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
</main>
</div>
</div>

<footer><div class="wrap">
  <div>{d["footer_left"]}</div>
  <div>{d["footer_right"]}</div>
</div></footer>
<script>window.LANG='{code}';</script>
<script src="{prefix}assets/theme.js" defer></script>
</body>
</html>
'''
    head = page_head(d["lang"], "#ebf0ed", "#111b22")
    head = head.replace("__CSS__", f"{prefix}styles.css").replace("{TITLE}", esc(d["title"])).replace("{DESC}", esc(d["desc"]))
    return head + body


def main():
    for code in ORDER:
        out = BASE / DIRS[code] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(build_page(code), encoding="utf-8")
        print("wrote", out)


if __name__ == "__main__":
    main()
