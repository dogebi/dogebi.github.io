#!/usr/bin/env python3
"""Build the 4-language teardown site for https://youtu.be/nDz-gbIchSA.
Paper editorial sheet (yt-video-teardown-site v1.5 default)."""
import html
import pathlib
import re

BASE = pathlib.Path(__file__).resolve().parent.parent
DATE = "2026.12.18"
SLUG = "expand-limits-1217"
VIDEO_ID = "nDz-gbIchSA"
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


def area_svg(d, aria):
    """Level x jobs 'area' graph: level 1 -> 100 jobs of 1, level 10 -> 100 jobs of 10, <=5 ~ 0."""
    W, H = 920, 392
    x0, x1 = 196, 848
    ybase, ytop = 318, 74
    sy = (ybase - ytop) / 10.0
    parts = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}" xmlns="http://www.w3.org/2000/svg">']
    parts.append(f'<text x="10" y="26" font-family="ui-monospace,Consolas,monospace" font-size="12.5" fill="var(--ink-3)">{esc(d["area_sub"])}</text>')
    # big rectangle: level 10
    y10 = round(ybase - 10 * sy, 1)
    parts.append(f'<rect x="{x0}" y="{y10}" width="{x1-x0}" height="{ybase-y10}" fill="var(--accent)" opacity="0.32"/>')
    y1 = round(ybase - 1 * sy, 1)
    parts.append(f'<rect x="{x0}" y="{y1}" width="{x1-x0}" height="{ybase-y1}" fill="var(--accent-2)" opacity="0.75"/>')
    # axes
    parts.append(f'<line x1="{x0}" y1="{ybase}" x2="{x0}" y2="{ytop-16}" stroke="var(--ink-3)" stroke-width="1.5"/>')
    parts.append(f'<line x1="{x0}" y1="{ybase}" x2="{x1+8}" y2="{ybase}" stroke="var(--ink-3)" stroke-width="1.5"/>')
    for lv in (1, 5, 10):
        y = round(ybase - lv * sy, 1)
        parts.append(f'<text x="{x0-10}" y="{y+4}" text-anchor="end" font-family="ui-monospace,Consolas,monospace" font-size="12.5" fill="var(--ink-3)">{lv}</text>')
    parts.append(f'<text x="{x0-10}" y="{ytop-24}" text-anchor="end" font-family="system-ui,Malgun Gothic,sans-serif" font-size="13" font-weight="600" fill="var(--ink-2)">{esc(d["area_y"])}</text>')
    parts.append(f'<text x="{x1}" y="{ybase+22}" text-anchor="end" font-family="system-ui,Malgun Gothic,sans-serif" font-size="13" font-weight="600" fill="var(--ink-2)">{esc(d["area_x"])}</text>')
    # dashed level-5 line
    y5 = round(ybase - 5 * sy, 1)
    parts.append(f'<line x1="{x0-6}" y1="{y5}" x2="{x1+6}" y2="{y5}" stroke="var(--accent-2)" stroke-width="1.4" stroke-dasharray="5 4"/>')
    parts.append(f'<text x="{x1-8}" y="{y5-8}" text-anchor="end" font-family="system-ui,Malgun Gothic,sans-serif" font-size="12.5" font-weight="600" fill="var(--accent-2)">{esc(d["area_zero"])}</text>')
    # annotations inside/right of rectangles
    parts.append(f'<text x="{x0+16}" y="{y10+34}" font-family="ui-monospace,Consolas,monospace" font-size="13" font-weight="700" fill="var(--ink)">{esc(d["area_big"])}</text>')
    parts.append(f'<text x="{x0+16}" y="{ybase+40}" font-family="ui-monospace,Consolas,monospace" font-size="12.5" fill="var(--accent-2)">{esc(d["area_small"])}</text>')
    parts.append(f'<text x="10" y="{H-14}" font-family="ui-monospace,Consolas,monospace" font-size="11" fill="var(--ink-3)">{esc(d["area_note"])}</text>')
    parts.append('</svg>')
    return ''.join(parts)


def but_svg(d, aria):
    """Timeline of the eight 'But' cue positions in the Dr. Plants video (2:51 long)."""
    W, H = 920, 300
    x0, x1 = 54, 876
    total = 171.0
    ticks = [(5, "0:05"), (34, "0:34"), (73, "1:13"), (84, "1:24"), (108, "1:48"), (124, "2:04"), (150, "2:30"), (171, "2:51")]
    parts = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}" xmlns="http://www.w3.org/2000/svg">']
    parts.append(f'<text x="10" y="26" font-family="ui-monospace,Consolas,monospace" font-size="12.5" fill="var(--ink-3)">{esc(d["but_sub"])}</text>')
    ay = 176
    parts.append(f'<line x1="{x0}" y1="{ay}" x2="{x1}" y2="{ay}" stroke="var(--rule)" stroke-width="2"/>')
    for sec in range(0, 181, 30):
        x = x0 + (x1 - x0) * sec / 180.0
        parts.append(f'<line x1="{x:.1f}" y1="{ay-4}" x2="{x:.1f}" y2="{ay+4}" stroke="var(--rule)" stroke-width="1"/>')
        parts.append(f'<text x="{x:.1f}" y="{ay+22}" text-anchor="middle" font-family="ui-monospace,Consolas,monospace" font-size="11" fill="var(--ink-3)">{sec//60}:{sec%60:02d}</text>')
    for i, (sec, lab) in enumerate(ticks):
        x = x0 + (x1 - x0) * sec / total
        parts.append(f'<line x1="{x:.1f}" y1="{ay}" x2="{x:.1f}" y2="{ay-52}" stroke="var(--accent)" stroke-width="1.4"/>')
        parts.append(f'<circle cx="{x:.1f}" cy="{ay}" r="5" fill="var(--accent)"/>')
        parts.append(f'<rect x="{x-22:.1f}" y="{ay-80}" width="44" height="22" rx="4" fill="var(--paper-2)" stroke="var(--accent)" stroke-width="1.2"/>')
        parts.append(f'<text x="{x:.1f}" y="{ay-65}" text-anchor="middle" font-family="ui-monospace,Consolas,monospace" font-size="11" font-weight="700" fill="var(--accent)">BUT</text>')
        parts.append(f'<text x="{x:.1f}" y="{ay-88}" text-anchor="middle" font-family="ui-monospace,Consolas,monospace" font-size="11" fill="var(--ink-3)">{lab}</text>')
    for (a, _), (b, _) in zip(ticks, ticks[1:]):
        xa = x0 + (x1 - x0) * a / total
        xb = x0 + (x1 - x0) * b / total
        parts.append(f'<text x="{(xa+xb)/2:.1f}" y="{ay+42}" text-anchor="middle" font-family="ui-monospace,Consolas,monospace" font-size="10.5" fill="var(--ink-3)">{b-a}s</text>')
    parts.append(f'<text x="{x1}" y="{H-20}" text-anchor="end" font-family="system-ui,Malgun Gothic,sans-serif" font-size="12.5" fill="var(--ink-2)">{esc(d["but_note"])}</text>')
    parts.append('</svg>')
    return ''.join(parts)


def path_svg(d, aria):
    """Level-up path: axis from 'me' to 'someone ahead' + four steps."""
    W, H = 920, 330
    parts = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}" xmlns="http://www.w3.org/2000/svg">']
    parts.append(f'<text x="10" y="26" font-family="ui-monospace,Consolas,monospace" font-size="12.5" fill="var(--ink-3)">{esc(d["path_sub"])}</text>')
    ax0, ax1, ay = 70, 860, 92
    parts.append(f'<line x1="{ax0}" y1="{ay}" x2="{ax1}" y2="{ay}" stroke="var(--ink-3)" stroke-width="1.6"/>')
    parts.append(f'<path d="M{ax1+8} {ay} l-10 -5 v10 z" fill="var(--ink-3)"/>')
    parts.append(f'<circle cx="190" cy="{ay}" r="8" fill="var(--paper)" stroke="var(--ink)" stroke-width="2.4"/>')
    parts.append(f'<text x="190" y="{ay-18}" text-anchor="middle" font-family="system-ui,Malgun Gothic,sans-serif" font-size="14" font-weight="700" fill="var(--ink)">{esc(d["path_me"])}</text>')
    parts.append(f'<circle cx="690" cy="{ay}" r="8" fill="var(--accent)"/>')
    parts.append(f'<text x="690" y="{ay-18}" text-anchor="middle" font-family="system-ui,Malgun Gothic,sans-serif" font-size="14" font-weight="700" fill="var(--accent)">{esc(d["path_ahead"])}</text>')
    parts.append(f'<text x="{ax1-6}" y="{ay+24}" text-anchor="end" font-family="ui-monospace,Consolas,monospace" font-size="11.5" fill="var(--ink-3)">{esc(d["path_axis"])}</text>')
    steps = d["path_steps"]
    n = len(steps)
    bw, gap = 196, 18
    sx = (W - (bw * n + gap * (n - 1))) / 2
    for i, (t1, t2) in enumerate(steps):
        x = sx + i * (bw + gap)
        parts.append(f'<rect x="{x:.1f}" y="150" width="{bw}" height="108" rx="6" fill="var(--card)" stroke="var(--rule)" stroke-width="1.5"/>')
        parts.append(f'<circle cx="{x+22:.1f}" cy="172" r="11" fill="var(--accent)"/>')
        parts.append(f'<text x="{x+22:.1f}" y="176.5" text-anchor="middle" font-family="ui-monospace,Consolas,monospace" font-size="11.5" font-weight="700" fill="var(--paper)">{i+1}</text>')
        parts.append(f'<text x="{x+bw/2:.1f}" y="206" text-anchor="middle" font-family="system-ui,Malgun Gothic,sans-serif" font-size="13.5" font-weight="700" fill="var(--ink)">{esc(t1)}</text>')
        parts.append(f'<text x="{x+bw/2:.1f}" y="228" text-anchor="middle" font-family="system-ui,Malgun Gothic,sans-serif" font-size="12" fill="var(--ink-2)">{esc(t2)}</text>')
        if i < n - 1:
            ax = x + bw + 2
            parts.append(f'<path d="M{ax:.1f} 204 h{8}" stroke="var(--accent)" stroke-width="1.6"/>')
            parts.append(f'<path d="M{ax+13:.1f} 204 l-6 -4 v8 z" fill="var(--accent)"/>')
    parts.append(f'<text x="{W/2}" y="{H-16}" text-anchor="middle" font-family="system-ui,Malgun Gothic,sans-serif" font-size="12.5" fill="var(--ink-2)">{esc(d["path_note"])}</text>')
    parts.append('</svg>')
    return ''.join(parts)


def table(headers, rows):
    h = ''.join(f'<th scope="col">{x}</th>' for x in headers)
    body = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div class="tablewrap"><table><thead><tr>{h}</tr></thead><tbody>{body}</tbody></table></div>'


def figure(prefix, name, w, h, alt, cap):
    return (f'<figure><img src="{prefix}assets/frames/{name}" alt="{esc(alt)}" '
            f'width="{w}" height="{h}" loading="eager"><figcaption>{cap}</figcaption></figure>')


# =============================== CONTENT ====================================
CONFIG = {
    "ko": {
        "lang": "ko", "name": "한국어", "home": "../", "prefix": "../",
        "title": "애드(ED) 「내 한계를 끝없이 확장함」 — 4분 22초 해부",
        "desc": "애드(ED)의 4분 22초 토킹헤드 영상을 장면별로 해부: 99%의 AI 자동화 vs 1%의 한계 확장, AI는 증폭기, 면적 그래프, Dr. Plants의 '하지만' 30초 법칙, 자이언트 효과.",
        "topbar": "영상 해부 노트 / 2026.12.18",
        "kicker": "영상 해부 · AI 활용법 · 토킹헤드",
        "h1": "자동화 말고,<br>내 한계를<br><em>확장하는</em> AI 사용법",
        "lede": "애드(ED)가 2026년 12월 17일 올린 4분 22초 영상입니다. “AI 시대에는 내 한계를 확장해야 한다”는 주장으로 시작해, 99%의 AI 사용(자동화·비서)과 1%의 사용(지식의 한계 확장)을 가르고, <b>수준 × 일자리 수</b>의 ‘면적’ 그래프, 앞선 사람을 따라 만들며 AI와 함께 분석하는 법, Dr. Plants 사례의 ‘하지만’ 리듬과 ‘자이언트 효과’를 차례로 보여 줍니다.",
        "meta": [
            ("원본", "애드(ED)<br>「내 한계를 끝없이 확장함」"),
            ("공개", "2026.12.17 · 조회 55,548 (캡처 시점)"),
            ("영상", "4:22 (261.5초) · 1920×1080 30fps · 가로 16:9"),
            ("화면 목차", "CHAPTER 1 「1%」 (0:31) · CHAPTER 2 「수준을 올리는 방법」 (1:40)"),
        ],
        "toc": ["한눈에", "99%의 방식: 자동화와 비서", "AI는 증폭기다", "면적 그래프: 수준 × 일자리", "수준을 올리는 방법", "사례: Dr. Plants의 ‘하지만’", "자이언트 효과", "정리", "제작 방식·출처·원문 자막"],
        "kpis": [("4:22", "영상 길이 (261.5초)"), ("99% vs 1%", "자동화 vs 한계 확장"), ("1 → 100개 · 10 → 1,000", "면적 그래프(수준 × 일자리 100개)"), ("23.7초", "‘하지만’ 평균 간격 (영상 주장은 30초)")],
        "s1_title": "한눈에",
        "s1_p": [
            "영상의 주장은 이렇습니다. 시대를 불문하고 성공한 사람들에게는 공통점이 하나가 있어요. 99%의 사람들이 가는 방향과 반대로 갔다는 거죠. 워런 버핏이 한 말처럼 말이죠. 남들이 탐욕스러울 때 두려워하고 남들이 두려워할 때 탐욕스러워져라. 근데 저는 이게 AI 시대에도 그대로 적용이 된다고 생각을 해요. 그러니까 내가 큰 성과를 이루려면 99%가 AI를 쓰는 방법이랑 다른 식으로 AI를 써야 되는 거죠. 그래서 오늘은 1%가 AI를 쓰는 방법은 뭔지 그리고 내가 그 1%를 어떻게 더 잘할 수 있는지 이 두 가지에 대해서 말을 해 보려고 합니다.",
            "구조는 두 챕터입니다. <b>CHAPTER 1 「1%」</b>는 99%의 사용법(자동화·비서)이 왜 한계인지, AI가 ‘증폭기’라는 설명과 ‘면적’ 그래프를 보여 줍니다. <b>CHAPTER 2 「수준을 올리는 방법」</b>은 앞선 사람의 결과물을 따라 만들고 <b>AI와 함께 분석</b>해 본질을 뽑아내는 절차, 그리고 Dr. Plants 사례의 ‘하지만’ 리듬과 ‘자이언트 효과’를 설명합니다.",
        ],
        "s1_claims_title": "영상이 주장하는 것 · 확인 방법",
        "s1_claims": table(
            ["주장", "영상에서 확인되는 근거", "이 페이지의 태도"],
            [["99%와 반대로 가야 한다", "0:00–0:14 오프닝 (워런 버핏 인용)", "나레이션 인용"],
             ["99%는 AI로 자동화·비서", "0:36–0:43 n8n/Gmail 워크플로 카드 · 받은편지함 128 목업", "화면 인용"],
             ["AI는 증폭기 — 지식 수준만큼 결과", "0:43–0:52 나레이션", "나레이션 인용"],
             ["수준 1 → 100개, 수준 10 → 10짜리 100개", "1:12–1:28 면적 그래프(축: 내 수준, 가로 100개)", "화면 인용 · SVG로 재작성"],
             ["5 이하는 0이나 다름없다", "1:23–1:26 “누구나 일자리를 뽑아낼 수 있어요”", "나레이션 인용"],
             ["앞선 사람을 고르고 따라 만들고 AI와 분석", "1:42–2:21 수평선 ‘나 → 앞서 있는 사람’ 카드", "나레이션·화면 인용"],
             ["Dr. Plants: ‘하지만’ 30초에 한 번", "2:21–2:45 채널 카드(12개 영상·6.04M) + 자막 목록 카드", "카드에 적힌 8개 간격은 평균 23.7초 (11–39초)"],
             ["자이언트 효과 = 첫 30초에 하이라이트 직전", "2:48–3:19 게임 스크린샷 3패널 · 첫 30초/하이라이트 막대", "나레이션·화면 인용"],
             ["본인 영상에도 적용해 칩 2개 모자이크", "0:36–1:40 2번 칩이 뭉개져 있고 1:40 이후 공개", "화면 관찰"]]
        ),
        "s2_title": "99%의 방식: 자동화와 비서",
        "s2_p": [
            "CHAPTER 1은 99%의 사용법에서 시작합니다. “99%의 사람들은 AI로 자동화를 하고 비서를 써서 뭐 이메일을 체크를 해요. 물론 이게 나쁘다는 건 아니에요. 단지 대부분의 사람들이 AI를 이렇게 쓴다는 거죠.”",
            "화면에는 n8n 풍의 <b>Gmail Trigger → Filter Service → Extract/Xml/Email → Draft Reply</b> 워크플로 카드와, <b>받은편지함 128</b> 목업(회의 일정 변경·답장·주간 보고 등 가짜 메일 목록)이 나옵니다. 강조점은 “사람들이 이걸 딱 듣고 처음 볼 때는 ‘그렇지, 맞아’ 하면서 정작 이제 AI를 쓸 때는 그냥 자동화하고 비서 시켜서 이메일 체크하고 이런 것들밖에 안 한다는 거죠”입니다.",
        ],
        "s2_fig1_cap": "<b>0:37</b> 자동화 워크플로 카드 — Gmail Trigger · Filter Service · Extract/Xml/Email · Draft Reply. 좌상단 두 번째 칩이 뭉개져(모자이크) 있습니다.",
        "s2_fig2_cap": "<b>0:42</b> 받은편지함 128 목업과 워크플로 카드 — 목록의 메일 제목은 예시입니다.",
        "s3_title": "AI는 증폭기다: 도메인 지식이 천장",
        "s3_p": [
            "핵심 문장은 “근데 <b>AI는 증폭기에 더 가깝거든요</b>”입니다. 내 도메인 지식 수준이 낮으면 AI도 그런 낮은 퀄리티의 자동화밖에 못 합니다. 증폭기는 입력을 키울 뿐 입력에 없는 것을 만들지 않는다는 비유입니다.",
            "그래서 할 일은 단순 자동화가 아니라 <b>내 지식을 확장하는 것</b>입니다. 이어지는 ‘면적’ 그래프가 그 이유를 숫자로 보여 줍니다.",
        ],
        "s4_title": "면적 그래프: 수준 × 일자리 100개",
        "s4_p": [
            "영상은 “제가 분석자님한테 영감을 받은 그래프가 있는데”라고 말하며 검은 화면에 가로축 <b>일자리 100개</b>, 세로축 <b>내 수준</b>(1–10)인 그래프를 그립니다. “내 수준이 1이면 일자리가 100개가 나와요. 근데 내 수준이 10이면 이제 <b>10짜리가 100개</b>가 나오는 거예요.”",
            "문제는 여기서 더 나아갑니다. “누구나 일자리를 슝슝 뽑아낼 수 있어요. 그래서 <b>5 이하는 그냥 0이나 다름이 없어요</b>, 제가 볼 때.” 그래프에는 수준 5에 점선이 그어지고 아래쪽 1–5가 ‘누구나’ 영역임을 표시합니다. 결론은 “자동화에 목을 매는 게 아니라 내 취향과 미감 그리고 내 수준에 목을 매야 됩니다. 그러니까 어차피 자동화는 나중에 언제든 할 수 있거든요.”",
        ],
        "s4_diag_cap": "영상의 면적 그래프를 다시 그린 것 — 가로 100개, 세로 내 수준. 수준 10의 면적(10×100)은 수준 1(1×100)의 10배이고, 수준 5 이하는 ‘누구나’ 영역으로 점선 표시됩니다.",
        "s4_diag_aria": "면적 그래프: 가로 100개 일자리, 세로 내 수준 1·5·10. 수준 10 사각형 면적이 수준 1의 10배, 수준 5에 점선으로 5 이하가 거의 0이라는 표시",
        "area_sub": "면적 = 내 수준 × 일자리 수",
        "area_y": "내 수준", "area_x": "일자리 100개",
        "area_big": "수준 10 → 10짜리 100개", "area_small": "수준 1 → 1짜리 100개",
        "area_zero": "5 이하 ≈ 0 (누구나 뽑아낼 수 있음)",
        "area_note": "영상 1:12–1:28 그래프를 다시 그린 도식 · 수치는 나레이션 인용",
        "s4_fig1_cap": "<b>1:16</b> 수준 10 그래프 — 노란 면적(10×100개)과 아래 밝은 띠(수준 1).",
        "s4_fig2_cap": "<b>1:24</b> 수준 5에 점선 — “누구나 일자리를 슝슝 뽑아낼 수 있어요.”",
        "s5_title": "CHAPTER 2: 수준을 올리는 방법",
        "s5_p": [
            "“그럼 이 수준이라는 건 어떻게 올릴까요?” 방법은 네 단계입니다. ① 나보다 앞서 있는 사람의 영상이나 프로덕트를 하나 콕 집어요. ② 그걸 최대한 비슷한 퀄리티로 <b>따라 해 보는 거예요</b>. ③ 여기서 중요한 건 AI한테 그냥 해 줘라고 하는 게 아니라 <b>AI랑 같이 분석</b>하는 것입니다 — “저 사람의 그림은 왜 내 것보다 훨씬 더 미감이 좋을까? 서비스는 왜 더 매끄러울까? 영상은 왜 더 몰입도가 있을까?” ④ 겉껍데기가 아니라 차이를 만들어내는 <b>본질적인 요소(엑기스)</b>를 다 끄집어내 흡수합니다.",
            "“이렇게 AI를 이용하면 나보다 훨씬 앞에 있는 사람들의 노하우를 싹 끄집어낼 수 있어요. 그리고 그걸 흡수한 다음에 자동화를 해도 늦지 않다는 거죠.” 스스로는 “알파고처럼 리만 가설을 풀 순 없겠지만 적어도 내 필드에서 가장 잘하는 사람을 모방하는 레벨까지 갈 수 있다”고 말합니다.",
        ],
        "s5_diag_cap": "수준 올리기 경로를 다시 그린 도식 — 수준 축 위 ‘나’와 ‘앞서 있는 사람’, 그 아래 네 단계(고르기 → 따라 만들기 → AI와 분석 → 엑기스 흡수).",
        "s5_diag_aria": "수준 올리기 4단계 도식: 수준 축의 나에서 앞서 있는 사람까지, 고르기·따라 만들기·AI와 분석·엑기스 흡수",
        "path_sub": "수준 축 · 나 → 앞서 있는 사람",
        "path_me": "나", "path_ahead": "앞서 있는 사람", "path_axis": "수준",
        "path_steps": [["고르기", "앞선 사람의 영상·프로덕트 하나"], ["따라 만들기", "비슷한 퀄리티로 직접"], ["AI와 분석", "왜 미감·매끄러움·몰입도가 다를까"], ["엑기스 흡수", "겉껍데기가 아닌 본질"]],
        "path_note": "영상 1:44–2:21 나레이션과 ‘나 → 앞서 있는 사람’ 카드를 도식으로 정리한 것",
        "s5_fig1_cap": "<b>1:46</b> ‘나’에서 ‘앞서 있는 사람’까지 그은 수준 축 카드.",
        "s5_fig2_cap": "<b>1:52</b> 앞선 사람이 노란 점으로 표시되고 “그다음에 그걸 따라 해보는 거예요.”",
        "s6_title": "사례: Dr. Plants — ‘하지만’ 30초마다",
        "s6_p": [
            "예시로 든 채널은 <b>Dr. Plants</b>(@DrPlants · 구독자 6.04M · 영상 12개). “영상 12개로 구독자 600만을 만든” 채널입니다. 이 채널의 스토리텔링을 AI로 분석해 보면 재밌는 점이 많이 나오는데, 영상은 그중 두 개를 꼽습니다.",
            "첫째, <b>‘하지만(But)’이 30초에 한 번 꼴로 나온다</b>는 것. 화면의 자막 목록 카드(Dr. Plants · Raising 10,000 Bees (in my home))에는 0:05 · 0:34 · 1:13 · 1:24 · 1:48 · 2:04 · 2:30 · 2:51에 “But”이 찍혀 있습니다. A가 일어났습니다. 하지만 B가 일어났죠. B가 일어났습니다. 하지만 C가 일어나면 어떨까요? 이런 식으로 계속 반전을 준다는 설명입니다.",
        ],
        "s6_diag_cap": "영상 속 ‘But’ 목록을 시간축으로 다시 그린 것 — 8개 지점의 간격은 29·39·11·24·16·26·21초, 평균 약 23.7초. 영상은 ‘30초에 한 번’이라고 말하지만 카드의 실제 간격은 11–39초입니다.",
        "s6_diag_aria": "하지만 타임라인: 0:05, 0:34, 1:13, 1:24, 1:48, 2:04, 2:30, 2:51에 BUT 표시, 간격 평균 23.7초",
        "but_sub": "Dr. Plants · Raising 10,000 Bees — 8 'But' cues over 2:51",
        "but_note": "영상 주장: 30초에 한 번 · 표시된 8개 간격: 평균 23.7초 (11–39초)",
        "s6_tbl": table(["타임코드", "화면에 적힌 자막 (But 굵게)"],
            [["0:05", "in my home. <b>But</b> becoming a hive means fighting fear,"],
             ["0:34", "<b>But</b> there's a catch. They all look the same."],
             ["1:13", "<b>But</b> my journey as a beekeeper has only just begun."],
             ["1:24", "<b>But</b> when I brought them home, I knew they would not be safe for long."],
             ["1:48", "<b>But</b> to move the bees in, I have to wait for nightfall."],
             ["2:04", "<b>But</b> they were extremely defensive."],
             ["2:30", "<b>But</b> this caused them to panic."],
             ["2:51", "Oh, hello. <b>But</b> a few began fanning their wings."]]),
        "s6_fig1_cap": "<b>2:25</b> Dr. Plants 채널 카드 — @DrPlants · 구독자 6.04M · 영상 12개.",
        "s6_fig2_cap": "<b>2:32</b> 자막 목록 카드 — “Dr. Plants · Raising 10,000 Bees (in my home) — 자막”, 8개 타임코드의 But.",
        "s7_title": "자이언트 효과: 첫 30초에 결말 직전을 보여 준다",
        "s7_p": [
            "둘째는 <b>첫 30초에 결말을 예측하는 장면</b>이 나온다는 점. “이걸 있어 보이는 말로 <b>자이언트 효과</b>라고 하거든요.” 첫 장면에서 <b>하이라이트 직전 부분까지</b>를 보여 주는 기법입니다. 게임 영상이라면 보스룸에 들어가기 딱 직전까지를 인트로에 보여 주고, 보스는 전체가 아니라 실루엣만 살짝 보여 줍니다. 보는 사람은 “이 보스는 어떻게 생긴 거지? 어떻게 싸울까?”라는 궁금증이 생겨 보스가 나올 때까지 영상을 쭉 보게 됩니다.",
            "제작자는 “저 같은 경우도 이 자이언트 효과를 사용해서 제 이 오른쪽 위에 이 두 개의 칩을 이렇게 모자이크를 해서 만든 거거든요”라고 말합니다. 실제로 영상 0:36–1:40 동안 왼쪽 위 <b>2번 칩이 뭉개져</b> 있고, CHAPTER 2가 나오는 1:40 이후 “2 수준을 올리는 방법”이 드러납니다. “어? 다음 챕터는 어떻게 되지? 다음 챕터까지는 일단 봐야겠다”고 만들었다는 설명입니다.",
        ],
        "s7_fig1_cap": "<b>2:45</b> 첫 30초 막대 — 영상 첫 0–30초 구간이 노란 테두리로 표시됩니다.",
        "s7_fig2_cap": "<b>2:59</b> 자이언트 효과 3패널 — ELDEN RING 보스룸 직전 화면을 ‘첫 30초’와 ‘하이라이트’ 위치에 놓은 타임라인.",
        "s7_note": "3:19–3:36 구간에서 제작자는 이 기법을 본인 영상의 챕터 칩(오른쪽 위 두 개의 칩)에 모자이크로 적용했다고 말합니다. 프레임 왼쪽 위에서 2번 칩이 뭉개진 것이 그 흔적입니다.",
        "s8_title": "정리: 자동화는 나중에",
        "s8_p": [
            "마지막 3:59–4:20 요약: “99%가 AI로 자동화를 하고 이메일을 정리시킬 때 우리는 내 지식의 한계를 확장시켜야 돼요. 확장하는 방법은 단순합니다. 나보다 잘하는 사람을 목표로 잡고 그 사람이 갖고 있는 엑기스, 노하우를 다 끄집어내서 흡수해 버리는 거예요. 그래서 내가 제일 잘하는 사람의 레벨이 되면 그다음부터 자동화를 하든지 하자는 거죠.”",
        ],
        "s8_tbl": table(["구분", "99%의 AI 사용", "1%의 AI 사용 (영상 주장)"],
            [["하는 일", "자동화, 비서(이메일 정리)", "내 지식의 한계 확장"],
             ["AI의 역할", "일을 대신 처리", "증폭기 — 내 수준만큼 결과를 키움"],
             ["목표", "편해지기", "수준 × 일자리 면적을 키우기"],
             ["순서", "자동화 먼저", "따라 만들기 → AI와 분석 → 흡수 → 나중에 자동화"]]),
        "s9_title": "제작 방식·출처·원문 자막",
        "s9_p": [
            "구성은 1920×1080 가로 토킹헤드입니다. 화자가 중앙 또는 오른쪽 아래에 앉고, 왼쪽·측면에 카드(자동화 워크플로, 받은편지함, 그래프, 채널 카드, 자막 목록, 게임 스크린샷)가 붙습니다. 하단에는 검은 자막 바, 좌상단에는 챕터 칩(1 1% · 2 수준을 올리는 방법)이 고정됩니다. 시작과 중간에 검은 바탕의 <b>CHAPTER 1 「1%」</b>(0:31) · <b>CHAPTER 2 「수준을 올리는 방법」</b>(1:40) 카드가 들어갑니다.",
            "영상 설명란과 태그, 공개된 챕터는 비어 있습니다. 이 페이지의 챕터 구분은 화면의 CHAPTER 카드와 북마크성 칩을 근거로 한 것입니다.",
        ],
        "s9_end_cap": "",
        "s9_metrics_title": "rea-video 자동 분해 결과",
        "s9_metrics": table(["항목", "값"],
            [["길이 · 해상도 · fps", "261.5초 · 1920×1080 · 30fps (16:9)"],
             ["샷 수", "14개"],
             ["자동 추정 제작 방식", "CG/3D 60% · 코드/템플릿 39% · AI 영상 2% — 신뢰도 0.428 (픽셀 통계만 사용, VLM 미사용)"],
             ["오버레이 검출", "자막 · 타이틀 · 텍스트 라벨 · 정적 그래픽"],
             ["오디오", "라우드니스 -18.0 dBFS · 피크 0.0 dBFS · 음성 45% 구간(피치 약 160.9Hz) · 지속 음악 없음 · SFX 후보 111개(모두 미확정 신호 후보)"],
             ["화면 목차", "CHAPTER 1 「1%」 0:31 · CHAPTER 2 「수준을 올리는 방법」 1:40"]]),
        "s9_note": "<b>자동 분류는 참고용입니다.</b> 실제 영상은 실사 토킹헤드 + 모션 그래픽 카드 + 스크린샷(채널·자막·게임 화면) 구성인데, 픽셀 통계 기반 분류기가 토킹헤드를 CG/3D·AI 영상으로 읽었습니다(신뢰도 0.428).",
        "s9_sources": [
            "원본 영상: <a href='https://youtu.be/nDz-gbIchSA' target='_blank' rel='noopener'>https://youtu.be/nDz-gbIchSA</a> — 애드(ED) 「내 한계를 끝없이 확장함」, 2026.12.17 공개, 4:22.",
            "영상에 인용된 사례: Dr. Plants (@DrPlants) 채널 — 화면 카드 기준 구독자 6.04M · 영상 12개, 자막 카드 제목 “Raising 10,000 Bees (in my home)”. 게임 화면은 ELDEN RING. 오프닝의 투자 격언은 워런 버핏의 말로 소개됩니다.",
            "이 페이지는 공부 목적의 비공식 해부이며 애드(ED)·Dr. Plants·FromSoftware와 무관합니다. 수치·인용은 영상 발화와 화면에서 옮겼고 독립 검증하지 않았습니다.",
            "프레임은 원본 영상에서 추출해 하단 자막 바를 잘라낸 인용 이미지입니다. 원본 mp4는 이 사이트에 호스팅하지 않으며, 권리자의 요청이 있으면 프레임을 내리겠습니다.",
        ],
        "transcript_title": "원문 자막 (한국어)",
        "transcript_note": "영상의 한국어 자동 자막을 문단 단위로 정리한 원문입니다. 자동 자막이라 오인식이 있을 수 있으니 본문과 대조해 읽으세요.",
        "footer_left": "원본 영상: <a href='https://youtu.be/nDz-gbIchSA' target='_blank' rel='noopener'>애드(ED)</a><br>영상 해부: rea-video · 정리: dogebi",
        "footer_right": "수치는 영상 화면 표시 인용이며 독립 검증하지 않았습니다.<br>2026.12.18 · 스냅샷",
    },
    "en": {
        "lang": "en", "name": "English", "home": "../", "prefix": "../",
        "title": "ED's “Expanding My Limits Endlessly” — a 4:22 video torn down",
        "desc": "Shot-by-shot teardown of ED's 4:22 Korean talking-head video: 99% automate with AI vs 1% expand their limits, AI as an amplifier, the area graph, Dr. Plants' 'But' every 30 seconds, and the giant effect.",
        "topbar": "Video teardown note / 2026.12.18",
        "kicker": "Video teardown · AI practice · Talking head",
        "h1": "Using AI to<br>expand your limits,<br><em>not</em> just automate",
        "lede": "A 4:22 video published by ED (애드) on 17 December 2026. Starting from “in the AI era you have to expand your own limits,” it separates the 99% way of using AI (automation, an assistant) from the 1% way (expanding your knowledge), then walks through a <b>level × number of jobs</b> ‘area’ graph, copying someone ahead while analysing with AI, and two storytelling findings from Dr. Plants — the ‘But’ rhythm and the ‘giant effect’.",
        "meta": [
            ("Source", "애드(ED)<br>“내 한계를 끝없이 확장함” (Expanding my limits endlessly)"),
            ("Published", "2026.12.17 · 55,548 views (at capture)"),
            ("Video", "4:22 (261.5 s) · 1920×1080 30 fps · 16:9"),
            ("On-screen chapters", "CHAPTER 1 “1%” (0:31) · CHAPTER 2 “수준을 올리는 방법” (1:40)"),
        ],
        "toc": ["At a glance", "The 99% way: automation and assistants", "AI is an amplifier", "The area graph: level × jobs", "How to raise your level", "Case: Dr. Plants' 'But'", "The giant effect", "Summary", "Production, sources, transcript"],
        "kpis": [("4:22", "Runtime (261.5 s)"), ("99% vs 1%", "Automation vs expanding limits"), ("1 → 100 · 10 → 1,000", "Area graph (level × 100 jobs)"), ("23.7 s", "Average 'But' interval (video claims 30 s)")],
        "s1_title": "At a glance",
        "s1_p": [
            "The video's claim: “Across eras, successful people share one thing — they went the opposite way from 99% of people. As Warren Buffett said: be fearful when others are greedy, greedy when others are fearful. I think the same applies in the AI era: to achieve big results you have to use AI differently from the 99%. So today I want to talk about two things: what the 1% do with AI, and how I can do that 1% better.”",
            "The structure is two chapters. <b>CHAPTER 1 “1%”</b> explains why the 99% way (automation, an assistant) hits a ceiling, with the ‘amplifier’ idea and an ‘area’ graph. <b>CHAPTER 2 “How to raise your level”</b> lays out the procedure — pick someone ahead, copy their work at similar quality, <b>analyse it together with AI</b> and extract the essence — followed by the Dr. Plants case: the ‘But’ rhythm and the ‘giant effect’.",
        ],
        "s1_claims_title": "What the video claims · how this page treats it",
        "s1_claims": table(
            ["Claim", "Evidence in the video", "How this page treats it"],
            [["Go against the 99%", "0:00–0:14 opening (Warren Buffett quote)", "Narration quote"],
             ["The 99% automate and use an assistant", "0:36–0:43 n8n/Gmail workflow card · inbox 128 mock", "Quoted from screen"],
             ["AI is an amplifier — output tracks your level", "0:43–0:52 narration", "Narration quote"],
             ["Level 1 → 100 jobs, level 10 → 100 jobs of 10", "1:12–1:28 area graph (y: my level, x: 100 jobs)", "Quoted; redrawn as SVG"],
             ["Level 5 or below is as good as 0", "1:23–1:26 “anyone can spit out jobs now”", "Narration quote"],
             ["Pick someone ahead, copy, analyse with AI", "1:42–2:21 horizontal ‘me → someone ahead’ card", "Narration + screen quote"],
             ["Dr. Plants: a 'But' every 30 seconds", "2:21–2:45 channel card (12 videos · 6.04M) + caption list card", "The eight listed intervals average 23.7 s (11–39 s)"],
             ["Giant effect = first 30 s shows just before the highlight", "2:48–3:19 three-panel game screenshots · first-30s / highlight bar", "Narration + screen quote"],
             ["Applied to his own video: two chips mosaic'd", "0:36–1:40 chip 2 is blurred and revealed after 1:40", "Observed on screen"]]
        ),
        "s2_title": "The 99% way: automation and assistants",
        "s2_p": [
            "CHAPTER 1 opens with the 99%: “99% of people automate with AI and use an assistant to check email. I'm not saying that's bad. It's just that most people use AI this way.”",
            "On screen: an n8n-style <b>Gmail Trigger → Filter Service → Extract/Xml/Email → Draft Reply</b> workflow card, and an <b>inbox 128</b> mock (fake subjects such as a meeting change, a reply, a weekly report). His point: “People nod along the first time they hear this — then when they actually use AI they just automate and have an assistant check email.”",
        ],
        "s2_fig1_cap": "<b>0:37</b> The automation workflow card — Gmail Trigger · Filter Service · Extract/Xml/Email · Draft Reply. The second chip at top left is blurred (mosaic).",
        "s2_fig2_cap": "<b>0:42</b> Inbox 128 mock beside the workflow card — the subjects are examples.",
        "s3_title": "AI is an amplifier: domain knowledge is the ceiling",
        "s3_p": [
            "The key line: “<b>AI is closer to an amplifier</b>.” If your domain knowledge is low, AI can only produce low-quality automation of that. An amplifier scales the input; it does not invent what the input lacks.",
            "So the job is not simple automation but <b>expanding your knowledge</b>. The ‘area’ graph that follows puts numbers on why.",
        ],
        "s4_title": "The area graph: level × 100 jobs",
        "s4_p": [
            "“I have a graph inspired by an analyst friend,” he says, drawing black-screen axes: x <b>100 jobs</b>, y <b>my level</b> (1–10). “If my level is 1, 100 jobs come out. If my level is 10, then <b>100 jobs of 10</b> come out.”",
            "Then the twist: “anyone can spit out jobs now. So <b>5 or below is as good as 0</b>, the way I see it.” A dashed line marks level 5 to show 1–5 as the ‘anyone’ zone. The conclusion: “Don't hang your life on automation — hang it on your taste, your aesthetic and your level. Automation can always be done later.”",
        ],
        "s4_diag_cap": "The video's area graph redrawn — x: 100 jobs, y: my level. The level-10 area (10×100) is ten times the level-1 area (1×100), and a dashed line marks level 5 as the ‘anyone’ zone.",
        "s4_diag_aria": "Area graph: x is 100 jobs, y is my level 1, 5, 10. The level-10 rectangle has ten times the area of level 1, with a dashed line at level 5 marking levels at or below 5 as near zero",
        "area_sub": "area = my level × number of jobs",
        "area_y": "my level", "area_x": "100 jobs",
        "area_big": "level 10 → 100 jobs of 10", "area_small": "level 1 → 100 jobs of 1",
        "area_zero": "≤ 5 ≈ 0 (anyone can produce these)",
        "area_note": "Redrawn from the graph at 1:12–1:28 · values quoted from the narration",
        "s4_fig1_cap": "<b>1:16</b> The level-10 graph — the yellow area (10 × 100 jobs) with the lighter level-1 band below.",
        "s4_fig2_cap": "<b>1:24</b> Dashed line at level 5 — “anyone can spit out jobs now.”",
        "s5_title": "CHAPTER 2: How to raise your level",
        "s5_p": [
            "“So how do you raise this level?” Four steps. ① Pick one video or product from someone ahead of you. ② Try to <b>recreate it at similar quality</b>. ③ The important part: don't just tell AI “do it for me” — <b>analyse it together with AI</b>: “Why does their drawing have better taste than mine? Why is their service smoother? Why is their video more immersive?” ④ Extract not the shell but the <b>essential elements</b> that create the difference and absorb them.",
            "“Used this way, AI lets you pull out the know-how of people far ahead of you. And it's not too late to automate after you've absorbed it.” He adds that he won't solve the Riemann hypothesis like AlphaGo, but he can reach the level of imitating the best person in his field.",
        ],
        "s5_diag_cap": "The level-up path redrawn — a level axis from ‘me’ to ‘someone ahead’, with four steps underneath (pick → recreate → analyse with AI → extract the essence).",
        "s5_diag_aria": "Four-step level-up diagram: on a level axis from me to someone ahead, pick, recreate, analyse with AI, extract essence",
        "path_sub": "level axis · me → someone ahead",
        "path_me": "me", "path_ahead": "someone ahead", "path_axis": "level",
        "path_steps": [["Pick", "one video or product from someone ahead"], ["Recreate", "match their quality yourself"], ["Analyse with AI", "why taste, polish, immersion differ"], ["Extract essence", "not the shell, the core"]],
        "path_note": "Redrawn from the narration at 1:44–2:21 and the ‘me → someone ahead’ card",
        "s5_fig1_cap": "<b>1:46</b> The level-axis card from ‘me’ to ‘someone ahead’.",
        "s5_fig2_cap": "<b>1:52</b> The person ahead lights up yellow — “then you try to recreate it.”",
        "s6_title": "Case: Dr. Plants — a 'But' every 30 seconds",
        "s6_p": [
            "The example channel is <b>Dr. Plants</b> (@DrPlants · 6.04M subscribers · 12 videos) — “a channel that reached 6 million subscribers with 12 videos.” Analysing its storytelling with AI turns up plenty; the video picks two things.",
            "First, <b>a 'But' roughly every 30 seconds</b>. The caption-list card on screen (Dr. Plants · Raising 10,000 Bees (in my home)) marks “But” at 0:05 · 0:34 · 1:13 · 1:24 · 1:48 · 2:04 · 2:30 · 2:51. A happened. But B happened. B happened, but what if C happens? — reversal after reversal.",
        ],
        "s6_diag_cap": "The video's 'But' list redrawn on a timeline — the eight gaps are 29·39·11·24·16·26·21 s, averaging about 23.7 s. The video says ‘every 30 seconds’; the card's own gaps run 11–39 s.",
        "s6_diag_aria": "But timeline: marks at 0:05, 0:34, 1:13, 1:24, 1:48, 2:04, 2:30 and 2:51, average gap 23.7 seconds",
        "but_sub": "Dr. Plants · Raising 10,000 Bees — 8 'But' cues over 2:51",
        "but_note": "Video claim: once every 30 s · the eight marked gaps average 23.7 s (11–39 s)",
        "s6_tbl": table(["Timecode", "Caption as shown (But in bold)"],
            [["0:05", "in my home. <b>But</b> becoming a hive means fighting fear,"],
             ["0:34", "<b>But</b> there's a catch. They all look the same."],
             ["1:13", "<b>But</b> my journey as a beekeeper has only just begun."],
             ["1:24", "<b>But</b> when I brought them home, I knew they would not be safe for long."],
             ["1:48", "<b>But</b> to move the bees in, I have to wait for nightfall."],
             ["2:04", "<b>But</b> they were extremely defensive."],
             ["2:30", "<b>But</b> this caused them to panic."],
             ["2:51", "Oh, hello. <b>But</b> a few began fanning their wings."]]),
        "s6_fig1_cap": "<b>2:25</b> The Dr. Plants channel card — @DrPlants · 6.04M subscribers · 12 videos.",
        "s6_fig2_cap": "<b>2:32</b> The caption-list card — “Dr. Plants · Raising 10,000 Bees (in my home)”, eight timecoded Buts.",
        "s7_title": "The giant effect: show the moment before the payoff in the first 30 seconds",
        "s7_p": [
            "Second, <b>the first 30 seconds show a scene that predicts the ending</b>. “In fancy words, that's the <b>giant effect</b>”: the opening shows the stretch <b>just before the highlight</b>. In a game video, show the moment right before entering the boss room; the boss itself appears only as a silhouette. Viewers wonder “what does this boss look like? how will I fight it?” and watch until the boss appears.",
            "The creator says: “I used the giant effect too — the two chips at the top right are mosaic'd like this.” Indeed chip 2 at the top left is <b>blurred from 0:36 to 1:40</b>, and “2 수준을 올리는 방법” is revealed after CHAPTER 2 appears. That makes viewers ask what the next chapter is and stay for it.",
        ],
        "s7_fig1_cap": "<b>2:45</b> The first-30-seconds bar — the opening 0–30 s is outlined in yellow.",
        "s7_fig2_cap": "<b>2:59</b> The giant-effect panels — an ELDEN RING frame just before the boss room placed at ‘first 30 s’ and ‘highlight’ on a timeline.",
        "s7_note": "At 3:19–3:36 the creator says he applied the technique to his own video by mosaic-ing the two chapter chips at the top right; the blurred chip 2 in the top-left of these frames is that trace.",
        "s8_title": "Summary: automate later",
        "s8_p": [
            "The closing summary (3:59–4:20): “While 99% automate their email with AI, we should expand the limits of our knowledge. The way is simple: target someone better than you, pull out all their essence and know-how, and absorb it. Once you reach the level of the best person, automate then.”",
        ],
        "s8_tbl": table(["", "The 99% way", "The 1% way (as argued)"],
            [["What they do", "Automation, an assistant (email sorting)", "Expand the limits of their knowledge"],
             ["Role of AI", "Does the work for you", "An amplifier — scales with your level"],
             ["Goal", "Convenience", "Grow the level × jobs area"],
             ["Order", "Automate first", "Recreate → analyse with AI → absorb → automate later"]]),
        "s9_title": "Production, sources, transcript",
        "s9_p": [
            "Shot in 1920×1080 horizontal talking-head style. The speaker sits centre or lower right while cards (automation workflow, inbox, graph, channel card, caption list, game screenshots) appear on the left or side. A black caption bar sits at the bottom and chapter chips (1 1% · 2 수준을 올리는 방법) are pinned top-left. Black title cards mark <b>CHAPTER 1 “1%”</b> (0:31) and <b>CHAPTER 2 “수준을 올리는 방법”</b> (1:40).",
            "The YouTube description, tags and chapters are empty; this page's chapter split is based on the on-screen CHAPTER cards and the bookmark-style chips.",
        ],
        "s9_metrics_title": "rea-video automatic breakdown",
        "s9_metrics": table(["Item", "Value"],
            [["Runtime · size · fps", "261.5 s · 1920×1080 · 30 fps (16:9)"],
             ["Shots", "14"],
             ["Auto production guess", "CG/3D 60% · code/template 39% · AI video 2% — confidence 0.428 (pixel statistics only, no VLM)"],
             ["Overlay detection", "Subtitles · title · text labels · static graphics"],
             ["Audio", "loudness -18.0 dBFS · peak 0.0 dBFS · voice 45% of duration (pitch ~160.9 Hz) · no sustained music · 111 SFX candidates (all unconfirmed signal candidates)"],
             ["On-screen chapters", "CHAPTER 1 “1%” 0:31 · CHAPTER 2 “수준을 올리는 방법” 1:40"]]),
        "s9_note": "<b>The automatic classification is only a hint.</b> The real video is a live-action talking head plus motion-graphic cards and screenshots (channel, captions, game footage), yet the pixel-statistics classifier read the presenter as CG/3D and AI video (confidence 0.428).",
        "s9_sources": [
            "Original video: <a href='https://youtu.be/nDz-gbIchSA' target='_blank' rel='noopener'>https://youtu.be/nDz-gbIchSA</a> — 애드(ED), “내 한계를 끝없이 확장함”, published 2026.12.17, 4:22.",
            "Examples cited in the video: the Dr. Plants channel (@DrPlants) — 6.04M subscribers · 12 videos per the on-screen card, caption card “Raising 10,000 Bees (in my home)”; the game footage is ELDEN RING; the opening investing maxim is introduced as Warren Buffett's.",
            "This page is an unofficial study teardown, unaffiliated with ED, Dr. Plants or FromSoftware. Figures and quotes come from the video's speech and screen and were not independently verified.",
            "Frames are stills extracted from the source video with the bottom caption bar cropped away. The original mp4 is not hosted here; frames will be removed on a rights holder's request.",
        ],
        "transcript_title": "Original transcript (Korean)",
        "transcript_note": "The Korean auto-caption, split into paragraphs as the original text. Auto-captions can mishear; compare with the body.",
        "footer_left": "Source video: <a href='https://youtu.be/nDz-gbIchSA' target='_blank' rel='noopener'>애드(ED)</a><br>Teardown: rea-video · Notes: dogebi",
        "footer_right": "Figures are quoted from the video and not independently verified.<br>2026.12.18 · snapshot",
    },
    "zh": {
        "lang": "zh", "name": "中文", "home": "../", "prefix": "../",
        "title": "ED「不断扩展我的极限」——4 分 22 秒视频拆解",
        "desc": "逐镜头拆解 ED 的 4 分 22 秒韩语口播视频：99% 用 AI 做自动化 vs 1% 扩展自己的极限、AI 是放大器、面积图、Dr. Plants 的“但是”节奏与巨人效应。",
        "topbar": "视频拆解笔记 / 2026.12.18",
        "kicker": "视频拆解 · AI 用法 · 口播",
        "h1": "别只做自动化，<br>用 AI <em>扩展</em><br>自己的极限",
        "lede": "这是 애드(ED) 于 2026 年 12 月 17 日发布的 4 分 22 秒视频。从“AI 时代要扩展自己的极限”出发，区分 99% 的 AI 用法（自动化、助手）与 1% 的用法（扩展知识的极限），依次讲解<b>水平 × 岗位数量</b>的“面积”图、模仿领先者并与 AI 一起分析的方法，以及 Dr. Plants 案例中的“但是”节奏与“巨人效应”。",
        "meta": [
            ("原视频", "애드(ED)<br>「내 한계를 끝없이 확장함」（不断扩展我的极限）"),
            ("发布", "2026.12.17 · 55,548 次观看（抓取时）"),
            ("视频", "4:22（261.5 秒）· 1920×1080 30fps · 16:9"),
            ("画面章节", "CHAPTER 1「1%」（0:31）· CHAPTER 2「수준을 올리는 방법」（1:40）"),
        ],
        "toc": ["速览", "99% 的方式：自动化与助手", "AI 是放大器", "面积图：水平 × 岗位", "如何提高水平", "案例：Dr. Plants 的“但是”", "巨人效应", "总结", "制作方式·来源·原文"],
        "kpis": [("4:22", "片长（261.5 秒）"), ("99% vs 1%", "自动化 vs 扩展极限"), ("1 → 100 · 10 → 1,000", "面积图（水平 × 100 个岗位）"), ("23.7 秒", "“但是”平均间隔（视频称 30 秒）")],
        "s1_title": "速览",
        "s1_p": [
            "视频的主张：“无论哪个时代，成功者都有一个共同点——他们和 99% 的人走了相反的方向。就像沃伦·巴菲特所说：别人贪婪时我恐惧，别人恐惧时我贪婪。我认为这在 AI 时代同样适用。所以想取得大成果，就要用和 99% 不同的方式使用 AI。今天我想讲两件事：一是 1% 怎么用 AI，二是我怎样才能把这 1% 做得更好。”",
            "结构分两章。<b>CHAPTER 1「1%」</b>说明 99% 的用法（自动化、助手）为何有天花板，并给出“放大器”比喻与“面积”图。<b>CHAPTER 2「수준을 올리는 방법」（提高水平的方法）</b>讲述步骤——挑一个领先者的作品、以接近的质量模仿、<b>与 AI 一起分析</b>并提炼本质——然后以 Dr. Plants 案例的“但是”节奏和“巨人效应”收尾。",
        ],
        "s1_claims_title": "视频主张 · 本页处理方式",
        "s1_claims": table(
            ["主张", "片中依据", "本页处理"],
            [["要走 99% 的反方向", "0:00–0:14 开场（巴菲特引语）", "引用旁白"],
             ["99% 用 AI 做自动化与助手", "0:36–0:43 n8n/Gmail 工作流卡 · 收件箱 128 模型", "引用画面"],
             ["AI 是放大器——结果取决于知识水平", "0:43–0:52 旁白", "引用旁白"],
             ["水平 1 → 100 个，水平 10 → 10 分的 100 个", "1:12–1:28 面积图（纵轴我的水平，横轴 100 个）", "引用并重绘为 SVG"],
             ["5 及以下几乎等于 0", "1:23–1:26 “任何人都能随手产出岗位”", "引用旁白"],
             ["挑领先者、模仿、与 AI 一起分析", "1:42–2:21 “我 → 领先者”水平轴卡", "引用旁白与画面"],
             ["Dr. Plants：“但是”每 30 秒一次", "2:21–2:45 频道卡（12 个视频·6.04M）+ 字幕列表卡", "卡片所列 8 个间隔平均 23.7 秒（11–39 秒）"],
             ["巨人效应 = 前 30 秒展示高潮前一刻", "2:48–3:19 游戏截图三格 · 前 30 秒/高光条", "引用旁白与画面"],
             ["自己也用了：右上两个章节标签打码", "0:36–1:40 第 2 个标签模糊，1:40 后揭晓", "画面观察"]]
        ),
        "s2_title": "99% 的方式：自动化与助手",
        "s2_p": [
            "CHAPTER 1 从 99% 的用法开始：“99% 的人用 AI 做自动化，用助手去查邮件。我当然不是说这不好，只是大多数人这样用 AI。”",
            "画面上出现 n8n 风格的 <b>Gmail Trigger → Filter Service → Extract/Xml/Email → Draft Reply</b> 工作流卡，以及<b>收件箱 128</b> 模型（会议变更、回复、周报等示例标题）。他强调：“第一次听这话时大家会点头说‘对，没错’，可真到用 AI 时，还是只做自动化和让助手查邮件。”",
        ],
        "s2_fig1_cap": "<b>0:37</b> 自动化工作流卡——Gmail Trigger · Filter Service · Extract/Xml/Email · Draft Reply。左上角第二个章节标签是模糊（马赛克）状态。",
        "s2_fig2_cap": "<b>0:42</b> 收件箱 128 模型与工作流卡——邮件标题均为示例。",
        "s3_title": "AI 是放大器：领域知识是上限",
        "s3_p": [
            "关键句是“<b>AI 更接近放大器</b>”：领域知识水平低，AI 也只能做出低质量水平的自动化。放大器只会放大输入，不会制造输入里没有的东西。",
            "所以要做的不是简单自动化，而是<b>扩展自己的知识</b>。接下来的“面积”图用数字说明原因。",
        ],
        "s4_title": "面积图：水平 × 100 个岗位",
        "s4_p": [
            "他说“我从一位分析前辈那里得到灵感，有一张图”，在黑底上画出横轴 <b>100 个岗位</b>、纵轴 <b>我的水平</b>（1–10）的图。“水平是 1，就产出 100 个岗位；水平是 10，就产出 <b>100 个 10 分的</b>。”",
            "问题还不止于此：“现在任何人都能随手产出岗位。所以<b>5 及以下几乎等于 0</b>。”图上在水平 5 处画了虚线，表示 1–5 是“人人可为”的区间。结论是：“不要一心想自动化，要把心思放在品味、审美和自己的水平上。自动化以后任何时候都能做。”",
        ],
        "s4_diag_cap": "按片中面积图重绘——横轴 100 个岗位，纵轴我的水平。水平 10 的面积（10×100）是水平 1（1×100）的十倍，虚线标出水平 5 以下为“人人可为”区间。",
        "s4_diag_aria": "面积图：横轴 100 个岗位，纵轴我的水平 1、5、10。水平 10 的矩形面积是水平 1 的十倍，水平 5 处虚线表示 5 及以下接近零",
        "area_sub": "面积 = 我的水平 × 岗位数量",
        "area_y": "我的水平", "area_x": "100 个岗位",
        "area_big": "水平 10 → 100 个 10 分的", "area_small": "水平 1 → 100 个 1 分的",
        "area_zero": "≤5 ≈ 0（人人可产出）",
        "area_note": "按 1:12–1:28 的图表重绘 · 数值引用自旁白",
        "s4_fig1_cap": "<b>1:16</b> 水平 10 的图——黄色面积（10×100 个）与下方浅色带（水平 1）。",
        "s4_fig2_cap": "<b>1:24</b> 水平 5 处的虚线——“现在任何人都能随手产出岗位。”",
        "s5_title": "CHAPTER 2：提高水平的方法",
        "s5_p": [
            "“那这个水平怎么提高？”方法是四步。① 挑出比你领先的人的某个视频或产品。② 以尽可能接近的质量<b>模仿做出来</b>。③ 关键不是让 AI“你帮我做”，而是<b>和 AI 一起分析</b>——“为什么别人的图比我更有审美？为什么别人的服务更顺滑？为什么别人的视频更让人沉浸？”④ 不是外壳，而是把制造差异的<b>本质要素（精华）</b>全部挖出来吸收。",
            "“这样用 AI，就能把远比你领先的人的诀窍都挖出来。吸收之后再自动化也不迟。”他还说，自己虽然不能像 AlphaGo 那样解决黎曼猜想，但至少能达到模仿本领域最强者水平的地步。",
        ],
        "s5_diag_cap": "按片中重绘的提高路径——水平轴上从“我”到“领先者”，下方四步（挑选 → 模仿 → 与 AI 分析 → 吸收精华）。",
        "s5_diag_aria": "四步提高路径图：水平轴上从我到领先者，依次挑选、模仿、与 AI 分析、吸收精华",
        "path_sub": "水平轴 · 我 → 领先者",
        "path_me": "我", "path_ahead": "领先者", "path_axis": "水平",
        "path_steps": [["挑选", "领先者的一个视频或产品"], ["模仿", "以接近的质量自己做"], ["与 AI 分析", "审美、顺滑、沉浸为何不同"], ["吸收精华", "不是外壳，而是本质"]],
        "path_note": "按 1:44–2:21 的旁白与“我 → 领先者”卡片整理",
        "s5_fig1_cap": "<b>1:46</b> 从“我”到“领先者”的水平轴卡。",
        "s5_fig2_cap": "<b>1:52</b> 领先者亮为黄点——“然后试着把它做出来。”",
        "s6_title": "案例：Dr. Plants 的“但是”每 30 秒一次",
        "s6_p": [
            "例子是 <b>Dr. Plants</b>（@DrPlants · 604 万订阅 · 12 个视频）——“用 12 个视频做到 600 万订阅”的频道。用 AI 分析它的叙事，会发现不少有趣之处，视频挑了两个。",
            "第一，<b>“但是（But）”大约每 30 秒出现一次</b>。画面字幕列表卡（Dr. Plants · Raising 10,000 Bees (in my home)）在 0:05、0:34、1:13、1:24、1:48、2:04、2:30、2:51 标出了 But。A 发生了。但 B 发生了。B 发生了，但 C 发生会怎样？就这样不断给出反转。",
        ],
        "s6_diag_cap": "把片中的“But”列表画回时间轴——八个间隔为 29·39·11·24·16·26·21 秒，平均约 23.7 秒。视频说“每 30 秒一次”，但卡片自己的间隔在 11–39 秒之间。",
        "s6_diag_aria": "“但是”时间轴：在 0:05、0:34、1:13、1:24、1:48、2:04、2:30、2:51 标记 BUT，平均间隔 23.7 秒",
        "but_sub": "Dr. Plants · Raising 10,000 Bees — 2:51 内 8 个 'But' 位置",
        "but_note": "视频主张：每 30 秒一次 · 标出的 8 个间隔平均 23.7 秒（11–39 秒）",
        "s6_tbl": table(["时间码", "画面字幕（But 加粗）"],
            [["0:05", "in my home. <b>But</b> becoming a hive means fighting fear,"],
             ["0:34", "<b>But</b> there's a catch. They all look the same."],
             ["1:13", "<b>But</b> my journey as a beekeeper has only just begun."],
             ["1:24", "<b>But</b> when I brought them home, I knew they would not be safe for long."],
             ["1:48", "<b>But</b> to move the bees in, I have to wait for nightfall."],
             ["2:04", "<b>But</b> they were extremely defensive."],
             ["2:30", "<b>But</b> this caused them to panic."],
             ["2:51", "Oh, hello. <b>But</b> a few began fanning their wings."]]),
        "s6_fig1_cap": "<b>2:25</b> Dr. Plants 频道卡——@DrPlants · 604 万订阅 · 12 个视频。",
        "s6_fig2_cap": "<b>2:32</b> 字幕列表卡——“Dr. Plants · Raising 10,000 Bees (in my home)”，8 个时间码的 But。",
        "s7_title": "巨人效应：前 30 秒给出高潮前一刻",
        "s7_p": [
            "第二，<b>前 30 秒会出现预示结局的画面</b>。“用看起来高深的说法，这叫<b>巨人效应</b>”：第一幕展示<b>高光之前</b>的那一段。游戏视频里就把“进入 boss 房之前”放进开头，boss 不露全貌、只给个剪影。观众于是好奇“这个 boss 长什么样？怎么打？”，会一直看到 boss 出现。",
            "作者说：“我也用了这个巨人效应，把我右上角这两个标签这样打了马赛克。”画面上 0:36–1:40 左上角<b>第 2 个标签是模糊的</b>，到 CHAPTER 2 的 1:40 之后才亮出“2 수준을 올리는 방법”。这样观众会想“下一章是什么？至少看到下一章吧”。",
        ],
        "s7_fig1_cap": "<b>2:45</b> 前 30 秒条——片子开头 0–30 秒区间用黄色边框标出。",
        "s7_fig2_cap": "<b>2:59</b> 巨人效应三格——把 ELDEN RING 进入 boss 房前的画面放在“前 30 秒”和“高光”位置的时间轴。",
        "s7_note": "3:19–3:36 作者说把这一手法用到了本片的章节标签上（右上角两个标签打码）；这些帧左上角模糊的第 2 个标签就是痕迹。",
        "s8_title": "总结：自动化放到后面",
        "s8_p": [
            "3:59–4:20 的收尾：“当 99% 用 AI 做自动化、整理邮件时，我们要扩展自己知识的极限。方法很简单：把比你强的人当目标，把他身上的精华和诀窍全部挖出来吸收。等你达到了最强者水平，那时再自动化也不迟。”",
        ],
        "s8_tbl": table(["", "99% 的用法", "1% 的用法（片中主张）"],
            [["做的事", "自动化、助手（整理邮件）", "扩展自己知识的极限"],
             ["AI 的角色", "替代你干活", "放大器——随你的水平放大结果"],
             ["目标", "更省事", "扩大水平 × 岗位的面积"],
             ["顺序", "先自动化", "模仿 → 与 AI 分析 → 吸收 → 以后再自动化"]]),
        "s9_title": "制作方式·来源·原文",
        "s9_p": [
            "1920×1080 横屏口播。讲述者居中或位于右下，左侧/侧面弹出卡片（自动化工作流、收件箱、图表、频道卡、字幕列表、游戏截图）。底部黑色字幕条，左上角固定章节标签（1 1% · 2 수준을 올리는 방법）。开头与中间插入黑底标题卡 <b>CHAPTER 1「1%」</b>（0:31）与 <b>CHAPTER 2「수준을 올리는 방법」</b>（1:40）。",
            "YouTube 简介、标签与公开章节均为空；本页章节依据画面中的 CHAPTER 卡与章节标签划分。",
        ],
        "s9_metrics_title": "rea-video 自动分解结果",
        "s9_metrics": table(["项目", "数值"],
            [["时长 · 分辨率 · 帧率", "261.5 秒 · 1920×1080 · 30fps（16:9）"],
             ["镜头数", "14 个"],
             ["自动推断制作方式", "CG/3D 60% · 代码/模板 39% · AI 视频 2%——置信度 0.428（仅像素统计，未用 VLM）"],
             ["检测到的叠加层", "字幕 · 标题 · 文字标签 · 静态图形"],
             ["音频", "响度 -18.0 dBFS · 峰值 0.0 dBFS · 人声占 45% 时长（音高约 160.9Hz）· 无持续音乐 · 音效候选 111 个（均未确定）"],
             ["画面章节", "CHAPTER 1「1%」 0:31 · CHAPTER 2「수준을 올리는 방법」 1:40"]]),
        "s9_note": "<b>自动分类仅供参考。</b>实际画面是实拍口播 + 动态图文卡 + 截图（频道、字幕、游戏画面），但像素统计分类器把讲述者判成了 CG/3D 与 AI 视频（置信度 0.428）。",
        "s9_sources": [
            "原视频：<a href='https://youtu.be/nDz-gbIchSA' target='_blank' rel='noopener'>https://youtu.be/nDz-gbIchSA</a>——애드(ED)「내 한계를 끝없이 확장함」，2026.12.17 发布，4:22。",
            "片中引用的案例：Dr. Plants（@DrPlants）频道——画面卡片显示 604 万订阅 · 12 个视频；字幕卡标题 “Raising 10,000 Bees (in my home)”。游戏画面为 ELDEN RING。开场的投资格言介绍为沃伦·巴菲特的话。",
            "本页为学习目的的非官方拆解，与 ED、Dr. Plants、FromSoftware 无关。数值与引语转述自视频的发言与画面，未独立验证。",
            "帧图取自原视频，已裁掉底部字幕条。本网站不托管原 mp4；如权利方提出要求，将撤下帧图。",
        ],
        "transcript_title": "原文字幕（韩语）",
        "transcript_note": "视频的韩语自动字幕按段落整理的原文。自动字幕可能有误听，请与正文对照阅读。",
        "footer_left": "原视频：<a href='https://youtu.be/nDz-gbIchSA' target='_blank' rel='noopener'>애드(ED)</a><br>拆解：rea-video · 整理：dogebi",
        "footer_right": "数值引用自视频画面，未经独立验证。<br>2026.12.18 · 快照",
    },
    "ja": {
        "lang": "ja", "name": "日本語", "home": "../", "prefix": "../",
        "title": "ED「내 한계를 끝없이 확장함」— 4 分 22 秒の動画解剖",
        "desc": "ED の 4 分 22 秒韓国語トーキングヘッド動画をショット別に解剖：99% の自動化対 1% の限界拡張、AI は増幅器、面積グラフ、Dr. Plants の「しかし」リズムとジャイアント効果。",
        "topbar": "動画解剖ノート / 2026.12.18",
        "kicker": "動画解剖 · AI 活用法 · トーキングヘッド",
        "h1": "自動化ではなく、<br>AI で自分の<br><em>限界を広げる</em>",
        "lede": "애드(ED) が 2026 年 12 月 17 日に公開した 4 分 22 秒の動画です。「AI 時代は自分の限界を広げなければならない」という主張から始まり、99% の AI の使い方（自動化・アシスタント）と 1% の使い方（知識の限界拡張）を分け、<b>レベル × 仕事の数</b>の「面積」グラフ、先を行く人の作品を模倣しながら AI と一緒に分析する手順、Dr. Plants 事例の「しかし」のリズムと「ジャイアント効果」を順に見せます。",
        "meta": [
            ("元動画", "애드(ED)<br>「내 한계를 끝없이 확장함」（自分の限界を絶えず広げる）"),
            ("公開", "2026.12.17 · 55,548 回視聴（取得時点）"),
            ("動画", "4:22（261.5 秒）· 1920×1080 30fps · 16:9"),
            ("画面チャプター", "CHAPTER 1「1%」（0:31）· CHAPTER 2「수준을 올리는 방법」（1:40）"),
        ],
        "toc": ["ひと目で", "99% の方法：自動化とアシスタント", "AI は増幅器", "面積グラフ：レベル × 仕事", "レベルを上げる方法", "事例：Dr. Plants の「しかし」", "ジャイアント効果", "まとめ", "制作方法・出典・原文"],
        "kpis": [("4:22", "尺（261.5 秒）"), ("99% vs 1%", "自動化 vs 限界の拡張"), ("1 → 100 · 10 → 1,000", "面積グラフ（レベル × 仕事 100）"), ("23.7 秒", "「しかし」平均間隔（動画の主張は 30 秒）")],
        "s1_title": "ひと目で",
        "s1_p": [
            "動画の主張はこうです。「どの時代でも成功した人には共通点が一つある。99% と反対の方向へ行ったのだ。ウォーレン・バフェットの言葉のように、他人が貪欲なとき恐れ、他人が恐れるとき貪欲になれ。これは AI 時代にも当てはまると思う。大きな成果を出すには、99% とは違う形で AI を使う必要がある。今日は 1% が AI をどう使うか、そして自分がその 1% をどううまくやるかの二点を話したい。」",
            "構成は二章です。<b>CHAPTER 1「1%」</b>では 99% の使い方（自動化・アシスタント）の限界、「増幅器」の比喩、そして「面積」グラフを示します。<b>CHAPTER 2「수준을 올리는 방법」（レベルを上げる方法）</b>では、先を行く人を選び、近い品質で模倣し、<b>AI と一緒に分析</b>して本質を抜き出す手順と、Dr. Plants 事例の「しかし」リズム・「ジャイアント効果」を説明します。",
        ],
        "s1_claims_title": "動画の主張 · 本ページでの扱い",
        "s1_claims": table(
            ["主張", "動画内の根拠", "本ページの扱い"],
            [["99% と反対へ行く", "0:00–0:14 オープニング（ウォーレン・バフェットの言葉）", "ナレーションを引用"],
             ["99% は自動化とアシスタント", "0:36–0:43 n8n/Gmail ワークフローカード・受信箱 128 モック", "画面を引用"],
             ["AI は増幅器——知識レベルが結果を決める", "0:43–0:52 ナレーション", "ナレーションを引用"],
             ["レベル 1 → 100 件、レベル 10 → 10 点の 100 件", "1:12–1:28 面積グラフ（縦：私のレベル、横：100 件）", "引用し SVG で再作成"],
             ["レベル 5 以下はほぼ 0", "1:23–1:26「誰でも仕事を量産できる」", "ナレーションを引用"],
             ["先を行く人を選び、模倣し、AI と分析", "1:42–2:21「私 → 先を行く人」の水平軸カード", "ナレーションと画面を引用"],
             ["Dr. Plants：「しかし」が 30 秒に 1 回", "2:21–2:45 チャンネルカード（12 本・6.04M）+ 字幕リストカード", "カードの 8 区間は平均 23.7 秒（11–39 秒）"],
             ["ジャイアント効果＝冒頭 30 秒にハイライト直前", "2:48–3:19 ゲーム画面 3 パネル・冒頭 30 秒/ハイライトのバー", "ナレーションと画面を引用"],
             ["自分の動画にも適用し 2 つのチップをモザイク", "0:36–1:40 チップ 2 がぼかされて 1:40 以降に公開", "画面で観察"]]
        ),
        "s2_title": "99% の方法：自動化とアシスタント",
        "s2_p": [
            "CHAPTER 1 は 99% の使い方から始まります。「99% の人は AI で自動化し、アシスタントを使ってメールをチェックする。もちろんそれが悪いとは言わない。ただ、ほとんどの人はこう使っているということだ。」",
            "画面には n8n 風の <b>Gmail Trigger → Filter Service → Extract/Xml/Email → Draft Reply</b> ワークフローカードと、<b>受信箱 128</b> モック（会議変更・返信・週報などの架空の件名）が出ます。強調点は「初めて聞いたときは『そうだ、その通り』とうなずくのに、いざ AI を使うときは自動化とアシスタントにメールをチェックさせるくらいしかしない」という点です。",
        ],
        "s2_fig1_cap": "<b>0:37</b> 自動化ワークフローカード — Gmail Trigger・Filter Service・Extract/Xml/Email・Draft Reply。左上の 2 番目のチップはぼかし（モザイク）状態です。",
        "s2_fig2_cap": "<b>0:42</b> 受信箱 128 モックとワークフローカード — 件名は例です。",
        "s3_title": "AI は増幅器：ドメイン知識が天井",
        "s3_p": [
            "中心の一文は「<b>AI は増幅器に近い</b>」。ドメイン知識のレベルが低ければ、AI もその低い品質の自動化しかできません。増幅器は入力を増幅するだけで、入力にないものは作りません。",
            "だからやるべきは単純な自動化ではなく<b>自分の知識を広げること</b>。続く「面積」グラフがその理由を数字で示します。",
        ],
        "s4_title": "面積グラフ：レベル × 100 件の仕事",
        "s4_p": [
            "「ある分析者の方からヒントをもらったグラフがある」と言って、黒い画面に横軸 <b>仕事 100 件</b>、縦軸 <b>私のレベル</b>（1–10）のグラフを描きます。「レベルが 1 なら仕事が 100 件出る。レベルが 10 なら、<b>10 点のものが 100 件</b>出る。」",
            "さらに問題は続きます。「今や誰でも仕事を量産できる。だから<b>5 以下はほぼ 0 と同じ</b>だ、私はそう見ている。」グラフではレベル 5 に点線が引かれ、1–5 が『誰でも』の領域であることを示します。結論は「自動化にしがみつくのではなく、自分の趣味・美意識・レベルにこだわるべきだ。自動化は後でいつでもできる」。",
        ],
        "s4_diag_cap": "動画の面積グラフを描き直した図 — 横軸 100 件、縦軸 私のレベル。レベル 10 の面積（10×100）はレベル 1（1×100）の 10 倍で、点線がレベル 5 以下を『誰でも』領域として示します。",
        "s4_diag_aria": "面積グラフ：横軸 100 件の仕事、縦軸 私のレベル 1・5・10。レベル 10 の長方形の面積はレベル 1 の 10 倍、レベル 5 の点線は 5 以下がほぼゼロであることを示す",
        "area_sub": "面積 = 私のレベル × 仕事の数",
        "area_y": "私のレベル", "area_x": "仕事 100 件",
        "area_big": "レベル 10 → 10 点を 100 件", "area_small": "レベル 1 → 1 点を 100 件",
        "area_zero": "5 以下 ≈ 0（誰でも量産できる）",
        "area_note": "1:12–1:28 のグラフを再作成 · 数値はナレーションからの引用",
        "s4_fig1_cap": "<b>1:16</b> レベル 10 のグラフ — 黄色の面積（10×100 件）と下の明るい帯（レベル 1）。",
        "s4_fig2_cap": "<b>1:24</b> レベル 5 の点線 —「今や誰でも仕事を量産できる。」",
        "s5_title": "CHAPTER 2：レベルを上げる方法",
        "s5_p": [
            "「ではこのレベルはどう上げるのか」。方法は 4 段階です。① 自分より先を行く人の動画やプロダクトを一つ選ぶ。② できるだけ近い品質で<b>模倣してみる</b>。③ 大事なのは AI に「やって」と言うのではなく<b>AI と一緒に分析する</b>こと——「あの人の絵はなぜ自分のより美意識が高いのか？サービスはなぜ滑らかなのか？動画はなぜ没入感があるのか？」④ 外殻ではなく、差を生む<b>本質的な要素（エキス）</b>を全部抜き出して吸収する。",
            "「こうして AI を使えば、自分よりずっと先を行く人のノウハウを全部抜き出せる。吸収してから自動化しても遅くない。」AlphaGo のようにリーマン予想は解けないが、自分の分野で一番うまい人の模倣レベルまでは行ける、と述べます。",
        ],
        "s5_diag_cap": "レベルアップの経路を描き直した図 — レベル軸上の「私」と「先を行く人」、その下に 4 段階（選ぶ → 模倣 → AI と分析 → エキス吸収）。",
        "s5_diag_aria": "レベルアップ 4 段階の図：レベル軸の私から先を行く人まで、選ぶ・模倣・AI と分析・エキス吸収",
        "path_sub": "レベル軸 · 私 → 先を行く人",
        "path_me": "私", "path_ahead": "先を行く人", "path_axis": "レベル",
        "path_steps": [["選ぶ", "先を行く人の動画・プロダクトを一つ"], ["模倣", "近い品質で自分で作る"], ["AI と分析", "美意識・滑らかさ・没入感の差"], ["エキス吸収", "外殻ではなく本質"]],
        "path_note": "1:44–2:21 のナレーションと「私 → 先を行く人」カードを図に整理",
        "s5_fig1_cap": "<b>1:46</b> 「私」から「先を行く人」へ引いたレベル軸カード。",
        "s5_fig2_cap": "<b>1:52</b> 先を行く人が黄色い点で示され、「次にそれを模倣してみる」。",
        "s6_title": "事例：Dr. Plants — 「しかし」が 30 秒ごと",
        "s6_p": [
            "例に挙げるチャンネルは <b>Dr. Plants</b>（@DrPlants · 登録者 6.04M · 動画 12 本）——「12 本の動画で 600 万登録者を作った」チャンネルです。AI でこのストーリーテリングを分析すると面白い点が出てきて、動画はそのうち二つを挙げます。",
            "一つ目は、<b>「しかし（But）」が 30 秒に 1 回ほど出る</b>こと。画面の字幕リストカード（Dr. Plants · Raising 10,000 Bees (in my home)）には 0:05・0:34・1:13・1:24・1:48・2:04・2:30・2:51 に「But」が入っています。A が起きた。しかし B が起きた。B が起きた、しかし C が起きたら？ と反転を続けるという説明です。",
        ],
        "s6_diag_cap": "動画の But リストを時間軸に描き直した図 — 8 区間は 29・39・11・24・16・26・21 秒で平均約 23.7 秒。動画は「30 秒に 1 回」と言いますが、カード上の実際の間隔は 11–39 秒です。",
        "s6_diag_aria": "しかしタイムライン：0:05、0:34、1:13、1:24、1:48、2:04、2:30、2:51 に BUT、平均間隔 23.7 秒",
        "but_sub": "Dr. Plants · Raising 10,000 Bees — 2:51 に 8 つの 'But'",
        "but_note": "動画の主張：30 秒に 1 回 · 示された 8 区間の平均 23.7 秒（11–39 秒）",
        "s6_tbl": table(["タイムコード", "画面の字幕（But を太字）"],
            [["0:05", "in my home. <b>But</b> becoming a hive means fighting fear,"],
             ["0:34", "<b>But</b> there's a catch. They all look the same."],
             ["1:13", "<b>But</b> my journey as a beekeeper has only just begun."],
             ["1:24", "<b>But</b> when I brought them home, I knew they would not be safe for long."],
             ["1:48", "<b>But</b> to move the bees in, I have to wait for nightfall."],
             ["2:04", "<b>But</b> they were extremely defensive."],
             ["2:30", "<b>But</b> this caused them to panic."],
             ["2:51", "Oh, hello. <b>But</b> a few began fanning their wings."]]),
        "s6_fig1_cap": "<b>2:25</b> Dr. Plants チャンネルカード — @DrPlants · 登録者 6.04M · 動画 12 本。",
        "s6_fig2_cap": "<b>2:32</b> 字幕リストカード — “Dr. Plants · Raising 10,000 Bees (in my home)”、8 つのタイムコードの But。",
        "s7_title": "ジャイアント効果：冒頭 30 秒で結末の直前を見せる",
        "s7_p": [
            "二つ目は<b>冒頭 30 秒に結末を予測させる場面</b>が出ること。「格好をつけた言い方をすれば<b>ジャイアント効果</b>」。最初の場面で<b>ハイライトの直前まで</b>を見せる技法です。ゲーム動画ならボス部屋に入る寸前までをイントロに出し、ボスは全体ではなくシルエットだけ少し見せます。視聴者は「このボスはどんな姿なのか？どう戦うのか？」と気になり、ボスが出るまで見続けます。",
            "作者は「自分もこのジャイアント効果を使って、右上のこの二つのチップをこうモザイクにした」と言います。実際に 0:36–1:40 のあいだ左上の<b>2 番目のチップはぼかされ</b>、CHAPTER 2 が出る 1:40 以降に「2 수준을 올리는 방법」が現れます。",
        ],
        "s7_fig1_cap": "<b>2:45</b> 冒頭 30 秒のバー — 動画の 0–30 秒区間が黄色い枠で示されます。",
        "s7_fig2_cap": "<b>2:59</b> ジャイアント効果の 3 パネル — ELDEN RING のボス部屋直前の画面を「冒頭 30 秒」と「ハイライト」の位置に置いたタイムライン。",
        "s7_note": "3:19–3:36 で作者はこの手法を自身の動画のチャプターチップ（右上の二つ）にモザイクで適用したと語ります。フレーム左上で 2 番目のチップがぼけているのがその痕跡です。",
        "s8_title": "まとめ：自動化は後で",
        "s8_p": [
            "3:59–4:20 の締め：「99% が AI で自動化してメールを整理しているとき、私たちは自分の知識の限界を広げなければならない。方法は単純だ。自分よりうまい人を目標にし、その人のエキスとノウハウを全部引き出して吸収する。一番うまい人のレベルになったら、それから自動化すればいい。」",
        ],
        "s8_tbl": table(["", "99% の使い方", "1% の使い方（動画の主張）"],
            [["すること", "自動化、アシスタント（メール整理）", "自分の知識の限界を広げる"],
             ["AI の役割", "仕事を代行", "増幅器——レベルに応じて結果を拡大"],
             ["目標", "楽になること", "レベル × 仕事の面積を広げる"],
             ["順序", "まず自動化", "模倣 → AI と分析 → 吸収 → 後で自動化"]]),
        "s9_title": "制作方法・出典・原文",
        "s9_p": [
            "1920×1080 の横長トーキングヘッドです。話者は中央または右下に座り、左や側面にカード（自動化ワークフロー、受信箱、グラフ、チャンネルカード、字幕リスト、ゲーム画面）が付きます。下に黒い字幕バー、左上にチャプターチップ（1 1% · 2 수준을 올리는 방법）が固定されます。冒頭と中盤に黒背景の <b>CHAPTER 1「1%」</b>（0:31）・<b>CHAPTER 2「수준을 올리는 방법」</b>（1:40）カードが入ります。",
            "YouTube の説明欄・タグ・公開チャプターは空です。本ページのチャプター区分は画面の CHAPTER カードとチップに基づきます。",
        ],
        "s9_metrics_title": "rea-video の自動分解結果",
        "s9_metrics": table(["項目", "値"],
            [["尺 · 解像度 · fps", "261.5 秒 · 1920×1080 · 30fps（16:9）"],
             ["ショット数", "14"],
             ["制作方法の自動推定", "CG/3D 60% · コード/テンプレート 39% · AI 映像 2% — 信頼度 0.428（画素統計のみ、VLM 未使用）"],
             ["検出したオーバーレイ", "字幕 · タイトル · テキストラベル · 静的グラフィック"],
             ["音声", "ラウドネス -18.0 dBFS · ピーク 0.0 dBFS · 音声 45% の区間（ピッチ約 160.9Hz）· 持続的な音楽なし · SFX 候補 111 件（すべて未確定）"],
             ["画面チャプター", "CHAPTER 1「1%」 0:31 · CHAPTER 2「수준을 올리는 방법」 1:40"]]),
        "s9_note": "<b>自動分類は参考値です。</b>実際は実写トーキングヘッド + モーショングラフィックカード + スクリーンショット（チャンネル・字幕・ゲーム画面）ですが、画素統計の分類器は話者を CG/3D・AI 映像と判定しました（信頼度 0.428）。",
        "s9_sources": [
            "元動画：<a href='https://youtu.be/nDz-gbIchSA' target='_blank' rel='noopener'>https://youtu.be/nDz-gbIchSA</a> — 애드(ED)「내 한계를 끝없이 확장함」、2026.12.17 公開、4:22。",
            "動画内の事例：Dr. Plants（@DrPlants）チャンネル——画面カードで登録者 6.04M・動画 12 本、字幕カードのタイトル “Raising 10,000 Bees (in my home)”。ゲーム画面は ELDEN RING。冒頭の投資格言はウォーレン・バフェットの言葉として紹介されます。",
            "本ページは学習目的の非公式な解剖で、ED・Dr. Plants・FromSoftware とは関係ありません。数値・引用は動画の発話と画面からの転記で、独自検証はしていません。",
            "フレームは元動画から切り出し、下部の字幕バーを除いた引用画像です。元の mp4 は本サイトでホストしていません。権利者の要請があればフレームを削除します。",
        ],
        "transcript_title": "原文字幕（韓国語）",
        "transcript_note": "動画の韓国語自動字幕を段落に分けた原文です。自動字幕は誤認識があるため、本文と照らして読んでください。",
        "footer_left": "元動画：<a href='https://youtu.be/nDz-gbIchSA' target='_blank' rel='noopener'>애드(ED)</a><br>解剖：rea-video · 整理：dogebi",
        "footer_right": "数値は動画の画面表示を引用したもので、独自検証はしていません。<br>2026.12.18 · スナップショット",
    },
}


CAPS = {
    "ko": {
        "ch1_cap": "<b>0:31</b> CHAPTER 1 「1%」 — 검은 바탕 타이틀 카드.",
        "ch2_cap": "<b>1:40</b> CHAPTER 2 「수준을 올리는 방법」 — 두 번째 챕터 타이틀 카드.",
    },
    "en": {
        "ch1_cap": "<b>0:31</b> CHAPTER 1 “1%” — black title card.",
        "ch2_cap": "<b>1:40</b> CHAPTER 2 “How to raise your level” — the second chapter title card.",
    },
    "zh": {
        "ch1_cap": "<b>0:31</b> CHAPTER 1「1%」——黑底标题卡。",
        "ch2_cap": "<b>1:40</b> CHAPTER 2「수준을 올리는 방법」——第二章标题卡。",
    },
    "ja": {
        "ch1_cap": "<b>0:31</b> CHAPTER 1「1%」— 黒背景のタイトルカード。",
        "ch2_cap": "<b>1:40</b> CHAPTER 2「수준을 올리는 방법」— 第二章タイトルカード。",
    },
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
</section>'''

    s2 = f'''<section id="s2">
<p class="kicker">02</p>
<h2>{esc(d["s2_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s2_p"])}
{figure(prefix, "chapter1.jpg", 1920, 915, "CHAPTER 1 title card: 1%", CAPS[code]["ch1_cap"])}
{figure(prefix, "automation.jpg", 1920, 915, "Automation workflow card: Gmail Trigger, Filter Service, Extract/Xml/Email, Draft Reply", d["s2_fig1_cap"])}
{figure(prefix, "inbox.jpg", 1920, 915, "Inbox 128 mock beside the workflow card", d["s2_fig2_cap"])}
</section>'''

    s3 = f'''<section id="s3">
<p class="kicker">03</p>
<h2>{esc(d["s3_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s3_p"])}
</section>'''

    s4 = f'''<section id="s4">
<p class="kicker">04</p>
<h2>{esc(d["s4_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s4_p"])}
<div class="chartwrap">{area_svg(d, d["s4_diag_aria"])}<p class="chartcap">{esc(d["s4_diag_cap"])}</p></div>
{figure(prefix, "graph-level.jpg", 1920, 915, "Level-10 area graph with a yellow area of 10 x 100 jobs", d["s4_fig1_cap"])}
{figure(prefix, "graph-dash.jpg", 1920, 915, "Area graph with a dashed line at level 5", d["s4_fig2_cap"])}
</section>'''

    s5 = f'''<section id="s5">
<p class="kicker">05</p>
<h2>{esc(d["s5_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s5_p"])}
{figure(prefix, "chapter2.jpg", 1920, 915, "CHAPTER 2 title card: how to raise your level", CAPS[code]["ch2_cap"])}
<div class="chartwrap">{path_svg(d, d["s5_diag_aria"])}<p class="chartcap">{esc(d["s5_diag_cap"])}</p></div>
{figure(prefix, "ahead-line.jpg", 1920, 915, "Horizontal level axis from me to someone ahead", d["s5_fig1_cap"])}
</section>'''

    s6 = f'''<section id="s6">
<p class="kicker">06</p>
<h2>{esc(d["s6_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s6_p"])}
<div class="chartwrap">{but_svg(d, d["s6_diag_aria"])}<p class="chartcap">{esc(d["s6_diag_cap"])}</p></div>
{figure(prefix, "drplants.jpg", 1920, 915, "Dr. Plants channel card: @DrPlants, 6.04M subscribers, 12 videos", d["s6_fig1_cap"])}
{d["s6_tbl"]}
{figure(prefix, "but-list.jpg", 1920, 915, "Caption list card for Dr. Plants Raising 10,000 Bees with eight timecoded But cues", d["s6_fig2_cap"])}
</section>'''

    s7 = f'''<section id="s7">
<p class="kicker">07</p>
<h2>{esc(d["s7_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s7_p"])}
{figure(prefix, "giant-30s.jpg", 1920, 915, "First 30 seconds bar highlighted on a timeline", d["s7_fig1_cap"])}
{figure(prefix, "giant-panels.jpg", 1920, 915, "Giant effect: ELDEN RING frames placed at first 30s and highlight on a timeline", d["s7_fig2_cap"])}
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
