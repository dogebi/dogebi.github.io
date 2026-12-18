#!/usr/bin/env python3
"""Build the 4-language teardown site for https://youtu.be/65T_QcluHCs.
Paper editorial sheet (yt-video-teardown-site v1.7.3): all visuals inline SVG, no photos."""
import html
import pathlib
import re

BASE = pathlib.Path(__file__).resolve().parent.parent
DATE = "2026.12.18"
SLUG = "no-capital-solo-0818"
VIDEO_ID = "65T_QcluHCs"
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


def three_svg(d, aria):
    W, H = 920, 330
    p = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}" xmlns="http://www.w3.org/2000/svg">']
    p.append(f'<text x="10" y="24" font-family="{MONO}" font-size="12.5" fill="var(--ink-3)">{esc(d["three_sub"])}</text>')
    for i, (head, body) in enumerate(d["three_cards"]):
        x = 20 + i * 296
        p.append(f'<rect x="{x}" y="44" width="278" height="196" rx="10" fill="var(--card)" stroke="var(--rule)" stroke-width="1.5"/>')
        p.append(f'<circle cx="{x+44}" cy="88" r="17" fill="var(--accent)" opacity="0.18"/>')
        p.append(f'<text x="{x+44}" y="95" text-anchor="middle" font-family="{MONO}" font-size="17" font-weight="700" fill="var(--accent)">{i+1}</text>')
        p.append(f'<text x="{x+70}" y="96" font-family="{SANS}" font-size="21" font-weight="700" fill="var(--ink)">{esc(head)}</text>')
        for j, ln in enumerate(body):
            p.append(f'<text x="{x+20}" y="{134 + j*27}" font-family="{SANS}" font-size="14.5" fill="var(--ink-2)">{esc(ln)}</text>')
    p.append(f'<text x="{W/2}" y="{H-18}" text-anchor="middle" font-family="{SANS}" font-size="14" font-weight="600" fill="var(--ink)">{esc(d["three_note"])}</text>')
    p.append('</svg>')
    return ''.join(p)


def fans_svg(d, aria):
    W, H = 920, 300
    p = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}" xmlns="http://www.w3.org/2000/svg">']
    p.append(f'<text x="10" y="24" font-family="{MONO}" font-size="12.5" fill="var(--ink-3)">{esc(d["fans_sub"])}</text>')
    # row 1
    p.append('<rect x="20" y="46" width="880" height="96" rx="10" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="1.4"/>')
    p.append(f'<text x="48" y="106" font-family="{SANS}" font-size="26" font-weight="700" fill="var(--ink)">{esc(d["fans_l1"])}</text>')
    p.append(f'<text x="872" y="106" text-anchor="end" font-family="{SANS}" font-size="30" font-weight="700" fill="var(--accent)">{esc(d["fans_v1"])}</text>')
    # row 2
    p.append('<rect x="20" y="158" width="880" height="96" rx="10" fill="var(--card)" stroke="var(--rule)" stroke-width="1.4"/>')
    p.append(f'<text x="48" y="218" font-family="{SANS}" font-size="20" fill="var(--ink-2)">{esc(d["fans_l2"])}</text>')
    p.append(f'<text x="872" y="218" text-anchor="end" font-family="{MONO}" font-size="20" font-weight="700" fill="var(--accent)">{esc(d["fans_v2"])}</text>')
    p.append(f'<text x="10" y="{H-12}" font-family="{SANS}" font-size="12.5" fill="var(--ink-3)">{esc(d["fans_note"])}</text>')
    p.append('</svg>')
    return ''.join(p)


def chain_svg(d, aria):
    W, H = 920, 268
    p = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}" xmlns="http://www.w3.org/2000/svg">']
    p.append(f'<text x="10" y="24" font-family="{MONO}" font-size="12.5" fill="var(--ink-3)">{esc(d["chain_sub"])}</text>')
    labels = d["chain_steps"]
    xs = [20, 246, 472, 698]
    for i, lab in enumerate(labels):
        weak = (i == d.get("chain_weak", 2))
        stroke = "var(--accent-2)" if weak else "var(--rule)"
        fill = "var(--card)" if weak else "var(--paper-2)"
        p.append(f'<rect x="{xs[i]}" y="58" width="202" height="80" rx="40" fill="{fill}" stroke="{stroke}" stroke-width="{2.6 if weak else 1.6}"/>')
        p.append(f'<text x="{xs[i]+101}" y="106" text-anchor="middle" font-family="{SANS}" font-size="18" font-weight="700" fill="{"var(--accent-2)" if weak else "var(--ink)"}">{esc(lab)}</text>')
        if i < 3:
            p.append(f'<path d="M{xs[i]+204} 98 h18" stroke="var(--ink-3)" stroke-width="2"/>')
            p.append(f'<path d="M{xs[i]+228} 98 l-8 -5 v10 z" fill="var(--ink-3)"/>')
        if weak:
            p.append(f'<text x="{xs[i]+101}" y="160" text-anchor="middle" font-family="{SANS}" font-size="13" font-weight="600" fill="var(--accent-2)">{esc(d["chain_weak_label"])}</text>')
    # breakdown chips under step 1
    p.append('<path d="M121 140 v26" stroke="var(--ink-3)" stroke-width="1.3"/>')
    for i, chip in enumerate(d["chain_chips"]):
        cx = 40 + i * 132
        p.append(f'<rect x="{cx}" y="170" width="110" height="46" rx="23" fill="var(--card)" stroke="var(--rule)" stroke-width="1.4"/>')
        p.append(f'<text x="{cx+55}" y="199" text-anchor="middle" font-family="{SANS}" font-size="15" fill="var(--ink-2)">{esc(chip)}</text>')
    p.append(f'<text x="10" y="{H-14}" font-family="{SANS}" font-size="13" fill="var(--ink-2)">{esc(d["chain_note"])}</text>')
    p.append('</svg>')
    return ''.join(p)


def burger_svg(d, aria):
    W, H = 920, 250
    p = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}" xmlns="http://www.w3.org/2000/svg">']
    p.append(f'<text x="10" y="24" font-family="{MONO}" font-size="12.5" fill="var(--ink-3)">{esc(d["burger_sub"])}</text>')
    rows = [(d["burger_bad"], "✗", "var(--accent-2)"), (d["burger_good"], "○", "var(--accent)")]
    for i, (txt, mark, col) in enumerate(rows):
        y = 44 + i * 96
        p.append(f'<rect x="20" y="{y}" width="880" height="78" rx="10" fill="var(--card)" stroke="var(--rule)" stroke-width="1.4"/>')
        p.append(f'<text x="44" y="{y+48}" font-family="{SANS}" font-size="19" fill="var(--ink)">{esc(txt)}</text>')
        p.append(f'<text x="876" y="{y+52}" text-anchor="end" font-family="{SANS}" font-size="26" font-weight="700" fill="{col}">{mark}</text>')
    p.append('</svg>')
    return ''.join(p)


def algo_svg(d, aria):
    W, H = 920, 220
    p = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}" xmlns="http://www.w3.org/2000/svg">']
    p.append(f'<text x="10" y="24" font-family="{MONO}" font-size="12.5" fill="var(--ink-3)">{esc(d["algo_sub"])}</text>')
    steps = d["algo_steps"]
    for i, st in enumerate(steps):
        x = 20 + i * 178
        last = (i == len(steps) - 1)
        p.append(f'<rect x="{x}" y="52" width="158" height="112" rx="10" fill="{"var(--accent)" if last else "var(--card)"}" opacity="{0.9 if last else 1}" stroke="{"var(--accent)" if last else "var(--rule)"}" stroke-width="1.6"/>')
        p.append(f'<text x="{x+22}" y="86" font-family="{MONO}" font-size="20" font-weight="700" fill="{"var(--paper)" if last else "var(--accent)"}">{i+1}</text>')
        p.append(f'<text x="{x+22}" y="122" font-family="{SANS}" font-size="16" font-weight="700" fill="{"var(--paper)" if last else "var(--ink)"}">{esc(st)}</text>')
        if not last:
            p.append(f'<path d="M{x+160} 108 h10" stroke="var(--ink-3)" stroke-width="1.6"/>')
    p.append(f'<text x="{W/2}" y="{H-18}" text-anchor="middle" font-family="{SANS}" font-size="13" fill="var(--ink-2)">{esc(d["algo_note"])}</text>')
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
        "title": "애드(ED) 「한번 알면 평생 써먹는 \"무자본\" 1인 사업 로드맵」 — 12분 05초 해부",
        "desc": "애드(ED)의 12분 영상을 장면별로 해부: 사업은 문제를 고르는 것(노아 케이건), 파타고니아, 문제 고르기 3요소, 1,000명 팬, 유튜브와 조회수, 사슬의 약한 고리, 자동화는 다섯 번째(테슬라·머스크).",
        "topbar": "영상 해부 노트 / 2026.12.18",
        "kicker": "영상 해부 · 1인 사업 · 무자본 로드맵",
        "h1": "자본 없이 시작하는<br><em>1인 사업</em>의<br>다섯 단계",
        "lede": "애드(ED)가 2026년 8월 18일 올린 12분 05초 영상입니다. 사업의 정의(문제를 고르고 그 문제를 가진 사람을 모으는 것)부터 시작해 <b>문제 해결 · 고객 · 병목 · 시스템 자동화</b> 다섯 단계를 순서대로 설명하는 로드맵입니다. 유튜브 설명란에 공개된 챕터(00:00 정의 / 02:37 문제 해결 / 05:46 고객 / 07:16 병목 / 09:32 시스템 자동화 / 11:40 정리)를 그대로 따릅니다.",
        "meta": [
            ("원본", "애드(ED)<br>「한번 알면 평생 써먹는 \"무자본\" 1인 사업 로드맵」"),
            ("공개", "2026.08.18 · 조회 18,541 (캡처 시점)"),
            ("영상", "12:05 (724.7초) · 1920×1080 30fps · 가로 16:9"),
            ("공개 챕터", "정의 0:00 · 문제 해결 2:37 · 고객 5:46 · 병목 7:16 · 시스템 자동화 9:32 · 정리 11:40"),
        ],
        "toc": ["한눈에", "정의 — 사업은 문제를 고르는 것", "문제 고르기: 좋아함 · 잘함 · 수요", "수요: 1,000명이면 충분하다", "고객 — 조회수가 아니라 '문제를 가진 사람 수'", "병목 — 사슬의 가장 약한 고리", "시스템 자동화 — 다섯 번째 단계", "정리", "제작 방식·출처·원문 자막"],
        "kpis": [("12:05", "영상 길이 (724.7초)"), ("5단계", "정의 · 문제 해결 · 고객 · 병목 · 자동화"), ("1,000명", "연 10만 원 × 1,000명 = 1억 (진짜 팬)"), ("5번", "머스크 알고리즘에서 자동화의 순서")],
        "s1_title": "한눈에",
        "s1_p": [
            "영상은 “막 1인 사업을 시작했는데 어디서부터 어떻게 해야 될지 모르겠다”는 분들을 위해 만들어졌습니다. 목차는 <b>정의 → 문제 해결 → 고객 → 병목 → 시스템 자동화</b> 다섯 단계이고, 마지막에 정리로 마무리합니다.",
            "핵심 주장은 두 가지입니다. 하나, 사업은 “<b>내가 어떤 문제를 해결할지 고르고, 그 문제를 가진 사람들을 모으는 것</b>”으로, 자본과 직원이 먼저가 아닙니다. 둘, <b>자동화는 마지막</b>입니다 — “쓰레기를 자동화해 봤자 더 많은 쓰레기가 나올 뿐”이라고 말합니다.",
        ],
        "s1_claims_title": "영상이 주장하는 것 · 확인 방법",
        "s1_claims": table(
            ["주장", "영상에서 확인되는 근거", "이 페이지의 태도"],
            [["사업 = 문제를 고르고 그 문제를 가진 사람을 모으는 것", "0:20–0:37 노아 케이건 인용 (페이스북 초창기 멤버)", "나레이션 인용"],
             ["자본·직원이 먼저라는 건 거꾸로된 생각", "0:38–1:18 나레이션 (일론 머스크 예시)", "나레이션 인용"],
             ["파타고니아도 작게, 자본 없이 시작했다", "1:18–2:34 파타고니아 로고 카드 + 창업자 스토리 + 나레이션", "화면·나레이션 인용 (기업가치 4조원은 나레이션)"],
             ["문제 고르기의 세 요소는 좋아함·잘함·수요", "2:48–4:47 카드 1·2·3 + 알렉스 호무지 인용", "나레이션 인용"],
             ["잘함은 타인의 해결을 보고 드는 내 감정으로 가늠", "4:08–4:42 나레이션", "나레이션 인용"],
             ["1인 사업은 진짜 팬 1,000명이면 된다", "4:53–5:20 “1,000 fans” 화면 + 케빈 켈리 인용", "화면 인용. 연 10만 원은 나레이션의 가정"],
             ["전자책·코칭으로 시작하는 게 가장 좋다", "5:33–5:46 나레이션", "개인 의견으로 표시"],
             ["조회수는 중요하지 않고, 문제를 가진 사람 수가 유일하게 중요한 숫자", "6:10–6:22 나레이션", "나레이션 인용"],
             ["알렉스 호무지: 구독자 440만, 최근 영상 12만·8만·6만 → 조회수만 보면 적자", "6:26–7:10 나레이션 + 영상 썸네일 띠", "나레이션 인용"],
             ["사업은 사슬 — 가장 약한 고리를 찾아 강화한다", "7:55–9:32 사슬 다이어그램(영상–고객–…) + 유튜브 영상 쪼개기", "화면 인용"],
             ["자동화는 마지막, 쓰레기를 자동화하면 쓰레기만 늘어난다", "9:37–10:00 나레이션 + 햄버거 예시", "나레이션 인용"],
             ["테슬라 2018 모델 3 과도한 자동화는 실수였다", "10:18–10:45 테슬라 인용 카드 + 나레이션", "화면·나레이션 인용"],
             ["머스크 5단계 알고리즘에서 자동화는 5번", "10:38–10:45 화면 카드 “5단계 알고리즘”", "화면 인용"],
             ["콘텐츠 제작을 쪼개 AI가 대체할 요소를 맡긴다", "11:11–11:33 나레이션", "나레이션 인용"]]
        ),
        "s2_title": "정의 — 사업은 문제를 고르는 것",
        "s2_p": [
            "페이스북 초창기 멤버 <b>노아 케이건</b>의 말로 시작합니다. “사업이란 건 내가 어떤 문제를 해결할지 고르고, 그 문제를 갖고 있는 사람들을 모으는 것.” 보통은 자본과 직원이 먼저 필요하다고 생각하지만, “이게 완전히 거꾸로 된 생각”이라는 것입니다. 문제가 먼저 있고, <b>혼자 해결할 수 없을 때</b> 자본과 직원이 들어갑니다.",
            "예로 일론 머스크의 ‘인류를 다행성 종족으로’는 혼자 못 하니 투자와 직원이 필요하지만, “내가 어릴 때부터 영어를 못 했어서 결핍이 있고 그걸 해결한 경험이 있어서 다른 영어 못 하는 사람들의 문제를 해결하려 한다면 자본과 직원이 필요 없다”고 말합니다.",
            "이어서 <b>파타고니아</b>(영상 기준 기업가치 4조원)의 창업자 아본 신하드 이야기를 합니다. 암벽 등반 매니아였는데, 암벽에 박는 쇠(피톤)가 한 번 쓰면 재사용이 안 되자 ‘재사용할 수 있는 쇠를 만들자’고 생각했고, 돈이 없어 <b>폐기물 야적장에서 재료를 모으고 대장장이 일을 독학</b>해 부모님 집 뒷뜰에서 만들기 시작해 등반 친구들에게 팔았다는 것입니다. “이런 큰 회사들조차도 내가 풀고 싶은 문제를 먼저 정리했고 거기서부터 시작했다”는 것입니다.",
        ],
        "s2_tbl": table(["단계", "파타고니아가 한 일"],
            [["문제", "암벽 등반용 쇠(피톤)가 한 번 쓰면 재사용이 안 된다"],
             ["해결 시도", "폐기물 야적장에서 재료를 모으고, 대장장이 일을 독학"],
             ["판매", "부모님 집 뒷뜰에서 만든 재사용 가능한 쇠를 등반 친구들에게 판매"]]),
        "s3_title": "문제 고르기: 좋아함 · 잘함 · 수요",
        "s3_p": [
            "알렉스 호무지의 말을 빌린 세 요소로, 해결할 문제를 고릅니다. ① <b>좋아함</b> — “사업이 무지막지하게 힘들기 때문에”, “결과가 언제 나올지 모르고 일한 만큼 돈이 들어오지 않는 불안정함을 이겨내려면” 그 문제를 해결하는 것 자체를 좋아해야 합니다. 스티브 잡스의 스탠포드 연설도 같은 맥락으로 인용됩니다.",
            "② <b>잘함</b> — 찰리 멍거의 “내가 현명하고 그들이 멍청한 게임을 해라. 믿어라, 그게 더 잘된다. 멍청한 경쟁자들에게 신의 축복이 있기를”을 인용합니다. 영상은 자신만의 <b>리트머스지</b>를 소개합니다. 다른 사람이 그 문제를 해결하는 걸 보고 “와 대단하다”고 느끼면 내가 못할 가능성이 높고, “<b>왜 저렇게 문제를 푸는 거지?</b>”라고 생각이 들면 내가 잘할 가능성이 높다는 것입니다.",
            "③ <b>수요</b> — 뒤에서 따로 다룹니다. 세 요소를 다루는 화면은 “좋아함 ✔ 잘함 ✘ 수요 ✔”처럼 두 개 정도만 맞는 경우가 보통임을 보여 줍니다.",
        ],
        "s3_diag_cap": "영상의 3요소(좋아함·잘함·수요)를 다시 그린 도식 — 세 가지가 겹치는 문제를 고르고, 보통은 두 개만 맞습니다.",
        "s3_diag_aria": "문제 고르기 세 요소: 좋아함, 잘함, 수요 — 세 가지가 겹치는 문제를 고른다",
        "three_sub": "문제 고르기 · 알렉스 호무지의 세 요소",
        "three_cards": [["좋아함", ["힘들고 결과가 불확실한 사업을", "버티게 하는 힘", "스티브 잡스 스탠포드 연설"]],
                        ["잘함", ["멍거: 내가 현명하고 그들이", "멍청한 게임을 해라", "리트머스: “왜 저렇게 풀지?”"]],
                        ["수요", ["수요가 많은 시장은 대기업과 경쟁", "1인 사업은 적거나 낮아도 됨", "있는지만 확인"]]],
        "three_note": "세 가지가 겹치는 문제를 고른다 · 화면은 “보통 두 개만 맞는다”는 예를 보여 줍니다",
        "s4_title": "수요: 1,000명이면 충분하다",
        "s4_p": [
            "보통 수요는 많을수록 좋다고 생각하지만, “1인 사업가들은 이게 적당하거나 낮은 게 더 나을 수도 있어요. 수요가 넘치는 시장은 거대한 대기업들이랑 경쟁해야 되거든요.”",
            "와이얼드 공동 창업자 <b>케빈 켈리</b>의 ‘1,000명의 진짜 팬’을 인용합니다. “내 진짜 팬들 1,000명만 있으면 된다.” 1,000명이 1년 동안 10만 원을 쓰면 1억이 됩니다. 한국에 대입하면 5,500만 명 중 1,000명은 <b>5만 명 중 한 명</b> 꼴이라는 계산입니다.",
            "그래서 “내가 수조 원짜리 기업을 만들 게 아니라면, 수요가 많은지를 보는 게 아니라 <b>있는지만 확인</b>하면 된다”고 말합니다. 예로 “나랑 비슷한 카테고리 채널이 2~3년 운영되고 있다면 수요가 있다는 뜻”이라고 합니다. 마지막으로 개인적인 생각으로는 <b>전자책이나 코칭 서비스</b>로 시작하는 것이 가장 좋다고 말합니다 — 마음껏 테스트할 수 있고 실패해도 거의 지장이 없기 때문입니다.",
        ],
        "s4_diag_cap": "케빈 켈리 ‘1,000명의 진짜 팬’ 계산을 다시 그린 도식 — 1,000명 × 연 10만 원 = 1억 원, 한국 인구 기준 5만 명 중 1명.",
        "s4_diag_aria": "1000명 곱하기 연 10만원은 1억원, 한국 5500만명 중 1000명은 5만명 중 1명",
        "fans_sub": "1,000 true fans · 케빈 켈리",
        "fans_l1": "진짜 팬 1,000명 × 1년에 10만 원",
        "fans_v1": "= 1억 원",
        "fans_l2": "한국 인구 5,500만 명 기준 → 1,000명은",
        "fans_v2": "5만 명 중 1명",
        "fans_note": "영상 4:53–5:20 나레이션 · 계산의 가정은 화자 본인의 예시",
        "s5_title": "고객 — 조회수가 아니라 '문제를 가진 사람 수'",
        "s5_p": [
            "문제를 찾았으면 그 문제를 가진 고객을 모읍니다. 크리에이터를 섭외해 광고를 만들 수도 있지만 “우리는 돈이 없잖아요. 그러니까 돈 대신 <b>시간</b>을 써서 유튜브로 콘텐츠를 만드는 거죠.” 영상 기준은 하나입니다. “내가 해결하려는 문제를 가진 사람들이 이 영상을 좋아할까, 관심 있어 할까?”",
            "“많은 분들이 조회수가 중요하다고 생각하는데 사실 조회수는 전혀 중요하지 않습니다. <b>내가 해결하려는 문제를 가진 사람의 수</b>가 유일하게 중요한 숫자예요.” 예로 알렉스 호무지(구독자 약 440만)를 듭니다. 최근 영상 세 개 조회수가 12만·8만·6만 수준이라 조회수만 보면 편집·음향 팀이 있어 무조건 적자지만, 그가 고객 한 명에게 크게는 몇 억까지 받기 때문에 <b>조회수 100만에서 고객 한 명</b>이 발생하면 조회수 1,000만 영상과 같다는 것입니다.",
        ],
        "s5_tbl": table(["구분", "조회수", "결과"],
            [["알렉스 호무지", "100", "3천만 원"],
             ["일반", "100,000,000", "3천만 원"]]),
        "s5_note": "영상 6:42–6:48 화면의 비교 예시. 바로 앞 슬라이드에는 사람 아이콘 → 300,000,000원(고객 1명이 쓰는 금액, “크게는 몇 억까지”) 표시가 나옵니다.",
        "s6_title": "병목 — 사슬의 가장 약한 고리",
        "s6_p": [
            "사업을 시작하면 해야 될 일이 한 100개쯤 생기지만, “그 100개 중에 매출을 올리는 건 딱 한 가지일 가능성이 되게 높아요. 사업은 <b>사슬처럼 연결</b>돼 있어서 그래요.” 영상은 사슬을 <b>고객을 찾고 · 신뢰를 쌓고 · 판매를 일으키고 · 재구매를 일으키는</b> 네 단계로 크게 나눕니다.",
            "어느 한 곳이 약하면 거기서 사슬이 끊기고, 다른 곳을 아무리 강화해도 사슬은 끊어집니다. 그래서 목표는 “아무 데나 강화를 시키는 게 아니라 <b>가장 약한 부분을 포착</b>하고 그 부분을 강화시키는 것”입니다.",
            "팁은 <b>쪼개기</b>입니다. 예를 들어 고객이 안 모이면 유튜브 콘텐츠에 문제가 있다는 것이고, 다시 <b>클릭률 · 인트로 · 바디</b> 세 개로 쪼개서 유튜브 스튜디오 데이터에서 가장 약한 사슬을 찾습니다. “사슬을 구조화시키고 가장 약한 부분을 찾고 강화하는 걸 끊임없이 반복”하고, 어디가 문제인지 모르겠다면 더 잘게 쪼개 봅니다.",
        ],
        "s6_diag_cap": "영상의 사슬 다이어그램을 다시 그린 도식 — 고객 유입 → 신뢰 → 판매 → 재구매 중 가장 약한 고리(빨간 테두리)를 찾고, ‘고객 유입’은 클릭률·인트로·바디로 쪼갭니다.",
        "s6_diag_aria": "사슬 도식: 고객 유입, 신뢰, 판매, 재구매 중 판매가 약한 고리, 고객 유입은 클릭률·인트로·바디로 쪼갠다",
        "chain_sub": "사업은 사슬 — 가장 약한 고리를 찾아 강화한다",
        "chain_steps": ["고객 유입", "신뢰", "판매", "재구매"],
        "chain_weak": 2,
        "chain_weak_label": "약한 고리 예시",
        "chain_chips": ["클릭률", "인트로", "바디"],
        "chain_note": "영상 7:55–9:32 다이어그램과 쪼개기 설명을 도식으로 정리",
        "s7_title": "시스템 자동화 — 다섯 번째 단계",
        "s7_p": [
            "시스템과 자동화가 마지막인 이유는 “<b>뭐라도 팔려야 시스템을 만들 수 있어서</b>”입니다. 요즘 AI로 뭐든지 자동화하려 하지만 “쓰레기를 자동화해 봤자 더 많은 쓰레기가 나올 뿐”입니다. 예로 “맛없는 햄버거를 100개 자동으로 찍어내 봐야 아무도 안 산다”며, 먼저 맛있는 햄버거를 만들고, 레시피를 정립하고, 그다음에 찍어내라고 말합니다.",
            "일론 머스크가 “제일 뼈 아프게 배운” 예로 2018년 테슬라 모델 3를 듭니다. 공장을 거의 완전 자동화하려다 실패해 “자동차 라인을 다 뜯어내고 다시 사람을 썼다”는 것입니다. 이후 “<b>테슬라의 과도한 자동화는 실수였다. 정확히는 내 실수였다</b>”고 올렸고, <b>5단계 알고리즘</b> — ① 요구 사항을 의심하라 ② 지워라 ③ 단순하게 만들어라 ④ 빠르게 만들어라 ⑤ <b>그리고 나서야 자동화하라</b> — 를 만들었습니다. 찰리 멍거의 “똑똑한 엔지니어가 저지르는 가장 흔한 실수는 애초에 존재하면 안 되는 걸 최적화하는 것”도 인용됩니다 — 맛없는 햄버거를 더 빨리 만드는 기계를 사는 일입니다.",
            "1인 기업가에게 적용하면 이렇습니다. 콘텐츠에 어느 정도 조회수가 나온다고 할 때, 콘텐츠를 만드는 방식을 다 쪼개 열거하고 그중 <b>AI가 대체할 수 있는 요소</b>를 파악해 맡깁니다. 그러면 주 1개 만들던 것이 2개, 3개로 늘어납니다.",
        ],
        "s7_diag1_cap": "맛없는 햄버거 비유를 도식으로 — 맛없는 버거를 100개 자동 생산해도 ✗, 맛있는 버거 → 레시피 → 자동화가 ○.",
        "s7_diag1_aria": "햄버거 비유: 맛없는 버거를 100개 자동 생산해도 안 팔리고, 맛있는 버거를 레시피화한 뒤에 자동화한다",
        "burger_sub": "쓰레기를 자동화하면 더 많은 쓰레기가 나온다",
        "burger_bad": "맛없는 햄버거 → 100개 자동 생산",
        "burger_good": "맛있는 햄버거 → 레시피 정립 → 그다음 자동화",
        "s7_diag2_cap": "머스크의 5단계 알고리즘 화면을 다시 그린 도식 — 자동화는 다섯 번째(강조).",
        "s7_diag2_aria": "5단계 알고리즘: 요구사항 의심, 삭제, 단순화, 속도, 그 다음에 자동화",
        "algo_sub": "5단계 알고리즘 · 일론 머스크",
        "algo_steps": ["요구사항 의심", "지워라", "단순하게", "빠르게", "자동화"],
        "algo_note": "영상 10:38–10:45 화면 · “가장 중요한 건 자동화가 5번이라는 것”",
        "s8_title": "정리",
        "s8_p": [
            "영상의 정리 화면은 네 줄입니다. “① 좋아함 × 잘함 × 수요 — 문제 고르기 ② 유튜브로 사람 모으기 ③ 약한 고리 고치기 ④ 자동화.” 그리고 “여기에는 수만 가지 문제들과 디테일들이 숨어 있지만, 그런 디테일들은 <b>시작을 해 봐야 알 수 있는 것들</b>”이라고 말합니다.",
        ],
        "s8_tbl": table(["단계", "영상의 요지"],
            [["정의", "사업 = 문제를 고르고 그 문제를 가진 사람을 모으는 것"],
             ["문제 해결", "좋아함 · 잘함 · 수요 — 잘함은 타인의 해결에 대한 내 감정으로 확인"],
             ["고객", "유튜브로 문제를 가진 사람을 모은다. 유일하게 중요한 숫자는 조회수가 아니라 문제를 가진 사람 수"],
             ["병목", "고객 유입 → 신뢰 → 판매 → 재구매 사슬에서 가장 약한 고리를 찾아 쪼개고 강화"],
             ["시스템 자동화", "뭐라도 팔린 다음, 5단계 알고리즘의 마지막에 자동화"],
             ["정리", "문제 고르기 → 유튜브로 사람 모으기 → 약한 고리 고치기 → 자동화"]]),
        "s9_title": "제작 방식·출처·원문 자막",
        "s9_p": [
            "1920×1080 가로 토킹헤드입니다. 회색 벽을 배경으로 마이크 앞에 앉은 화자가 오른쪽에 작게 나오고, 화면 왼쪽 2/3가 <b>흰 종이 질감의 슬라이드</b>(손으로 찢은 듯한 오른쪽 경계)입니다. 슬라이드는 손그림 다이어그램(원·화살표·사슬), 텍스트 카드, 인용문, 사진/삽입 클립(파타고니아 스토리, 알렉스 호무지·멍거·머스크 인물 카드, 햄버거 이미지, 테슬라 공장)으로 구성됩니다. 각 장 시작에 “1. 정의” 같은 큰 챕터 카드가 나옵니다.",
            "유튜브 설명란에는 챕터 목록만 있고(00:00 정의 / 02:37 문제 해결 / 05:46 고객 / 07:16 병목 / 09:32 시스템 자동화 / 11:40 정리) 태그는 비어 있습니다.",
        ],
        "s9_metrics_title": "자동 분해 결과",
        "s9_metrics": table(["항목", "값"],
            [["길이 · 해상도 · fps", "724.7초 · 1920×1080 · 30fps (16:9)"],
             ["샷 수", "{SHOTS}"],
             ["자동 추정 제작 방식", "{VERDICT} — 신뢰도 {CONF} (픽셀 통계만 사용, VLM 미사용)"],
             ["검출된 오버레이", "자막 · 타이틀 · 텍스트 라벨 · 정적 그래픽"],
             ["오디오", "라우드니스 {LOUD} dBFS · 피크 {PEAK} dBFS · 음성 {VOICE}% 구간{SFX}"]]),
        "s9_note": "<b>자동 분류는 참고용입니다.</b> 실제 영상은 실사 토킹헤드 + 종이 슬라이드 그래픽인데, 픽셀 통계 기반 분류기가 발표자를 CG/3D로 읽었습니다. 이 페이지에는 영상 프레임을 싣지 않고, 모든 도판을 사진·인물 없이 SVG로 다시 그렸습니다(초상권).",
        "s9_sources": [
            "원본 영상: <a href='https://youtu.be/65T_QcluHCs' target='_blank' rel='noopener'>https://youtu.be/65T_QcluHCs</a> — 애드(ED) 「한번 알면 평생 써먹는 \"무자본\" 1인 사업 로드맵」, 2026.08.18 공개, 12:05.",
            "영상에 인용된 사람·회사: 노아 케이건(페이스북 초창기 멤버) · 파타고니아와 창업자 아본 신하드 · 알렉스 호무지 · 스티브 잡스(스탠포드 연설) · 찰리 멍거 · 케빈 켈리(와이얼드, ‘1,000 true fans’) · 일론 머스크와 테슬라 2018 모델 3.",
            "이 페이지는 공부 목적의 비공식 해부이며 애드(ED)와 무관합니다. 수치·인용은 영상 발화와 화면에서 옮겼고 독립 검증하지 않았습니다.",
            "모든 시각 자료는 원본 영상의 슬라이드·그래픽을 사진이나 인물 없이 SVG로 다시 그린 것입니다. 원본 mp4는 이 사이트에 호스팅하지 않으며, 권리자의 요청이 있으면 게시를 중단하겠습니다.",
        ],
        "transcript_title": "원문 자막 (한국어)",
        "transcript_note": "영상의 한국어 자동 자막을 문단 단위로 정리한 원문입니다. 자동 자막이라 오인식이 있을 수 있으니 본문과 대조해 읽으세요.",
        "footer_left": "원본 영상: <a href='https://youtu.be/65T_QcluHCs' target='_blank' rel='noopener'>애드(ED)</a><br>영상 해부 · 정리: dogebi",
        "footer_right": "수치는 영상 화면 표시 인용이며 독립 검증하지 않았습니다.<br>2026.12.18 · 스냅샷",
        "ch_title": "공개 챕터 (유튜브 설명란)",
    },
    "en": {
        "lang": "en", "name": "English", "home": "../", "prefix": "../",
        "title": "ED's “A no-capital one-person business roadmap” — a 12:05 video torn down",
        "desc": "Teardown of ED's 12:05 Korean talking-head video: business is choosing a problem (Noah Kagan), Patagonia, the three criteria (like, good at, demand), 1,000 true fans, YouTube and views, the weakest link in the chain, and automation as step five.",
        "topbar": "Video teardown note / 2026.12.18",
        "kicker": "Video teardown · Solopreneurship · Zero-capital roadmap",
        "h1": "Five steps to a<br>one-person business,<br>started with <em>no capital</em>",
        "lede": "A 12:05 video published by ED (애드) on 18 August 2026. Starting from the definition of business — choose a problem and gather the people who have it — it walks through five steps: <b>problem · customers · bottleneck · system automation</b>, following the public chapter list in the description (00:00 definition / 02:37 problem solving / 05:46 customers / 07:16 bottleneck / 09:32 automation / 11:40 summary).",
        "meta": [
            ("Source", "애드(ED)<br>“한번 알면 평생 써먹는 \"무자본\" 1인 사업 로드맵” (A no-capital one-person business roadmap)"),
            ("Published", "2026.08.18 · 18,541 views (at capture)"),
            ("Video", "12:05 (724.7 s) · 1920×1080 30 fps · 16:9"),
            ("Public chapters", "Definition 0:00 · Problem solving 2:37 · Customers 5:46 · Bottleneck 7:16 · Automation 9:32 · Summary 11:40"),
        ],
        "toc": ["At a glance", "Definition — business is choosing a problem", "Choosing a problem: like, good at, demand", "Demand: 1,000 people is enough", "Customers — the number of people with the problem", "Bottleneck — the weakest link", "System automation — step five", "Summary", "Production, sources, transcript"],
        "kpis": [("12:05", "Runtime (724.7 s)"), ("5 steps", "Definition · problem · customers · bottleneck · automation"), ("1,000", "100k won a year × 1,000 = 100M won (true fans)"), ("Step 5", "Where automation sits in Musk's algorithm")],
        "s1_title": "At a glance",
        "s1_p": [
            "The video is made for people who “just started a one-person business and have no idea where to start.” The outline is five steps — <b>definition → problem solving → customers → bottleneck → system automation</b> — ending with a summary.",
            "Two core claims. First, business is “<b>choosing which problem you will solve and gathering the people who have it</b>” — capital and staff do not come first. Second, <b>automation comes last</b>: “automating trash just produces more trash.”",
        ],
        "s1_claims_title": "What the video claims · how this page treats it",
        "s1_claims": table(
            ["Claim", "Evidence in the video", "How this page treats it"],
            [["Business = choose a problem and gather the people who have it", "0:20–0:37 quoting Noah Kagan (early Facebook team)", "Narration quote"],
             ["Capital and staff first is backwards", "0:38–1:18 narration (Elon Musk example)", "Narration quote"],
             ["Patagonia also started small, with no capital", "1:18–2:34 Patagonia logo card + founder story + narration", "Screen and narration quote (the 4 trillion won valuation is narration)"],
             ["Three criteria to pick a problem: like, good at, demand", "2:48–4:47 cards 1·2·3 + Alex Hormozi quote", "Narration quote"],
             ["‘Good at’ is read from your feeling at how others solve it", "4:08–4:42 narration", "Narration quote"],
             ["A one-person business needs 1,000 true fans", "4:53–5:20 on-screen “1,000 fans” + Kevin Kelly quote", "Screen quote. The 100k won a year is the speaker's assumption"],
             ["Starting with an e-book or coaching is best", "5:33–5:46 narration", "Marked as personal opinion"],
             ["Views don't matter; the only number that matters is people with the problem", "6:10–6:22 narration", "Narration quote"],
             ["Alex Hormozi: 4.4M subscribers, recent videos 120k·80k·60k → a loss on views alone", "6:26–7:10 narration + thumbnail strip", "Narration quote"],
             ["Business is a chain — find and fix the weakest link", "7:55–9:32 chain diagram + YouTube breakdown", "Quoted from screen"],
             ["Automation is last; automating trash makes more trash", "9:37–10:00 narration + hamburger example", "Narration quote"],
             ["Tesla's 2018 Model 3 over-automation was a mistake", "10:18–10:45 Tesla quote card + narration", "Screen and narration quote"],
             ["Automation is step 5 of Musk's five-step algorithm", "10:38–10:45 “5-step algorithm” card", "Quoted from screen"],
             ["Break content production down and hand AI replaceable parts", "11:11–11:33 narration", "Narration quote"]]
        ),
        "s2_title": "Definition — business is choosing a problem",
        "s2_p": [
            "It starts with <b>Noah Kagan</b>, an early Facebook team member: “Business is choosing which problem you will solve and gathering the people who have that problem.” People usually think capital and staff come first, but “that's completely backwards.” The problem comes first; only when you <b>can't solve it alone</b> do capital and staff enter.",
            "Example: making humanity a multiplanetary species like Elon Musk needs investment and staff, but “if I've been bad at English since childhood, have a deficit and an experience of solving it, and I try to solve the problem of others who can't speak English, then I don't need capital or staff.”",
            "Then the story of <b>Patagonia</b> (a 4 trillion won valuation per the video) and founder Yvon Chouinard: a climbing addict, he noticed the pitons hammered into rock couldn't be reused and thought, ‘I should make reusable ones.’ With no money he <b>gathered materials at a scrap yard, taught himself blacksmithing</b>, made them in his parents' backyard and sold them to climbing friends — that was the start of Patagonia. “Even big companies first settled the problem they wanted to solve.”",
        ],
        "s2_tbl": table(["Step", "What Patagonia did"],
            [["Problem", "Climbing pitons could only be used once"],
             ["Attempt", "Gathered materials at a scrap yard, self-taught blacksmithing"],
             ["Sell", "Sold reusable pitons made in his parents' backyard to climbing friends"]]),
        "s3_title": "Choosing a problem: like, good at, demand",
        "s3_p": [
            "Three criteria, borrowed from Alex Hormozi. ① <b>Like</b> — “business is brutally hard”, and “since you don't know when results will come and money isn't steady like a salary, you have to actually like solving that problem.” Steve Jobs's Stanford speech is cited in the same vein.",
            "② <b>Good at</b> — quoting Charlie Munger: “Play games where you are wise and they are stupid. Believe me, it works better. God bless stupid competitors.” The video offers its own <b>litmus test</b>: watch someone else solve that problem — if you think “wow, that's amazing,” you probably can't; if you think “<b>why are they solving it that way?</b>”, you probably can.",
            "③ <b>Demand</b> — covered next. The on-screen cards show “like ✔ good at ✘ demand ✔”: usually only two of the three line up.",
        ],
        "s3_diag_cap": "The video's three criteria redrawn — pick a problem where all three overlap; usually only two do.",
        "s3_diag_aria": "Three criteria for choosing a problem: like, good at, demand — pick the overlap of all three",
        "three_sub": "Choosing a problem · Alex Hormozi's three criteria",
        "three_cards": [["Like", ["Keeps you going through hard work", "and uncertain results", "Steve Jobs' Stanford speech"]],
                        ["Good at", ["Munger: play games where you are", "wise and they are stupid", "Litmus: “why solve it that way?”"]],
                        ["Demand", ["Big demand means competing", "with giants; for solopreneurs low", "demand can be better — just check it exists"]]],
        "three_note": "Pick the problem where the three overlap · the slides show “usually only two match”",
        "s4_title": "Demand: 1,000 people is enough",
        "s4_p": [
            "You'd think more demand is better, but “for one-person businesses, moderate or even low demand can be better. Markets overflowing with demand mean competing with giant companies.”",
            "He quotes Wired co-founder <b>Kevin Kelly</b>'s ‘1,000 true fans’: “You only need 1,000 real fans.” 1,000 people spending 100,000 won a year is 100 million won. Applied to Korea's 55 million people, 1,000 fans is <b>one in 55,000</b>.",
            "So “unless you're building a multi-trillion-won company, don't check whether demand is huge — just check that it <b>exists</b>.” Example: “a channel in a similar category running for 2–3 years means demand exists.” His personal view: starting with an <b>e-book or coaching</b> is best — you can test freely and failure costs little.",
        ],
        "s4_diag_cap": "Kevin Kelly's ‘1,000 true fans’ arithmetic redrawn — 1,000 × 100k won a year = 100M won, or one in 55,000 people in Korea.",
        "s4_diag_aria": "1,000 fans times 100k won a year equals 100 million won; in Korea that is one in 55,000 people",
        "fans_sub": "1,000 true fans · Kevin Kelly",
        "fans_l1": "1,000 true fans × 100,000 won a year",
        "fans_v1": "= 100M won",
        "fans_l2": "Against Korea's 55 million people, 1,000 is",
        "fans_v2": "one in 55,000",
        "fans_note": "Narration at 4:53–5:20 · the arithmetic assumptions are the speaker's example",
        "s5_title": "Customers — the number of people with the problem",
        "s5_p": [
            "With a problem chosen, you gather the customers who have it. You could pay creators for ads, but “we have no money, so we spend <b>time</b> instead and make YouTube content.” One test: “Will the people who have the problem I'm solving like this video, be interested in it?”",
            "“Many think views matter, but views don't matter at all. <b>The number of people who have the problem I'm solving</b> is the only number that matters.” Example: Alex Hormozi (~4.4M subscribers). His last three videos got about 120k, 80k and 60k views, which on views alone is a loss with an editing and sound team — but since one customer can pay tens to hundreds of millions of won, <b>100k views with one customer</b> equals a 10M-view video.",
        ],
        "s5_tbl": table(["", "Views", "Result"],
            [["Alex Hormozi", "100", "30 million won"],
             ["Typical", "100,000,000", "30 million won"]]),
        "s5_note": "The comparison example on screen at 6:42–6:48. The slide just before shows a person icon → 300,000,000 won (what one customer spends, “up to hundreds of millions”).",
        "s6_title": "Bottleneck — the weakest link",
        "s6_p": [
            "Starting a business creates about 100 things to do, but “only one of those 100 is likely to generate revenue. Business is <b>connected like a chain</b>.” The chain has four big stages: <b>find customers · build trust · make sales · drive repeat purchases</b>.",
            "If one place is weak the chain breaks there, and strengthening anywhere else changes nothing. So the goal is “not to strengthen at random but to <b>catch the weakest part</b> and strengthen it.”",
            "The tip is <b>splitting</b>: if customers aren't gathering, the YouTube content is the problem; split it into <b>click-through rate · intro · body</b> and use YouTube Studio data to find the weakest link. “Structure the chain, find the weakest part, strengthen it — repeat endlessly,” splitting finer when you can't tell what's wrong.",
        ],
        "s6_diag_cap": "The video's chain diagram redrawn — among customer inflow → trust → sales → repeat purchase, find the weakest link (red outline); ‘customer inflow’ splits into click-through rate, intro, body.",
        "s6_diag_aria": "Chain diagram: customer inflow, trust, sales, repeat purchase with sales as the weak link; customer inflow splits into click-through rate, intro, body",
        "chain_sub": "Business is a chain — find and strengthen the weakest link",
        "chain_steps": ["Customer inflow", "Trust", "Sales", "Repeat purchase"],
        "chain_weak": 2,
        "chain_weak_label": "weak-link example",
        "chain_chips": ["Click-through", "Intro", "Body"],
        "chain_note": "Redrawn from the 7:55–9:32 diagram and the splitting explanation",
        "s7_title": "System automation — step five",
        "s7_p": [
            "Automation is last because “you can only build a system once <b>something sells</b>.” People try to automate everything with AI these days, but “automating trash just makes more trash.” His example: “Automatically stamping out 100 bad hamburgers won't sell any.” First make a tasty hamburger, codify the recipe, then stamp them out.",
            "The lesson Elon Musk “learned most painfully”: in 2018 Tesla tried to almost fully automate the Model 3 factory, failed, “tore out the whole car line and put people back.” He then posted that “<b>Tesla's excessive automation was a mistake. To be precise, it was my mistake</b>,” and made his <b>five-step algorithm</b> — ① question every requirement ② delete ③ simplify ④ go faster ⑤ <b>and only then automate</b>. Charlie Munger is quoted too: “the most common mistake smart engineers make is optimizing something that shouldn't exist” — buying a machine to make bad hamburgers faster.",
            "For a solopreneur: once content gets some views, list every step of how you make it, find which parts <b>AI can replace</b>, and hand them over. One video a week becomes two or three.",
        ],
        "s7_diag1_cap": "The bad-hamburger analogy redrawn — 100 auto-produced bad burgers sell nothing ✗; tasty burger → recipe → automation ○.",
        "s7_diag1_aria": "Hamburger analogy: 100 automated bad burgers do not sell; automate after the tasty burger and its recipe",
        "burger_sub": "Automating trash just makes more trash",
        "burger_bad": "Bad hamburger → 100 auto-produced",
        "burger_good": "Tasty hamburger → recipe → then automate",
        "s7_diag2_cap": "Musk's five-step algorithm redrawn — automation is the fifth (highlighted).",
        "s7_diag2_aria": "Five-step algorithm: question requirements, delete, simplify, faster, then automate",
        "algo_sub": "Five-step algorithm · Elon Musk",
        "algo_steps": ["Question", "Delete", "Simplify", "Faster", "Automate"],
        "algo_note": "On-screen card at 10:38–10:45 · “the most important thing is that automation is number 5”",
        "s8_title": "Summary",
        "s8_p": [
            "The closing slide is four lines: “① like × good at × demand — choose the problem ② gather people on YouTube ③ fix the weakest link ④ automate.” And “tens of thousands of problems and details hide here, but those details are things you <b>only learn by starting</b>.”",
        ],
        "s8_tbl": table(["Step", "The video's point"],
            [["Definition", "Business = choose a problem and gather the people who have it"],
             ["Problem solving", "Like · good at · demand — test ‘good at’ by your feeling at others' solutions"],
             ["Customers", "Gather them on YouTube. The only number that matters is people with the problem, not views"],
             ["Bottleneck", "In the chain customer inflow → trust → sales → repeat purchase, find, split and fix the weakest link"],
             ["Automation", "Only after something sells; automation is last in the five-step algorithm"],
             ["Summary", "Choose a problem → gather on YouTube → fix the weak link → automate"]]),
        "s9_title": "Production, sources, transcript",
        "s9_p": [
            "1920×1080 horizontal talking head. The speaker sits at a mic on the right against a grey wall; the left two-thirds is a <b>white paper-textured slide</b> with a torn right edge. Slides are hand-drawn diagrams (circles, arrows, chains), text cards, quotes and photos or inserted clips. Each section opens with a big chapter card such as “1. 정의”.",
            "The YouTube description carries only the chapter list (00:00 definition / 02:37 problem solving / 05:46 customers / 07:16 bottleneck / 09:32 automation / 11:40 summary); tags are empty.",
        ],
        "s9_metrics_title": "Automatic shot breakdown",
        "s9_metrics": table(["Item", "Value"],
            [["Runtime · size · fps", "724.7 s · 1920×1080 · 30 fps (16:9)"],
             ["Shots", "{SHOTS}"],
             ["Auto production guess", "{VERDICT} — confidence {CONF} (pixel statistics only, no VLM)"],
             ["Overlay detection", "Subtitles · title · text labels · static graphics"],
             ["Audio", "loudness {LOUD} dBFS · peak {PEAK} dBFS · voice {VOICE}% of duration{SFX}"]]),
        "s9_note": "<b>The automatic classification is only a hint.</b> The actual video is a live-action talking head plus paper slide graphics, yet the pixel-statistics classifier read the presenter as CG/3D. No video frames are shipped here — every drawing is an SVG redraw with no photo or person (portrait rights).",
        "s9_sources": [
            "Original video: <a href='https://youtu.be/65T_QcluHCs' target='_blank' rel='noopener'>https://youtu.be/65T_QcluHCs</a> — 애드(ED), “한번 알면 평생 써먹는 \"무자본\" 1인 사업 로드맵”, published 2026.08.18, 12:05.",
            "People and companies cited: Noah Kagan (early Facebook) · Patagonia and founder Yvon Chouinard · Alex Hormozi · Steve Jobs (Stanford speech) · Charlie Munger · Kevin Kelly (Wired, ‘1,000 true fans’) · Elon Musk and Tesla's 2018 Model 3.",
            "This page is an unofficial study teardown, unaffiliated with ED. Figures and quotes come from the video's speech and screen and were not independently verified.",
            "Every visual is an SVG redraw of the video's slides and graphics, with no photo or person. The original mp4 is not hosted here; the page will be taken down on a rights holder's request.",
        ],
        "transcript_title": "Original transcript (Korean)",
        "transcript_note": "The Korean auto-caption, split into paragraphs as the original text. Auto-captions can mishear; compare with the body.",
        "footer_left": "Source video: <a href='https://youtu.be/65T_QcluHCs' target='_blank' rel='noopener'>애드(ED)</a><br>Teardown · Notes: dogebi",
        "footer_right": "Figures are quoted from the video and not independently verified.<br>2026.12.18 · snapshot",
        "ch_title": "Public chapters (YouTube description)",
    },
    "zh": {
        "lang": "zh", "name": "中文", "home": "../", "prefix": "../",
        "title": "ED「一辈子受用的“零资本”一人事业路线图」——12 分 05 秒视频拆解",
        "desc": "拆解 ED 的 12 分 05 秒韩语口播视频：做生意就是选问题（Noah Kagan）、Patagonia、三大要素（喜欢·擅长·需求）、1000 个真粉丝、YouTube 与播放量、链条最薄弱的一环、自动化是第五步。",
        "topbar": "视频拆解笔记 / 2026.12.18",
        "kicker": "视频拆解 · 一人事业 · 零资本路线图",
        "h1": "没有资本，<br><em>一人事业</em>的<br>五个步骤",
        "lede": "这是 애드(ED) 于 2026 年 8 月 18 日发布的 12 分 05 秒视频。从生意的定义（选一个问题，并把拥有这个问题的人聚起来）开始，依次讲解 <b>问题解决 · 客户 · 瓶颈 · 系统自动化</b> 五个步骤。视频说明中的公开章节（00:00 定义 / 02:37 问题解决 / 05:46 客户 / 07:16 瓶颈 / 09:32 系统自动化 / 11:40 总结）与片中一致。",
        "meta": [
            ("原视频", "애드(ED)<br>「한번 알면 평생 써먹는 \"무자본\" 1인 사업 로드맵」（零资本一人事业路线图）"),
            ("发布", "2026.08.18 · 18,541 次观看（抓取时）"),
            ("视频", "12:05（724.7 秒）· 1920×1080 30fps · 16:9"),
            ("公开章节", "定义 0:00 · 问题解决 2:37 · 客户 5:46 · 瓶颈 7:16 · 系统自动化 9:32 · 总结 11:40"),
        ],
        "toc": ["速览", "定义——做生意就是选问题", "选问题的三要素：喜欢·擅长·需求", "需求：1000 人就够", "客户——不是播放量，而是拥有问题的人数", "瓶颈——链条最薄弱的一环", "系统自动化——第五步", "总结", "制作方式·来源·原文"],
        "kpis": [("12:05", "片长（724.7 秒）"), ("5 步", "定义·问题解决·客户·瓶颈·自动化"), ("1,000 人", "每年 10 万韩元 × 1,000 人 = 1 亿（真粉丝）"), ("第 5 步", "马斯克算法中的自动化位置")],
        "s1_title": "速览",
        "s1_p": [
            "视频是给“刚起步做一人事业、不知道从哪里开始”的人看的。目录分五步——<b>定义 → 问题解决 → 客户 → 瓶颈 → 系统自动化</b>——最后以总结收尾。",
            "两个核心主张。第一，做生意是“<b>选好要解决哪个问题，并把拥有这个问题的人聚起来</b>”，而不是先谈资本和员工。第二，<b>自动化放在最后</b>：“把垃圾自动化，只会产出更多垃圾。”",
        ],
        "s1_claims_title": "视频主张 · 本页处理方式",
        "s1_claims": table(
            ["主张", "片中依据", "本页处理"],
            [["做生意＝选问题并把有问题的人聚起来", "0:20–0:37 引用 Noah Kagan（Facebook 早期成员）", "引用旁白"],
             ["先要有资本和员工是想反了", "0:38–1:18 旁白（Elon Musk 例子）", "引用旁白"],
             ["Patagonia 也是没有资本、很小地起步", "1:18–2:34 Patagonia 标志卡 + 创始人故事 + 旁白", "引用画面与旁白（估值 4 万亿韩元出自旁白）"],
             ["选问题的三要素：喜欢·擅长·需求", "2:48–4:47 卡片 1·2·3 + 引用 Alex Hormozi", "引用旁白"],
             ["“擅长”用看别人解决问题时的感受来判断", "4:08–4:42 旁白", "引用旁白"],
             ["一人事业有 1,000 个真粉丝就够", "4:53–5:20 画面“1,000 fans” + 引用 Kevin Kelly", "引用画面。每年 10 万韩元是说话者的假设"],
             ["用电子书或教练服务起步最好", "5:33–5:46 旁白", "标注为个人意见"],
             ["播放量不重要，唯一重要的数字是拥有问题的人数", "6:10–6:22 旁白", "引用旁白"],
             ["Alex Hormozi：440 万订阅，最近视频 12 万·8 万·6 万 → 单看播放量就是亏损", "6:26–7:10 旁白 + 缩略图条", "引用旁白"],
             ["生意是一条链——找到并强化最弱的一环", "7:55–9:32 链条图 + 拆解 YouTube 视频", "引用画面"],
             ["自动化放在最后，自动化垃圾只会更多垃圾", "9:37–10:00 旁白 + 汉堡比喻", "引用旁白"],
             ["2018 年特斯拉 Model 3 的过度自动化是错误", "10:18–10:45 特斯拉引语卡 + 旁白", "引用画面与旁白"],
             ["马斯克五步算法中自动化是第 5 步", "10:38–10:45 画面卡片“5단계 알고리즘”", "引用画面"],
             ["拆解内容制作，把 AI 能替代的部分交给 AI", "11:11–11:33 旁白", "引用旁白"]]
        ),
        "s2_title": "定义——做生意就是选问题",
        "s2_p": [
            "以 Facebook 早期成员 <b>Noah Kagan</b> 的话开场：“做生意就是选好你要解决哪个问题，并把拥有这个问题的人聚起来。”人们通常以为要先有资本和员工，但“这是完全想反了”。先有问题，<b>当你一个人解决不了时</b>，资本和员工才会进来。",
            "举例：像 Elon Musk 那样把人类变成多行星物种，一个人做不到，所以需要投资和员工；但“如果我从小英语不好，有这个缺口又解决过它，想用它去解决其他不会英语的人的问题，那就不需要资本和员工”。",
            "接着讲 <b>Patagonia</b>（片中称估值 4 万亿韩元）创始人 Yvon Chouinard 的故事：他是攀岩爱好者，发现钉进岩壁的岩钉用一次就不能复用，于是想“要做出可复用的岩钉”。因为没钱，他<b>去废料堆收集材料、自学铁匠手艺</b>，在父母家后院做出来，卖给一起攀岩的朋友——这就是 Patagonia 的起点。“连这样的大公司也是先定下自己想解决的问题，再从这里开始。”",
        ],
        "s2_tbl": table(["步骤", "Patagonia 做了什么"],
            [["问题", "攀岩用岩钉只能用一次、无法复用"],
             ["尝试", "去废料堆收集材料，自学铁匠手艺"],
             ["销售", "在父母家后院做可复用岩钉，卖给攀岩朋友"]]),
        "s3_title": "选问题的三要素：喜欢·擅长·需求",
        "s3_p": [
            "借用 Alex Hormozi 的三要素。① <b>喜欢</b>——“做生意非常辛苦”，而且“结果什么时候出来不知道、收入不像工资那样稳定，要跨越这种不安，就必须喜欢解决这个问题本身”。片中也引用了 Steve Jobs 的斯坦福演讲。",
            "② <b>擅长</b>——引用 Charlie Munger：“要玩你聪明、他们愚蠢的游戏。相信吧，那样更顺。愿上帝保佑愚蠢的竞争者。”视频给出自己的<b>试纸</b>：看别人解决同一个问题，如果你觉得“哇，好厉害”，你很可能做不好；如果觉得“<b>为什么他会那样解？</b>”，你很可能做得好。",
            "③ <b>需求</b>——下一节单讲。画面卡片显示“喜欢 ✔ 擅长 ✘ 需求 ✔”：通常三个里只对上两个。",
        ],
        "s3_diag_cap": "按片中三要素（喜欢·擅长·需求）重绘——选三者重叠的问题，通常只对上两个。",
        "s3_diag_aria": "选问题的三要素：喜欢、擅长、需求——选三者重叠的问题",
        "three_sub": "选问题 · Alex Hormozi 的三要素",
        "three_cards": [["喜欢", ["在辛苦又不确定结果的生意里", "撑下去的力气", "Steve Jobs 斯坦福演讲"]],
                        ["擅长", ["Munger：玩你聪明、", "他们愚蠢的游戏", "试纸：“为什么那样解？”"]],
                        ["需求", ["需求大的市场要和大企业竞争", "一人事业需求低一些也行", "只确认是否存在"]]],
        "three_note": "选三者重叠的问题 · 画面演示“通常只对上两个”",
        "s4_title": "需求：1000 人就够",
        "s4_p": [
            "通常认为需求越多越好，但“对一人事业来说，需求适中或偏低反而更好。需求爆棚的市场要和巨型企业竞争”。",
            "引用 Wired 联合创始人 <b>Kevin Kelly</b> 的“1,000 个真粉丝”：“只要有 1,000 个真正的粉丝就够了。”1,000 人一年花 10 万韩元就是 1 亿韩元。放到韩国 5,500 万人里，1,000 人相当于<b>每 5 万人中 1 人</b>。",
            "所以“除非你要做数万亿韩元的企业，否则不必看需求有多大，只要确认它<b>存在</b>”。例如“和我类似品类的频道运营了 2~3 年，就说明有需求”。个人的看法是：用<b>电子书或教练服务</b>起步最好——可以自由测试，失败也几乎没有影响。",
        ],
        "s4_diag_cap": "按 Kevin Kelly“1,000 个真粉丝”重绘——1,000 人 × 每年 10 万韩元 = 1 亿韩元；按韩国人口相当于 5 万人中 1 人。",
        "s4_diag_aria": "1000 人乘每年 10 万韩元等于 1 亿韩元；在韩国相当于 5 万人中 1 人",
        "fans_sub": "1,000 true fans · Kevin Kelly",
        "fans_l1": "1,000 个真粉丝 × 一年 10 万韩元",
        "fans_v1": "= 1 亿韩元",
        "fans_l2": "按韩国人口 5,500 万人计算，1,000 人是",
        "fans_v2": "5 万人中 1 人",
        "fans_note": "4:53–5:20 旁白 · 计算假设是说话者本人举的例子",
        "s5_title": "客户——不是播放量，而是拥有问题的人数",
        "s5_p": [
            "选好问题后，聚拢拥有这个问题的客户。也可以请创作者做广告，但“我们没有钱，所以用<b>时间</b>代替，用 YouTube 做内容。”标准只有一个：“拥有我要解决的问题的人，会喜欢这个视频、会感兴趣吗？”",
            "“很多人认为播放量重要，其实播放量完全不重要。<b>拥有我要解决的问题的人数</b>才是唯一重要的数字。”例子是 Alex Hormozi（约 440 万订阅）。最近三个视频播放量约 12 万·8 万·6 万，单看播放量，有剪辑和音频团队必然是亏损——但他一位客户可以付出数千万甚至数亿韩元，因此<b>100 万播放里出现一位客户</b>，就等于 1,000 万播放的视频。",
        ],
        "s5_tbl": table(["", "播放量", "结果"],
            [["Alex Hormozi", "100", "3,000 万韩元"],
             ["普通", "100,000,000", "3,000 万韩元"]]),
        "s5_note": "6:42–6:48 画面里的比较示例。前一张幻灯片显示人形图标 → 300,000,000 韩元（一位客户的花费，“多的话可达数亿”）。",
        "s6_title": "瓶颈——链条最薄弱的一环",
        "s6_p": [
            "开始做生意会有大约 100 件事要做，但“这 100 件里能带来营收的很可能只有一件。因为生意像<b>链条</b>一样连接着。”链条大致分四段：<b>找客户 · 建立信任 · 促成销售 · 促成复购</b>。",
            "任何一处薄弱，链条就在那里断，其他环节再强化也没用。所以目标是“不是随便强化某处，而是抓住<b>最薄弱的部分</b>去强化”。",
            "诀窍是<b>拆分</b>：比如客户聚不起来，就是 YouTube 内容有问题；再拆成 <b>点击率 · 开头 · 正文</b>，在 YouTube Studio 数据里找最弱的一环。“把链条结构化、找出最弱部分并强化，不断重复。”",
        ],
        "s6_diag_cap": "按片中链条图重绘——客户流入 → 信任 → 销售 → 复购 中最弱的一环（红框）；客户流入可拆成点击率·开头·正文。",
        "s6_diag_aria": "链条图：客户流入、信任、销售、复购，销售为弱环；客户流入拆成点击率、开头、正文",
        "chain_sub": "生意是一条链——找到并强化最弱的一环",
        "chain_steps": ["客户流入", "信任", "销售", "复购"],
        "chain_weak": 2,
        "chain_weak_label": "弱环示例",
        "chain_chips": ["点击率", "开头", "正文"],
        "chain_note": "按 7:55–9:32 的图与拆分说明整理",
        "s7_title": "系统自动化——第五步",
        "s7_p": [
            "自动化放最后，是因为“<b>得先有东西卖出去</b>，才能建系统”。如今人们想用 AI 自动化一切，但“把垃圾自动化，只会产出更多垃圾”。例如“自动做出 100 个难吃汉堡，也没人买”：先把汉堡做好吃，再把食谱定下来，然后才批量做。",
            "Elon Musk“最痛地学到”的例子是 2018 年特斯拉 Model 3：想把工厂几乎完全自动化，结果失败，“把整条汽车线拆掉，又用回人”。之后他发文：“<b>特斯拉的过度自动化是错误。准确说，是我的错误</b>”，并总结出<b>五步算法</b>——① 怀疑需求 ② 删除 ③ 简化 ④ 加速 ⑤ <b>然后才自动化</b>。片中还引用 Charlie Munger：“聪明工程师最常犯的错误，是去优化本来就不该存在的东西”——买一台更快做难吃汉堡的机器。",
            "对一人事业者：内容有了一定播放量后，把制作方式全部拆开列出，找出<b>AI 能替代的部分</b>交出去，一周 1 条就能变成 2、3 条。",
        ],
        "s7_diag1_cap": "按难吃汉堡的比喻重绘——自动做出 100 个难吃汉堡也没人买 ✗；好吃汉堡 → 食谱 → 自动化 ○。",
        "s7_diag1_aria": "汉堡比喻：自动做 100 个难吃汉堡也卖不掉，先把好吃汉堡做成食谱再自动化",
        "burger_sub": "把垃圾自动化，只会产出更多垃圾",
        "burger_bad": "难吃汉堡 → 自动生产 100 个",
        "burger_good": "好吃汉堡 → 定下食谱 → 然后自动化",
        "s7_diag2_cap": "按马斯克五步算法画面重绘——自动化是第五步（高亮）。",
        "s7_diag2_aria": "五步算法：怀疑需求、删除、简化、加速、然后自动化",
        "algo_sub": "五步算法 · Elon Musk",
        "algo_steps": ["怀疑需求", "删除", "简化", "加速", "自动化"],
        "algo_note": "10:38–10:45 画面 ·“最重要的是自动化是第 5 步”",
        "s8_title": "总结",
        "s8_p": [
            "总结画面四行：“① 喜欢 × 擅长 × 需求——选问题 ② 用 YouTube 聚人 ③ 修最弱的一环 ④ 自动化”。并且“这里藏着成千上万个问题和细节，但那些细节是<b>开始做了才知道的</b>”。",
        ],
        "s8_tbl": table(["步骤", "片中要点"],
            [["定义", "做生意＝选问题并聚拢拥有它的人"],
             ["问题解决", "喜欢·擅长·需求——用看别人解决时的感受检验“擅长”"],
             ["客户", "用 YouTube 聚人。唯一重要的数字不是播放量，而是拥有问题的人数"],
             ["瓶颈", "客户流入 → 信任 → 销售 → 复购 的链条里，找最弱一环、拆分、强化"],
             ["系统自动化", "有东西卖出去之后，自动化放在五步算法的最后"],
             ["总结", "选问题 → 用 YouTube 聚人 → 修弱环 → 自动化"]]),
        "s9_title": "制作方式·来源·原文",
        "s9_p": [
            "1920×1080 横屏口播。讲述者坐在右侧灰墙前的麦克风前，左边三分之二是<b>白色纸张质感的幻灯片</b>（右边缘像手撕）。幻灯片由手绘示意图（圆、箭头、链条）、文字卡、引语卡和照片/插入片段（Patagonia 故事、人物卡、汉堡图像、特斯拉工厂）组成。每章开头有“1. 정의”这样的大章节卡。",
            "YouTube 说明里只有章节列表（00:00 定义 / 02:37 问题解决 / 05:46 客户 / 07:16 瓶颈 / 09:32 系统自动化 / 11:40 总结），标签为空。",
        ],
        "s9_metrics_title": "自动分解结果",
        "s9_metrics": table(["项目", "数值"],
            [["时长 · 分辨率 · 帧率", "724.7 秒 · 1920×1080 · 30fps（16:9）"],
             ["镜头数", "{SHOTS}"],
             ["自动推断制作方式", "{VERDICT}——置信度 {CONF}（仅像素统计，未用 VLM）"],
             ["检测到的叠加层", "字幕 · 标题 · 文字标签 · 静态图形"],
             ["音频", "响度 {LOUD} dBFS · 峰值 {PEAK} dBFS · 人声占 {VOICE}% 时长{SFX}"]]),
        "s9_note": "<b>自动分类仅供参考。</b>实际是实拍口播 + 纸张幻灯片图形，但像素统计分类器把讲述者判成了 CG/3D。本页不放任何视频帧，所有图都重绘为无照片、无人物的 SVG（肖像权）。",
        "s9_sources": [
            "原视频：<a href='https://youtu.be/65T_QcluHCs' target='_blank' rel='noopener'>https://youtu.be/65T_QcluHCs</a>——애드(ED)「한번 알면 평생 써먹는 \"무자본\" 1인 사업 로드맵」，2026.08.18 发布，12:05。",
            "片中引用的人物与公司：Noah Kagan（Facebook 早期成员）· Patagonia 与创始人 Yvon Chouinard · Alex Hormozi · Steve Jobs（斯坦福演讲）· Charlie Munger · Kevin Kelly（Wired，“1,000 true fans”）· Elon Musk 与特斯拉 2018 年 Model 3。",
            "本页为学习目的的非官方拆解，与 ED 无关。数值与引语转述自视频的发言与画面，未独立验证。",
            "所有画面都是将原视频的幻灯片与图形重绘的无照片、无人物 SVG。本网站不托管原 mp4；如权利方提出要求，将停止发布本页。",
        ],
        "transcript_title": "原文字幕（韩语）",
        "transcript_note": "视频的韩语自动字幕按段落整理的原文。自动字幕可能有误听，请与正文对照阅读。",
        "footer_left": "原视频：<a href='https://youtu.be/65T_QcluHCs' target='_blank' rel='noopener'>애드(ED)</a><br>拆解 · 整理：dogebi",
        "footer_right": "数值引用自视频画面，未经独立验证。<br>2026.12.18 · 快照",
        "ch_title": "公开章节（YouTube 说明）",
    },
    "ja": {
        "lang": "ja", "name": "日本語", "home": "../", "prefix": "../",
        "title": "ED「一度知れば一生使える“無資本”1 人ビジネスロードマップ」— 12 分 05 秒の動画解剖",
        "desc": "ED の 12 分 05 秒韓国語トーキングヘッド動画を解剖：ビジネスは問題を選ぶこと（Noah Kagan）、Patagonia、3 要素（好き・得意・需要）、1000 人の真のファン、YouTube と再生数、鎖の最も弱い環、自動化は 5 番目。",
        "topbar": "動画解剖ノート / 2026.12.18",
        "kicker": "動画解剖 · 1 人ビジネス · 無資本ロードマップ",
        "h1": "資本なしで始める<br><em>1 人ビジネス</em>の<br>5 ステップ",
        "lede": "애드(ED) が 2026 年 8 月 18 日に公開した 12 分 05 秒の動画です。ビジネスの定義（解く問題を選び、その問題を持つ人を集めること）から始め、<b>問題解決 · 顧客 · ボトルネック · システム自動化</b>の 5 ステップを順に説明します。YouTube 説明欄の公開チャプター（00:00 定義 / 02:37 問題解決 / 05:46 顧客 / 07:16 ボトルネック / 09:32 システム自動化 / 11:40 まとめ）と一致します。",
        "meta": [
            ("元動画", "애드(ED)<br>「한번 알면 평생 써먹는 \"무자본\" 1인 사업 로드맵」（無資本 1 人ビジネスロードマップ）"),
            ("公開", "2026.08.18 · 18,541 回視聴（取得時点）"),
            ("動画", "12:05（724.7 秒）· 1920×1080 30fps · 16:9"),
            ("公開チャプター", "定義 0:00 · 問題解決 2:37 · 顧客 5:46 · ボトルネック 7:16 · システム自動化 9:32 · まとめ 11:40"),
        ],
        "toc": ["ひと目で", "定義——ビジネスは問題を選ぶこと", "問題を選ぶ 3 要素：好き・得意・需要", "需要：1,000 人で足りる", "顧客——再生数ではなく“問題を持つ人の数”", "ボトルネック——鎖の最も弱い環", "システム自動化——5 番目のステップ", "まとめ", "制作方法・出典・原文"],
        "kpis": [("12:05", "尺（724.7 秒）"), ("5 ステップ", "定義・問題解決・顧客・ボトルネック・自動化"), ("1,000 人", "年 10 万ウォン × 1,000 人 = 1 億（真のファン）"), ("5 番目", "マスクのアルゴリズムでの自動化の順番")],
        "s1_title": "ひと目で",
        "s1_p": [
            "「1 人ビジネスを始めたばかりで、どこからどうすればいいか分からない」人のための動画です。目次は<b>定義 → 問題解決 → 顧客 → ボトルネック → システム自動化</b>の 5 ステップで、最後にまとめがあります。",
            "中心の主張は二つ。一つ、ビジネスは「<b>どの問題を解くかを選び、その問題を持つ人を集めること</b>」であり、資本と従業員が先ではありません。二つ、<b>自動化は最後</b>——「ゴミを自動化してもゴミが増えるだけ」といいます。",
        ],
        "s1_claims_title": "動画の主張 · 本ページでの扱い",
        "s1_claims": table(
            ["主張", "動画内の根拠", "本ページの扱い"],
            [["ビジネス＝問題を選び、それを持つ人を集めること", "0:20–0:37 Noah Kagan（Facebook 初期メンバー）の引用", "ナレーションを引用"],
             ["資本と従業員が先というのは逆", "0:38–1:18 ナレーション（Elon Musk の例）", "ナレーションを引用"],
             ["Patagonia も資本なしで小さく始めた", "1:18–2:34 Patagonia のロゴカード＋創業者ストーリー＋ナレーション", "画面とナレーションを引用（企業価値 4 兆ウォンはナレーション）"],
             ["問題を選ぶ 3 要素は好き・得意・需要", "2:48–4:47 カード 1・2・3 ＋ Alex Hormozi の引用", "ナレーションを引用"],
             ["「得意」は他人の解き方を見たときの感情で測る", "4:08–4:42 ナレーション", "ナレーションを引用"],
             ["1 人ビジネスは真のファン 1,000 人でよい", "4:53–5:20 画面“1,000 fans”＋ Kevin Kelly の引用", "画面を引用。年 10 万ウォンは話者の仮定"],
             ["電子書籍やコーチングで始めるのが最良", "5:33–5:46 ナレーション", "個人の見解として表示"],
             ["再生数は重要でなく、問題を持つ人の数が唯一重要な数字", "6:10–6:22 ナレーション", "ナレーションを引用"],
             ["Alex Hormozi：登録 440 万、最近の動画 12 万・8 万・6 万 → 再生数だけなら赤字", "6:26–7:10 ナレーション＋サムネイル列", "ナレーションを引用"],
             ["ビジネスは鎖——最も弱い環を見つけて強化する", "7:55–9:32 鎖の図＋YouTube 動画の分解", "画面を引用"],
             ["自動化は最後、ゴミを自動化してもゴミが増えるだけ", "9:37–10:00 ナレーション＋ハンバーガーの例", "ナレーションを引用"],
             ["2018 年テスラ Model 3 の過剰自動化は失敗", "10:18–10:45 テスラの引用カード＋ナレーション", "画面とナレーションを引用"],
             ["マスクの 5 段階アルゴリズムで自動化は 5 番目", "10:38–10:45 画面カード「5단계 알고리즘」", "画面を引用"],
             ["コンテンツ制作を分解し AI が代われる部分を任せる", "11:11–11:33 ナレーション", "ナレーションを引用"]]
        ),
        "s2_title": "定義——ビジネスは問題を選ぶこと",
        "s2_p": [
            "Facebook の初期メンバー <b>Noah Kagan</b> の言葉から始まります。「ビジネスとは、自分がどの問題を解くかを選び、その問題を持つ人を集めること」。普通は資本と従業員が先だと思うが、「それは完全に逆」だといいます。まず問題があり、<b>一人で解けないとき</b>に資本と従業員が入ります。",
            "例：Elon Musk のように人類を多惑星種にするには投資と従業員が必要だが、「子どもの頃から英語が苦手でその欠けがあり、それを解決した経験があるので、他の英語ができない人の問題を解こうとするなら、資本も従業員も要らない」といいます。",
            "続いて <b>Patagonia</b>（動画では企業価値 4 兆ウォン）創業者 Yvon Chouinard の話。クライミング狂で、岩に打つ鉄（ピトン）が使い捨てになると気づき、「再利用できる鉄を作ろう」と考えました。お金がなく<b>廃棄物置き場で材料を集め、鍛冶を独学</b>し、実家の裏庭で作り、クライミング仲間に売り始めたのが Patagonia の始まりです。「大きな会社もまず自分が解きたい問題を定め、そこから始めた」といいます。",
        ],
        "s2_tbl": table(["段階", "Patagonia がしたこと"],
            [["問題", "クライミング用の鉄（ピトン）が一度しか使えない"],
             ["試み", "廃棄物置き場で材料を集め、鍛冶を独学"],
             ["販売", "実家の裏庭で作った再利用可能な鉄を仲間に販売"]]),
        "s3_title": "問題を選ぶ 3 要素：好き・得意・需要",
        "s3_p": [
            "Alex Hormozi の言葉を借りた 3 要素です。① <b>好き</b>——「ビジネスはとてつもなく大変」で、「結果がいつ出るか分からず、給料のように毎月お金が入るわけではない不安定さを越えるには、その問題を解くこと自体が好きでなければならない」。Steve Jobs のスタンフォード演説も引かれます。",
            "② <b>得意</b>——Charlie Munger の「自分が賢く、彼らが愚かなゲームをやれ。信じろ、そのほうがうまくいく。愚かな競争者に神の祝福を」を引用します。動画は独自の<b>リトマス紙</b>を紹介します。他者が同じ問題を解くのを見て「わあ、すごい」と思うなら自分はできない可能性が高く、「<b>なぜあんな解き方をするのか？</b>」と思うならできる可能性が高い、というものです。",
            "③ <b>需要</b>——次の節で。画面のカードは「好き ✔ 得意 ✘ 需要 ✔」のように、通常は三つのうち二つしか合わないことを示します。",
        ],
        "s3_diag_cap": "動画の 3 要素（好き・得意・需要）を描き直した図——三つが重なる問題を選ぶ。通常は二つしか合いません。",
        "s3_diag_aria": "問題を選ぶ 3 要素：好き、得意、需要——三つが重なる問題を選ぶ",
        "three_sub": "問題を選ぶ · Alex Hormozi の 3 要素",
        "three_cards": [["好き", ["大変で結果が不確かなビジネスを", "支える力", "Steve Jobs スタンフォード演説"]],
                        ["得意", ["Munger：自分が賢く、", "彼らが愚かなゲームをやれ", "リトマス：「なぜそう解く？」"]],
                        ["需要", ["需要が大きい市場は巨大企業と競争", "1 人ビジネスは低くてもよい", "存在するかだけを確認"]]],
        "three_note": "三つが重なる問題を選ぶ · 画面は「通常は二つしか合わない」例を示します",
        "s4_title": "需要：1,000 人で足りる",
        "s4_p": [
            "需要は多いほど良いと思うでしょうが、「1 人ビジネスの人は適度か低いほうがむしろ良いこともある。需要が溢れる市場は巨大企業と競争しなければならないから」といいます。",
            "Wired 共同創業者 <b>Kevin Kelly</b> の「1,000 true fans」を引用します。「本当のファンが 1,000 人いれば十分」。1,000 人が年に 10 万ウォンを使えば 1 億ウォンになります。韓国の 5,500 万人に当てはめると、1,000 人は<b>5 万人に 1 人</b>の割合です。",
            "だから「数兆ウォンの会社を作るわけでなければ、需要が多いかを見るのではなく<b>存在するかだけ</b>確認すればよい」といいます。例として「似たカテゴリのチャンネルが 2〜3 年運営されているなら需要がある証拠」。個人的な考えとして<b>電子書籍やコーチング</b>から始めるのが最良だといいます——自由にテストでき、失敗してもほとんど影響がないからです。",
        ],
        "s4_diag_cap": "Kevin Kelly の「1,000 true fans」の計算を描き直した図——1,000 人 × 年 10 万ウォン = 1 億ウォン、韓国の人口では 5 万人に 1 人。",
        "s4_diag_aria": "1000 人 × 年 10 万ウォン = 1 億ウォン、韓国 5500 万人では 5 万人に 1 人",
        "fans_sub": "1,000 true fans · Kevin Kelly",
        "fans_l1": "真のファン 1,000 人 × 年 10 万ウォン",
        "fans_v1": "= 1 億ウォン",
        "fans_l2": "韓国の人口 5,500 万人で見ると 1,000 人は",
        "fans_v2": "5 万人に 1 人",
        "fans_note": "4:53–5:20 のナレーション · 計算の仮定は話者自身の例",
        "s5_title": "顧客——再生数ではなく“問題を持つ人の数”",
        "s5_p": [
            "問題を選んだら、それを持つ顧客を集めます。クリエイターに広告を頼むこともできますが、「お金がないので、お金の代わりに<b>時間</b>を使って YouTube でコンテンツを作る」。基準は一つ。「自分が解こうとする問題を持つ人が、この動画を好きになるか、興味を持つか」。",
            "「多くの人は再生数が大事だと思うが、実は再生数はまったく重要ではない。<b>自分が解こうとする問題を持つ人の数</b>が唯一重要な数字です」。例として Alex Hormozi（登録者約 440 万）を挙げます。最近の 3 本の再生数は 12 万・8 万・6 万程度で、再生数だけ見れば編集・音響チームがいるので必ず赤字ですが、顧客一人が数千万〜数億ウォンを使うので、<b>100 万再生で顧客 1 人</b>が出れば 1,000 万再生の動画と同じだといいます。",
        ],
        "s5_tbl": table(["", "再生数", "結果"],
            [["Alex Hormozi", "100", "3,000 万ウォン"],
             ["一般", "100,000,000", "3,000 万ウォン"]]),
        "s5_note": "6:42–6:48 の画面の比較例。その前のスライドには人物アイコン → 300,000,000 ウォン（顧客 1 人の使い方、「大きくは数億まで」）が表示されます。",
        "s6_title": "ボトルネック——鎖の最も弱い環",
        "s6_p": [
            "ビジネスを始めるとやることは約 100 個できますが、「その 100 個のうち売上を生むのは一つだけの可能性が高い。ビジネスは<b>鎖のように</b>つながっているから」。鎖は大きく<b>顧客を見つける · 信頼を積む · 販売を起こす · 再購入を起こす</b>の 4 段階です。",
            "どこかが弱ければそこで鎖が切れ、他のどこを強化しても鎖は切れます。だから目標は「どこでも強化するのではなく、<b>最も弱い部分を捉えて</b>強化すること」。",
            "コツは<b>細分化</b>です。たとえば顧客が集まらないなら YouTube コンテンツに問題があり、それを <b>クリック率 · イントロ · ボディ</b>の 3 つに分け、YouTube Studio のデータから最も弱い環を探します。「鎖を構造化し、最も弱い部分を見つけ強化することを絶えず繰り返す」といいます。",
        ],
        "s6_diag_cap": "動画の鎖の図を描き直した図——顧客流入 → 信頼 → 販売 → 再購入のうち最も弱い環（赤枠）を見つけ、「顧客流入」はクリック率・イントロ・ボディに分けます。",
        "s6_diag_aria": "鎖の図：顧客流入、信頼、販売、再購入で販売が弱い環、顧客流入はクリック率・イントロ・ボディに分解",
        "chain_sub": "ビジネスは鎖——最も弱い環を見つけて強化する",
        "chain_steps": ["顧客流入", "信頼", "販売", "再購入"],
        "chain_weak": 2,
        "chain_weak_label": "弱い環の例",
        "chain_chips": ["クリック率", "イントロ", "ボディ"],
        "chain_note": "7:55–9:32 の図と細分化の説明を図に整理",
        "s7_title": "システム自動化——5 番目のステップ",
        "s7_p": [
            "自動化が最後なのは「<b>何かが売れて初めてシステムを作れる</b>」からです。最近は AI で何でも自動化しようとしますが、「ゴミを自動化してもゴミが増えるだけ」。「まずいハンバーガーを 100 個自動で作っても誰も買わない」。まずおいしいハンバーガーを作り、レシピを定め、それから量産します。",
            "Elon Musk が「最も痛い思いで学んだ」例は 2018 年テスラ Model 3。工場をほぼ完全自動化しようとして失敗し、「車のラインを全部外して再び人を使った」といいます。その後「<b>テスラの過剰自動化は失敗だった。正確には自分の失敗だった</b>」と投稿し、<b>5 段階アルゴリズム</b>——① 要件を疑え ② 削れ ③ 単純にしろ ④ 速くしろ ⑤ <b>それから自動化しろ</b>——を作りました。Charlie Munger の「賢いエンジニアが最もよく犯す失敗は、もともと存在すべきでないものを最適化すること」も引かれます——まずいハンバーガーを速く作る機械を買うことです。",
            "1 人起業家に当てはめると、コンテンツに一定の再生数が出るなら制作方法をすべて細分化して列挙し、そのうち <b>AI が代われる要素</b>を把握して任せます。週 1 本が 2 本、3 本に増えます。",
        ],
        "s7_diag1_cap": "まずいハンバーガーのたとえを図に——まずいバーガーを 100 個自動生産しても ✗、おいしいバーガー → レシピ → 自動化が ○。",
        "s7_diag1_aria": "ハンバーガーのたとえ：まずいバーガーを 100 個自動生産しても売れず、おいしいバーガーをレシピ化してから自動化する",
        "burger_sub": "ゴミを自動化してもゴミが増えるだけ",
        "burger_bad": "まずいハンバーガー → 100 個自動生産",
        "burger_good": "おいしいハンバーガー → レシピ確立 → それから自動化",
        "s7_diag2_cap": "マスクの 5 段階アルゴリズム画面を描き直した図——自動化は 5 番目（強調）。",
        "s7_diag2_aria": "5 段階アルゴリズム：要件を疑う、削る、単純化、速く、それから自動化",
        "algo_sub": "5 段階アルゴリズム · Elon Musk",
        "algo_steps": ["要件を疑う", "削る", "単純化", "速く", "自動化"],
        "algo_note": "10:38–10:45 の画面 ·「最も重要なのは自動化が 5 番目だということ」",
        "s8_title": "まとめ",
        "s8_p": [
            "まとめ画面は 4 行です。「① 好き × 得意 × 需要——問題を選ぶ ② YouTube で人を集める ③ 弱い環を直す ④ 自動化」。そして「ここには数万の問題とディテールが隠れているが、そのディテールは<b>始めてみないと分からないもの</b>」と結びます。",
        ],
        "s8_tbl": table(["段階", "動画の要点"],
            [["定義", "ビジネス＝問題を選び、それを持つ人を集めること"],
             ["問題解決", "好き・得意・需要——得意は他人の解き方を見た感情で確認"],
             ["顧客", "YouTube で集める。唯一重要な数字は再生数でなく問題を持つ人の数"],
             ["ボトルネック", "顧客流入 → 信頼 → 販売 → 再購入の鎖で、最も弱い環を見つけ細分化して強化"],
             ["システム自動化", "何かが売れてから。5 段階アルゴリズムの最後に自動化"],
             ["まとめ", "問題を選ぶ → YouTube で集める → 弱い環を直す → 自動化"]]),
        "s9_title": "制作方法・出典・原文",
        "s9_p": [
            "1920×1080 の横長トーキングヘッドです。話者は右側、灰色の壁の前のマイクに向かって座り、左 2/3 が<b>白い紙の質感のスライド</b>（右端が手で破ったような境界）です。スライドは手描き図（円・矢印・鎖）、テキストカード、引用、写真や挿入クリップで構成されます。各章の冒頭に「1. 정의」のような大きなチャプターカードが出ます。",
            "YouTube の説明にはチャプター一覧のみ（00:00 定義 / 02:37 問題解決 / 05:46 顧客 / 07:16 ボトルネック / 09:32 システム自動化 / 11:40 まとめ）、タグは空です。",
        ],
        "s9_metrics_title": "自動分解結果",
        "s9_metrics": table(["項目", "値"],
            [["尺 · 解像度 · fps", "724.7 秒 · 1920×1080 · 30fps（16:9）"],
             ["ショット数", "{SHOTS}"],
             ["制作方法の自動推定", "{VERDICT} — 信頼度 {CONF}（画素統計のみ、VLM 未使用）"],
             ["検出したオーバーレイ", "字幕 · タイトル · テキストラベル · 静的グラフィック"],
             ["音声", "ラウドネス {LOUD} dBFS · ピーク {PEAK} dBFS · 音声 {VOICE}% の区間{SFX}"]]),
        "s9_note": "<b>自動分類は参考値です。</b>実際は実写トーキングヘッド + 紙のスライドグラフィックですが、画素統計の分類器は話者を CG/3D と判定しました。本ページは動画フレームを一切使わず、すべての図を写真・人物なしの SVG で描き直しています（肖像権）。",
        "s9_sources": [
            "元動画：<a href='https://youtu.be/65T_QcluHCs' target='_blank' rel='noopener'>https://youtu.be/65T_QcluHCs</a> — 애드(ED)「한번 알면 평생 써먹는 \"무자본\" 1인 사업 로드맵」、2026.08.18 公開、12:05。",
            "動画内の言及：Noah Kagan（Facebook 初期メンバー）· Patagonia と創業者 Yvon Chouinard · Alex Hormozi · Steve Jobs（スタンフォード演説）· Charlie Munger · Kevin Kelly（Wired、“1,000 true fans”）· Elon Musk とテスラ 2018 年 Model 3。",
            "本ページは学習目的の非公式な解剖で、ED とは関係ありません。数値・引用は動画の発話と画面からの転記で、独自検証はしていません。",
            "すべての図は動画のスライド・グラフィックを写真・人物なしで SVG に描き直したものです。元の mp4 は本サイトでホストしていません。権利者の要請があれば公開を停止します。",
        ],
        "transcript_title": "原文字幕（韓国語）",
        "transcript_note": "動画の韓国語自動字幕を段落に分けた原文です。自動字幕は誤認識があるため、本文と照らして読んでください。",
        "footer_left": "元動画：<a href='https://youtu.be/65T_QcluHCs' target='_blank' rel='noopener'>애드(ED)</a><br>解剖 · 整理：dogebi",
        "footer_right": "数値は動画の画面表示を引用したもので、独自検証はしていません。<br>2026.12.18 · スナップショット",
        "ch_title": "公開チャプター（YouTube 説明欄）",
    },
}

ORDER = ["ko", "en", "zh", "ja"]
DIRS = {"ko": "", "en": "en/", "zh": "zh/", "ja": "ja/"}

# Filled from the automatic shot breakdown (merged into the metrics table at build time)
METRICS = {
    "ko": {"SHOTS": "16개", "VERDICT": "CG/3D 94% · 코드/템플릿 4% · AI 영상 2% · 정지 이미지(팬/줌) 1%", "CONF": "0.528",
           "LOUD": "-17.8", "PEAK": "0.0", "VOICE": "48", "SFX": " · 피치 약 162.1Hz · SFX 후보 185개(모두 미확정 신호 후보)"},
    "en": {"SHOTS": "16", "VERDICT": "CG/3D 94% · code/template 4% · AI video 2% · still image (pan/zoom) 1%", "CONF": "0.528",
           "LOUD": "-17.8", "PEAK": "0.0", "VOICE": "48", "SFX": " · pitch ~162.1 Hz · 185 SFX candidates (all unconfirmed signal candidates)"},
    "zh": {"SHOTS": "16 个", "VERDICT": "CG/3D 94% · 代码/模板 4% · AI 视频 2% · 静态图像（平移/缩放）1%", "CONF": "0.528",
           "LOUD": "-17.8", "PEAK": "0.0", "VOICE": "48", "SFX": " · 音高约 162.1Hz · 音效候选 185 个（均未确定）"},
    "ja": {"SHOTS": "16", "VERDICT": "CG/3D 94% · コード/テンプレート 4% · AI 映像 2% · 静止画（パン/ズーム）1%", "CONF": "0.528",
           "LOUD": "-17.8", "PEAK": "0.0", "VOICE": "48", "SFX": " · ピッチ約 162.1Hz · SFX 候補 185 件（すべて未確定）"},
}


def transcript_paras():
    s = (BASE / "transcript.js").read_text(encoding="utf-8")
    paras = re.findall(r'"((?:[^"\\]|\\.)*)"', s)
    return [p.replace('\\"', '"') for p in paras]


def build_page(code):
    d = dict(CONFIG[code])
    for k, v in METRICS[code].items():
        d["s9_metrics"] = d["s9_metrics"].replace("{" + k + "}", v)
    prefix = "" if code == "ko" else "../"
    tparas = transcript_paras()
    tr_html = ''.join(f'<p>{esc(p)}</p>' for p in tparas)
    toc = ''.join(f'<a href="#s{i+1}">{esc(t)}</a>' for i, t in enumerate(d["toc"]))
    kpis = ''.join(f'<div class="kpi"><span class="v">{esc(v)}</span><span class="k">{esc(k)}</span></div>' for v, k in d["kpis"])
    meta = ''.join(f'<dt>{esc(dt)}</dt><dd>{dd}</dd>' for dt, dd in d["meta"])
    chapters = [("0:00", "정의"), ("2:37", "문제 해결"), ("5:46", "고객"), ("7:16", "병목"), ("9:32", "시스템 자동화"), ("11:40", "정리")]
    ch_html = ''.join(f'<div class="tl-row"><span class="tl-time">{t}</span><span class="tl-title">{esc(ti)}</span></div>' for t, ti in chapters)

    s1 = f'''<section id="s1">
<p class="kicker">01</p>
<h2>{esc(d["s1_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s1_p"])}
<h3>{esc(d["ch_title"])}</h3>
<div class="timeline">{ch_html}</div>
<div class="kpis">{kpis}</div>
<h3>{esc(d["s1_claims_title"])}</h3>
{d["s1_claims"]}
</section>'''

    s2 = f'''<section id="s2">
<p class="kicker">02</p>
<h2>{esc(d["s2_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s2_p"])}
{d["s2_tbl"]}
</section>'''

    s3 = f'''<section id="s3">
<p class="kicker">03</p>
<h2>{esc(d["s3_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s3_p"])}
<div class="chartwrap">{three_svg(d, d["s3_diag_aria"])}<p class="chartcap">{esc(d["s3_diag_cap"])}</p></div>
</section>'''

    s4 = f'''<section id="s4">
<p class="kicker">04</p>
<h2>{esc(d["s4_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s4_p"])}
<div class="chartwrap">{fans_svg(d, d["s4_diag_aria"])}<p class="chartcap">{esc(d["s4_diag_cap"])}</p></div>
</section>'''

    s5 = f'''<section id="s5">
<p class="kicker">05</p>
<h2>{esc(d["s5_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s5_p"])}
{d["s5_tbl"]}
<p class="note">{d["s5_note"]}</p>
</section>'''

    s6 = f'''<section id="s6">
<p class="kicker">06</p>
<h2>{esc(d["s6_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s6_p"])}
<div class="chartwrap">{chain_svg(d, d["s6_diag_aria"])}<p class="chartcap">{esc(d["s6_diag_cap"])}</p></div>
</section>'''

    s7 = f'''<section id="s7">
<p class="kicker">07</p>
<h2>{esc(d["s7_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s7_p"])}
<div class="chartwrap">{burger_svg(d, d["s7_diag1_aria"])}<p class="chartcap">{esc(d["s7_diag1_cap"])}</p></div>
<div class="chartwrap">{algo_svg(d, d["s7_diag2_aria"])}<p class="chartcap">{esc(d["s7_diag2_cap"])}</p></div>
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
