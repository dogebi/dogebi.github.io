#!/usr/bin/env python3
"""Build the 4-language teardown site for https://youtu.be/EcxWXYKjtmc.
Paper editorial sheet (yt-video-teardown-site v1.7.3): all visuals inline SVG, no photos."""
import html
import pathlib
import re

BASE = pathlib.Path(__file__).resolve().parent.parent
SLUG = "youtube-guide-1113"
VIDEO_ID = "EcxWXYKjtmc"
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


def roadmap_svg(d, aria):
    W, H = 920, 260
    p = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}" xmlns="http://www.w3.org/2000/svg">']
    p.append(f'<text x="10" y="24" font-family="{MONO}" font-size="12.5" fill="var(--ink-3)">{esc(d["rm_sub"])}</text>')
    for i, (num, lab) in enumerate(d["rm_steps"]):
        x = 20 + i * 224
        last = (i == 3)
        p.append(f'<rect x="{x}" y="56" width="200" height="64" rx="10" fill="{"var(--accent)" if last else "var(--card)"}" opacity="{1 if not last else 0.9}" stroke="{"var(--accent)" if last else "var(--rule)"}" stroke-width="1.6"/>')
        p.append(f'<text x="{x+100}" y="94" text-anchor="middle" font-family="{SANS}" font-size="19" font-weight="700" fill="{"var(--paper)" if last else "var(--ink)"}">{esc(num)}</text>')
        p.append(f'<text x="{x+100}" y="148" text-anchor="middle" font-family="{SANS}" font-size="15.5" font-weight="600" fill="var(--ink-2)">{esc(lab)}</text>')
        if i < 3:
            p.append(f'<path d="M{x+202} 88 h14" stroke="var(--ink-3)" stroke-width="1.6"/>')
            p.append(f'<path d="M{x+222} 88 l-9 -5 v10 z" fill="var(--ink-3)"/>')
    p.append(f'<text x="10" y="{H-20}" font-family="{SANS}" font-size="13" fill="var(--ink-2)">{esc(d["rm_note"])}</text>')
    p.append('</svg>')
    return ''.join(p)


def curve_svg(d, aria):
    W, H = 920, 372
    p = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}" xmlns="http://www.w3.org/2000/svg">']
    p.append(f'<text x="10" y="24" font-family="{MONO}" font-size="12.5" fill="var(--ink-3)">{esc(d["cv_sub"])}</text>')
    ox, oy, ex, ey = 60, 280, 880, 280
    p.append(f'<path d="M{ox} 60 V{oy} H{ex}" fill="none" stroke="var(--ink-3)" stroke-width="1.5"/>')
    # red dashed hump (early phase)
    p.append(f'<path d="M80 {oy} C 140 150, 240 150, 300 {oy}" fill="none" stroke="var(--accent-2)" stroke-width="2.4" stroke-dasharray="7 5"/>')
    p.append(f'<text x="190" y="176" text-anchor="middle" font-family="{SANS}" font-size="15" font-weight="700" fill="var(--accent-2)">{esc(d["cv_hump"])}</text>')
    # green rising curve
    p.append(f'<path d="M80 {oy} C 260 {oy-2}, 430 {oy-14}, 560 {oy-60} C 660 {oy-100}, 760 {oy-170}, 860 {oy-210}" fill="none" stroke="var(--accent)" stroke-width="3.2"/>')
    p.append(f'<circle cx="860" cy="{oy-210}" r="5" fill="var(--accent)"/>')
    p.append(f'<text x="690" y="78" text-anchor="middle" font-family="{SANS}" font-size="15" font-weight="700" fill="var(--accent)">{esc(d["cv_late"])}</text>')
    # x-axis bracket for the early phase
    p.append(f'<path d="M80 {oy+16} H300 M80 {oy+10} V{oy+22} M300 {oy+10} V{oy+22}" stroke="var(--ink-3)" stroke-width="1.3"/>')
    p.append(f'<text x="190" y="{oy+38}" text-anchor="middle" font-family="{SANS}" font-size="13.5" fill="var(--ink-2)">{esc(d["cv_bracket"])}</text>')
    p.append(f'<text x="10" y="{H-14}" font-family="{SANS}" font-size="13" fill="var(--ink-2)">{esc(d["cv_note"])}</text>')
    p.append('</svg>')
    return ''.join(p)


def ratio_svg(d, aria):
    W, H = 920, 300
    p = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}" xmlns="http://www.w3.org/2000/svg">']
    p.append(f'<text x="10" y="24" font-family="{MONO}" font-size="12.5" fill="var(--ink-3)">{esc(d["rt_sub"])}</text>')
    rows = [(d["rt_a"], 0.08, "var(--ink-3)", d["rt_av"]), (d["rt_b"], 0.92, "var(--accent)", d["rt_bv"])]
    maxw = 560
    for i, (lab, frac, col, val) in enumerate(rows):
        y = 62 + i * 92
        p.append(f'<text x="20" y="{y+18}" font-family="{SANS}" font-size="15" fill="var(--ink-2)">{esc(lab)}</text>')
        p.append(f'<rect x="20" y="{y+28}" width="{maxw}" height="30" rx="6" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="1"/>')
        p.append(f'<rect x="20" y="{y+28}" width="{max(10, maxw*frac):.0f}" height="30" rx="6" fill="{col}" opacity="0.85"/>')
        p.append(f'<text x="596" y="{y+49}" font-family="{MONO}" font-size="17" font-weight="700" fill="{col}">{esc(val)}</text>')
    p.append(f'<text x="20" y="{H-46}" font-family="{SANS}" font-size="19" font-weight="700" fill="var(--accent)">{esc(d["rt_delta"])}</text>')
    p.append(f'<text x="10" y="{H-14}" font-family="{SANS}" font-size="13" fill="var(--ink-2)">{esc(d["rt_note"])}</text>')
    p.append('</svg>')
    return ''.join(p)


def cards_svg(d, aria):
    """Three borrowed parts -> one's own video."""
    W, H = 920, 236
    p = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}" xmlns="http://www.w3.org/2000/svg">']
    p.append(f'<text x="10" y="24" font-family="{MONO}" font-size="12.5" fill="var(--ink-3)">{esc(d["cd_sub"])}</text>')
    for i, lab in enumerate(d["cd_labels"]):
        x = 20 + i * 190
        p.append(f'<rect x="{x}" y="52" width="168" height="70" rx="8" fill="var(--card)" stroke="var(--rule)" stroke-width="1.4"/>')
        for k in range(3):
            for j in range(2):
                fill = "var(--accent)" if (k + j + i) % 3 == 0 else "var(--paper-2)"
                p.append(f'<rect x="{x+16+k*46}" y="{64+j*24}" width="38" height="18" rx="4" fill="{fill}" stroke="var(--rule)" stroke-width="1"/>')
        p.append(f'<text x="{x+84}" y="150" text-anchor="middle" font-family="{SANS}" font-size="14.5" font-weight="700" fill="var(--ink-2)">{esc(lab)}</text>')
    p.append('<path d="M596 98 h44" stroke="var(--ink-3)" stroke-width="2"/>')
    p.append('<path d="M648 98 l-12 -6 v12 z" fill="var(--ink-3)"/>')
    p.append('<rect x="664" y="56" width="236" height="62" rx="10" fill="var(--accent)" opacity="0.16"/>')
    p.append('<rect x="664" y="56" width="236" height="62" rx="10" fill="none" stroke="var(--accent)" stroke-width="2"/>')
    p.append(f'<text x="782" y="94" text-anchor="middle" font-family="{SANS}" font-size="17" font-weight="700" fill="var(--accent)">{esc(d["cd_result"])}</text>')
    p.append(f'<text x="10" y="{H-56}" font-family="{SANS}" font-size="13.5" font-weight="600" fill="var(--ink)">{esc(d["cd_note1"])}</text>')
    p.append(f'<text x="10" y="{H-24}" font-family="{SANS}" font-size="13" fill="var(--ink-2)">{esc(d["cd_note2"])}</text>')
    p.append('</svg>')
    return ''.join(p)


def weave_svg(d, aria):
    W, H = 920, 280
    p = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}" xmlns="http://www.w3.org/2000/svg">']
    p.append(f'<text x="10" y="24" font-family="{MONO}" font-size="12.5" fill="var(--ink-3)">{esc(d["wv_sub"])}</text>')
    for i, (src, what) in enumerate(d["wv_rows"]):
        y = 52 + i * 96
        p.append(f'<rect x="20" y="{y}" width="330" height="66" rx="10" fill="var(--card)" stroke="var(--rule)" stroke-width="1.5"/>')
        p.append(f'<text x="44" y="{y+27}" font-family="{SANS}" font-size="16" font-weight="700" fill="var(--ink)">{esc(src)}</text>')
        p.append(f'<text x="44" y="{y+52}" font-family="{SANS}" font-size="13" fill="var(--ink-2)">{esc(what)}</text>')
        p.append(f'<path d="M358 {y+33} h72" stroke="var(--ink-3)" stroke-width="1.8"/>')
        p.append(f'<path d="M440 {y+33} l-12 -6 v12 z" fill="var(--ink-3)"/>')
        p.append(f'<rect x="452" y="{y}" width="448" height="66" rx="10" fill="var(--paper-2)" stroke="var(--accent)" stroke-width="1.6"/>')
        p.append(f'<text x="676" y="{y+39}" text-anchor="middle" font-family="{SANS}" font-size="15" font-weight="700" fill="var(--accent)">{esc(d["wv_dst"])}</text>')
    p.append(f'<text x="10" y="{H-16}" font-family="{SANS}" font-size="13" fill="var(--ink-2)">{esc(d["wv_note"])}</text>')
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
        "title": "애드(ED) 「2027년 초간단 유튜브 가이드」 — 7분 28초 해부",
        "desc": "애드(ED)의 7분 28초 영상을 장면별로 해부: 4단계 로드맵 — 하나 올리기(리드 호프만), 꾸준히 많이 올리기, 시장과 수요, 영상의 퀄리티(모방과 재조립). 챌린지 113명 데이터, 9일 만에 수익 창출.",
        "topbar": "영상 해부 노트 / 2026.12.18",
        "kicker": "영상 해부 · 유튜브 가이드 · 4단계 로드맵",
        "h1": "2027년 초간단<br><em>유튜브 가이드</em> —<br>네 단계 로드맵",
        "lede": "애드(ED)가 2026년 11월 13일 올린 7분 28초 영상입니다. “편집을 어떻게 하냐, 무슨 카메라를 써야 되냐”가 아니라 <b>큰 전략</b>으로서의 유튜브를 <b>1단계 하나 올리기 → 2단계 꾸준히 많이 올리기 → 3단계 시장과 수요 → 4단계 영상의 퀄리티</b> 네 단계로 정리합니다. 화자는 이 로드맵으로 <b>9일 만에 수익 창출</b>을 했고, 최근 챌린지에서 유튜브를 시작한 지 얼마 안 된 <b>113명</b>을 도운 데이터에서도 로드맵이 먹힌다는 걸 확인했다고 말합니다.",
        "meta": [
            ("원본", "애드(ED)<br>「2027년 초간단 유튜브 가이드 (단계대로만 따라 하세요)」"),
            ("공개", "2026.11.13 · 조회 18,526 (캡처 시점)"),
            ("영상", "7:28 (448.4초) · 1920×1080 30fps · 가로 16:9"),
            ("공개 챕터", "없음 — 설명·태그·챕터 모두 비어 있음. 이 페이지의 구분은 화자 발화 기준"),
        ],
        "toc": ["한눈에", "1단계 — 하나 올리기", "2단계 — 꾸준히 많이 올리기", "3단계 — 시장과 수요", "4단계 — 영상의 퀄리티", "마무리 — 현실과 챌린지 주의", "제작 방식·출처·원문 자막"],
        "kpis": [("7:28", "영상 길이 (448.4초)"), ("4단계", "하나 올리기 · 꾸준히 · 시장과 수요 · 퀄리티"), ("9일", "화자가 이 로드맵으로 수익 창출까지 걸린 기간"), ("113명", "챌린지에서 도운 유튜브 초보 수")],
        "s1_title": "한눈에",
        "s1_p": [
            "“오늘은 유튜브 가이드에 대해서 말을 해 보려고 하는데요. 저는 개인적으로 이 로드맵을 통해서 운이 되게 좋게도 9일 만에 수익 창출을 했어요. 근데 사실 대부분의 방법들이 모두한테 먹히진 않는단 말이에요.” 그래서 최근 챌린지에서 유튜브를 시작한 지 얼마 안 된 <b>113분</b>의 성장 데이터를 봤고, “이 로드맵이 그래도 어느 정도 먹히구나”를 확인해 공유한다고 합니다.",
            "“편집을 어떻게 하냐, 무슨 카메라를 써야 되냐 뭐 이런 내용은 아니고요. 좀 커다란 전략이라고 생각을 하시면 됩니다.” 단계는 네 개이고, “내가 유튜브가 처음이라면 1단계부터 차근차근 따라가시면 됩니다.”",
        ],
        "s1_claims_title": "영상이 주장하는 것 · 확인 방법",
        "s1_claims": table(
            ["주장", "영상에서 확인되는 근거", "이 페이지의 태도"],
            [["이 로드맵으로 9일 만에 수익 창출", "0:04–0:12 나레이션 · 화면 상단 1~4단계 진행 칩", "화자 발언, 미검증"],
             ["챌린지 초보 113명의 데이터에서도 로드맵이 먹혔다", "0:12–0:33 나레이션", "화자 발언, 미검증"],
             ["로드맵은 4단계(전략)이고 편집·카메라 강좌가 아니다", "0:22–0:36 4단계 카드 → 1~4단계 칩", "화면·나레이션 인용"],
             ["1단계는 하나 올리기 — 첫 영상은 쪽팔려야 한다", "0:33–1:47 리드 호프만 카드 + 초반 “쪽팔리고 허접한 기간” 그래프", "화면·나레이션 인용"],
             ["2단계는 양 — 처음엔 양이 실력과 비례한다", "1:47–2:43 나레이션", "화자 주장"],
             ["주제 병목은 자주 보는 유튜버 주제 + 내 관점·경험", "2:27–2:43 나레이션", "화자 조언"],
             ["시장과 수요를 깨닫고 조회수가 400~500배 늘었다", "2:43–3:55 비즈카페 인기 영상 예시 + 내 영상 조회수 1.3천/1.4천 화면", "화자 경험, 미검증"],
             ["4단계의 퀄리티는 편집이 아니라 니즈를 담는 능력", "4:20–4:33 나레이션", "화자 정의"],
             ["앞선 채널이 교과서 — 쿠팡·파브라이 인용", "4:33–5:25 모니시 파브라이 인용 카드", "화면·나레이션 인용"],
             ["잘되는 요소만 골라 재조립 — 편집·마이크 구도·뒷 배경", "5:25–6:20 편집 스타일/마이크 구도/뒷 배경 카드 + 비즈카페·Dan Koe → 애드 화면", "화면·나레이션 인용"],
             ["채널 모토는 현실을 알려주는 것, 1~2단계는 챌린지 신청하지 말 것", "6:20–7:28 나레이션", "화자 발언"]]
        ),
        "s1_diag_cap": "영상의 4단계 카드(1~4단계)와 발화를 다시 그린 로드맵 도식.",
        "s1_diag_aria": "4단계 로드맵: 하나 올리기, 꾸준히 많이, 시장과 수요, 영상의 퀄리티",
        "rm_sub": "2027년 초간단 유튜브 가이드 · 4단계",
        "rm_steps": [("1단계", "하나 올리기"), ("2단계", "꾸준히 많이"), ("3단계", "시장과 수요"), ("4단계", "영상의 퀄리티")],
        "rm_note": "영상 화면의 1~4단계 칩과 발화(1:47, 2:43, 4:20)를 그대로 옮긴 단계 이름",
        "s2_title": "1단계 — 하나 올리기",
        "s2_p": [
            "“1단계는 하나 올리기예요. 대부분의 분들은 영상 하나를 올리시지를 못해요. 이게 되게 진부한 말이긴 한데 시작이 반이에요.” 만약 유튜브에 영상을 한 번도 올려본 적이 없다면 “저를 포함한 유튜브 잘하는 방법을 알려주는 이런 것들은 다 그냥 잊어버려야 돼요. 그리고 내가 영상 하나를 업로드하는데 그냥 온 힘을 다 쏟아부어야 됩니다.”",
            "선택은 둘 중 하나입니다. “완벽하게 준비될 때까지 올리지 않을 건지, 아니면 쪽팔리고 허접하더라도 영상을 올리면서 시작을 할 건지.” 링크드인 창업자 <b>리드 호프만</b>의 말을 인용합니다. “너의 첫 번째 제품이 부끄럽지 않다면 너무 늦게 출시한 것이다.” “첫 번째 영상이 허접하거나 쪽팔리지 않으면 너무 늦게 올린 거예요. 그러니까 일단은 영상 하나를 올리는 그 행위 자체에 집중을 하셔야 됩니다.”",
        ],
        "s2_diag_cap": "영상 1단계 그래프(빨간 점선 구간 · 초록 상승 곡선)를 다시 그린 도식 — 초반은 ‘쪽팔리고 허접한 기간’, 그 뒤에 터집니다.",
        "s2_diag_aria": "그래프: 초반은 쪽팔리고 허접한 기간, 이후 초록 곡선이 급상승한다",
        "cv_sub": "1단계 · 영상 그래프 재현",
        "cv_hump": "불가능",
        "cv_late": "어느 순간 터진다",
        "cv_bracket": "쪽팔리고 허접한 기간",
        "cv_note": "영상 1:18 부근 화면(빨간 점선 아치 · 초록 곡선)과 나레이션을 도식으로 정리",
        "s3_title": "2단계 — 꾸준히 많이 올리기",
        "s3_p": [
            "“두 번째는 꾸준히 많이 올리는 거예요. 그리고 여기서 핵심은 영상의 퀄리티가 아니라 그냥 영상을 많이 올려 보는 거에 초점을 둬야 돼요. 이게 왜 그러냐면 처음에는 <b>양이 실력이랑 그대로 비례</b>를 하거든요.” 게임이나 운동도 마찬가지입니다.",
            "이 구간의 목적은 전략이 아닙니다. “그냥 말을 좀 더 잘해지고, 카메라로 나를 찍을 때 내가 보이는 모습에 익숙해져야 되고, 내가 편집 툴을 다루는 데 익숙해지는 거예요. 아니면 뭐 요즘에는 AI가 영상을 편집을 해 주기도 하고. 뭐가 됐든 그 <b>익숙해지는 것</b>에 초점을 두는 겁니다.”",
            "가장 많은 사람이 느끼는 병목은 “그래서 무슨 얘기를 해야 되는데?”입니다. 해법은 “<b>내가 자주 보는 유튜버들 있잖아요. 그 사람들이 말하는 주제가 있을 거란 말이에요. 그거를 그대로 가져와서</b> 나에 대한 생각, 관점, 경험 뭐 이런 것들을 그냥 곁들이면 되는 거예요. 그래서 이렇게 하면 적어도 주제가 부족하진 않을 거예요.”",
        ],
        "s4_title": "3단계 — 시장과 수요",
        "s4_p": [
            "“세 번째는 시장과 수요에 대한 개념을 장착을 하는 건데요.” 화자가 이 개념에 집착하는 이유는 “제가 이걸 깨닫고 나서부터 조회수가 막 폭발적으로 늘어서”입니다. 처음에는 “유튜브가 내 영상을 잘 만들면 모든 사람한테 알아서 끝까지 쫙 퍼지겠지”라고 생각했고, 2년 전 1인 기업가 애드를 처음 만들 때 품었던 생각이었습니다.",
            "“근데 제 영상을 아무리 잘 만들어도 조회수가 막 1,000에서 2,000을 못 넘기는 거예요.” 그래서 좋다고 생각되는 영상이 아니라 <b>사람들이 좋아하는 영상의 주제</b>를 보기 시작합니다. “비즈카페라는 채널이 있었는데… 거기 인기 동영상을 딱 클릭해 본 다음에 잘 되는 영상의 주제들을 그대로 따라 해 봤죠. 그랬더니 막 조회수가 40만, 50만이 나오는 거예요.”",
            "“그런데 웃긴 건, 제가 그 40만, 50만 영상에 공을 더 들였냐? 그게 아니에요. 1,000, 2,000 나온 거랑 비슷한 공을 들였어요. 근데 조회수가 막 400배, 500배가 나오는 거예요.” 그때 “유튜브는 퀄리티가 전부가 아니구나”를 깨달았고, “유튜브를 공부하다 보니까 그게 어떤 <b>시장과 수요</b>라는 개념”이라는 걸 알았습니다. 단, “잘되는 주제를 무조건 따라해라, 이런 말은 아니고요. 적어도 내 카테고리 안에서 사람들이 좋아하는 주제는 뭔지, 어떤 표현들에 반응을 하는지 이런 것들은 좀 알아두자”는 것입니다.",
        ],
        "s4_diag_cap": "영상 3:40–3:50 구간의 비교(비슷한 공, 조회수 1.3~1.4천 vs 40~50만)를 다시 그린 도식.",
        "s4_diag_aria": "막대 비교: 내 영상 1.3~1.4천회 vs 인기 주제 40~50만회, 400~500배",
        "rt_sub": "같은 공, 다른 조회수 · 영상 화면 재현",
        "rt_a": "내 영상 (3단계 이전)",
        "rt_av": "조회수 1.3~1.4천회",
        "rt_b": "인기 주제의 영상",
        "rt_bv": "조회수 40~50만회",
        "rt_delta": "400~500배",
        "rt_note": "영상 3:38–3:50 나레이션과 192·200초 화면(“조회수 1.3천회 / 1.4천회”)의 수치 그대로",
        "s5_title": "4단계 — 영상의 퀄리티",
        "s5_p": [
            "“그리고 4단계는 이제부터 영상의 퀄리티를 높이는 거예요. 제가 말하는 이 퀄리티라는 거는 막 편집을 이쁘게 해라 이 말이 아닙니다. <b>사람들의 니즈를 내 영상에 담을 수 있는 능력</b>에 더 가까워요.”",
            "“이 퀄리티를 높이는 가장 쉽고 빠른 방법은 <b>나보다 앞서 있는 채널들을 많이 보는 거예요</b>.” 조회수가 높다는 것은 시청자의 니즈가 그 영상에 담겨 있다는 뜻이고, 그걸 내 영상에 적용하면 조회수가 높아질 확률이 높아집니다. “나보다 앞서 가 있는 사람이 유튜브나 사업에선 교과서 그 자체입니다.” 예로 쿠팡은 “한국의 아마존이 되는 걸로” 목표를 잡았고, ‘인도의 워런 버핏’ 모니시 파브라이는 이렇게 말했고 화면이 이 문장을 자막으로 띄웁니다. “나는 뻔뻔한 복제자다. 투자 세계에서 거인의 어깨 위에 올라타지 않는 건 어리석은 짓이다. 수많은 똑똑한 사람들이 — 비록 그중 다수는 이미 세상을 떠났지만 — 힘든 일을 해냈다. 그런데 혼자 앉아서 모든 걸 새로 만들겠다고 그럴 만큼 똑똑한 사람은 없다.”",
            "“내가 0에서부터 모든 걸 다 만들려고 하는 것은 사실 나는 오만한 거라고 생각을 해요. 개인은 그렇게 똑똑하지 않아요.” 그래서 “잘되는 것들을 내 입맛대로 골라서 나만의 스타일로 재조립”합니다. 편집 스타일이 좋으면 가져오고, 마이크 구도가 좋으면 가져오고, 뒷 배경이 멋있으면 가져오는 식입니다. “그분들의 영상을 있는 그대로 카피 앤 페이스트 하라는 말이 아니에요. 내가 보기에 좋아 보이고 나한테 어울리는 부분들을 가져와서 나만의 조합을 만들라”는 것입니다.",
            "화자 본인의 사례입니다. “1인 기업가 애드를 할 때 BZCF 비즈카페 영상이랑 Dan Koe의 카메라 구도를 모방을 많이 했어요. 그리고 이 두 개 조합을 썼을 때 조회수가 빵빵 터지더라고요.”",
        ],
        "s5_diag1_cap": "영상 5:40 부근의 세 카드(편집 스타일 · 마이크 구도 · 뒷 배경)를 다시 그린 도식 — 좋아 보이는 부분만 골라 나만의 영상으로 재조합합니다.",
        "s5_diag1_aria": "편집 스타일, 마이크 구도, 뒷 배경을 골라 나만의 영상으로 재조합",
        "cd_sub": "잘되는 요소만 골라 재조립 · 영상 카드 재현",
        "cd_labels": ["편집 스타일", "마이크 구도", "뒷 배경"],
        "cd_result": "나만의 영상",
        "cd_note1": "있는 그대로 카피 앤 페이스트가 아니라 — 나한테 어울리는 부분만 조합",
        "cd_note2": "영상 5:38–5:50 나레이션과 카드 3종을 도식으로 정리",
        "s5_diag2_cap": "영상 6:08 부근의 “모방 → 애드” 화면을 다시 그린 도식 — BZCF 비즈카페 영상과 Dan Koe의 카메라 구도를 모방해 조합했습니다.",
        "s5_diag2_aria": "BZCF 비즈카페 영상과 Dan Koe 카메라 구도를 모방해 애드 영상으로",
        "wv_sub": "모방해서 조합하기 · 영상 6:08 화면 재현",
        "wv_rows": [("BZCF 비즈카페", "인기 영상의 주제·편집"), ("Dan Koe", "카메라 구도")],
        "wv_dst": "애드 (1인 기업가 애드)",
        "wv_note": "자동 자막에는 ‘뷰티 카페’·‘덴코’로 잡히지만 화면 카드와 채널명은 BZCF 비즈카페 · Dan Koe",
        "s6_title": "마무리 — 현실과 챌린지 주의",
        "s6_p": [
            "“저도 막 이런 모방을 하고 가져오라 이런 말을 그렇게 좋아하진 않습니다. 그리고 대부분의 사람들은 그냥 너의 길을 꾸준히 가면 뭐 언젠가 성공할 거다, 이런 희망적인 메시지를 좋아한단 말이야. 근데 제 채널의 모토는 언제나 현실을 알려드리는 거란 말이에요.”",
            "“유튜브를 가르쳐 주지만 유튜브로 돈을 벌기가 막 빡세다고 하는 거거든요. 근데 제가 아무리 생각을 해봐도 그냥 내가 나 혼자만의 생각을 갖고 그냥 꾸준히 한다고 뭐가 달라질 거 같진 않거든요. 그래서 제가 생각하기에 가장 좋은 방법들을 알려드리고 있는 거고, 이게 제가 생각하는 어떤 현실이라고 저는 생각을 하고 있습니다.”",
            "챌린지 관련 당부입니다. “1단계 2단계에 있으신 분들은 제 챌린지를 신청을 하시면 안 돼요. 제 챌린지에서 제가 핵심으로 가르쳐 드리는 게 시장이랑 수요에 대한 것들이거든요. 근데 이것들은 내가 그래도 어느 정도 영상을 올려보고 좀 스킬들이 익숙해져야 들을 만한 것들이에요.” “어느 정도 내가 영상을 찍는 데 익숙해지면 그때 오시는 걸 저는 추천을 드리고요.”",
        ],
        "s7_title": "제작 방식·출처·원문 자막",
        "s7_p": [
            "1920×1080 가로 토킹헤드입니다. 회색 벽을 배경으로 검은 티셔츠의 화자가 초록 링 마이크 앞에 앉아 가운데를 차지하고, 화면 왼쪽 위에 <b>1~4단계</b> 진행 칩이 계속 떠 있습니다. 중간중간 어두운 질감 배경 위에서 화자가 오른쪽 작은 창으로 이동하고, 왼쪽에 슬라이드가 나옵니다: 4단계 카드, ‘쪽팔리고 허접한 기간’ 그래프, 리드 호프만·모니시 파브라이 인용 카드(인물 사진 포함), 초반 영상 썸네일 3종(조회수 1.3천·1.4천회), 비즈카페 영상 카드, 편집 스타일·마이크 구도·뒷 배경 카드, 비즈카페·Dan Koe → 애드 매칭 화면, 그리고 4단계 카드.",
            "유튜브 설명란·태그·공개 챕터는 비어 있습니다. 이 페이지의 7개 섹션 구분은 화자 발화의 단계 전환(0:33 / 1:47 / 2:43 / 4:20 / 6:20)을 기준으로 했습니다.",
        ],
        "s7_metrics_title": "자동 분해 결과",
        "s7_metrics": table(["항목", "값"],
            [["길이 · 해상도 · fps", "448.4초 · 1920×1080 · 30fps (16:9)"],
             ["샷 수", "{SHOTS}"],
             ["자동 추정 제작 방식", "{VERDICT} — 신뢰도 {CONF} (픽셀 통계만 사용, VLM 미사용)"],
             ["검출된 오버레이", "자막 · 타이틀 · 텍스트 라벨 · 정적 그래픽"],
             ["오디오", "라우드니스 {LOUD} dBFS · 피크 {PEAK} dBFS · 음성 {VOICE}% 구간{SFX}"]]),
        "s7_note": "<b>자동 분류는 참고용입니다.</b> 실제는 실사 토킹헤드 + 슬라이드 그래픽인데, 픽셀 통계 기반 분류기가 3D 67% / 코드·템플릿 26% / AI 6%로 읽었습니다. 이 페이지에는 영상 프레임을 싣지 않고, 모든 도판을 사진·인물 없이 SVG로 다시 그렸습니다(초상권). 인용 카드의 인물 사진도 그리지 않고 이름만 표기합니다.",
        "s7_sources": [
            "원본 영상: <a href='https://youtu.be/EcxWXYKjtmc' target='_blank' rel='noopener'>https://youtu.be/EcxWXYKjtmc</a> — 애드(ED) 「2027년 초간단 유튜브 가이드 (단계대로만 따라 하세요)」, 2026.11.13 공개, 7:28.",
            "영상에 등장하는 이름·채널: 리드 호프만(링크드인 창업자) · 모니시 파브라이(‘인도의 워런 버핏’) · 쿠팡 · BZCF 비즈카페 · Dan Koe.",
            "이 페이지는 공부 목적의 비공식 해부이며 애드(ED)와 무관합니다. ‘9일 만에 수익 창출’, ‘113명’, ‘조회수 400배·500배’ 등은 화자 발언과 화면 표시 인용이며 독립 검증하지 않았습니다.",
            "모든 시각 자료는 원본 영상의 슬라이드·그래픽을 사진이나 인물 없이 SVG로 다시 그린 것입니다. 원본 mp4는 이 사이트에 호스팅하지 않으며, 권리자의 요청이 있으면 게시를 중단하겠습니다.",
        ],
        "transcript_title": "원문 자막 (한국어)",
        "transcript_note": "영상의 한국어 자동 자막을 문단 단위로 정리한 원문입니다. 자동 자막이라 오인식이 있을 수 있으니 본문과 대조해 읽으세요. 자동 자막의 ‘뷰티 카페’·‘덴코’는 화면 기준 BZCF 비즈카페 · Dan Koe입니다.",
        "footer_left": "원본 영상: <a href='https://youtu.be/EcxWXYKjtmc' target='_blank' rel='noopener'>애드(ED)</a><br>영상 해부 · 정리: dogebi",
        "footer_right": "수치는 영상 화면 표시 인용이며 독립 검증하지 않았습니다.<br>2026.12.18 · 스냅샷",
    },
    "en": {
        "lang": "en", "name": "English", "home": "../", "prefix": "../",
        "title": "ED's “2027 super-simple YouTube guide” — a 7:28 video torn down",
        "desc": "Teardown of ED's 7:28 Korean talking-head video: a four-step roadmap — upload one video (Reid Hoffman), upload steadily, market and demand, and video quality as re-assembling borrowed parts. 113 beginners in a challenge, monetisation in 9 days.",
        "topbar": "Video teardown note / 2026.12.18",
        "kicker": "Video teardown · YouTube guide · Four-step roadmap",
        "h1": "A 2027 super-simple<br><em>YouTube guide</em> —<br>four steps",
        "lede": "A 7:28 video published by ED (애드) on 13 November 2026. Not “how to edit, which camera” but YouTube as a <b>big strategy</b>, in four steps: <b>upload one video → upload steadily → market and demand → video quality</b>. He says this roadmap got him <b>monetised in nine days</b>, and that data from <b>113 beginners</b> he helped in a recent challenge shows it works.",
        "meta": [
            ("Source", "애드(ED)<br>“2027년 초간단 유튜브 가이드 (단계대로만 따라 하세요)”"),
            ("Published", "2026.11.13 · 18,526 views (at capture)"),
            ("Video", "7:28 (448.4 s) · 1920×1080 30 fps · 16:9"),
            ("Public chapters", "None — description, tags and chapters are all empty. Sections here follow the speaker."),
        ],
        "toc": ["At a glance", "Step 1 — Upload one video", "Step 2 — Upload steadily", "Step 3 — Market and demand", "Step 4 — Video quality", "Closing — Reality and a challenge warning", "Production, sources, transcript"],
        "kpis": [("7:28", "Runtime (448.4 s)"), ("4 steps", "Upload one · steady volume · market & demand · quality"), ("9 days", "From zero to monetisation on this roadmap (his claim)"), ("113", "Beginners he helped in a challenge")],
        "s1_title": "At a glance",
        "s1_p": [
            "“Today I want to talk about a YouTube guide. Personally, with this roadmap, and with a bit of luck, I got monetised in nine days. But most methods don't work for everyone.” So he looked at growth data from <b>113</b> people who had just started YouTube in a recent challenge and confirmed “this roadmap does work to some degree.”",
            "“It's not about how to edit or which camera to use — think of it as a big strategy.” There are four steps; “if you're new to YouTube, just follow step 1 onward.”",
        ],
        "s1_claims_title": "What the video claims · how this page treats it",
        "s1_claims": table(
            ["Claim", "Evidence in the video", "How this page treats it"],
            [["Monetised in nine days on this roadmap", "0:04–0:12 narration · 1–4 step chips at top-left", "Speaker's claim, unverified"],
             ["Data from 113 challenge beginners confirms it", "0:12–0:33 narration", "Speaker's claim, unverified"],
             ["The roadmap is four strategic steps, not an editing class", "0:22–0:36 four step cards → 1–4 chips", "Screen and narration quote"],
             ["Step 1 is uploading one video — the first one should be embarrassing", "0:33–1:47 Reid Hoffman card + “embarrassing, humble period” chart", "Screen and narration quote"],
             ["Step 2 is volume — at first volume is proportional to skill", "1:47–2:43 narration", "Speaker's claim"],
             ["For topic bottlenecks, borrow topics from channels you watch and add your view", "2:27–2:43 narration", "Speaker's advice"],
             ["Realising market and demand grew views 400–500×", "2:43–3:55 Bizcafe popular-video example + own videos at 1.3k/1.4k views", "Speaker's experience, unverified"],
             ["In step 4 quality means carrying viewers' needs, not pretty editing", "4:20–4:33 narration", "Speaker's definition"],
             ["Channels ahead are the textbook — Coupang, Pabrai quotes", "4:33–5:25 Mohnish Pabrai quote cards", "Screen and narration quote"],
             ["Re-assemble good parts — editing style, mic framing, background", "5:25–6:20 three cards + Bizcafe & Dan Koe → ED screen", "Screen and narration quote"],
             ["Channel motto is telling reality; step 1–2 people shouldn't apply to his challenge", "6:20–7:28 narration", "Speaker's statement"]]
        ),
        "s1_diag_cap": "The video's 4-step cards and speech redrawn as a roadmap diagram.",
        "s1_diag_aria": "Four-step roadmap: upload one, upload steadily, market and demand, video quality",
        "rm_sub": "2027 super-simple YouTube guide · four steps",
        "rm_steps": [("Step 1", "Upload one"), ("Step 2", "Upload steadily"), ("Step 3", "Market & demand"), ("Step 4", "Video quality")],
        "rm_note": "Step names taken from the on-screen 1–4 chips and the narration (1:47, 2:43, 4:20)",
        "s2_title": "Step 1 — Upload one video",
        "s2_p": [
            "“Step 1 is uploading one video. Most people can't even upload one video. It's a cliché, but starting is half the battle.” If you've never uploaded a video, “forget everything about how to do YouTube well, including advice from me. And pour everything you have into uploading that one video.”",
            "The choice is binary: “wait until it's perfect, or upload something embarrassing and humble and start.” He quotes LinkedIn founder <b>Reid Hoffman</b>: “If your first product isn't embarrassing, you launched too late.” “If your first video isn't embarrassing or humble, you uploaded it too late. Focus on the act of uploading one video.”",
        ],
        "s2_diag_cap": "The step-1 chart (red dashed early phase, green rising curve) redrawn — first the “embarrassing, humble period”, then it breaks out.",
        "s2_diag_aria": "Chart: an embarrassing, humble early period, then a green curve rises sharply",
        "cv_sub": "Step 1 · on-screen chart redrawn",
        "cv_hump": "impossible",
        "cv_late": "then it breaks out",
        "cv_bracket": "embarrassing, humble period",
        "cv_note": "From the chart around 1:18 (red dashed hump · green curve) and narration",
        "s3_title": "Step 2 — Upload steadily",
        "s3_p": [
            "“Second, upload consistently and a lot. The key here is not quality but just uploading a lot of videos. Because at first, <b>volume is proportional to skill</b>.” The same goes for games and exercise.",
            "The point of this stage is not strategy: “get better at speaking, get used to how you look on camera, get familiar with your editing tool. Or these days AI does the editing. Whatever it is, focus on <b>getting familiar</b>.”",
            "The bottleneck most people hit is “what do I even talk about?” His fix: “<b>There are YouTubers you watch often. They talk about certain topics. Take those topics as they are</b> and add your own thoughts, perspective and experience. Then you'll at least never run out of topics.”",
        ],
        "s4_title": "Step 3 — Market and demand",
        "s4_p": [
            "“Third, install the concept of market and demand.” He's obsessed with it because “views exploded after I realised it.” At first he believed “if I make good videos, YouTube spreads them to everyone,” which is what he thought when he started 1인기업가 애드 two years ago.",
            "“But no matter how well I made the videos, views couldn't pass 1,000–2,000.” So instead of videos he thought were good, he looked at <b>topics people liked</b>. “There was a channel called Bizcafe… I clicked its popular videos and copied the topics of videos that did well. Then views hit 400k, 500k.”",
            "“The funny thing — did I put more effort into the 400k, 500k videos? No. The same effort as the 1,000, 2,000 ones. Yet views were 400×, 500×.” He realised “YouTube isn't all quality” and, studying YouTube, that the something was <b>market and demand</b>. Not “copy trending topics unconditionally”, but “at least know what topics people in your category like and what expressions they react to.”",
        ],
        "s4_diag_cap": "The comparison around 3:40–3:50 redrawn — same effort, 1.3–1.4k views versus 400–500k.",
        "s4_diag_aria": "Bar comparison: my videos 1.3–1.4k views vs popular topics 400–500k, 400–500 times",
        "rt_sub": "Same effort, different views · on-screen numbers",
        "rt_a": "My videos (before step 3)",
        "rt_av": "1.3–1.4k views",
        "rt_b": "Video on a popular topic",
        "rt_bv": "400–500k views",
        "rt_delta": "400–500×",
        "rt_note": "Figures exactly as narrated at 3:38–3:50 and shown at 192 s / 200 s (“1.3k views / 1.4k views”)",
        "s5_title": "Step 4 — Video quality",
        "s5_p": [
            "“Step 4 is raising video quality. By quality I don't mean pretty editing — it's closer to <b>the ability to carry viewers' needs in your video</b>.”",
            "“The easiest, fastest way to raise it is <b>watching many channels ahead of you</b>.” High views mean viewers' needs are in those videos; apply that to yours and views get more likely to rise. “Someone ahead is the textbook itself, in YouTube and in business.” Coupang set its goal as “becoming Korea's Amazon”; ‘India's Warren Buffett’ Mohnish Pabrai says — and the video puts it on screen: “I am a shameless copier. Not standing on the shoulders of giants in investing is foolish. Many smart people — though many are gone — did the hard work. There is no one smart enough to sit alone and reinvent everything.”",
            "“Trying to build everything from zero is arrogant. An individual isn't that smart.” So “pick what works, to my taste, and re-assemble it in my own style”: if someone's editing looks good, take it; if their mic framing looks good, take it; if their background looks good, take it. “Not copy-and-paste as is — take the parts that look good to me and suit me, and make your own combination.”",
            "His own case: “When I did 1인기업가 애드, I copied a lot from BZCF Bizcafe videos and from Dan Koe's camera framing. The combination of the two made views explode.”",
        ],
        "s5_diag1_cap": "The three cards around 5:40 (editing style · mic framing · background) redrawn — take only the parts that look good and re-assemble your own video.",
        "s5_diag1_aria": "Editing style, mic framing and background picked and reassembled into my own video",
        "cd_sub": "Re-assemble what works · on-screen cards redrawn",
        "cd_labels": ["Editing style", "Mic framing", "Background"],
        "cd_result": "My own video",
        "cd_note1": "Not copy-and-paste as is — only the parts that suit me",
        "cd_note2": "From the 5:38–5:50 narration and the three cards",
        "s5_diag2_cap": "The “copied → ED” screen around 6:08 redrawn — BZCF Bizcafe videos and Dan Koe's camera framing, combined.",
        "s5_diag2_aria": "Copying BZCF Bizcafe videos and Dan Koe's camera framing into ED videos",
        "wv_sub": "Copy and combine · on-screen matching redrawn",
        "wv_rows": [("BZCF Bizcafe", "popular topics, editing"), ("Dan Koe", "camera framing")],
        "wv_dst": "애드 (1인기업가 애드)",
        "wv_note": "Auto-caption hears ‘beauty cafe’ and ‘Denko’, but the on-screen cards and channels are BZCF Bizcafe and Dan Koe",
        "s6_title": "Closing — Reality and a challenge warning",
        "s6_p": [
            "“I don't love telling people to copy and take things either. Most people like the hopeful message that if you keep going your own way you'll succeed someday. But my channel's motto has always been to tell reality.”",
            "“I teach YouTube but I say making money on YouTube is brutally hard. However I think about it, just keeping at it alone the same way won't change anything. So I give the best methods I know, and that's the reality I see.”",
            "A note on his challenge: “if you're in step 1 or 2, don't apply to my challenge. The core of what I teach there is market and demand, and that's only listenable once you've uploaded some videos and your skills are familiar.” “Come once you're somewhat used to filming — that's what I recommend.”",
        ],
        "s7_title": "Production, sources, transcript",
        "s7_p": [
            "1920×1080 horizontal talking head. The speaker in a black T-shirt sits at a green-ringed mic before a grey wall, centred, with the <b>1–4 step</b> chips fixed at the top-left. Between times he moves to a small right-hand window on a dark textured background while slides appear on the left: four step cards, the “embarrassing, humble period” chart, Reid Hoffman and Mohnish Pabrai quote cards (with portrait photos), his early video thumbnails (1.3k, 1.4k views), a Bizcafe video card, the editing style / mic framing / background cards, the Bizcafe & Dan Koe → ED matching screen, and the four-step pills again.",
            "The YouTube description, tags and chapters are empty. This page's seven sections follow the speaker's step transitions (0:33 / 1:47 / 2:43 / 4:20 / 6:20).",
        ],
        "s7_metrics_title": "Automatic shot breakdown",
        "s7_metrics": table(["Item", "Value"],
            [["Runtime · size · fps", "448.4 s · 1920×1080 · 30 fps (16:9)"],
             ["Shots", "{SHOTS}"],
             ["Auto production guess", "{VERDICT} — confidence {CONF} (pixel statistics only, no VLM)"],
             ["Overlay detection", "Subtitles · title · text labels · static graphics"],
             ["Audio", "loudness {LOUD} dBFS · peak {PEAK} dBFS · voice {VOICE}% of duration{SFX}"]]),
        "s7_note": "<b>The automatic classification is only a hint.</b> The actual video is a live-action talking head plus slide graphics, yet the pixel-statistics classifier read it as 3D 67% / code·template 26% / AI 6%. No video frames are shipped here — every drawing is an SVG redraw with no photo or person (portrait rights); quote-card portraits are replaced by names.",
        "s7_sources": [
            "Original video: <a href='https://youtu.be/EcxWXYKjtmc' target='_blank' rel='noopener'>https://youtu.be/EcxWXYKjtmc</a> — 애드(ED), “2027년 초간단 유튜브 가이드 (단계대로만 따라 하세요)”, published 2026.11.13, 7:28.",
            "Names and channels cited: Reid Hoffman (LinkedIn) · Mohnish Pabrai (‘India's Warren Buffett’) · Coupang · BZCF Bizcafe · Dan Koe.",
            "This page is an unofficial study teardown, unaffiliated with ED. ‘Monetised in nine days’, ‘113 people’, ‘views 400×·500×’ are the speaker's claims and on-screen figures, not independently verified.",
            "Every visual is an SVG redraw of the video's slides and graphics, with no photo or person. The original mp4 is not hosted here; the page will be taken down on a rights holder's request.",
        ],
        "transcript_title": "Original transcript (Korean)",
        "transcript_note": "The Korean auto-caption, split into paragraphs as the original text. Auto-captions can mishear; compare with the body. The auto-caption's ‘beauty cafe’ and ‘Denko’ are BZCF Bizcafe and Dan Koe per the screen.",
        "footer_left": "Source video: <a href='https://youtu.be/EcxWXYKjtmc' target='_blank' rel='noopener'>애드(ED)</a><br>Teardown · Notes: dogebi",
        "footer_right": "Figures are quoted from the video and not independently verified.<br>2026.12.18 · snapshot",
    },
    "zh": {
        "lang": "zh", "name": "中文", "home": "../", "prefix": "../",
        "title": "ED「2027 超简 YouTube 指南（照着步骤做就行）」——7 分 28 秒视频拆解",
        "desc": "拆解 ED 的 7 分 28 秒韩语口播视频：四步路线图——先上传一条（Reid Hoffman）、持续大量上传、市场与需求、把视频质量看作重组别人的优点。挑战中帮助 113 名新手，9 天开通收益。",
        "topbar": "视频拆解笔记 / 2026.12.18",
        "kicker": "视频拆解 · YouTube 指南 · 四步路线图",
        "h1": "2027 超简<br><em>YouTube 指南</em>——<br>四个步骤",
        "lede": "这是 애드(ED) 于 2026 年 11 月 13 日发布的 7 分 28 秒视频。不是“怎么剪辑、用什么相机”，而是把 YouTube 当作<b>大战略</b>，分四步：<b>上传一条 → 持续大量上传 → 市场与需求 → 视频质量</b>。他说靠这份路线图<b>9 天就开通了收益</b>，并在最近挑战中帮助的 <b>113 名</b>新手数据里确认它确实有效。",
        "meta": [
            ("原视频", "애드(ED)<br>「2027년 초간단 유튜브 가이드 (단계대로만 따라 하세요)」"),
            ("发布", "2026.11.13 · 18,526 次观看（抓取时）"),
            ("视频", "7:28（448.4 秒）· 1920×1080 30fps · 16:9"),
            ("公开章节", "无——简介、标签、章节均为空。本页划分依据讲述者的发言"),
        ],
        "toc": ["速览", "第 1 步——先上传一条", "第 2 步——持续大量上传", "第 3 步——市场与需求", "第 4 步——视频质量", "收尾——现实与挑战提醒", "制作方式·来源·原文"],
        "kpis": [("7:28", "片长（448.4 秒）"), ("4 步", "上传一条 · 持续上传 · 市场与需求 · 视频质量"), ("9 天", "靠这份路线图开通收益（本人说法）"), ("113 人", "挑战中帮助的 YouTube 新手数")],
        "s1_title": "速览",
        "s1_p": [
            "“今天想聊聊 YouTube 指南。我个人靠这份路线图，运气也不错，9 天就开通了收益。但其实大多数方法并不是对所有人都有效的。”于是他看了最近挑战里刚开始做 YouTube 的 <b>113 人</b>的成长数据，确认“这份路线图还确实有点用”。",
            "“不是讲怎么剪辑、该用什么相机，请把它当成一个宏大的战略。”一共四步，“如果你是第一次做 YouTube，就从第 1 步开始一步步来。”",
        ],
        "s1_claims_title": "视频主张 · 本页处理方式",
        "s1_claims": table(
            ["主张", "片中依据", "本页处理"],
            [["靠这份路线图 9 天开通收益", "0:04–0:12 旁白 · 左上角 1~4 步进度标签", "讲述者说法，未验证"],
             ["挑战中 113 名新手的数据也印证有效", "0:12–0:33 旁白", "讲述者说法，未验证"],
             ["路线图是四步战略，不是剪辑课", "0:22–0:36 四张步骤卡 → 1~4 标签", "引用画面与旁白"],
             ["第 1 步是先上传一条，第一条就该丢脸", "0:33–1:47 Reid Hoffman 卡片 +“丢脸、简陋的时期”图表", "引用画面与旁白"],
             ["第 2 步是量——初期量与实力成正比", "1:47–2:43 旁白", "讲述者主张"],
             ["选题瓶颈：借常看频道的话题，加上自己的观点", "2:27–2:43 旁白", "讲述者建议"],
             ["理解市场与需求后播放量涨了 400~500 倍", "2:43–3:55 商务咖啡热门视频例子 + 自己视频 1.3 千/1.4 千播放画面", "讲述者经历，未验证"],
             ["第 4 步的质量指把观众需求装进视频的能力，不是漂亮剪辑", "4:20–4:33 旁白", "讲述者的定义"],
             ["领先的频道就是教科书——Coupang、Pabrai 引用", "4:33–5:25 Mohnish Pabrai 引用卡", "引用画面与旁白"],
             ["把好的部分重组——剪辑风格、麦克风构图、背景", "5:25–6:20 三张卡片 + 商务咖啡·Dan Koe → ED 画面", "引用画面与旁白"],
             ["频道宗旨是讲现实；第 1、2 步的人别申请挑战", "6:20–7:28 旁白", "讲述者发言"]]
        ),
        "s1_diag_cap": "按片中 4 级卡片与发言重绘的路线图。",
        "s1_diag_aria": "四步路线图：上传一条、持续上传、市场与需求、视频质量",
        "rm_sub": "2027 超简 YouTube 指南 · 四步",
        "rm_steps": [("第 1 步", "上传一条"), ("第 2 步", "持续上传"), ("第 3 步", "市场与需求"), ("第 4 步", "视频质量")],
        "rm_note": "步骤名称取自画面 1~4 标签与发言（1:47、2:43、4:20）",
        "s2_title": "第 1 步——先上传一条",
        "s2_p": [
            "“第 1 步是上传一条。大多数人连一条都上传不了。话很老套，但开始就是一半。”如果你从没上传过视频，“包括我在内，所有教你怎么做好 YouTube 的东西全都忘掉，然后把全部力气砸在这第一条上传上。”",
            "选择只有两个：“等到完美再传，还是哪怕丢脸、简陋也先上传开始。”他引用 LinkedIn 创始人 <b>Reid Hoffman</b> 的话：“如果你的第一个产品不让你丢脸，那你发布得太晚了。”“第一条视频不简陋、不丢脸，就是上传得太晚了。所以先把‘上传一条’这个动作本身当成重点。”",
        ],
        "s2_diag_cap": "按第 1 步的图表（红色虚线早期阶段、绿色上升曲线）重绘——先是“丢脸简陋的时期”，之后才爆。",
        "s2_diag_aria": "图表：前期是丢脸简陋的时期，然后绿色曲线急速上升",
        "cv_sub": "第 1 步 · 画面图表重绘",
        "cv_hump": "不可能",
        "cv_late": "某个瞬间会爆",
        "cv_bracket": "丢脸、简陋的时期",
        "cv_note": "按 1:18 附近的图表（红色虚线拱形·绿色曲线）与旁白整理",
        "s3_title": "第 2 步——持续大量上传",
        "s3_p": [
            "“第二步是持续大量上传。核心不是视频质量，而是先把视频大量传出去。因为初期<b>量与实力成正比</b>。”游戏和运动也一样。",
            "这个阶段的目的不是策略：“只是把话说得更好，习惯镜头里自己的样子，熟悉剪辑工具。或者现在 AI 也能帮你剪。总之重点在<b>熟悉</b>。”",
            "最多人卡的瓶颈是“那该讲什么？”他的办法是：“<b>你常看的 YouTuber 都有他们讲的话题，把那个原样拿来</b>，再加上自己的想法、视角、经验就行。这样至少不会缺选题。”",
        ],
        "s4_title": "第 3 步——市场与需求",
        "s4_p": [
            "“第三步是装上市场与需求这个概念。”他执着于此，是因为“明白这个之后我的播放量才开始爆发”。最初他以为“只要视频做好，YouTube 会自动把它推给所有人”，那是两年前刚开始做「1인기업가 애드」时的想法。",
            "“但不管我把视频做得多好，播放量就是过不了 1,000、2,000。”于是他不看自己觉得好的视频，而看<b>人们喜欢的视频选题</b>。“有个叫商务咖啡的频道……我点开它的热门视频，把做得好的选题照做了一遍。结果播放量直接到 40 万、50 万。”",
            "“有趣的是，我在那些 40 万、50 万的视频上花了更多功夫吗？没有。和 1,000、2,000 播放时花的功夫差不多。但播放量是 400 倍、500 倍。”从那以后他明白“YouTube 不只是质量”，研究之后知道那个东西叫<b>市场与需求</b>。但不是“无脑照搬热门选题”，而是“至少要知道我这一类目里人们喜欢什么话题、对什么表达有反应”。",
        ],
        "s4_diag_cap": "按 3:40–3:50 的比较（相同的功夫，1.3~1.4 千 vs 40~50 万）重绘。",
        "s4_diag_aria": "柱状比较：我的视频 1.3~1.4 千播放 vs 热门选题 40~50 万播放，400~500 倍",
        "rt_sub": "同样的功夫，不同的播放量 · 画面数字",
        "rt_a": "我的视频（第 3 步之前）",
        "rt_av": "1.3~1.4 千播放",
        "rt_b": "热门选题的视频",
        "rt_bv": "40~50 万播放",
        "rt_delta": "400~500 倍",
        "rt_note": "数字照搬 3:38–3:50 的旁白与 192·200 秒画面（“1.3 千播放 / 1.4 千播放”）",
        "s5_title": "第 4 步——视频质量",
        "s5_p": [
            "“第 4 步是提高视频质量。我说的质量不是把剪辑做漂亮，而更接近<b>把观众的需求装进我的视频的能力</b>。”",
            "“提高质量最快最简单的方法，就是<b>大量看走在你前面的频道</b>。”播放量高说明观众的需求装在那条视频里，把它应用到自己的视频上，播放量高的概率自然更大。“走在你前面的人，在 YouTube 和生意里就是教科书本身。”例如 Coupang 把目标定成“成为韩国的亚马逊”；被称为‘印度沃伦·巴菲特’的 Mohnish Pabrai 说——画面把这句话打了出来：“我是不要脸的复制者。在投资界不站在巨人的肩膀上是愚蠢的。无数聪明人——尽管其中很多已经离世——做过艰难的工作。没有一个聪明到可以一个人坐着把一切都重新造出来。”",
            "“想从 0 开始把所有东西都造出来，我认为是傲慢。个人没那么聪明。”所以“把做得好的东西按我的口味挑出来，用自己的风格重新组装”：剪辑风格好看就拿来，麦克风构图好看就拿来，背景好看也拿来。“不是把他们的视频原样复制粘贴，而是把我觉得好看、适合我的部分拿来，做成自己的组合。”",
            "他自己的例子：“做「1인기업가 애드」时，我大量模仿 BZCF 商务咖啡的视频和 Dan Koe 的镜头构图。这两个组合起来用，播放量就爆了。”",
        ],
        "s5_diag1_cap": "按 5:40 附近的三张卡片（剪辑风格·麦克风构图·背景）重绘——只取好看的部分，重组为自己的视频。",
        "s5_diag1_aria": "剪辑风格、麦克风构图、背景挑出来重组成自己的视频",
        "cd_sub": "挑好的部分重组 · 画面卡片重绘",
        "cd_labels": ["剪辑风格", "麦克风构图", "背景"],
        "cd_result": "自己的视频",
        "cd_note1": "不是原样复制粘贴——只拿适合我的部分来组合",
        "cd_note2": "按 5:38–5:50 旁白与三张卡片整理",
        "s5_diag2_cap": "按 6:08 附近的“模仿 → ED”画面重绘——模仿 BZCF 商务咖啡的视频与 Dan Koe 的镜头构图再组合。",
        "s5_diag2_aria": "模仿 BZCF 商务咖啡视频与 Dan Koe 的镜头构图，组合成 ED 的视频",
        "wv_sub": "模仿再组合 · 6:08 画面重绘",
        "wv_rows": [("BZCF 商务咖啡", "热门选题、剪辑"), ("Dan Koe", "镜头构图")],
        "wv_dst": "애드（1인기업가 애드）",
        "wv_note": "自动字幕写成“뷰티 카페”“덴코”，但画面卡片与频道名是 BZCF 商务咖啡 · Dan Koe",
        "s6_title": "收尾——现实与挑战提醒",
        "s6_p": [
            "“我也不太喜欢叫人去模仿、去拿别人的东西。大多数人喜欢‘坚持走自己的路总有一天会成功’这种充满希望的话。可我频道的宗旨一直是告诉大家现实。”",
            "“我教 YouTube，但也说靠 YouTube 赚钱非常难。我怎么想都觉得，只靠自己一个人抱着想法坚持，不会有什么改变。所以我给出我认为最好的方法，这就是我认为的现实。”",
            "关于挑战的提醒：“处于第 1、2 步的人不要申请我的挑战。我在挑战里重点教的是市场与需求，而那些东西要等你上传过一些视频、技能熟悉之后才听得进去。”“等你拍视频稍微习惯了再来，这是我的建议。”",
        ],
        "s7_title": "制作方式·来源·原文",
        "s7_p": [
            "1920×1080 横屏口播。穿黑 T 恤的讲述者坐在灰色墙前、绿色光环麦克风前，居中；左上角一直挂着 <b>1~4 步</b>进度标签。中间会切换到深色质感背景，讲述者缩到右侧小窗，左侧出现幻灯片：四级步骤卡、“丢脸简陋的时期”图表、Reid Hoffman 与 Mohnish Pabrai 的引用卡（含人物照片）、早期视频缩略图 3 张（1.3 千·1.4 千播放）、商务咖啡视频卡、剪辑风格/麦克风构图/背景三卡、商务咖啡与 Dan Koe → 作者的匹配画面，以及四级步骤卡。",
            "YouTube 简介、标签、公开章节均为空。本页的 7 个段落按讲述者步骤切换（0:33 / 1:47 / 2:43 / 4:20 / 6:20）划分。",
        ],
        "s7_metrics_title": "自动分解结果",
        "s7_metrics": table(["项目", "数值"],
            [["时长 · 分辨率 · 帧率", "448.4 秒 · 1920×1080 · 30fps（16:9）"],
             ["镜头数", "{SHOTS}"],
             ["自动推断制作方式", "{VERDICT}——置信度 {CONF}（仅像素统计，未用 VLM）"],
             ["检测到的叠加层", "字幕 · 标题 · 文字标签 · 静态图形"],
             ["音频", "响度 {LOUD} dBFS · 峰值 {PEAK} dBFS · 人声占 {VOICE}% 时长{SFX}"]]),
        "s7_note": "<b>自动分类仅供参考。</b>实际是实拍口播 + 幻灯片图形，但像素统计分类器读成了 3D 67% / 代码·模板 26% / AI 6%。本页不放任何视频帧，所有图都重绘为无照片、无人物的 SVG（肖像权）；引用卡的人物照片也不画，只标名字。",
        "s7_sources": [
            "原视频：<a href='https://youtu.be/EcxWXYKjtmc' target='_blank' rel='noopener'>https://youtu.be/EcxWXYKjtmc</a>——애드(ED)「2027년 초간단 유튜브 가이드 (단계대로만 따라 하세요)」，2026.11.13 发布，7:28。",
            "片中出现的名字与频道：Reid Hoffman（LinkedIn 创始人）· Mohnish Pabrai（“印度沃伦·巴菲特”）· Coupang · BZCF 商务咖啡 · Dan Koe。",
            "本页为学习目的的非官方拆解，与 ED 无关。“9 天开通收益”“113 人”“播放量 400 倍·500 倍”等是讲述者发言与画面数字，未独立验证。",
            "所有画面都是将原视频的幻灯片与图形重绘的无照片、无人物 SVG。本网站不托管原 mp4；如权利方提出要求，将停止发布本页。",
        ],
        "transcript_title": "原文字幕（韩语）",
        "transcript_note": "视频的韩语自动字幕按段落整理的原文。自动字幕可能有误听，请与正文对照阅读。自动字幕里的“뷰티 카페”“덴코”按画面应为 BZCF 商务咖啡与 Dan Koe。",
        "footer_left": "原视频：<a href='https://youtu.be/EcxWXYKjtmc' target='_blank' rel='noopener'>애드(ED)</a><br>拆解 · 整理：dogebi",
        "footer_right": "数值引用自视频画面，未经独立验证。<br>2026.12.18 · 快照",
    },
    "ja": {
        "lang": "ja", "name": "日本語", "home": "../", "prefix": "../",
        "title": "ED「2027 年超簡単 YouTube ガイド（手順どおりに） 」— 7 分 28 秒の動画解剖",
        "desc": "ED の 7 分 28 秒韓国語トーキングヘッド動画を解剖：4 段階ロードマップ——まず 1 本上げる（Reid Hoffman）、続けて大量に上げる、市場と需要、動画のクオリティは借り物の再組み立て。チャレンジで 113 人の初心者を支援、9 日で収益化。",
        "topbar": "動画解剖ノート / 2026.12.18",
        "kicker": "動画解剖 · YouTube ガイド · 4 段階ロードマップ",
        "h1": "2027 年、超簡単な<br><em>YouTube ガイド</em>——<br>4 つの段階",
        "lede": "애드(ED) が 2026 年 11 月 13 日に公開した 7 分 28 秒の動画です。「編集をどうする、どのカメラを使う」ではなく、<b>大きな戦略</b>としての YouTube を <b>まず 1 本上げる → 続けて大量に上げる → 市場と需要 → 動画のクオリティ</b>の 4 段階に整理します。このロードマップで<b>9 日で収益化</b>したといい、最近のチャレンジで手伝った <b>113 人</b>の初心者のデータでも効くと確認したそうです。",
        "meta": [
            ("元動画", "애드(ED)<br>「2027년 초간단 유튜브 가이드 (단계대로만 따라 하세요)」"),
            ("公開", "2026.11.13 · 18,526 回視聴（取得時点）"),
            ("動画", "7:28（448.4 秒）· 1920×1080 30fps · 16:9"),
            ("公開チャプター", "なし —— 説明・タグ・チャプターはすべて空。本ページの区分は話者の発言に基づく"),
        ],
        "toc": ["ひと目で", "第 1 段階——まず 1 本上げる", "第 2 段階——続けて大量に上げる", "第 3 段階——市場と需要", "第 4 段階——動画のクオリティ", "まとめ——現実とチャレンジの注意", "制作方法・出典・原文"],
        "kpis": [("7:28", "尺（448.4 秒）"), ("4 段階", "1 本上げる・続けて・市場と需要・クオリティ"), ("9 日", "このロードマップで収益化（本人の主張）"), ("113 人", "チャレンジで手伝った YouTube 初心者")],
        "s1_title": "ひと目で",
        "s1_p": [
            "「今日は YouTube ガイドについて話します。私はこのロードマップで、運よく 9 日で収益化できました。でも、ほとんどの方法は誰にでも効くわけではないんです」。そこで最近のチャレンジで YouTube を始めたばかりの <b>113 人</b>の成長データを見て、「このロードマップがある程度効くな」と確認して共有するといいます。",
            "「編集をどうする、どのカメラを使うといった内容ではなく、大きな戦略だと思ってください」。段階は 4 つで、「YouTube が初めてなら 1 段階から順にやればいい」とのことです。",
        ],
        "s1_claims_title": "動画の主張 · 本ページでの扱い",
        "s1_claims": table(
            ["主張", "動画内の根拠", "本ページの扱い"],
            [["このロードマップで 9 日で収益化", "0:04–0:12 ナレーション · 左上の 1〜4 段階チップ", "話者の主張、未検証"],
             ["チャレンジの初心者 113 人のデータでも効いた", "0:12–0:33 ナレーション", "話者の主張、未検証"],
             ["ロードマップは 4 段階の戦略で、編集講座ではない", "0:22–0:36 4 枚のステップカード → 1〜4 チップ", "画面とナレーションを引用"],
             ["第 1 段階は 1 本上げること——最初の 1 本は恥ずかしいべき", "0:33–1:47 Reid Hoffman カード＋「恥ずかしく粗末な期間」グラフ", "画面とナレーションを引用"],
             ["第 2 段階は量——初期は量が実力に比例する", "1:47–2:43 ナレーション", "話者の主張"],
             ["ネタの詰まりは、よく見る YouTuber の話題＋自分の視点・経験", "2:27–2:43 ナレーション", "話者の助言"],
             ["市場と需要に気づいて再生数が 400〜500 倍になった", "2:43–3:55 ビズカフェの人気動画例＋自分の動画 1.3 千/1.4 千回の画面", "話者の経験、未検証"],
             ["第 4 段階のクオリティは編集ではなく、視聴者のニーズを載せる力", "4:20–4:33 ナレーション", "話者の定義"],
             ["先を行くチャンネルが教科書——Coupang・Pabrai の引用", "4:33–5:25 Mohnish Pabrai 引用カード", "画面とナレーションを引用"],
             ["良い部分だけ選んで再組み立て——編集スタイル・マイク構図・背景", "5:25–6:20 3 枚のカード＋ビズカフェ・Dan Koe → ED の画面", "画面とナレーションを引用"],
             ["チャンネルのモットーは現実を伝えること、段階 1・2 の人はチャレンジ不要", "6:20–7:28 ナレーション", "話者の発言"]]
        ),
        "s1_diag_cap": "動画の 4 段階カードと発話を描き直したロードマップ図。",
        "s1_diag_aria": "4 段階ロードマップ：1 本上げる、続けて上げる、市場と需要、動画のクオリティ",
        "rm_sub": "2027 年超簡単 YouTube ガイド · 4 段階",
        "rm_steps": [("第 1 段階", "1 本上げる"), ("第 2 段階", "続けて上げる"), ("第 3 段階", "市場と需要"), ("第 4 段階", "クオリティ")],
        "rm_note": "段階名は画面の 1〜4 チップと発話（1:47、2:43、4:20）から",
        "s2_title": "第 1 段階——まず 1 本上げる",
        "s2_p": [
            "「第 1 段階は 1 本上げることです。ほとんどの人は 1 本すら上げられません。陳腐ですが、始めることが半分です」。YouTube に 1 本も上げたことがないなら、「私を含め、YouTube のうまいやり方を教えるものは全部忘れてください。そしてその 1 本のアップロードに全力を注ぐんです」。",
            "選択は二つ。「完璧になるまで上げないか、恥ずかしく粗末でも上げて始めるか」。LinkedIn 創業者 <b>Reid Hoffman</b> の言葉を引きます。「最初の製品が恥ずかしくないなら、出すのが遅すぎた」。 「最初の動画が粗末でも恥ずかしくもなければ、上げるのが遅すぎるんです。まずは 1 本上げるという行為そのものに集中してください」。",
        ],
        "s2_diag_cap": "第 1 段階のグラフ（赤い点線の期間・緑の上昇曲線）を描き直した図——最初は「恥ずかしく粗末な期間」、その後に伸びます。",
        "s2_diag_aria": "グラフ：最初は恥ずかしく粗末な期間、その後緑の曲線が急上昇する",
        "cv_sub": "第 1 段階 · 画面グラフの再現",
        "cv_hump": "不可能",
        "cv_late": "ある瞬間に伸びる",
        "cv_bracket": "恥ずかしく粗末な期間",
        "cv_note": "1:18 付近のグラフ（赤い点線のアーチ・緑の曲線）とナレーションを整理",
        "s3_title": "第 2 段階——続けて大量に上げる",
        "s3_p": [
            "「2 番目は続けて大量に上げることです。核心は動画のクオリティではなく、とにかくたくさん上げてみること。初期は<b>量が実力にそのまま比例する</b>からです」。ゲームや運動も同じです。",
            "この期間の目的は戦略ではありません。「ただ話がうまくなり、カメラに映る自分の見え方に慣れ、編集ツールに慣れること。最近は AI が編集してくれる場合もあります。何であれ<b>慣れること</b>に重点を置きます」。",
            "一番多くの人がぶつかる壁は「で、何を話すんだ？」です。答えは「<b>よく見る YouTuber が話している話題がありますよね。それをそのまま持ってきて</b>、自分なりの考え・視点・経験を添えればいい。そうすれば少なくともネタは尽きません」。",
        ],
        "s4_title": "第 3 段階——市場と需要",
        "s4_p": [
            "「3 番目は市場と需要という概念を身につけることです」。これに執着する理由は「これを理解してから再生数が爆発的に増えたから」。最初は「良い動画を作れば YouTube が勝手にみんなに広めてくれる」と思っていて、2 年前に「1인기업가 애드」を始めたときの考えでした。",
            "「でもどんなに良い動画を作っても再生数が 1,000〜2,000 を超えない」。そこで自分が良いと思う動画ではなく、<b>人が好きな動画の話題</b>を見始めます。「ビズカフェというチャンネルがあって……その人気動画をクリックして、伸びている話題をそのまま真似してみました。すると再生数が 40 万、50 万になったんです」。",
            "「面白いのは、その 40 万、50 万の動画に力を入れたのかというと、そうではない。1,000、2,000 のときと同じくらいの力です。それなのに再生数は 400 倍、500 倍」。そこから「YouTube はクオリティがすべてではない」と気づき、勉強してその正体が<b>市場と需要</b>だと知ります。ただし「伸びる話題を無条件に真似しろではない。少なくとも自分のカテゴリで人が好きな話題は何か、どんな表現に反応するかを知っておこう」という話です。",
        ],
        "s4_diag_cap": "3:40–3:50 の比較（同じ力で 1.3〜1.4 千回 vs 40〜50 万回）を描き直した図。",
        "s4_diag_aria": "棒グラフ比較：自分の動画 1.3〜1.4 千回 vs 人気の話題 40〜50 万回、400〜500 倍",
        "rt_sub": "同じ力、違う再生数 · 画面の数字",
        "rt_a": "自分の動画（第 3 段階の前）",
        "rt_av": "再生 1.3〜1.4 千回",
        "rt_b": "人気の話題の動画",
        "rt_bv": "再生 40〜50 万回",
        "rt_delta": "400〜500 倍",
        "rt_note": "3:38–3:50 のナレーションと 192・200 秒の画面（「1.3 千回 / 1.4 千回」）の数字そのまま",
        "s5_title": "第 4 段階——動画のクオリティ",
        "s5_p": [
            "「4 段階目は動画のクオリティを上げること。私が言うクオリティは、編集をきれいにしろという意味ではありません。<b>視聴者のニーズを動画に載せられる力</b>に近いです」。",
            "「それを上げる一番簡単で速い方法は<b>自分より先を行くチャンネルをたくさん見ること</b>」。再生数が高いのは視聴者のニーズがその動画に入っているからで、それを自分の動画に応用すれば再生数が伸びる確率は当然上がります。「先を行く人が YouTube やビジネスでは教科書そのものです」。例として Coupang は「韓国のアマゾンになる」を目標にし、『インドのウォーレン・バフェット』と呼ばれる Mohnish Pabrai はこう言いました（画面にも字幕で出ます）。「私は厚かましい模倣者だ。投資の世界で巨人の肩に乗らないのは愚かだ。多くの賢い人たちが——その多くはもう亡くなっているが——大変な仕事を成し遂げた。一人で座って全部を新しく作れるほど賢い人はいない」。",
            "「ゼロから全部作ろうとするのは傲慢だと思います。個人はそこまで賢くない」。だから「伸びているものを自分の好みで選び、自分のスタイルに組み直す」：編集スタイルが良ければ取り、マイク構図が良ければ取り、背景がかっこよければ取る。「そのままコピー＆ペーストしろではなく、自分が良いと思い自分に合う部分を持ってきて、自分の組み合わせを作る」という話です。",
            "本人の例：「『1인기업가 애드』のとき、BZCF ビズカフェの動画と Dan Koe のカメラ構図をよく模倣しました。この二つを組み合わせたら再生数がドカンと伸びたんです」。",
        ],
        "s5_diag1_cap": "5:40 付近の 3 枚のカード（編集スタイル・マイク構図・背景）を描き直した図——良い部分だけ選んで自分の動画に再構成します。",
        "s5_diag1_aria": "編集スタイル、マイク構図、背景を選んで自分の動画に再構成",
        "cd_sub": "良い部分を選んで再構成 · 画面カードの再現",
        "cd_labels": ["編集スタイル", "マイク構図", "背景"],
        "cd_result": "自分の動画",
        "cd_note1": "そのままコピーではなく——自分に合う部分だけを組み合わせる",
        "cd_note2": "5:38–5:50 のナレーションと 3 枚のカードを整理",
        "s5_diag2_cap": "6:08 付近の「模倣 → アッド」画面を描き直した図——BZCF ビズカフェの動画と Dan Koe のカメラ構図を模倣して組み合わせました。",
        "s5_diag2_aria": "BZCF ビズカフェの動画と Dan Koe のカメラ構図を模倣してアッドの動画に",
        "wv_sub": "模倣して組み合わせる · 6:08 画面の再現",
        "wv_rows": [("BZCF ビズカフェ", "人気動画の話題・編集"), ("Dan Koe", "カメラ構図")],
        "wv_dst": "애드（1인기업가 애드）",
        "wv_note": "自動字幕では「뷰티 카페」「덴코」だが、画面のカードとチャンネル名は BZCF ビズカフェ · Dan Koe",
        "s6_title": "まとめ——現実とチャレンジの注意",
        "s6_p": [
            "「私も模倣して持ってこいと言うのはあまり好きではありません。多くの人は『自分の道を続けていればいつか成功する』という希望的なメッセージを好みます。でも私のチャンネルのモットーはいつも現実を伝えることです」。",
            "「YouTube を教えますが、YouTube で稼ぐのは非常に厳しいと言います。どう考えても、一人で自分の考えだけで続けても何かが変わるとは思えない。だから私が思う一番良い方法を伝えていて、それが私の考える現実です」。",
            "チャレンジについての注意：「段階 1・2 の人は私のチャレンジに申し込まないでください。チャレンジの中心は市場と需要の話で、それはある程度動画を上げてスキルに慣れてからでないと聞き流せません」。「撮影に慣れた頃に来るのを勧めます」。",
        ],
        "s7_title": "制作方法・出典・原文",
        "s7_p": [
            "1920×1080 の横長トーキングヘッド。黒 T シャツの話者が灰色の壁、緑リングのマイクの前に座り中央に立ち、左上に <b>1〜4 段階</b>のチップが常に出ます。途中で暗い質感の背景に切り替わり、話者は右の小窓に移って左にスライドが出ます：4 枚のステップカード、「恥ずかしく粗末な期間」のグラフ、Reid Hoffman・Mohnish Pabrai の引用カード（人物写真付き）、初期動画のサムネイル 3 枚（1.3 千・1.4 千回）、ビズカフェの動画カード、編集スタイル・マイク構図・背景のカード、ビズカフェと Dan Koe → アッドの対応画面、そして 4 段階カード。",
            "YouTube の説明欄・タグ・公開チャプターは空です。本ページの 7 セクションは話者の段階切り替え（0:33 / 1:47 / 2:43 / 4:20 / 6:20）で区切りました。",
        ],
        "s7_metrics_title": "自動分解結果",
        "s7_metrics": table(["項目", "値"],
            [["尺 · 解像度 · fps", "448.4 秒 · 1920×1080 · 30fps（16:9）"],
             ["ショット数", "{SHOTS}"],
             ["制作方法の自動推定", "{VERDICT} — 信頼度 {CONF}（画素統計のみ、VLM 未使用）"],
             ["検出したオーバーレイ", "字幕 · タイトル · テキストラベル · 静的グラフィック"],
             ["音声", "ラウドネス {LOUD} dBFS · ピーク {PEAK} dBFS · 音声 {VOICE}% の区間{SFX}"]]),
        "s7_note": "<b>自動分類は参考値です。</b>実際は実写トーキングヘッド + スライドグラフィックですが、画素統計の分類器は 3D 67% / コード・テンプレート 26% / AI 6% と読みました。本ページは動画フレームを一切使わず、すべての図を写真・人物なしの SVG で描き直しています（肖像権）。引用カードの人物写真も描かず名前のみを記します。",
        "s7_sources": [
            "元動画：<a href='https://youtu.be/EcxWXYKjtmc' target='_blank' rel='noopener'>https://youtu.be/EcxWXYKjtmc</a> — 애드(ED)「2027년 초간단 유튜브 가이드 (단계대로만 따라 하세요)」、2026.11.13 公開、7:28。",
            "動画内の名前・チャンネル：Reid Hoffman（LinkedIn 創業者）· Mohnish Pabrai（『インドのウォーレン・バフェット』）· Coupang · BZCF ビズカフェ · Dan Koe。",
            "本ページは学習目的の非公式な解剖で、ED とは関係ありません。「9 日で収益化」「113 人」「再生数 400 倍・500 倍」などは話者の発言と画面の数字で、独自検証はしていません。",
            "すべての図は動画のスライド・グラフィックを写真・人物なしで SVG に描き直したものです。元の mp4 は本サイトでホストしていません。権利者の要請があれば公開を停止します。",
        ],
        "transcript_title": "原文字幕（韓国語）",
        "transcript_note": "動画の韓国語自動字幕を段落に分けた原文です。自動字幕は誤認識があるため、本文と照らして読んでください。自動字幕の「뷰티 카페」「덴코」は画面では BZCF ビズカフェと Dan Koe です。",
        "footer_left": "元動画：<a href='https://youtu.be/EcxWXYKjtmc' target='_blank' rel='noopener'>애드(ED)</a><br>解剖 · 整理：dogebi",
        "footer_right": "数値は動画の画面表示を引用したもので、独自検証はしていません。<br>2026.12.18 · スナップショット",
    },
}

ORDER = ["ko", "en", "zh", "ja"]
DIRS = {"ko": "", "en": "en/", "zh": "zh/", "ja": "ja/"}

METRICS = {
    "ko": {"SHOTS": "23개", "VERDICT": "CG/3D 67% · 코드/템플릿 26% · AI 영상 6%", "CONF": "0.500",
           "LOUD": "-17.8", "PEAK": "0.0", "VOICE": "51", "SFX": " · 피치 약 158.6Hz · SFX 후보 157개(모두 미확정 신호 후보)"},
    "en": {"SHOTS": "23", "VERDICT": "CG/3D 67% · code/template 26% · AI video 6%", "CONF": "0.500",
           "LOUD": "-17.8", "PEAK": "0.0", "VOICE": "51", "SFX": " · pitch ~158.6 Hz · 157 SFX candidates (all unconfirmed signal candidates)"},
    "zh": {"SHOTS": "23 个", "VERDICT": "CG/3D 67% · 代码/模板 26% · AI 视频 6%", "CONF": "0.500",
           "LOUD": "-17.8", "PEAK": "0.0", "VOICE": "51", "SFX": " · 音高约 158.6Hz · 音效候选 157 个（均未确定）"},
    "ja": {"SHOTS": "23", "VERDICT": "CG/3D 67% · コード/テンプレート 26% · AI 映像 6%", "CONF": "0.500",
           "LOUD": "-17.8", "PEAK": "0.0", "VOICE": "51", "SFX": " · ピッチ約 158.6Hz · SFX 候補 157 件（すべて未確定）"},
}


def transcript_paras():
    s = (BASE / "transcript.js").read_text(encoding="utf-8")
    paras = re.findall(r'"((?:[^"\\]|\\.)*)"', s)
    return [p.replace('\\"', '"') for p in paras]


def build_page(code):
    d = dict(CONFIG[code])
    for k, v in METRICS[code].items():
        d["s7_metrics"] = d["s7_metrics"].replace("{" + k + "}", v)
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
<div class="chartwrap">{roadmap_svg(d, d["s1_diag_aria"])}<p class="chartcap">{esc(d["s1_diag_cap"])}</p></div>
<h3>{esc(d["s1_claims_title"])}</h3>
{d["s1_claims"]}
</section>'''

    s2 = f'''<section id="s2">
<p class="kicker">02</p>
<h2>{esc(d["s2_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s2_p"])}
<div class="chartwrap">{curve_svg(d, d["s2_diag_aria"])}<p class="chartcap">{esc(d["s2_diag_cap"])}</p></div>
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
<div class="chartwrap">{ratio_svg(d, d["s4_diag_aria"])}<p class="chartcap">{esc(d["s4_diag_cap"])}</p></div>
</section>'''

    s5 = f'''<section id="s5">
<p class="kicker">05</p>
<h2>{esc(d["s5_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s5_p"])}
<div class="chartwrap">{cards_svg(d, d["s5_diag1_aria"])}<p class="chartcap">{esc(d["s5_diag1_cap"])}</p></div>
<div class="chartwrap">{weave_svg(d, d["s5_diag2_aria"])}<p class="chartcap">{esc(d["s5_diag2_cap"])}</p></div>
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
<h3>{esc(d["s7_metrics_title"])}</h3>
{d["s7_metrics"]}
<p class="small">{d["s7_note"]}</p>
{''.join(f'<p class="small">{p}</p>' for p in d["s7_sources"])}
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
