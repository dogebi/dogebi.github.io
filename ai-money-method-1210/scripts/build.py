#!/usr/bin/env python3
"""Build the 4-language teardown site for https://youtu.be/eg0GmOVGcJM.
Paper editorial sheet (yt-video-teardown-site v1.7.3): all visuals inline SVG, no photos."""
import html
import pathlib
import re

BASE = pathlib.Path(__file__).resolve().parent.parent
DATE = "2026.12.18"
SLUG = "ai-money-method-1210"
VIDEO_ID = "eg0GmOVGcJM"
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

SANS = "system-ui,'Malgun Gothic',sans-serif"
MONO = "ui-monospace,Consolas,monospace"


def flow_svg(d, aria):
    """Harness / loop / graph chips -> absorbed by frontier models."""
    W, H = 920, 210
    p = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}" xmlns="http://www.w3.org/2000/svg">']
    p.append(f'<text x="10" y="24" font-family="{MONO}" font-size="12.5" fill="var(--ink-3)">{esc(d["flow_sub"])}</text>')
    for i, t in enumerate(d["flow_chips"]):
        x = 20 + i * 148
        p.append(f'<rect x="{x}" y="60" width="132" height="76" rx="12" fill="var(--card)" stroke="var(--rule)" stroke-width="1.6"/>')
        p.append(f'<text x="{x+66}" y="106" text-anchor="middle" font-family="{SANS}" font-size="18" font-weight="700" fill="var(--ink)">{esc(t)}</text>')
    p.append('<path d="M472 98 h64" stroke="var(--ink-3)" stroke-width="2"/>')
    p.append('<path d="M544 98 l-10 -5 v10 z" fill="var(--ink-3)"/>')
    p.append('<rect x="562" y="54" width="338" height="88" rx="12" fill="var(--accent)" opacity="0.16"/>')
    p.append(f'<rect x="562" y="54" width="338" height="88" rx="12" fill="none" stroke="var(--accent)" stroke-width="2"/>')
    p.append(f'<text x="588" y="92" font-family="{SANS}" font-size="19" font-weight="700" fill="var(--accent)">{esc(d["flow_right"])}</text>')
    p.append(f'<text x="588" y="122" font-family="{SANS}" font-size="13.5" fill="var(--ink-2)">{esc(d["flow_right2"])}</text>')
    p.append(f'<text x="10" y="{H-24}" font-family="{SANS}" font-size="13.5" font-weight="600" fill="var(--ink)">{esc(d["flow_note"])}</text>')
    p.append('</svg>')
    return ''.join(p)


def stairs_svg(d, aria):
    """Rising staircase: start -> steps -> ambitious goal."""
    W, H = 920, 330
    p = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}" xmlns="http://www.w3.org/2000/svg">']
    p.append(f'<text x="10" y="24" font-family="{MONO}" font-size="12.5" fill="var(--ink-3)">{esc(d["stairs_sub"])}</text>')
    bw, bh_gap, base = 112, 18, 268
    for i in range(6):
        x = 36 + i * (bw + 14)
        h = 44 + i * 30
        y = base - h
        last = (i == 5)
        fill = "var(--accent)" if last else "var(--paper-2)"
        op = "0.85" if last else "1"
        p.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{h}" rx="8" fill="{fill}" opacity="{op}" stroke="{"var(--accent)" if last else "var(--rule)"}" stroke-width="1.6"/>')
        p.append(f'<text x="{x+bw/2:.0f}" y="{y-12}" text-anchor="middle" font-family="{SANS}" font-size="14" font-weight="700" fill="{"var(--accent)" if last else "var(--ink-2)"}">{esc(d["stairs_labels"][i])}</text>')
    p.append(f'<text x="10" y="{H-14}" font-family="{SANS}" font-size="13" fill="var(--ink-2)">{esc(d["stairs_note"])}</text>')
    p.append('</svg>')
    return ''.join(p)


def sandwich_svg(d, aria):
    """Exploded sandwich stack from bread top to bread bottom with ingredient labels."""
    W, H = 920, 380
    p = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}" xmlns="http://www.w3.org/2000/svg">']
    p.append(f'<text x="10" y="24" font-family="{MONO}" font-size="12.5" fill="var(--ink-3)">{esc(d["sw_sub"])}</text>')
    layers = d["sw_layers"]  # list of (label, side)
    cy = 56
    widths = [300, 336, 352, 344, 328, 360, 296]
    fills = ["var(--accent)", "var(--accent-2)", "var(--ink-3)", "var(--accent)", "var(--ink-3)", "var(--accent-2)", "var(--accent)"]
    for i, lab in enumerate(layers):
        w = widths[i % len(widths)]
        x = 90 + (360 - w) / 2
        p.append(f'<rect x="{x:.0f}" y="{cy}" width="{w}" height="24" rx="10" fill="{fills[i]}" opacity="0.55" stroke="var(--rule)" stroke-width="1"/>')
        # leader to label column
        p.append(f'<line x1="{x+w:.0f}" y1="{cy+12}" x2="520" y2="{cy+12}" stroke="var(--rule)" stroke-width="1.1"/>')
        p.append(f'<circle cx="{x+w:.0f}" cy="{cy+12}" r="3" fill="var(--ink-3)"/>')
        p.append(f'<text x="534" y="{cy+17}" font-family="{SANS}" font-size="15" fill="var(--ink-2)">{esc(lab)}</text>')
        cy += 36
    # right column note
    p.append(f'<text x="700" y="90" font-family="{SANS}" font-size="14" font-weight="700" fill="var(--ink)">{esc(d["sw_col1"])}</text>')
    for j, t in enumerate(d["sw_tune"]):
        p.append(f'<text x="700" y="{122 + j*30}" font-family="{SANS}" font-size="14.5" fill="var(--ink-2)">· {esc(t)}</text>')
    p.append(f'<text x="10" y="{H-14}" font-family="{SANS}" font-size="13" fill="var(--ink-2)">{esc(d["sw_note"])}</text>')
    p.append('</svg>')
    return ''.join(p)


def loop_svg(d, aria, top, right, bottom, left, center, note, sub):
    W, H = 920, 356
    cx, cy, r = 460, 160, 100
    p = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}" xmlns="http://www.w3.org/2000/svg">']
    p.append(f'<text x="10" y="24" font-family="{MONO}" font-size="12.5" fill="var(--ink-3)">{esc(sub)}</text>')
    # circular arrows
    p.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="var(--rule)" stroke-width="2" stroke-dasharray="4 6"/>')
    for ang in (0, 90, 180, 270):
        pass
    # nodes
    nodes = [(cx, cy-r-18, top, "accent"), (cx+r+96, cy, right, "accent-2"), (cx, cy+r+34, bottom, "accent"), (cx-r-96, cy, left, "accent-2")]
    for nx, ny, lab, colname in nodes:
        col = "var(--accent)" if colname == "accent" else "var(--accent-2)"
        bw = 196
        p.append(f'<rect x="{nx-bw/2:.0f}" y="{ny-22}" width="{bw}" height="44" rx="22" fill="var(--card)" stroke="{col}" stroke-width="1.8"/>')
        p.append(f'<text x="{nx:.0f}" y="{ny+6}" text-anchor="middle" font-family="{SANS}" font-size="16" font-weight="700" fill="{col}">{esc(lab)}</text>')
    # center label
    p.append(f'<text x="{cx}" y="{cy+5}" text-anchor="middle" font-family="{SANS}" font-size="19" font-weight="700" fill="var(--ink)">{esc(center)}</text>')
    # arrow heads at 4 points
    p.append(f'<path d="M{cx+r} {cy-20} l-8 16 l14 -4 z" fill="var(--ink-3)"/>')
    p.append(f'<path d="M{cx+20} {cy+r} l-16 4 l10 10 z" fill="var(--ink-3)"/>')
    p.append(f'<path d="M{cx-r} {cy+20} l8 -16 l-14 4 z" fill="var(--ink-3)"/>')
    p.append(f'<path d="M{cx-20} {cy-r} l16 -4 l-10 -10 z" fill="var(--ink-3)"/>')
    p.append(f'<text x="10" y="{H-14}" font-family="{SANS}" font-size="13" fill="var(--ink-2)">{esc(note)}</text>')
    p.append('</svg>')
    return ''.join(p)


def table(headers, rows):
    h = ''.join(f'<th scope="col">{x}</th>' for x in headers)
    body = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div class="tablewrap"><table><thead><tr>{h}</tr></thead><tbody>{body}</tbody></table></div>'


# =============================== CONTENT ====================================
CONFIG = {
    "ko": {
        "lang": "ko", "name": "한국어", "home": "../", "prefix": "../",
        "title": "애드(ED) 「AI 시대에 돈 버는 유일한 방법」 — 5분 50초 해부",
        "desc": "애드(ED)의 5분 50초 영상을 장면별로 해부: AI 잘 쓰는 법은 3개월이면 무용, 하조운 채널의 교사, 슬롯바운드 김민 대표 1주 18억, 장인이 되어 더 어려운 야망을 세우고 5성급 샌드위치를 AI 루프로 만들기.",
        "topbar": "영상 해부 노트 / 2026.12.18",
        "kicker": "영상 해부 · AI 시대 · 장인",
        "h1": "AI를 잘 쓰는 사람이 아니라,<br><em>한 분야의 장인</em>이<br>살아남는다",
        "lede": "애드(ED)가 2026년 12월 10일 올린 5분 50초 영상입니다. “AI를 깊게 파보면 오히려 깨닫는 건 <b>한 분야의 장인</b>이 돼야 한다”는 주장으로 시작해, 자신이 AI 기법을 좇다 겪은 경험과 슬롯바운드 사례를 들고, 장인이 되는 구체적인 방법 — <b>야망 있는 목표를 세우고 5성급 호텔 샌드위치를 AI와의 루프로 만드는 과정</b> — 을 설명합니다.",
        "meta": [
            ("원본", "애드(ED)<br>「AI 시대에 돈 버는 유일한 방법」"),
            ("공개", "2026.12.10 · 조회 184,053 (캡처 시점)"),
            ("영상", "5:50 (350.4초) · 1920×1080 30fps · 가로 16:9"),
            ("화면 챕터", "1. AI의 착각 (0:00) · 2. 장인 (약 2:45)"),
        ],
        "toc": ["한눈에", "1. AI의 착각 — 잘 쓰는 법은 3개월이면 무용", "AI로 돈 버는 사람들: 교사와 슬롯바운드", "2. 장인 — 야망을 세워라", "5성급 샌드위치: AI 가설 → 테스트 루프", "가격 낮추기와 자동화", "애드의 두 가지 목표, 그리고 결론", "제작 방식·출처·원문 자막"],
        "kpis": [("5:50", "영상 길이 (350.4초)"), ("3개월", "AI 기법이 모델에 흡수되어 무용해지는 시간"), ("18억", "슬롯바운드 1주 매출 (나레이션)"), ("4단계", "AI 가설 → 만들어 보고 → 맛을 보고 → 피드백")],
        "s1_title": "한눈에",
        "s1_p": [
            "출발점은 “분들이 AI 시대에는 AI를 더 잘 써야 된다고 생각하는데, 막상 AI를 깊게 파보면 그게 정답이 아니라는 걸 깨닫게 된다”입니다. “깨닫는 건 <b>한 분야의 장인이 돼야 된다</b>”는 것 — “장인처럼 딱 하나를 붙잡고 내 한계를 AI랑 같이 계속 확장해 나가야 된다. AI로 무에서 유를 창조하려고 하는 게 아니라.”",
            "영상의 구성은 화면 챕터 두 개로 나뉩니다. <b>1. AI의 착각</b> — AI 잘 쓰는 법을 좇다가 그 방법론이 모델에 흡수되는 걸 보고 방향을 바꾼 이야기. <b>2. 장인</b> — 교사와 슬롯바운드 사례, 그리고 더 어려운 야망을 세워 5성급 샌드위치를 AI와 만드는 과정입니다.",
        ],
        "s1_claims_title": "영상이 주장하는 것 · 확인 방법",
        "s1_claims": table(
            ["주장", "영상에서 확인되는 근거", "이 페이지의 태도"],
            [["AI 잘 쓰기보다 한 분야의 장인이 되어야 한다", "0:00–0:33 나레이션 + 화면 챕터 “1. AI의 착각”", "나레이션 인용"],
             ["AI 기법은 3개월이면 모델에 흡수된다", "0:33–1:20 하네스·루프·그래프 아이콘 + “AI” 모델 카드 + 나레이션", "화면·나레이션 인용 (본인 경험)"],
             ["하조운 채널의 한 교사가 바이브 코딩으로 월 2,000~3,000을 번다", "1:48–2:15 인셋 영상(출처: YouTube 하조운) + 나레이션", "나레이션 인용. 단위는 자막에 생략됨, 미검증"],
             ["그 교사는 루프 같은 AI 기법을 안 쓴다", "2:04–2:15 나레이션", "나레이션 인용"],
             ["슬롯바운드가 1주 만에 18억 매출", "2:28–3:05 “Slotbound” 3D 카드 + 나레이션", "나레이션 인용. 매출 수치는 미검증"],
             ["김민 대표는 게임 일에만 파고들었다", "2:28–3:20 나레이션 + 3D 계단 슬라이드", "나레이션 인용"],
             ["장인은 야망 있는 목표를 세우고 AI로 단계를 돌파한다", "3:20–4:20 5성급 샌드위치 예시 + 3D 분해 슬라이드", "나레이션·화면 인용"],
             ["AI 가설 → 만들어 보고 → 맛을 보고 → 피드백 루프", "4:20–5:00 화면 다이어그램", "화면 인용 · 도식으로 재작성"],
             ["가격을 낮추는 리서치와 반복 업무를 자동화한다", "5:00–5:25 화면 루프 + 3D 계단 슬라이드", "화면·나레이션 인용"],
             ["애드의 목표는 더 좋은 영상·트래픽·쉬운 전수", "5:15–5:40 나레이션", "본인 발언"],
             ["끝까지 살아남는 사람은 장인이다", "5:40–5:50 나레이션", "나레이션 인용"]]
        ),
        "s2_title": "1. AI의 착각 — 잘 쓰는 법은 3개월이면 무용",
        "s2_p": [
            "“1년 반 전쯤에 AI가 본격적으로 똑똑해지기 시작하면서 많은 사람들이 AI를 막 파고 들었어요. 저도 AI 엔지니어였고 소프트웨어를 좋아해서 이 흐름을 같이 탔죠.” 당시 “AI 계의 카리나였던 안드레이 카파시를 팔로잉 하면서” 그분의 깃허브를 뒤지고, <b>하네스 · 루프 · 그래프 엔지니어링</b> 같은 기법들을 다 따라 해 봤다고 합니다.",
            "그런데 몇 달이 지나자 “앤트로픽이랑 오픈 AI에서 만든 모델들이 이 기법을 다 흡수해 가는 거예요.” 지금 쓰는 모델에는 루프와 하네스가 이미 장착돼 있고, 병렬 작업이 필요하면 서브에이전트를 호출합니다. 깨달음은 “<b>내가 AI를 아무리 열심히 파도 3개월이면 그 방법론들이 쓸모가 없어진다</b>”는 것. “AI는 세상에서 가장 똑똑한 사람들이 가장 큰 자본을 뒤에 업고 밤낮 없이 개발”하는데, 옆에서 혼자 잘 쓰는 법을 파는 게 무슨 의미가 있냐는 생각이 들었다고 합니다. “그래서 저는 도망쳐 나왔습니다.”",
        ],
        "s2_diag_cap": "영상의 아이콘(하네스·루프·그래프) 흐름을 다시 그린 도식 — 개인이 따라 해 보던 기법이 몇 달 안에 모델에 흡수됩니다.",
        "s2_diag_aria": "하네스, 루프, 그래프를 따라 해도 몇 달 안에 모델에 흡수된다",
        "flow_sub": "AI 잘 쓰는 법을 좇다가 — 화면 아이콘 흐름 재현",
        "flow_chips": ["하네스", "루프", "그래프"],
        "flow_right": "모델에 흡수",
        "flow_right2": "Anthropic · OpenAI — 루프·하네스 내장",
        "flow_note": "내가 AI를 아무리 열심히 파도 3개월이면 그 방법론들이 쓸모가 없어진다 (나레이션)",
        "s3_title": "AI로 돈 버는 사람들: 교사와 슬롯바운드",
        "s3_p": [
            "AI 잘 쓰는 방법 대신 “AI로 돈을 버는 사람들은 누구인가”를 지켜보기 시작합니다. 눈에 띈 건 <b>하조운</b>이라는 채널에 나온 한 교사였습니다. “이 분은 개발자 출신도 아닌데 바이브 코딩으로 막 월 2,000 3,000을 벌고 계신다고 하더라고요.” 신기한 건 “이 분이 AI를 잘 못 쓰세요. 그러니까 막 루프 이런 걸 안 쓴다는 거죠.” 대신 교사로 오래 일하며 겪은 “찐 불편함”을 해결하려고 소프트웨어를 만들었고, 인터뷰에서 “<b>기술에 매몰되지 말라. 문제 해결에 집중하라</b>”고 말했습니다.",
            "그 생각이 확신이 된 건 <b>슬롯바운드</b>입니다. “일주일 만에 18억의 매출을 만든 게임”이고, 만든 <b>김민 대표</b>도 “AI를 잘 몰라요. 대신 자기 핸드폰에 게임 앱이 100개가 넘게 깔려 있었다”고 합니다. 그가 세운 목표는 “AI를 잘 쓰자”가 아니라 “내가 생각할 수 있는 최고의 게임을 만들자. 가장 재밌는 게임을 만들자”였습니다. 4개월쯤 만들고 친형이 데모로 내놓자고 했는데, 직접 해 보니 재미가 없어서 “이건 아닌 것 같다”며 <b>1년을 더 게임에 파고들었다</b>고 합니다.",
            "그래서 “AI를 잘 쓰는 건 사실 그렇게 중요하지 않다는 거죠. 내가 정말 좋아하는 그 한 분야를 깊이 파고들고 내 한계를 돌파하는 데 AI를 쓴 거죠. 따로 AI로 무에서 유를 창조한 게 아니라.”",
        ],
        "s3_tbl": table(["사례", "영상의 설명"],
            [["하조운 채널의 교사", "개발자 출신이 아니지만 바이브 코딩으로 월 2,000~3,000을 버는 중. 루프 같은 기법은 쓰지 않고, 교사들이 겪는 불편함을 해결하려고 소프트웨어를 만든 사람."],
             ["슬롯바운드 · 김민 대표", "AI를 잘 모르고, 트위터에 게임 앱 100개가 넘게 깔려 있던 게임 관심형. “최고의 게임”을 목표로 4개월 만든 뒤 재미없음을 깨닫고 1년을 더 파고들어 완성."],
             ["슬롯바운드 매출", "1주 만에 18억 원 — 나레이션 수치, 미검증"]]),
        "s3_diag_cap": "슬롯바운드 3D 카드(계단 블록과 빛)를 다시 그린 도식까지는 아니고, 영상의 3D 계단·샌드위치 슬라이드들 중 ‘야망 있는 목표로 달려가는 계단’을 도식으로 정리합니다.",
        "s4_title": "2. 장인 — 야망을 세워라",
        "s4_p": [
            "“장인이 돼야 된다. 그러면 어떻게 하면 장인이 될 수 있냐.” 답은 “내가 잘하고 흥미 있는 분야에서 <b>내가 생각하는 것보다 훨씬 더 어려운 야망 있는 목표를 세우고, 그냥 그 목표로 달려가면 돼요</b>. 목표까지 가는 길에는 여러 단계가 있을 텐데, 그 단계를 돌파하기 위해서 AI를 쓰면 되는 거죠.”",
            "샌드위치 가게 예시입니다. “내가 샌드위치를 파는 사람이라면, 목표를 <b>5성급 호텔의 퀄리티의 샌드위치를 1만 원에 판다</b>로 세워 버리는 거예요.” 말도 안 된다고 생각할 수 있지만 “AI가 리만 가설도 증명하는데 뭐 이것도 못하겠어요? 그냥 야망 있게 목표를 세우는 거예요.”",
        ],
        "s4_diag_cap": "야망 있는 목표까지의 계단을 다시 그린 도식 — 지금에서 목표까지의 단계를 하나씩, AI와 함께 돌파합니다.",
        "s4_diag_aria": "계단 도식: 지금에서 시작해 여러 단계를 AI와 함께 돌파해 야망 있는 목표에 도달한다",
        "stairs_sub": "야망 있는 목표로 달려간다 · 영상 3D 계단 슬라이드 재현",
        "stairs_labels": ["지금", "단계 1", "단계 2", "단계 3", "단계 4", "야망 있는 목표"],
        "stairs_note": "단계를 돌파하기 위해서 AI를 쓴다 — 영상 3:20–4:20 나레이션과 계단 슬라이드 정리",
        "s5_title": "5성급 샌드위치: AI 가설 → 테스트 루프",
        "s5_p": [
            "“가장 먼저 해볼 수 있는 건 5성급 호텔의 샌드위치를 가져와서 그 재료를 분해해 보는 거죠. 빵, 소스, 속재료는 뭐가 있는지 이걸 AI로 분석을 해봅니다.” 화면에는 샌드위치가 3D로 해체되어 나오고, “빵의 굽는 온도, 소스 비율, 재료를 쌓는 순서까지 이 모든 것들이 결국엔 맛을 결정”한다고 말합니다.",
            "이때부터 AI와 <b>휴먼 인 더 루프</b> 루프가 돌아갑니다. “AI가 가설을 세우고, 내가 그 가설을 기반으로 빵을 만들어 보고, 맛을 보고, 피드백을 AI한테 주고, AI가 다시 가설을 세우는 거죠. 이 과정을 계속 반복하면서 5성급 샌드위치를 만드는 데 다가가는 겁니다.”",
        ],
        "s5_diag1_cap": "영상의 샌드위치 해체 슬라이드를 다시 그린 도식 — 빵·소스·속재료를 분해하고 굽는 온도·소스 비율·쌓는 순서까지 조정합니다.",
        "s5_diag1_aria": "샌드위치 재료 분해: 빵, 소스, 치즈, 토마토, 양상추, 소고기, 빵, 굽는 온도·소스 비율·쌓는 순서 조정",
        "sw_sub": "5성급 호텔 샌드위치 재현 · 영상 3D 분해 슬라이드",
        "sw_layers": ["빵 (위)", "소스", "치즈", "토마토", "양상추", "소고기 패티", "빵 (아래)"],
        "sw_col1": "맛을 결정하는 것",
        "sw_tune": ["빵 굽는 온도", "소스 비율", "재료를 쌓는 순서"],
        "sw_note": "영상 4:20–4:48 3D 분해 슬라이드(빵·소스·속재료)와 나레이션을 도식으로 정리",
        "s5_diag2_cap": "영상의 원형 루프 다이어그램을 다시 그린 도식 — AI 가설 → 만들어 보고 → 맛을 보고 → 피드백 → (다시) AI 가설, 가운데 휴먼 인 더 루프.",
        "s5_diag2_aria": "AI 가설, 만들어 보고, 맛을 보고, 피드백의 원형 루프, 가운데 휴먼 인 더 루프",
        "loop_sub": "휴먼 인 더 루프 · 영상 다이어그램 재현",
        "loop1_top": "AI 가설", "loop1_right": "만들어 보고", "loop1_bottom": "맛을 보고", "loop1_left": "피드백",
        "loop1_center": "휴먼 인 더 루프",
        "loop1_note": "영상 4:55–5:05 · AI가 가설 → 내가 테스트 → 피드백 → AI가 다시 가설",
        "s6_title": "가격 낮추기와 자동화",
        "s6_p": [
            "“그렇게 맛을 재현했으면 이제는 가격을 낮추는 거죠. 어떻게 더 싼 재료로 이 조합의 맛을 낼 수 있는지 AI랑 같이 리서치를 해보고, 다시 맛을 보고 피드백을 주고, 이 루프를 돌리는 겁니다.” 화면의 루프는 위쪽이 <b>AI 리서치</b>로 바뀝니다.",
            "“이때 재료 단가 비교나 원가 계산처럼 반복되는 일이 있으면 그런 것들은 AI한테 맡겨서 자동화를 하면 되겠죠. 그렇게 아낀 시간은 다시 샌드위치 맛을 보는데 쓰면서 점점 이 한계를 계속 돌파해 나가는 거예요. 그러다 보면 내 야망에 있는 목표에 도달할 수 있게 되는 거죠.”",
        ],
        "s6_diag1_cap": "영상의 두 번째 루프(가격 낮추기)를 다시 그린 도식 — AI 리서치 → 만들어 보고 → 맛을 보고 → 피드백.",
        "s6_diag1_aria": "가격 낮추기 루프: AI 리서치, 만들어 보고, 맛을 보고, 피드백",
        "loop2_top": "AI 리서치", "loop2_right": "만들어 보고", "loop2_bottom": "맛을 보고", "loop2_left": "피드백",
        "loop2_center": "가격 낮추기",
        "loop2_note": "영상 5:00–5:12 · 더 싼 재료로 같은 맛을 내는 리서치와 피드백 루프",
        "s6_tbl": table(["반복되는 일", "영상의 처리"],
            [["재료 단가 비교 · 원가 계산", "AI에게 맡겨 자동화"],
             ["아낀 시간", "다시 샌드위치 맛을 보는 데 사용"],
             ["자동화된 것들", "“이제 자동화된 것들은 이제 AI한테 맡기고” — 영상 후반 3D 계단 슬라이드"]]),
        "s7_title": "애드의 두 가지 목표, 그리고 결론",
        "s7_p": [
            "“저 같은 경우에도 딱 두 가지의 목표만 갖고 있어요. 어떻게 하면 더 좋은 영상을 만들 수 있을까? 어떻게 하면 최대한 많은 트래픽을 내 카테고리 안에서 모을 수 있을까? 그리고 그걸 어떻게 제 챌린지에 참여하시는 분들한테 최대한 쉽게 가르쳐 드릴 수 있을까? 이 두 개에 제 모든 걸 걸고 있습니다. 대신에 여기서 나오는 어떤 병목들이나 문제점을 AI랑 같이 해결해 나가고 있는 거죠.”",
            "마지막 문장입니다. “그래서 저는 개인적으로 AI 시대에 끝까지 살아남을 수 있는 사람들은 AI를 잘 쓰는 사람들이 아니라 <b>한 분야를 끝까지 깊게 파고드는 장인</b>이라고 생각합니다.”",
        ],
        "s8_title": "제작 방식·출처·원문 자막",
        "s8_p": [
            "1920×1080 가로 토킹헤드입니다. 회색 벽을 배경으로 마이크(초록 링) 앞에 앉은 화자가 가운데 또는 왼쪽에 크게 나오고, 화면 왼쪽 위에 챕터 칩(<b>1. AI의 착각</b>, <b>2. 장인</b>)이 붙습니다. 삽입 요소는 ① 하네스·루프·그래프 아이콘과 ‘AI’ 모델 카드, ② 출처 표기가 달린 인셋 영상(YouTube 하조운), ③ 슬롯바운드 클립과 3D 로고, ④ 3D 샌드위치 해체·원형 루프 다이어그램(어두운 원목 질감 배경 + 오른쪽 발표자 인셋), ⑤ 밤하늘 배경의 3D 계단 블록입니다.",
            "유튜브 설명란·태그·공개 챕터는 비어 있습니다. 이 페이지의 구분은 화면 왼쪽 위 챕터 칩과 슬라이드 전환 시점을 근거로 한 것입니다.",
        ],
        "s8_metrics_title": "자동 분해 결과",
        "s8_metrics": table(["항목", "값"],
            [["길이 · 해상도 · fps", "350.4초 · 1920×1080 · 30fps (16:9)"],
             ["샷 수", "{SHOTS}"],
             ["자동 추정 제작 방식", "{VERDICT} — 신뢰도 {CONF} (픽셀 통계만 사용, VLM 미사용)"],
             ["검출된 오버레이", "자막 · 타이틀 · 텍스트 라벨 · 정적 그래픽"],
             ["오디오", "라우드니스 {LOUD} dBFS · 피크 {PEAK} dBFS · 음성 {VOICE}% 구간{SFX}"]]),
        "s8_note": "<b>자동 분류는 참고용입니다.</b> 실제 영상은 실사 토킹헤드 + 3D 삽입 슬라이드인데, 픽셀 통계 기반 분류기가 발표자를 CG/3D로 읽었습니다. 이 페이지에는 영상 프레임을 싣지 않고, 모든 도판을 사진·인물 없이 SVG로 다시 그렸습니다(초상권).",
        "s8_sources": [
            "원본 영상: <a href='https://youtu.be/eg0GmOVGcJM' target='_blank' rel='noopener'>https://youtu.be/eg0GmOVGcJM</a> — 애드(ED) 「AI 시대에 돈 버는 유일한 방법」, 2026.12.10 공개, 5:50.",
            "영상에 등장하는 사례·이름: 안드레이 카파시, YouTube 하조운 채널의 교사, 슬롯바운드와 김민 대표.",
            "이 페이지는 공부 목적의 비공식 해부이며 애드(ED)·하조운·슬롯바운드와 무관합니다. 수치·인용은 영상 발화와 화면에서 옮겼고 독립 검증하지 않았습니다. 특히 ‘월 2,000~3,000’, ‘1주 18억’은 영상의 나레이션 수치이며 단위·사실 여부를 확인하지 않았습니다.",
            "모든 시각 자료는 원본 영상의 슬라이드·그래픽을 사진이나 인물 없이 SVG로 다시 그린 것입니다. 원본 mp4는 이 사이트에 호스팅하지 않으며, 권리자의 요청이 있으면 게시를 중단하겠습니다.",
        ],
        "transcript_title": "원문 자막 (한국어)",
        "transcript_note": "영상의 한국어 자동 자막을 문단 단위로 정리한 원문입니다. 자동 자막이라 오인식이 있을 수 있으니 본문과 대조해 읽으세요.",
        "footer_left": "원본 영상: <a href='https://youtu.be/eg0GmOVGcJM' target='_blank' rel='noopener'>애드(ED)</a><br>영상 해부 · 정리: dogebi",
        "footer_right": "수치는 영상 화면 표시 인용이며 독립 검증하지 않았습니다.<br>2026.12.18 · 스냅샷",
    },
    "en": {
        "lang": "en", "name": "English", "home": "../", "prefix": "../",
        "title": "ED's “The only way to make money in the AI era” — a 5:50 video torn down",
        "desc": "Teardown of ED's 5:50 Korean talking-head video: AI tricks expire in three months, a teacher from the Hajo-un channel, Slotbound's 1.8 billion won first week, and becoming a craftsman — set an ambitious goal and build a five-star sandwich with an AI loop.",
        "topbar": "Video teardown note / 2026.12.18",
        "kicker": "Video teardown · AI era · Craftsman",
        "h1": "Not those who use AI well —<br><em>craftsmen</em> of one field<br>survive",
        "lede": "A 5:50 video published by ED (애드) on 10 December 2026. Starting from “when you dig deep into AI, you realise you have to become a <b>craftsman</b> in one field,” it recounts his years chasing AI techniques and the Slotbound case, then explains how to become a craftsman — <b>set an ambitious goal and build a five-star hotel sandwich through a loop with AI</b>.",
        "meta": [
            ("Source", "애드(ED)<br>“AI 시대에 돈 버는 유일한 방법” (The only way to make money in the AI era)"),
            ("Published", "2026.12.10 · 184,053 views (at capture)"),
            ("Video", "5:50 (350.4 s) · 1920×1080 30 fps · 16:9"),
            ("On-screen chapters", "1. The illusion about AI (0:00) · 2. Craftsman (~2:45)"),
        ],
        "toc": ["At a glance", "1. The illusion — AI tricks expire in three months", "Who makes money with AI: a teacher and Slotbound", "2. Craftsman — set an ambitious goal", "The five-star sandwich: AI hypothesis → test loop", "Lowering the price and automating", "ED's two goals, and the conclusion", "Production, sources, transcript"],
        "kpis": [("5:50", "Runtime (350.4 s)"), ("3 months", "Before AI techniques get absorbed into models"), ("1.8B won", "Slotbound's first-week revenue (narration)"), ("4 steps", "AI hypothesis → make → taste → feedback")],
        "s1_title": "At a glance",
        "s1_p": [
            "It starts with: “people think that in the AI era you have to use AI better, but when you dig deep into AI you realise that's not the answer.” What you realise is “you have to become a <b>craftsman</b> in one field — hold one thing and keep expanding your own limits together with AI. Not creating from nothing with AI.”",
            "The video has two on-screen chapters. <b>1. The illusion about AI</b> — chasing AI techniques until the models absorbed them. <b>2. Craftsman</b> — a teacher and Slotbound, then setting a harder ambition and building a five-star sandwich with AI.",
        ],
        "s1_claims_title": "What the video claims · how this page treats it",
        "s1_claims": table(
            ["Claim", "Evidence in the video", "How this page treats it"],
            [["Be a craftsman in one field rather than a good AI user", "0:00–0:33 narration + on-screen chapter “1. AI의 착각”", "Narration quote"],
             ["AI techniques get absorbed into models within three months", "0:33–1:20 harness/loop/graph icons + “AI” model card + narration", "Screen and narration quote (his own experience)"],
             ["A teacher on the Hajo-un channel makes 2–3k a month with vibe coding", "1:48–2:15 inset clip (source: YouTube 하조운) + narration", "Narration quote. Unit omitted in the caption; unverified"],
             ["That teacher doesn't use loops or similar tricks", "2:04–2:15 narration", "Narration quote"],
             ["Slotbound made 1.8 billion won in a week", "2:28–3:05 “Slotbound” 3D card + narration", "Narration quote. Revenue figure unverified"],
             ["CEO Kim Min dug deep into games", "2:28–3:20 narration + 3D stair slide", "Narration quote"],
             ["A craftsman sets an ambitious goal and breaks through steps with AI", "3:20–4:20 five-star sandwich example + 3D exploded slide", "Narration and screen quote"],
             ["AI hypothesis → make → taste → feedback loop", "4:20–5:00 on-screen diagram", "Quoted from screen; redrawn as SVG"],
             ["Lower the price by AI research, automate repetitive work", "5:00–5:25 on-screen loop + 3D stair slide", "Screen and narration quote"],
             ["ED's goals: better videos, more traffic, easy teaching", "5:15–5:40 narration", "His own statement"],
             ["Those who survive are craftsmen", "5:40–5:50 narration", "Narration quote"]]
        ),
        "s2_title": "1. The illusion — AI tricks expire in three months",
        "s2_p": [
            "“About a year and a half ago, as AI started getting smart, many people dug into it. I was an AI engineer and liked software, so I rode the wave too.” Following “Andrej Karpathy, the Karina of the AI world,” he browsed his GitHub and copied techniques like <b>harness · loop · graph engineering</b>.",
            "Months later, “the models Anthropic and OpenAI built absorbed all of these methods.” Today's models come with loops and harnesses built in and call subagents for parallel work. The realisation: “<b>however hard I dig, in three months those methods become useless</b>.” AI has the smartest people with the biggest capital working day and night — “what's the point of one guy selling how to use AI well?” “So I ran away.”",
        ],
        "s2_diag_cap": "The video's icon flow (harness · loop · graph) redrawn — techniques an individual copies get absorbed into models within months.",
        "s2_diag_aria": "Harness, loop and graph techniques get absorbed into models within months",
        "flow_sub": "Chasing how to use AI well — the on-screen icon flow",
        "flow_chips": ["Harness", "Loop", "Graph"],
        "flow_right": "Absorbed into models",
        "flow_right2": "Anthropic · OpenAI — loops and harness built in",
        "flow_note": "However hard I dig, in three months those methods become useless (narration)",
        "s3_title": "Who makes money with AI: a teacher and Slotbound",
        "s3_p": [
            "Instead of how to use AI well, he watched “who makes money with AI.” The first sign was a teacher on the channel <b>Hajo-un</b>: “he isn't even a developer, yet he makes 2,000–3,000 a month with vibe coding.” Curiously, “he isn't good with AI. He doesn't use loops.” He built software to solve the real frustration he felt as a teacher, and said in the interview: “<b>Don't get buried in technology. Focus on solving the problem.</b>”",
            "What confirmed it was <b>Slotbound</b>: “a game that made 1.8 billion won in a week,” whose creator <b>Kim Min</b> “doesn't know AI well — but he had over 100 game apps on his phone.” His goal wasn't “use AI well” but “make the best game I can imagine, the most fun game.” After four months his older brother suggested a demo; he played it, found it not fun, and <b>dug into the game for another year</b>.",
            "“So using AI well isn't what matters. He dug deep into the field he truly loves and used AI to break through his own limits — not creating from nothing with AI.”",
        ],
        "s3_tbl": table(["Case", "How the video puts it"],
            [["The teacher on Hajo-un", "Not a developer, makes 2,000–3,000 a month with vibe coding. No loops; built software to solve teachers' own frustration."],
             ["Slotbound · CEO Kim Min", "Not good at AI; had 100+ game apps on his phone. Set out to make “the best game,” found his four-month version not fun, spent another year on it."],
             ["Slotbound revenue", "1.8 billion won in one week — narration figure, unverified"]]),
        "s4_title": "2. Craftsman — set an ambitious goal",
        "s4_p": [
            "“You have to become a craftsman. Then how?” The answer: “In a field you're good at and interested in, <b>set a goal far harder and more ambitious than you think, and just run at it</b>. There will be many steps on the way — use AI to break through those steps.”",
            "The sandwich shop example: “If I sell sandwiches, I set the goal as <b>sell a five-star hotel quality sandwich for 10,000 won</b>.” It sounds impossible, but “AI proves the Riemann hypothesis — can't it do this? Just set an ambitious goal.”",
        ],
        "s4_diag_cap": "The staircase to an ambitious goal redrawn — break through each step from where you are to the goal, with AI.",
        "s4_diag_aria": "Staircase diagram: from now, break through steps with AI to reach an ambitious goal",
        "stairs_sub": "Run at an ambitious goal · 3D stair slide redrawn",
        "stairs_labels": ["Now", "Step 1", "Step 2", "Step 3", "Step 4", "Ambitious goal"],
        "stairs_note": "Use AI to break through each step — from the 3:20–4:20 narration and stair slide",
        "s5_title": "The five-star sandwich: AI hypothesis → test loop",
        "s5_p": [
            "“The first thing you can try is taking a five-star hotel sandwich and decomposing its ingredients. What are the bread, sauce and fillings? Analyse them with AI.” On screen the sandwich comes apart in 3D, and “the baking temperature of the bread, the sauce ratio, even the order of stacking — all of it decides the taste.”",
            "Then the <b>human-in-the-loop</b> cycle starts: “AI makes a hypothesis, I make bread on that hypothesis, taste it, give feedback to AI, and AI makes another hypothesis. Repeating this, you approach the five-star sandwich.”",
        ],
        "s5_diag1_cap": "The video's exploded sandwich slide redrawn — decompose bread, sauce and fillings, then tune baking temperature, sauce ratio and stacking order.",
        "s5_diag1_aria": "Sandwich layers: bread, sauce, cheese, tomato, lettuce, beef patty, bread; tune baking temperature, sauce ratio, stacking order",
        "sw_sub": "Five-star hotel sandwich · 3D exploded slide redrawn",
        "sw_layers": ["Bread (top)", "Sauce", "Cheese", "Tomato", "Lettuce", "Beef patty", "Bread (bottom)"],
        "sw_col1": "What decides the taste",
        "sw_tune": ["Baking temperature", "Sauce ratio", "Stacking order"],
        "sw_note": "From the 4:20–4:48 3D exploded slide (bread · sauce · fillings) and narration",
        "s5_diag2_cap": "The circular loop diagram redrawn — AI hypothesis → make → taste → feedback → AI hypothesis, with human-in-the-loop at the centre.",
        "s5_diag2_aria": "Circular loop: AI hypothesis, make, taste, feedback, human in the loop in the centre",
        "loop_sub": "Human in the loop · on-screen diagram redrawn",
        "loop1_top": "AI hypothesis", "loop1_right": "Make it", "loop1_bottom": "Taste it", "loop1_left": "Feedback",
        "loop1_center": "Human in the loop",
        "loop1_note": "4:55–5:05 · AI hypothesises → I test → feedback → AI hypothesises again",
        "s6_title": "Lowering the price and automating",
        "s6_p": [
            "“Once you've reproduced the taste, you lower the price. Research with AI how to get that same taste with cheaper ingredients, taste again, give feedback, and run the loop.” On screen the top node changes to <b>AI research</b>.",
            "“When there is repetitive work like comparing ingredient prices or calculating costs, hand it to AI and automate it. Use the saved time to taste the sandwich again, breaking through your limits. Then you reach the goal you were ambitious about.”",
        ],
        "s6_diag1_cap": "The video's second loop (lowering the price) redrawn — AI research → make → taste → feedback.",
        "s6_diag1_aria": "Price-lowering loop: AI research, make, taste, feedback",
        "loop2_top": "AI research", "loop2_right": "Make it", "loop2_bottom": "Taste it", "loop2_left": "Feedback",
        "loop2_center": "Lower the price",
        "loop2_note": "5:00–5:12 · research cheaper ingredients for the same taste, then the feedback loop",
        "s6_tbl": table(["Repetitive work", "How the video handles it"],
            [["Comparing ingredient prices · cost calculation", "Hand it to AI and automate"],
             ["Time saved", "Spent tasting the sandwich again"],
             ["Automated parts", "“Now hand the automated parts to AI” — the 3D stair slide late in the video"]]),
        "s7_title": "ED's two goals, and the conclusion",
        "s7_p": [
            "“I keep only two goals. How can I make better videos? How can I gather the most traffic in my category? And how can I teach it as easily as possible to people in my challenge? Everything is on these two. And I solve the bottlenecks that appear with AI.”",
            "Final line: “I think the people who survive to the end in the AI era are not those who use AI well, but <b>craftsmen who dig deep into one field</b>.”",
        ],
        "s8_title": "Production, sources, transcript",
        "s8_p": [
            "1920×1080 horizontal talking head. The speaker sits at a green-ringed mic against a grey wall, centre or left, with a chapter chip at the top-left (<b>1. AI의 착각</b>, <b>2. 장인</b>). Inserts: ① harness/loop/graph icons with an ‘AI’ model card, ② a credited inset clip (YouTube 하조운), ③ Slotbound gameplay and 3D logo, ④ the 3D exploded sandwich and circular loop diagram (dark wood texture with a presenter inset on the right), ⑤ 3D stair blocks under a night sky.",
            "The YouTube description, tags and chapters are empty. This page's divisions follow the on-screen chapter chip and the slide transitions.",
        ],
        "s8_metrics_title": "Automatic shot breakdown",
        "s8_metrics": table(["Item", "Value"],
            [["Runtime · size · fps", "350.4 s · 1920×1080 · 30 fps (16:9)"],
             ["Shots", "{SHOTS}"],
             ["Auto production guess", "{VERDICT} — confidence {CONF} (pixel statistics only, no VLM)"],
             ["Overlay detection", "Subtitles · title · text labels · static graphics"],
             ["Audio", "loudness {LOUD} dBFS · peak {PEAK} dBFS · voice {VOICE}% of duration{SFX}"]]),
        "s8_note": "<b>The automatic classification is only a hint.</b> The actual video is a live-action talking head plus 3D insert slides, yet the pixel-statistics classifier read the presenter as CG/3D. No video frames are shipped here — every drawing is an SVG redraw with no photo or person (portrait rights).",
        "s8_sources": [
            "Original video: <a href='https://youtu.be/eg0GmOVGcJM' target='_blank' rel='noopener'>https://youtu.be/eg0GmOVGcJM</a> — 애드(ED), “AI 시대에 돈 버는 유일한 방법”, published 2026.12.10, 5:50.",
            "Cases and names cited: Andrej Karpathy, a teacher on the YouTube channel Hajo-un, Slotbound and CEO Kim Min.",
            "This page is an unofficial study teardown, unaffiliated with ED, Hajo-un or Slotbound. Figures and quotes come from the video's speech and screen and were not independently verified. In particular ‘2,000–3,000 a month’ and ‘1.8 billion won in a week’ are narration figures; their unit and truth were not checked.",
            "Every visual is an SVG redraw of the video's slides and graphics, with no photo or person. The original mp4 is not hosted here; the page will be taken down on a rights holder's request.",
        ],
        "transcript_title": "Original transcript (Korean)",
        "transcript_note": "The Korean auto-caption, split into paragraphs as the original text. Auto-captions can mishear; compare with the body.",
        "footer_left": "Source video: <a href='https://youtu.be/eg0GmOVGcJM' target='_blank' rel='noopener'>애드(ED)</a><br>Teardown · Notes: dogebi",
        "footer_right": "Figures are quoted from the video and not independently verified.<br>2026.12.18 · snapshot",
    },
    "zh": {
        "lang": "zh", "name": "中文", "home": "../", "prefix": "../",
        "title": "ED「AI 时代唯一赚钱的方法」——5 分 50 秒视频拆解",
        "desc": "拆解 ED 的 5 分 50 秒韩语口播视频：AI 技巧三个月就会被模型吸收、Hajo-un 频道的老师、Slotbound 一周 18 亿销售额，以及成为匠人——立下野心目标，用 AI 循环做出五星级酒店三明治。",
        "topbar": "视频拆解笔记 / 2026.12.18",
        "kicker": "视频拆解 · AI 时代 · 匠人",
        "h1": "最后留下的不是会用 AI 的人，<br>而是<em>一个领域的匠人</em>",
        "lede": "这是 애드(ED) 于 2026 年 12 月 10 日发布的 5 分 50 秒视频。开头就说“深入 AI 反而会明白，必须成为一个领域的<b>匠人</b>”，接着讲了他追赶 AI 方法论的经历和 Slotbound 案例，然后给出成为匠人的方法——<b>立下野心的目标，用与 AI 的循环做出来自五星级酒店的三明治</b>。",
        "meta": [
            ("原视频", "애드(ED)<br>「AI 시대에 돈 버는 유일한 방법」（AI 时代唯一赚钱的方法）"),
            ("发布", "2026.12.10 · 184,053 次观看（抓取时）"),
            ("视频", "5:50（350.4 秒）· 1920×1080 30fps · 16:9"),
            ("画面章节", "1. AI 的错觉（0:00）· 2. 匠人（约 2:45）"),
        ],
        "toc": ["速览", "1. AI 的错觉——技巧三个月就作废", "AI 时代赚钱的人：老师和 Slotbound", "2. 匠人——立下野心的目标", "五星级三明治：AI 假设 → 测试循环", "降价与自动化", "ED 的两个目标与结论", "制作方式·来源·原文"],
        "kpis": [("5:50", "片长（350.4 秒）"), ("3 个月", "AI 技巧被模型吸收、变得无用的时间"), ("18 亿", "Slotbound 一周销售额（旁白）"), ("4 步", "AI 假设 → 做出来 → 尝味道 → 反馈")],
        "s1_title": "速览",
        "s1_p": [
            "开场是：“大家以为 AI 时代要把 AI 用得更好，但深入 AI 会发现那并不是答案。”真正明白的是“必须成为一个领域的<b>匠人</b>”——“像匠人一样只抓一件事，和 AI 一起不断扩展自己的极限。不是用 AI 从无到有地创造。”",
            "视频按画面章节分两段。<b>1. AI 的错觉</b>——追 AI 技巧，直到这些方法被模型吸收。 <b>2. 匠人</b>——老师与 Slotbound 的案例，以及立下更难的目标、用 AI 做出五星级三明治的过程。",
        ],
        "s1_claims_title": "视频主张 · 本页处理方式",
        "s1_claims": table(
            ["主张", "片中依据", "本页处理"],
            [["与其精通 AI，不如成为一个领域的匠人", "0:00–0:33 旁白 + 画面章节“1. AI의 착각”", "引用旁白"],
             ["AI 技巧三个月就被模型吸收", "0:33–1:20 图示 harness/loop/graph + “AI” 模型卡 + 旁白", "引用画面与旁白（本人经历）"],
             ["Hajo-un 频道的一位老师用 vibe coding 月入 2,000~3,000", "1:48–2:15 内嵌视频（来源：YouTube 하조운）+ 旁白", "引用旁白。单位在字幕中被省略，未验证"],
             ["那位老师不用循环等 AI 技巧", "2:04–2:15 旁白", "引用旁白"],
             ["Slotbound 一周赚 18 亿", "2:28–3:05 “Slotbound” 3D 卡 + 旁白", "引用旁白。销售额未验证"],
             ["金敏代表只深耕游戏", "2:28–3:20 旁白 + 3D 阶梯幻灯片", "引用旁白"],
             ["匠人立下野心目标，用 AI 突破各步骤", "3:20–4:20 五星级三明治例子 + 3D 分解幻灯片", "引用旁白与画面"],
             ["AI 假设 → 做出来 → 尝味道 → 反馈循环", "4:20–5:00 画面图", "引用画面 · 重绘为 SVG"],
             ["用 AI 研究降价并自动化重复工作", "5:00–5:25 画面循环 + 3D 阶梯幻灯片", "引用画面与旁白"],
             ["ED 的目标是更好的视频、流量、易教", "5:15–5:40 旁白", "本人发言"],
             ["能坚持到最后的是匠人", "5:40–5:50 旁白", "引用旁白"]]
        ),
        "s2_title": "1. AI 的错觉——技巧三个月就作废",
        "s2_p": [
            "“大约一年半前，AI 开始真正变聪明，很多人都在深挖 AI。我也是 AI 工程师，喜欢软件，所以跟着这股潮流一起冲。”当时他“关注着被称为 AI 界卡琳娜的安德烈·卡帕西”，翻他的 GitHub，把 <b>harness · loop · graph engineering</b> 之类的方法全照着做了一遍。",
            "几个月后，“Anthropic 和 OpenAI 做的模型把这些方法全吸收了。”现在用的模型里循环和 harness 都已经内置，需要并行就会调用子代理。领悟是“<b>不管我多努力钻研 AI，三个月后那些方法论就没用了</b>”。AI 背后是全世界最聪明的人和最大的资本日夜开发，“旁边一个人单干研究怎么用好 AI，有什么意义呢”。于是他离开了这条路。",
        ],
        "s2_diag_cap": "按片中图标（harness·loop·graph）流量重绘——个人照着做的方法，几个月内就被模型吸收。",
        "s2_diag_aria": "harness、loop、graph 方法几个月内被模型吸收",
        "flow_sub": "追赶 AI 用法——画面图标流程重绘",
        "flow_chips": ["Harness", "Loop", "Graph"],
        "flow_right": "被模型吸收",
        "flow_right2": "Anthropic · OpenAI — 已内置循环与 harness",
        "flow_note": "不管我多努力钻研 AI，三个月后那些方法论就没用了（旁白）",
        "s3_title": "AI 时代赚钱的人：老师和 Slotbound",
        "s3_p": [
            "与其研究“怎么用好 AI”，他开始看“谁在用 AI 赚钱”。第一个引起注意的是 <b>하조운</b> 频道里的一位老师：“他不是开发者，却用 vibe coding 月入 2,000~3,000。”奇怪的是“他 AI 用得并不好，也不用循环之类。”他只是把当老师时真实感到的不便做成软件，并在采访中说：“<b>不要陷在技术里，要专注于解决问题。</b>”",
            "让他确信的是 <b>Slotbound</b>：“一周做出 18 亿销售额的游戏”，作者 <b>金敏</b>“也不太懂 AI，但手机里装了 100 多个游戏 App”。他的目标不是“用好 AI”，而是“做出我能想到的最好的游戏、最好玩的游戏”。做了约四个月，哥哥建议先放个 demo，他自己一玩发现不好玩，就“又深挖了一年”。",
            "“所以，会不会用 AI 其实没那么重要。他只是深深扎进自己真正喜欢的领域，用 AI 突破自己的极限——不是用 AI 从无到有地创造。”",
        ],
        "s3_tbl": table(["案例", "片中的说法"],
            [["하조운 频道的老师", "非开发者，用 vibe coding 月入 2,000~3,000。不用循环；为解决老师的不便把软件做出来。"],
             ["Slotbound · 金敏代表", "不太懂 AI，手机里 100 多个游戏 App。为了“最好的游戏”，四个月的版本自己觉得不好玩，又用一年深挖。"],
             ["Slotbound 销售额", "一周 18 亿韩元——旁白数字，未验证"]]),
        "s4_title": "2. 匠人——立下野心的目标",
        "s4_p": [
            "“要成为匠人。那怎样才能成为匠人？”答案是“在我擅长又感兴趣的领域，<b>立下比想象中难得多、有野心的目标，然后径直朝它冲刺</b>。到目标的路有很多步骤，用 AI 去突破那些步骤就行”。",
            "三明治店的例子：“如果我是卖三明治的人，就把目标定成<b>以 1 万韩元卖五星级酒店品质的三明治</b>。”听起来不可能，但“AI 连黎曼猜想都能证明，这点事做不了吗？就大胆立目标”。",
        ],
        "s4_diag_cap": "按通往野心目标的阶梯图重绘——从当下开始，与 AI 一起逐个突破步骤，到达目标。",
        "s4_diag_aria": "阶梯图：从当下出发，借助 AI 突破各步骤到达野心目标",
        "stairs_sub": "冲向野心目标 · 3D 阶梯幻灯片重绘",
        "stairs_labels": ["当下", "步骤 1", "步骤 2", "步骤 3", "步骤 4", "野心目标"],
        "stairs_note": "为了突破步骤而使用 AI——按 3:20–4:20 的旁白与阶梯画面整理",
        "s5_title": "五星级三明治：AI 假设 → 测试循环",
        "s5_p": [
            "“最先能做的是拿一个五星级酒店的三明治，把材料拆开看：面包、酱汁、馅料都有什么，用 AI 来分析。”画面里三明治以 3D 拆开，“面包烘烤温度、酱汁比例、材料堆叠顺序，这些最终都决定味道”。",
            "从这时开始 <b>human-in-the-loop</b> 循环转动：“AI 提出假设，我按假设烤面包、尝味道、给 AI 反馈，AI 再提出新假设。不断重复这个过程，就一步步接近五星级三明治。”",
        ],
        "s5_diag1_cap": "按片中三明治分解幻灯片重绘——拆开面包、酱汁、馅料，并调整烘烤温度、酱汁比例、堆叠顺序。",
        "s5_diag1_aria": "三明治分层：面包、酱汁、奶酪、番茄、生菜、牛肉饼、面包；调整烘烤温度、酱汁比例、堆叠顺序",
        "sw_sub": "五星级酒店三明治重现 · 3D 分解幻灯片重绘",
        "sw_layers": ["面包（上）", "酱汁", "奶酪", "番茄", "生菜", "牛肉饼", "面包（下）"],
        "sw_col1": "决定味道的东西",
        "sw_tune": ["面包烘烤温度", "酱汁比例", "材料堆叠顺序"],
        "sw_note": "按 4:20–4:48 3D 分解画面（面包·酱汁·馅料）与旁白整理",
        "s5_diag2_cap": "按片中圆形循环图重绘——AI 假设 → 做出来 → 尝味道 → 反馈 → AI 假设，中间是 human in the loop。",
        "s5_diag2_aria": "圆形循环：AI 假设、做出来、尝味道、反馈，中间为 human in the loop",
        "loop_sub": "Human in the loop · 画面图重绘",
        "loop1_top": "AI 假设", "loop1_right": "做出来", "loop1_bottom": "尝味道", "loop1_left": "反馈",
        "loop1_center": "Human in the loop",
        "loop1_note": "4:55–5:05 · AI 提假设 → 我测试 → 反馈 → AI 再提假设",
        "s6_title": "降价与自动化",
        "s6_p": [
            "“味道复现之后，接下来就降价。研究怎样用更便宜的食材做出同样味道，再尝、再反馈，继续转这个循环。”画面里循环顶部的节点变成 <b>AI 研究</b>。",
            "“像食材单价比较、成本计算这种重复的事，可以交给 AI 自动化。省下的时间再拿去试三明治的味道，不断突破自己的极限，最终到达你野心的目标。”",
        ],
        "s6_diag1_cap": "按片中第二个循环（降价）重绘——AI 研究 → 做出来 → 尝味道 → 反馈。",
        "s6_diag1_aria": "降价循环：AI 研究、做出来、尝味道、反馈",
        "loop2_top": "AI 研究", "loop2_right": "做出来", "loop2_bottom": "尝味道", "loop2_left": "反馈",
        "loop2_center": "降价",
        "loop2_note": "5:00–5:12 · 用更便宜食材做同样味道的研究与反馈循环",
        "s6_tbl": table(["重复的事", "片中的处理"],
            [["食材单价比较 · 成本计算", "交给 AI 自动化"],
             ["省下的时间", "再拿去试三明治味道"],
             ["已自动化的部分", "“现在把自动化的东西交给 AI”——片尾 3D 阶梯画面"]]),
        "s7_title": "ED 的两个目标与结论",
        "s7_p": [
            "“我自己只有两个目标：怎么做出更好的视频？怎么在我的品类里聚到最多的流量？以及怎么把这件事尽量容易地教给参加挑战的人？我把全部押在这两件事上。这里出现的瓶颈和问题，就和 AI 一起解决。”",
            "最后一句：“我个人认为，在 AI 时代能坚持到最后的人，不是会用 AI 的人，而是<b>在一个领域一直深挖到底的匠人</b>。”",
        ],
        "s8_title": "制作方式·来源·原文",
        "s8_p": [
            "1920×1080 横屏口播。讲述者戴着绿色光环麦克风，坐在灰墙前，居中或偏左；左上角有章节标签（<b>1. AI의 착각</b>、<b>2. 장인</b>）。插入元素：① harness/loop/graph 图标与“AI”模型卡，② 带来源标注的内嵌视频（YouTube 하조운），③ Slotbound 游戏画面与 3D 标志，④ 3D 三明治分解图与圆形循环图（深色木纹背景 + 右侧讲述者小窗），⑤ 夜空下的 3D 阶梯方块。",
            "YouTube 简介、标签与公开章节均为空；本页的分段依据左上角章节标签与幻灯片切换时点。",
        ],
        "s8_metrics_title": "自动分解结果",
        "s8_metrics": table(["项目", "数值"],
            [["时长 · 分辨率 · 帧率", "350.4 秒 · 1920×1080 · 30fps（16:9）"],
             ["镜头数", "{SHOTS}"],
             ["自动推断制作方式", "{VERDICT}——置信度 {CONF}（仅像素统计，未用 VLM）"],
             ["检测到的叠加层", "字幕 · 标题 · 文字标签 · 静态图形"],
             ["音频", "响度 {LOUD} dBFS · 峰值 {PEAK} dBFS · 人声占 {VOICE}% 时长{SFX}"]]),
        "s8_note": "<b>自动分类仅供参考。</b>实际是实拍口播 + 3D 插入幻灯片，但像素统计分类器把讲述者判成了 CG/3D。本页不放任何视频帧，所有图都重绘为无照片、无人物的 SVG（肖像权）。",
        "s8_sources": [
            "原视频：<a href='https://youtu.be/eg0GmOVGcJM' target='_blank' rel='noopener'>https://youtu.be/eg0GmOVGcJM</a>——애드(ED)「AI 시대에 돈 버는 유일한 방법」，2026.12.10 发布，5:50。",
            "片中出现的案例与名字：安德烈·卡帕西、YouTube 하조운 频道的老师、Slotbound 与金敏代表。",
            "本页为学习目的的非官方拆解，与 ED、하조운、Slotbound 无关。数值与引语转述自视频的发言与画面，未独立验证。尤其“月 2,000~3,000”“一周 18 亿”是旁白数字，未核对单位与真实性。",
            "所有画面都是将原视频的幻灯片与图形重绘的无照片、无人物 SVG。本网站不托管原 mp4；如权利方提出要求，将停止发布本页。",
        ],
        "transcript_title": "原文字幕（韩语）",
        "transcript_note": "视频的韩语自动字幕按段落整理的原文。自动字幕可能有误听，请与正文对照阅读。",
        "footer_left": "原视频：<a href='https://youtu.be/eg0GmOVGcJM' target='_blank' rel='noopener'>애드(ED)</a><br>拆解 · 整理：dogebi",
        "footer_right": "数值引用自视频画面，未经独立验证。<br>2026.12.18 · 快照",
    },
    "ja": {
        "lang": "ja", "name": "日本語", "home": "../", "prefix": "../",
        "title": "ED「AI 時代に稼ぐ唯一の方法」— 5 分 50 秒の動画解剖",
        "desc": "ED の 5 分 50 秒韓国語トーキングヘッド動画を解剖：AI の技は 3 か月でモデルに吸収される、Hajo-un チャンネルの教師、Slotbound の初週 18 億ウォン、そして職人になる——野心的な目標を立て、AI とのループで 5 つ星ホテルのサンドイッチを作る。",
        "topbar": "動画解剖ノート / 2026.12.18",
        "kicker": "動画解剖 · AI 時代 · 職人",
        "h1": "AI を上手く使う人ではなく、<br><em>ひとつの分野の職人</em>が<br>生き残る",
        "lede": "애드(ED) が 2026 年 12 月 10 日に公開した 5 分 50 秒の動画です。「AI を深く掘ると、むしろ気づくのは<b>ひとつの分野の職人</b>にならなければならないこと」から始め、AI の技法を追った自分の経験と Slotbound の例を挙げ、職人になる具体的な方法——<b>野心的な目標を立て、AI とのループで 5 つ星ホテルのサンドイッチを作る</b>——を説明します。",
        "meta": [
            ("元動画", "애드(ED)<br>「AI 시대에 돈 버는 유일한 방법」（AI 時代に稼ぐ唯一の方法）"),
            ("公開", "2026.12.10 · 184,053 回視聴（取得時点）"),
            ("動画", "5:50（350.4 秒）· 1920×1080 30fps · 16:9"),
            ("画面チャプター", "1. AI の錯覚（0:00）· 2. 職人（約 2:45）"),
        ],
        "toc": ["ひと目で", "1. AI の錯覚——技は 3 か月で無用になる", "AI で稼ぐ人たち：教師と Slotbound", "2. 職人——野心的な目標を立てる", "5 つ星サンドイッチ：AI 仮説 → テストのループ", "価格を下げる・自動化する", "ED の 2 つの目標と結論", "制作方法・出典・原文"],
        "kpis": [("5:50", "尺（350.4 秒）"), ("3 か月", "AI の技法がモデルに吸収され無用になるまでの時間"), ("18 億", "Slotbound の初週売上（ナレーション）"), ("4 段階", "AI 仮説 → 作ってみる → 味見 → フィードバック")],
        "s1_title": "ひと目で",
        "s1_p": [
            "出発点は「AI 時代は AI を上手く使うべきだと思うが、AI を深く掘るとそれが答えではないと気づく」という言葉です。気づくのは「<b>ひとつの分野の職人</b>にならなければならない」こと——“職人のようにただ一つを掴み、自分の限界を AI と一緒に広げていく。AI で無から有を創るのではなく”。",
            "動画は画面上のチャプターで二つに分かれます。<b>1. AI の錯覚</b>——AI の使い方を追い、その方法がモデルに吸収されていく話。<b>2. 職人</b>——教師と Slotbound の例、そしてより難しい目標を立て 5 つ星サンドイッチを AI と作る過程です。",
        ],
        "s1_claims_title": "動画の主張 · 本ページでの扱い",
        "s1_claims": table(
            ["主張", "動画内の根拠", "本ページの扱い"],
            [["AI を使いこなすよりひとつの分野の職人になる", "0:00–0:33 ナレーション＋画面チャプター「1. AI의 착각」", "ナレーションを引用"],
             ["AI の技法は 3 か月でモデルに吸収される", "0:33–1:20 ハーネス・ループ・グラフのアイコン＋「AI」モデルカード＋ナレーション", "画面とナレーションを引用（本人の経験）"],
             ["Hajo-un チャンネルの教師がバイブコーディングで月 2,000〜3,000 を稼ぐ", "1:48–2:15 インセット映像（出典: YouTube 하조운）＋ナレーション", "ナレーションを引用。単位は字幕で省略、未検証"],
             ["その教師はループなどを使っていない", "2:04–2:15 ナレーション", "ナレーションを引用"],
             ["Slotbound が 1 週間で 18 億の売上", "2:28–3:05「Slotbound」3D カード＋ナレーション", "ナレーションを引用。売上は未検証"],
             ["キム・ミン代表はゲームに打ち込んだだけ", "2:28–3:20 ナレーション＋3D 階段スライド", "ナレーションを引用"],
             ["職人は野心的な目標を立て AI で段階を突破する", "3:20–4:20 5 つ星サンドイッチ例＋3D 分解スライド", "ナレーションと画面を引用"],
             ["AI 仮説 → 作ってみる → 味見 → フィードバックのループ", "4:20–5:00 画面の図", "画面を引用・SVG で再作成"],
             ["価格を下げるリサーチと反復作業を自動化", "5:00–5:25 画面のループ＋3D 階段スライド", "画面とナレーションを引用"],
             ["ED の目標は良い動画・トラフィック・易しい伝授", "5:15–5:40 ナレーション", "本人の発言"],
             ["最後まで残るのは職人", "5:40–5:50 ナレーション", "ナレーションを引用"]]
        ),
        "s2_title": "1. AI の錯覚——技は 3 か月で無用になる",
        "s2_p": [
            "「1 年半ほど前、AI が本格的に賢くなり始めて多くの人が AI を掘り始めました。私も AI エンジニアでソフトウェアが好きだったので、同じ流れに乗りました」。当時「AI 界のカリーナだったアンドレイ・カーパシーをフォローし」、GitHub を辿って <b>ハーネス・ループ・グラフエンジニアリング</b>などの技法を全部真似しました。",
            "数か月後、「Anthropic と OpenAI が作ったモデルがこの技法を全部吸収していく」。今のモデルにはループとハーネスが内蔵され、並列作業が必要ならサブエージェントを呼びます。気づきは「<b>自分がどれだけ AI を掘っても、3 か月でその方法論は使えなくなる</b>」こと。AI の背後には世界で一番賢い人たちと最大の資本が昼夜開発しているのに、「横で一人で使い方を売る意味があるのか」と思ったそうです。「なので逃げ出しました」。",
        ],
        "s2_diag_cap": "動画のアイコン（ハーネス・ループ・グラフ）の流れを描き直した図——個人が真似た技法は数か月でモデルに吸収されます。",
        "s2_diag_aria": "ハーネス、ループ、グラフを真似ても数か月でモデルに吸収される",
        "flow_sub": "AI の使い方を追って——画面アイコンの流れを再現",
        "flow_chips": ["ハーネス", "ループ", "グラフ"],
        "flow_right": "モデルに吸収",
        "flow_right2": "Anthropic · OpenAI — ループとハーネスを内蔵",
        "flow_note": "どれだけ AI を掘っても、3 か月でその方法論は使えなくなる（ナレーション）",
        "s3_title": "AI で稼ぐ人たち：教師と Slotbound",
        "s3_p": [
            "AI の使い方の代わりに「AI で稼ぐ人は誰か」を見始めます。目に留まったのは <b>하조운</b> というチャンネルに出た一人の教師でした。「開発者出身ではないのに、バイブコーディングで月 2,000 3,000 を稼いでいる」。不思議なことに「この人は AI が上手くない。ループなどを使わない」。教師として長く働いて感じた本物の不便を解決するためにソフトを作り、インタビューで「<b>技術に埋もれるな。問題解決に集中せよ</b>」と言いました。",
            "確信したのは <b>Slotbound</b> です。「1 週間で 18 億の売上を作ったゲーム」で、作った <b>キム・ミン代表</b>も「AI はよく分からない。でもスマホにゲームアプリが 100 個以上入っていた」。目標は「AI を使いこなす」ではなく「自分が考えられる最高のゲーム、一番面白いゲームを作る」でした。4 か月ほど作り、兄がデモとして出そうと言ったが、自分で遊ぶと面白くない。「これは違う」と<b>さらに 1 年ゲームを掘りました</b>。",
            "「なので AI を使いこなすことはそれほど重要ではない。自分が本当に好きなその分野を深く掘り、自分の限界を突破するために AI を使った。AI で無から有を創ったのではない」。",
        ],
        "s3_tbl": table(["事例", "動画での説明"],
            [["하조운 チャンネルの教師", "開発者出身ではないがバイブコーディングで月 2,000〜3,000。ループは使わず、教師の不便を解決するためにソフトを作った。"],
             ["Slotbound · キム・ミン代表", "AI は苦手で、スマホにゲームアプリ 100 個以上。目標は「最高のゲーム」。4 か月の版が面白くなく、さらに 1 年掘った。"],
             ["Slotbound 売上", "1 週間で 18 億ウォン——ナレーションの数字、未検証"]]),
        "s4_title": "2. 職人——野心的な目標を立てる",
        "s4_p": [
            "「職人にならなければ。ではどうすれば職人になれるか」。答えは「自分が得意で興味のある分野で、<b>自分が思うよりずっと難しい野心的な目標を立て、ただその目標へ走ればよい</b>。目標までの道にはいくつもの段階があるが、その段階を突破するために AI を使えばよい」。",
            "サンドイッチ店の例：「自分がサンドイッチを売る人なら、目標を<b>5 つ星ホテルの品質のサンドイッチを 1 万ウォンで売る</b>にしてしまう」。無理だと思うかもしれないが「AI はリーマン予想も証明する。これができないわけがない。ただ野心的に目標を立てる」。",
        ],
        "s4_diag_cap": "野心的な目標への階段を描き直した図——今から目標までの段階を一つずつ、AI と一緒に突破します。",
        "s4_diag_aria": "階段の図：今から始め、AI と共に段階を突破して野心的な目標へ到達する",
        "stairs_sub": "野心的な目標へ走る · 3D 階段スライドの再現",
        "stairs_labels": ["今", "段階 1", "段階 2", "段階 3", "段階 4", "野心的な目標"],
        "stairs_note": "段階を突破するために AI を使う——3:20–4:20 のナレーションと階段スライドを整理",
        "s5_title": "5 つ星サンドイッチ：AI 仮説 → テストのループ",
        "s5_p": [
            "「まずできるのは 5 つ星ホテルのサンドイッチを持ってきて材料を分解すること。パン、ソース、具は何か、これを AI で分析してみる」。画面ではサンドイッチが 3D で分解され、「パンを焼く温度、ソースの比率、材料を積む順番、これらすべてが結局味を決める」といいます。",
            "そこから <b>human-in-the-loop</b> のループが回ります。「AI が仮説を立て、その仮説でパンを作ってみて、味を見て、AI にフィードバックし、AI がまた仮説を立てる。この過程を繰り返しながら 5 つ星サンドイッチに近づいていく」。",
        ],
        "s5_diag1_cap": "動画のサンドイッチ分解スライドを描き直した図——パン・ソース・具を分解し、焼く温度・ソース比率・積む順番まで整えます。",
        "s5_diag1_aria": "サンドイッチの層：パン、ソース、チーズ、トマト、レタス、牛肉パティ、パン。焼く温度・ソース比率・積む順番を調整",
        "sw_sub": "5 つ星ホテルのサンドイッチ再現 · 3D 分解スライド",
        "sw_layers": ["パン（上）", "ソース", "チーズ", "トマト", "レタス", "牛肉パティ", "パン（下）"],
        "sw_col1": "味を決めるもの",
        "sw_tune": ["パンを焼く温度", "ソースの比率", "材料を積む順番"],
        "sw_note": "4:20–4:48 の 3D 分解スライド（パン・ソース・具）とナレーションを図に整理",
        "s5_diag2_cap": "動画の円形ループ図を描き直した図——AI 仮説 → 作ってみる → 味見 → フィードバック → AI 仮説、中央は human in the loop。",
        "s5_diag2_aria": "円形ループ：AI 仮説、作ってみる、味見、フィードバック、中央に human in the loop",
        "loop_sub": "Human in the loop · 画面の図を再現",
        "loop1_top": "AI 仮説", "loop1_right": "作ってみる", "loop1_bottom": "味見", "loop1_left": "フィードバック",
        "loop1_center": "Human in the loop",
        "loop1_note": "4:55–5:05 · AI が仮説 → 私がテスト → フィードバック → AI がまた仮説",
        "s6_title": "価格を下げる・自動化する",
        "s6_p": [
            "「味を再現できたら、次は価格を下げる。もっと安い材料で同じ味を出せるか AI とリサーチし、また味を見てフィードバックし、このループを回す」。画面のループは上のノードが <b>AI リサーチ</b>に変わります。",
            "「材料の単価比較や原価計算のような繰り返しの作業があれば、AI に任せて自動化すればよい。そうして空いた時間はまたサンドイッチの味を見ることに使い、限界を突破していく。そうすれば野心的な目標に到達できる」。",
        ],
        "s6_diag1_cap": "動画の 2 つ目のループ（価格を下げる）を描き直した図——AI リサーチ → 作ってみる → 味見 → フィードバック。",
        "s6_diag1_aria": "価格を下げるループ：AI リサーチ、作ってみる、味見、フィードバック",
        "loop2_top": "AI リサーチ", "loop2_right": "作ってみる", "loop2_bottom": "味見", "loop2_left": "フィードバック",
        "loop2_center": "価格を下げる",
        "loop2_note": "5:00–5:12 · 安い材料で同じ味を出すリサーチとフィードバックのループ",
        "s6_tbl": table(["繰り返しの作業", "動画での扱い"],
            [["材料の単価比較・原価計算", "AI に任せて自動化"],
             ["空いた時間", "またサンドイッチの味を見ることに使う"],
             ["自動化されたもの", "「自動化されたものは AI に任せて」——終盤の 3D 階段スライド"]]),
        "s7_title": "ED の 2 つの目標と結論",
        "s7_p": [
            "「私は 2 つの目標しか持っていません。どうすればもっと良い動画を作れるか。どうすれば自分のカテゴリで最大のトラフィックを集められるか。そしてそれをチャレンジ参加者にできるだけ易しく教えられるか。この二つにすべてをかけています。そこで出てくるボトルネックや問題を AI と一緒に解決している」。",
            "最後の文：「個人的には、AI 時代に最後まで生き残れるのは AI を上手く使う人ではなく、<b>ひとつの分野を最後まで深く掘る職人</b>だと思います」。",
        ],
        "s8_title": "制作方法・出典・原文",
        "s8_p": [
            "1920×1080 の横長トーキングヘッド。緑のリングのマイクに向かって灰色の壁の前で座る話者が中央か左に大きく出て、左上にチャプターチップ（<b>1. AI의 착각</b>、<b>2. 장인</b>）が付きます。挿入：① ハーネス・ループ・グラフのアイコンと「AI」モデルカード、② 出典表示付きのインセット映像（YouTube 하조운）、③ Slotbound のゲーム映像と 3D ロゴ、④ 3D サンドイッチ分解と円形ループ図（暗い木目背景＋右に話者インセット）、⑤ 夜空の下の 3D 階段ブロック。",
            "YouTube の説明欄・タグ・公開チャプターは空です。本ページの区分は左上のチャプターチップとスライドの切り替え時点に基づきます。",
        ],
        "s8_metrics_title": "自動分解結果",
        "s8_metrics": table(["項目", "値"],
            [["尺 · 解像度 · fps", "350.4 秒 · 1920×1080 · 30fps（16:9）"],
             ["ショット数", "{SHOTS}"],
             ["制作方法の自動推定", "{VERDICT} — 信頼度 {CONF}（画素統計のみ、VLM 未使用）"],
             ["検出したオーバーレイ", "字幕 · タイトル · テキストラベル · 静的グラフィック"],
             ["音声", "ラウドネス {LOUD} dBFS · ピーク {PEAK} dBFS · 音声 {VOICE}% の区間{SFX}"]]),
        "s8_note": "<b>自動分類は参考値です。</b>実際は実写トーキングヘッド + 3D 挿入スライドですが、画素統計の分類器は話者を CG/3D と判定しました。本ページは動画フレームを一切使わず、すべての図を写真・人物なしの SVG で描き直しています（肖像権）。",
        "s8_sources": [
            "元動画：<a href='https://youtu.be/eg0GmOVGcJM' target='_blank' rel='noopener'>https://youtu.be/eg0GmOVGcJM</a> — 애드(ED)「AI 시대에 돈 버는 유일한 방법」、2026.12.10 公開、5:50。",
            "動画内の事例・名前：アンドレイ・カーパシー、YouTube 하조운 チャンネルの教師、Slotbound とキム・ミン代表。",
            "本ページは学習目的の非公式な解剖で、ED・하조운・Slotbound とは関係ありません。数値・引用は動画の発話と画面からの転記で、独自検証はしていません。特に「月 2,000〜3,000」「1 週間 18 億」はナレーションの数字で、単位と事実の確認はしていません。",
            "すべての図は動画のスライド・グラフィックを写真・人物なしで SVG に描き直したものです。元の mp4 は本サイトでホストしていません。権利者の要請があれば公開を停止します。",
        ],
        "transcript_title": "原文字幕（韓国語）",
        "transcript_note": "動画の韓国語自動字幕を段落に分けた原文です。自動字幕は誤認識があるため、本文と照らして読んでください。",
        "footer_left": "元動画：<a href='https://youtu.be/eg0GmOVGcJM' target='_blank' rel='noopener'>애드(ED)</a><br>解剖 · 整理：dogebi",
        "footer_right": "数値は動画の画面表示を引用したもので、独自検証はしていません。<br>2026.12.18 · スナップショット",
    },
}

ORDER = ["ko", "en", "zh", "ja"]
DIRS = {"ko": "", "en": "en/", "zh": "zh/", "ja": "ja/"}

METRICS = {
    "ko": {"SHOTS": "27개", "VERDICT": "CG/3D 72% · AI 영상 21% · 코드/템플릿 6%", "CONF": "0.411",
           "LOUD": "-17.9", "PEAK": "0.0", "VOICE": "42", "SFX": " · 피치 약 157.5Hz · SFX 후보 186개(모두 미확정 신호 후보)"},
    "en": {"SHOTS": "27", "VERDICT": "CG/3D 72% · AI video 21% · code/template 6%", "CONF": "0.411",
           "LOUD": "-17.9", "PEAK": "0.0", "VOICE": "42", "SFX": " · pitch ~157.5 Hz · 186 SFX candidates (all unconfirmed signal candidates)"},
    "zh": {"SHOTS": "27 个", "VERDICT": "CG/3D 72% · AI 视频 21% · 代码/模板 6%", "CONF": "0.411",
           "LOUD": "-17.9", "PEAK": "0.0", "VOICE": "42", "SFX": " · 音高约 157.5Hz · 音效候选 186 个（均未确定）"},
    "ja": {"SHOTS": "27", "VERDICT": "CG/3D 72% · AI 映像 21% · コード/テンプレート 6%", "CONF": "0.411",
           "LOUD": "-17.9", "PEAK": "0.0", "VOICE": "42", "SFX": " · ピッチ約 157.5Hz · SFX 候補 186 件（すべて未確定）"},
}


def transcript_paras():
    s = (BASE / "transcript.js").read_text(encoding="utf-8")
    paras = re.findall(r'"((?:[^"\\]|\\.)*)"', s)
    return [p.replace('\\"', '"') for p in paras]


def build_page(code):
    d = dict(CONFIG[code])
    for k, v in METRICS[code].items():
        d["s8_metrics"] = d["s8_metrics"].replace("{" + k + "}", v)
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
</section>'''

    s2 = f'''<section id="s2">
<p class="kicker">02</p>
<h2>{esc(d["s2_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s2_p"])}
<div class="chartwrap">{flow_svg(d, d["s2_diag_aria"])}<p class="chartcap">{esc(d["s2_diag_cap"])}</p></div>
</section>'''

    s3 = f'''<section id="s3">
<p class="kicker">03</p>
<h2>{esc(d["s3_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s3_p"])}
{d["s3_tbl"]}
</section>'''

    s4 = f'''<section id="s4">
<p class="kicker">04</p>
<h2>{esc(d["s4_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s4_p"])}
<div class="chartwrap">{stairs_svg(d, d["s4_diag_aria"])}<p class="chartcap">{esc(d["s4_diag_cap"])}</p></div>
</section>'''

    s5 = f'''<section id="s5">
<p class="kicker">05</p>
<h2>{esc(d["s5_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s5_p"])}
<div class="chartwrap">{sandwich_svg(d, d["s5_diag1_aria"])}<p class="chartcap">{esc(d["s5_diag1_cap"])}</p></div>
<div class="chartwrap">{loop_svg(d, d["s5_diag2_aria"], d["loop1_top"], d["loop1_right"], d["loop1_bottom"], d["loop1_left"], d["loop1_center"], d["loop1_note"], d["loop_sub"])}<p class="chartcap">{esc(d["s5_diag2_cap"])}</p></div>
</section>'''

    s6 = f'''<section id="s6">
<p class="kicker">06</p>
<h2>{esc(d["s6_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s6_p"])}
<div class="chartwrap">{loop_svg(d, d["s6_diag1_aria"], d["loop2_top"], d["loop2_right"], d["loop2_bottom"], d["loop2_left"], d["loop2_center"], d["loop2_note"], d["loop_sub"])}<p class="chartcap">{esc(d["s6_diag1_cap"])}</p></div>
{d["s6_tbl"]}
</section>'''

    s7 = f'''<section id="s7">
<p class="kicker">07</p>
<h2>{esc(d["s7_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s7_p"])}
</section>'''

    s8 = f'''<section id="s8">
<p class="kicker">08</p>
<h2>{esc(d["s8_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s8_p"])}
<h3>{esc(d["s8_metrics_title"])}</h3>
{d["s8_metrics"]}
<p class="small">{d["s8_note"]}</p>
{''.join(f'<p class="small">{p}</p>' for p in d["s8_sources"])}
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
