#!/usr/bin/env python3
"""Build the 4-language teardown site for https://www.youtube.com/shorts/8lliFk3Syu0.
Paper editorial sheet (yt-video-teardown-site v1.5 default)."""
import html
import pathlib

BASE = pathlib.Path(__file__).resolve().parent.parent
DATE = "2026.12.18"
SLUG = "gemini-duplex-1217"
VIDEO_ID = "8lliFk3Syu0"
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


def bench_svg(d, aria):
    """Full-Duplex-Bench v1.5 two-bar chart: 88.4 vs 80.1, higher is better."""
    W, H = 920, 300
    left, right, top, bottom = 150, 880, 48, 236
    vmax = 100.0
    bw = 300
    gap = 90
    x0 = left + (right - left - 2 * bw - gap) / 2
    parts = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}" xmlns="http://www.w3.org/2000/svg">']
    parts.append(f'<text x="{left}" y="26" font-family="ui-monospace,Consolas,monospace" font-size="12.5" fill="var(--ink-3)">{esc(d["bench_sub"])}</text>')
    for v in (0, 20, 40, 60, 80, 100):
        y = round(bottom - v * (bottom - top) / vmax, 1)
        parts.append(f'<line x1="{left}" y1="{y}" x2="{right}" y2="{y}" stroke="var(--rule)" stroke-width="1" stroke-dasharray="{"0" if v == 0 else "3 4"}"/>')
        parts.append(f'<text x="{left-10}" y="{y+4}" text-anchor="end" font-family="ui-monospace,Consolas,monospace" font-size="11.5" fill="var(--ink-3)">{v}%</text>')
    bars = [(88.4, d["bench_b1"], "var(--accent)", d["bench_by1"]), (80.1, d["bench_b2"], "var(--ink-3)", d["bench_by2"])]
    for i, (val, label, color, by) in enumerate(bars):
        x = x0 + i * (bw + gap)
        h = round(val * (bottom - top) / vmax, 1)
        y = bottom - h
        parts.append(f'<rect x="{x:.1f}" y="{y}" width="{bw}" height="{h}" fill="{color}"/>')
        parts.append(f'<text x="{x+bw/2:.1f}" y="{y-10}" text-anchor="middle" font-family="ui-monospace,Consolas,monospace" font-size="16" font-weight="700" fill="var(--ink)">{val}%</text>')
        parts.append(f'<text x="{x+bw/2:.1f}" y="{bottom+24}" text-anchor="middle" font-family="system-ui,Malgun Gothic,sans-serif" font-size="14" font-weight="600" fill="var(--ink)">{esc(label)}</text>')
        parts.append(f'<text x="{x+bw/2:.1f}" y="{bottom+44}" text-anchor="middle" font-family="ui-monospace,Consolas,monospace" font-size="11.5" fill="var(--ink-3)">{esc(by)}</text>')
    parts.append('</svg>')
    return ''.join(parts)


def lanes_svg(d, aria):
    """Three lanes on one time axis: see (1 fps), hear (0.2 s chunks), speak (continuous)."""
    W, H = 920, 330
    lx, x0, x1 = 12, 210, 890
    parts = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}" xmlns="http://www.w3.org/2000/svg">']
    lanes = [("see", "var(--ink-3)"), ("hear", "var(--accent-2)"), ("speak", "var(--accent)")]
    ys = [52, 132, 212]
    for (key, color), y in zip(lanes, ys):
        parts.append(f'<text x="{lx}" y="{y+6}" font-family="system-ui,Malgun Gothic,sans-serif" font-size="15" font-weight="600" fill="var(--ink)">{esc(d["ln_" + key])}</text>')
        parts.append(f'<text x="{lx}" y="{y+26}" font-family="ui-monospace,Consolas,monospace" font-size="11.5" fill="var(--ink-3)">{esc(d["ln_" + key + "_s"])}</text>')
        parts.append(f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="var(--rule)" stroke-width="1"/>')
    # see: one frame per second
    for i in range(6):
        x = x0 + 12 + i * 113
        parts.append(f'<rect x="{x}" y="{ys[0]-16}" width="30" height="30" rx="3" fill="var(--paper-2)" stroke="var(--track)" stroke-width="1.2"/>')
        parts.append(f'<rect x="{x+8}" y="{ys[0]-8}" width="14" height="14" rx="2" fill="var(--ink-3)" opacity="0.55"/>')
    # hear: 0.2s chunks (5 per second)
    for i in range(29):
        x = x0 + 12 + i * 22.6
        hh = 10 + (i * 7 % 13)
        parts.append(f'<rect x="{x:.1f}" y="{ys[1]-hh/2:.1f}" width="12" height="{hh}" rx="2" fill="var(--accent-2)" opacity="0.85"/>')
    # speak: continuous waveform
    import math
    for i in range(58):
        x = x0 + 12 + i * 11.4
        hh = 8 + abs(math.sin(i * 0.55)) * 26 + (i % 5)
        parts.append(f'<rect x="{x:.1f}" y="{ys[2]-hh/2:.1f}" width="6" height="{hh:.1f}" rx="2" fill="var(--accent)"/>')
    # time axis ticks
    ay = 268
    parts.append(f'<line x1="{x0}" y1="{ay}" x2="{x1}" y2="{ay}" stroke="var(--rule)" stroke-width="1.2"/>')
    parts.append(f'<text x="{lx}" y="{ay+5}" font-family="ui-monospace,Consolas,monospace" font-size="12" fill="var(--ink-3)">{esc(d["ln_axis"])}</text>')
    for i in range(6):
        x = x0 + 12 + i * 113
        parts.append(f'<line x1="{x}" y1="{ay}" x2="{x}" y2="{ay+7}" stroke="var(--ink-3)" stroke-width="1.2"/>')
        parts.append(f'<text x="{x}" y="{ay-8}" text-anchor="middle" font-family="ui-monospace,Consolas,monospace" font-size="11.5" fill="var(--ink-3)">{i}s</text>')
    parts.append('</svg>')
    return ''.join(parts)


def layout_svg(d, aria):
    """Vertical 9:16 layout template: pill, headline, card, caption box, yellow note, credit."""
    W, H = 920, 430
    parts = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}" xmlns="http://www.w3.org/2000/svg">']
    parts.append('<rect x="60" y="16" width="200" height="400" rx="16" fill="var(--card)" stroke="var(--rule)" stroke-width="1.5"/>')
    parts.append('<rect x="118" y="34" width="84" height="16" rx="8" fill="var(--track)"/>')
    parts.append('<rect x="86" y="60" width="148" height="14" rx="3" fill="var(--rule)"/>')
    parts.append('<rect x="76" y="94" width="168" height="170" rx="8" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="1"/>')
    parts.append('<rect x="92" y="112" width="136" height="92" rx="6" fill="var(--track)"/>')
    parts.append('<rect x="104" y="226" width="70" height="10" rx="5" fill="var(--accent)"/>')
    parts.append('<rect x="102" y="284" width="124" height="30" rx="15" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="1"/>')
    parts.append('<rect x="146" y="340" width="70" height="10" rx="4" fill="var(--accent-2)"/>')
    parts.append('<rect x="110" y="366" width="100" height="22" rx="11" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="1"/>')
    parts.append('<rect x="136" y="374" width="48" height="6" rx="3" fill="var(--ink-3)"/>')
    ly = [52, 116, 196, 302, 352]
    for i, (head, body, color) in enumerate(d["lay_labels"]):
        y = ly[i]
        parts.append(f'<line x1="272" y1="{y+2}" x2="316" y2="{y+2}" stroke="var(--rule)" stroke-width="1.2"/>')
        parts.append(f'<circle cx="272" cy="{y+2}" r="3.5" fill="{color}"/>')
        parts.append(f'<text x="330" y="{y+6}" font-family="ui-monospace,Consolas,monospace" font-size="12" fill="var(--ink-3)">{esc(head)}</text>')
        parts.append(f'<text x="330" y="{y+26}" font-family="system-ui,Malgun Gothic,sans-serif" font-size="14" fill="var(--ink)">{esc(body)}</text>')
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
    "title": {"items": [
        {"k": "label", "t": "Introducing · Google · 2026-12-16"},
        {"k": "h", "lines": ["Gemini Live 1", "& Gemini Live Duplex 1"], "size": 42, "color": "var(--accent)"},
        {"k": "quote", "size": 24, "lines": [
            "“Today, we're announcing Gemini Live 1 and",
            "Gemini Live Duplex 1.”"], "by": "Google blog"},
    ]},
    "ptt-ui": {"items": [
        {"k": "label", "t": "WALKIE-TALKIE · PUSH TO TALK"},
        {"k": "panel", "lines": [
            "나   ▮▮▮▮▮▮▮▮▮▮▮▮▮▮▮▮▮▮▮▮  말 끝 → 조용해질 때까지 대기",
            "AI   ▮▮▮▮▮▮▮▮▮▮▮▮▮▮▮▮  답하기"]},
        {"k": "chips", "items": ["내 말 끝", "조용해지길 기다린 뒤", "AI 답"]},
    ]},
    "interrupt-ui": {"items": [
        {"k": "label", "t": "세 경우"},
        {"k": "panel", "lines": [
            "① 내가 맞장구 — 계속 말함 ✓",
            "② 내가 진짜로 끼어들면 — AI 멈춤 ■",
            "③ AI가 맞장구·끼어들기 — “음”"]},
    ]},
    "three-cards": {"items": [
        {"k": "cards3", "items": [
            {"t": "보기", "s": "1초에 1장"},
            {"t": "듣기", "s": "0.2초 조각"},
            {"t": "말하기", "s": "연속"}]},
    ]},
    "three-tracks": {"items": [
        {"k": "label", "t": "OFFICIAL DIAGRAM · Google · 0:44–0:55"},
        {"k": "panel", "head": "같은 타임라인 위의 세 줄", "lines": [
            "보는 줄 — 카메라 프레임 1초에 1장",
            "듣는 줄 — 오디오 0.2초 조각 (끊김 없음)",
            "말하는 줄 — Gemini 연속 생성",
            "세 줄이 동시에 흐른다"]},
    ]},
    "interrupt-cards": {"items": [
        {"k": "two",
         "l": {"head": "맞장구", "lines": ["“네, 네”", "→ 계속 말하기"]},
         "r": {"head": "진짜 끼어들기", "lines": ["“아니, 잠깐만”", "→ 멈추기"]}},
    ]},
    "whiteboard-1": {"items": [
        {"k": "sketch", "kind": "whiteboard", "draw": "banana", "h": 240},
        {"k": "chips", "items": ["Gemini: “바나나?”", "그리는 중간"]},
    ]},
    "whiteboard-2": {"items": [
        {"k": "sketch", "kind": "whiteboard", "draw": "ship", "h": 240},
        {"k": "chips", "items": ["Gemini: “동근 창이 있는 증기선?”", "화면 같이 보며 일하기"]},
    ]},
    "english-card": {"items": [
        {"k": "label", "t": "AI STUDIO · MODEL CARD · 2026-12-16"},
        {"k": "h", "lines": ["Gemini Live Duplex 1"], "size": 32},
        {"k": "panel", "lines": [
            "gemini-live-duplex-1 · v1beta · Free and Paid tiers",
            "지원 국가: South Korea, South Sudan, Spain …",
            "“Optimized for English; performance … in other languages may vary”"]},
    ]},
    "live1-table": {"items": [
        {"k": "table", "head": ["Duplex 1", "Gemini Live 1"], "colw": [500, 500], "rows": [
            ["Google AI Studio", "Gemini 앱"],
            ["동시에 말하기", "차례를 지키는 방식"],
            ["영어 위주", "차례 지키기"],
            ["무료 등급 동시 대화 1개", "—"]], "hlcol": 0},
    ]},
    "skydive-two": {"items": [
        {"k": "two",
         "l": {"head": "OpenAI · ChatGPT SkyDive", "sub": "12월 14일", "lines": ["공식 영상"]},
         "r": {"head": "Google · Gemini Live Duplex 1", "sub": "12월 16일", "lines": ["공식 영상"]}},
        {"k": "label", "t": "영상: OpenAI · 영상: Google"},
    ]},
    "end-card": {"items": [
        {"k": "endterm", "t1": "$ solostack", "t2": ""},
    ]},
}

# =============================== CONTENT ====================================
CONFIG = {
    "ko": {
        "lang": "ko", "name": "한국어", "home": "../", "prefix": "../",
        "title": "AI가 내 말을 끊고 들어온다 — Gemini Live Duplex 1 2분 27초 해부",
        "desc": "Solostack의 2분 27초 세로 쇼츠를 장면별로 해부: Gemini Live Duplex 1의 풀 듀플렉스 원리(0.2초 오디오·1초 1장 카메라), Full-Duplex-Bench 88.4% vs 80.1%, 화이트보드 데모, ChatGPT SkyDive 비교.",
        "topbar": "영상 해부 노트 / 2026.12.18",
        "kicker": "쇼츠 해부 · Gemini Live Duplex 1 · 풀 듀플렉스",
        "h1": "AI가 내 말을<br>끊고 들어오는<br><em>원리</em>",
        "lede": "Solostack이 2026년 12월 17일 올린 2분 27초 세로 쇼츠입니다. 구글이 12월 16일 공개한 <b>Gemini Live Duplex 1</b>과 <b>Gemini Live 1</b>을 소개하고, 풀 듀플렉스가 기존 ‘무전기식’ 음성 모델과 무엇이 다른지 — 0.2초 오디오 조각과 1초에 1장 카메라 화면을 같은 시간축에서 처리하는 구조 — 를 그림과 공식 시연으로 설명합니다.",
        "meta": [
            ("원본", "Solostack<br>「AI가 내 말을 끊고 들어온다 — 구글 Gemini Live Duplex 1, 듣는 동안에도 말하는 원리」 (Shorts)"),
            ("공개", "2026.12.17 · 조회 6,391 (캡처 시점)"),
            ("영상", "2:27 (146.7초) · 1080×1920 30fps · 세로 9:16"),
            ("밝힌 화면 출처", "Google 공식 시연·blog.google 그래프 · OpenAI 공식 영상"),
        ],
        "toc": ["한눈에", "무전기식 vs 전화 통화", "세 줄이 동시에 흐른다", "맞장구 vs 끼어들기 시험", "화이트보드 데모", "써 보는 곳과 한계", "ChatGPT SkyDive 비교", "제작 방식·출처"],
        "kpis": [("2:27", "영상 길이 (146.7초)"), ("88.4% vs 80.1%", "Full-Duplex-Bench v1.5 (각사 발표)"), ("0.2초 · 1fps", "오디오 조각 · 카메라 프레임"), ("23샷", "rea-video 자동 분해")],
        "s1_title": "한눈에",
        "s1_p": [
            "영상의 주장은 이렇습니다. 구글이 2026년 12월 16일 <b>Gemini Live Duplex 1</b>과 <b>Gemini Live 1</b>을 공개했고, Duplex 1은 <b>보고, 듣고, 말하는 것을 동시에</b> 하는 구글의 첫 음성 대화 모델이라는 것. 기존 모델은 무전기처럼 차례를 지켜 내 말이 끝나고 조용해져야 답했지만, Duplex 1은 내 목소리(0.2초 조각)와 카메라 화면(1초에 1장)을 끊임없이 받으면서 같은 시간축에서 자기 말소리를 계속 만듭니다.",
            "그래서 “네네” 같은 맞장구에는 말을 이어 가고, 진짜로 끼어들면 문장 중간에 멈춥니다. AI가 “음” 하고 맞장구치거나 먼저 끼어들기도 합니다. 영상은 공식 시연(화이트보드 그림 맞히기)과 구글 발표 그래프, 그리고 이틀 먼저 나온 OpenAI <b>ChatGPT SkyDive</b> 공식 영상을 비교 자료로 씁니다.",
        ],
        "s1_claims_title": "영상이 주장하는 것 · 확인 방법",
        "s1_claims": table(
            ["주장", "영상에서 확인되는 근거", "이 페이지의 태도"],
            [["두 모델 공개 (2026-12-16)", "타이틀 카드 + Google 발표 글 인용 “Today, we're announcing Gemini Live 1 and Gemini Live Duplex 1.”", "화면 인용"],
             ["보고·듣고·말하기 동시", "0:20–0:25 세 카드(보기/듣기/말하기) + “구글의 첫 풀 듀플렉스 모델”", "나레이션·화면 인용"],
             ["0.2초 오디오 · 1초 1장 카메라", "0:42–0:55 세 줄 다이어그램", "화면 인용"],
             ["88.4% vs 80.1%", "Full-Duplex-Bench v1.5 4과제 평균 그래프 — 두 수치 모두 각사 발표", "화면 그대로, 독립 검증 안 함"],
             ["AI Studio에서 무료, 한국 가능", "모델 카드 “Released on v1beta; Free and Paid tiers”, 지원 국가 목록에 South Korea", "화면 인용"],
             ["Skydive는 맥을 조작, Duplex 1은 대화", "OpenAI 공식 영상 + 나레이션 (Skydive 12월 14일)", "나레이션·화면 인용"]]
        ),
        "s2_title": "무전기처럼 차례 지키기 vs 전화 통화처럼",
        "s2_p": [
            "기존 구글 음성 모델은 <b>무전기(PTT)</b>처럼 동작했습니다. 내 말이 끝나고 조용해져야 AI가 답을 시작하고, AI가 말하는 중에 “네” 한마디만 해도 하던 말을 뚝 끊었습니다. 화면의 UI 목업은 ‘나’ 줄과 ‘AI’ 줄, 그리고 내 말이 끝난 뒤 <b>내 말 끝 → 조용해지길 기다림 → AI 답</b> 순서를 보여 줍니다.",
            "Duplex 1은 <b>전화 통화</b>에 가깝습니다. 영상은 세 가지 경우를 강조합니다: ① 내가 “네, 네” 하고 맞장구치면 계속 말함(✓) ② 내가 진짜로 끼어들면 AI가 멈춤(■) ③ AI가 먼저 “음” 하고 맞장구를 치거나 끼어들기도 함.",
        ],
        "s2_fig1_cap": "<b>0:38</b> 무전기식 차례 지키기 목업 — ‘나’ 줄의 말이 끝나고 조용해지길 기다린 뒤 ‘AI’가 답합니다. 상단은 0:31의 비유 일러스트(영상 설명에 이미지 생성 예시라고 밝힘)입니다.",
        "s2_fig2_cap": "<b>1:04</b> 세 경우 목업 — ① 내가 맞장구(계속 말함 ✓) ② 내가 진짜로 끼어들면(AI 멈춤 ■) ③ AI가 맞장구·끼어들기(“음”).",
        "s2_note": "영상 설명란은 “비유 그림 두 장은 이미지 생성으로 만든 예시”라고 밝힙니다. 무전기·로봇 캐릭터 장면과 이 UI 목업은 실제 제품 화면이 아니라 설명용 재현입니다.",
        "s3_title": "세 줄이 동시에 흐른다: 0.2초와 1초",
        "s3_p": [
            "핵심 구조는 세 줄입니다. <b>보는 줄</b>은 카메라 화면을 1초에 한 장씩, <b>듣는 줄</b>은 내 목소리를 0.2초 조각으로 쉬지 않고 받습니다. 그걸 받는 동안에도 <b>말하는 줄</b>은 자기 말소리를 계속 만들어 냅니다. 듣는 줄·보는 줄·말하는 줄이 멈추지 않고 나란히 흐르는 것이 풀 듀플렉스입니다.",
            "영상 0:44–0:55의 공식 다이어그램(영상: Google)은 책상 위 포도·귤을 카메라로 비추는 장면에서 세 줄을 같은 시간축에 겹쳐 보여 줍니다. 말하는 도중에도 카메라 프레임이 계속 들어오고, 듣는 구간이 짧게 끼어들어도 말하는 줄이 끊기지 않습니다.",
        ],
        "s3_diag_cap": "세 줄 구조를 다시 그린 도식 — 보는 줄(1초에 1장) · 듣는 줄(0.2초 조각) · 말하는 줄(연속)이 같은 시간축 위에서 동시에 흐릅니다.",
        "s3_diag_aria": "세 줄 타임라인 도식: 보는 줄은 1초마다 프레임 1장, 듣는 줄은 0.2초 조각, 말하는 줄은 끊기지 않는 파형, 세 줄이 같은 시간축에서 동시에 진행",
        "ln_see": "보는 줄", "ln_see_s": "camera · 1 fps",
        "ln_hear": "듣는 줄", "ln_hear_s": "audio · 0.2 s chunks",
        "ln_speak": "말하는 줄", "ln_speak_s": "Gemini · continuous",
        "ln_axis": "같은 시간축",
        "s3_fig_cap": "<b>0:52</b> 공식 다이어그램 — 보는 줄(프레임), 듣는 줄(파형), 말하는 줄(Gemini)이 한 타임라인에 나란히 놓여 있습니다. 영상: Google.",
        "s3_note": "0.2초·1초·8초 같은 구체 값은 영상 나레이션과 화면에 나온 설명이며, 이 페이지는 구글 문서 원문에서 다시 확인하지 않았습니다.",
        "s4_title": "맞장구 vs 진짜 끼어들기 시험: 88.4%",
        "s4_p": [
            "영상은 두 경우를 카드로 나눕니다. 맞장구는 “네, 네” → 계속 말하기, 진짜 끼어들기는 “아니, 잠깐만” → 멈추기. 이걸 얼마나 잘 가려내는지 재는 시험 <b>Full-Duplex-Bench v1.5</b>(4과제 평균, 높을수록 좋음)에서 Gemini Live Duplex 1이 <b>88.4%</b>를 받았다고 소개합니다.",
            "같은 시험에서 OpenAI의 <b>GPT-Live-1</b>은 <b>80.1%</b>였습니다. 영상은 “OpenAI도 9월에 동시에 듣고 말하는 음성 모델 GPT-Live-1을 냈는데 같은 시험에서 80.1%였다”며, <b>두 점수 모두 각 회사가 발표한 수치</b>라고 못 박습니다. 화면 그래프도 구글 발표·OpenAI 발표로 각각 표시합니다.",
        ],
        "s4_fig1_cap": "<b>1:24</b> 두 경우 카드 — 맞장구(“네, 네” → 계속 말하기) vs 진짜 끼어들기(“아니, 잠깐만” → 멈추기).",
        "s4_chart_cap": "영상 1:26의 그래프를 다시 그린 것 — Full-Duplex-Bench v1.5, 4과제 평균, 높을수록 좋음. 두 수치 모두 각사 발표.",
        "s4_chart_aria": "Full-Duplex-Bench v1.5 막대 그래프: Gemini Live Duplex 1 88.4% (Google 발표), GPT-Live-1 80.1% (OpenAI 발표)",
        "bench_sub": "Full-Duplex-Bench v1.5 · 4-Task Average · Higher is better",
        "bench_b1": "Gemini Live Duplex 1", "bench_by1": "Google reported",
        "bench_b2": "GPT-Live-1", "bench_by2": "OpenAI reported",
        "s4_table": table(["항목", "화면 표시"],
            [["벤치마크", "Full-Duplex-Bench v1.5 — 4-Task Average · Higher is better"],
             ["축", "Score % (0–100%)"],
             ["Gemini Live Duplex 1", "88.4% (Medium) — Google 발표"],
             ["GPT-Live-1", "80.1% — OpenAI 발표 (인용 카드: “Full Duplex Bench v1.5 Interactivity — GPT Live 1 80.10%”)"],
             ["출처 표기", "Methodology: deepmind.google/models/evals-methodology/gemini-live-duplex-1 · 그래프: Google"]]),
        "s4_fig2_cap": "<b>1:26</b> 구글 발표 그래프 — 두 막대(88.4% / 80.1%)와 각사 발표 표시. 하단 한글 캡션 줄은 잘라냈습니다.",
        "s4_note": "88.4%와 80.1%는 각 회사가 발표한 수치입니다. 두 수치가 같은 조건에서 측정됐는지, 제3자가 재현했는지는 영상도 이 페이지도 확인하지 않았습니다.",
        "s5_title": "그림이 끝나기 전에 맞힌다 (화이트보드 데모)",
        "s5_p": [
            "공식 시연 장면입니다. 사람이 화이트보드에 그림을 그리는 동안 Gemini가 화면을 계속 보며 완성 전부터 추측을 바꿔 가며 맞힙니다. 영상에는 <b>“바나나?” → “배” → “동근 창이 있는 증기선?”</b> 순서로 추측이 바뀌는 자막이 붙습니다.",
            "나레이션은 “말하는 동안에도 계속 보고 있습니다. 화면을 같이 보며 일하거나 발표 연습 상대로 쓰라는 게 구글의 설명”이라고 정리합니다. 말을 주고받는 중에도 카메라 프레임이 계속 들어오기 때문에 가능한 장면입니다.",
        ],
        "s5_fig1_cap": "<b>1:11</b> “바나나?” — 그리는 중간에 나온 추측 (영상: Google).",
        "s5_fig2_cap": "<b>1:17</b> “동근 창이 있는 증기선?” — 그림이 거의 완성됐을 때의 추측과 ‘화면 같이 보며 일하기’ 칩.",
        "s5_note": "시연은 구글 공식 영상 인용이며, 편집된 컷입니다. 컷 사이에 모델이 실제로 몇 번 추측을 바꿨는지는 영상에 나온 세 문구로만 알 수 있습니다.",
        "s6_title": "써 보는 곳과 한계: AI Studio · Gemini 앱",
        "s6_p": [
            "Duplex 1은 <b>Google AI Studio</b>에서 무료로 써 볼 수 있고 한국도 지원 국가 목록에 있습니다(영상 설명: 만 18세 이상, 무료 등급은 동시에 대화 1개). 화면에 인용된 모델 카드 문구는 “gemini-live-duplex-1: Released on v1beta; Free and Paid tiers”, 지원 국가 “… South Africa, South Korea, South Sudan, Spain …”입니다.",
            "한계도 짚습니다. 같은 문서에 <b>“Optimized for English; performance … in other languages may vary.”</b> 가 있고, 나레이션은 “아직 영어에 맞춰져 있어 한국어는 품질이 고르지 않을 수 있다”고 말합니다. 반면 <b>Gemini 앱</b>에 들어간 것은 함께 나온 <b>Gemini Live 1</b>로, 차례를 지키는 방식이고 70개가 넘는 언어를 지원합니다.",
        ],
        "s6_fig1_cap": "<b>1:47</b> AI Studio 모델 카드 인용 — v1beta, Free and Paid tiers, 지원 국가에 South Korea, 영어 최적화 문구.",
        "s6_fig2_cap": "<b>1:52</b> 두 모델 비교표 — Duplex 1(Google AI Studio · 동시에 말하기 · 영어 위주 · 무료 등급 동시 대화 1개) vs Gemini Live 1(Gemini 앱 · 차례를 지키는 방식).",
        "s6_note": "한국어 품질과 무료 등급 한도는 영상 설명과 화면 인용입니다. 가입·연령·국가 조건이 바뀔 수 있으니 실제 사용 전에 AI Studio 화면에서 확인하세요.",
        "s7_title": "ChatGPT SkyDive와 다른 점",
        "s7_p": [
            "영상은 “이틀 먼저 나온 ChatGPT SkyDive와는 뭐가 다른가”를 따로 다룹니다. 같은 점은 <b>끊어서 주고받던 것을 끊기지 않는 흐름으로 바꾼 것</b> — Skydive는 화면을 한 장씩 찍어 보내던 예전 방식을 실시간 영상으로 바꿨고, Duplex 1은 오디오·카메라를 같은 시간축에서 흘려보냅니다.",
            "다른 점은 <b>그 흐름으로 하는 일</b>입니다. Skydive는 말로 시키면 내 맥을 대신 조작하는 기능이고, Duplex 1은 보고 들으면서 말을 주고받습니다. 화면에는 OpenAI 공식 영상(“OpenAI · ChatGPT SkyDive · 12월 14일”)과 Google 공식 영상(“Google · Gemini Live Duplex 1 · 12월 16일”)이 나란히 등장합니다.",
        ],
        "s7_tbl": table(["구분", "Gemini Live Duplex 1", "ChatGPT SkyDive"],
            [["공개일 (화면 표기)", "12월 16일 (Google)", "12월 14일 (OpenAI)"],
             ["쓰는 곳", "Google AI Studio", "ChatGPT (OpenAI 공식 영상)"],
             ["흐름을 쓰는 일", "보고 들으면서 말을 주고받음", "말로 시켜 내 맥을 대신 조작"],
             ["화면 입력", "카메라 1초 1장 + 오디오 0.2초 조각", "한 장씩 찍던 화면 → 실시간 영상"],
             ["같은 점", "끊어서 주고받던 것을 끊기지 않는 흐름으로 바꿈", "끊어서 주고받던 것을 끊기지 않는 흐름으로 바꿈"]]),
        "s7_fig_cap": "<b>1:55</b> 두 공식 영상 비교 — OpenAI ChatGPT SkyDive(12월 14일)와 Google Gemini Live Duplex 1(12월 16일).",
        "s7_note": "“이틀 먼저”는 영상 화면의 날짜 표기(12월 14일 vs 12월 16일)와 나레이션 기준입니다. 제품 이름·기능 설명은 각사 공식 영상과 영상 나레이션에서 옮겼고, 이 페이지에서 직접 써 보지는 않았습니다.",
        "s8_title": "제작 방식·출처",
        "s8_p": [
            "영상은 9:16 세로 한 화면 전체가 카드입니다. 위에서부터 <b>주제 알약</b> · <b>헤드라인</b> · <b>가운데 카드</b>(공식 영상·그래프·UI 목업) · <b>하얀 자막 상자</b> 순서이고, 카드 아래에 노란 손글씨 메모가 붙기도 합니다. 공식 영상에는 <code>영상: Google</code> / <code>영상: OpenAI</code>, 그래프에는 <code>그래프: Google</code> 출처 표기가 들어갑니다.",
            "영상 설명란은 “화면은 구글 공식 시연 영상과 발표 글의 그래프, OpenAI 공식 영상을 썼고, 비유 그림 두 장은 이미지 생성으로 만든 예시”라고 밝힙니다. 마지막에는 터미널 창 모양의 <code>solostack</code> 엔드카드가 나옵니다.",
        ],
        "s8_layout_cap": "화면 템플릿 — 주제 알약 · 헤드라인 · 가운데 카드 · 흰 자막 상자 · 노란 메모 · 출처 칩.",
        "s8_layout_aria": "세로 9:16 카드 템플릿 도식: 위에서부터 주제 알약, 헤드라인, 가운데 카드, 하얀 자막 상자, 노란 메모, 출처 칩",
        "lay_labels": [
            ["pill", "주제 알약 — Google · 2026년 12월 16일 공개", "var(--track)"],
            ["headline", "헤드라인 (핵심 문장)", "var(--rule)"],
            ["card", "가운데 카드 — 공식 영상 · 그래프 · UI 목업 (출처 칩)", "var(--accent)"],
            ["caption", "하얀 자막 상자 — 나레이션 자막 (하단 크롭 대상)", "var(--paper-2)"],
            ["note", "노란 손글씨 메모 + 엔드카드 (solostack)", "var(--accent-2)"],
        ],
        "s8_end_cap": "<b>2:23</b> 엔드카드 — 터미널 창 모양의 채널 브랜드(인물 없음).",
        "s8_metrics_title": "rea-video 자동 분해 결과",
        "s8_metrics": table(["항목", "값"],
            [["길이 · 해상도 · fps", "146.66초 · 1080×1920 · 30fps (9:16)"],
             ["샷 수", "23개"],
             ["자동 추정 제작 방식", "코드/템플릿 97% · CG/3D 3% — 신뢰도 0.711 (픽셀 통계만 사용, VLM 미사용)"],
             ["오버레이 검출", "자막 · 타이틀 · 텍스트 라벨 · 정적 그래픽"],
             ["오디오", "라우드니스 -19.3 dBFS · 피크 -1.2 dBFS · 음성 56% 구간(피치 약 114Hz, 남성 쪽, TTS 추정 미확정)"],
             ["음악·효과음", "126 BPM · F장조(신뢰도 0.903) · 60% 구간(6.0–144.0초) · 스톡 라이브러리 추정 · SFX 후보 20개(모두 미확정) · 컷-비트 일치 9%(우연 18%)"],
             ["밝힌 소재", "Google 공식 시연 영상 · blog.google 그래프 · OpenAI 공식 영상 · 이미지 생성 비유 그림 2장"]]),
        "s8_sources": [
            "원본 영상: <a href='https://www.youtube.com/shorts/8lliFk3Syu0' target='_blank' rel='noopener'>https://www.youtube.com/shorts/8lliFk3Syu0</a> — Solostack, 2026.12.17 공개, 146.7초.",
            "영상 설명에 적힌 출처: Google 「Pushing the frontier of natural conversations with Gemini Live 1 and Gemini Live Duplex 1」(2026-12-16) · Gemini Live API 문서 (aistudio.google.com/docs/live-api) · OpenAI 「GPT-Live-1 in the API」(2026-09-10). 영상 설명에는 체험 주소로 <code>ai.studio/live-duplex</code>가 적혀 있습니다.",
            "이 페이지는 공부 목적의 비공식 해부이며 구글·OpenAI·Solostack과 무관합니다. 벤치마크 수치·모델 카드 문구·요금·지원 국가는 영상 인용이며 독립 검증하지 않았습니다.",
            "화면은 원본 영상의 카드·도식·인용 화면을 사진이나 인물 없이 SVG로 다시 그린 것입니다(초상권). 원본 mp4는 이 사이트에 호스팅하지 않으며, 권리자의 요청이 있으면 게시를 중단하겠습니다.",
        ],
        "footer_left": "원본 영상: <a href='https://www.youtube.com/shorts/8lliFk3Syu0' target='_blank' rel='noopener'>Solostack</a><br>영상 해부: rea-video · 정리: dogebi",
        "footer_right": "수치는 영상 화면 표시 인용이며 독립 검증하지 않았습니다.<br>2026.12.18 · 스냅샷",
    },
    "en": {
        "lang": "en", "name": "English", "home": "../", "prefix": "../",
        "title": "The AI that talks over you — Gemini Live Duplex 1, a 2:27 Short torn down",
        "desc": "Shot-by-shot teardown of Solostack's 2:27 vertical Short on Gemini Live Duplex 1: how full-duplex works (0.2 s audio, 1 fps camera), Full-Duplex-Bench 88.4% vs 80.1%, the whiteboard demo, and the ChatGPT SkyDive comparison.",
        "topbar": "Video teardown note / 2026.12.18",
        "kicker": "Short teardown · Gemini Live Duplex 1 · Full duplex",
        "h1": "How an AI can<br>cut in while<br><em>you talk</em>",
        "lede": "A 2:27 vertical Short published by Solostack on 17 December 2026. It introduces Google's <b>Gemini Live Duplex 1</b> and <b>Gemini Live 1</b> (announced 16 December) and explains how full duplex differs from the old ‘walkie-talkie’ voice models — 0.2-second audio chunks and a one-frame-per-second camera feed processed on the same timeline — with illustrations and official demos.",
        "meta": [
            ("Source", "Solostack<br>“AI가 내 말을 끊고 들어온다 — 구글 Gemini Live Duplex 1, 듣는 동안에도 말하는 원리” (Shorts)"),
            ("Published", "2026.12.17 · 6,391 views (at capture)"),
            ("Video", "2:27 (146.7 s) · 1080×1920 30 fps · vertical 9:16"),
            ("Credits on screen", "Google official demo · blog.google graphs · OpenAI official video"),
        ],
        "toc": ["At a glance", "Walkie-talkie vs phone call", "Three lanes at once", "Backchannel vs interruption test", "Whiteboard demo", "Where to try it, and limits", "ChatGPT SkyDive comparison", "Production & sources"],
        "kpis": [("2:27", "Runtime (146.7 s)"), ("88.4% vs 80.1%", "Full-Duplex-Bench v1.5 (company-reported)"), ("0.2 s · 1 fps", "Audio chunks · camera frames"), ("23 shots", "rea-video automatic breakdown")],
        "s1_title": "At a glance",
        "s1_p": [
            "The video's claims: on 16 December 2026 Google released <b>Gemini Live Duplex 1</b> and <b>Gemini Live 1</b>; Duplex 1 is Google's first voice conversation model that <b>sees, listens and speaks at the same time</b>. Older models took turns like a walkie-talkie — your speech had to end and the room go quiet before they answered — whereas Duplex 1 continuously takes in your voice (0.2-second chunks) and a camera feed (one frame per second) while generating its own speech on the same timeline.",
            "So it keeps talking through backchannels like “네네” (uh-huh) and stops mid-sentence on a real interruption. It can also backchannel (“음”) or cut in first. The video uses an official demo (guessing a whiteboard drawing), a Google benchmark chart, and the official video of OpenAI's <b>ChatGPT SkyDive</b>, released two days earlier, as comparison material.",
        ],
        "s1_claims_title": "What the video claims · how this page treats it",
        "s1_claims": table(
            ["Claim", "Evidence in the video", "How this page treats it"],
            [["Two models announced (2026-12-16)", "Title card + Google blog quote “Today, we're announcing Gemini Live 1 and Gemini Live Duplex 1.”", "Quoted from screen"],
             ["See, listen and speak at once", "0:20–0:25 three cards (see/listen/speak) + “Google's first full-duplex model”", "Narration + screen quote"],
             ["0.2 s audio · 1 fps camera", "0:42–0:55 three-lane diagram", "Quoted from screen"],
             ["88.4% vs 80.1%", "Full-Duplex-Bench v1.5 four-task average chart — both figures company-reported", "Shown as-is; not independently verified"],
             ["Free in Korea via AI Studio", "Model card “Released on v1beta; Free and Paid tiers”, supported-countries list includes South Korea", "Quoted from screen"],
             ["Skydive drives your Mac; Duplex 1 converses", "OpenAI official video + narration (Skydive, 14 December)", "Narration + screen quote"]]
        ),
        "s2_title": "Turn-taking like a walkie-talkie vs a phone call",
        "s2_p": [
            "Older Google voice models worked like a <b>push-to-talk radio</b>: the AI started its reply only after you finished and went quiet, and a single “네” (yes) while it was talking cut it off mid-sentence. The UI mock shows a ‘나’ (me) lane and an ‘AI’ lane, plus the sequence <b>my speech ends → wait for silence → AI replies</b>.",
            "Duplex 1 is closer to a <b>phone call</b>. The video highlights three cases: ① I backchannel “네, 네” → it keeps talking (✓); ② I genuinely interrupt → the AI stops (■); ③ the AI itself backchannels “음” or cuts in first.",
        ],
        "s2_fig1_cap": "<b>0:38</b> Walkie-talkie turn-taking mock — the ‘나’ lane ends, the system waits for silence, then ‘AI’ answers. The top illustration from 0:31 is one of two metaphor images the description discloses as AI-generated.",
        "s2_fig2_cap": "<b>1:04</b> The three-case mock — ① my backchannel (keeps talking ✓) ② real interruption (AI stops ■) ③ AI backchannel/interruption (“음”).",
        "s2_note": "The description states that “two metaphor illustrations were made as examples with image generation.” The radio/robot scenes and this UI mock are explanatory reconstructions, not real product screens.",
        "s3_title": "Three lanes at once: 0.2 s and 1 fps",
        "s3_p": [
            "The core structure is three lanes. The <b>see lane</b> takes camera frames at one per second; the <b>hear lane</b> takes your voice in 0.2-second chunks without pause. While receiving them, the <b>speak lane</b> keeps generating its own speech. Hearing, seeing and speaking flowing side by side without stopping — that is full duplex.",
            "The official diagram at 0:44–0:55 (video: Google) overlays the three lanes on one timeline while a camera points at grapes and an orange on a wooden table. Camera frames keep arriving while it speaks, and a brief listening cue does not break the speaking lane.",
        ],
        "s3_diag_cap": "The three-lane structure redrawn — see (1 fps), hear (0.2 s chunks) and speak (continuous) running together on one timeline.",
        "s3_diag_aria": "Three-lane timeline diagram: see lane with one frame per second, hear lane with 0.2-second chunks, speak lane with a continuous waveform, all advancing on the same timeline",
        "ln_see": "See lane", "ln_see_s": "camera · 1 fps",
        "ln_hear": "Hear lane", "ln_hear_s": "audio · 0.2 s chunks",
        "ln_speak": "Speak lane", "ln_speak_s": "Gemini · continuous",
        "ln_axis": "same timeline",
        "s3_fig_cap": "<b>0:52</b> The official diagram — see lane (frames), hear lane (waveform) and speak lane (Gemini) side by side on one timeline. Video: Google.",
        "s3_note": "Concrete values such as 0.2 s and 1 fps come from the narration and the on-screen explanation; this page did not re-check Google's documentation text.",
        "s4_title": "Backchannel vs real interruption: 88.4%",
        "s4_p": [
            "The video splits the problem into two cards: backchannel is “네, 네” → keep talking, a real interruption is “아니, 잠깐만” → stop. On the test that measures how well a model tells them apart, <b>Full-Duplex-Bench v1.5</b> (four-task average, higher is better), Gemini Live Duplex 1 is presented as scoring <b>88.4%</b>.",
            "On the same test, OpenAI's <b>GPT-Live-1</b> scored <b>80.1%</b>. The video notes that OpenAI also released a simultaneous listen-and-speak voice model in September and that it scored 80.1% on the same test — and states plainly that <b>both numbers are figures each company reported</b>. The chart labels them Google-reported and OpenAI-reported.",
        ],
        "s4_fig1_cap": "<b>1:24</b> The two cards — backchannel (“네, 네” → keep talking) vs real interruption (“아니, 잠깐만” → stop).",
        "s4_chart_cap": "The 1:26 chart redrawn — Full-Duplex-Bench v1.5, four-task average, higher is better. Both figures are company-reported.",
        "s4_chart_aria": "Full-Duplex-Bench v1.5 bar chart: Gemini Live Duplex 1 88.4% (Google-reported), GPT-Live-1 80.1% (OpenAI-reported)",
        "bench_sub": "Full-Duplex-Bench v1.5 · 4-Task Average · Higher is better",
        "bench_b1": "Gemini Live Duplex 1", "bench_by1": "Google reported",
        "bench_b2": "GPT-Live-1", "bench_by2": "OpenAI reported",
        "s4_table": table(["Item", "As shown on screen"],
            [["Benchmark", "Full-Duplex-Bench v1.5 — 4-Task Average · Higher is better"],
             ["Axis", "Score % (0–100%)"],
             ["Gemini Live Duplex 1", "88.4% (Medium) — Google reported"],
             ["GPT-Live-1", "80.1% — OpenAI reported (quote card: “Full Duplex Bench v1.5 Interactivity — GPT Live 1 80.10%”)"],
             ["Footnote", "Methodology: deepmind.google/models/evals-methodology/gemini-live-duplex-1 · Graph: Google"]]),
        "s4_fig2_cap": "<b>1:26</b> Google's chart — both bars (88.4% / 80.1%) and the per-company labels. The Korean caption line below was cropped out.",
        "s4_note": "88.4% and 80.1% are each company's own reported figure. Neither the video nor this page verifies that the two numbers were measured under identical conditions or independently reproduced.",
        "s5_title": "Guessing before the drawing is done (whiteboard demo)",
        "s5_p": [
            "This is the official demo. While a person draws on a whiteboard, Gemini keeps watching and changes its guess before the drawing is finished. On-screen labels run <b>“바나나?” (banana?) → “배” (pear) → “동근 창이 있는 증기선?” (a steamship with round windows?)</b> as the sketch develops.",
            "The narration summarises Google's pitch: “It keeps watching while it talks; Google says to use it to work alongside a shared screen or as a presentation practice partner.” The camera feed keeps arriving during speech, which is what makes the scene possible.",
        ],
        "s5_fig1_cap": "<b>1:11</b> “Banana?” — the guess made partway through the drawing (video: Google).",
        "s5_fig2_cap": "<b>1:17</b> “A steamship with round windows?” — the guess near completion, with the ‘work while looking at the same screen’ chip.",
        "s5_note": "The demo is quoted from Google's official video and is an edited cut. How many guesses the model actually made between cuts is only knowable from the three phrases the video shows.",
        "s6_title": "Where to try it, and the limits: AI Studio · Gemini app",
        "s6_p": [
            "Duplex 1 can be tried free on <b>Google AI Studio</b>, and South Korea is on the supported-countries list (description: 18+, free tier allows one simultaneous conversation). The quoted model card reads “gemini-live-duplex-1: Released on v1beta; Free and Paid tiers” and the country list “… South Africa, South Korea, South Sudan, Spain …”.",
            "The limits are stated too. The same document says <b>“Optimized for English; performance … in other languages may vary.”</b> The narration adds that Korean quality may be uneven because it is still tuned for English. Meanwhile what ships in the <b>Gemini app</b> is the sibling <b>Gemini Live 1</b>, which takes turns and supports more than 70 languages.",
        ],
        "s6_fig1_cap": "<b>1:47</b> AI Studio model-card quote — v1beta, Free and Paid tiers, South Korea in the supported list, English-optimized line.",
        "s6_fig2_cap": "<b>1:52</b> Two-model comparison — Duplex 1 (Google AI Studio · simultaneous speaking · English-first · free tier: one conversation at a time) vs Gemini Live 1 (Gemini app · turn-taking).",
        "s6_note": "Korean quality and free-tier limits are quoted from the description and screen. Sign-up, age and country conditions can change — check the AI Studio page before relying on them.",
        "s7_title": "How it differs from ChatGPT SkyDive",
        "s7_p": [
            "The video devotes a section to “what is different from ChatGPT SkyDive, released two days earlier.” What is the same: both turn <b>stop-and-go exchanges into an unbroken stream</b> — SkyDive replaced one-shot screenshots with live video, Duplex 1 streams audio and camera on one timeline.",
            "What is different is <b>what the stream is used for</b>. SkyDive acts on your Mac when you ask by voice; Duplex 1 watches and listens while holding a conversation. OpenAI's official video (“OpenAI · ChatGPT SkyDive · 14 December”) and Google's (“Google · Gemini Live Duplex 1 · 16 December”) appear side by side.",
        ],
        "s7_tbl": table(["", "Gemini Live Duplex 1", "ChatGPT SkyDive"],
            [["Release date (on screen)", "16 December (Google)", "14 December (OpenAI)"],
             ["Where", "Google AI Studio", "ChatGPT (OpenAI official video)"],
             ["What the stream does", "Converses while watching and listening", "Operates your Mac by voice command"],
             ["Screen input", "Camera 1 fps + audio 0.2 s chunks", "One-shot screenshots → live video"],
             ["Same point", "Turns stop-and-go exchange into a continuous stream", "Turns stop-and-go exchange into a continuous stream"]]),
        "s7_fig_cap": "<b>1:55</b> The two official videos side by side — OpenAI ChatGPT SkyDive (14 December) and Google Gemini Live Duplex 1 (16 December).",
        "s7_note": "“Two days earlier” rests on the on-screen date labels (14 vs 16 December) and the narration. Product names and features are quoted from each company's official video and the narration; this page did not try the products.",
        "s8_title": "Production & sources",
        "s8_p": [
            "The whole 9:16 frame is the card. From the top: a <b>topic pill</b>, a <b>headline</b>, the <b>centre card</b> (official video, chart or UI mock), and a <b>white caption box</b>, sometimes with a yellow handwritten note under the card. Official videos carry a <code>영상: Google</code> / <code>영상: OpenAI</code> chip and charts carry <code>그래프: Google</code>.",
            "The description discloses its footage: “The screens use Google's official demo video and charts from the announcement post, and OpenAI's official video; the two metaphor images were made as examples with image generation.” The video ends on a terminal-window end card reading <code>solostack</code>.",
        ],
        "s8_layout_cap": "The screen template — topic pill, headline, centre card, white caption box, yellow note, credit chip.",
        "s8_layout_aria": "Vertical 9:16 card template diagram: topic pill, headline, centre card, white caption box, yellow note, credit chip, top to bottom",
        "lay_labels": [
            ["pill", "Topic pill — Google · announced 16 Dec 2026", "var(--track)"],
            ["headline", "Headline (the key sentence)", "var(--rule)"],
            ["card", "Centre card — official video / chart / UI mock (credit chip)", "var(--accent)"],
            ["caption", "White caption box — narration subtitle (cropped out here)", "var(--paper-2)"],
            ["note", "Yellow handwritten note + end card (solostack)", "var(--accent-2)"],
        ],
        "s8_end_cap": "<b>2:23</b> End card — the channel wordmark inside a terminal window (no people).",
        "s8_metrics_title": "rea-video automatic breakdown",
        "s8_metrics": table(["Item", "Value"],
            [["Runtime · size · fps", "146.66 s · 1080×1920 · 30 fps (9:16)"],
             ["Shots", "23"],
             ["Auto production guess", "code/template 97% · CG/3D 3% — confidence 0.711 (pixel statistics only, no VLM)"],
             ["Overlay detection", "Subtitles · title · text labels · static graphics"],
             ["Audio", "loudness -19.3 dBFS · peak -1.2 dBFS · voice 56% of duration (pitch ~114 Hz, male-leaning, TTS-leaning, unconfirmed)"],
             ["Music & effects", "126 BPM · F major (confidence 0.903) · 60% of duration (6.0–144.0 s) · stock-library leaning · 20 SFX candidates (all unconfirmed) · cuts on beat 9% (chance 18%)"],
             ["Disclosed footage", "Google official demo video · blog.google charts · OpenAI official video · 2 AI-generated metaphor illustrations"]]),
        "s8_sources": [
            "Original video: <a href='https://www.youtube.com/shorts/8lliFk3Syu0' target='_blank' rel='noopener'>https://www.youtube.com/shorts/8lliFk3Syu0</a> — Solostack, published 2026.12.17, 146.7 s.",
            "Sources listed in the description: Google, “Pushing the frontier of natural conversations with Gemini Live 1 and Gemini Live Duplex 1” (2026-12-16) · Gemini Live API docs (aistudio.google.com/docs/live-api) · OpenAI, “GPT-Live-1 in the API” (2026-09-10). The description lists <code>ai.studio/live-duplex</code> as the try-it URL.",
            "This page is an unofficial study teardown, unaffiliated with Google, OpenAI or Solostack. Benchmark figures, model-card wording, pricing and country availability are quoted from the video and not independently verified.",
            "Every screen is an SVG redraw of the video's cards, diagrams and quoted screens, with no photo or person in it (portrait rights). The original mp4 is not hosted here; the page will be taken down on a rights holder's request.",
        ],
        "footer_left": "Source video: <a href='https://www.youtube.com/shorts/8lliFk3Syu0' target='_blank' rel='noopener'>Solostack</a><br>Teardown: rea-video · Notes: dogebi",
        "footer_right": "Figures are quoted from the video and not independently verified.<br>2026.12.18 · snapshot",
    },
    "zh": {
        "lang": "zh", "name": "中文", "home": "../", "prefix": "../",
        "title": "AI 会打断你的话——Gemini Live Duplex 1 的 2 分 27 秒拆解",
        "desc": "逐镜头拆解 Solostack 的 2 分 27 秒竖屏短视频：Gemini Live Duplex 1 的全双工原理（0.2 秒音频、1 秒 1 帧摄像头）、Full-Duplex-Bench 88.4% 对 80.1%、白板演示，以及与 ChatGPT SkyDive 的区别。",
        "topbar": "视频拆解笔记 / 2026.12.18",
        "kicker": "短视频拆解 · Gemini Live Duplex 1 · 全双工",
        "h1": "AI 为什么能<br>打断你<br><em>的话</em>",
        "lede": "这是 Solostack 于 2026 年 12 月 17 日发布的 2 分 27 秒竖屏短视频，介绍谷歌 12 月 16 日发布的 <b>Gemini Live Duplex 1</b> 与 <b>Gemini Live 1</b>，并用图示和官方演示解释全双工与旧式“对讲机”语音模型的区别——把 0.2 秒的音频片段和每秒 1 帧的摄像头画面放在同一条时间轴上同时处理。",
        "meta": [
            ("原视频", "Solostack<br>「AI가 내 말을 끊고 들어온다 — 구글 Gemini Live Duplex 1, 듣는 동안에도 말하는 원리」（Shorts）"),
            ("发布", "2026.12.17 · 6,391 次观看（抓取时）"),
            ("视频", "2:27（146.7 秒）· 1080×1920 30fps · 竖屏 9:16"),
            ("画面标注来源", "Google 官方演示 · blog.google 图表 · OpenAI 官方视频"),
        ],
        "toc": ["速览", "对讲机式 vs 电话式", "三条线同时流动", "附和 vs 真打断测试", "白板演示", "在哪里试用与限制", "与 ChatGPT SkyDive 的区别", "制作方式与来源"],
        "kpis": [("2:27", "片长（146.7 秒）"), ("88.4% vs 80.1%", "Full-Duplex-Bench v1.5（各自公布）"), ("0.2 秒 · 1fps", "音频片段 · 摄像头帧"), ("23 个镜头", "rea-video 自动分解")],
        "s1_title": "速览",
        "s1_p": [
            "视频的主张是：谷歌在 2026 年 12 月 16 日发布 <b>Gemini Live Duplex 1</b> 与 <b>Gemini Live 1</b>，Duplex 1 是谷歌首个<b>边看、边听、边说</b>的语音对话模型。旧模型像对讲机一样轮流：必须等你说完、安静下来才回答；Duplex 1 则不停地接收你的声音（0.2 秒片段）和摄像头画面（每秒 1 帧），同时在同一时间轴上生成自己的语音。",
            "因此对“네네”（嗯嗯）这类附和它会继续说，真正被打断则会在句中停下。它也会先“음”一声附和或主动插话。视频用官方演示（猜白板画）、谷歌发布图表，以及早两天发布的 OpenAI <b>ChatGPT SkyDive</b> 官方视频作对比。",
        ],
        "s1_claims_title": "视频主张 · 本页处理方式",
        "s1_claims": table(
            ["主张", "片中依据", "本页处理"],
            [["发布两个模型（2026-12-16）", "标题卡 + Google 发布文章引用 “Today, we're announcing Gemini Live 1 and Gemini Live Duplex 1.”", "引用画面"],
             ["边看边听边说", "0:20–0:25 三张卡（看/听/说）+“谷歌首个全双工模型”", "引用旁白与画面"],
             ["0.2 秒音频 · 1fps 摄像头", "0:42–0:55 三条线图示", "引用画面"],
             ["88.4% 对 80.1%", "Full-Duplex-Bench v1.5 四项任务平均图——两个数字均为各自公布", "照录，未独立验证"],
             ["AI Studio 免费，韩国可用", "模型卡 “Released on v1beta; Free and Paid tiers”，支持国家列表含 South Korea", "引用画面"],
             ["SkyDive 操作 Mac，Duplex 1 对话", "OpenAI 官方视频 + 旁白（SkyDive 12 月 14 日）", "引用旁白与画面"]]
        ),
        "s2_title": "像对讲机一样轮流 vs 像打电话一样",
        "s2_p": [
            "旧的谷歌语音模型像<b>对讲机（PTT）</b>：要等你说完并安静下来，AI 才开始回答；它说话时你只说一句“네”，它就会把话生生截断。画面中的界面示意有“나”（我）与“AI”两条线，以及顺序 <b>我说完 → 等待安静 → AI 回答</b>。",
            "Duplex 1 更接近<b>打电话</b>。视频强调三种情况：① 我说“네, 네”附和 → 继续说话（✓）② 我真正打断 → AI 停下（■）③ AI 也会先“음”一声附和或插话。",
        ],
        "s2_fig1_cap": "<b>0:38</b> 对讲机式轮流示意——‘나’线说完后等待安静，‘AI’才回答。上方 0:31 的比喻插画是视频简介中说明的 AI 生成示例图之一。",
        "s2_fig2_cap": "<b>1:04</b> 三种情况示意——① 我附和（继续说 ✓）② 我真打断（AI 停 ■）③ AI 附和/插话（“음”）。",
        "s2_note": "视频简介写明“两张比喻图是用图像生成做的示例”。对讲机、机器人角色和这个界面示意都是解释用重绘，不是真实产品画面。",
        "s3_title": "三条线同时流动：0.2 秒与 1 秒",
        "s3_p": [
            "核心结构是三条线。<b>看</b>那条线每秒取 1 帧摄像头画面；<b>听</b>那条线把声音按 0.2 秒片段不停地送进来；在接收这些的同时，<b>说</b>那条线持续生成自己的语音。听、看、说三条线不停顿地并行流动，这就是全双工。",
            "0:44–0:55 的官方图（视频：Google）在镜头对准桌上葡萄和橙子的画面里，把三条线叠在同一条时间轴上：说话时摄像头帧照常进来，短暂的聆听提示也不会打断说话这条线。",
        ],
        "s3_diag_cap": "重绘的三线结构——看（每秒 1 帧）· 听（0.2 秒片段）· 说（连续）在同一条时间轴上同时进行。",
        "s3_diag_aria": "三线时间轴示意图：看这条线每秒 1 帧，听这条线为 0.2 秒片段，说这条线是连续波形，三条线在同一时间轴上并进",
        "ln_see": "看", "ln_see_s": "camera · 1 fps",
        "ln_hear": "听", "ln_hear_s": "audio · 0.2 s chunks",
        "ln_speak": "说", "ln_speak_s": "Gemini · continuous",
        "ln_axis": "同一时间轴",
        "s3_fig_cap": "<b>0:52</b> 官方图示——看（帧）、听（波形）、说（Gemini）并排在同一条时间轴上。视频：Google。",
        "s3_note": "0.2 秒、1 帧等具体数值来自旁白和画面说明，本页没有回到谷歌原文核对。",
        "s4_title": "附和 vs 真打断测试：88.4%",
        "s4_p": [
            "视频把两种情况做成卡片：附和是“네, 네” → 继续说；真正打断是“아니, 잠깐만” → 停下。在衡量模型能否区分二者的测试 <b>Full-Duplex-Bench v1.5</b>（四项任务平均，越高越好）中，Gemini Live Duplex 1 得到 <b>88.4%</b>。",
            "同一测试中，OpenAI 的 <b>GPT-Live-1</b> 为 <b>80.1%</b>。视频说明 OpenAI 也在 9 月推出了能同时听与说的语音模型 GPT-Live-1，同一测试 80.1%，并明确指出<b>两个分数都是各自公司公布的数字</b>。画面图表也分别标注谷歌公布与 OpenAI 公布。",
        ],
        "s4_fig1_cap": "<b>1:24</b> 两张情况卡——附和（“네, 네” → 继续说）vs 真打断（“아니, 잠깐만” → 停下）。",
        "s4_chart_cap": "按片中 1:26 图表重绘——Full-Duplex-Bench v1.5，四项任务平均，越高越好。两个数字均为各自公布。",
        "s4_chart_aria": "Full-Duplex-Bench v1.5 柱状图：Gemini Live Duplex 1 88.4%（Google 公布），GPT-Live-1 80.1%（OpenAI 公布）",
        "bench_sub": "Full-Duplex-Bench v1.5 · 4-Task Average · Higher is better",
        "bench_b1": "Gemini Live Duplex 1", "bench_by1": "Google reported",
        "bench_b2": "GPT-Live-1", "bench_by2": "OpenAI reported",
        "s4_table": table(["项目", "画面显示"],
            [["基准", "Full-Duplex-Bench v1.5 — 4-Task Average · Higher is better"],
             ["纵轴", "Score % (0–100%)"],
             ["Gemini Live Duplex 1", "88.4% (Medium) — Google 公布"],
             ["GPT-Live-1", "80.1% — OpenAI 公布（引用卡：“Full Duplex Bench v1.5 Interactivity — GPT Live 1 80.10%”）"],
             ["脚注", "Methodology: deepmind.google/models/evals-methodology/gemini-live-duplex-1 · 图表：Google"]]),
        "s4_fig2_cap": "<b>1:26</b> 谷歌公布的图表——两根柱（88.4% / 80.1%）与各自公布的标注。下方韩文字幕行已裁掉。",
        "s4_note": "88.4% 与 80.1% 是各自公司公布的数字。两个数字是否在相同条件下测得、是否有第三方复现，视频和本页都没有核实。",
        "s5_title": "画完之前就猜中（白板演示）",
        "s5_p": [
            "这是官方演示片段。有人在白板上画画，Gemini 一边看画面一边在画完之前不断改猜。画面上的标注依次为 <b>“바나나?”（香蕉？）→“배”（梨）→“동근 창이 있는 증기선?”（带圆窗的蒸汽船？）</b>。",
            "旁白总结谷歌的说法：说话时也一直在看；谷歌建议用它来一起看屏幕工作，或做演讲练习的对手。因为说话期间摄像头帧持续进来，这个场景才成立。",
        ],
        "s5_fig1_cap": "<b>1:11</b> “香蕉？”——画到一半时的猜测（视频：Google）。",
        "s5_fig2_cap": "<b>1:17</b> “带圆窗的蒸汽船？”——接近画完时的猜测，以及“边看屏幕边工作”标签。",
        "s5_note": "演示引用自谷歌官方视频，是经过剪辑的片段。剪辑之间模型实际改了几次猜测，只能从片中出现的三句话得知。",
        "s6_title": "在哪里试用与限制：AI Studio · Gemini 应用",
        "s6_p": [
            "Duplex 1 可在 <b>Google AI Studio</b> 免费试用，支持国家列表中也包含韩国（简介：18 岁以上，免费档同时只能进行 1 个对话）。画面引用的模型卡文字为 “gemini-live-duplex-1: Released on v1beta; Free and Paid tiers”，国家列表 “… South Africa, South Korea, South Sudan, Spain …”。",
            "限制也写明了。同一文档有 <b>“Optimized for English; performance … in other languages may vary.”</b>，旁白也说目前仍以英语为主，韩语质量可能不稳定。而进入 <b>Gemini 应用</b>（手机）的是同时发布的 <b>Gemini Live 1</b>，采用轮流方式，支持 70 多种语言。",
        ],
        "s6_fig1_cap": "<b>1:47</b> AI Studio 模型卡引用——v1beta、Free and Paid tiers、支持国家含 South Korea、英语优化提示。",
        "s6_fig2_cap": "<b>1:52</b> 两个模型对比——Duplex 1（Google AI Studio · 同时说与听 · 以英语为主 · 免费档同时 1 个对话）vs Gemini Live 1（Gemini 应用 · 轮流方式）。",
        "s6_note": "韩语质量与免费档额度引自视频简介与画面。注册、年龄与国家条件可能变化，实际使用前请以 AI Studio 页面为准。",
        "s7_title": "与 ChatGPT SkyDive 的区别",
        "s7_p": [
            "视频专门用一节讲“与早两天发布的 ChatGPT SkyDive 有什么不同”。相同点是<b>把断断续续的来回变成不断的流</b>——Skydive 把一张张截屏换成了实时视频，Duplex 1 把音频和摄像头放在同一时间轴上流动。",
            "不同点是<b>用这个流做什么</b>：Skydive 听你指令替你操作 Mac；Duplex 1 边看边听地和你对话。画面并排出现 OpenAI 官方视频（“OpenAI · ChatGPT SkyDive · 12 月 14 日”）与 Google 官方视频（“Google · Gemini Live Duplex 1 · 12 月 16 日”）。",
        ],
        "s7_tbl": table(["项目", "Gemini Live Duplex 1", "ChatGPT SkyDive"],
            [["发布日期（画面）", "12 月 16 日（Google）", "12 月 14 日（OpenAI）"],
             ["使用入口", "Google AI Studio", "ChatGPT（OpenAI 官方视频）"],
             ["这个流做什么", "边看边听地对话", "听指令替你操作 Mac"],
             ["画面输入", "摄像头 1fps + 音频 0.2 秒片段", "一张张截屏 → 实时视频"],
             ["相同点", "把断断续续的来回变成不断的流", "把断断续续的来回变成不断的流"]]),
        "s7_fig_cap": "<b>1:55</b> 两段官方视频对比——OpenAI ChatGPT SkyDive（12 月 14 日）与 Google Gemini Live Duplex 1（12 月 16 日）。",
        "s7_note": "“早两天”依据画面日期（12 月 14 日 vs 16 日）与旁白。产品名与功能说明引自各自官方视频与旁白，本页没有实际试用。",
        "s8_title": "制作方式与来源",
        "s8_p": [
            "整个 9:16 竖屏就是一张卡。自上而下是：<b>主题胶囊</b> · <b>标题</b> · <b>中央卡片</b>（官方视频、图表或界面示意）· <b>白色字幕框</b>，卡片下有时还有黄色手写备注。官方视频带 <code>영상: Google</code> / <code>영상: OpenAI</code> 标注，图表带 <code>그래프: Google</code>。",
            "简介说明了素材：“画面使用谷歌官方演示视频和发布文章中的图表，以及 OpenAI 官方视频；两张比喻图是用图像生成做的示例。”片尾是终端窗口样式的 <code>solostack</code> 结束卡。",
        ],
        "s8_layout_cap": "画面模板——主题胶囊 · 标题 · 中央卡片 · 白色字幕框 · 黄色备注 · 来源标签。",
        "s8_layout_aria": "9:16 竖屏卡片模板示意图：自上而下为主题胶囊、标题、中央卡片、白色字幕框、黄色备注、来源标签",
        "lay_labels": [
            ["pill", "主题胶囊 — Google · 2026 年 12 月 16 日发布", "var(--track)"],
            ["headline", "标题（核心句）", "var(--rule)"],
            ["card", "中央卡片 — 官方视频 / 图表 / 界面示意（来源标签）", "var(--accent)"],
            ["caption", "白色字幕框 — 旁白字幕（本页已裁掉）", "var(--paper-2)"],
            ["note", "黄色手写备注 + 结束卡（solostack）", "var(--accent-2)"],
        ],
        "s8_end_cap": "<b>2:23</b> 结束卡——终端窗口样式的频道标识（无人物）。",
        "s8_metrics_title": "rea-video 自动分解结果",
        "s8_metrics": table(["项目", "数值"],
            [["时长 · 分辨率 · 帧率", "146.66 秒 · 1080×1920 · 30fps（9:16）"],
             ["镜头数", "23 个"],
             ["自动推断制作方式", "代码/模板 97% · CG/3D 3%——置信度 0.711（仅像素统计，未用 VLM）"],
             ["检测到的叠加层", "字幕 · 标题 · 文字标签 · 静态图形"],
             ["音频", "响度 -19.3 dBFS · 峰值 -1.2 dBFS · 人声占 56% 时长（音高约 114Hz，偏男声，TTS 推断未确定）"],
             ["音乐与音效", "126 BPM · F 大调（置信度 0.903）· 占 60% 时长（6.0–144.0 秒）· 推测为曲库音乐 · 音效候选 20 个（均未确定）· 切点踩拍 9%（随机 18%）"],
             ["公开的素材", "Google 官方演示视频 · blog.google 图表 · OpenAI 官方视频 · 2 张图像生成比喻图"]]),
        "s8_sources": [
            "原视频：<a href='https://www.youtube.com/shorts/8lliFk3Syu0' target='_blank' rel='noopener'>https://www.youtube.com/shorts/8lliFk3Syu0</a>——Solostack，2026.12.17 发布，146.7 秒。",
            "简介列出的来源：Google「Pushing the frontier of natural conversations with Gemini Live 1 and Gemini Live Duplex 1」(2026-12-16) · Gemini Live API 文档（aistudio.google.com/docs/live-api）· OpenAI「GPT-Live-1 in the API」(2026-09-10)。简介还给出体验地址 <code>ai.studio/live-duplex</code>。",
            "本页为学习目的的非官方拆解，与谷歌、OpenAI、Solostack 无关。基准数值、模型卡文案、价格与支持国家均引用自视频，未经独立验证。",
            "帧图取自原视频，已裁掉顶部主题胶囊/标题与底部字幕框。本网站不托管原 mp4；如权利方提出要求，将撤下帧图。",
        ],
        "footer_left": "原视频：<a href='https://www.youtube.com/shorts/8lliFk3Syu0' target='_blank' rel='noopener'>Solostack</a><br>拆解：rea-video · 整理：dogebi",
        "footer_right": "数值引用自视频画面，未经独立验证。<br>2026.12.18 · 快照",
    },
    "ja": {
        "lang": "ja", "name": "日本語", "home": "../", "prefix": "../",
        "title": "AI が話を遮って入ってくる — Gemini Live Duplex 1、2 分 27 秒の解剖",
        "desc": "Solostack の 2 分 27 秒縦型ショートをショット別に解剖：Gemini Live Duplex 1 のフルデュプレックス原理（0.2 秒音声・1 秒 1 フレームのカメラ）、Full-Duplex-Bench 88.4% 対 80.1%、ホワイトボードのデモ、ChatGPT SkyDive との比較。",
        "topbar": "動画解剖ノート / 2026.12.18",
        "kicker": "ショート解剖 · Gemini Live Duplex 1 · フルデュプレックス",
        "h1": "AI が話に<br>割り込んでくる<br><em>仕組み</em>",
        "lede": "Solostack が 2026 年 12 月 17 日に公開した 2 分 27 秒の縦型ショートです。Google が 12 月 16 日に発表した <b>Gemini Live Duplex 1</b> と <b>Gemini Live 1</b> を紹介し、フルデュプレックスが従来の「トランシーバー型」音声モデルと何が違うのか——0.2 秒の音声断片と毎秒 1 フレームのカメラ映像を同じ時間軸で処理する構造——を図と公式デモで説明します。",
        "meta": [
            ("元動画", "Solostack<br>「AI가 내 말을 끊고 들어온다 — 구글 Gemini Live Duplex 1, 듣는 동안에도 말하는 원리」（Shorts）"),
            ("公開", "2026.12.17 · 6,391 回視聴（取得時点）"),
            ("動画", "2:27（146.7 秒）· 1080×1920 30fps · 縦 9:16"),
            ("画面クレジット", "Google 公式デモ · blog.google のグラフ · OpenAI 公式映像"),
        ],
        "toc": ["ひと目で", "トランシーバー式 vs 電話式", "3 本の線が同時に流れる", "相槌 vs 本物の割り込みテスト", "ホワイトボードのデモ", "試せる場所と限界", "ChatGPT SkyDive との違い", "制作方法・出典"],
        "kpis": [("2:27", "尺（146.7 秒）"), ("88.4% vs 80.1%", "Full-Duplex-Bench v1.5（各社発表）"), ("0.2 秒 · 1fps", "音声断片 · カメラフレーム"), ("23 ショット", "rea-video の自動分解")],
        "s1_title": "ひと目で",
        "s1_p": [
            "動画の主張はこうです。Google が 2026 年 12 月 16 日に <b>Gemini Live Duplex 1</b> と <b>Gemini Live 1</b> を公開し、Duplex 1 は<b>見る・聞く・話すを同時に</b>行う Google 初の音声会話モデルである、と。従来のモデルはトランシーバーのように順番を守り、話し終わって静かになってから答えますが、Duplex 1 は自分の声（0.2 秒の断片）とカメラ映像（毎秒 1 フレーム）を絶え間なく受け取りながら、同じ時間軸で自分の発話を作り続けます。",
            "だから「네네」のような相槌には話を続け、本当に割り込まれると文の途中で止まります。AI 側が「음」と相槌を打ったり、先に割り込んだりもします。動画は公式デモ（ホワイトボードの絵当て）、Google の発表グラフ、そして 2 日前に出た OpenAI <b>ChatGPT SkyDive</b> の公式映像を比較素材に使います。",
        ],
        "s1_claims_title": "動画の主張 · 本ページでの扱い",
        "s1_claims": table(
            ["主張", "動画内の根拠", "本ページの扱い"],
            [["2 モデルを公開（2026-12-16）", "タイトルカード + Google 発表記事の引用 “Today, we're announcing Gemini Live 1 and Gemini Live Duplex 1.”", "画面を引用"],
             ["見て・聞いて・話すを同時に", "0:20–0:25 の 3 カード（見る／聞く／話す）+「Google 初のフルデュプレックスモデル」", "ナレーションと画面を引用"],
             ["0.2 秒音声 · 1fps カメラ", "0:42–0:55 の 3 本線の図", "画面を引用"],
             ["88.4% 対 80.1%", "Full-Duplex-Bench v1.5 の 4 タスク平均グラフ — どちらも各社発表", "そのまま記載、独自検証なし"],
             ["AI Studio で無料、韓国も可", "モデルカード “Released on v1beta; Free and Paid tiers”、対応国リストに South Korea", "画面を引用"],
             ["SkyDive は Mac を操作、Duplex 1 は会話", "OpenAI 公式映像 + ナレーション（SkyDive は 12 月 14 日）", "ナレーションと画面を引用"]]
        ),
        "s2_title": "トランシーバーの順番守り vs 電話のように",
        "s2_p": [
            "従来の Google 音声モデルは<b>トランシーバー（PTT）</b>のように動きました。話し終わって静かになってから AI が答え始め、AI が話している最中に「네」と一言言うだけで、その話を途中で切っていました。画面の UI モックは「나」（私）と「AI」の 2 本の線、そして <b>私の発話が終わる → 静かになるのを待つ → AI が答える</b>順序を示します。",
            "Duplex 1 は<b>電話</b>に近いです。動画は 3 つの場合を強調します。① 私が「네, 네」と相槌 → 話し続ける（✓）② 私が本当に割り込む → AI が止まる（■）③ AI から先に「음」と相槌したり割り込んだりもする。",
        ],
        "s2_fig1_cap": "<b>0:38</b> トランシーバー式の順番守りモック — 「나」の線が終わり、静かになるのを待ってから「AI」が答えます。上部 0:31 の比喩イラストは、説明欄で画像生成の例と明記された 2 枚のうちの 1 枚です。",
        "s2_fig2_cap": "<b>1:04</b> 3 つの場合のモック — ① 私の相槌（話し続ける ✓）② 本物の割り込み（AI が停止 ■）③ AI の相槌・割り込み（「음」）。",
        "s2_note": "説明欄は「比喩の絵 2 枚は画像生成で作った例」と明記しています。トランシーバー・ロボットの場面とこの UI モックは実際の製品画面ではなく、説明用の再現です。",
        "s3_title": "3 本の線が同時に流れる：0.2 秒と 1 秒",
        "s3_p": [
            "中心の構造は 3 本の線です。<b>見る線</b>はカメラ映像を毎秒 1 フレーム、<b>聞く線</b>は自分の声を 0.2 秒の断片で絶え間なく受け取ります。それを受け取りながら、<b>話す線</b>は自分の発話を作り続けます。聞く線・見る線・話す線が止まらず並んで流れるのがフルデュプレックスです。",
            "0:44–0:55 の公式図（映像：Google）は、机の上のブドウとオレンジをカメラで映す場面で 3 本の線を同じ時間軸に重ねて示します。話している最中もカメラのフレームは届き続け、短い聞き取りの合図が入っても話す線は途切れません。",
        ],
        "s3_diag_cap": "3 本の線の構造を描き直した図 — 見る線（毎秒 1 フレーム）・聞く線（0.2 秒の断片）・話す線（連続）が同じ時間軸上で同時に流れます。",
        "s3_diag_aria": "3 本の線のタイムライン図：見る線は毎秒 1 フレーム、聞く線は 0.2 秒の断片、話す線は途切れない波形で、3 本が同じ時間軸を同時に進む",
        "ln_see": "見る線", "ln_see_s": "camera · 1 fps",
        "ln_hear": "聞く線", "ln_hear_s": "audio · 0.2 s chunks",
        "ln_speak": "話す線", "ln_speak_s": "Gemini · continuous",
        "ln_axis": "同じ時間軸",
        "s3_fig_cap": "<b>0:52</b> 公式図 — 見る線（フレーム）、聞く線（波形）、話す線（Gemini）が 1 本のタイムラインに並びます。映像：Google。",
        "s3_note": "0.2 秒・1fps などの具体的な値はナレーションと画面の説明に基づき、本ページは Google の文書原文を再確認していません。",
        "s4_title": "相槌 vs 本物の割り込みテスト：88.4%",
        "s4_p": [
            "動画は 2 つの場合をカードに分けます。相槌は「네, 네」→ 話し続ける、本物の割り込みは「아니, 잠깐만」→ 止まる。この区別をどれだけ正しく判定できるかを測るテスト <b>Full-Duplex-Bench v1.5</b>（4 タスク平均、高いほど良い）で、Gemini Live Duplex 1 は <b>88.4%</b> を出したと紹介します。",
            "同じテストで OpenAI の <b>GPT-Live-1</b> は <b>80.1%</b> でした。動画は「OpenAI も 9 月に同時に聞いて話す音声モデル GPT-Live-1 を出し、同じテストで 80.1% だった」と述べ、<b>どちらの点数も各社が発表した数字</b>だと明確に書いています。画面のグラフも Google 発表・OpenAI 発表とそれぞれラベルします。",
        ],
        "s4_fig1_cap": "<b>1:24</b> 2 つの場合のカード — 相槌（「네, 네」→ 話し続ける）vs 本物の割り込み（「아니, 잠깐만」→ 止まる）。",
        "s4_chart_cap": "1:26 のグラフを描き直したもの — Full-Duplex-Bench v1.5、4 タスク平均、高いほど良い。どちらの数字も各社発表。",
        "s4_chart_aria": "Full-Duplex-Bench v1.5 の棒グラフ：Gemini Live Duplex 1 88.4%（Google 発表）、GPT-Live-1 80.1%（OpenAI 発表）",
        "bench_sub": "Full-Duplex-Bench v1.5 · 4-Task Average · Higher is better",
        "bench_b1": "Gemini Live Duplex 1", "bench_by1": "Google reported",
        "bench_b2": "GPT-Live-1", "bench_by2": "OpenAI reported",
        "s4_table": table(["項目", "画面表示"],
            [["ベンチマーク", "Full-Duplex-Bench v1.5 — 4-Task Average · Higher is better"],
             ["軸", "Score % (0–100%)"],
             ["Gemini Live Duplex 1", "88.4% (Medium) — Google 発表"],
             ["GPT-Live-1", "80.1% — OpenAI 発表（引用カード：“Full Duplex Bench v1.5 Interactivity — GPT Live 1 80.10%”）"],
             ["脚注", "Methodology: deepmind.google/models/evals-methodology/gemini-live-duplex-1 · グラフ：Google"]]),
        "s4_fig2_cap": "<b>1:26</b> Google 発表のグラフ — 2 本の棒（88.4% / 80.1%）と各社発表の表示。下の韓国語キャプション行は切り落としています。",
        "s4_note": "88.4% と 80.1% は各社が発表した数字です。同じ条件で測ったものか、第三者が再現したかは、動画も本ページも確認していません。",
        "s5_title": "描き終わる前に当てる（ホワイトボードのデモ）",
        "s5_p": [
            "公式デモの場面です。人がホワイトボードに絵を描いている間、Gemini は画面を見続け、完成前に推測を変えながら当てます。画面には <b>「바나나?」（バナナ？）→「배」（梨）→「동근 창이 있는 증기선?」（丸い窓のある蒸気船？）</b> の順で推測が切り替わる字幕が付きます。",
            "ナレーションは「話している間もずっと見ています。画面を一緒に見ながら作業したり、プレゼン練習の相手に使うよう Google は説明しています」とまとめます。発話中もカメラのフレームが届き続けるからこそ成り立つ場面です。",
        ],
        "s5_fig1_cap": "<b>1:11</b> 「バナナ？」— 描いている途中に出た推測（映像：Google）。",
        "s5_fig2_cap": "<b>1:17</b> 「丸い窓のある蒸気船？」— ほぼ描き終わり時の推測と「画面を一緒に見ながら作業」チップ。",
        "s5_note": "デモは Google 公式映像からの引用で、編集されたカットです。カットの間にモデルが実際に何回推測を変えたかは、動画に出る 3 つの文からしか分かりません。",
        "s6_title": "試せる場所と限界：AI Studio · Gemini アプリ",
        "s6_p": [
            "Duplex 1 は <b>Google AI Studio</b> で無料で試せ、韓国も対応国リストに含まれます（説明欄：18 歳以上、無料枠は同時に 1 会話）。画面に引用されたモデルカードは “gemini-live-duplex-1: Released on v1beta; Free and Paid tiers”、対応国 “… South Africa, South Korea, South Sudan, Spain …” です。",
            "限界も触れています。同じ文書に <b>“Optimized for English; performance … in other languages may vary.”</b> があり、ナレーションは「まだ英語向けなので韓国語は品質が安定しないことがある」と述べます。一方、<b>Gemini アプリ</b>（スマホ）に入ったのは同時発表の <b>Gemini Live 1</b> で、順番を守る方式、70 を超える言語に対応します。",
        ],
        "s6_fig1_cap": "<b>1:47</b> AI Studio のモデルカード引用 — v1beta、Free and Paid tiers、対応国に South Korea、英語最適化の文言。",
        "s6_fig2_cap": "<b>1:52</b> 2 モデル比較 — Duplex 1（Google AI Studio · 同時に話す/聞く · 英語中心 · 無料枠は同時 1 会話）vs Gemini Live 1（Gemini アプリ · 順番を守る方式）。",
        "s6_note": "韓国語の品質と無料枠の上限は説明欄と画面の引用です。登録・年齢・国の条件は変わりうるので、実際に使う前に AI Studio の画面で確認してください。",
        "s7_title": "ChatGPT SkyDive との違い",
        "s7_p": [
            "動画は「2 日前に出た ChatGPT SkyDive と何が違うのか」を別に扱います。同じ点は<b>途切れ途切れのやり取りを途切れない流れに変えたこと</b>——SkyDive は 1 枚ずつ送っていた画面をリアルタイム映像に変え、Duplex 1 は音声とカメラを同じ時間軸で流します。",
            "違うのは<b>その流れで何をするか</b>。SkyDive は声で頼むと私の Mac を代わりに操作する機能で、Duplex 1 は見て聞きながら言葉をやり取りします。画面には OpenAI 公式映像（“OpenAI · ChatGPT SkyDive · 12 月 14 日”）と Google 公式映像（“Google · Gemini Live Duplex 1 · 12 月 16 日”）が並びます。",
        ],
        "s7_tbl": table(["項目", "Gemini Live Duplex 1", "ChatGPT SkyDive"],
            [["公開日（画面表記）", "12 月 16 日（Google）", "12 月 14 日（OpenAI）"],
             ["使う場所", "Google AI Studio", "ChatGPT（OpenAI 公式映像）"],
             ["流れですること", "見て聞きながら会話する", "声で頼むと Mac を代わりに操作"],
             ["画面入力", "カメラ 1fps + 音声 0.2 秒断片", "1 枚ずつのスクショ → リアルタイム映像"],
             ["同じ点", "途切れ途切れのやり取りを途切れない流れに変える", "途切れ途切れのやり取りを途切れない流れに変える"]]),
        "s7_fig_cap": "<b>1:55</b> 2 本の公式映像の比較 — OpenAI ChatGPT SkyDive（12 月 14 日）と Google Gemini Live Duplex 1（12 月 16 日）。",
        "s7_note": "「2 日前」は画面の日付表記（12 月 14 日 vs 16 日）とナレーションに基づきます。製品名・機能説明は各社の公式映像とナレーションからの引用で、本ページでは試していません。",
        "s8_title": "制作方法・出典",
        "s8_p": [
            "9:16 の縦画面全体が 1 枚のカードです。上から <b>トピックのピル</b>・<b>見出し</b>・<b>中央のカード</b>（公式映像・グラフ・UI モック）・<b>白の字幕ボックス</b>の順で、カードの下に黄色の手書きメモが付くこともあります。公式映像には <code>영상: Google</code> / <code>영상: OpenAI</code>、グラフには <code>그래프: Google</code> のクレジットが入ります。",
            "説明欄は素材を明記します。「画面は Google の公式デモ映像と発表記事のグラフ、OpenAI の公式映像を使い、比喩の絵 2 枚は画像生成で作った例です。」最後はターミナル風の <code>solostack</code> エンドカードで終わります。",
        ],
        "s8_layout_cap": "画面テンプレート — トピックのピル、見出し、中央カード、白の字幕ボックス、黄色のメモ、クレジットチップ。",
        "s8_layout_aria": "9:16 縦型カードのテンプレート図：上からトピックのピル、見出し、中央カード、白の字幕ボックス、黄色のメモ、クレジットチップ",
        "lay_labels": [
            ["pill", "トピックのピル — Google · 2026 年 12 月 16 日発表", "var(--track)"],
            ["headline", "見出し（核心の一文）", "var(--rule)"],
            ["card", "中央カード — 公式映像 / グラフ / UI モック（クレジットチップ）", "var(--accent)"],
            ["caption", "白の字幕ボックス — ナレーション字幕（本ページではクロップ）", "var(--paper-2)"],
            ["note", "黄色の手書きメモ + エンドカード（solostack）", "var(--accent-2)"],
        ],
        "s8_end_cap": "<b>2:23</b> エンドカード — ターミナル風のチャンネルロゴ（人物なし）。",
        "s8_metrics_title": "rea-video の自動分解結果",
        "s8_metrics": table(["項目", "値"],
            [["尺 · 解像度 · fps", "146.66 秒 · 1080×1920 · 30fps（9:16）"],
             ["ショット数", "23"],
             ["制作方法の自動推定", "コード/テンプレート 97% · CG/3D 3% — 信頼度 0.711（画素統計のみ、VLM 未使用）"],
             ["検出したオーバーレイ", "字幕 · タイトル · テキストラベル · 静的グラフィック"],
             ["音声", "ラウドネス -19.3 dBFS · ピーク -1.2 dBFS · 音声 56% の区間（ピッチ約 114Hz、男性寄り、TTS 推定は未確定）"],
             ["音楽・効果音", "126 BPM · ヘ長調（信頼度 0.903）· 60% の区間（6.0–144.0 秒）· ストック音楽の推定 · SFX 候補 20 件（すべて未確定）· カットと拍の一致 9%（偶然 18%）"],
             ["明記された素材", "Google 公式デモ映像 · blog.google のグラフ · OpenAI 公式映像 · 画像生成の比喩図 2 枚"]]),
        "s8_sources": [
            "元動画：<a href='https://www.youtube.com/shorts/8lliFk3Syu0' target='_blank' rel='noopener'>https://www.youtube.com/shorts/8lliFk3Syu0</a> — Solostack、2026.12.17 公開、146.7 秒。",
            "説明欄に書かれた出典：Google「Pushing the frontier of natural conversations with Gemini Live 1 and Gemini Live Duplex 1」(2026-12-16) · Gemini Live API ドキュメント（aistudio.google.com/docs/live-api）· OpenAI「GPT-Live-1 in the API」(2026-09-10)。説明欄には体験用の URL <code>ai.studio/live-duplex</code> があります。",
            "本ページは学習目的の非公式な解剖で、Google・OpenAI・Solostack とは関係ありません。ベンチマークの数値・モデルカードの文言・料金・対応国は動画からの引用で、独自検証はしていません。",
            "フレームは元動画から切り出し、上部のピル/見出しと下部の字幕ボックスを除いた引用画像です。元の mp4 は本サイトでホストしていません。権利者の要請があればフレームを削除します。",
        ],
        "footer_left": "元動画：<a href='https://www.youtube.com/shorts/8lliFk3Syu0' target='_blank' rel='noopener'>Solostack</a><br>解剖：rea-video · 整理：dogebi",
        "footer_right": "数値は動画の画面表示を引用したもので、独自検証はしていません。<br>2026.12.18 · スナップショット",
    },
}


CAPS = {
    "ko": {
        "s1_fig_cap": "<b>0:14</b> 타이틀 카드 — Google 발표 글 인용 “Today, we're announcing Gemini Live 1 and Gemini Live Duplex 1.”",
        "s3_cards_cap": "<b>0:22</b> 세 카드 — 보기 · 듣기 · 말하기. “세 가지가 한꺼번에”라는 설명과 함께 나옵니다.",
    },
    "en": {
        "s1_fig_cap": "<b>0:14</b> Title card — Google's announcement quote “Today, we're announcing Gemini Live 1 and Gemini Live Duplex 1.”",
        "s3_cards_cap": "<b>0:22</b> The three cards — see, listen, speak — shown with the line “all three at once.”",
    },
    "zh": {
        "s1_fig_cap": "<b>0:14</b> 标题卡——Google 发布文章引用 “Today, we're announcing Gemini Live 1 and Gemini Live Duplex 1.”",
        "s3_cards_cap": "<b>0:22</b> 三张卡——看、听、说，配“三件事同时进行”的说明。",
    },
    "ja": {
        "s1_fig_cap": "<b>0:14</b> タイトルカード — Google 発表記事の引用 “Today, we're announcing Gemini Live 1 and Gemini Live Duplex 1.”",
        "s3_cards_cap": "<b>0:22</b> 3 枚のカード — 見る・聞く・話す。「3 つが同時に」の説明とともに出ます。",
    },
}


def redrawn(spec, cap, code):
    return (f'<div class="chartwrap">{scene(spec, "Gemini Live Duplex diagram")}'
            f'<p class="chartcap">{cap} {RESUF[code]}</p></div>')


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
{redrawn(SPECS["title"], CAPS[code]["s1_fig_cap"], code)}
</section>'''

    s2 = f'''<section id="s2">
<p class="kicker">02</p>
<h2>{esc(d["s2_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s2_p"])}
{redrawn(SPECS["ptt-ui"], d["s2_fig1_cap"], code)}
{redrawn(SPECS["interrupt-ui"], d["s2_fig2_cap"], code)}
<p class="note">{d["s2_note"]}</p>
</section>'''

    s3 = f'''<section id="s3">
<p class="kicker">03</p>
<h2>{esc(d["s3_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s3_p"])}
{redrawn(SPECS["three-cards"], CAPS[code]["s3_cards_cap"], code)}
<div class="chartwrap">{lanes_svg(d, d["s3_diag_aria"])}<p class="chartcap">{esc(d["s3_diag_cap"])}</p></div>
{redrawn(SPECS["three-tracks"], d["s3_fig_cap"], code)}
<p class="note">{d["s3_note"]}</p>
</section>'''

    s4 = f'''<section id="s4">
<p class="kicker">04</p>
<h2>{esc(d["s4_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s4_p"])}
{redrawn(SPECS["interrupt-cards"], d["s4_fig1_cap"], code)}
<div class="chartwrap">{bench_svg(d, d["s4_chart_aria"])}<p class="chartcap">{esc(d["s4_chart_cap"])}</p></div>
{d["s4_table"]}

<p class="note">{d["s4_note"]}</p>
</section>'''

    s5 = f'''<section id="s5">
<p class="kicker">05</p>
<h2>{esc(d["s5_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s5_p"])}
{redrawn(SPECS["whiteboard-1"], d["s5_fig1_cap"], code)}
{redrawn(SPECS["whiteboard-2"], d["s5_fig2_cap"], code)}
<p class="note">{d["s5_note"]}</p>
</section>'''

    s6 = f'''<section id="s6">
<p class="kicker">06</p>
<h2>{esc(d["s6_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s6_p"])}
{redrawn(SPECS["english-card"], d["s6_fig1_cap"], code)}
{redrawn(SPECS["live1-table"], d["s6_fig2_cap"], code)}
<p class="note">{d["s6_note"]}</p>
</section>'''

    s7 = f'''<section id="s7">
<p class="kicker">07</p>
<h2>{esc(d["s7_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s7_p"])}
{d["s7_tbl"]}
{redrawn(SPECS["skydive-two"], d["s7_fig_cap"], code)}
<p class="note">{d["s7_note"]}</p>
</section>'''

    s8 = f'''<section id="s8">
<p class="kicker">08</p>
<h2>{esc(d["s8_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s8_p"])}
<div class="chartwrap">{layout_svg(d, d["s8_layout_aria"])}<p class="chartcap">{esc(d["s8_layout_cap"])}</p></div>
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
