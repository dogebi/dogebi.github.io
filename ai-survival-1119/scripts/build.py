#!/usr/bin/env python3
"""Build the 4-language teardown site for https://youtu.be/dqYtK7EXJyY.
Paper editorial sheet (yt-video-teardown-site v1.7 default): all visuals inline SVG, no photos."""
import html
import pathlib
import re

BASE = pathlib.Path(__file__).resolve().parent.parent
DATE = "2026.12.18"
SLUG = "ai-survival-1119"
VIDEO_ID = "dqYtK7EXJyY"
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


def pyramid_svg(d, aria):
    W, H = 920, 470
    cx, top, bot, half = 292, 44, 350, 196
    parts = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}" xmlns="http://www.w3.org/2000/svg">']
    parts.append(f'<text x="10" y="24" font-family="{MONO}" font-size="12.5" fill="var(--ink-3)">{esc(d["pyr_sub"])}</text>')
    bh = (bot - top) / 4.0
    for i in range(4):
        tt, tb = top + i * bh, top + (i + 1) * bh
        hwt = (tt - top) / (bot - top) * half
        hwb = (tb - top) / (bot - top) * half
        fill = "var(--accent)" if i == 3 else "var(--paper-2)"
        op = "0.55" if i == 3 else "1"
        parts.append(f'<polygon points="{cx-hwt:.1f},{tt:.1f} {cx+hwt:.1f},{tt:.1f} {cx+hwb:.1f},{tb:.1f} {cx-hwb:.1f},{tb:.1f}" fill="{fill}" opacity="{op}" stroke="var(--rule)" stroke-width="1.5"/>')
        # tier label with leader
        ly = tt + bh / 2 + 5
        parts.append(f'<line x1="{cx+hwb:.1f}" y1="{ly:.1f}" x2="520" y2="{ly:.1f}" stroke="var(--ink-3)" stroke-width="1.1"/>')
        parts.append(f'<circle cx="{cx+hwb:.1f}" cy="{ly:.1f}" r="3.2" fill="{"var(--accent)" if i == 3 else "var(--ink-3)"}"/>')
        parts.append(f'<text x="532" y="{ly:.1f}" font-family="{SANS}" font-size="17" font-weight="700" fill="var(--ink)">{esc(d["pyr_labels"][i])}</text>')
        parts.append(f'<text x="532" y="{ly+21:.1f}" font-family="{SANS}" font-size="12.5" fill="var(--ink-3)">{esc(d["pyr_subs"][i])}</text>')
    # dots inside tier 4
    y = top + 3 * bh + 14
    for row in range(3):
        hwrow = ((y + row * 18 - top) / (bot - top)) * half - 30
        kmax = int(hwrow // 22)
        for k in range(-kmax, kmax + 1):
            parts.append(f'<circle cx="{cx + k * 22:.1f}" cy="{y + row * 18:.1f}" r="2.6" fill="var(--ink)" opacity="0.55"/>')
    parts.append(f'<text x="10" y="{H-16}" font-family="{SANS}" font-size="12.5" fill="var(--ink-2)">{esc(d["pyr_note"])}</text>')
    parts.append('</svg>')
    return ''.join(parts)


def name_svg(d, aria):
    W, H = 920, 236
    parts = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}" xmlns="http://www.w3.org/2000/svg">']
    parts.append(f'<text x="10" y="24" font-family="{MONO}" font-size="12.5" fill="var(--ink-3)">{esc(d["name_sub"])}</text>')
    # left box
    parts.append('<rect x="40" y="52" width="360" height="92" rx="8" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="1.5"/>')
    parts.append(f'<text x="70" y="86" font-family="{SANS}" font-size="13" fill="var(--ink-3)">{esc(d["name_l1"])}</text>')
    parts.append(f'<text x="70" y="120" font-family="{SANS}" font-size="25" font-weight="700" fill="var(--ink)" opacity="0.55">{esc(d["name_l2"])}</text>')
    parts.append('<path d="M352 66 l24 28 M376 66 l-24 28" stroke="var(--accent-2)" stroke-width="4" stroke-linecap="round"/>')
    # arrow
    parts.append('<path d="M420 98 h48" stroke="var(--ink-3)" stroke-width="2"/>')
    parts.append('<path d="M476 98 l-10 -5 v10 z" fill="var(--ink-3)"/>')
    # right box
    parts.append('<rect x="496" y="52" width="384" height="92" rx="8" fill="var(--card)" stroke="var(--accent)" stroke-width="2"/>')
    parts.append(f'<text x="526" y="86" font-family="{SANS}" font-size="13" fill="var(--accent)">{esc(d["name_r1"])}</text>')
    parts.append(f'<text x="526" y="120" font-family="{SANS}" font-size="25" font-weight="700" fill="var(--accent)">{esc(d["name_r2"])}</text>')
    parts.append('<circle cx="846" cy="112" r="12" fill="none" stroke="var(--accent)" stroke-width="3.5"/>')
    parts.append(f'<text x="{W/2}" y="{H-22}" text-anchor="middle" font-family="{SANS}" font-size="13" fill="var(--ink-2)">{esc(d["name_note"])}</text>')
    parts.append('</svg>')
    return ''.join(parts)


def narrow_svg(d, aria):
    W, H = 920, 430
    parts = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}" xmlns="http://www.w3.org/2000/svg">']
    parts.append(f'<text x="10" y="24" font-family="{MONO}" font-size="12.5" fill="var(--ink-3)">{esc(d["nar_sub"])}</text>')
    parts.append(f'<text x="170" y="50" font-family="{MONO}" font-size="11.5" fill="var(--ink-3)">{esc(d["nar_wide"])}</text>')
    parts.append(f'<text x="580" y="50" font-family="{MONO}" font-size="11.5" fill="var(--accent)">{esc(d["nar_narrow"])}</text>')
    rows = d["nar_rows"]
    for i, (field, wide, narrow, note) in enumerate(rows):
        y = 66 + i * 108
        parts.append(f'<text x="10" y="{y+34}" font-family="{SANS}" font-size="17" font-weight="700" fill="var(--ink)">{esc(field)}</text>')
        parts.append(f'<rect x="170" y="{y+8}" width="330" height="46" rx="8" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="1.4"/>')
        parts.append(f'<text x="188" y="{y+37}" font-family="{SANS}" font-size="17" fill="var(--ink-2)">{esc(wide)}</text>')
        parts.append(f'<path d="M472 {y+24} l10 7 m0 -14 l-10 7 M478 {y+17} l10 14 M488 {y+17} l-10 14" stroke="none"/>')
        parts.append(f'<text x="480" y="{y+38}" font-family="{SANS}" font-size="22" font-weight="700" fill="var(--accent-2)">✗</text>')
        parts.append(f'<path d="M514 {y+30} h34" stroke="var(--ink-3)" stroke-width="1.8"/>')
        parts.append(f'<path d="M556 {y+30} l-9 -5 v10 z" fill="var(--ink-3)"/>')
        parts.append(f'<rect x="568" y="{y+6}" width="300" height="50" rx="8" fill="var(--accent)" opacity="0.16"/>')
        parts.append(f'<rect x="568" y="{y+6}" width="300" height="50" rx="8" fill="none" stroke="var(--accent)" stroke-width="2"/>')
        parts.append(f'<text x="586" y="{y+37}" font-family="{SANS}" font-size="18" font-weight="700" fill="var(--accent)">{esc(narrow)} ○</text>')
        parts.append(f'<text x="170" y="{y+78}" font-family="{SANS}" font-size="12.5" fill="var(--ink-3)">{esc(note)}</text>')
    parts.append(f'<text x="10" y="{H-14}" font-family="{SANS}" font-size="12.5" fill="var(--ink-2)">{esc(d["nar_note"])}</text>')
    parts.append('</svg>')
    return ''.join(parts)


def persona_svg(d, aria):
    W, H = 920, 330
    parts = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}" xmlns="http://www.w3.org/2000/svg">']
    parts.append(f'<text x="10" y="24" font-family="{MONO}" font-size="12.5" fill="var(--ink-3)">{esc(d["per_sub"])}</text>')
    # cube "me"
    parts.append('<rect x="30" y="128" width="92" height="92" rx="10" fill="var(--accent)"/>')
    parts.append(f'<text x="76" y="188" text-anchor="middle" font-family="{SANS}" font-size="34" font-weight="700" fill="var(--paper)">{esc(d["per_me"])}</text>')
    parts.append(f'<text x="76" y="252" text-anchor="middle" font-family="{SANS}" font-size="12.5" fill="var(--ink-3)">{esc(d["per_me2"])}</text>')
    # raw thought chips
    parts.append(f'<text x="174" y="98" font-family="{SANS}" font-size="13" fill="var(--ink-3)">{esc(d["per_raw"])}</text>')
    for i in range(5):
        x = 174 + i * 62
        parts.append(f'<rect x="{x}" y="128" width="50" height="50" rx="8" fill="var(--accent-2)" opacity="0.85"/>')
        parts.append(f'<path d="M{x+20} 142 l16 11 l-16 11 z" fill="var(--paper)"/>')
    # filter plate
    parts.append('<rect x="492" y="104" width="22" height="100" rx="6" fill="var(--ink-3)" opacity="0.55"/>')
    parts.append(f'<text x="503" y="88" text-anchor="middle" font-family="{SANS}" font-size="13" font-weight="700" fill="var(--ink-2)">{esc(d["per_filter"])}</text>')
    parts.append(f'<text x="503" y="232" text-anchor="middle" font-family="{SANS}" font-size="11.5" fill="var(--ink-3)">{esc(d["per_filter2"])}</text>')
    # arrow to persona
    parts.append('<path d="M526 154 h58" stroke="var(--ink-3)" stroke-width="1.8"/>')
    parts.append('<path d="M592 154 l-9 -5 v10 z" fill="var(--ink-3)"/>')
    # persona card
    parts.append('<rect x="604" y="112" width="296" height="86" rx="10" fill="var(--card)" stroke="var(--accent)" stroke-width="2"/>')
    parts.append(f'<text x="752" y="162" text-anchor="middle" font-family="{SANS}" font-size="23" font-weight="700" fill="var(--accent)">{esc(d["per_out"])}</text>')
    parts.append(f'<text x="10" y="{H-16}" font-family="{SANS}" font-size="12.5" fill="var(--ink-2)">{esc(d["per_note"])}</text>')
    parts.append('</svg>')
    return ''.join(parts)


def table(headers, rows):
    h = ''.join(f'<th scope="col">{x}</th>' for x in headers)
    body = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div class="tablewrap"><table><thead><tr>{h}</tr></thead><tbody>{body}</tbody></table></div>'


# =============================== CONTENT ====================================
CONFIG = {
    "ko": {
        "lang": "ko", "name": "한국어", "home": "../", "prefix": "../",
        "title": "애드(ED) 「AI 시대, 유일한 생존법」 — 7분 26초 해부",
        "desc": "애드(ED)의 7분 26초 영상을 장면별로 해부: 유기훈 교수 계급 4단계 피라미드, 송길영 「호명 사회」, 남대문 스카프 아저씨 21만 방문, 1등이 되는 세 가지 방법 — 필드 좁히기와 나만의 페르소나.",
        "topbar": "영상 해부 노트 / 2026.12.18",
        "kicker": "영상 해부 · 퍼스널 브랜딩 · AI 시대",
        "h1": "직업 이름은 사라진다,<br><em>내 이름 석자</em>로<br>싸워라",
        "lede": "애드(ED)가 2026년 11월 19일 올린 7분 26초 영상입니다. 미래 보고서의 <b>계급 4단계 피라미드</b>(플랫폼 지배자 · 플랫폼 스타 · AI · 일반 시민)와 「호명 사회」를 근거로 “더 이상 직업 이름의 메리트가 없고 내 이름 석자로 싸워야 한다”고 말한 뒤, 퍼스널 브랜딩을 위한 <b>1등이 되는 세 가지 방법</b>을 제시합니다.",
        "meta": [
            ("원본", "애드(ED)<br>「AI 시대, 유일한 생존법」"),
            ("공개", "2026.11.19 · 조회 62,918 (캡처 시점)"),
            ("영상", "7:26 (446.1초) · 1920×1080 30fps · 가로 16:9"),
            ("화면 칩 목차", "1 정해놓은 필드에서 1등 (2:56~) · 2 필드를 좁히는 거 (3:20~) · 3 나만의 페르소나 (4:56~)"),
        ],
        "toc": ["한눈에", "계급 4단계 피라미드", "호명 사회: 직급이 아니라 이름", "브랜드의 포텐셜: 남대문 스카프", "퍼스널 브랜딩과 1등 세 가지 방법", "방법 2 — 필드를 좁혀라", "방법 3 — 나만의 페르소나", "애드의 사례", "정리", "제작 방식·출처·원문 자막"],
        "kpis": [("7:26", "영상 길이 (446.1초)"), ("4단계", "계급 피라미드 (유기훈 교수 보고서)"), ("21만 명", "남대문 스카프 아저씨 온라인 매장 방문자 수"), ("3가지", "1등이 되는 방법 — 필드 1등 · 필드 좁히기 · 페르소나")],
        "s1_title": "한눈에",
        "s1_p": [
            "영상의 출발점은 “앞으로 AI 시대에는 <b>퍼스널 브랜딩</b>이 가장 중요해질 것”이라는 확신입니다. 근거로 미래 관련 책과 보고서들이 모두 퍼스널 브랜딩을 가르치고 있다는 점을 들며, 유기훈 교수의 미래 보고서에서 말하는 <b>계급 4단계</b>와 송길영 작가의 「호명 사회」를 소개합니다.",
            "이 두 자료를 한 문장으로 정리하면 “<b>더 이상 직업 이름의 메리트는 없어지고 내 이름 석자로 싸워야 된다</b>”는 것입니다. 이어서 퍼스널 브랜딩을 “<b>사람들의 기억 속에 내 이름을 남기는 것</b>”으로 정의하고, 1등이 되는 세 가지 방법 — 이미 정해진 필드의 1등, 필드를 좁히는 것, 나만의 페르소나 — 을 설명합니다.",
        ],
        "s1_claims_title": "영상이 주장하는 것 · 확인 방법",
        "s1_claims": table(
            ["주장", "영상에서 확인되는 근거", "이 페이지의 태도"],
            [["AI 시대엔 퍼스널 브랜딩이 가장 중요", "0:00–0:14 나레이션 (미래 보고서·책 소개)", "나레이션 인용"],
             ["계급은 4단계로 나뉜다", "0:14–0:56 2050 미래사회보고서 카드와 피라미드 슬라이드", "화면 인용 · 도식으로 재작성"],
             ["일반 시민 = 중산층·자영업자·회사원·전문직", "0:33–0:56 나레이션·피라미드 4단계 강조", "나레이션 인용"],
             ["일반 시민은 기본소득에 의존한다", "0:46–0:56 피라미드 하단 점 표시 + 나레이션", "보고서 주장 인용"],
             ["직급이 아니라 이름으로 불린다", "0:57–1:14 「호명 사회」 책 카드와 삼성의 김 과장 ✗ / 어떤 분야의 누구 ○", "화면 인용"],
             ["내 이름 석자로 싸워야 한다", "1:17–1:33 나레이션", "나레이션 인용"],
             ["남대문 스카프 아저씨: 11월 12일 매장, 방문 21만, 스카프 6장 세트 품절", "1:36–2:00 화면 카운터 “방문자수 21만 명” + 나레이션", "화면·나레이션 인용. ‘하루 매출 1억’은 스레드 주장이고 영상도 정확하지 않다고 단서"],
             ["퍼스널 브랜딩 = 기억 속에 이름을 남기기", "2:12–2:20 나레이션", "나레이션 인용"],
             ["가장 빠른 방법은 1등이 되는 것", "2:20–2:47 나레이션", "나레이션 인용"],
             ["1등이 되는 방법은 세 가지", "2:56–3:00 화면 칩 3개 (1 정해놓은 필드에서 1등 · 2 필드를 좁히는 거 · 3 나만의 페르소나)", "화면 인용"],
             ["Facebook은 하버드에서 시작했다", "3:03–3:33 미국 지도 슬라이드 — 마이스페이스 미국 전역 → 하버드 강조", "화면 인용"],
             ["캐릭터 하나 · 치과 마케팅처럼 좁힌다", "3:33–4:43 3D 그리드 슬라이드(게임/캐릭터, 마케팅/치과)", "화면 인용"],
             ["페르소나 = 사회적 필터를 걷어내고 있는 그대로", "4:55–5:50 3D ‘나·사회적 필터·나만의 페르소나’ 슬라이드", "화면 인용"],
             ["‘쉽고 빠르게’ 혐오·AI 자동화 트라우마는 본인 경험", "6:00–6:55 나레이션", "본인 경험담으로 표시"]]
        ),
        "s2_title": "계급 4단계 피라미드",
        "s2_p": [
            "“유기훈 교수님의 미래 보고서를 보면 이 미래에는 계급이 4단계로 나뉜다고 말을 해요.” 1단계는 <b>플랫폼 지배자</b> — 플랫폼과 기술을 소유한 극소수 기업으로 피라미드 맨 꼭대기입니다. 2단계는 <b>플랫폼 스타</b> — 유튜버, 연예인처럼 강력한 개인 브랜드를 가진 사람들이 위치합니다.",
            "3단계는 인간이 아닌 <b>AI</b>, 4단계는 <b>일반 시민</b>입니다. 영상은 “일반 시민은 지금의 중산층, 자영업자, 회사원은 물론이고 전문직 종사자 대부분도 여기로 내려온다”고 말합니다. 이 계급은 노동으로 가치를 만들기 어려워져 정부나 플랫폼 기업이 주는 <b>기본 소득</b>에 기대어 살아가게 된다는 것입니다. 결론은 “내가 이 거대한 플랫폼을 소유하는 게 아니면, 결국 내가 살아남으려면 <b>개인 브랜드</b>를 만들어야 된다”입니다.",
        ],
        "s2_diag_cap": "영상의 피라미드 슬라이드를 다시 그린 도식 — 위에서부터 플랫폼 지배자 · 플랫폼 스타 · AI · 일반 시민(강조색, 점으로 채운 하단).",
        "s2_diag_aria": "계급 4단계 피라미드: 플랫폼 지배자, 플랫폼 스타, AI, 일반 시민",
        "pyr_sub": "2050 미래사회보고서(유기훈 교수) 기준 · 계급 4단계",
        "pyr_labels": ["플랫폼 지배자", "플랫폼 스타", "AI", "일반 시민"],
        "pyr_subs": ["플랫폼·기술을 소유한 극소수 기업", "유튜버·연예인 — 강력한 개인 브랜드", "인간이 아닌 AI", "중산층·자영업자·회사원·전문직 → 기본소득 의존"],
        "pyr_note": "영상 0:14–0:56 그래프를 다시 그린 도식 · 수치는 나레이션 인용",
        "s3_title": "호명 사회: 직급이 아니라 이름",
        "s3_p": [
            "송길영 작가의 「호명 사회」는 “<b>더 이상 직급이 의미가 없다</b>”고 말합니다. 예를 들어 “더 이상 삼성의 김 과장이 아니라, 어떤 분야의 누구누구라고 불린다”는 것입니다. 영상 화면에도 “삼성의 김 과장”에 ✗, “어떤 분야의 누구누구”에 ○가 붙습니다.",
            "두 자료를 한 문장으로 정리하면 “<b>더 이상 직업 이름의 메리트는 없어지고 내 이름 석자로 싸워야 된다</b>”는 것입니다. “‘내 이름 석자를 알리잖아요? 그럼 바로 이 피라미드에서 2단계로 업그레이드될 수 있다’는 거예요.”",
        ],
        "s3_diag_cap": "영상 슬라이드를 다시 그린 도식 — 왼쪽 ‘삼성의 김 과장’ ✗, 오른쪽 ‘어떤 분야의 누구누구’ ○.",
        "s3_diag_aria": "호명 사회 도식: 삼성의 김 과장은 사라지고 어떤 분야의 누구누구로 불린다",
        "name_sub": "송길영 「호명 사회」 · 영상 슬라이드 재현",
        "name_l1": "직급 · 직업 이름", "name_l2": "삼성의 김 과장",
        "name_r1": "이름으로 불린다", "name_r2": "어떤 분야의 누구누구",
        "name_note": "영상 0:57–1:14 슬라이드 재현 · 영상 화면은 삼성의 김 과장에 ✗, 어떤 분야의 누구누구에 ○",
        "s4_title": "브랜드의 포텐셜: 남대문 스카프 아저씨",
        "s4_p": [
            "영상은 극단적인 예로 <b>남대문 스카프 아저씨</b>를 듭니다. “이 분이 11월 12일에 온라인에 매장을 열었어요. 근데 그날 <b>방문자 수가 21만 명</b>이 됐다고 하더라고요.” 스카프 6장 세트는 품절됐습니다.",
            "영상은 “스레드에선 하루 매출이 뭐 1억이다 이런 소리가 있는데 <b>매출이 정확하지 않습니다</b>. 근데 확실한 건 21만 명이 방문했고 스카프 6장 세트가 품절이 됐다”고 말합니다. “내가 어떤 갖고 있던 내 브랜드를 알릴 수 있으면 그 포텐셜이 어마어마하다”는 것입니다.",
        ],
        "s4_tbl": table(["항목", "값", "영상에서의 근거"],
            [["온라인 매장 오픈", "11월 12일", "나레이션 (“11월 12일에 온라인에 매장을 열었어요”)"],
             ["그날 방문자 수", "210,000명", "화면 카운터 “방문자수 21만 명” + 나레이션"],
             ["스카프 6장 세트", "품절", "나레이션·화면"],
             ["하루 매출", "“1억” — 스레드에서 도는 말", "영상이 “매출은 정확하지 않습니다”라고 단서를 붙임"]]),
        "s5_title": "퍼스널 브랜딩과 1등 세 가지 방법",
        "s5_p": [
            "“퍼스널 브랜딩의 정의를 내려 보자면, 결국에는 <b>사람들의 기억 속에 내 이름을 남기는 것</b>이라고 생각해요.” 그러면 무엇을 해야 할까요? “가장 쉽고 빠른 방법은 <b>내가 1등이 되는 거예요. 독보적이게 되는 거죠</b>.” 올림픽이나 스포츠도 1등은 기억하지만 2등부터는 잘 기억하지 못한다는 것입니다.",
            "“그걸 1등이 되는 게 쉽냐고 생각할 수 있어요. 근데 저는 <b>모두가 1등이 될 수 있다</b>고 생각해요.” 방법은 세 가지이고, 영상에서는 화면 칩으로 1 · 2 · 3이 표시됩니다.",
        ],
        "s5_tbl": table(["방법", "영상의 설명"],
            [["1 정해놓은 필드에서 1등", "이미 사회에서 정해놓은 필드의 1등. 영상은 “너무 뻔하니까” 하고 바로 넘어갑니다."],
             ["2 필드를 좁히는 거", "내가 1등이 될 때까지 필드를 좁힙니다. 단, 무작정 뾰족하게 타겟을 잡는 게 아니라 다양하게 해보고 맞는 필드를 찾습니다."],
             ["3 나만의 페르소나", "사회적 필터를 걷어내고 내 생각을 그대로 뱉으면 그게 나만의 페르소나가 됩니다. “나보다 더 나다워질 수 있는 사람은 없다.”"]]),
        "s6_title": "방법 2 — 필드를 좁혀라",
        "s6_p": [
            "첫 번째 예는 <b>페이스북</b>입니다. 페이스북이 시작할 때는 <b>마이스페이스</b>라는 거의 똑같은 플랫폼이 미국 전역을 지배하고 있었습니다. 그래서 마크 저커버그는 미국에서 시작하는 게 아니라 <b>하버드</b>라는 작은 필드에서 시작해, 하버드 1등 → 다른 대학교 → 미국 전역으로 확장했습니다. “이 전략이 사업이나 유튜브에서 그대로 적용될 수 있다”는 것입니다.",
            "게임 유튜버라면 “내가 게임을 제일 잘해”가 아니라 “이 게임에서 <b>어떤 하나의 캐릭터</b>를 제일 잘해”로 포지셔닝합니다. 마케팅도 “마케팅을 제일 잘해”가 아니라 전문직 중에서도 <b>치과 마케팅</b>을 제일 잘해로 좁힙니다. 중요한 건 “무작정 뾰족하게 타겟을 잡는 게 아니라, 내가 실제로 다양하게 해보고 내가 제일 잘하는 그 뾰족한 필드를 찾는 것”입니다.",
        ],
        "s6_diag_cap": "영상의 ‘필드를 좁히는’ 예시를 다시 그린 도식 — 넓게 잡으면 1등이 없고(✗), 좁힌 필드에서 1등(○)이 됩니다.",
        "s6_diag_aria": "필드 좁히기 도식: Facebook은 미국 전체 대신 하버드, 게임 유튜버는 게임 전체 대신 한 캐릭터, 마케팅은 전체 대신 치과 마케팅",
        "nar_sub": "필드를 좁히는 세 가지 예 · 영상 슬라이드 재현",
        "nar_wide": "넓게 잡으면 — 1등 없음 ✗",
        "nar_narrow": "좁힌 필드 — 1등 ○",
        "nar_rows": [["Facebook", "미국 전체", "하버드", "하버드 1등 → 다른 대학 → 미국 전역"],
                     ["게임 유튜버", "게임 전체", "한 캐릭터", "이 게임의 이 캐릭터에서 1등으로 포지셔닝"],
                     ["마케팅", "마케팅 전체", "치과 마케팅", "전문직 중 치과 마케팅"]],
        "nar_note": "영상 3:03–4:43 슬라이드(미국 지도 · 3D 그리드)와 나레이션을 도식으로 정리",
        "s7_title": "방법 3 — 나만의 페르소나",
        "s7_p": [
            "페르소나는 “그냥 내가 갖고 있는 이 <b>사회적 필터를 다 걷어내고</b>, 그냥 내 raw한 생각들을 그대로 뱉어내면 그게 나만의 페르소나가 되는 거예요.” 이 세상에서 나랑 완벽하게 똑같이 경험을 한 사람은 단 한 명도 없고, “나보다 더 <b>나다워질 수 있는 사람은 없으니까</b>” 독보적이 될 수밖에 없다는 것입니다.",
            "단, “내 모든 생각을 다 내뱉어라, 이런 건 아니”라고 단서를 붙입니다. “최대한 이 필터를 얇게 하고, <b>사람들이 나를 싫어하는 걸 무서워하지 말라는 얘기</b>예요.” 영상은 이어서 본인이 하고 싶은 말을 예로 듭니다 — “돈을 쉽고 빠르게 번다는 사람들은 다 사기꾼”, “AI로 쓰레기를 자동화하지 말라”. 처음에는 워딩이 너무 센가 고민했지만 “있는 그대로의 나를 드러내자”고 뱉어버렸다는 것입니다.",
        ],
        "s7_diag_cap": "영상의 3D 슬라이드(‘나’ 큐브 · 생각 칩 · ‘사회적 필터’ 판)를 도식으로 재현. 필터는 얇게, 결과는 ‘나만의 페르소나’.",
        "s7_diag_aria": "필터 도식: 나에서 나온 생각들이 사회적 필터를 거쳐 나만의 페르소나가 된다",
        "per_sub": "사회적 필터를 얇게 · 영상 3D 슬라이드 재현",
        "per_me": "나", "per_me2": "나 자신",
        "per_raw": "내 생각들 (raw)",
        "per_filter": "사회적 필터", "per_filter2": "얇게",
        "per_out": "나만의 페르소나",
        "per_note": "영상 4:56–5:50 슬라이드와 나레이션을 도식으로 정리",
        "s8_title": "애드의 사례: 페르소나는 만들어 낸 게 아니다",
        "s8_p": [
            "영상은 “이것들은 제가 어떤 저만의 캐릭터를 만들려고 인위적으로 만들어낸 페르소나가 아니에요”라고 말합니다. 미국에서 AI 엔지니어로 오래 일하며 비전 모델을 연구했는데, 1인 사업을 하다 보니 <b>AI 자동화가 오히려 매출을 떨어뜨린</b> 경험이 생겨 AI 자동화에 대한 트라우마가 남았다는 것입니다. “AI로 쓰레기를 자동화하지 말라는 얘기도 저한테 하는 소리”라고 합니다.",
            "‘쉽고 빠르게’를 혐오하는 이유도 대가들의 팟캐스트에서 “사업은 존나 빡세다, 하루 12시간·14시간씩 갈아엎어야 된다, 그러니까 열정이 있고 좋아하는 걸 해라”는 말을 많이 들어서라고 밝힙니다. “유튜브로 돈 벌기 힘들다고 하는 사람은 저밖에 없을 거예요. 이게 약간 제 살 깎아먹는 소리거든요. 근데 그냥 제가 느끼는 걸 말을 하는 거죠. 왜냐하면 그래야 사람들이 이 애드라는 사람을 인지할 수 있으니까, 기억할 수 있으니까.”",
        ],
        "s9_title": "정리: 필터를 얇게",
        "s9_p": [
            "영상의 마무리입니다. “중요한 건 내 필터를 최대한 얇게 만들어서 <b>있는 그대로의 나를 보여 주는 것</b>이에요. 왜냐하면 나보다 더 나 다워질 수 있는 사람은 이 세상에 한 명도 없으니까.”",
        ],
        "s9_tbl": table(["단계", "영상의 요지"],
            [["진단", "계급 4단계 피라미드 — 플랫폼을 소유하지 않으면 개인 브랜드가 생존법"],
             ["명명", "「호명 사회」 — 직급·직업 이름의 메리트가 사라진다"],
             ["정의", "퍼스널 브랜딩 = 사람들의 기억 속에 내 이름을 남기기"],
             ["방법", "① 정해놓은 필드 1등 ② 필드를 좁히기 ③ 나만의 페르소나"],
             ["결론", "사회적 필터를 최대한 얇게, 있는 그대로의 나"]]),
        "s10_title": "제작 방식·출처·원문 자막",
        "s10_p": [
            "1920×1080 가로 토킹헤드입니다. 화자가 화면 가운데 또는 왼쪽에 크게 나오고, 슬라이드는 어두운 회색 질감 배경 위에 놓입니다. 주로 쓰인 그림은 ① 피라미드 슬라이드, ② 책 표지 카드(2050 미래사회보고서 · 호명 사회), ③ 픽셀 미국 지도(마이스페이스 → 하버드 강조), ④ 3D 아이소메트릭 그리드(캐릭터 하나 · 치과), ⑤ 3D ‘나 → 사회적 필터 → 페르소나’ 슬라이드입니다. 두 번째 장면(0:11–1:24)부터는 화면 오른쪽에 발표자 화상(인셋)이 고정됩니다.",
            "영상 설명란·태그·공개 챕터는 비어 있습니다. 이 페이지의 구분은 화면의 칩 스트립(1 정해놓은 필드에서 1등 → 2 필드를 좁히는 거 → 3 나만의 페르소나)과 슬라이드 전환 시점을 근거로 한 것입니다.",
        ],
        "s10_metrics_title": "rea-video 자동 분해 결과",
        "s10_metrics": table(["항목", "값"],
            [["길이 · 해상도 · fps", "446.1초 · 1920×1080 · 30fps (16:9)"],
             ["샷 수", "18개"],
             ["자동 추정 제작 방식", "CG/3D 67% · 코드/템플릿 27% · AI 영상 6% — 신뢰도 0.519 (픽셀 통계만 사용, VLM 미사용)"],
             ["검출된 오버레이", "자막 · 타이틀 · 텍스트 라벨 · 정적 그래픽"],
             ["오디오", "라우드니스 -18.2 dBFS · 피크 0.0 dBFS · 음성 52% 구간(피치 약 160.9Hz) · 지속 음악 없음 · SFX 후보 146개(모두 미확정 신호 후보)"]]),
        "s10_note": "<b>자동 분류는 참고용입니다.</b> 실제 영상은 실사 토킹헤드 + 슬라이드 그래픽인데, 픽셀 통계 기반 분류기가 발표자를 CG/3D로 읽었습니다(신뢰도 0.519). 이 페이지에는 영상 프레임을 싣지 않고, 모든 도판을 사진·인물 없이 SVG로 다시 그렸습니다(초상권).",
        "s10_sources": [
            "원본 영상: <a href='https://youtu.be/dqYtK7EXJyY' target='_blank' rel='noopener'>https://youtu.be/dqYtK7EXJyY</a> — 애드(ED) 「AI 시대, 유일한 생존법」, 2026.11.19 공개, 7:26.",
            "영상에 인용된 자료: 유기훈 교수 「2050 미래사회보고서」(화면 카드 표기 “2 0 5 0 미래사회보고서 · AI/로봇 시대를 살아가는 일하는 사람들에게”), 송길영 「호명 사회」(화면 책 표지), 남대문 스카프 아저씨 온라인 매장 사례.",
            "이 페이지는 공부 목적의 비공식 해부이며 애드(ED)·유기훈·송길영과 무관합니다. 수치·인용은 영상 발화와 화면에서 옮겼고 독립 검증하지 않았습니다.",
            "모든 시각 자료는 원본 영상의 슬라이드·그래픽을 사진이나 인물 없이 SVG로 다시 그린 것입니다. 원본 mp4는 이 사이트에 호스팅하지 않으며, 권리자의 요청이 있으면 게시를 중단하겠습니다.",
        ],
        "transcript_title": "원문 자막 (한국어)",
        "transcript_note": "영상의 한국어 자동 자막을 문단 단위로 정리한 원문입니다. 자동 자막이라 오인식이 있을 수 있으니 본문과 대조해 읽으세요.",
        "footer_left": "원본 영상: <a href='https://youtu.be/dqYtK7EXJyY' target='_blank' rel='noopener'>애드(ED)</a><br>영상 해부: rea-video · 정리: dogebi",
        "footer_right": "수치는 영상 화면 표시 인용이며 독립 검증하지 않았습니다.<br>2026.12.18 · 스냅샷",
    },
    "en": {
        "lang": "en", "name": "English", "home": "../", "prefix": "../",
        "title": "ED's “The Only Way to Survive in the AI Era” — a 7:26 video torn down",
        "desc": "Teardown of ED's 7:26 Korean talking-head video: the four-tier class pyramid, Song Gil-young's 'calling society', the Namdaemun scarf vendor's 210,000 visitors, and the three ways to become number one — narrow the field, share your persona.",
        "topbar": "Video teardown note / 2026.12.18",
        "kicker": "Video teardown · Personal branding · AI era",
        "h1": "Job titles fade.<br>Fight with<br><em>your own name</em>.",
        "lede": "A 7:26 video published by ED (애드) on 19 November 2026. Using a future report's <b>four-tier class pyramid</b> (platform rulers · platform stars · AI · ordinary citizens) and Song Gil-young's <i>Calling Society</i>, it argues that “the merit of a job title is gone and you have to fight with your own name,” then offers <b>three ways to become number one</b> for personal branding.",
        "meta": [
            ("Source", "애드(ED)<br>“AI 시대, 유일한 생존법” (The only way to survive in the AI era)"),
            ("Published", "2026.11.19 · 62,918 views (at capture)"),
            ("Video", "7:26 (446.1 s) · 1920×1080 30 fps · 16:9"),
            ("On-screen chapter chips", "1 Win a fixed field (2:56–) · 2 Narrow the field (3:20–) · 3 Your own persona (4:56–)"),
        ],
        "toc": ["At a glance", "The four-tier class pyramid", "Calling Society: names, not ranks", "Brand potential: the Namdaemun scarf vendor", "Personal branding and three ways to be #1", "Method 2 — Narrow the field", "Method 3 — Your own persona", "ED's own case", "Summary", "Production, sources, transcript"],
        "kpis": [("7:26", "Runtime (446.1 s)"), ("4 tiers", "Class pyramid (Prof. Yoo Ki-hoon's report)"), ("210,000", "Visitors to the Namdaemun scarf vendor's online store"), ("3 ways", "Be #1 in a fixed field · narrow the field · persona")],
        "s1_title": "At a glance",
        "s1_p": [
            "The video starts from the conviction that “in the AI era, <b>personal branding</b> will become the most important thing.” Every future-related book and report teaches it — he cites a <b>four-tier class</b> pyramid from Prof. Yoo Ki-hoon's future report and Song Gil-young's book <i>Calling Society</i>.",
            "In one sentence: “<b>The merit of a job title is gone, and you have to fight with your own name.</b>” He defines personal branding as “<b>leaving your name in people's memory</b>” and gives three ways to be number one — winning an already-defined field, narrowing the field, and your own persona.",
        ],
        "s1_claims_title": "What the video claims · how this page treats it",
        "s1_claims": table(
            ["Claim", "Evidence in the video", "How this page treats it"],
            [["Personal branding matters most in the AI era", "0:00–0:14 narration (future reports and books)", "Narration quote"],
             ["Society splits into four tiers", "0:14–0:56 2050 future report card + pyramid slide", "Quoted from screen; redrawn as SVG"],
             ["Ordinary citizens include the middle class, freelancers, office workers, professionals", "0:33–0:56 narration and highlighted tier 4", "Narration quote"],
             ["Ordinary citizens come to depend on basic income", "0:46–0:56 dots in the pyramid base + narration", "Quoted report claim"],
             ["People are called by name, not rank", "0:57–1:14 Calling Society book card, 'Kim manager at Samsung' ✗ / 'someone in a field' ○", "Quoted from screen"],
             ["Fight with your own name", "1:17–1:33 narration", "Narration quote"],
             ["Namdaemun scarf vendor: store on 12 Nov, 210,000 visitors, 6-scarf set sold out", "1:36–2:00 on-screen counter “방문자수 21만 명” + narration", "Screen and narration quote. The '100M won a day' figure is a Threads rumour the video itself says is unconfirmed"],
             ["Personal branding = leaving your name in memory", "2:12–2:20 narration", "Narration quote"],
             ["The fastest way is to be number one", "2:20–2:47 narration", "Narration quote"],
             ["Three ways to be number one", "2:56–3:00 three on-screen chips (fixed field · narrow the field · your own persona)", "Quoted from screen"],
             ["Facebook started at Harvard", "3:03–3:33 US map slide — MySpace nationwide → Harvard highlighted", "Quoted from screen"],
             ["Narrow to one character, dental marketing", "3:33–4:43 3D grid slides (game/character, marketing/dental)", "Quoted from screen"],
             ["Persona = removing the social filter, as you are", "4:55–5:50 3D 'me · social filter · my persona' slide", "Quoted from screen"],
             ["Hating 'easy and fast' and the AI-automation trauma are his own story", "6:00–6:55 narration", "Marked as personal experience"]]
        ),
        "s2_title": "The four-tier class pyramid",
        "s2_p": [
            "“Prof. Yoo Ki-hoon's future report says classes will split into four tiers.” Tier 1 is the <b>platform rulers</b> — the very few companies that own platforms and technology, at the top. Tier 2 is <b>platform stars</b> — YouTubers and celebrities with strong personal brands.",
            "Tier 3 is <b>AI</b>, and tier 4 is <b>ordinary citizens</b>. “Ordinary citizens include today's middle class, self-employed, office workers and most professionals.” With labour unable to create value, they end up relying on <b>basic income</b> from governments or platform companies. His conclusion: “Unless I own this giant platform, to survive I have to build a <b>personal brand</b>.”",
        ],
        "s2_diag_cap": "The video's pyramid slide redrawn — from top: platform rulers · platform stars · AI · ordinary citizens (highlighted base filled with dots).",
        "s2_diag_aria": "Four-tier class pyramid: platform rulers, platform stars, AI, ordinary citizens",
        "pyr_sub": "2050 Future Society Report (Prof. Yoo Ki-hoon) · four tiers",
        "pyr_labels": ["Platform rulers", "Platform stars", "AI", "Ordinary citizens"],
        "pyr_subs": ["The few companies that own platforms and technology", "YouTubers and celebrities — strong personal brands", "Not human — AI", "Middle class, self-employed, office workers, professionals → basic income"],
        "pyr_note": "Redrawn from the graph at 0:14–0:56 · labels quoted from the narration",
        "s3_title": "Calling Society: names, not ranks",
        "s3_p": [
            "Song Gil-young's <i>Calling Society</i> says “<b>rank no longer means anything</b>.” You are no longer “Kim, manager at Samsung” but “someone, in some field.” On screen, “Kim, manager at Samsung” gets ✗ and “somebody in a field” gets ○.",
            "One sentence for both sources: “<b>The merit of a job title is gone, and you have to fight with your own name.</b>” “If you make your three-character name known, you can move straight up to tier 2 of this pyramid.”",
        ],
        "s3_diag_cap": "The slide redrawn — left “Kim, manager at Samsung” ✗; right “someone in a field” ○.",
        "s3_diag_aria": "Calling Society diagram: Kim manager at Samsung is out, someone in a field is in",
        "name_sub": "Song Gil-young, Calling Society · slide redrawn",
        "name_l1": "Rank · job title", "name_l2": "Kim, manager at Samsung",
        "name_r1": "Called by name", "name_r2": "someone, in some field",
        "name_note": "Redrawn from 0:57–1:14 · on screen: ✗ on 'Kim manager at Samsung', ○ on 'someone in a field'",
        "s4_title": "Brand potential: the Namdaemun scarf vendor",
        "s4_p": [
            "As an extreme example he cites the <b>Namdaemun scarf vendor</b>: “He opened an online store on 12 November, and they say <b>210,000 people</b> visited that day.” The six-scarf set sold out.",
            "“Threads was saying he made 100 million won a day, but <b>the revenue figure is not accurate</b>. What is certain is 210,000 visitors and the six-scarf set selling out.” So: “If you can make a brand you already have known, the potential is enormous.”",
        ],
        "s4_tbl": table(["Item", "Value", "Source in the video"],
            [["Online store opened", "12 November", "Narration (“he opened an online store on 12 November”)"],
             ["Visitors that day", "210,000", "On-screen counter “방문자수 21만 명” + narration"],
             ["Six-scarf set", "Sold out", "Narration and screen"],
             ["Daily revenue", "“100 million won” — a Threads rumour", "The video itself says the figure is not accurate"]]),
        "s5_title": "Personal branding and the three ways to be #1",
        "s5_p": [
            "“I think personal branding is, in the end, <b>leaving my name in people's memory</b>.” Then what do you do? “The easiest, fastest way is <b>to be number one — to be unmatched</b>.” In the Olympics or in sports we remember first place, not second.",
            "“You might say that's obvious and impossible for everyone. But I think <b>anyone can be number one</b>.” There are three ways; the video shows them as chips 1 · 2 · 3.",
        ],
        "s5_tbl": table(["Method", "How the video puts it"],
            [["1 Win an already-defined field", "Be #1 in a field society has already set up. The video skips it: “it's too obvious.”"],
             ["2 Narrow the field", "Shrink the field until you are #1. Not by picking a sharp target blindly — try many things and find the niche that fits you."],
             ["3 Your own persona", "Remove the social filter and say your raw thoughts; that becomes your persona. “Nobody can be more me than me.”"]]),
        "s6_title": "Method 2 — Narrow the field",
        "s6_p": [
            "The first example is <b>Facebook</b>. When Facebook started, <b>MySpace</b> — a nearly identical platform — dominated the whole United States. So Mark Zuckerberg did not start nationwide: he started in the small field of <b>Harvard</b>, became #1 at Harvard → other universities → the whole US. “This strategy applies directly to business and YouTube.”",
            "A game YouTuber should not position as “best at games” but as “best at <b>one particular character</b> in this game.” Marketing should not be “best at marketing” but “best at <b>dental marketing</b> among professions.” The key: “Don't pick a sharp target blindly. Try many things and find the sharp field you are actually best at.”",
        ],
        "s6_diag_cap": "The video's 'narrow the field' examples redrawn — wide fields have no #1 (✗); a narrowed field has one (○).",
        "s6_diag_aria": "Narrowing diagram: Facebook starts at Harvard not the US; game YouTuber picks one character; marketer picks dental marketing",
        "nar_sub": "Three examples of narrowing the field · slide redrawn",
        "nar_wide": "Wide — no #1 ✗",
        "nar_narrow": "Narrowed field — #1 ○",
        "nar_rows": [["Facebook", "the whole US", "Harvard", "Harvard #1 → other universities → nationwide"],
                     ["Game YouTuber", "all games", "one character", "positioned as #1 with that character"],
                     ["Marketing", "all marketing", "dental marketing", "dental marketing among professions"]],
        "nar_note": "Redrawn from the 3:03–4:43 slides (US map · 3D grid) and narration",
        "s7_title": "Method 3 — Your own persona",
        "s7_p": [
            "A persona is “just <b>removing all the social filters</b> you carry and spitting out your raw thoughts as they are.” No one in the world has had exactly your experiences; “<b>no one can be more me than me</b>,” so you cannot help being unmatched.",
            "But: “I'm not saying say every thought you have. Make the filter as thin as you can, and <b>don't be afraid of people disliking you</b>.” He gives his own examples — “anyone promising easy fast money is a crook,” “don't automate trash with AI.” He worried the wording was too harsh, then decided to “show myself as I am” and said it.",
        ],
        "s7_diag_cap": "The 3D slide redrawn ('me' cube · thought chips · 'social filter' plate). Keep the filter thin → 'my own persona'.",
        "s7_diag_aria": "Filter diagram: thoughts from me pass through a social filter and become my own persona",
        "per_sub": "Keep the social filter thin · 3D slide redrawn",
        "per_me": "me", "per_me2": "the cube",
        "per_raw": "my thoughts (raw)",
        "per_filter": "social filter", "per_filter2": "thin",
        "per_out": "my own persona",
        "per_note": "Redrawn from the 4:56–5:50 slide and narration",
        "s8_title": "ED's own case: the persona was not manufactured",
        "s8_p": [
            "“These are not a persona I manufactured to build a character.” He worked for years as an AI engineer in the US researching vision models, but running a one-person business showed him that <b>AI automation actually lowered his revenue</b>, leaving a trauma about AI automation. “Don't automate trash with AI is a thing I say to myself too.”",
            "His hatred of 'easy and fast' comes from listening to veteran founders: “business is brutally hard, you grind 12–14 hours a day, so do what you love.” “I'm probably the only person teaching YouTube who says making money on YouTube is hard. It cuts against myself, but I say what I feel — because that's how people recognise and remember ED.”",
        ],
        "s9_title": "Summary: keep the filter thin",
        "s9_p": [
            "His closing line: “What matters is making your filter as thin as possible and <b>showing yourself as you are</b> — because nobody in this world can be more you than you.”",
        ],
        "s9_tbl": table(["Step", "The video's point"],
            [["Diagnosis", "Four-tier pyramid — without owning a platform, personal brand is the survival route"],
             ["Naming", "Calling Society — the merit of rank and job title is gone"],
             ["Definition", "Personal branding = leaving your name in people's memory"],
             ["Methods", "① Win a fixed field ② Narrow the field ③ Your own persona"],
             ["Conclusion", "Keep the social filter as thin as possible; be as you are"]]),
        "s10_title": "Production, sources, transcript",
        "s10_p": [
            "1920×1080 horizontal talking head. The speaker is large centre or left; slides sit on a dark grey textured background. Main graphics: ① the pyramid slide, ② book-cover cards (2050 Future Society Report · Calling Society), ③ a pixel US map (MySpace → Harvard highlighted), ④ 3D isometric grids (one character · dental), ⑤ the 3D 'me → social filter → persona' slide. From the second scene (0:11–1:24) a small presenter inset is pinned on the right.",
            "The YouTube description, tags and chapters are empty; this page's divisions follow the on-screen chip strip (1 win a fixed field → 2 narrow the field → 3 your own persona) and the slide transitions.",
        ],
        "s10_metrics_title": "rea-video automatic breakdown",
        "s10_metrics": table(["Item", "Value"],
            [["Runtime · size · fps", "446.1 s · 1920×1080 · 30 fps (16:9)"],
             ["Shots", "18"],
             ["Auto production guess", "CG/3D 67% · code/template 27% · AI video 6% — confidence 0.519 (pixel statistics only, no VLM)"],
             ["Overlay detection", "Subtitles · title · text labels · static graphics"],
             ["Audio", "loudness -18.2 dBFS · peak 0.0 dBFS · voice 52% of duration (pitch ~160.9 Hz) · no sustained music · 146 SFX candidates (all unconfirmed signal candidates)"]]),
        "s10_note": "<b>The automatic classification is only a hint.</b> The actual video is a live-action talking head plus slide graphics, yet the pixel-statistics classifier read the presenter as CG/3D (confidence 0.519). No video frames are shipped here — every drawing is an SVG redraw with no photo or person (portrait rights).",
        "s10_sources": [
            "Original video: <a href='https://youtu.be/dqYtK7EXJyY' target='_blank' rel='noopener'>https://youtu.be/dqYtK7EXJyY</a> — 애드(ED), “AI 시대, 유일한 생존법”, published 2026.11.19, 7:26.",
            "Sources cited in the video: Prof. Yoo Ki-hoon's 2050 Future Society Report (on-screen card “2 0 5 0 미래사회보고서”), Song Gil-young's Calling Society (book cover), the Namdaemun scarf vendor case.",
            "This page is an unofficial study teardown, unaffiliated with ED, Yoo Ki-hoon or Song Gil-young. Figures and quotes come from the video's speech and screen and were not independently verified.",
            "Every visual is an SVG redraw of the video's slides and graphics, with no photo or person. The original mp4 is not hosted here; the page will be taken down on a rights holder's request.",
        ],
        "transcript_title": "Original transcript (Korean)",
        "transcript_note": "The Korean auto-caption, split into paragraphs as the original text. Auto-captions can mishear; compare with the body.",
        "footer_left": "Source video: <a href='https://youtu.be/dqYtK7EXJyY' target='_blank' rel='noopener'>애드(ED)</a><br>Teardown: rea-video · Notes: dogebi",
        "footer_right": "Figures are quoted from the video and not independently verified.<br>2026.12.18 · snapshot",
    },
    "zh": {
        "lang": "zh", "name": "中文", "home": "../", "prefix": "../",
        "title": "ED「AI 时代唯一的生存法」——7 分 26 秒视频拆解",
        "desc": "拆解 ED 的 7 分 26 秒韩语口播视频：四层阶级金字塔、宋吉英《呼唤社会》、南大门围巾大叔的 21 万访客，以及成为第一的三种方法——收窄领域与自己的角色设定。",
        "topbar": "视频拆解笔记 / 2026.12.18",
        "kicker": "视频拆解 · 个人品牌 · AI 时代",
        "h1": "职位名称消失了，<br>要凭<em>自己的名字</em><br>去竞争",
        "lede": "这是 애드(ED) 于 2026 年 11 月 19 日发布的 7 分 26 秒视频。它以未来报告的<b>四层阶级金字塔</b>（平台统治者·平台明星·AI·普通市民）和宋吉英的《呼唤社会》为据，主张“职位名称的优势已经消失，必须凭自己的名字去竞争”，随后给出个人品牌的<b>成为第一的三种方法</b>。",
        "meta": [
            ("原视频", "애드(ED)<br>「AI 시대, 유일한 생존법」（AI 时代唯一的生存法）"),
            ("发布", "2026.11.19 · 62,918 次观看（抓取时）"),
            ("视频", "7:26（446.1 秒）· 1920×1080 30fps · 16:9"),
            ("画面章节标签", "1 在既定领域当第一（2:56~）· 2 收窄领域（3:20~）· 3 自己的角色（4:56~）"),
        ],
        "toc": ["速览", "四层阶级金字塔", "呼唤社会：职称消失，名字留下", "品牌的潜力：南大门围巾大叔", "个人品牌与成为第一的三种方法", "方法 2 — 收窄领域", "方法 3 — 自己的角色", "ED 自身的案例", "总结", "制作方式·来源·原文"],
        "kpis": [("7:26", "片长（446.1 秒）"), ("4 层", "阶级金字塔（柳基勋教授报告）"), ("21 万", "南大门围巾大叔网店当日访客数"), ("3 种", "成为第一的方法 — 领域第一 · 收窄领域 · 角色设定")],
        "s1_title": "速览",
        "s1_p": [
            "视频从“未来 AI 时代，<b>个人品牌</b>会变得最重要”这一判断出发。未来相关的书与报告都在讲个人品牌——他引用柳基勋教授未来报告中的<b>四层阶级</b>和宋吉英作家的《呼唤社会》。",
            "两段材料可以总结为一句话：“<b>职位名称的优势消失了，必须凭自己的名字去竞争。</b>”他把个人品牌定义为“<b>把自己的名字留在人们的记忆里</b>”，并给出成为第一的三种方法——在既定领域当第一、收窄领域、自己的角色设定。",
        ],
        "s1_claims_title": "视频主张 · 本页处理方式",
        "s1_claims": table(
            ["主张", "片中依据", "本页处理"],
            [["AI 时代个人品牌最重要", "0:00–0:14 旁白（未来报告与书）", "引用旁白"],
             ["阶级分为四层", "0:14–0:56 2050 未来社会报告卡片 + 金字塔幻灯片", "引用画面 · 重绘为 SVG"],
             ["普通市民＝中产·个体户·职员·专业人士", "0:33–0:56 旁白与金字塔第 4 层强调", "引用旁白"],
             ["普通市民依赖基本收入", "0:46–0:56 金字塔底部圆点 + 旁白", "引用报告主张"],
             ["人们不再用职称称呼", "0:57–1:14《呼唤社会》书卡：三星的金科长 ✗ / 某领域的某某 ○", "引用画面"],
             ["凭自己的名字去竞争", "1:17–1:33 旁白", "引用旁白"],
             ["南大门围巾大叔：11 月 12 日开店、访客 21 万、六条装售罄", "1:36–2:00 画面计数器“방문자수 21만 명” + 旁白", "引用画面与旁白。“日销 1 亿”是 Threads 传言，视频本身也说数字不准确"],
             ["个人品牌＝留在记忆里的名字", "2:12–2:20 旁白", "引用旁白"],
             ["最快的方法是成为第一", "2:20–2:47 旁白", "引用旁白"],
             ["成为第一的方法有三种", "2:56–3:00 画面三个标签（既定领域第一·收窄领域·自己的角色）", "引用画面"],
             ["Facebook 从哈佛开始", "3:03–3:33 美国地图幻灯片 — MySpace 覆盖全美 → 哈佛高亮", "引用画面"],
             ["收窄到某个角色 · 牙科营销", "3:33–4:43 3D 网格幻灯片（游戏/角色、营销/牙科）", "引用画面"],
             ["角色＝去掉社会过滤器，做本来的自己", "4:55–5:50 3D“我·社会过滤器·我的角色”幻灯片", "引用画面"],
             ["厌恶“轻松快速”、AI 自动化创伤来自本人经历", "6:00–6:55 旁白", "标注为个人经历"]]
        ),
        "s2_title": "四层阶级金字塔",
        "s2_p": [
            "“柳基勋教授的未来报告说，未来阶级会分成四层。”第一层是<b>平台统治者</b>——拥有平台与技术的极少数企业，位于金字塔顶端。第二层是<b>平台明星</b>——拥有强大个人品牌的 YouTuber、艺人。",
            "第三层是不再是人类而是 <b>AI</b>，第四层是<b>普通市民</b>。“普通市民包括现在的中产、个体户、职员，甚至大部分专业人士。”这一层很难靠劳动创造价值，只能依赖政府或平台企业给的<b>基本收入</b>。结论是：“如果我不拥有这庞大的平台，想活下去就得打造<b>个人品牌</b>。”",
        ],
        "s2_diag_cap": "按片中金字塔幻灯片重绘——自上而下：平台统治者·平台明星·AI·普通市民（高亮色，底部填满圆点）。",
        "s2_diag_aria": "四层阶级金字塔：平台统治者、平台明星、AI、普通市民",
        "pyr_sub": "2050 未来社会报告（柳基勋教授）· 四层阶级",
        "pyr_labels": ["平台统治者", "平台明星", "AI", "普通市民"],
        "pyr_subs": ["拥有平台与技术的极少数企业", "YouTuber·艺人 — 强大的个人品牌", "不是人类，是 AI", "中产·个体户·职员·专业人士 → 依赖基本收入"],
        "pyr_note": "按 0:14–0:56 的图表重绘 · 文字引用自旁白",
        "s3_title": "呼唤社会：职称消失，名字留下",
        "s3_p": [
            "宋吉英的《呼唤社会》说“<b>职称已经没有意义</b>”。不再叫“三星的金科长”，而是“某个领域的某某”。画面中“三星的金科长”被打 ✗，“某个领域的某某”被打 ○。",
            "两段材料总结成一句：“<b>职位名称的优势消失了，必须凭自己的名字去竞争。</b>”“把自己的名字打出去，就能立刻在金字塔里升级到第 2 层。”",
        ],
        "s3_diag_cap": "按片中幻灯片重绘——左边“三星的金科长”✗，右边“某个领域的某某”○。",
        "s3_diag_aria": "呼唤社会示意图：三星的金科长被否定，某个领域的某某被肯定",
        "name_sub": "宋吉英《呼唤社会》· 片中幻灯片重绘",
        "name_l1": "职称 · 职位名称", "name_l2": "三星的金科长",
        "name_r1": "用名字称呼", "name_r2": "某个领域的某某",
        "name_note": "按 0:57–1:14 重绘 · 原画面：三星的金科长 ✗，某个领域的某某 ○",
        "s4_title": "品牌的潜力：南大门围巾大叔",
        "s4_p": [
            "他举的极端例子是<b>南大门围巾大叔</b>：“他在 11 月 12 日开了网店，那天<b>访客数达到了 21 万</b>。”六条装围巾售罄。",
            "“Threads 上有人说一天销售额 1 亿，但<b>这个数字并不准确</b>。可以确定的是 21 万人访问、六条装围巾卖光。”也就是说：“如果能把自己已有的品牌打出去，潜力是惊人的。”",
        ],
        "s4_tbl": table(["项目", "数值", "片中依据"],
            [["网店开业", "11 月 12 日", "旁白（“11 月 12 日开了网店”）"],
             ["当天访客数", "210,000 人", "画面计数器“방문자수 21만 명”+ 旁白"],
             ["六条装围巾", "售罄", "旁白与画面"],
             ["日销售额", "“1 亿”——Threads 上的说法", "视频本人补充“数字并不准确”"]]),
        "s5_title": "个人品牌与成为第一的三种方法",
        "s5_p": [
            "“我认为个人品牌说到底就是<b>把自己的名字留在人们的记忆里</b>。”那要做什么？“最简单最快的办法就是<b>成为第一，成为独一无二</b>。”奥运会或体育比赛里人们记得第一名，却记不住第二名之后。",
            "“你可能觉得这太理所当然，第一哪有那么容易。但我认为<b>每个人都能成为第一</b>。”方法有三种，画面用标签 1 · 2 · 3 标出。",
        ],
        "s5_tbl": table(["方法", "片中的说明"],
            [["1 在既定领域当第一", "在社会已经划好的领域里当第一。视频说“太显而易见”，直接跳过。"],
             ["2 收窄领域", "把领域缩到我能当第一为止。不是盲目选尖锐目标，而是多试之后找到适合自己的细分。"],
             ["3 自己的角色", "去掉社会过滤器，把真实想法原样说出来，那就是你的角色。“没有人比你更像你。”"]]),
        "s6_title": "方法 2 — 收窄领域",
        "s6_p": [
            "第一个例子是 <b>Facebook</b>。起步时，<b>MySpace</b> 这个几乎一样的平台已经统治全美。所以马克·扎克伯格不是从全美开始，而是从<b>哈佛</b>这块小领域开始——哈佛第一 → 其他大学 → 全美。“这个策略可以直接用在生意和 YouTube 上。”",
            "游戏 YouTuber 不该定位成“游戏玩得最好”，而是“这个游戏里<b>某个角色</b>玩得最好”。营销也不该说“营销最好”，而是专业人士里<b>牙科营销</b>最好。关键是：“不是盲目选尖目标，而是实际多试，找到自己最擅长的那块尖领域。”",
        ],
        "s6_diag_cap": "按片中“收窄领域”的示例重绘——领域太宽没有第一（✗），收窄后才有第一（○）。",
        "s6_diag_aria": "收窄领域示意图：Facebook 从哈佛而非全美开始，游戏 YouTuber 选一个角色，营销选牙科",
        "nar_sub": "收窄领域的三个例子 · 片中幻灯片重绘",
        "nar_wide": "太宽 — 没有第一 ✗",
        "nar_narrow": "收窄的领域 — 第一 ○",
        "nar_rows": [["Facebook", "全美", "哈佛", "哈佛第一 → 其他大学 → 全美"],
                     ["游戏 YouTuber", "所有游戏", "一个角色", "定位为这个游戏里该角色第一"],
                     ["营销", "全部营销", "牙科营销", "专业人士中的牙科营销"]],
        "nar_note": "按 3:03–4:43 的幻灯片（美国地图·3D 网格）与旁白整理",
        "s7_title": "方法 3 — 自己的角色",
        "s7_p": [
            "角色就是“把身上这层<b>社会过滤器全部去掉</b>，把原始的想法原样吐出来”。这个世界上没有人和你有完全一样的经历，“<b>没有人比你更像你</b>”，所以只能独一无二。",
            "但“不是让你把所有想法都说出来”，而是“把过滤器尽可能变薄，<b>不要害怕别人讨厌你</b>。”他举自己的例子——说“宣称轻松快速赚钱的人都是骗子”“不要用 AI 自动化垃圾”。他担心措辞太重，但还是决定“把本来的自己亮出来”说了。",
        ],
        "s7_diag_cap": "按片中的 3D 幻灯片（“我”方块·想法芯片·“社会过滤器”板）重绘。过滤器越薄，结果越是“自己的角色”。",
        "s7_diag_aria": "过滤器示意图：从我说出的想法经过社会过滤器，成为自己的角色",
        "per_sub": "把社会过滤器变薄 · 3D 幻灯片重绘",
        "per_me": "我", "per_me2": "方块＝我",
        "per_raw": "我的想法（原始）",
        "per_filter": "社会过滤器", "per_filter2": "越薄越好",
        "per_out": "自己的角色",
        "per_note": "按 4:56–5:50 的幻灯片与旁白整理",
        "s8_title": "ED 自身的案例：角色不是造出来的",
        "s8_p": [
            "“这些并不是我为了造人设而刻意编出来的角色。”他在美国做 AI 工程师很久、研究视觉模型，但做一人事业时发现<b>AI 自动化反而让营收下降</b>，从此留下对 AI 自动化的创伤。“不要用 AI 自动化垃圾，也是对我自己说的。”",
            "厌恶“轻松快速”是因为常听前辈们的播客：“做生意极其辛苦，每天得干 12、14 个小时，所以要做你有热情的事。”他还说：“教 YouTube 的人里，会说‘做 YouTube 赚钱很难’的大概只有我。这有点砸自己饭碗，但我说自己感受到的——只有这样才能让人记住 ED。”",
        ],
        "s9_title": "总结：把过滤器变薄",
        "s9_p": [
            "结尾：“重要的是把过滤器尽可能变薄，<b>展示本来的自己</b>。因为这个世界上，没有人比你更像你。”",
        ],
        "s9_tbl": table(["步骤", "片中要点"],
            [["诊断", "四层金字塔——不拥有平台，个人品牌就是生存之道"],
             ["命名", "《呼唤社会》——职称与职位名称的优势消失"],
             ["定义", "个人品牌＝把自己的名字留在人们的记忆里"],
             ["方法", "① 既定领域第一 ② 收窄领域 ③ 自己的角色"],
             ["结论", "把社会过滤器变到最薄，做本来的自己"]]),
        "s10_title": "制作方式·来源·原文",
        "s10_p": [
            "1920×1080 横屏口播。讲述者居中或居左较大出镜，幻灯片放在深灰质感背景上。主要图形：① 金字塔幻灯片，② 书封卡（2050 未来社会报告·呼唤社会），③ 像素美国地图（MySpace → 哈佛高亮），④ 3D 等距网格（一个角色·牙科），⑤ 3D“我 → 社会过滤器 → 角色”幻灯片。从第二段画面（0:11–1:24）起，右侧固定一个小讲述者窗口。",
            "YouTube 简介、标签与公开章节均为空；本页的分段依据画面顶部标签条（1 既定领域第一 → 2 收窄领域 → 3 自己的角色）与幻灯片切换时点。",
        ],
        "s10_metrics_title": "rea-video 自动分解结果",
        "s10_metrics": table(["项目", "数值"],
            [["时长 · 分辨率 · 帧率", "446.1 秒 · 1920×1080 · 30fps（16:9）"],
             ["镜头数", "18 个"],
             ["自动推断制作方式", "CG/3D 67% · 代码/模板 27% · AI 视频 6%——置信度 0.519（仅像素统计，未用 VLM）"],
             ["检测到的叠加层", "字幕 · 标题 · 文字标签 · 静态图形"],
             ["音频", "响度 -18.2 dBFS · 峰值 0.0 dBFS · 人声占 52% 时长（音高约 160.9Hz）· 无持续音乐 · 音效候选 146 个（均未确定）"]]),
        "s10_note": "<b>自动分类仅供参考。</b>实际是实拍口播 + 幻灯片图形，但像素统计分类器把讲述者判成了 CG/3D（置信度 0.519）。本页不放任何视频帧，所有图都重绘为无照片、无人物的 SVG（肖像权）。",
        "s10_sources": [
            "原视频：<a href='https://youtu.be/dqYtK7EXJyY' target='_blank' rel='noopener'>https://youtu.be/dqYtK7EXJyY</a>——애드(ED)「AI 시대, 유일한 생존법」，2026.11.19 发布，7:26。",
            "片中引用的资料：柳基勋教授《2050 未来社会报告》（画面卡片“2 0 5 0 미래사회보고서”）、宋吉英《呼唤社会》（书封）、南大门围巾大叔案例。",
            "本页为学习目的的非官方拆解，与 ED、柳基勋、宋吉英无关。数值与引语转述自视频的发言与画面，未独立验证。",
            "所有画面都是将原视频的幻灯片与图形重绘的无照片、无人物 SVG。本网站不托管原 mp4；如权利方提出要求，将停止发布本页。",
        ],
        "transcript_title": "原文字幕（韩语）",
        "transcript_note": "视频的韩语自动字幕按段落整理的原文。自动字幕可能有误听，请与正文对照阅读。",
        "footer_left": "原视频：<a href='https://youtu.be/dqYtK7EXJyY' target='_blank' rel='noopener'>애드(ED)</a><br>拆解：rea-video · 整理：dogebi",
        "footer_right": "数值引用自视频画面，未经独立验证。<br>2026.12.18 · 快照",
    },
    "ja": {
        "lang": "ja", "name": "日本語", "home": "../", "prefix": "../",
        "title": "ED「AI 時代、唯一の生存法」— 7 分 26 秒の動画解剖",
        "desc": "ED の 7 分 26 秒韓国語トーキングヘッド動画を解剖：四層の階級ピラミッド、ソン・ギルヨンの『呼名社会』、南大門マフラーおじさんの 21 万訪問、そして一番になる 3 つの方法——分野を狭めることと自分のペルソナ。",
        "topbar": "動画解剖ノート / 2026.12.18",
        "kicker": "動画解剖 · パーソナルブランディング · AI 時代",
        "h1": "肩書きは消える。<br><em>自分の名前</em>で<br>戦え。",
        "lede": "애드(ED) が 2026 年 11 月 19 日に公開した 7 分 26 秒の動画です。未来レポートの<b>四層の階級ピラミッド</b>（プラットフォーム支配者・プラットフォームスター・AI・一般市民）とソン・ギルヨンの『呼名社会』を根拠に「職種名の優位はなくなり、自分の名前で戦うしかない」と述べ、パーソナルブランディングのための<b>一番になる 3 つの方法</b>を提示します。",
        "meta": [
            ("元動画", "애드(ED)<br>「AI 시대, 유일한 생존법」（AI 時代、唯一の生存法）"),
            ("公開", "2026.11.19 · 62,918 回視聴（取得時点）"),
            ("動画", "7:26（446.1 秒）· 1920×1080 30fps · 16:9"),
            ("画面のチャプターチップ", "1 決められた分野で 1 位（2:56~）· 2 分野を狭める（3:20~）· 3 自分だけのペルソナ（4:56~）"),
        ],
        "toc": ["ひと目で", "四層の階級ピラミッド", "呼名社会：肩書きではなく名前", "ブランドのポテンシャル：南大門マフラーおじさん", "パーソナルブランディングと 1 位になる 3 つの方法", "方法 2 — 分野を狭める", "方法 3 — 自分だけのペルソナ", "ED 自身の事例", "まとめ", "制作方法・出典・原文"],
        "kpis": [("7:26", "尺（446.1 秒）"), ("4 層", "階級ピラミッド（ユ・ギフン教授のレポート）"), ("21 万", "南大門マフラーおじさんのネット店舗 当日訪問者数"), ("3 つ", "1 位になる方法 — 分野の 1 位・分野を狭める・ペルソナ")],
        "s1_title": "ひと目で",
        "s1_p": [
            "動画は「これから AI 時代では<b>パーソナルブランディング</b>が最も重要になる」という確信から始まります。未来に関する本やレポートはどれもパーソナルブランディングを教えている——ユ・ギフン教授の未来レポートの<b>四層の階級</b>と、ソン・ギルヨンの『呼名社会』を紹介します。",
            "二つの資料を一行にまとめると「<b>職種名の優位はなくなり、自分の名前で戦わなければならない</b>」。パーソナルブランディングを「<b>人の記憶に自分の名前を残すこと</b>」と定義し、1 位になる 3 つの方法——決められた分野の 1 位、分野を狭めること、自分だけのペルソナ——を示します。",
        ],
        "s1_claims_title": "動画の主張 · 本ページでの扱い",
        "s1_claims": table(
            ["主張", "動画内の根拠", "本ページの扱い"],
            [["AI 時代はパーソナルブランディングが最重要", "0:00–0:14 ナレーション（未来レポートと本）", "ナレーションを引用"],
             ["階級は 4 層に分かれる", "0:14–0:56 2050 未来社会レポートのカード＋ピラミッド画面", "画面を引用 · SVG で再作成"],
             ["一般市民＝中産層・自営業・会社員・専門職", "0:33–0:56 ナレーションと第 4 層の強調", "ナレーションを引用"],
             ["一般市民はベーシックインカムに依存", "0:46–0:56 ピラミッド下部の点＋ナレーション", "レポートの主張として引用"],
             ["肩書きではなく名前で呼ばれる", "0:57–1:14『呼名社会』の書影、サムスンのキム課長 ✗／ある分野の誰々 ○", "画面を引用"],
             ["自分の名前で戦う", "1:17–1:33 ナレーション", "ナレーションを引用"],
             ["南大門マフラーおじさん：11 月 12 日開店、訪問 21 万、6 枚セット完売", "1:36–2:00 画面カウンター「방문자수 21만 명」＋ナレーション", "画面とナレーションを引用。「1 日売上 1 億」は Threads の噂で、動画自身が不正確と注記"],
             ["パーソナルブランディング＝記憶に名前を残す", "2:12–2:20 ナレーション", "ナレーションを引用"],
             ["最速の方法は 1 位になること", "2:20–2:47 ナレーション", "ナレーションを引用"],
             ["1 位になる方法は 3 つ", "2:56–3:00 画面のチップ 3 つ（決められた分野・分野を狭める・ペルソナ）", "画面を引用"],
             ["Facebook はハーバードから始まった", "3:03–3:33 米国地図の画面 — MySpace が全米 → ハーバードを強調", "画面を引用"],
             ["キャラ 1 つ・歯科マーケティングに絞る", "3:33–4:43 3D グリッド画面（ゲーム／キャラ、マーケティング／歯科）", "画面を引用"],
             ["ペルソナ＝社会的フィルターを外したそのまま", "4:55–5:50 3D「私・社会的フィルター・私のペルソナ」画面", "画面を引用"],
             ["「楽して速く」嫌悪や AI 自動化のトラウマは本人の経験", "6:00–6:55 ナレーション", "本人の体験談として表示"]]
        ),
        "s2_title": "四層の階級ピラミッド",
        "s2_p": [
            "「ユ・ギフン教授の未来レポートによると、未来の階級は 4 層に分かれる」。第 1 層は<b>プラットフォーム支配者</b>——プラットフォームと技術を持つごく少数の企業で、ピラミッドの頂点にいます。第 2 層は<b>プラットフォームスター</b>——YouTuber や芸能人のように強い個人ブランドを持つ人たちです。",
            "第 3 層は人間ではなく <b>AI</b>、第 4 層は<b>一般市民</b>です。「今の中産層、自営業、会社員はもちろん、専門職の大半もここへ降りてくる」。労働で価値を生みにくくなり、政府やプラットフォーム企業の<b>ベーシックインカム</b>に頼って生きることになるといいます。結論は「この巨大なプラットフォームを所有しないなら、生き残るには<b>個人ブランド</b>を作るしかない」。",
        ],
        "s2_diag_cap": "動画のピラミッド画面を描き直した図 — 上からプラットフォーム支配者・プラットフォームスター・AI・一般市民（強調色の下端に点）。",
        "s2_diag_aria": "四層の階級ピラミッド：プラットフォーム支配者、プラットフォームスター、AI、一般市民",
        "pyr_sub": "2050 未来社会レポート（ユ・ギフン教授）· 四層の階級",
        "pyr_labels": ["プラットフォーム支配者", "プラットフォームスター", "AI", "一般市民"],
        "pyr_subs": ["プラットフォームと技術を持つごく少数の企業", "YouTuber・芸能人 — 強い個人ブランド", "人間ではなく AI", "中産層・自営業・会社員・専門職 → ベーシックインカム依存"],
        "pyr_note": "0:14–0:56 のグラフを描き直した図 · 文言はナレーションから引用",
        "s3_title": "呼名社会：肩書きではなく名前",
        "s3_p": [
            "ソン・ギルヨンの『呼名社会』は「<b>もう肩書きは意味を持たない</b>」といいます。もはや「サムスンのキム課長」ではなく、「ある分野の誰々」と呼ばれるのです。画面では「サムスンのキム課長」に ✗、「ある分野の誰々」に ○ が付きます。",
            "二つの資料を一行にすると「<b>職種名の優位はなくなり、自分の名前で戦わなければならない</b>」。「自分の名前を知らせるだけで、このピラミッドの第 2 層へ昇格できる」というわけです。",
        ],
        "s3_diag_cap": "画面を描き直した図 — 左「サムスンのキム課長」✗、右「ある分野の誰々」○。",
        "s3_diag_aria": "呼名社会の図：サムスンのキム課長は否定、ある分野の誰々は肯定",
        "name_sub": "ソン・ギルヨン『呼名社会』· 画面の再現",
        "name_l1": "肩書き · 職種名", "name_l2": "サムスンのキム課長",
        "name_r1": "名前で呼ばれる", "name_r2": "ある分野の誰々",
        "name_note": "0:57–1:14 の画面を再現 · 元画面はキム課長に ✗、ある分野の誰々に ○",
        "s4_title": "ブランドのポテンシャル：南大門マフラーおじさん",
        "s4_p": [
            "極端な例として<b>南大門マフラーおじさん</b>を挙げます。「11 月 12 日にネット店舗を開いたところ、その日の<b>訪問者が 21 万人</b>だったという」。6 枚セットのマフラーは完売しました。",
            "「Threads では 1 日の売上が 1 億だという声もあるが、<b>売上は正確ではない</b>。確かなのは 21 万人が訪問し、6 枚セットが完売したこと」。つまり「持っているブランドを知らせることができれば、ポテンシャルは計り知れない」。",
        ],
        "s4_tbl": table(["項目", "値", "動画での根拠"],
            [["ネット店舗オープン", "11 月 12 日", "ナレーション（「11 月 12 日にネット店舗を開き」）"],
             ["当日の訪問者数", "210,000 人", "画面カウンター「방문자수 21만 명」＋ナレーション"],
             ["6 枚セットのマフラー", "完売", "ナレーションと画面"],
             ["1 日の売上", "「1 億」— Threads の噂", "動画自身が「売上は正確ではない」と注記"]]),
        "s5_title": "パーソナルブランディングと 1 位になる 3 つの方法",
        "s5_p": [
            "「パーソナルブランディングを定義するなら、結局は<b>人の記憶に自分の名前を残すこと</b>だと思います」。では何をするか。「最も簡単で速い方法は<b>自分が 1 位になること。唯一無二になることです</b>」。五輪でもスポーツでも 1 位は覚えるが 2 位以降は覚えないといいます。",
            "「1 位になるのは簡単ではないと思うかもしれない。でも私は<b>誰でも 1 位になれる</b>と思います」。方法は 3 つで、動画ではチップ 1・2・3 で表示されます。",
        ],
        "s5_tbl": table(["方法", "動画での説明"],
            [["1 決められた分野で 1 位", "社会がすでに決めた分野の 1 位。動画は「当たり前すぎる」とすぐ流します。"],
             ["2 分野を狭める", "自分が 1 位になれるまで分野を狭めます。ただし当てずっぽうに尖らせるのではなく、いろいろ試して合う分野を見つけます。"],
             ["3 自分だけのペルソナ", "社会的フィルターを外して生の考えをそのまま出す。それがペルソナになる。「自分より自分らしい人はいない」。"]]),
        "s6_title": "方法 2 — 分野を狭める",
        "s6_p": [
            "最初の例は <b>Facebook</b>。始めた頃は <b>MySpace</b> というほぼ同じプラットフォームが全米を支配していました。だからマーク・ザッカーバーグは全米ではなく<b>ハーバード</b>という小さな分野から始め、ハーバードの 1 位 → 他の大学 → 全米へ拡げました。「この戦略はビジネスや YouTube にそのまま当てはまる」。",
            "ゲーム系 YouTuber は「ゲームが一番うまい」ではなく「このゲームの<b>ある一つのキャラ</b>が一番うまい」と位置づけます。マーケティングも「マーケティングが一番うまい」ではなく、専門職の中でも<b>歯科マーケティング</b>が一番うまいと絞ります。大事なのは「当てずっぽうに尖らせるのではなく、実際にいろいろ試して自分が一番うまい尖った分野を見つけること」。",
        ],
        "s6_diag_cap": "動画の「分野を狭める」例を描き直した図 — 広い分野には 1 位がなく（✗）、狭めると 1 位ができる（○）。",
        "s6_diag_aria": "分野を狭める図：Facebook は全米ではなくハーバード、ゲーム YouTuber は 1 キャラ、マーケティングは歯科",
        "nar_sub": "分野を狭める 3 例 · 画面を再現",
        "nar_wide": "広く取る — 1 位なし ✗",
        "nar_narrow": "狭めた分野 — 1 位 ○",
        "nar_rows": [["Facebook", "全米", "ハーバード", "ハーバード 1 位 → 他の大学 → 全米"],
                     ["ゲーム YouTuber", "ゲーム全体", "1 キャラ", "このゲームのこのキャラで 1 位に位置づけ"],
                     ["マーケティング", "マーケティング全体", "歯科マーケティング", "専門職の中の歯科マーケティング"]],
        "nar_note": "3:03–4:43 の画面（米国地図・3D グリッド）とナレーションを図に整理",
        "s7_title": "方法 3 — 自分だけのペルソナ",
        "s7_p": [
            "ペルソナは「持っている<b>社会的フィルターを全部外して</b>、生の考えをそのまま吐き出せば、それがペルソナになる」。この世界に自分と完全に同じ経験をした人は一人もおらず、「<b>自分より自分らしい人はいない</b>」ので、唯一無二にならざるを得ません。",
            "ただし「すべての考えを言えという意味ではない」と注記します。「フィルターをできるだけ薄くし、<b>人に嫌われることを恐れるな</b>ということ」。自身の例として「楽して速く稼げるという人はみんな詐欺師」「AI でゴミを自動化するな」を挙げ、言い方が強すぎるか悩んだが「あるがままの自分を見せよう」と口にしたそうです。",
        ],
        "s7_diag_cap": "動画の 3D 画面（「私」キューブ・思考チップ・「社会的フィルター」板）を図で再現。フィルターは薄く、結果は「自分だけのペルソナ」。",
        "s7_diag_aria": "フィルターの図：私から出た思考が社会的フィルターを通り、自分だけのペルソナになる",
        "per_sub": "社会的フィルターを薄く · 3D 画面の再現",
        "per_me": "私", "per_me2": "キューブ＝私",
        "per_raw": "私の考え（生のまま）",
        "per_filter": "社会的フィルター", "per_filter2": "薄く",
        "per_out": "自分だけのペルソナ",
        "per_note": "4:56–5:50 の画面とナレーションを図に整理",
        "s8_title": "ED 自身の事例：ペルソナは作ったものではない",
        "s8_p": [
            "「これらは自分だけのキャラを作ろうと人工的に作ったペルソナではない」。米国で AI エンジニアとして長く働きビジョンモデルを研究しましたが、一人事業をしてみると<b>AI 自動化がむしろ売上を落とした</b>経験があり、AI 自動化へのトラウマが残ったといいます。「AI でゴミを自動化するなというのも自分への言葉」。",
            "「楽して速く」を嫌う理由も、先人たちのポッドキャストで「ビジネスはめちゃくちゃきつい、毎日 12〜14 時間やり続けろ、だから情熱と好きなことをやれ」と何度も聞いてきたから。「YouTube で稼ぐのは難しいと言う人は自分くらい。少し自分の首を絞める話だが、感じたことを言う。そうしないと人に ED を認知してもらい、記憶してもらえないから」。",
        ],
        "s9_title": "まとめ：フィルターを薄く",
        "s9_p": [
            "締めの言葉：「大事なのはフィルターをできるだけ薄くし、<b>あるがままの自分を見せること</b>。この世界に自分より自分らしい人は一人もいないから」。",
        ],
        "s9_tbl": table(["段階", "動画の要点"],
            [["診断", "四層の階級ピラミッド — プラットフォームを持たなければ個人ブランドが生存法"],
             ["命名", "『呼名社会』 — 肩書き・職種名の優位が消える"],
             ["定義", "パーソナルブランディング＝人の記憶に自分の名前を残すこと"],
             ["方法", "① 決められた分野の 1 位 ② 分野を狭める ③ 自分のペルソナ"],
             ["結論", "社会的フィルターをできるだけ薄く、あるがままの自分"]]),
        "s10_title": "制作方法・出典・原文",
        "s10_p": [
            "1920×1080 の横長トーキングヘッドです。話者は中央か左に大きく出て、スライドは暗い灰色の質感背景に置かれます。主な図版：① ピラミッド画面、② 書影カード（2050 未来社会レポート・呼名社会）、③ ピクセル米国地図（MySpace → ハーバード強調）、④ 3D アイソメトリックグリッド（1 キャラ・歯科）、⑤ 3D「私 → 社会的フィルター → ペルソナ」画面。2 番目の場面（0:11–1:24）から右側に話者のインセットが固定されます。",
            "YouTube の説明欄・タグ・公開チャプターは空です。本ページの区分は画面上部のチップ（1 決められた分野で 1 位 → 2 分野を狭める → 3 自分だけのペルソナ）とスライドの切り替え時点に基づきます。",
        ],
        "s10_metrics_title": "rea-video の自動分解結果",
        "s10_metrics": table(["項目", "値"],
            [["尺 · 解像度 · fps", "446.1 秒 · 1920×1080 · 30fps（16:9）"],
             ["ショット数", "18"],
             ["制作方法の自動推定", "CG/3D 67% · コード/テンプレート 27% · AI 映像 6% — 信頼度 0.519（画素統計のみ、VLM 未使用）"],
             ["検出したオーバーレイ", "字幕 · タイトル · テキストラベル · 静的グラフィック"],
             ["音声", "ラウドネス -18.2 dBFS · ピーク 0.0 dBFS · 音声 52% の区間（ピッチ約 160.9Hz）· 持続的な音楽なし · SFX 候補 146 件（すべて未確定）"]]),
        "s10_note": "<b>自動分類は参考値です。</b>実際は実写トーキングヘッド + スライドグラフィックですが、画素統計の分類器は話者を CG/3D と判定しました（信頼度 0.519）。本ページは動画フレームを一切使わず、すべての図を写真・人物なしの SVG で描き直しています（肖像権）。",
        "s10_sources": [
            "元動画：<a href='https://youtu.be/dqYtK7EXJyY' target='_blank' rel='noopener'>https://youtu.be/dqYtK7EXJyY</a> — 애드(ED)「AI 시대, 유일한 생존법」、2026.11.19 公開、7:26。",
            "動画内の引用資料：ユ・ギフン教授『2050 未来社会レポート』（画面カード「2 0 5 0 미래사회보고서」）、ソン・ギルヨン『呼名社会』（書影）、南大門マフラーおじさんの事例。",
            "本ページは学習目的の非公式な解剖で、ED・ユ・ギフン・ソン・ギルヨンとは関係ありません。数値・引用は動画の発話と画面からの転記で、独自検証はしていません。",
            "すべての図は動画のスライド・グラフィックを写真・人物なしで SVG に描き直したものです。元の mp4 は本サイトでホストしていません。権利者の要請があれば公開を停止します。",
        ],
        "transcript_title": "原文字幕（韓国語）",
        "transcript_note": "動画の韓国語自動字幕を段落に分けた原文です。自動字幕は誤認識があるため、本文と照らして読んでください。",
        "footer_left": "元動画：<a href='https://youtu.be/dqYtK7EXJyY' target='_blank' rel='noopener'>애드(ED)</a><br>解剖：rea-video · 整理：dogebi",
        "footer_right": "数値は動画の画面表示を引用したもので、独自検証はしていません。<br>2026.12.18 · スナップショット",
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
<div class="chartwrap">{pyramid_svg(d, d["s2_diag_aria"])}<p class="chartcap">{esc(d["s2_diag_cap"])}</p></div>
</section>'''

    s3 = f'''<section id="s3">
<p class="kicker">03</p>
<h2>{esc(d["s3_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s3_p"])}
<div class="chartwrap">{name_svg(d, d["s3_diag_aria"])}<p class="chartcap">{esc(d["s3_diag_cap"])}</p></div>
</section>'''

    s4 = f'''<section id="s4">
<p class="kicker">04</p>
<h2>{esc(d["s4_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s4_p"])}
{d["s4_tbl"]}
</section>'''

    s5 = f'''<section id="s5">
<p class="kicker">05</p>
<h2>{esc(d["s5_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s5_p"])}
{d["s5_tbl"]}
</section>'''

    s6 = f'''<section id="s6">
<p class="kicker">06</p>
<h2>{esc(d["s6_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s6_p"])}
<div class="chartwrap">{narrow_svg(d, d["s6_diag_aria"])}<p class="chartcap">{esc(d["s6_diag_cap"])}</p></div>
</section>'''

    s7 = f'''<section id="s7">
<p class="kicker">07</p>
<h2>{esc(d["s7_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s7_p"])}
<div class="chartwrap">{persona_svg(d, d["s7_diag_aria"])}<p class="chartcap">{esc(d["s7_diag_cap"])}</p></div>
</section>'''

    s8 = f'''<section id="s8">
<p class="kicker">08</p>
<h2>{esc(d["s8_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s8_p"])}
</section>'''

    s9 = f'''<section id="s9">
<p class="kicker">09</p>
<h2>{esc(d["s9_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s9_p"])}
{d["s9_tbl"]}
</section>'''

    s10 = f'''<section id="s10">
<p class="kicker">10</p>
<h2>{esc(d["s10_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s10_p"])}
<h3>{esc(d["s10_metrics_title"])}</h3>
{d["s10_metrics"]}
<p class="small">{d["s10_note"]}</p>
{''.join(f'<p class="small">{p}</p>' for p in d["s10_sources"])}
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
{s10}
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
