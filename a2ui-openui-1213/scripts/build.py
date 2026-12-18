#!/usr/bin/env python3
"""Build the 4-language teardown site for https://www.youtube.com/shorts/RxOM2VisHJU.
Paper editorial sheet (yt-video-teardown-site v1.5 default)."""
import html
import pathlib

BASE = pathlib.Path(__file__).resolve().parent.parent
DATE = "2026.12.18"
SLUG = "a2ui-openui-1213"
VIDEO_ID = "RxOM2VisHJU"
URL = f"https://www.youtube.com/shorts/{VIDEO_ID}"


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


def token_svg(d, aria):
    """OpenUI 1,362 vs A2UI 2,823 tokens per screen (OpenUI team's own test)."""
    W, H = 920, 300
    left, right = 220, 760
    mx = 3000.0
    parts = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}" xmlns="http://www.w3.org/2000/svg">']
    parts.append(f'<text x="10" y="34" font-family="ui-monospace,Consolas,monospace" font-size="12.5" fill="var(--ink-3)">{esc(d["tok_sub"])}</text>')
    rows = [("OpenUI", 1362, "1,362", "var(--accent)", ""),
            ("A2UI 0.9 JSON", 2823, "2,823", "var(--accent-2)", "↑ 2.1×")]
    for i, (label, val, disp, color, note) in enumerate(rows):
        y = 78 + i * 92
        w = round((right - left) * val / mx, 1)
        parts.append(f'<text x="10" y="{y+30}" font-family="system-ui,Malgun Gothic,sans-serif" font-size="16" font-weight="700" fill="var(--ink)">{esc(label)}</text>')
        parts.append(f'<rect x="{left}" y="{y}" width="{right-left}" height="40" fill="var(--track)" opacity="0.35"/>')
        parts.append(f'<rect x="{left}" y="{y}" width="{w}" height="40" fill="{color}" opacity="0.85"/>')
        parts.append(f'<rect x="{right+14}" y="{y+4}" width="66" height="32" rx="5" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="1"/>')
        parts.append(f'<text x="{right+47}" y="{y+26}" text-anchor="middle" font-family="ui-monospace,Consolas,monospace" font-size="13.5" font-weight="700" fill="var(--ink)">{disp}</text>')
        if note:
            parts.append(f'<text x="{right+86}" y="{y+26}" font-family="ui-monospace,Consolas,monospace" font-size="13.5" fill="var(--accent-2)">{esc(note)}</text>')
    parts.append(f'<text x="10" y="272" font-family="ui-monospace,Consolas,monospace" font-size="11.5" fill="var(--ink-3)">{esc(d["tok_note"])}</text>')
    parts.append('</svg>')
    return ''.join(parts)


def loop_svg(d, aria):
    """Order sheet -> screen -> chosen values -> AI -> next order sheet; booking handled by app service."""
    W, H = 920, 250
    parts = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}" xmlns="http://www.w3.org/2000/svg">']
    nodes = d["loop_nodes"]
    n = len(nodes)
    bw, gap = 168, 34
    x0 = 24
    for i, (t1, t2) in enumerate(nodes):
        x = x0 + i * (bw + gap)
        parts.append(f'<rect x="{x}" y="44" width="{bw}" height="86" rx="6" fill="var(--card)" stroke="var(--rule)" stroke-width="1.5"/>')
        parts.append(f'<circle cx="{x+22}" cy="66" r="11" fill="var(--accent)"/>')
        parts.append(f'<text x="{x+22}" y="70.5" text-anchor="middle" font-family="ui-monospace,Consolas,monospace" font-size="11.5" font-weight="700" fill="var(--paper)">{i+1}</text>')
        parts.append(f'<text x="{x+bw/2}" y="94" text-anchor="middle" font-family="system-ui,Malgun Gothic,sans-serif" font-size="13.5" font-weight="700" fill="var(--ink)">{esc(t1)}</text>')
        parts.append(f'<text x="{x+bw/2}" y="115" text-anchor="middle" font-family="system-ui,Malgun Gothic,sans-serif" font-size="12.5" fill="var(--ink-2)">{esc(t2)}</text>')
        if i < n - 1:
            ax = x + bw + 6
            parts.append(f'<path d="M{ax} 87 H{ax+18}" stroke="var(--accent)" stroke-width="1.8"/>')
            parts.append(f'<path d="M{ax+22} 87 l-6 -4 v8 z" fill="var(--accent)"/>')
    parts.append(f'<path d="M{x0+bw*n+gap*(n-1)-8} 140 V180 H{x0+24} V140" fill="none" stroke="var(--accent)" stroke-width="1.4" stroke-dasharray="4 4"/>')
    parts.append(f'<text x="{W/2}" y="202" text-anchor="middle" font-family="ui-monospace,Consolas,monospace" font-size="12" fill="var(--ink-3)">{esc(d["loop_back"])}</text>')
    parts.append(f'<text x="{W/2}" y="232" text-anchor="middle" font-family="system-ui,Malgun Gothic,sans-serif" font-size="13.5" fill="var(--ink-2)">{esc(d["loop_note"])}</text>')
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


def redrawn(spec, cap, code):
    return (f'<div class="chartwrap">{scene(spec, "A2UI vs OpenUI diagram")}'
            f'<p class="chartcap">{cap} {RESUF[code]}</p></div>')


SPECS = {
    "problem": {"items": [
        {"k": "phone", "head": "서울 → 부산 · 금요일", "lines": ["10:00   KTX 101", "10:30   KTX 103", "11:00   KTX 105", "인원 2   −  +"], "btn": "예매"},
        {"k": "code", "head": "A2UI 1.0 형식 예시 — updateComponents", "lines": [
            '{"version": "1.0", "updateComponents": { "components": [',
            '  { "id": "times", "component": "ChoicePicker", … },',
            '  { "id": "people", "component": "TextField", "label": "인원" },',
            '  { "id": "book", "component": "Button", "child": "book_label",',
            '    "action": { "event": { "name": "book" } } } ]}}'],
         "hl": [3]},
    ]},
    "menu": {"items": [
        {"k": "chips", "items": ["메뉴판 — 쓸 수 있는 부품 목록", "카드", "버튼", "입력칸"]},
        {"k": "code", "head": "실제 메뉴판 · A2UI 기본 카탈로그 catalog.json 요약", "lines": [
            "Card:      { required: [component, child] },",
            "Button:    { required: [component, child, action] },",
            "TextField: { required: [component, label, value] },",
            "그 밖의 기본 부품 18개: Image · Row · Column · List · ChoicePicker …"]},
    ]},
    "order-sheet": {"items": [
        {"k": "panel", "head": "주문서 · AI가 쓸 것", "lines": ["① 시간표 카드", "② 인원 칸", "③ 예매 버튼"]},
        {"k": "code", "head": "실제 주문서 · A2UI 1.0 updateComponents (일부 예시)", "lines": [
            '{"version": "1.0", "updateComponents": { "components": [',
            '  { "id": "times", "component": "ChoicePicker", … },',
            '  { "id": "people", "component": "TextField", … },',
            '  { "id": "book", "component": "Button", … } ]}}']},
    ]},
    "filter": {"items": [
        {"k": "panel", "head": "메뉴에 없으면?", "lines": ["메뉴판에 없는 부품(3D 지도)을 달라고 하면 —", "개발 도구: 메뉴판에 있나? → 없다 → 버린다"]},
        {"k": "code", "head": "실제 문서 — OpenUI 문법 명세 · A2UI 개념", "lines": [
            "OpenUI 오류 표:",
            '  unknown-component "Component not in the library"',
            '  → "Component dropped"',
            "A2UI:",
            '"Validates that each component exists in the catalog"']},
    ]},
    "loop": {"items": [
        {"k": "phone", "head": "서울 → 부산 · 좌석 선택", "lines": ["10:00   KTX 101", "10:30   KTX 103  ✓", "11:00   KTX 105", "인원 2"], "btn": "예매"},
        {"k": "code", "head": "AI의 새 주문서 · A2UI 1.0 updateComponents", "lines": [
            '{ "version": "1.0", "updateComponents": { "components": [',
            '  { "id": "seats", "component": "List", … },',
            '  { "id": "ok", "component": "Button", … } ]}}']},
        {"k": "chips", "items": ["선택 뒤의 화면", "AI 주문서 → 앱이 그림 → 선택값이 AI로"]},
    ]},
    "two-projects": {"items": [
        {"k": "two",
         "l": {"head": "A2UI", "sub": "구글 · 2025-12-15", "lines": ["“Introducing A2UI: agent-driven interfaces”", "정식 JSON 양식 메시지"]},
         "r": {"head": "OpenUI", "sub": "Thesys", "lines": ["“The Open Standard for Generative UI”", "한 줄 메모(DSL) 문법"]}},
        {"k": "chips", "items": ["정식 양식", "한 줄 메모"]},
    ]},
    "trending": {"items": [
        {"k": "label", "t": "github.com/trending · 주간 (This week) · 2026-12-10 기준"},
        {"k": "h", "lines": ["일주일 새 별 +6,157   누적 22,305"], "size": 30},
        {"k": "panel", "head": "Trending", "lines": [
            "Repositories · Spoken Language: Any · Language: Any · Date range: This week",
            "thesysdev / openui — The Open Standard for Generative UI"]},
    ]},
    "a2ui-json": {"items": [
        {"k": "label", "t": "A2UI · JSON — 주문서를 하나하나 적는다"},
        {"k": "code", "lines": [
            "{", '  "id": "book_btn",', '  "component": "Button",', '  "child": "book_label",',
            '  "action": { … }', "},", "{", '  "id": "book_label",', '  "component": "Text",',
            '  "text": "예매"', "}"], "hl": [1, 2]},
    ]},
    "openui-lang": {"items": [
        {"k": "label", "t": "OpenUI · 메모 한 줄"},
        {"k": "two",
         "l": {"head": "A2UI · JSON", "lines": ["id / component / child / action / text", "줄줄이 적는다 (10줄 이상)"]},
         "r": {"head": "OpenUI · 메모", "lines": ['Button("예매", …)', "한 줄이면 끝"]}},
        {"k": "p", "size": 17, "lines": ["동작(action) 부분은 둘 다 …로 줄임 · 형식: a2ui.org 기본 카탈로그 · openui.com 문법"]},
    ]},
    "express": {"items": [
        {"k": "label", "t": "Google Developers Blog · 2026-10-27 · Vishal Mohta, Google A2UI Team"},
        {"k": "h", "lines": ["Fast, reliable A2UI,", "with swappable inference formats"], "size": 32},
        {"k": "code", "head": "EXPRESS 메모", "lines": [
            "root = Column([", '  Text("Bramble Air"),', "  Card([], Block([",
            '    Button("SFO → JFK", Action({ … }))', "  ])),", "])"]},
    ]},
    "express-flow": {"items": [
        {"k": "two",
         "l": {"head": "Express 메모", "lines": ["ok = Button(…)"]},
         "r": {"head": "정식 주문서 · A2UI JSON", "lines": ['{ "component": "Button", … }']}},
        {"k": "chips", "items": ["개발 도구가 옮겨 적기", "AI 메시지 → 표준 A2UI"]},
    ]},
    "interop": {"items": [
        {"k": "label", "t": "Google Cloud (2026) · 공식 예시"},
        {"k": "panel", "head": "다른 식당도 읽는다", "lines": ["Gemini Enterprise 관리자에 등록 · A2A 연결", "CopilotKit 앱 · 다른 회사 에이전트도 같은 주문서를 읽는다"]},
        {"k": "chips", "items": ["A2UI", "OpenUI", "CopilotKit", "Gemini Enterprise"]},
    ]},
    "openui-app": {"items": [
        {"k": "two",
         "l": {"head": "React 부품 묶음", "lines": ["npm install @openuidev/react-lang @openuidev/react-ui", "채팅 화면·레이아웃 두 패키지", "React 앱 안에 빨리 붙이기"]},
         "r": {"head": "채팅 화면", "lines": ['Button("예매", …) → React 컴포넌트', "OpenUI 메모를 그대로 해석"]}},
        {"k": "label", "t": "실제 설치 — OpenUI README"},
    ]},
    "decision": {"items": [
        {"k": "label", "t": "고르는 기준"},
        {"k": "two",
         "l": {"head": "A2UI", "lines": ["여러 회사 에이전트·앱과 화면을 주고받을 때", '{ "version": "1.0", updateComponents: … }']},
         "r": {"head": "OpenUI", "lines": ["React로 만드는 내 앱에 채팅 화면을 빨리 붙일 때", "npx @openuidev/cli@latest create"]}},
    ]},
    "end-card": {"items": [
        {"k": "endterm", "t1": "$ solostack --next", "t2": "✓ 다음 실험 대기 중"},
    ]},
}

# =============================== CONTENT ====================================
CONFIG = {
    "ko": {
        "lang": "ko", "name": "한국어", "home": "../", "prefix": "../",
        "title": "AI가 글 대신 화면으로 답하는 법 — A2UI vs OpenUI 해부",
        "desc": "Solostack의 2분 57초 세로 쇼츠 해부: 구글 A2UI와 Thesys OpenUI가 챗봇 답을 화면으로 보내는 구조(메뉴판·주문서), JSON vs 한줄 문법, 토큰 1,362 vs 2,823 비교, 고르는 기준.",
        "topbar": "영상 해부 노트 / 2026.12.18",
        "kicker": "쇼츠 해부 · A2UI · OpenUI · Generative UI",
        "h1": "글로 되묻지 말고<br><em>화면으로</em> 답하게<br>하는 법",
        "lede": "Solostack이 2026년 12월 13일 올린 2분 57초 세로 쇼츠입니다. 챗봇이 “몇 시요? 몇 명이요?”라고 글로 되묻는 대신 시간표·인원 칸·예매 버튼이 달린 화면으로 답하게 하는 두 방법 — 구글의 <b>A2UI</b>와 Thesys의 <b>OpenUI</b> — 를 식당 주문서에 빗대어 정리합니다.",
        "meta": [
            ("원본", "Solostack<br>「AI가 글 대신 화면으로 답하는 법, A2UI vs OpenUI」 (Shorts)"),
            ("공개", "2026.12.13 · 조회 7,872 (캡처 시점)"),
            ("영상", "2:57 (176.7초) · 1080×1920 30fps · 세로 9:16"),
            ("한 줄 요약", "앱이 정한 부품 목록 + AI의 주문서 → 앱이 그리는 화면"),
        ],
        "toc": ["한눈에", "글 대신 화면으로", "식당 비유: 메뉴판·주문서·필터", "왕복하는 화면", "A2UI vs OpenUI", "문법과 토큰", "남은 차이와 고르는 기준", "제작 방식·출처"],
        "kpis": [("2:57", "영상 길이 (176.7초)"), ("1,362 vs 2,823", "화면 하나당 토큰 (OpenUI 팀 자체 측정)"), ("+6,157", "OpenUI 일주일 별 (누적 22,305)"), ("20샷", "rea-video 자동 분해")],
        "s1_title": "한눈에",
        "s1_p": [
            "영상의 주장은 이렇습니다. 챗봇이 답할 때 “몇 시요? 몇 명이요?”처럼 글로 되묻는 대신, <b>시간표·인원 칸·예매 버튼이 달린 화면</b>으로 바로 답하게 할 수 있고, 이때 AI가 화면 코드를 직접 짜서 보내는 것이 아니라 <b>앱이 미리 정해 둔 부품 목록(메뉴판)</b>에서 골라 <b>주문서</b>만 쓴다는 것. 화면은 앱이 자기 부품으로 그리고, 버튼으로 고른 값은 다시 AI에게 돌아가 다음 화면의 주문서가 됩니다.",
            "그 주문서를 쓰는 방법이 두 가지입니다. 구글의 <b>A2UI</b>는 표준 JSON 메시지로 쓰고(10월 27일 공개한 짧은 문법 <b>Express</b>가 지금 개발 도구 기본 형식), Thesys의 <b>OpenUI</b>는 한 줄에 부품 하나를 적는 <b>OpenUI Lang</b>을 앱이 그대로 읽습니다. 영상은 깃허브 트렌딩 1위, 토큰 수 비교, 호환성, 설치 명령까지 짚으며 둘을 고르는 기준을 제시합니다.",
        ],
        "s1_claims_title": "영상이 주장하는 것 · 확인 방법",
        "s1_claims": table(
            ["주장", "영상에서 확인되는 근거", "이 페이지의 태도"],
            [["글 대신 화면으로 답한다", "0:00–0:11 휴대폰 목업 — 서울→부산 시간표, 인원 칸, 예매 버튼", "화면 인용"],
             ["AI는 코드가 아니라 주문서만 쓴다", "0:14–0:44 메뉴판·주문서 카드 + A2UI 1.0 updateComponents 예시", "나레이션·화면 인용"],
             ["메뉴에 없는 부품은 걸러진다", "0:52 메뉴에 없으면? 카드 — OpenUI 문서 “Component dropped”", "화면 인용"],
             ["A2UI = JSON / OpenUI = 한 줄 메모", "1:12–1:40 정식 양식 vs 한 줄 메모 — 코드 카드", "화면 인용"],
             ["OpenUI 깃허브 주간 1위", "1:17–1:20 Trending 카드: 2026-12-10 기준 +6,157 · 누적 22,305", "화면 인용"],
             ["토큰 1,362 vs 2,823", "1:44–1:54 OUTPUT 막대 — OpenUI 팀 자체 측정, 화면 46개·모델 6개", "자체 측정 수치로 표시"],
             ["구글도 Express 공개 (2026-10-27)", "1:55–2:10 blog.google 카드 — Fast, reliable A2UI…", "화면 인용"],
             ["호환: CopilotKit 1.0 · Gemini Enterprise 0.8·0.9", "2:20–2:31 다른 식당도 읽는다 일러스트 + 문서 카드", "화면 인용"],
             ["두 짧은 문법의 동일 조건 비교는 아직 없음", "설명란 명시", "그대로 표시"]]
        ),
        "s2_title": "글 대신 화면으로: 기차표 예매 목업",
        "s2_p": [
            "도입부는 챗봇이 기차표를 알아봐 달라는 질문에 글로만 되묻는 장면과, 같은 질문에 화면으로 답하는 장면을 비교합니다. 오른쪽 검은 패널에는 “실제로는 챗봇이 받는 메시지”라는 제목으로 A2UI 1.0 형식 예시가 놓입니다: <code>ChoicePicker</code>(시간표), <code>TextField</code>(인원), <code>Button</code>(예매)가 배열로 나열됩니다.",
            "핵심 구분은 “AI가 화면 코드를 직접 짜서 보내는 걸까요?” → “아니고”로 시작합니다. AI가 보내는 것은 실행 코드가 아니라 <b>어떤 부품을 어디에 놓을지 적은 주문서</b>이고, 화면은 앱이 그립니다.",
        ],
        "s2_fig_cap": "<b>0:08</b> 휴대폰 목업(서울→부산, 10:00·10:30·11:00, 인원 2, 예매 버튼)과 오른쪽 A2UI 1.0 형식 예시 패널. 하단 자막 상자는 도판에 넣지 않았습니다.",
        # 03
        "s3_title": "식당 비유: 메뉴판 · 주문서 · 필터",
        "s3_p": [
            "앱은 먼저 <b>메뉴판</b>을 정해 둡니다. 카드·버튼·입력 칸처럼 쓸 수 있는 부품 목록이고, 화면 아래 A2UI 기본 카탈로그 예시(<code>Card</code>, <code>Button</code>, <code>TextField</code> … 기본 부품 18개)가 붙습니다. 개발 도구가 이 목록을 AI 지시문에 미리 넣어 줍니다.",
            "AI는 그 목록에서 골라 <b>주문서</b>만 씁니다. 기차표라면 “시간표 카드 하나, 그 밑에 인원 칸, 맨 아래 예매 버튼” 식입니다. 예전 챗봇의 버튼은 만든 사람이 미리 정해 둔 하나였지만, 여기서는 질문마다 AI가 부품과 배치를 그때그때 고릅니다. AI가 메뉴에 없는 부품을 적으면 개발 도구가 걸러 내 앱에 그리지 않습니다.",
        ],
        "s3_fig1_cap": "<b>0:22</b> 메뉴판 카드(카드·버튼·입력칸)와 아래 A2UI 기본 카탈로그 catalog.json 요약.",
        "s3_fig2_cap": "<b>0:28</b> AI는 주문서만 쓴다 — 주문서 메모와 A2UI 1.0 updateComponents 예시.",
        "s3_fig3_cap": "<b>0:52</b> 메뉴에 없으면? — 목록에 없는 부품은 버려진다(OpenUI 문서의 Component dropped / validates that each component exists in the catalog 인용).",
        # 04
        "s4_title": "왕복하는 화면: 버튼 → 값 → 다음 주문서",
        "s4_p": [
            "예매 버튼을 누르면 고른 시간(10:30)과 인원(2)이 다시 AI에게 넘어가고, AI는 그 값을 보고 다음 화면의 주문서를 씁니다. 기차표라면 좌석 고르는 화면(좌석 표 · 확인 버튼)이 됩니다. 실제로 표를 사는 일은 앱에 연결해 둔 예매 서비스가 합니다.",
            "즉 화면은 한 번 그리고 끝나는 카드가 아니라 <b>주문서 → 화면 → 선택값 → AI → 새 주문서</b>의 왕복입니다. AI는 “어떤 부품을 어디에 놓을지”만 정하고, 실행·결제·발권은 앱과 그 뒤의 서비스가 맡습니다.",
        ],
        "s4_diag_cap": "왕복 구조를 다시 그린 도식 — AI가 주문서를 쓰면 앱이 화면을 그리고, 선택값이 AI에게 돌아가 새 주문서가 됩니다. 결제·발권은 앱의 서비스가 합니다.",
        "s4_diag_aria": "4단계 왕복 도식: AI 주문서 → 앱이 화면을 그림 → 사용자가 선택 → 선택값이 AI로 돌아가 새 주문서",
        "loop_nodes": [["주문서", "AI가 부품·배치만 지정"], ["화면", "앱이 자기 부품으로 그림"], ["선택", "시간·인원·버튼 누름"], ["새 주문서", "AI가 다음 화면을 씀"]],
        "loop_back": "선택값이 다시 AI에게 → 다음 화면 주문서",
        "loop_note": "실제 결제·발권은 앱에 연결된 서비스가 처리",
        "s4_fig_cap": "<b>1:04</b> 선택 뒤의 화면 — 왼쪽 좌석/확인 화면, 오른쪽 AI의 새 주문서(A2UI 1.0 updateComponents: seats · ok).",
        # 05
        "s5_title": "두 오픈소스: 구글 A2UI vs Thesys OpenUI",
        "s5_p": [
            "영상이 비교하는 두 프로젝트는 구글의 <b>A2UI</b>(2025년 12월 15일 소개 글, 화면 인용)와 Thesys의 <b>OpenUI</b>(“The Open Standard for Generative UI”, GitHub 주간 트렌딩 1위)입니다. OpenUI는 2026년 12월 10일 기준 주간 트렌딩에서 1위였고, 화면 카운터는 일주일 새 별 <b>+6,157</b>(누적 <b>22,305</b>)까지 올라갑니다.",
            "영상 설명란은 “AI가 쓰는 문법이 둘은 다르다 — A2UI는 원래 표준 JSON, OpenUI는 한 줄 메모”로 요약합니다.",
        ],
        "s5_fig1_cap": "<b>1:12</b> 정식 양식 vs 한 줄 메모 — 왼쪽 A2UI 소개 글(2025-12-15), 오른쪽 OpenUI README.",
        "s5_fig2_cap": "<b>1:19</b> Trending 카드 — github.com/trending 주간 · 2026-12-10 기준, 일주일 새 별 +6,157 · 누적 22,305 (화면 카운터 애니메이션의 최종값).",
        # 06
        "s6_title": "문법과 토큰: JSON vs 한 줄 메모",
        "s6_p": [
            "A2UI 주문서는 표준 JSON입니다. 버튼 하나를 적어도 <code>id</code>, <code>component</code>, <code>child</code>, <code>action</code>, 그리고 라벨용 <code>Text</code> 노드까지 칸 이름을 하나하나 붙입니다. OpenUI는 <code>Button(\"예매\", …)</code>처럼 한 줄에 부품 하나를 적고, 앱이 그 메모를 그대로 읽습니다.",
            "짧은 게 중요한 이유는 AI가 답을 조금씩 이어서 쓰기 때문입니다. 같은 AI라면 쓸 것이 적을수록 화면이 빨리 완성되고, 쓴 만큼 비용을 내는 경우 비용도 줄어듭니다. 영상은 OpenUI 팀 자체 측정(화면 46개·모델 6개)으로 화면 하나당 평균 토큰이 <b>OpenUI 1,362 · A2UI 0.9 JSON 2,823</b>(2.1배)이라고 소개합니다.",
            "그런데 구글도 2026년 10월 27일 <b>Express</b> 문법을 내놨고, 지금은 개발 도구 기본이 Express입니다. AI가 메모를 쓰면 개발 도구가 그것을 표준 JSON 주문서로 옮겨 적어 앱에 보냅니다. 설명란에 따르면 구글 자체 평가로는 Express가 JSON을 바로 쓸 때보다 토큰이 최대 약 3분의 1이며, <b>두 짧은 문법을 같은 조건에서 잰 결과는 아직 없습니다</b>.",
        ],
        "s6_fig1_cap": "<b>1:28</b> A2UI·JSON — id·component·child·action·text를 하나하나 적는 주문서.",
        "s6_fig2_cap": "<b>1:37</b> OpenUI·메모 — Button(\"예매\", …) 한 줄. 아래 각주는 “동작(action) 부분은 둘 다 …로 줄임, 형식: a2ui.org 기본 카탈로그 · openui.com 문법”.",
        "s6_chart_cap": "영상 1:44–1:47의 비교를 다시 그린 것 — 화면 하나에 AI가 써 낸 토큰 평균(OUTPUT). OpenUI 팀 자체 측정, 화면 46개·모델 6개, A2UI는 0.9 JSON 기준.",
        "s6_chart_aria": "화면 하나당 토큰 막대 비교: OpenUI 1,362토큰, A2UI 0.9 JSON 2,823토큰(2.1배)",
        "tok_sub": "OUTPUT tokens per screen · OpenUI team's own benchmark",
        "tok_note": "OpenUI team's own test · 46 screen requests · 6 models · A2UI measured as 0.9 JSON",
        "s6_fig3_cap": "<b>1:47</b> 결과 화면 — OpenUI 1,362 vs A2UI 2,823(↑2.1×), “메모 주문서가 절반 길이”.",
        "s6_fig4_cap": "<b>2:02</b> 구글도 메모식으로 — blog.google “Fast, reliable A2UI, with swappable inference formats” (2026-10-27).",
        "s6_fig5_cap": "<b>2:14</b> Express 메모 → 개발 도구가 표준 JSON으로 옮겨 적기 → A2UI JSON.",
        "s6_note": "<b>비교의 한계:</b> 1,362 vs 2,823은 OpenUI 팀이 자기 벤치마크에서 잰 값(openui.com/benchmarks)이고, A2UI 쪽은 Express가 아닌 0.9 JSON 기준입니다. Express와 OpenUI Lang을 같은 조건에서 비교한 수치는 영상 설명란도 “아직 없다”고 적고 있습니다.",
        # 07
        "s7_title": "남은 차이와 고르는 기준",
        "s7_p": [
            "둘 다 짧게 쓸 수 있게 된 뒤 남은 차이는 <b>구글이 굳이 표준 JSON으로 옮겨 적는 이유</b>입니다. 정식 주문서는 버전과 메뉴판(카탈로그)만 맞으면 <b>다른 회사 앱도 읽습니다</b>. 화면에 CopilotKit은 A2UI 1.0을, Gemini Enterprise는 0.8·0.9를 지원한다고 나오며(A2A 연결·관리자 등록 필요), 관리자가 등록한 회사 AI 에이전트가 화면으로 답할 수 있다고 설명합니다.",
            "반대로 OpenUI는 앱이 자기 메모를 그대로 읽는 대신 <b>React용 부품 묶음과 채팅 화면</b>을 함께 줍니다. <code>npx @openuidev/cli@latest create</code> 한 줄이면 채팅 화면이 달린 새 Next.js 앱이 생기고, 설치 패키지는 <code>@openuidev/react-lang</code>·<code>@openuidev/react-ui</code>입니다(화면 인용).",
        ],
        "s7_tbl": table(["상황", "고르는 쪽", "이유 (영상 설명)"],
            [["여러 회사의 AI 에이전트·앱이 화면을 주고받아야 한다", "A2UI", "표준 JSON 주문서 — 버전·카탈로그가 맞으면 다른 앱도 읽음 (CopilotKit 1.0, Gemini Enterprise 0.8·0.9)"],
             ["React로 만드는 내 앱에 채팅 화면을 빨리 붙인다", "OpenUI", "메모를 앱이 바로 읽고, React 부품 묶음 + 채팅 화면 + CLI로 새 Next.js 앱 생성"],
             ["어느 쪽이 토큰을 더 아끼나", "판단 보류", "OpenUI 1,362 vs A2UI 0.9 JSON 2,823(OpenUI 팀 자체 측정). Express와 동일 조건 비교는 아직 없음"]]),
        "s7_fig1_cap": "<b>2:26</b> 다른 식당도 읽는다 — Gemini Enterprise 관리자 등록·A2A 연결, CopilotKit 카드와 함께 나오는 장면.",
        "s7_fig2_cap": "<b>2:36</b> OpenUI는 메모 그대로 — React 부품 묶음·채팅 화면과 README 설치 명령(npm install @openuidev/react-lang @openuidev/react-ui).",
        "s7_fig3_cap": "<b>2:50</b> 고르는 기준 — A2UI(여러 회사 에이전트·앱과 화면 주고받기) vs OpenUI(React 내 앱에 채팅 화면 빨리 붙이기).",
        # 08
        "s8_title": "제작 방식·출처",
        "s8_p": [
            "영상은 9:16 한 화면 전체를 카드처럼 씁니다. 위에 작은 주제 라벨과 큰 헤드라인(핵심 단어는 노란 형광펜), 가운데 흰 카드/검은 코드 카드/아이소메트릭 식당 일러스트, 맨 아래 검은 알약 모양 자막이 놓입니다. 일러스트 장면(식당 카운터, 로봇 점원, 집·간판)은 설명용 그림이고, 실제 제품 화면은 기차표 목업·GitHub Trending·blog.google 카드 등에 인용 형태로 들어갑니다.",
            "영상 설명란은 내용을 “식당 주문서에 빗대어 정리”라고 소개하고, 출처로 A2UI 소개·Express 글, a2ui.org 문서, OpenUI GitHub·문서·벤치마크, GitHub Trending(주간), CopilotKit 블로그를 나열합니다. 마지막에는 터미널 창 모양의 <code>solostack --next</code> 엔드카드가 나옵니다.",
        ],
        "s8_end_cap": "<b>2:54</b> 엔드카드 — 터미널 모양: “$ solostack --next / ✓ 다음 실험 대기 중”.",
        "s8_metrics_title": "rea-video 자동 분해 결과",
        "s8_metrics": table(["항목", "값"],
            [["길이 · 해상도 · fps", "176.68초 · 1080×1920 · 30fps (9:16)"],
             ["샷 수", "20개"],
             ["자동 추정 제작 방식", "코드/템플릿 99% · CG/3D 1% — 신뢰도 0.716 (픽셀 통계만 사용, VLM 미사용)"],
             ["실제 소재", "UI 스크린샷 43.7초 · 화면 녹화 41.4초 (자동 추정)"],
             ["오버레이 검출", "자막 · 텍스트 라벨 · 정적 그래픽"],
             ["오디오", "라우드니스 -19.2 dBFS · 피크 -1.3 dBFS · 음성 46% 구간(피치 약 111.9Hz, 남성 쪽, TTS 추정 미확정)"],
             ["음악·효과음", "117.5 BPM · F장조(신뢰도 0.853) · 47% 구간(2.5–168.5초) · 스톡 라이브러리 추정 · SFX 후보 35개(모두 미확정) · 컷-비트 일치 16%(우연 13%)"]]),
        "s8_sources": [
            "원본 영상: <a href='https://www.youtube.com/shorts/RxOM2VisHJU' target='_blank' rel='noopener'>https://www.youtube.com/shorts/RxOM2VisHJU</a> — Solostack, 2026.12.13 공개, 176.7초.",
            "영상 설명에 적힌 출처: A2UI 소개(developers.googleblog.com/en/introducing-a2ui-an-open-project-for-agent-driven-interfaces/) · A2UI Express(developers.googleblog.com/en/fast-reliable-a2ui/) · A2UI 문서(a2ui.org/concepts/overview/ 외) · OpenUI(github.com/thesysdev/openui, openui.com/docs) · OpenUI 벤치마크(openui.com/benchmarks) · GitHub Trending 주간 · CopilotKit A2UI 1.0 글.",
            "이 페이지는 공부 목적의 비공식 해부이며 구글·Thesys·Solostack과 무관합니다. 토큰 수치는 OpenUI 팀 자체 측정(화면 46개·모델 6개, A2UI는 0.9 JSON)이고, 별 수·지원 버전·명령은 영상 화면 인용이며 이 페이지가 독립 검증하지 않았습니다.",
            "화면은 원본 영상의 카드·도식·인용 화면을 사진이나 인물 없이 SVG로 다시 그린 것입니다(초상권). 원본 mp4는 이 사이트에 호스팅하지 않으며, 권리자의 요청이 있으면 게시를 중단하겠습니다.",
        ],
        "footer_left": "원본 영상: <a href='https://www.youtube.com/shorts/RxOM2VisHJU' target='_blank' rel='noopener'>Solostack</a><br>영상 해부: rea-video · 정리: dogebi",
        "footer_right": "수치는 영상 화면 표시 인용이며 독립 검증하지 않았습니다.<br>2026.12.18 · 스냅샷",
    },
    "en": {
        "lang": "en", "name": "English", "home": "../", "prefix": "../",
        "title": "Teaching an AI to answer with a screen instead of text — A2UI vs OpenUI",
        "desc": "Teardown of Solostack's 2:57 vertical Short on how chatbots answer with UI instead of prose: Google A2UI vs Thesys OpenUI, the menu/order-sheet model, JSON vs one-line memo, 1,362 vs 2,823 tokens, and how to choose.",
        "topbar": "Video teardown note / 2026.12.18",
        "kicker": "Short teardown · A2UI · OpenUI · Generative UI",
        "h1": "Answer with a screen,<br>not another<br><em>question</em>",
        "lede": "A 2:57 vertical Short published by Solostack on 13 December 2026. It explains how a chatbot can answer with a timetable, a headcount field and a booking button instead of asking “what time? how many?” in text — using two approaches, Google's <b>A2UI</b> and Thesys's <b>OpenUI</b>, framed through a restaurant order-sheet analogy.",
        "meta": [
            ("Source", "Solostack<br>“AI가 글 대신 화면으로 답하는 법, A2UI vs OpenUI” (Shorts)"),
            ("Published", "2026.12.13 · 7,872 views (at capture)"),
            ("Video", "2:57 (176.7 s) · 1080×1920 30 fps · vertical 9:16"),
            ("In one line", "App-defined parts list + the AI's order sheet → a screen the app draws"),
        ],
        "toc": ["At a glance", "Answer with a screen", "Restaurant analogy: menu, order sheet, filter", "The round-trip screen", "A2UI vs OpenUI", "Syntax and tokens", "What remains, and how to choose", "Production & sources"],
        "kpis": [("2:57", "Runtime (176.7 s)"), ("1,362 vs 2,823", "Tokens per screen (OpenUI team's own test)"), ("+6,157", "OpenUI stars this week (22,305 total)"), ("20 shots", "rea-video automatic breakdown")],
        "s1_title": "At a glance",
        "s1_p": [
            "The video's claim: instead of replying “what time? how many?” in text, a chatbot can answer with <b>a screen carrying a timetable, a headcount field and a booking button</b>. The AI does not write the screen code; the app pre-defines a <b>parts list (menu)</b>, the AI picks from it and writes only an <b>order sheet</b>, and the app draws the screen with its own components. Values chosen through the UI go back to the AI, which writes the next screen's order sheet.",
            "There are two ways to write that order sheet. Google's <b>A2UI</b> uses standard JSON messages (with <b>Express</b>, a short syntax published on 27 October, now the default format the SDK asks the AI to write), while Thesys's <b>OpenUI</b> uses <b>OpenUI Lang</b> — one component per line, read by the app directly. The video covers GitHub trending, a token comparison, compatibility and install commands, then gives a rule for choosing.",
        ],
        "s1_claims_title": "What the video claims · how this page treats it",
        "s1_claims": table(
            ["Claim", "Evidence in the video", "How this page treats it"],
            [["Answers with a screen, not text", "0:00–0:11 phone mock — Seoul→Busan timetable, headcount field, booking button", "Quoted from screen"],
             ["The AI writes only an order sheet", "0:14–0:44 menu and order-sheet cards + A2UI 1.0 updateComponents example", "Narration + screen quote"],
             ["Parts not on the menu are dropped", "0:52 “what if it's not on the menu?” card — OpenUI docs “Component dropped”", "Quoted from screen"],
             ["A2UI = JSON / OpenUI = one-line memo", "1:12–1:40 formal format vs one-line memo — code cards", "Quoted from screen"],
             ["OpenUI is #1 on GitHub weekly trending", "1:17–1:20 Trending card: 2026-12-10, +6,157 this week · 22,305 total", "Quoted from screen"],
             ["1,362 vs 2,823 tokens", "1:44–1:54 OUTPUT bars — OpenUI team's own test, 46 screens · 6 models", "Labelled as vendor-run benchmark"],
             ["Google also shipped Express (2026-10-27)", "1:55–2:10 blog.google card — Fast, reliable A2UI…", "Quoted from screen"],
             ["Compatibility: CopilotKit 1.0 · Gemini Enterprise 0.8·0.9", "2:20–2:31 “other restaurants can read it” illustration + docs card", "Quoted from screen"],
             ["No equal-condition comparison of the two short syntaxes yet", "Stated in the description", "Shown as-is"]]
        ),
        "s2_title": "Answer with a screen: the train-ticket mock",
        "s2_p": [
            "The opening contrasts a bot that answers a train-ticket question with more text against one that answers with a screen. The black panel on the right, headed “what the chatbot actually receives”, shows an A2UI 1.0 example: a <code>ChoicePicker</code> (times), a <code>TextField</code> (people) and a <code>Button</code> (book) in an array.",
            "The key question is “does the AI write the screen code and send it?” — “no”. What the AI sends is not runnable code but an <b>order sheet saying which parts go where</b>; the app renders it.",
        ],
        "s2_fig_cap": "<b>0:08</b> The phone mock (Seoul→Busan, 10:00·10:30·11:00, 2 people, booking button) and the A2UI 1.0 message panel. The bottom caption box is omitted from the drawing.",
        "s3_title": "The restaurant analogy: menu, order sheet, filter",
        "s3_p": [
            "The app defines the <b>menu</b> first: the parts it can show — cards, buttons, input fields. A card at the bottom shows the A2UI base catalog example (<code>Card</code>, <code>Button</code>, <code>TextField</code> … 18 base parts). The developer tool puts this list into the AI's instructions up front.",
            "The AI picks from that list and writes only the <b>order sheet</b>: for a train ticket, a timetable card, a headcount field under it, a booking button at the bottom. Old chatbots had buttons too, but those were fixed in advance by the developer; here the AI chooses which parts go where for each question. If it writes a part that is not on the menu, the developer tool filters it out so nothing unknown reaches the screen.",
        ],
        "s3_fig1_cap": "<b>0:22</b> The menu card (card · button · input) with the A2UI base catalog catalog.json summary below.",
        "s3_fig2_cap": "<b>0:28</b> The AI writes only the order sheet — the notepad and an A2UI 1.0 updateComponents example.",
        "s3_fig3_cap": "<b>0:52</b> “What if it's not on the menu?” — unknown parts are dropped (quotes OpenUI documentation: Component dropped / validates that each component exists in the catalog).",
        "s4_title": "The round-trip screen: button → value → next order sheet",
        "s4_p": [
            "Press book and the chosen time (10:30) and headcount (2) go back to the AI, which writes the next screen's order sheet — for a train ticket, a seat-picking screen (seat table · confirm button). The actual purchase is done by the booking service wired into the app.",
            "So the screen is not a one-shot card but a loop: <b>order sheet → screen → chosen values → AI → new order sheet</b>. The AI only decides which parts go where; execution, payment and ticketing belong to the app and its back-end service.",
        ],
        "s4_diag_cap": "The loop redrawn — the AI writes an order sheet, the app renders it, the chosen values return to the AI for the next order sheet. Payment stays with the app's service.",
        "s4_diag_aria": "Four-step loop diagram: order sheet from the AI, app renders screen, user picks, values return to the AI for a new order sheet",
        "loop_nodes": [["Order sheet", "AI picks parts and layout"], ["Screen", "app renders its own parts"], ["Selection", "time, people, button press"], ["New sheet", "AI writes the next screen"]],
        "loop_back": "chosen values return to the AI → next order sheet",
        "loop_note": "Real payment and ticketing are handled by the app's connected service",
        "s4_fig_cap": "<b>1:04</b> The screen after selection — seat/confirm screen on the left, the AI's new A2UI 1.0 updateComponents sheet (seats · ok) on the right.",
        "s5_title": "Two open projects: Google A2UI vs Thesys OpenUI",
        "s5_p": [
            "The two projects compared are Google's <b>A2UI</b> (introduced 15 December 2025 per the quoted post) and Thesys's <b>OpenUI</b> (“The Open Standard for Generative UI”, #1 on GitHub weekly trending). On the 10 December 2026 weekly trending list OpenUI sits first, and the on-screen counter climbs to <b>+6,157</b> stars this week (<b>22,305</b> total).",
            "The description summarises the split: “the two use different syntaxes for the AI — A2UI started with standard JSON, OpenUI with a one-line memo.”",
        ],
        "s5_fig1_cap": "<b>1:12</b> Formal format vs one-line memo — the A2UI announcement post (2025-12-15) on the left, the OpenUI README on the right.",
        "s5_fig2_cap": "<b>1:19</b> Trending card — github.com/trending weekly · as of 2026-12-10, +6,157 stars this week · 22,305 total (final value of the counter animation).",
        "s6_title": "Syntax and tokens: JSON vs one-line memo",
        "s6_p": [
            "An A2UI order sheet is standard JSON. For a single button it spells out <code>id</code>, <code>component</code>, <code>child</code>, <code>action</code> and a separate <code>Text</code> node for the label. OpenUI writes <code>Button(\"예매\", …)</code> — one line — and the app reads the memo directly.",
            "Short matters because the AI streams its answer piece by piece: with the same model, less to write means the screen completes sooner, and if you pay per token it costs less. The video cites the OpenUI team's own benchmark (46 screens · 6 models): average tokens per screen <b>OpenUI 1,362 · A2UI 0.9 JSON 2,823</b> (2.1×).",
            "But Google shipped its own <b>Express</b> syntax on 27 October 2026, and it is now the default in the SDK: the AI writes the memo, the developer tool rewrites it into a standard JSON order sheet for the app. Per the description, Google's own evaluation puts Express at up to about one-third the tokens of writing JSON directly, and <b>the two short syntaxes have not yet been compared under equal conditions</b>.",
        ],
        "s6_fig1_cap": "<b>1:28</b> A2UI·JSON — an order sheet spelling out id, component, child, action, text.",
        "s6_fig2_cap": "<b>1:37</b> OpenUI·memo — Button(\"예매\", …) in one line. Footnote: both shorten the action block; formats: a2ui.org base catalog · openui.com syntax.",
        "s6_chart_cap": "The 1:44–1:47 comparison redrawn — average tokens the AI writes per screen (OUTPUT). OpenUI team's own test, 46 screens · 6 models, A2UI measured as 0.9 JSON.",
        "s6_chart_aria": "Tokens-per-screen bar chart: OpenUI 1,362 tokens, A2UI 0.9 JSON 2,823 tokens (2.1×)",
        "tok_sub": "OUTPUT tokens per screen · OpenUI team's own benchmark",
        "tok_note": "OpenUI team's own test · 46 screen requests · 6 models · A2UI measured as 0.9 JSON",
        "s6_fig3_cap": "<b>1:47</b> Results — OpenUI 1,362 vs A2UI 2,823 (↑2.1×), “the memo order sheet is half as long”.",
        "s6_fig4_cap": "<b>2:02</b> Google also goes memo-style — blog.google “Fast, reliable A2UI, with swappable inference formats” (2026-10-27).",
        "s6_fig5_cap": "<b>2:14</b> Express memo → the developer tool rewrites it as standard JSON → A2UI JSON.",
        "s6_note": "<b>Limits of the comparison:</b> 1,362 vs 2,823 is the OpenUI team's own benchmark (openui.com/benchmarks), and the A2UI side is 0.9 JSON, not Express. The description itself says no head-to-head of Express vs OpenUI Lang under equal conditions exists yet.",
        "s7_title": "What remains, and how to choose",
        "s7_p": [
            "With both able to write short, what remains is <b>why Google still rewrites to standard JSON</b>: a formal order sheet can be read by <b>other companies' apps</b> as long as version and catalog match. The screen shows CopilotKit supporting A2UI 1.0 and Gemini Enterprise 0.8·0.9 (with an A2A connection and admin registration), letting a company's registered AI agent reply with a screen.",
            "OpenUI, by contrast, has the app read its own memo directly but ships a <b>React component bundle and a chat screen</b>. One command, <code>npx @openuidev/cli@latest create</code>, produces a new Next.js app with a chat screen; the README install shown on screen is <code>@openuidev/react-lang</code> and <code>@openuidev/react-ui</code>.",
        ],
        "s7_tbl": table(["Situation", "Pick", "Why (from the video)"],
            [["AI agents and apps from several companies must exchange screens", "A2UI", "Standard JSON order sheet — any app with matching version and catalog can read it (CopilotKit 1.0, Gemini Enterprise 0.8·0.9)"],
             ["You want a chat screen attached quickly to your own React app", "OpenUI", "The app reads the memo directly; React component bundle + chat screen + CLI-generated Next.js app"],
             ["Which saves more tokens", "Not settled", "OpenUI 1,362 vs A2UI 0.9 JSON 2,823 (OpenUI team's own test). No equal-condition comparison with Express yet"]]),
        "s7_fig1_cap": "<b>2:26</b> “Other restaurants can read it” — the Gemini Enterprise admin/A2A registration and CopilotKit cards.",
        "s7_fig2_cap": "<b>2:36</b> OpenUI reads the memo as-is — React component bundle, chat screen, and the README install (npm install @openuidev/react-lang @openuidev/react-ui).",
        "s7_fig3_cap": "<b>2:50</b> The choosing rule — A2UI (agents and apps across companies exchanging screens) vs OpenUI (attach a chat screen quickly to your React app).",
        "s8_title": "Production & sources",
        "s8_p": [
            "Each 9:16 frame is a card. A small label and a large headline sit at the top (key words highlighted), a white card, black code card or isometric restaurant illustration in the middle, and a black pill caption at the bottom. The illustrated scenes (restaurant counter, robot clerk, houses and signposts) are explanatory drawings; real product screens appear as quoted cards (train-ticket mock, GitHub Trending, blog.google).",
            "The description introduces the video as “organised through a restaurant order-sheet analogy” and lists its sources: A2UI intro and Express posts, a2ui.org docs, OpenUI GitHub and docs, OpenUI benchmarks, GitHub Trending weekly and the CopilotKit blog. The video ends on a terminal-window end card, <code>solostack --next</code>.",
        ],
        "s8_end_cap": "<b>2:54</b> End card — terminal style: “$ solostack --next / ✓ waiting for the next experiment”.",
        "s8_metrics_title": "rea-video automatic breakdown",
        "s8_metrics": table(["Item", "Value"],
            [["Runtime · size · fps", "176.68 s · 1080×1920 · 30 fps (9:16)"],
             ["Shots", "20"],
             ["Auto production guess", "code/template 99% · CG/3D 1% — confidence 0.716 (pixel statistics only, no VLM)"],
             ["Real material", "UI screenshots 43.7 s · screen recordings 41.4 s (auto estimate)"],
             ["Overlay detection", "Subtitles · text labels · static graphics"],
             ["Audio", "loudness -19.2 dBFS · peak -1.3 dBFS · voice 46% of duration (pitch ~111.9 Hz, male-leaning, TTS-leaning, unconfirmed)"],
             ["Music & effects", "117.5 BPM · F major (confidence 0.853) · 47% of duration (2.5–168.5 s) · stock-library leaning · 35 SFX candidates (all unconfirmed) · cuts on beat 16% (chance 13%)"]]),
        "s8_sources": [
            "Original video: <a href='https://www.youtube.com/shorts/RxOM2VisHJU' target='_blank' rel='noopener'>https://www.youtube.com/shorts/RxOM2VisHJU</a> — Solostack, published 2026.12.13, 176.7 s.",
            "Sources listed in the description: A2UI intro (developers.googleblog.com/en/introducing-a2ui-an-open-project-for-agent-driven-interfaces/) · A2UI Express (developers.googleblog.com/en/fast-reliable-a2ui/) · A2UI docs (a2ui.org/concepts/overview/ etc.) · OpenUI (github.com/thesysdev/openui, openui.com/docs) · OpenUI benchmarks (openui.com/benchmarks) · GitHub Trending weekly · CopilotKit A2UI 1.0 post.",
            "This page is an unofficial study teardown, unaffiliated with Google, Thesys or Solostack. Token counts are the OpenUI team's own benchmark (46 screens · 6 models, A2UI as 0.9 JSON); star counts, supported versions and commands are quoted from the video and were not independently verified here.",
            "Every screen is an SVG redraw of the video's cards, diagrams and quoted screens, with no photo or person in it (portrait rights). The original mp4 is not hosted here; the page will be taken down on a rights holder's request.",
        ],
        "footer_left": "Source video: <a href='https://www.youtube.com/shorts/RxOM2VisHJU' target='_blank' rel='noopener'>Solostack</a><br>Teardown: rea-video · Notes: dogebi",
        "footer_right": "Figures are quoted from the video and not independently verified.<br>2026.12.18 · snapshot",
    },
    "zh": {
        "lang": "zh", "name": "中文", "home": "../", "prefix": "../",
        "title": "让 AI 用界面而不是文字回答——A2UI vs OpenUI 拆解",
        "desc": "拆解 Solostack 的 2 分 57 秒竖屏短视频：Google A2UI 与 Thesys OpenUI 如何把聊天回复变成界面（菜单·点单纸）、JSON 对一行备忘录、1,362 对 2,823 token 对比，以及选择标准。",
        "topbar": "视频拆解笔记 / 2026.12.18",
        "kicker": "短视频拆解 · A2UI · OpenUI · Generative UI",
        "h1": "别再用文字追问，<br>让 AI <em>用界面</em><br>回答",
        "lede": "这是 Solostack 于 2026 年 12 月 13 日发布的 2 分 57 秒竖屏短视频。它用餐厅点单纸作比喻，讲清如何让聊天机器人不再用文字反问“几点？几位？”，而是回一张带时刻表、人数输入框和预订按钮的界面——两条路线：Google 的 <b>A2UI</b> 与 Thesys 的 <b>OpenUI</b>。",
        "meta": [
            ("原视频", "Solostack<br>「AI가 글 대신 화면으로 답하는 법, A2UI vs OpenUI」（Shorts）"),
            ("发布", "2026.12.13 · 7,872 次观看（抓取时）"),
            ("视频", "2:57（176.7 秒）· 1080×1920 30fps · 竖屏 9:16"),
            ("一句话", "应用定好的零件菜单 + AI 的点单纸 → 应用自己画的界面"),
        ],
        "toc": ["速览", "用界面回答", "餐厅比喻：菜单、点单纸、过滤", "往返的界面", "A2UI vs OpenUI", "语法与 token", "剩余差异与选择标准", "制作方式与来源"],
        "kpis": [("2:57", "片长（176.7 秒）"), ("1,362 vs 2,823", "每个界面的 token（OpenUI 团队自测）"), ("+6,157", "OpenUI 一周新增 star（累计 22,305）"), ("20 个镜头", "rea-video 自动分解")],
        "s1_title": "速览",
        "s1_p": [
            "视频的主张是：聊天机器人不必用“几点？几位？”这类文字反问，而可以直接用<b>带时刻表、人数输入框和预订按钮的界面</b>回答。AI 不写界面代码，而是从<b>应用预先定好的零件菜单</b>里挑选，只写<b>点单纸</b>；界面由应用用自己的零件绘制。界面里选中的值再回到 AI，成为下一个界面的点单纸。",
            "写点单纸有两套方式。Google 的 <b>A2UI</b> 使用标准 JSON 消息（2026 年 10 月 27 日推出的简短语法 <b>Express</b> 如今是 SDK 里 AI 的默认格式）；Thesys 的 <b>OpenUI</b> 则是每行一个组件的 <b>OpenUI Lang</b>，由应用直接读取。视频还讲了 GitHub 趋势榜、token 对比、兼容性与安装命令，最后给出选择标准。",
        ],
        "s1_claims_title": "视频主张 · 本页处理方式",
        "s1_claims": table(
            ["主张", "片中依据", "本页处理"],
            [["用界面而不是文字回答", "0:00–0:11 手机模型——首尔→釜山时刻表、人数框、预订按钮", "引用画面"],
             ["AI 只写点单纸，不写代码", "0:14–0:44 菜单·点单纸卡片 + A2UI 1.0 updateComponents 示例", "引用旁白与画面"],
             ["菜单里没有的零件会被过滤", "0:52 “不在菜单里呢？”卡片——OpenUI 文档 “Component dropped”", "引用画面"],
             ["A2UI = JSON / OpenUI = 一行备忘录", "1:12–1:40 正式格式 vs 一行备忘录——代码卡", "引用画面"],
             ["OpenUI GitHub 周榜第一", "1:17–1:20 Trending 卡：2026-12-10 基准，一周 +6,157 · 累计 22,305", "引用画面"],
             ["1,362 对 2,823 token", "1:44–1:54 OUTPUT 柱——OpenUI 团队自测，46 个界面·6 个模型", "标注为厂商自测"],
             ["Google 也推出 Express（2026-10-27）", "1:55–2:10 blog.google 卡片——Fast, reliable A2UI…", "引用画面"],
             ["兼容：CopilotKit 1.0 · Gemini Enterprise 0.8·0.9", "2:20–2:31 “其他餐厅也能读”插图 + 文档卡", "引用画面"],
             ["两种简短语法的同等条件对比尚无", "简介中注明", "照录"]]
        ),
        "s2_title": "用界面回答：火车票预订模型",
        "s2_p": [
            "开头对比了只会用文字反问的聊天机器人和用界面回答的样子。右侧黑色面板标题为“聊天机器人实际收到的消息”，里面是 A2UI 1.0 示例：数组中的 <code>ChoicePicker</code>（时刻）、<code>TextField</code>（人数）、<code>Button</code>（预订）。",
            "关键问题是“AI 会直接写界面代码发过去吗？”——答案是不会。AI 发送的不是可执行代码，而是<b>写清哪个零件放在哪里</b>的点单纸，界面由应用绘制。",
        ],
        "s2_fig_cap": "<b>0:08</b> 手机模型（首尔→釜山，10:00·10:30·11:00，人数 2，预订按钮）与右侧 A2UI 1.0 消息面板。底部字幕框已裁掉。",
        "s3_title": "餐厅比喻：菜单 · 点单纸 · 过滤",
        "s3_p": [
            "应用先定好<b>菜单</b>：它能显示的零件——卡片、按钮、输入框。下方卡片给出 A2UI 基础目录示例（<code>Card</code>、<code>Button</code>、<code>TextField</code> … 共 18 个基础零件）。开发工具会把这份清单预先放进 AI 的指令里。",
            "AI 从中挑选，只写<b>点单纸</b>：火车票就是“一张时刻表卡片、下面人数框、最下面预订按钮”。旧聊天机器人也有按钮，但那是开发者预先固定的；这里每次提问都由 AI 当场决定用哪些零件、放在哪里。如果 AI 写了菜单里没有的零件，开发工具会把它过滤掉，不会出现在界面上。",
        ],
        "s3_fig1_cap": "<b>0:22</b> 菜单卡（卡片·按钮·输入框）与下方 A2UI 基础目录 catalog.json 摘要。",
        "s3_fig2_cap": "<b>0:28</b> AI 只写点单纸——记事本与 A2UI 1.0 updateComponents 示例。",
        "s3_fig3_cap": "<b>0:52</b> 不在菜单里呢？——未知零件被丢弃（引用 OpenUI 文档：Component dropped / validates that each component exists in the catalog）。",
        "s4_title": "往返的界面：按钮 → 值 → 下一张点单纸",
        "s4_p": [
            "按下预订按钮后，所选的时刻（10:30）与人数（2）回到 AI，AI 据此写下一个界面的点单纸——火车票就是选座界面（座位表·确认按钮）。真正的购买由接入应用的预订服务完成。",
            "所以界面不是一次性的卡片，而是<b>点单纸 → 界面 → 选中值 → AI → 新点单纸</b>的往返。AI 只决定零件与布局，执行、支付、出票由应用及其后端服务负责。",
        ],
        "s4_diag_cap": "重绘的往返结构——AI 写点单纸，应用绘制界面，选中值回到 AI 生成新点单纸。支付与出票由应用服务处理。",
        "s4_diag_aria": "四步往返示意图：AI 点单纸 → 应用绘制界面 → 用户选择 → 选中值回到 AI 生成新点单纸",
        "loop_nodes": [["点单纸", "AI 只指定零件与位置"], ["界面", "应用用自己的零件绘制"], ["选择", "选时刻、人数、按按钮"], ["新点单纸", "AI 写下个界面"]],
        "loop_back": "选中值回到 AI → 下一个界面的点单纸",
        "loop_note": "真正的支付与出票由应用接入的服务完成",
        "s4_fig_cap": "<b>1:04</b> 选择之后的界面——左侧选座/确认界面，右侧 AI 的新点单纸（A2UI 1.0 updateComponents：seats · ok）。",
        "s5_title": "两个开源项目：Google A2UI vs Thesys OpenUI",
        "s5_p": [
            "视频比较的两个项目是 Google 的 <b>A2UI</b>（引用文章为 2025 年 12 月 15 日）与 Thesys 的 <b>OpenUI</b>（“The Open Standard for Generative UI”，GitHub 周趋势第一）。以 2026 年 12 月 10 日为基准，OpenUI 位列周榜第一，画面计数器最终升到一周新增 <b>+6,157</b> star（累计 <b>22,305</b>）。",
            "简介这样概括差异：“AI 写点单纸的语法不同——A2UI 原本用标准 JSON，OpenUI 用一行备忘录。”",
        ],
        "s5_fig1_cap": "<b>1:12</b> 正式格式 vs 一行备忘录——左侧 A2UI 介绍文章（2025-12-15），右侧 OpenUI README。",
        "s5_fig2_cap": "<b>1:19</b> Trending 卡——github.com/trending 周榜 · 2026-12-10 基准，一周新增 +6,157 · 累计 22,305（计数器动画的终值）。",
        "s6_title": "语法与 token：JSON vs 一行备忘录",
        "s6_p": [
            "A2UI 的点单纸是标准 JSON：哪怕一个按钮也要逐个写 <code>id</code>、<code>component</code>、<code>child</code>、<code>action</code>，再加一个 <code>Text</code> 节点做标签。OpenUI 则写 <code>Button(\"예매\", …)</code> 一行，应用直接读取这条备忘录。",
            "短为什么重要：AI 的回复是边算边写的流式输出。同一个模型，写得越少，界面越早完成；按 token 计费时成本也更低。视频引用 OpenUI 团队自测（46 个界面·6 个模型）：每个界面平均 token 为 <b>OpenUI 1,362 · A2UI 0.9 JSON 2,823</b>（2.1 倍）。",
            "但 Google 也在 2026 年 10 月 27 日推出了 <b>Express</b> 语法，如今是开发工具的默认：AI 写备忘录，开发工具把它改写成标准 JSON 点单纸再发给应用。据简介，Google 自评 Express 相比直接写 JSON 可把 token 降到最多约三分之一，而<b>两种简短语法在相同条件下的对比还没有</b>。",
        ],
        "s6_fig1_cap": "<b>1:28</b> A2UI·JSON——逐个写出 id、component、child、action、text 的点单纸。",
        "s6_fig2_cap": "<b>1:37</b> OpenUI·备忘录——Button(\"예매\", …) 一行。脚注：两边都把动作部分缩写成 …；格式来源：a2ui.org 基础目录 · openui.com 语法。",
        "s6_chart_cap": "按片中 1:44–1:47 的对比重绘——AI 为每个界面写出的平均 token（OUTPUT）。OpenUI 团队自测，46 个界面·6 个模型，A2UI 为 0.9 JSON。",
        "s6_chart_aria": "每界面 token 柱状对比：OpenUI 1,362 token，A2UI 0.9 JSON 2,823 token（2.1 倍）",
        "tok_sub": "OUTPUT tokens per screen · OpenUI team's own benchmark",
        "tok_note": "OpenUI team's own test · 46 screen requests · 6 models · A2UI measured as 0.9 JSON",
        "s6_fig3_cap": "<b>1:47</b> 结果界面——OpenUI 1,362 vs A2UI 2,823（↑2.1×），“备忘录点单纸只有一半长”。",
        "s6_fig4_cap": "<b>2:02</b> 谷歌也用备忘录式——blog.google “Fast, reliable A2UI, with swappable inference formats”（2026-10-27）。",
        "s6_fig5_cap": "<b>2:14</b> Express 备忘录 → 开发工具改写成标准 JSON → A2UI JSON。",
        "s6_note": "<b>比较的局限：</b>1,362 与 2,823 是 OpenUI 团队在自家基准（openui.com/benchmarks）测得的，A2UI 一项是 0.9 JSON 而非 Express。简介也明确写到，Express 与 OpenUI Lang 在同等条件下的对比“还没有”。",
        "s7_title": "剩余差异与选择标准",
        "s7_p": [
            "两边都能写短之后，剩下的差异是<b>谷歌为何仍要改写成标准 JSON</b>：正式点单纸只要版本与菜单（目录）对得上，<b>其他公司的应用也能读</b>。画面显示 CopilotKit 支持 A2UI 1.0，Gemini Enterprise 支持 0.8·0.9（需要 A2A 连接和管理员登记），管理员登记的公司 AI 智能体也能用界面回答。",
            "相反，OpenUI 让应用直接读取自己的备忘录，但同时提供 <b>React 组件包与聊天界面</b>。一行 <code>npx @openuidev/cli@latest create</code> 就能生成带聊天界面的新 Next.js 应用；画面里 README 的安装命令是 <code>@openuidev/react-lang</code> 与 <code>@openuidev/react-ui</code>。",
        ],
        "s7_tbl": table(["情况", "选择", "理由（来自视频）"],
            [["多家公司的 AI 智能体与应用要互相交换界面", "A2UI", "标准 JSON 点单纸——版本与目录一致时别的应用也能读（CopilotKit 1.0、Gemini Enterprise 0.8·0.9）"],
             ["想在自家 React 应用里快速接上聊天界面", "OpenUI", "应用直接读备忘录；React 组件包 + 聊天界面 + CLI 生成新 Next.js 应用"],
             ["谁更省 token", "暂不下结论", "OpenUI 1,362 vs A2UI 0.9 JSON 2,823（OpenUI 团队自测）。与 Express 的同等条件对比尚无"]]),
        "s7_fig1_cap": "<b>2:26</b> 其他餐厅也能读——Gemini Enterprise 管理员登记·A2A 连接与 CopilotKit 卡片同框。",
        "s7_fig2_cap": "<b>2:36</b> OpenUI 直接读备忘录——React 组件包、聊天界面与 README 安装命令（npm install @openuidev/react-lang @openuidev/react-ui）。",
        "s7_fig3_cap": "<b>2:50</b> 选择标准——A2UI（多家公司智能体·应用交换界面）vs OpenUI（在 React 自家应用里快速加聊天界面）。",
        "s8_title": "制作方式与来源",
        "s8_p": [
            "9:16 每一帧都像一张卡：上方小标签与大字标题（关键词用黄色荧光笔），中间是白色卡片、黑色代码卡或等距视角的餐厅插图，底部是黑色药丸形字幕。插图场景（餐厅柜台、机器人店员、房屋与路牌）是说明用绘画；真实产品画面以引用卡片形式出现（火车票模型、GitHub Trending、blog.google）。",
            "简介称内容“用餐厅点单纸作比喻整理”，并列出来源：A2UI 介绍与 Express 文章、a2ui.org 文档、OpenUI GitHub 与文档、OpenUI 基准、GitHub Trending 周榜、CopilotKit 博客。结尾是终端窗口式的 <code>solostack --next</code> 结束卡。",
        ],
        "s8_end_cap": "<b>2:54</b> 结束卡——终端样式：“$ solostack --next / ✓ 等待下一个实验”。",
        "s8_metrics_title": "rea-video 自动分解结果",
        "s8_metrics": table(["项目", "数值"],
            [["时长 · 分辨率 · 帧率", "176.68 秒 · 1080×1920 · 30fps（9:16）"],
             ["镜头数", "20 个"],
             ["自动推断制作方式", "代码/模板 99% · CG/3D 1%——置信度 0.716（仅像素统计，未用 VLM）"],
             ["实际素材", "UI 截图 43.7 秒 · 屏幕录制 41.4 秒（自动估计）"],
             ["检测到的叠加层", "字幕 · 文字标签 · 静态图形"],
             ["音频", "响度 -19.2 dBFS · 峰值 -1.3 dBFS · 人声占 46% 时长（音高约 111.9Hz，偏男声，TTS 推断未确定）"],
             ["音乐与音效", "117.5 BPM · F 大调（置信度 0.853）· 占 47% 时长（2.5–168.5 秒）· 推测为曲库音乐 · 音效候选 35 个（均未确定）· 切点踩拍 16%（随机 13%）"]]),
        "s8_sources": [
            "原视频：<a href='https://www.youtube.com/shorts/RxOM2VisHJU' target='_blank' rel='noopener'>https://www.youtube.com/shorts/RxOM2VisHJU</a>——Solostack，2026.12.13 发布，176.7 秒。",
            "简介列出的来源：A2UI 介绍（developers.googleblog.com/en/introducing-a2ui-an-open-project-for-agent-driven-interfaces/）· A2UI Express（developers.googleblog.com/en/fast-reliable-a2ui/）· A2UI 文档（a2ui.org/concepts/overview/ 等）· OpenUI（github.com/thesysdev/openui、openui.com/docs）· OpenUI 基准（openui.com/benchmarks）· GitHub Trending 周榜 · CopilotKit A2UI 1.0 文章。",
            "本页为学习目的的非官方拆解，与谷歌、Thesys、Solostack 无关。token 数为 OpenUI 团队自测（46 个界面·6 个模型，A2UI 为 0.9 JSON）；star 数、支持版本与命令引用自视频画面，本页未独立验证。",
            "帧图取自原视频，已裁掉顶部标题与底部字幕药丸。本网站不托管原 mp4；如权利方提出要求，将撤下帧图。",
        ],
        "footer_left": "原视频：<a href='https://www.youtube.com/shorts/RxOM2VisHJU' target='_blank' rel='noopener'>Solostack</a><br>拆解：rea-video · 整理：dogebi",
        "footer_right": "数值引用自视频画面，未经独立验证。<br>2026.12.18 · 快照",
    },
    "ja": {
        "lang": "ja", "name": "日本語", "home": "../", "prefix": "../",
        "title": "AI に文字ではなく画面で答えさせる — A2UI vs OpenUI の解剖",
        "desc": "Solostack の 2 分 57 秒縦型ショートを解剖：Google A2UI と Thesys OpenUI がチャットの返答を画面にする仕組み（メニュー・注文票）、JSON 対 一行メモ、1,362 対 2,823 トークン比較、選び方。",
        "topbar": "動画解剖ノート / 2026.12.18",
        "kicker": "ショート解剖 · A2UI · OpenUI · Generative UI",
        "h1": "文字で聞き返さず、<br><em>画面で</em>答えさせる<br>方法",
        "lede": "Solostack が 2026 年 12 月 13 日に公開した 2 分 57 秒の縦型ショートです。チャットボットが「何時ですか、何名ですか」と文字で聞き返す代わりに、時刻表・人数欄・予約ボタンの付いた画面で答える方法を、レストランの注文票にたとえて整理します。二つのアプローチ——Google の <b>A2UI</b> と Thesys の <b>OpenUI</b>——を扱います。",
        "meta": [
            ("元動画", "Solostack<br>「AI가 글 대신 화면으로 답하는 법, A2UI vs OpenUI」（Shorts）"),
            ("公開", "2026.12.13 · 7,872 回視聴（取得時点）"),
            ("動画", "2:57（176.7 秒）· 1080×1920 30fps · 縦 9:16"),
            ("一言で", "アプリが決めた部品メニュー + AI の注文票 → アプリが描く画面"),
        ],
        "toc": ["ひと目で", "画面で答える", "レストランのたとえ：メニュー・注文票・フィルタ", "往復する画面", "A2UI vs OpenUI", "文法とトークン", "残る違いと選び方", "制作方法・出典"],
        "kpis": [("2:57", "尺（176.7 秒）"), ("1,362 vs 2,823", "画面 1 枚あたりのトークン（OpenUI チームの自社計測）"), ("+6,157", "OpenUI の 1 週間の star（累計 22,305）"), ("20 ショット", "rea-video の自動分解")],
        "s1_title": "ひと目で",
        "s1_p": [
            "動画の主張はこうです。チャットボットは「何時ですか、何名ですか」と文字で聞き返す代わりに、<b>時刻表・人数欄・予約ボタンの付いた画面</b>でそのまま答えられる。ただし AI は画面コードを書いて送るのではなく、<b>アプリがあらかじめ決めた部品メニュー</b>から選び、<b>注文票</b>だけを書く。画面はアプリが自分の部品で描き、画面で選んだ値は AI に戻って次の画面の注文票になる、というものです。",
            "注文票の書き方に二つあります。Google の <b>A2UI</b> は標準 JSON メッセージで書き（10 月 27 日に公開した短い文法 <b>Express</b> が今の開発ツールの既定）、Thesys の <b>OpenUI</b> は 1 行に 1 部品を書く <b>OpenUI Lang</b> で、アプリがそのまま読みます。動画は GitHub トレンド、トークン比較、互換性、インストールコマンドを押さえ、最後に選び方の基準を示します。",
        ],
        "s1_claims_title": "動画の主張 · 本ページでの扱い",
        "s1_claims": table(
            ["主張", "動画内の根拠", "本ページの扱い"],
            [["文字ではなく画面で答える", "0:00–0:11 スマホ模型——ソウル→プサンの時刻表、人数欄、予約ボタン", "画面を引用"],
             ["AI はコードではなく注文票だけ書く", "0:14–0:44 メニュー・注文票カード + A2UI 1.0 updateComponents 例", "ナレーションと画面を引用"],
             ["メニューにない部品は弾かれる", "0:52「メニューになければ？」カード——OpenUI 文書 “Component dropped”", "画面を引用"],
             ["A2UI = JSON / OpenUI = 一行メモ", "1:12–1:40 正式形式対一行メモ——コードカード", "画面を引用"],
             ["OpenUI は GitHub 週間トレンド 1 位", "1:17–1:20 Trending カード：2026-12-10 基準、1 週間 +6,157・累計 22,305", "画面を引用"],
             ["トークン 1,362 対 2,823", "1:44–1:54 OUTPUT バー——OpenUI チームの自社計測、画面 46 枚・モデル 6 種", "ベンダー自測と明記"],
             ["Google も Express を公開（2026-10-27）", "1:55–2:10 blog.google カード——Fast, reliable A2UI…", "画面を引用"],
             ["互換：CopilotKit 1.0 · Gemini Enterprise 0.8・0.9", "2:20–2:31「他の店も読める」イラスト + 文書カード", "画面を引用"],
             ["二つの短い文法の同一条件比較はまだない", "説明欄に明記", "そのまま表示"]]
        ),
        "s2_title": "文字ではなく画面で：列車チケットのモック",
        "s2_p": [
            "冒頭は、列車チケットを聞かれて文字で聞き返すボットと、画面で答える例を対比します。右の黒いパネルには「実際にチャットボットが受け取るメッセージ」という見出しで A2UI 1.0 の例が並びます：<code>ChoicePicker</code>（時刻）、<code>TextField</code>（人数）、<code>Button</code>（予約）です。",
            "要点は「AI が画面コードを直接書いて送るのか？」→「そうではない」にあります。AI が送るのは実行コードではなく、<b>どの部品をどこに置くかを書いた注文票</b>で、画面はアプリが描きます。",
        ],
        "s2_fig_cap": "<b>0:08</b> スマホ模型（ソウル→プサン、10:00・10:30・11:00、人数 2、予約ボタン）と右の A2UI 1.0 メッセージパネル。下部の字幕ボックスは切り落としています。",
        "s3_title": "レストランのたとえ：メニュー・注文票・フィルタ",
        "s3_p": [
            "アプリはまず<b>メニュー</b>を決めます。表示できる部品——カード、ボタン、入力欄——の一覧で、下のカードには A2UI 基本カタログの例（<code>Card</code>、<code>Button</code>、<code>TextField</code> … 基本部品 18 個）が付きます。開発ツールがこの一覧を AI の指示に先に入れます。",
            "AI はその中から選び、<b>注文票</b>だけを書きます。列車チケットなら「時刻表カード、その下に人数欄、一番下に予約ボタン」。昔のチャットボットにもボタンはありましたが、作り手が決めた固定のボタンでした。ここでは質問ごとに AI が部品と配置をその場で選びます。メニューにない部品を書いた場合は、開発ツールが弾いて画面には出しません。",
        ],
        "s3_fig1_cap": "<b>0:22</b> メニューカード（カード・ボタン・入力欄）と下の A2UI 基本カタログ catalog.json の要約。",
        "s3_fig2_cap": "<b>0:28</b> AI は注文票だけ書く——メモ帳と A2UI 1.0 updateComponents の例。",
        "s3_fig3_cap": "<b>0:52</b> メニューになければ？——未知の部品は捨てられる（OpenUI 文書の Component dropped / validates that each component exists in the catalog を引用）。",
        "s4_title": "往復する画面：ボタン → 値 → 次の注文票",
        "s4_p": [
            "予約ボタンを押すと、選んだ時刻（10:30）と人数（2）が AI に戻り、AI はそれを見て次の画面の注文票を書きます。列車チケットなら座席選択の画面（座席表・確認ボタン）です。実際の購入はアプリにつないだ予約サービスが行います。",
            "つまり画面は一度描いて終わりのカードではなく、<b>注文票 → 画面 → 選んだ値 → AI → 新しい注文票</b>の往復です。AI は部品と配置だけを決め、実行・決済・発券はアプリとその先のサービスが担います。",
        ],
        "s4_diag_cap": "往復構造を描き直した図——AI が注文票を書き、アプリが画面を描き、選んだ値が AI に戻って新しい注文票になる。決済・発券はアプリのサービスが担当。",
        "s4_diag_aria": "4 段階の往復図：AI の注文票 → アプリが画面を描く → ユーザーが選ぶ → 選んだ値が AI に戻り新しい注文票",
        "loop_nodes": [["注文票", "AI が部品と配置だけ指定"], ["画面", "アプリが自前の部品で描く"], ["選択", "時刻・人数・ボタン押下"], ["新しい注文票", "AI が次の画面を書く"]],
        "loop_back": "選んだ値が AI に戻る → 次の画面の注文票",
        "loop_note": "実際の決済・発券はアプリにつないだサービスが処理",
        "s4_fig_cap": "<b>1:04</b> 選択後の画面——左が座席/確認画面、右が AI の新しい注文票（A2UI 1.0 updateComponents：seats・ok）。",
        "s5_title": "二つのオープンソース：Google A2UI vs Thesys OpenUI",
        "s5_p": [
            "動画が比べるのは Google の <b>A2UI</b>（引用記事は 2025 年 12 月 15 日）と Thesys の <b>OpenUI</b>（“The Open Standard for Generative UI”、GitHub 週間トレンド 1 位）です。2026 年 12 月 10 日基準の週間トレンドで OpenUI が 1 位、画面のカウンターは 1 週間で <b>+6,157</b> star（累計 <b>22,305</b>）まで上がります。",
            "説明欄は違いを「AI が書く文法が二つは違う——A2UI はもともと標準 JSON、OpenUI は一行メモ」とまとめます。",
        ],
        "s5_fig1_cap": "<b>1:12</b> 正式形式対一行メモ——左が A2UI 紹介記事（2025-12-15）、右が OpenUI の README。",
        "s5_fig2_cap": "<b>1:19</b> Trending カード——github.com/trending 週間・2026-12-10 基準、1 週間の star +6,157・累計 22,305（カウンターアニメーションの最終値）。",
        "s6_title": "文法とトークン：JSON 対 一行メモ",
        "s6_p": [
            "A2UI の注文票は標準 JSON です。ボタン 1 個でも <code>id</code>、<code>component</code>、<code>child</code>、<code>action</code>、さらにラベル用の <code>Text</code> ノードまで、欄の名前を一つずつ書きます。OpenUI は <code>Button(\"예매\", …)</code> と 1 行で書き、アプリがそのメモをそのまま読みます。",
            "短いことが大事なのは、AI が答えを少しずつ書き継ぐからです。同じモデルなら書く量が少ないほど画面は早く完成し、書いた分だけ課金される場合はコストも下がります。動画は OpenUI チームの自社計測（画面 46 枚・モデル 6 種）として、画面 1 枚あたり平均トークン <b>OpenUI 1,362・A2UI 0.9 JSON 2,823</b>（2.1 倍）を紹介します。",
            "ところが Google も 2026 年 10 月 27 日に <b>Express</b> 文法を出し、今は開発ツールの既定です。AI がメモを書くと、開発ツールが標準 JSON の注文票に書き直してアプリへ送ります。説明欄によれば Google の自社評価では Express は JSON を直接書くよりトークンが最大で約 3 分の 1、そして<b>二つの短い文法を同じ条件で測った結果はまだありません</b>。",
        ],
        "s6_fig1_cap": "<b>1:28</b> A2UI・JSON——id・component・child・action・text を一つずつ書く注文票。",
        "s6_fig2_cap": "<b>1:37</b> OpenUI・メモ——Button(\"예매\", …) の 1 行。脚注は動作部分を両方とも … に省略、形式：a2ui.org 基本カタログ・openui.com 文法。",
        "s6_chart_cap": "1:44–1:47 の比較を描き直したもの——画面 1 枚に AI が書く平均トークン（OUTPUT）。OpenUI チームの自社計測、画面 46 枚・モデル 6 種、A2UI は 0.9 JSON。",
        "s6_chart_aria": "画面 1 枚あたりのトークン棒グラフ：OpenUI 1,362 トークン、A2UI 0.9 JSON 2,823 トークン（2.1 倍）",
        "tok_sub": "OUTPUT tokens per screen · OpenUI team's own benchmark",
        "tok_note": "OpenUI team's own test · 46 screen requests · 6 models · A2UI measured as 0.9 JSON",
        "s6_fig3_cap": "<b>1:47</b> 結果画面——OpenUI 1,362 対 A2UI 2,823（↑2.1×）、「メモの注文票は半分の長さ」。",
        "s6_fig4_cap": "<b>2:02</b> Google もメモ式に——blog.google “Fast, reliable A2UI, with swappable inference formats”（2026-10-27）。",
        "s6_fig5_cap": "<b>2:14</b> Express メモ → 開発ツールが標準 JSON に書き直す → A2UI JSON。",
        "s6_note": "<b>比較の限界：</b>1,362 と 2,823 は OpenUI チームが自社ベンチマーク（openui.com/benchmarks）で測った値で、A2UI 側は Express ではなく 0.9 JSON です。Express と OpenUI Lang を同一条件で比べた数値は、説明欄も「まだない」と書いています。",
        "s7_title": "残る違いと選び方",
        "s7_p": [
            "両方が短く書けるようになった後で残る違いは、<b>Google がなぜ標準 JSON に書き直すのか</b>です。正式な注文票はバージョンとメニュー（カタログ）が合えば<b>他社のアプリでも読めます</b>。画面には CopilotKit が A2UI 1.0、Gemini Enterprise が 0.8・0.9 に対応（A2A 接続と管理者登録が必要）と出ており、管理者が登録した会社の AI エージェントが画面で答えられると説明します。",
            "逆に OpenUI はアプリが自分のメモをそのまま読む代わりに、<b>React 用の部品セットとチャット画面</b>を一緒に渡します。<code>npx @openuidev/cli@latest create</code> の 1 行でチャット画面付きの新しい Next.js アプリができ、画面に出る README のインストールは <code>@openuidev/react-lang</code>・<code>@openuidev/react-ui</code> です。",
        ],
        "s7_tbl": table(["状況", "選ぶ側", "理由（動画より）"],
            [["複数企業の AI エージェントとアプリが画面をやり取りする", "A2UI", "標準 JSON の注文票——バージョンとカタログが合えば他社アプリでも読める（CopilotKit 1.0、Gemini Enterprise 0.8・0.9）"],
             ["自分の React アプリにチャット画面を早く付けたい", "OpenUI", "メモをアプリが直接読む。React 部品セット + チャット画面 + CLI で新規 Next.js アプリ生成"],
             ["どちらがトークンを節約するか", "保留", "OpenUI 1,362 対 A2UI 0.9 JSON 2,823（OpenUI チームの自社計測）。Express との同一条件比較はまだない"]]),
        "s7_fig1_cap": "<b>2:26</b> 他の店も読める——Gemini Enterprise の管理者登録・A2A 接続と CopilotKit のカードが並ぶ場面。",
        "s7_fig2_cap": "<b>2:36</b> OpenUI はメモそのまま——React 部品セット・チャット画面と README のインストール（npm install @openuidev/react-lang @openuidev/react-ui）。",
        "s7_fig3_cap": "<b>2:50</b> 選び方——A2UI（複数企業のエージェント・アプリで画面をやり取り）対 OpenUI（React の自社アプリにチャット画面を早く付ける）。",
        "s8_title": "制作方法・出典",
        "s8_p": [
            "9:16 の縦画面全体がカードのように使われます。上に小さなラベルと大きな見出し（キーワードは黄色のハイライト）、中央に白いカード・黒いコードカード・等角のレストランイラスト、下に黒いピル型の字幕が置かれます。イラストの場面（レストランのカウンター、ロボット店員、家と道しるべ）は説明用の絵で、実際の製品画面は列車チケットのモック・GitHub Trending・blog.google カードなど引用の形で入ります。",
            "説明欄は内容を「レストランの注文票にたとえて整理」と紹介し、出典に A2UI 紹介・Express 記事、a2ui.org 文書、OpenUI の GitHub・文書・ベンチマーク、GitHub Trending 週間、CopilotKit ブログを挙げます。最後はターミナル風の <code>solostack --next</code> エンドカードで終わります。",
        ],
        "s8_end_cap": "<b>2:54</b> エンドカード——ターミナル風：「$ solostack --next / ✓ 次の実験を待機中」。",
        "s8_metrics_title": "rea-video の自動分解結果",
        "s8_metrics": table(["項目", "値"],
            [["尺 · 解像度 · fps", "176.68 秒 · 1080×1920 · 30fps（9:16）"],
             ["ショット数", "20"],
             ["制作方法の自動推定", "コード/テンプレート 99% · CG/3D 1% — 信頼度 0.716（画素統計のみ、VLM 未使用）"],
             ["実際の素材", "UI スクリーンショット 43.7 秒 · 画面録画 41.4 秒（自動推定）"],
             ["検出したオーバーレイ", "字幕 · テキストラベル · 静的グラフィック"],
             ["音声", "ラウドネス -19.2 dBFS · ピーク -1.3 dBFS · 音声 46% の区間（ピッチ約 111.9Hz、男性寄り、TTS 推定は未確定）"],
             ["音楽・効果音", "117.5 BPM · ヘ長調（信頼度 0.853）· 47% の区間（2.5–168.5 秒）· ストック音楽の推定 · SFX 候補 35 件（すべて未確定）· カットと拍の一致 16%（偶然 13%）"]]),
        "s8_sources": [
            "元動画：<a href='https://www.youtube.com/shorts/RxOM2VisHJU' target='_blank' rel='noopener'>https://www.youtube.com/shorts/RxOM2VisHJU</a> — Solostack、2026.12.13 公開、176.7 秒。",
            "説明欄に書かれた出典：A2UI 紹介（developers.googleblog.com/en/introducing-a2ui-an-open-project-for-agent-driven-interfaces/）· A2UI Express（developers.googleblog.com/en/fast-reliable-a2ui/）· A2UI 文書（a2ui.org/concepts/overview/ ほか）· OpenUI（github.com/thesysdev/openui、openui.com/docs）· OpenUI ベンチマーク（openui.com/benchmarks）· GitHub Trending 週間 · CopilotKit A2UI 1.0 の記事。",
            "本ページは学習目的の非公式な解剖で、Google・Thesys・Solostack とは関係ありません。トークン数は OpenUI チームの自社計測（画面 46 枚・モデル 6 種、A2UI は 0.9 JSON）、star 数・対応バージョン・コマンドは動画画面からの引用で、独自検証はしていません。",
            "フレームは元動画から切り出し、上部の見出しと下部の字幕ピルを除いた引用画像です。元の mp4 は本サイトでホストしていません。権利者の要請があればフレームを削除します。",
        ],
        "footer_left": "元動画：<a href='https://www.youtube.com/shorts/RxOM2VisHJU' target='_blank' rel='noopener'>Solostack</a><br>解剖：rea-video · 整理：dogebi",
        "footer_right": "数値は動画の画面表示を引用したもので、独自検証はしていません。<br>2026.12.18 · スナップショット",
    },
}

ORDER = ["ko", "en", "zh", "ja"]
DIRS = {"ko": "", "en": "en/", "zh": "zh/", "ja": "ja/"}


def build_page(code):
    d = CONFIG[code]
    prefix = "" if code == "ko" else "../"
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
</section>'''

    s2 = f'''<section id="s2">
<p class="kicker">02</p>
<h2>{esc(d["s2_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s2_p"])}
{redrawn(SPECS["problem"], d["s2_fig_cap"], code)}
</section>'''

    s3 = f'''<section id="s3">
<p class="kicker">03</p>
<h2>{esc(d["s3_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s3_p"])}
{redrawn(SPECS["menu"], d["s3_fig1_cap"], code)}
{redrawn(SPECS["order-sheet"], d["s3_fig2_cap"], code)}
{redrawn(SPECS["filter"], d["s3_fig3_cap"], code)}
</section>'''

    s4 = f'''<section id="s4">
<p class="kicker">04</p>
<h2>{esc(d["s4_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s4_p"])}
<div class="chartwrap">{loop_svg(d, d["s4_diag_aria"])}<p class="chartcap">{esc(d["s4_diag_cap"])}</p></div>
{redrawn(SPECS["loop"], d["s4_fig_cap"], code)}
</section>'''

    s5 = f'''<section id="s5">
<p class="kicker">05</p>
<h2>{esc(d["s5_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s5_p"])}
{redrawn(SPECS["two-projects"], d["s5_fig1_cap"], code)}
{redrawn(SPECS["trending"], d["s5_fig2_cap"], code)}
</section>'''

    s6 = f'''<section id="s6">
<p class="kicker">06</p>
<h2>{esc(d["s6_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s6_p"])}
{redrawn(SPECS["a2ui-json"], d["s6_fig1_cap"], code)}
{redrawn(SPECS["openui-lang"], d["s6_fig2_cap"], code)}
<div class="chartwrap">{token_svg(d, d["s6_chart_aria"])}<p class="chartcap">{esc(d["s6_chart_cap"])}</p></div>

{redrawn(SPECS["express"], d["s6_fig4_cap"], code)}
{redrawn(SPECS["express-flow"], d["s6_fig5_cap"], code)}
<p class="note">{d["s6_note"]}</p>
</section>'''

    s7 = f'''<section id="s7">
<p class="kicker">07</p>
<h2>{esc(d["s7_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s7_p"])}
{d["s7_tbl"]}
{redrawn(SPECS["interop"], d["s7_fig1_cap"], code)}
{redrawn(SPECS["openui-app"], d["s7_fig2_cap"], code)}
{redrawn(SPECS["decision"], d["s7_fig3_cap"], code)}
</section>'''

    s8 = f'''<section id="s8">
<p class="kicker">08</p>
<h2>{esc(d["s8_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s8_p"])}
{redrawn(SPECS["end-card"], d["s8_end_cap"], code)}
<h3>{esc(d["s8_metrics_title"])}</h3>
{d["s8_metrics"]}
{''.join(f'<p class="small">{p}</p>' for p in d["s8_sources"])}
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
