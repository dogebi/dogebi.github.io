#!/usr/bin/env python3
"""Build the 4-language teardown site for https://youtu.be/qFfcule74rc.
Paper editorial sheet (yt-video-teardown-site v1.7): all visuals inline SVG, no photos."""
import html
import pathlib
import re

BASE = pathlib.Path(__file__).resolve().parent.parent
DATE = "2026.12.21"
SLUG = "ai-era-8min-1221"
VIDEO_ID = "qFfcule74rc"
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


AGENDA = {
    "ko": {"sub": "오늘 영상의 세 갈래 (0:35–0:41)", "1": "가장 중요한 능력", "1b": "→ 제1장 · 이해",
           "2": "하지 말아야 될 것", "2b": "→ 제2장 · 이해 없이 시키기",
           "3": "유일한 해자", "3b": "→ 제3장 · 신뢰",
           "note": "예고 순서 ① 가장 중요해질 능력 → ② 유일한 해자 → ③ 하지 말아야 될 것 (실제 재생은 ①→③→②)"},
    "en": {"sub": "The video's three branches (0:35–0:41)", "1": "the key skill", "1b": "→ Chapter 1 · understanding",
           "2": "what not to do", "2b": "→ Chapter 2 · don't delegate blind",
           "3": "the only moat", "3b": "→ Chapter 3 · trust",
           "note": "Announced order ① skill → ② moat → ③ what not to do (playback order is ①→③→②)"},
    "zh": {"sub": "视频的三条线（0:35–0:41）", "1": "最重要的能力", "1b": "→ 第一章 · 理解",
           "2": "不该做的事", "2b": "→ 第二章 · 不懂就别交出去",
           "3": "唯一的护城河", "3b": "→ 第三章 · 信任",
           "note": "预告顺序 ① 能力 → ② 护城河 → ③ 不该做（实际播放为 ①→③→②）"},
    "ja": {"sub": "動画の三本柱（0:35–0:41）", "1": "最も大事な能力", "1b": "→ 第 1 章 · 理解",
           "2": "やってはいけないこと", "2b": "→ 第 2 章 · 理解せず任せない",
           "3": "唯一の堀", "3b": "→ 第 3 章 · 信頼",
           "note": "予告の順 ① 能力 → ② 堀 → ③ やってはいけない（実際は ①→③→②）"},
}
AG_CAP = {
    "ko": "0:35–0:41 예고 — 오늘 영상의 세 갈래. ① 가장 중요해질 능력, ② 유일한 해자, ③ 하지 말아야 될 것.",
    "en": "0:35–0:41 preview — the video's three branches: the skill, the moat, what not to do.",
    "zh": "0:35–0:41 预告——视频的三条线：能力、护城河、不该做的事。",
    "ja": "0:35–0:41 予告——動画の三本柱：能力、堀、やってはいけないこと。",
}


def agenda_svg(code, aria):
    """Three-part agenda: 1 the skill, 2 what not to do, 3 the only moat."""
    a = AGENDA[code]
    d = {"ag_sub": a["sub"], "ag_1": a["1"], "ag_1b": a["1b"], "ag_2": a["2"], "ag_2b": a["2b"],
         "ag_3": a["3"], "ag_3b": a["3b"], "ag_note": a["note"]}
    W, H = 920, 250
    p = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}" xmlns="http://www.w3.org/2000/svg">']
    p.append(f'<text x="10" y="24" font-family="{MONO}" font-size="12.5" fill="var(--ink-3)">{esc(d["ag_sub"])}</text>')
    cols = [("var(--accent)", d["ag_1"], d["ag_1b"]),
            ("var(--accent-2)", d["ag_2"], d["ag_2b"]),
            ("var(--accent)", d["ag_3"], d["ag_3b"])]
    cw = 284
    for i, (col, head, sub) in enumerate(cols):
        x = 10 + i * (cw + 16)
        p.append(f'<rect x="{x}" y="52" width="{cw}" height="150" rx="12" fill="var(--card)" stroke="var(--rule)" stroke-width="1.6"/>')
        p.append(f'<rect x="{x}" y="52" width="{cw}" height="7" rx="3.5" fill="{col}"/>')
        p.append(f'<text x="{x+22}" y="88" font-family="{MONO}" font-size="12.5" fill="var(--ink-3)">0{i+1}</text>')
        p.append(f'<text x="{x+22}" y="128" font-family="{SANS}" font-size="22" font-weight="700" fill="var(--ink)">{esc(head)}</text>')
        p.append(f'<text x="{x+22}" y="162" font-family="{SANS}" font-size="15" fill="var(--ink-2)">{esc(sub)}</text>')
    p.append(f'<text x="10" y="{H-22}" font-family="{SANS}" font-size="13.5" font-weight="600" fill="var(--ink)">{esc(d["ag_note"])}</text>')
    p.append('</svg>')
    return ''.join(p)


def gap_svg(d, aria):
    """Thought -> understanding -> implementation: the gap shrinks to zero."""
    W, H = 920, 280
    p = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}" xmlns="http://www.w3.org/2000/svg">']
    p.append(f'<text x="10" y="24" font-family="{MONO}" font-size="12.5" fill="var(--ink-3)">{esc(d["gap_sub"])}</text>')
    labels = [d["gap_a"], d["gap_b"], d["gap_c"]]
    for i, t in enumerate(labels):
        x = 24 + i * 300
        col = "var(--accent)" if i == 1 else "var(--ink-2)"
        p.append(f'<rect x="{x}" y="64" width="236" height="88" rx="12" fill="var(--card)" stroke="{col}" stroke-width="{2.4 if i==1 else 1.4}"/>')
        p.append(f'<text x="{x+118}" y="116" text-anchor="middle" font-family="{SANS}" font-size="24" font-weight="700" fill="{col}">{esc(t)}</text>')
        if i < 2:
            p.append(f'<path d="M{x+244} 108 h40" stroke="var(--ink-3)" stroke-width="2"/>')
            p.append(f'<path d="M{x+292} 108 l-10 -5 v10 z" fill="var(--ink-3)"/>')
    p.append(f'<path d="M24 182 h236" stroke="var(--ink-3)" stroke-width="1.4" stroke-dasharray="6 6"/>')
    p.append(f'<path d="M24 200 h236" stroke="var(--ink-3)" stroke-width="1.4" stroke-dasharray="6 6"/>')
    p.append(f'<path d="M324 182 h236" stroke="var(--accent)" stroke-width="1.8" stroke-dasharray="6 6"/>')
    p.append(f'<path d="M324 200 h236" stroke="var(--accent)" stroke-width="1.8" stroke-dasharray="6 6"/>')
    p.append(f'<text x="24" y="222" font-family="{SANS}" font-size="14" fill="var(--ink-2)">{esc(d["gap_g1"])}</text>')
    p.append(f'<text x="324" y="222" font-family="{SANS}" font-size="14" font-weight="700" fill="var(--accent)">{esc(d["gap_g2"])}</text>')
    p.append(f'<rect x="628" y="186" width="272" height="62" rx="31" fill="var(--accent)" opacity="0.16"/>')
    p.append(f'<rect x="628" y="186" width="272" height="62" rx="31" fill="none" stroke="var(--accent)" stroke-width="1.8"/>')
    p.append(f'<text x="764" y="224" text-anchor="middle" font-family="{SANS}" font-size="18" font-weight="700" fill="var(--accent)">{esc(d["gap_end"])}</text>')
    p.append(f'<text x="10" y="{H-18}" font-family="{SANS}" font-size="13.5" fill="var(--ink)">{esc(d["gap_note"])}</text>')
    p.append('</svg>')
    return ''.join(p)


def case_svg(d, aria):
    """Case card: one week, 1.8 billion KRW, deep domain understanding."""
    W, H = 920, 250
    p = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}" xmlns="http://www.w3.org/2000/svg">']
    p.append(f'<text x="10" y="24" font-family="{MONO}" font-size="12.5" fill="var(--ink-3)">{esc(d["cs_sub"])}</text>')
    p.append(f'<rect x="10" y="48" width="340" height="160" rx="12" fill="var(--card)" stroke="var(--rule)" stroke-width="1.6"/>')
    p.append(f'<text x="40" y="120" font-family="{SANS}" font-size="62" font-weight="700" fill="var(--accent)">{esc(d["cs_big"])}</text>')
    p.append(f'<text x="42" y="158" font-family="{SANS}" font-size="16" fill="var(--ink-2)">{esc(d["cs_bigsub"])}</text>')
    p.append(f'<text x="42" y="188" font-family="{MONO}" font-size="13" fill="var(--ink-3)">{esc(d["cs_who"])}</text>')
    step = ["var(--ink-3)", "var(--accent)", "var(--ink-2)"]
    for i, t in enumerate([d["cs_1"], d["cs_2"], d["cs_3"]]):
        y = 60 + i * 52
        p.append(f'<rect x="378" y="{y}" width="532" height="42" rx="8" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="1.2"/>')
        p.append(f'<circle cx="402" cy="{y+21}" r="6" fill="{step[i]}"/>')
        p.append(f'<text x="422" y="{y+27}" font-family="{SANS}" font-size="16" font-weight="600" fill="var(--ink)">{esc(t)}</text>')
    p.append(f'<text x="10" y="{H-18}" font-family="{SANS}" font-size="13.5" fill="var(--ink-2)">{esc(d["cs_note"])}</text>')
    p.append('</svg>')
    return ''.join(p)


def hormozi_svg(d, aria):
    """Nine businesses -> one -> revenue up."""
    W, H = 920, 260
    p = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}" xmlns="http://www.w3.org/2000/svg">']
    p.append(f'<text x="10" y="24" font-family="{MONO}" font-size="12.5" fill="var(--ink-3)">{esc(d["hm_sub"])}</text>')
    p.append(f'<text x="24" y="62" font-family="{SANS}" font-size="16" font-weight="700" fill="var(--ink)">{esc(d["hm_l"])}</text>')
    for i in range(9):
        r, c = divmod(i, 3)
        x, y = 24 + c * 58, 76 + r * 46
        p.append(f'<rect x="{x}" y="{y}" width="46" height="34" rx="6" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="1.2"/>')
        p.append(f'<text x="{x+23}" y="{y+22}" text-anchor="middle" font-family="{MONO}" font-size="13" fill="var(--ink-3)">{i+1}</text>')
    p.append(f'<path d="M222 150 h70" stroke="var(--ink-3)" stroke-width="2"/>')
    p.append(f'<path d="M300 150 l-10 -5 v10 z" fill="var(--ink-3)"/>')
    p.append(f'<text x="330" y="62" font-family="{SANS}" font-size="16" font-weight="700" fill="var(--ink)">{esc(d["hm_r"])}</text>')
    p.append(f'<rect x="330" y="76" width="150" height="118" rx="12" fill="var(--accent)" opacity="0.16"/>')
    p.append(f'<rect x="330" y="76" width="150" height="118" rx="12" fill="none" stroke="var(--accent)" stroke-width="2.4"/>')
    p.append(f'<text x="405" y="142" text-anchor="middle" font-family="{SANS}" font-size="26" font-weight="700" fill="var(--accent)">{esc(d["hm_one"])}</text>')
    p.append(f'<path d="M510 150 h60" stroke="var(--ink-3)" stroke-width="2"/>')
    p.append(f'<path d="M578 150 l-10 -5 v10 z" fill="var(--ink-3)"/>')
    p.append(f'<text x="610" y="62" font-family="{SANS}" font-size="16" font-weight="700" fill="var(--ink)">{esc(d["hm_up"])}</text>')
    for i, bh in enumerate((44, 76, 112)):
        bx = 628 + i * 76
        p.append(f'<rect x="{bx}" y="{196-bh}" width="52" height="{bh}" rx="6" fill="var(--accent-2)" opacity="{0.55 + i*0.22:.2f}"/>')
    p.append(f'<path d="M624 150 L808 84" fill="none" stroke="var(--ink-3)" stroke-width="2" stroke-dasharray="7 6"/>')
    p.append(f'<path d="M818 80 l-16 2 l8 13 z" fill="var(--ink-3)"/>')
    p.append(f'<text x="10" y="{H-18}" font-family="{SANS}" font-size="13.5" fill="var(--ink-2)">{esc(d["hm_note"])}</text>')
    p.append('</svg>')
    return ''.join(p)


def hedge_svg(d, aria):
    """Understand a system -> trust -> accountable -> the moat AI cannot take."""
    W, H = 920, 300
    p = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}" xmlns="http://www.w3.org/2000/svg">']
    p.append(f'<text x="10" y="24" font-family="{MONO}" font-size="12.5" fill="var(--ink-3)">{esc(d["hd_sub"])}</text>')
    nodes = [d["hd_1"], d["hd_2"], d["hd_3"]]
    for i, t in enumerate(nodes):
        x = 14 + i * 246
        p.append(f'<rect x="{x}" y="58" width="196" height="82" rx="12" fill="var(--card)" stroke="var(--rule)" stroke-width="1.6"/>')
        p.append(f'<text x="{x+98}" y="106" text-anchor="middle" font-family="{SANS}" font-size="18" font-weight="700" fill="var(--ink)">{esc(t)}</text>')
        if i < 2:
            p.append(f'<path d="M{x+204} 99 h34" stroke="var(--ink-3)" stroke-width="2"/>')
            p.append(f'<path d="M{x+246} 99 l-10 -5 v10 z" fill="var(--ink-3)"/>')
    p.append(f'<rect x="14" y="172" width="688" height="70" rx="12" fill="var(--accent)" opacity="0.14"/>')
    p.append(f'<rect x="14" y="172" width="688" height="70" rx="12" fill="none" stroke="var(--accent)" stroke-width="2"/>')
    p.append(f'<text x="358" y="204" text-anchor="middle" font-family="{SANS}" font-size="19" font-weight="700" fill="var(--accent)">{esc(d["hd_4"])}</text>')
    p.append(f'<text x="358" y="228" text-anchor="middle" font-family="{SANS}" font-size="14" fill="var(--ink-2)">{esc(d["hd_4b"])}</text>')
    p.append(f'<text x="10" y="{H-16}" font-family="{SANS}" font-size="13.5" fill="var(--ink)">{esc(d["hd_note"])}</text>')
    p.append('</svg>')
    return ''.join(p)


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

L10N = {
    "karpathy": {
        "ko": {"lines": ["“생각은 아웃소싱 할 수 있어도", "이해는 아웃소싱 할 수 없다.”"], "by": "화면 자막 · 전체적인 개요와 생각은 아웃소싱할 수 있어도"},
        "en": {"lines": ["“You can outsource your thinking,", "but you cannot outsource your understanding.”"], "by": "화면 자막(KO): 전체적인 개요와 생각은 아웃소싱할 수 있어도"},
        "zh": {"lines": ["“思考可以外包，", "理解不能外包。”"], "by": "画面韩语字幕：整体的概要与思考可以外包"},
        "ja": {"lines": ["“思考は外注できるが、", "理解は外注できない。”"], "by": "画面韓国語字幕：全体の概要と思考は外注できるが"},
    },
    "dario": {
        "ko": ["아모데이(Anthropic CEO)가 클로드를 쓰는 방식에 관한 기사 카드", "나레이션(1:59): 자신의 이해를 넓히는 데 클로드를 쓴다"],
        "en": ["Article card on how Amodei (Anthropic CEO) uses Claude", "Narration (1:59): he uses Claude to widen his own understanding"],
        "zh": ["关于阿莫代伊（Anthropic CEO）如何使用 Claude 的文章卡片", "旁白（1:59）：他用 Claude 来拓宽自己的理解"],
        "ja": ["アモデイ（Anthropic CEO）が Claude をどう使うかを扱った記事カード", "ナレーション（1:59）：理解を広げるために Claude を使う"],
    },
    "osmani_blog": {
        "ko": {"lines": ["“병렬 에이전트의 적정 수는", "실제로 제대로 리뷰를 할 수 있는 만큼이다.”"], "by": "나레이션이 인용한 오스마니의 글"},
        "en": {"lines": ["“the right number of parallel agents is", "however many you can actually review properly.”"], "by": "Osmani's post, quoted in the narration"},
        "zh": {"lines": ["“并行代理的合适数量，", "就是你真的能认真审查的量。”"], "by": "旁白引用的奥斯马尼文章"},
        "ja": {"lines": ["“並列エージェントの適正数は、", "実際にきちんとレビューできる数だ。”"], "by": "ナレーションが引用したオスマニの文章"},
    },
    "hormozi": {
        "ko": {"lines": ["“내가 가장 잘하는 원 띵(one thing)에만", "집중을 하라”"], "by": "사업체 9개 → 가장 잘하는 하나만 남기고 매각 → 매출 급상승 (4:08–4:32)"},
        "en": {"lines": ["“Focus on your one thing.”"], "by": "9 businesses → kept only the one he was best at → revenue jumped (4:08–4:32)"},
        "zh": {"lines": ["“只专注于你最擅长的那一件事。”"], "by": "9 家公司 → 只留最擅长的一家 → 营收暴涨（4:08–4:32）"},
        "ja": {"lines": ["“最も得意なワン・シングに集中せよ。”"], "by": "9 社 → 最も得意な 1 社だけ残す → 売上急増（4:08–4:32）"},
    },
    "curiosity": {
        "ko": {"head": "지적 호기심이 가장 좋은 드라이브", "lines": ["스토리텔링 · 편집 · 썸네일 — 남들이 시켜서가 아니라 궁금해서 깊게 판다", "AI에게 ‘해 달라’가 아니라, AI를 통해 그 분야를 이해하려고 파고든다"], "chips": ["스토리텔링", "편집", "썸네일"]},
        "en": {"head": "curiosity is the best drive", "lines": ["storytelling · editing · thumbnails — dug deep out of curiosity, not on instruction", "not ‘do it for me’ but using AI to understand the field"], "chips": ["storytelling", "editing", "thumbnails"]},
        "zh": {"head": "求知欲是最好的驱动力", "lines": ["故事叙述 · 剪辑 · 封面 —— 不是被指派，而是因为好奇而深挖", "不是叫 AI‘去做’，而是借 AI 去理解这个领域"], "chips": ["故事叙述", "剪辑", "封面"]},
        "ja": {"head": "知的好奇心が最高のドライブ", "lines": ["ストーリーテリング · 編集 · サムネイル——命じられてではなく好奇心から深掘り", "AI に『やって』ではなく、AI を通してその分野を理解しようと掘る"], "chips": ["ストーリーテリング", "編集", "サムネイル"]},
    },
    "social": {
        "ko": {"l": {"head": "미래 보고서", "sub": "유기윤 교수 (자막 표기)", "lines": ["“플랫폼 지배자가 되거나", "인플루언서가 되라”"]}, "r": {"head": "호명 사회", "sub": "송길영 작가", "lines": ["“호명 사회에서", "내 이름을 알려야 한다”"]}},
        "en": {"l": {"head": "future report", "sub": "Prof. Yoo Gi-yun (caption)", "lines": ["“become a platform ruler", "or an influencer”"]}, "r": {"head": "calling society", "sub": "writer Song Gil-young", "lines": ["“in the calling society,", "make your name known”"]}},
        "zh": {"l": {"head": "未来报告", "sub": "刘基允教授（字幕写法）", "lines": ["“成为平台统治者", "或影响者”"]}, "r": {"head": "呼叫社会", "sub": "宋吉永作家", "lines": ["“在呼叫社会，", "要让自己的名字被知道”"]}},
        "ja": {"l": {"head": "未来レポート", "sub": "ユ・ギユン教授（字幕表記）", "lines": ["“プラットフォームの支配者か", "インフルエンサーになれ”"]}, "r": {"head": "呼名社会", "sub": "ソン・ギルヨン作家", "lines": ["“呼名社会では", "自分の名前を知らせよ”"]}},
    },
}


def specs(name, code):
    if name == "karpathy":
        t = L10N[name][code]
        return {"items": [{"k": "label", "t": "ANDREJ KARPATHY · 0:56"},
                          {"k": "quote", "size": 30 if code != "en" else 26, "lines": t["lines"], "by": t["by"]}]}
    if name == "osmani":
        return {"items": [
            {"k": "label", "t": "THE PRAGMATIC ENGINEER — ADDY OSMANI · 1:05"},
            {"k": "quote", "size": 25, "lines": [
                "“mutual amplification.”",
                "can you log your learnings from the session?",
                "any decisions that were made, any friction?"
            ], "by": "intentionality · curiosity · preserving a little bit of cognitive understanding"},
        ]}
    if name == "dario":
        return {"items": [
            {"k": "label", "t": "폭풍의 NEWS · 1:40"},
            {"k": "panel", "head": "What does Anthropic talk to Claude about?", "lines": L10N[name][code]},
            {"k": "chips", "items": ["Dario Amodei", "Claude", "1:40"]},
        ]}
    if name == "osmani_blog":
        t = L10N[name][code]
        return {"items": [{"k": "label", "t": "ADDY OSMANI · 4:01"},
                          {"k": "quote", "size": 28 if code != "en" else 25, "lines": t["lines"], "by": t["by"]}]}
    if name == "hormozi":
        t = L10N[name][code]
        return {"items": [{"k": "label", "t": "ALEX HORMOZI CLIP · 4:06"},
                          {"k": "quote", "size": 26, "lines": t["lines"], "by": t["by"]}]}
    if name == "hedge":
        return {"items": [
            {"k": "label", "t": "ADDY OSMANI CLIP · 5:56"},
            {"k": "quote", "size": 25, "lines": [
                "“we still need engineers to be answerable",
                "for these different systems… that doesn't",
                "just happen overnight. that happens when",
                "you understand a system, people trust you",
                "and you have that expertise.”"
            ], "by": "accountable · answerable"},
        ]}
    if name == "curiosity":
        t = L10N[name][code]
        return {"items": [
            {"k": "label", "t": "ED · 5:07"},
            {"k": "panel", "head": t["head"], "lines": t["lines"]},
            {"k": "chips", "items": t["chips"]},
        ]}
    if name == "social":
        t = L10N[name][code]
        return {"items": [{"k": "label", "t": "6:35–6:47"}, {"k": "two", "l": t["l"], "r": t["r"]}]}
    raise KeyError(name)


def redrawn(name, cap, code):
    return (f'<div class="chartwrap">{scene(specs(name, code), name)}'
            f'<p class="chartcap">{cap} {RESUF[code]}</p></div>')


# =============================== CONTENT ====================================
CONFIG = {
    "ko": {
        "lang": "ko", "name": "한국어", "home": "../", "prefix": "../",
        "title": "애드(ED) 「저한테 8분만 주시면…」 — 7분 50초 해부",
        "desc": "애드(ED)의 7분 50초 영상을 장면별로 해부: AI 시대에 가장 중요한 능력은 이해, 하지 말아야 될 것은 이해 없이 AI에 시키기, 사람이 만들 수 있는 유일한 해자는 신뢰.",
        "topbar": "영상 해부 노트 / 2026.12.21",
        "kicker": "영상 해부 · 이해 · 신뢰",
        "h1": "AI 시대에 남는 건<br><em>이해</em>와 <em>신뢰</em>뿐",
        "lede": "애드(ED)가 2026년 12월 19일 올린 7분 50초 영상입니다. 다리오 아모데이·오스마니·안드레 카파시의 인터뷰를 모아 “AI 시대에 뭘 해야 되는지”를 세 갈래로 정리합니다 — ① 가장 중요한 능력은 <b>이해</b>, ② 하지 말아야 될 것은 이해 없이 AI에 시키기, ③ 사람이 만들 수 있는 유일한 해자는 <b>신뢰</b>.",
        "meta": [
            ("원본", "애드(ED)<br>「저한테 8분만 주시면, AI 시대에 뭘 해야 하는지 명확한 답을 얻으실 겁니다」"),
            ("공개", "2026.12.19 · 조회 50,441 (캡처 시점)"),
            ("영상", "7:50 (470.7초) · 1920×1080 30fps · 가로 16:9"),
            ("인용", "Andrej Karpathy · Addy Osmani · Dario Amodei · Alex Hormozi"),
        ],
        "toc": ["한눈에", "제1장 — 가장 중요한 능력: 이해", "내 이해가 곧 AI가 된다", "제2장 — 하지 말아야 될 것", "지적 호기심이라는 드라이브", "제3장 — 유일한 해자: 신뢰", "정리: 이해와 신뢰", "제작 방식·출처·원문 자막"],
        "kpis": [("7:50", "영상 길이 (470.7초)"), ("3장", "이해 · 하지 말 것 · 해자"), ("18억", "일주일 매출 사례 (나레이션 인용)"), ("1문장", "대가들 인터뷰가 가리키는 결론 — 이해")],
        "s1_title": "한눈에",
        "s1_p": [
            "영상의 출발점은 진단입니다. “아마 지금이 역사상 가장 혼란스러운 시기가 아닐까. 대부분의 분들이 AI로 뭔가를 해야 될 것만 같은데 <b>뭘 해야 될지는 모르는</b> 시기.” 저자도 같은 상태여서 클로드의 CEO <b>다리오 아모데이</b>, 구글의 엔지니어 <b>오스마니</b>, 오픈AI 초대 창립 멤버 <b>안드레 카파시</b>의 인터뷰를 찾아봤다고 합니다.",
            "그리고 “어느 정도 답이 생기더라고요”라며 세 가지로 나눠 말합니다: ① AI 시대에 가장 중요해질 능력, ② 우리가 만들 수 있는 유일한 해자, ③ 하지 말아야 될 것. 실제 재생 순서는 카드 기준 ①→하지 말 것→해자입니다.",
        ],
        "s1_claims_title": "영상이 주장하는 것 · 확인 방법",
        "s1_claims": table(
            ["주장", "영상에서 확인되는 근거", "이 페이지의 태도"],
            [["AI 시대에 가장 중요한 능력은 이해", "0:44 CHAPTER 1 카드 · 0:56 카파시 클립", "화면·나레이션 인용"],
             ["생각은 아웃소싱해도 이해는 아웃소싱할 수 없다", "0:56–1:03 안드레 카파시 클립 + 화면 자막", "클립 인용"],
             ["코딩 에이전트와의 ‘상호 확장’(mutual amplification)", "1:05–1:58 애디 오스마니 팟캐스트 클립", "클립 인용 (원문 병기)"],
             ["다리오 아모데이는 이해를 넓히는 데 클로드를 쓴다", "1:40 기사 카드 + 1:59 나레이션", "나레이션 인용"],
             ["내 이해가 곧 AI가 되고 현실이 된다", "2:31–2:41 나레이션", "주장으로 표시"],
             ["일주일 18억 매출 — 게임을 깊게 이해한 대표", "2:55–3:24 나레이션 (슬로우 바운드)", "나레이션 인용 · 미검증"],
             ["이해하지 못한 걸 AI에 시키지 말라", "3:38 CHAPTER 2 카드 · 3:40–3:59 나레이션", "나레이션 인용"],
             ["병렬 에이전트의 적정 수는 리뷰할 수 있는 만큼", "4:01 오스마니의 글 (나레이션 인용)", "2차 인용"],
             ["사업체 9개 → 1개, 매출 급상승", "4:08–4:32 알렉스 호르모지 사례", "나레이션 인용 · 미검증"],
             ["신뢰는 사람이 만들 수 있는 유일한 해자", "5:50 CHAPTER 3 카드 · 5:56 오스마니 클립 · 7:14", "주장으로 표시"]]
        ),
        "s2_title": "제1장 — 가장 중요한 능력: 이해",
        "s2_p": [
            "0:44 검은 카드 <b>CHAPTER 1 — 가장 중요한 능력</b>. “이 AI 엔지니어들의 인터뷰를 보면 놀랍도록 비슷한 말을 해요. 딱 한 문장만 이해하면 됩니다.”",
            "오픈AI 창립 멤버 안드레 카파시의 문장: <b>“생각은 아웃소싱 할 수 있어도 이해는 아웃소싱 할 수 없다.”</b>(0:56) 화면 자막에는 “전체적인 개요와 생각은 아웃소싱할 수 있어도”로 뜹니다.",
            "구글의 엔지니어 오스마니(1:05, The Pragmatic Engineer 팟캐스트)는 <b>상호 확장(mutual amplification)</b>을 말합니다. 코딩 에이전트와 일할 때 “세션에서 배운 것을 로그로 남겨 달라, 내린 결정과 겪은 마찰도”, 그리고 ‘의도성(intentionality)’과 ‘호기심’을 붙들면 — “모델과 일하면서도 <b>머릿속의 인지적 이해를 조금은 보존</b>할 수 있다”는 것입니다.",
            "클로드의 창업자 다리오 아모데이도 “자신의 이해를 넓히는 데 클로드를 쓴다”고 합니다(1:40 기사 카드, 1:59 나레이션). “진짜 세계에서 가장 뛰어난 엔지니어들을 모아보면 결국 다 똑같은 말을 해요. <b>더 깊게 이해를 해야 된다</b>.”",
        ],
        "s2_fig1_cap": "<b>0:56</b> 안드레 카파시 클립 — “생각은 아웃소싱 할 수 있어도 / 이해는 아웃소싱 할 수 없다.” EP01 클립 라벨과 화면 자막을 함께 옮겼습니다.",
        "s2_fig2_cap": "<b>1:05</b> 오스마니 팟캐스트 클립 — 라벨 “The Pragmatic Engineer — From Chrome DevTools to AI Engineering, with Addy Osmani”. ‘mutual amplification’ 발화와 로그·결정·마찰 질문을 옮겼습니다.",
        "s2_fig3_cap": "<b>1:40</b> 화면에 뜬 기사 카드 “What does Anthropic talk to Claude about?” — 아모데이가 클로드를 쓰는 방식을 다룬 기사입니다. 카드 레이아웃을 도식으로 재현했습니다.",
        "s3_title": "내 이해가 곧 AI가 된다",
        "s3_p": [
            "왜 대가들이 이렇게 이해에 집착할까요? 저자의 설명은 “이 엔지니어들은 <b>AI가 내가 이해하는 모든 것을 다 구현해 줄 수 있다는 믿음</b>이 있다”입니다. 모델이 발전할수록 생각·이해·구현의 갭이 줄어들고, “결국엔 <b>내 이해가 곧 AI가 되고, 내 이해가 곧 현실</b>이 된다”(2:31–2:41).",
            "“실제로 AI로 돈을 많이 버신 분들을 보면 하나같이 AI를 잘 쓰는 분들이 아니에요. 대신 한 분야를 깊게 판, 암묵지가 깊게 쌓여 있는 <b>오타쿠</b>들에 더 가깝죠.”(2:44–2:53)",
            "예로 일주일 만에 18억 매출을 만든 <b>슬로우 바운드</b> 김민 대표를 듭니다. “AI를 잘 못 써요. 대신 게임에 대한 이해도가 엄청 깊었었죠.” 세상에서 가장 재밌는 게임이 뭔지 이해하고 있었기에, 그 게임이 실제로 만들어질 때까지 <b>AI를 계속 쪼패면서 닥달</b>했고, 사용자들이 재밌어하니 바이럴이 되고 팔렸다는 것입니다(2:55–3:24).",
            "그래서 “AI 시대에서 <b>유일한 병목은 내 이해</b>다. 이해만 할 수 있으면 구현할 수 있다. 어느 도메인이 됐든”(3:26–3:38).",
        ],
        "s3_diag_cap": "나레이션의 그림 — 생각과 이해, 구현 사이의 갭이 줄어들수록 ‘내 이해 = 구현 = 현실’에 가까워집니다. 2:31–2:41 나레이션을 도식으로 정리한 것입니다.",
        "s3_diag_aria": "생각, 이해, 구현 세 상자가 있고 생각과 이해 사이의 갭은 크고 이해와 구현 사이의 갭은 작아져 내 이해가 현실이 된다는 도식",
        "gap_sub": "AI 시대, 생각·이해·구현의 갭",
        "gap_a": "생각", "gap_b": "이해", "gap_c": "구현",
        "gap_g1": "갭이 크다", "gap_g2": "갭이 줄어든다",
        "gap_end": "내 이해 = 현실",
        "gap_note": "모델이 발전할수록 구현 속도가 빨라져 갭이 더 줄고, 결국 ‘내 이해가 곧 AI가 된다’ (2:31–2:41)",
        "s3_case_cap": "나레이션이 든 사례 — 슬로우 바운드 김민 대표: 일주일 18억 매출, AI 실력이 아니라 게임에 대한 깊은 이해가 병목을 뚫었습니다.",
        "s3_case_aria": "일주일 18억 매출 사례 카드: 게임에 대한 깊은 이해, 가장 재밌는 게임을 알았고 AI를 쪼패며 완성, 사용자가 재밌어하고 바이럴",
        "cs_sub": "CASE · 2:55–3:24 · 나레이션 인용 (미검증)",
        "cs_big": "18억", "cs_bigsub": "일주일 만에 만든 매출 (나레이션 표현)",
        "cs_who": "슬로우 바운드 · 김민 대표 (자막 표기)",
        "cs_1": "한 분야를 깊게 판 암묵지 — 게임을 깊게 이해",
        "cs_2": "세상에서 가장 재밌는 게임이 뭔지 알고 있었고, 완성될 때까지 AI를 쪼패며 닥달",
        "cs_3": "사용자도 재밌어함 → 바이럴 → 매출",
        "cs_note": "수치와 고유명사는 영상 나레이션·자동 자막의 표기를 그대로 옮긴 것이며 독립 검증하지 않았습니다.",
        "s4_title": "제2장 — 하지 말아야 될 것",
        "s4_p": [
            "0:38 검은 카드 <b>CHAPTER 2 — 하지 말아야 될 것</b>. “반대로 AI 시대에 가장 조심해야 될 건 <b>이해하지 못한 걸 AI한테 시키는 것</b>이에요. 또는 내가 이해하지 못하는 환경으로 들어가는 거죠”(3:40–3:47).",
            "“이해하지도 못한 걸 AI한테 막 이것저것 시키는 분들 중에 <b>제대로 된 임팩트를 만들어낸 분들을 단 한 분도 못 봤어요</b>”(3:51–3:59). 근거로 오스마니의 글 “<b>병렬 에이전트의 적정 수는 실제로 제대로 리뷰를 할 수 있는 만큼이다</b>”(4:01)를 인용합니다.",
            "이어서 알렉스 호르모지 이야기(4:06–4:32): 사업체를 9개 운영했는데 매출이 잘 안 나서, 다음 해에 가장 잘할 수 있는 사업체 <b>하나만 남기고 다 매각</b>했더니 매출이 오히려 급상승했다는 것. “내가 가장 잘하는 원 띵(one thing)에만 집중하라”는 말을 계속 한다고 전합니다.",
            "저자는 “이게 약간 <b>에이전트만 수십 개 돌리는 사람들</b>과 겹쳐 보인다”며 “내가 이해하지 못하는 거는 그냥 안 시키는 게 낫다”고 말합니다(4:33–4:43). 봇을 깔아 놓고 자동화하면 “뭘 하는지도 모르겠고 머리에 과부하만 오고, 오히려 <b>이해를 덜 하는 환경</b>이 된다”는 것입니다(4:43–4:53).",
        ],
        "s4_fig1_cap": "<b>4:01</b> 나레이션이 인용한 오스마니의 글 — “병렬 에이전트의 적정 수는 실제로 제대로 리뷰를 할 수 있는 만큼이다.” 같은 대목에서 화면에는 논문·문서 카드가 지나갑니다.",
        "s4_fig2_cap": "<b>4:06–4:32</b> 알렉스 호르모지 클립과 사업체 정리 사례 — 9개 → 가장 잘하는 1개만 남김 → 매출 급상승(나레이션 설명).",
        "s4_diag_cap": "나레이션의 호르모지 사례를 숫자로 정리 — 사업체 9개에서 1개로 줄였더니 매출이 오히려 급상승(4:08–4:32, 나레이션 인용).",
        "s4_diag_aria": "사업체 9개 상자에서 화살표로 하나만 남긴 상자로 가고, 그 뒤 매출이 급상승하는 그래프",
        "hm_sub": "Alex Hormozi · 9 → 1 · revenue up (나레이션 인용)",
        "hm_l": "9개 사업체", "hm_r": "가장 잘하는 하나", "hm_one": "1",
        "hm_up": "매출 급상승", "hm_note": "4:08–4:32 나레이션 설명 · 수치는 본문에 제시되지 않음",
        "s5_title": "지적 호기심이라는 드라이브",
        "s5_p": [
            "다만 저자는 두 경우를 구분합니다. “바빠 보이는 척, 남들이 다 하니까 하는 것 말고 <b>내가 진짜 지적 호기심이 들어서 다른 분야를 깊게 파는 경우</b>는 좀 다릅니다”(4:58–5:07).",
            "“<b>지적 호기심이야말로 어떤 깊은 이해를 위한 가장 좋은 드라이브</b>거든요.” 저자 자신도 스토리텔링·편집·썸네일을 “남들이 시켜서 하는 게 아니라” 궁금해서 깊게 판다고 말합니다. 그 상태에서는 AI에게 해 달라고 하는 게 아니라 <b>AI를 통해 그 분야를 이해하려고</b> 깊이 파고든다는 것(5:07–5:33).",
            "“여러 분야를 같이 해도 상관없다. 단지 하는지도 모르는데, 남들이 다 하니까·있어 보이니까 이해하지도 못한 채 AI한테 시키는 건 피하자”(5:36–5:47).",
        ],
        "s5_fig_cap": "<b>5:07–5:33</b> 저자 자신의 예 — 스토리텔링·편집·썸네일을 궁금해서 깊게 판다. ‘남들이 시켜서’가 아니라 ‘궁금해서’.",
        "s6_title": "제3장 — 유일한 해자: 신뢰",
        "s6_p": [
            "5:50 검은 카드 <b>CHAPTER 3 — 유일한 해자</b>. 질문은 “AI 시대에 사람이 과연 해자를 만들어 낼 수 있을까?”입니다. 오스마니 클립(5:56): 1~2년 뒤 모델이 따라잡더라도 <b>“엔지니어가 그 시스템에 대해 답할 수 있어야(accountable, answerable) 한다”</b>. “그건 하룻밤에 생기지 않습니다. <b>시스템을 이해하고, 사람들이 당신을 신뢰하고, 그 전문성을 가졌을 때</b> 생깁니다.”",
            "저자는 “내가 지금까지 쌓아왔던 신뢰와 책임은 다른 사람들이 쉽게 따라할 수 없다”고 연결합니다(6:27). 유기윤 교수는 미래 보고서에서 ‘플랫폼 지배자가 되거나 인플루언서가 되라’고 하고, 송길영 작가는 ‘호명 사회에서 내 이름을 알려야 한다’고 합니다(6:35–6:47).",
            "그래서 “다른 사람이 나를 좋아하고 <b>신뢰</b>하게 만드는 것 말고는 AI 시대에 해자를 만들 수 없다”는 결론(6:50–6:58). SNS를 하나쯤 하라는 이유도 이것입니다 — “신뢰를 쌓아야 되는데 사람들이 나라는 사람이 존재하는 걸 알아야” 하니까(7:00–7:12).",
            "“<b>신뢰</b>라는 게 AI 시대에 유일하게 사람이 만들어낼 수 있는, AI가 할 수 없는 해자입니다”(7:14–7:18).",
        ],
        "s6_diag_cap": "오스마니 클립의 문장을 순서대로 정리 — 시스템을 이해 → 사람들의 신뢰 → 책임질 수 있는 사람 → AI가 만들 수 없는 해자.",
        "s6_diag_aria": "시스템을 이해, 사람들의 신뢰, 책임질 수 있는 사람 세 상자가 화살표로 이어지고 마지막에 AI가 만들 수 없는 해자 상자",
        "hd_sub": "Addy Osmani · 5:56 · accountable / answerable",
        "hd_1": "시스템을 이해", "hd_2": "사람들의 신뢰", "hd_3": "책임질 수 있는 사람",
        "hd_4": "AI가 만들 수 없는 유일한 해자", "hd_4b": "7:14 — 사람이 만들 수 있고, AI가 할 수 없는 것",
        "hd_note": "“That happens when you understand a system, people trust you and you have that expertise.”",
        "s6_fig_cap": "<b>5:56</b> 오스마니 클립 — “we still need engineers to be answerable for these different systems…” 원문 발화를 옮겼습니다.",
        "s6_fig2_cap": "<b>6:35–6:47</b> 나레이션이 나란히 놓은 두 문장 — 유기윤 교수의 미래 보고서(플랫폼 지배자·인플루언서)와 송길영 작가의 ‘호명 사회’.",
        "s7_title": "정리: 이해와 신뢰",
        "s7_p": [
            "“AI 시대에 결국에 가장 중요한 건 <b>이해와 신뢰</b>예요”(7:20). 이해한 것은 모델 성능이 워낙 좋아 다 구현할 수 있으니, 해야 할 일은 AI 봇만 여러 개 만들어 “우리가 뭔지도 모르는 걸 하는 척”이 아니라 <b>진짜 잘하고 싶은·좋아하는 분야 몇 개를 깊게 이해하고 깊게 파는 것</b>(7:22–7:45).",
            "두 번째는 <b>신뢰를 쌓는 것</b>. “왜냐하면 그게 AI가 유일하게 사람 대신 해주지 못하는 거니까요”(7:45–7:49).",
        ],
        "s7_tbl": table(["해야 할 것", "영상의 표현"],
            [["이해한다", "“진짜 내가 어떤 잘하고 싶은 분야나 좋아하는 분야 몇 개를 깊게 이해하고 깊게 파는 거예요”"],
             ["시키지 않는다 (X)", "“AI 봇만 여러 개 만들어서 우리가 뭔지도 모르는 걸 막 하는 척”, “바쁜 척”"],
             ["모르면 안 시킨다", "“내가 이해하지 못하는 거는 그냥 안 시키는 게 낫습니다”"],
             ["신뢰를 쌓는다", "“AI가 유일하게 사람 대신 해주지 못하는 것” — 유일한 해자"]]),
        "s8_title": "제작 방식·출처·원문 자막",
        "s8_p": [
            "1920×1080 가로 토킹헤드입니다. 회색 배경, 마이크 앞 화자(짙은 남색 티셔츠·안경). 화면 구성: ① 검은 CHAPTER 카드(0:44 / 3:38 / 5:50), ② 좌상단 3단 챕터 칩 스트립, ③ 삽입 클립·카드(0:56 카파시, 1:05 오스마니 팟캐스트, 1:40 기사 카드, 4:01 오스마니의 글, 4:06 호르모지, 5:56 오스마니 클립), ④ 하단 검은 자막 바.",
            "유튜브 설명란·태그·공개 챕터는 비어 있습니다. 챕터 구분은 영상 안 CHAPTER 카드에서 읽었습니다.",
        ],
        "s8_metrics_title": "자동 분해 결과",
        "s8_metrics": "__METRICS__",
        "s8_note": "__METRICS_NOTE__",
        "s8_sources": [
            "원본 영상: <a href='https://youtu.be/qFfcule74rc' target='_blank' rel='noopener'>https://youtu.be/qFfcule74rc</a> — 애드(ED) 「저한테 8분만 주시면, AI 시대에 뭘 해야 하는지 명확한 답을 얻으실 겁니다」, 2026.12.19 공개, 7:50.",
            "인용 클립: 0:56 안드레 카파시 클립(EP01 라벨), 1:05 The Pragmatic Engineer — “From Chrome DevTools to AI Engineering, with Addy Osmani”, 4:06 알렉스 호르모지 클립, 5:56 오스마니 클립. 1:40 카드 제목 “What does Anthropic talk to Claude about?”.",
            "이 페이지는 공부 목적의 비공식 해부이며 애드(ED) 및 인용된 인물·회사와 무관합니다. 수치·인용은 영상의 발화와 화면에서 옮겼고 독립 검증하지 않았습니다. 자동 자막 기반 고유명사(오스마니·유기윤·슬로우 바운드 등)는 표기가 부정확할 수 있습니다.",
            "화면은 원본 영상의 카드·자막·도식을 사진이나 인물 없이 SVG로 다시 그린 것입니다(초상권). 원본 mp4는 이 사이트에 호스팅하지 않으며, 권리자의 요청이 있으면 게시를 중단하겠습니다.",
        ],
        "transcript_title": "원문 자막 (한국어)",
        "transcript_note": "영상의 한국어 자동 자막을 문단 단위로 정리한 원문입니다. 삽입된 영어 클립 구간은 자동 자막이 영어로 받아쓴 줄이 섞여 있습니다.",
        "footer_left": "원본 영상: <a href='https://youtu.be/qFfcule74rc' target='_blank' rel='noopener'>애드(ED)</a><br>영상 해부 · 정리: dogebi",
        "footer_right": "수치는 영상 발화·화면 표시 인용이며 독립 검증하지 않았습니다.<br>2026.12.21 · 스냅샷",
    },
    "en": {
        "lang": "en", "name": "English", "home": "../", "prefix": "../",
        "title": "ED's “Give me 8 minutes on AI” — a 7:50 video torn down",
        "desc": "Teardown of ED's 7:50 Korean talking-head video: understanding is the skill that matters, the mistake is delegating what you don't understand to AI, and trust is the only moat a person can build.",
        "topbar": "Video teardown note / 2026.12.21",
        "kicker": "Video teardown · Understanding · Trust",
        "h1": "In the AI era only<br><em>understanding</em> and<br><em>trust</em> remain",
        "lede": "A 7:50 video published by ED (애드) on 19 December 2026. It collects interviews with Dario Amodei, Google's Osmani and Andrej Karpathy to answer “what should we do in the AI era” in three parts — ① the most important skill is <b>understanding</b>, ② what not to do is handing AI work you don't understand, ③ the only moat a person can build is <b>trust</b>.",
        "meta": [
            ("Source", "애드(ED)<br>“저한테 8분만 주시면, AI 시대에 뭘 해야 하는지 명확한 답을 얻으실 겁니다”"),
            ("Published", "2026.12.19 · 50,441 views (at capture)"),
            ("Video", "7:50 (470.7 s) · 1920×1080 30 fps · 16:9"),
            ("Quoted", "Andrej Karpathy · Addy Osmani · Dario Amodei · Alex Hormozi"),
        ],
        "toc": ["At a glance", "Chapter 1 — the most important skill: understanding", "My understanding becomes the AI", "Chapter 2 — what not to do", "Intellectual curiosity as the drive", "Chapter 3 — the only moat: trust", "Summary: understanding and trust", "Production, sources, transcript"],
        "kpis": [("7:50", "Runtime (470.7 s)"), ("3 chapters", "Understanding · what not to do · moat"), ("1.8bn", "One-week revenue case (narration)"), ("1 sentence", "What the interviews converge on — understanding")],
        "s1_title": "At a glance",
        "s1_p": [
            "The video opens with a diagnosis: “this may be the most confusing period in history. Most people feel they should be doing something with AI but <b>don't know what</b>.” The author says he was in the same state, so he went looking for interviews with Anthropic CEO <b>Dario Amodei</b>, Google engineer <b>Osmani</b>, and OpenAI founding member <b>Andrej Karpathy</b>.",
            "“And a bit of an answer formed.” He splits it into three: ① the skill that will matter most, ② the only moat we can build, ③ what not to do. In actual playback order the chapters are ①, then what not to do, then the moat.",
        ],
        "s1_claims_title": "What the video claims · how this page treats it",
        "s1_claims": table(
            ["Claim", "Evidence in the video", "How this page treats it"],
            [["Understanding is the most important skill", "0:44 CHAPTER 1 card · 0:56 Karpathy clip", "Quoted from screen/narration"],
             ["You can outsource thinking, never understanding", "0:56–1:03 Karpathy clip + subtitle", "Clip quote"],
             ["Coding agents and ‘mutual amplification’", "1:05–1:58 Addy Osmani podcast clip", "Clip quote (original English given)"],
             ["Dario Amodei uses Claude to widen his own understanding", "1:40 article card + 1:59 narration", "Narration quote"],
             ["My understanding becomes the AI, and reality", "2:31–2:41 narration", "Marked as a claim"],
             ["1.8 billion KRW in a week — a CEO who understood games", "2:55–3:24 narration (Slow Bound)", "Narration quote · not verified"],
             ["Don't give AI work you don't understand", "3:38 CHAPTER 2 card · 3:40–3:59 narration", "Narration quote"],
             ["The right number of parallel agents is what you can review", "4:01 Osmani's post (quoted in narration)", "Second-hand quote"],
             ["Nine businesses → one, revenue jumps", "4:08–4:32 Alex Hormozi case", "Narration quote · not verified"],
             ["Trust is the only moat a human can build", "5:50 CHAPTER 3 card · 5:56 Osmani clip · 7:14", "Marked as a claim"]]
        ),
        "s2_title": "Chapter 1 — the most important skill: understanding",
        "s2_p": [
            "0:44 — a black card: <b>CHAPTER 1 · 가장 중요한 능력</b>. “Look at these AI engineers' interviews: they say remarkably similar things. You only have to understand one sentence.”",
            "OpenAI founding member Andrej Karpathy: <b>“You can outsource your thinking, but you cannot outsource your understanding.”</b> (0:56; the on-screen Korean subtitle reads “the overall outline and thinking can be outsourced”).",
            "Google engineer Osmani (1:05, The Pragmatic Engineer podcast) talks about <b>mutual amplification</b>: when working with a coding agent, “can you log your learnings from the session, any decisions that were made, any friction that you ran into” — plus intentionality and curiosity — so that “you're still preserving a little bit of your cognitive understanding about how things work.”",
            "Claude's co-founder Dario Amodei says he uses Claude to widen his own understanding (1:40 article card, 1:59 narration). “When you gather the very best engineers in the world, they all end up saying the same thing: <b>you have to understand more deeply</b>.”",
        ],
        "s2_fig1_cap": "<b>0:56</b> The Andrej Karpathy clip — “thinking can be outsourced, understanding cannot.” The EP01 clip label and the Korean subtitle are both transcribed.",
        "s2_fig2_cap": "<b>1:05</b> The Osmani podcast clip — labelled “The Pragmatic Engineer — From Chrome DevTools to AI Engineering, with Addy Osmani”. His ‘mutual amplification’ line and the log/decision/friction questions are transcribed.",
        "s2_fig3_cap": "<b>1:40</b> The article card on screen, “What does Anthropic talk to Claude about?” — about how Amodei uses Claude. The card layout is redrawn schematically.",
        "s3_title": "My understanding becomes the AI",
        "s3_p": [
            "Why are these people so fixated on understanding? The author's answer: “these engineers hold the belief that <b>AI can implement everything I understand</b>.” As models improve, the gap between thinking, understanding and implementation shrinks until “eventually <b>my understanding becomes the AI, and my understanding becomes reality</b>” (2:31–2:41).",
            "“In fact, look at the people who made a lot of money with AI: none of them were great at using AI. They are closer to <b>otaku</b> who dug deep into one field and piled up tacit knowledge” (2:44–2:53).",
            "His example: CEO Kim Min of <b>Slow Bound</b>, who made 1.8 billion KRW of revenue in a week. “He isn't good at using AI. But his understanding of games was enormously deep.” He knew what the most fun game in the world was, so he <b>hounded AI relentlessly</b> until it existed; users found it fun, it went viral, it sold (2:55–3:24).",
            "Hence “in the AI era the <b>only bottleneck is my understanding</b>. Understand it and you can implement it. Whatever the domain” (3:26–3:38).",
        ],
        "s3_diag_cap": "The narration's picture — as the gap between thinking, understanding and implementation shrinks, ‘my understanding = implementation = reality’ approaches. A diagram of the 2:31–2:41 narration.",
        "s3_diag_aria": "Three boxes: thinking, understanding, implementation. The gap between thinking and understanding is wide; the gap between understanding and implementation narrows, until my understanding becomes reality",
        "gap_sub": "In the AI era: the thinking / understanding / implementation gap",
        "gap_a": "thinking", "gap_b": "understanding", "gap_c": "implementation",
        "gap_g1": "wide gap", "gap_g2": "gap shrinks",
        "gap_end": "understanding = reality",
        "gap_note": "Better models implement faster, so the gap shrinks further — eventually ‘my understanding is the AI’ (2:31–2:41)",
        "s3_case_cap": "The case the narration gives — Slow Bound CEO Kim Min: 1.8 billion KRW in a week. Not AI skill but deep understanding of games broke the bottleneck.",
        "s3_case_aria": "Case card: 1.8 billion KRW in one week — deep knowledge of games, knew the most fun game, hounded AI until done, users loved it and it went viral",
        "cs_sub": "CASE · 2:55–3:24 · narration quote (unverified)",
        "cs_big": "1.8bn", "cs_bigsub": "KRW revenue in one week (narration)",
        "cs_who": "Slow Bound · CEO Kim Min (caption spelling)",
        "cs_1": "Tacit knowledge from digging deep into one field — games",
        "cs_2": "Knew what the most fun game was; hounded AI until it was built",
        "cs_3": "Users found it fun → viral → revenue",
        "cs_note": "Figures and proper nouns follow the video narration and auto-caption; they were not independently verified.",
        "s4_title": "Chapter 2 — what not to do",
        "s4_p": [
            "0:38 — a black card: <b>CHAPTER 2 · 하지 말아야 될 것</b>. “Conversely, the thing to be most careful about in the AI era is <b>giving AI work you don't understand</b>. Or entering an environment you don't understand” (3:40–3:47).",
            "“Among people who casually throw everything at AI without understanding it, I have <b>not seen a single one</b> who produced real impact” (3:51–3:59). As evidence he quotes Osmani's post: “<b>the right number of parallel agents is how many you can actually review properly</b>” (4:01).",
            "Then the Alex Hormozi story (4:06–4:32): he ran nine businesses, revenue was poor, so the next year he sold all but the one he was best at — and <b>revenue jumped</b>. “Keep focusing on your one thing,” Hormozi keeps saying.",
            "The author says this “overlaps with people running dozens of agents” and concludes “if I don't understand it, I'd rather not delegate it at all” (4:33–4:43). Spinning up bots and automating everything leaves you “not knowing what you're doing, head overloaded, in an environment where you actually understand less” (4:43–4:53).",
        ],
        "s4_fig1_cap": "<b>4:01</b> Osmani's post quoted in the narration — “the right number of parallel agents is how many you can actually review properly.” A paper/document card flashes on screen at the same moment.",
        "s4_fig2_cap": "<b>4:06–4:32</b> The Alex Hormozi clip and the business consolidation story — 9 → the one you're best at → revenue jumps (narration).",
        "s4_diag_cap": "The Hormozi case in numbers — nine businesses down to one, and revenue rises instead (4:08–4:32, narration).",
        "s4_diag_aria": "Nine business boxes arrow to a single highlighted box, followed by a rising revenue line",
        "hm_sub": "Alex Hormozi · 9 → 1 · revenue up (narration)",
        "hm_l": "9 businesses", "hm_r": "the one you're best at", "hm_one": "1",
        "hm_up": "revenue jumps", "hm_note": "4:08–4:32 narration · no figures are given in the video",
        "s5_title": "Intellectual curiosity as the drive",
        "s5_p": [
            "There is an exception, though: “looking busy, doing it because everyone does” is not the same as “<b>genuine intellectual curiosity pulling you deep into another field</b>” (4:58–5:07).",
            "“<b>Intellectual curiosity is the best drive there is for deep understanding</b>.” The author says he himself digs into storytelling, editing and thumbnails “not because someone told me to” but out of curiosity. In that mode you don't ask AI to do it — you <b>use AI to understand the field</b> (5:07–5:33).",
            "“Doing several fields at once is fine. The only thing to avoid is throwing things at AI without understanding them, because everyone does it or because it looks impressive” (5:36–5:47).",
        ],
        "s5_fig_cap": "<b>5:07–5:33</b> The author's own example — storytelling, editing, thumbnails, dug into out of curiosity rather than instruction.",
        "s6_title": "Chapter 3 — the only moat: trust",
        "s6_p": [
            "5:50 — a black card: <b>CHAPTER 3 · 유일한 해자</b>. The question: “can a person still build a moat in the AI era?” Osmani's clip (5:56): even if models catch up in a year or two, <b>“we still need engineers to be answerable for these different systems”</b>. “That doesn't just happen overnight. <b>That happens when you understand a system, people trust you and you have that expertise.</b>”",
            "The author ties it to “the trust and responsibility I've built up cannot easily be copied by others” (6:27). Professor Yoo Gi-yun's future report says ‘become a platform ruler or an influencer’, and writer Song Gil-young says ‘in the calling society you must make your name known’ (6:35–6:47).",
            "So “other than making people like and <b>trust</b> you, you cannot build a moat in the AI era” (6:50–6:58). That is also why you should run at least one SNS: “to build trust, people first have to know that you exist” (7:00–7:12).",
            "“<b>Trust</b> is the one moat in the AI era that only a person can make and AI cannot” (7:14–7:18).",
        ],
        "s6_diag_cap": "Osmani's clip in order — understand a system → people trust you → the person who is answerable → the moat AI cannot build.",
        "s6_diag_aria": "Three boxes — understand a system, people's trust, a person who is answerable — linked by arrows to a final box: the only moat AI cannot build",
        "hd_sub": "Addy Osmani · 5:56 · accountable / answerable",
        "hd_1": "understand a system", "hd_2": "people trust you", "hd_3": "you are answerable",
        "hd_4": "the only moat AI cannot build", "hd_4b": "7:14 — only a person can make it; AI cannot",
        "hd_note": "“That happens when you understand a system, people trust you and you have that expertise.”",
        "s6_fig_cap": "<b>5:56</b> The Osmani clip — “we still need engineers to be answerable for these different systems…” Transcribed from his English speech.",
        "s6_fig2_cap": "<b>6:35–6:47</b> The two lines the narration sets side by side — Professor Yoo Gi-yun's future report (platform ruler / influencer) and Song Gil-young's ‘calling society’.",
        "s7_title": "Summary: understanding and trust",
        "s7_p": [
            "“In the AI era, in the end the most important things are <b>understanding and trust</b>” (7:20). Since models are good enough to implement anything you understand, the work is not to spin up bots and pretend (“acting like we're doing something we don't understand”) but to <b>deeply understand and dig into a few fields you truly want to be good at or love</b> (7:22–7:45).",
            "Second, <b>build trust</b>. “Because that is the only thing AI cannot do on a person's behalf” (7:45–7:49).",
        ],
        "s7_tbl": table(["To do", "How the video puts it"],
            [["Understand", "“Deeply understand and dig into a few fields you really want to be good at or love”"],
             ["Don't delegate (X)", "“Spinning up bots to act like we're doing something we don't understand” — “pretending to be busy”"],
             ["Don't command what you don't get", "“If I don't understand it, I'd rather not delegate it at all”"],
             ["Build trust", "“The only thing AI cannot do on a person's behalf” — the only moat"]]),
        "s8_title": "Production, sources, transcript",
        "s8_p": [
            "A 1920×1080 horizontal talking head. Grey backdrop, speaker at a mic (dark navy tee, glasses). On screen: ① black CHAPTER cards (0:44 / 3:38 / 5:50), ② a three-chip chapter strip top-left, ③ inserted clips and cards (0:56 Karpathy, 1:05 Osmani podcast, 1:40 article card, 4:01 Osmani's post, 4:06 Hormozi, 5:56 Osmani clip), ④ a black caption bar at the bottom.",
            "The YouTube description, tags and public chapters are empty. Chapter boundaries were read off the in-video CHAPTER cards.",
        ],
        "s8_metrics_title": "automatic shot breakdown",
        "s8_metrics": "__METRICS__",
        "s8_note": "__METRICS_NOTE__",
        "s8_sources": [
            "Original video: <a href='https://youtu.be/qFfcule74rc' target='_blank' rel='noopener'>https://youtu.be/qFfcule74rc</a> — 애드(ED), “저한테 8분만 주시면…”, published 2026.12.19, 7:50.",
            "Quoted clips: 0:56 Andrej Karpathy (EP01 label), 1:05 The Pragmatic Engineer — “From Chrome DevTools to AI Engineering, with Addy Osmani”, 4:06 Alex Hormozi, 5:56 Osmani clip. 1:40 card title “What does Anthropic talk to Claude about?”.",
            "This page is an unofficial study teardown, unaffiliated with ED or the people and companies quoted. Figures and quotes come from the video's speech and screen and were not independently verified; proper nouns taken from auto-captions (Osmani, Yoo Gi-yun, Slow Bound…) may be misspelled.",
            "Every screen is an SVG redraw of the cards, captions and diagrams, with no photo or person in it (portrait rights). The original mp4 is not hosted here; the page will be taken down on a rights holder's request.",
        ],
        "transcript_title": "Original transcript (Korean)",
        "transcript_note": "The Korean auto-caption, split into paragraphs as the original text. The inserted English clips appear as auto-transcribed English lines.",
        "footer_left": "Source video: <a href='https://youtu.be/qFfcule74rc' target='_blank' rel='noopener'>애드(ED)</a><br>Teardown · Notes: dogebi",
        "footer_right": "Figures are quoted from the video's speech and screen and not independently verified.<br>2026.12.21 · snapshot",
    },
    "zh": {
        "lang": "zh", "name": "中文", "home": "../", "prefix": "../",
        "title": "ED「只要给我 8 分钟……」——7 分 50 秒视频拆解",
        "desc": "拆解 ED 的 7 分 50 秒韩语口播视频：AI 时代最重要的能力是理解，最该避免的是把不懂的事交给 AI，人能建立的唯一护城河是信任。",
        "topbar": "视频拆解笔记 / 2026.12.21",
        "kicker": "视频拆解 · 理解 · 信任",
        "h1": "AI 时代留下的<br>只有<em>理解</em>与<em>信任</em>",
        "lede": "这是 애드(ED) 于 2026 年 12 月 19 日发布的 7 分 50 秒视频。它汇集了达里奥·阿莫代伊、谷歌工程师奥斯马尼与安德烈·卡帕西的访谈，用三条线回答“AI 时代该做什么”——① 最重要的能力是<b>理解</b>，② 最该避免的是把不懂的事交给 AI，③ 人能建立的唯一护城河是<b>信任</b>。",
        "meta": [
            ("原视频", "애드(ED)<br>「저한테 8분만 주시면, AI 시대에 뭘 해야 하는지 명확한 답을 얻으실 겁니다」"),
            ("发布", "2026.12.19 · 50,441 次观看（抓取时）"),
            ("视频", "7:50（470.7 秒）· 1920×1080 30fps · 16:9"),
            ("引用", "Andrej Karpathy · Addy Osmani · Dario Amodei · Alex Hormozi"),
        ],
        "toc": ["速览", "第一章 —— 最重要的能力：理解", "我的理解就是 AI", "第二章 —— 不该做的事", "求知欲这个驱动力", "第三章 —— 唯一的护城河：信任", "总结：理解与信任", "制作方式·来源·原文"],
        "kpis": [("7:50", "片长（470.7 秒）"), ("3 章", "理解 · 不该做 · 护城河"), ("18 亿", "一周营收案例（旁白）"), ("1 句", "各路访谈指向的结论——理解")],
        "s1_title": "速览",
        "s1_p": [
            "视频以一句诊断开始：“这大概是历史上最混乱的时期。大多数人觉得必须用 AI 做点什么，却<b>不知道做什么</b>。”作者说自己也曾如此，于是去翻看 Claude 的 CEO <b>达里奥·阿莫代伊</b>、谷歌工程师 <b>奥斯马尼</b>、OpenAI 早期创始成员 <b>安德烈·卡帕西</b>的访谈。",
            "“然后就形成了一点答案。”他分成三条来讲：① 最重要的能力，② 我们能建立的唯一护城河，③ 不该做的事。实际播放顺序是 ① → 不该做的事 → 护城河。",
        ],
        "s1_claims_title": "视频主张 · 本页处理方式",
        "s1_claims": table(
            ["主张", "片中依据", "本页处理"],
            [["AI 时代最重要的能力是理解", "0:44 CHAPTER 1 卡片 · 0:56 卡帕西片段", "引用画面与旁白"],
             ["思考可以外包，理解不能外包", "0:56–1:03 卡帕西片段 + 字幕", "引用片段"],
             ["与编码代理的“相互增益”(mutual amplification)", "1:05–1:58 奥斯马尼播客片段", "引用片段（附英文原话）"],
             ["阿莫代伊用 Claude 来拓宽自己的理解", "1:40 文章卡片 + 1:59 旁白", "引用旁白"],
             ["我的理解会变成 AI，也变成现实", "2:31–2:41 旁白", "标注为观点"],
             ["一周 18 亿营收——深度理解游戏的 CEO", "2:55–3:24 旁白（Slow Bound）", "引用旁白 · 未验证"],
             ["不懂的事不要交给 AI", "3:38 CHAPTER 2 卡片 · 3:40–3:59 旁白", "引用旁白"],
             ["并行代理的合适数量等于你能认真审查的量", "4:01 旁白引用奥斯马尼的文章", "二次引用"],
             ["9 家公司 → 1 家，营收暴涨", "4:08–4:32 亚历克斯·霍尔莫齐案例", "引用旁白 · 未验证"],
             ["信任是只有人能建立的唯一护城河", "5:50 CHAPTER 3 卡片 · 5:56 奥斯马尼片段 · 7:14", "标注为观点"]]
        ),
        "s2_title": "第一章 —— 最重要的能力：理解",
        "s2_p": [
            "0:44 黑色卡片 <b>CHAPTER 1 · 가장 중요한 능력</b>。“看这些 AI 工程师的访谈，说法惊人地相似。只要理解一句话就够了。”",
            "OpenAI 早期成员安德烈·卡帕西：<b>“思考可以外包，理解不能外包。”</b>（0:56；画面韩语字幕写作“整体的概要与思考可以外包”）。",
            "谷歌工程师奥斯马尼（1:05，The Pragmatic Engineer 播客）讲<b>相互增益(mutual amplification)</b>：和编码代理一起工作时，“把这次会话中学到的写进日志，把做过的决定、遇到的摩擦也记下来”，再加上意向性(intentionality)与好奇心，就能“在与模型协作的同时，保留一点自己对事物运作方式的认知理解”。",
            "Claude 的创始人达里奥·阿莫代伊说自己也用 Claude 来拓宽理解（1:40 文章卡片，1:59 旁白）。“把世界上最优秀的工程师聚在一起，他们说的都一样：<b>要理解得更深</b>。”",
        ],
        "s2_fig1_cap": "<b>0:56</b> 卡帕西片段 —— “思考可以外包，理解不能外包。” 同时转录了 EP01 片段标签与画面字幕。",
        "s2_fig2_cap": "<b>1:05</b> 奥斯马尼播客片段 —— 标签 “The Pragmatic Engineer — From Chrome DevTools to AI Engineering, with Addy Osmani”。转录了‘mutual amplification’以及记录日志/决定/摩擦的提问。",
        "s2_fig3_cap": "<b>1:40</b> 画面上的文章卡片 “What does Anthropic talk to Claude about?” —— 讲述阿莫代伊怎样使用 Claude。卡片布局以示意图重绘。",
        "s3_title": "我的理解就是 AI",
        "s3_p": [
            "为什么这些大师如此执着于理解？作者的解释是：“这些工程师有一种信念：<b>只要是我理解的，AI 全部都能实现</b>。” 模型越强，思考、理解与实现之间的差距越小，最终“<b>我的理解就成了 AI，我的理解就成了现实</b>”（2:31–2:41）。",
            "“其实看那些用 AI 赚到很多钱的人，没有一个是‘AI 用得好’的人。他们更像是把某个领域挖得很深、隐性知识堆得很厚的<b>宅</b>”（2:44–2:53）。",
            "例子是一周做到 18 亿营收的 <b>Slow Bound</b> 代表金敏。“他 AI 用得并不好，但对游戏的理解极深。” 他知道世界上最好玩的游戏是什么，于是<b>一直催、一直磨 AI</b> 直到做出来；用户觉得好玩，形成病毒传播，于是卖得动（2:55–3:24）。",
            "所以“AI 时代<b>唯一的瓶颈就是我的理解</b>。只要理解就能实现，无论哪个领域”（3:26–3:38）。",
        ],
        "s3_diag_cap": "旁白的图解——思考、理解与实现之间的差距越小，“我的理解 = 实现 = 现实”就越近。依据 2:31–2:41 旁白整理。",
        "s3_diag_aria": "思考、理解、实现三个方框；思考与理解之间差距大，理解与实现之间差距变小，最终我的理解成为现实",
        "gap_sub": "AI 时代：思考·理解·实现的差距",
        "gap_a": "思考", "gap_b": "理解", "gap_c": "实现",
        "gap_g1": "差距大", "gap_g2": "差距缩小",
        "gap_end": "理解 = 现实",
        "gap_note": "模型越强实现越快，差距进一步缩小，最终“我的理解就是 AI”（2:31–2:41）",
        "s3_case_cap": "旁白举的案例 —— Slow Bound 代表金敏：一周 18 亿营收，突破瓶颈的不是 AI 技巧，而是对游戏的深度理解。",
        "s3_case_aria": "案例卡片：一周 18 亿营收——对游戏的深度理解，知道最好玩的游戏，磨着 AI 做出来，用户喜欢并病毒传播",
        "cs_sub": "CASE · 2:55–3:24 · 引用旁白（未验证）",
        "cs_big": "18亿", "cs_bigsub": "一周内做到的营收（旁白表述）",
        "cs_who": "Slow Bound · 代表金敏（字幕写法）",
        "cs_1": "把某个领域挖得很深的隐性知识——深度理解游戏",
        "cs_2": "知道世界上最好玩的游戏是什么，并一直磨 AI 直到做出来",
        "cs_3": "用户也觉得好玩 → 病毒传播 → 营收",
        "cs_note": "数字与专有名词照录视频旁白与自动字幕，未独立验证。",
        "s4_title": "第二章 —— 不该做的事",
        "s4_p": [
            "0:38 黑色卡片 <b>CHAPTER 2 · 하지 말아야 될 것</b>。“反过来，AI 时代最该小心的是<b>把不懂的事交给 AI</b>，或者走进自己不理解的环境”（3:40–3:47）。",
            "“那些不懂就什么都丢给 AI 的人里，我<b>一个都没见过</b>做出真正影响的”（3:51–3:59）。依据是奥斯马尼的文章：“<b>并行代理的合适数量，就是你真的能认真审查的量</b>”（4:01）。",
            "接着是亚历克斯·霍尔莫齐的故事（4:06–4:32）：他曾经营 9 家公司，营收不好，第二年只留下自己最擅长的一家、其余全部卖掉，结果营收反而<b>暴涨</b>。“要专注于自己最擅长的那一件事。”",
            "作者说“这有点像那些同时跑几十个代理的人”，并总结“我理解不了的事，干脆不要交给它”（4:33–4:43）。铺一堆机器人全自动化，只会“不知道自己到底在做什么、脑子过载，反而成了理解更少的环境”（4:43–4:53）。",
        ],
        "s4_fig1_cap": "<b>4:01</b> 旁白引用的奥斯马尼文章 —— “并行代理的合适数量，就是你真的能认真审查的量。” 同一时刻画面上闪过论文/文档卡片。",
        "s4_fig2_cap": "<b>4:06–4:32</b> 霍尔莫齐片段与公司取舍案例 —— 9 家 → 只留最擅长的一家 → 营收暴涨（旁白叙述）。",
        "s4_diag_cap": "把霍尔莫齐案例画成数字 —— 9 家公司减到 1 家，营收反而上升（4:08–4:32，引用旁白）。",
        "s4_diag_aria": "九个公司方块箭头指向一个高亮方块，其后是上升的营收曲线",
        "hm_sub": "Alex Hormozi · 9 → 1 · revenue up（引用旁白）",
        "hm_l": "9 家公司", "hm_r": "最擅长的一家", "hm_one": "1",
        "hm_up": "营收暴涨", "hm_note": "4:08–4:32 旁白说明 · 视频未给出具体数字",
        "s5_title": "求知欲这个驱动力",
        "s5_p": [
            "不过作者区分了两种情况：“为了显得很忙、因为大家都在做而做的”与“<b>真的出于求知欲去深挖另一个领域</b>”是不同的（4:58–5:07）。",
            "“<b>求知欲是深度理解最好的驱动力</b>。” 他自己也在深挖故事叙述、剪辑、封面，“不是别人让我做”，而是真的好奇。在这种状态里不是叫 AI 去做，而是<b>借 AI 去理解这个领域</b>（5:07–5:33）。",
            "“同时做几个领域也没关系。只是不要自己都不知道在做什么、只因大家都做或看起来很酷，就在不理解的情况下全丢给 AI”（5:36–5:47）。",
        ],
        "s5_fig_cap": "<b>5:07–5:33</b> 作者自己的例子 —— 故事叙述、剪辑、封面，都是因为好奇而深挖，不是被指派的。",
        "s6_title": "第三章 —— 唯一的护城河：信任",
        "s6_p": [
            "5:50 黑色卡片 <b>CHAPTER 3 · 유일한 해자</b>。问题是“AI 时代人还能造出护城河吗？” 奥斯马尼片段（5:56）：即便一两年后模型追上，<b>“我们仍然需要工程师对这些不同的系统负责(answerable)”</b>。“这不是一夜之间发生的。<b>它发生在我们理解一个系统、人们信任你、你拥有那份专业时。</b>”",
            "作者接着说“我一路积累的信任与责任，别人很难轻易复制”（6:27）。刘基允教授的未来报告说‘成为平台统治者或影响者’，宋吉永作家说‘在呼叫社会里要让自己的名字被知道’（6:35–6:47）。",
            "所以“除了让别人喜欢你、<b>信任</b>你，AI 时代没有办法造出护城河”（6:50–6:58）。这也是为什么至少要有一个 SNS —— “要积累信任，人们首先得知道有你这个人”（7:00–7:12）。",
            "“<b>信任</b>是 AI 时代唯一由人能造出、AI 造不出的护城河”（7:14–7:18）。",
        ],
        "s6_diag_cap": "把奥斯马尼片段按顺序整理 —— 理解系统 → 人的信任 → 能负责的人 → AI 造不出的护城河。",
        "s6_diag_aria": "理解系统、人的信任、能负责的人三个方框依次连接，最后是 AI 造不出的唯一护城河",
        "hd_sub": "Addy Osmani · 5:56 · accountable / answerable",
        "hd_1": "理解系统", "hd_2": "人的信任", "hd_3": "能负责的人",
        "hd_4": "AI 造不出的唯一护城河", "hd_4b": "7:14 —— 只有人能造，AI 做不到的事",
        "hd_note": "“That happens when you understand a system, people trust you and you have that expertise.”",
        "s6_fig_cap": "<b>5:56</b> 奥斯马尼片段 —— “we still need engineers to be answerable for these different systems…” 转录自他的英文发言。",
        "s6_fig2_cap": "<b>6:35–6:47</b> 旁白并排引用的两句话 —— 刘基允教授未来报告（平台统治者·影响者）与宋吉永作家的‘呼叫社会’。",
        "s7_title": "总结：理解与信任",
        "s7_p": [
            "“AI 时代说到底最重要的就是<b>理解与信任</b>”（7:20）。模型足够强，理解了的都能实现，所以该做的不是做一堆 AI 机器人“假装在做自己都不懂的事”，而是<b>把真的想做好、喜欢的几个领域理解得深、挖得深</b>（7:22–7:45）。",
            "第二是<b>积累信任</b>。“因为那是 AI 唯一无法代替人去做的”（7:45–7:49）。",
        ],
        "s7_tbl": table(["该做的", "片中的说法"],
            [["理解", "“真的把想做好、喜欢的几个领域理解得深、挖得深”"],
             ["不要交出去 (X)", "“做一堆 AI 机器人，假装在做我们都不懂的事” —— “假装忙”"],
             ["不懂就别指派", "“我理解不了的事，干脆不要交给它”"],
             ["积累信任", "“AI 唯一无法代替人去做的”——唯一护城河"]]),
        "s8_title": "制作方式·来源·原文",
        "s8_p": [
            "1920×1080 横屏口播。灰墙、麦克风前的讲述者（深蓝 T 恤、戴眼镜）。画面组成：① 黑色 CHAPTER 卡片（0:44 / 3:38 / 5:50），② 左上三格章节标签条，③ 插入片段与卡片（0:56 卡帕西、1:05 奥斯马尼播客、1:40 文章卡片、4:01 奥斯马尼文章、4:06 霍尔莫齐、5:56 奥斯马尼片段），④ 底部黑色字幕条。",
            "YouTube 简介、标签与公开章节均为空。章节边界取自视频内的 CHAPTER 卡片。",
        ],
        "s8_metrics_title": "自动分解结果",
        "s8_metrics": "__METRICS__",
        "s8_note": "__METRICS_NOTE__",
        "s8_sources": [
            "原视频：<a href='https://youtu.be/qFfcule74rc' target='_blank' rel='noopener'>https://youtu.be/qFfcule74rc</a>——애드(ED)「저한테 8분만 주시면…」，2026.12.19 发布，7:50。",
            "引用片段：0:56 卡帕西（EP01 标签）、1:05 The Pragmatic Engineer — “From Chrome DevTools to AI Engineering, with Addy Osmani”、4:06 霍尔莫齐、5:56 奥斯马尼。1:40 卡片标题 “What does Anthropic talk to Claude about?”。",
            "本页为学习目的的非官方拆解，与 ED 及被引用人物·公司无关。数值与引语转述自视频发言与画面，未独立验证；基于自动字幕的专有名词（奥斯马尼、刘基允、Slow Bound 等）可能有误。",
            "所有画面都是将视频中的卡片、字幕与图示重绘的无照片、无人物 SVG（肖像权）。本网站不托管原 mp4；如权利方提出要求，将停止发布本页。",
        ],
        "transcript_title": "原文字幕（韩语）",
        "transcript_note": "视频韩语自动字幕按段落整理的原文。插入的英文片段会以自动听写的英文行混在其中。",
        "footer_left": "原视频：<a href='https://youtu.be/qFfcule74rc' target='_blank' rel='noopener'>애드(ED)</a><br>拆解 · 整理：dogebi",
        "footer_right": "数值引用自视频发言与画面，未经独立验证。<br>2026.12.21 · 快照",
    },
    "ja": {
        "lang": "ja", "name": "日本語", "home": "../", "prefix": "../",
        "title": "ED「8 分だけください」— 7 分 50 秒の動画解剖",
        "desc": "ED の 7 分 50 秒韓国語トーキングヘッド動画を解剖：AI 時代に最も大事な能力は理解、やってはいけないのは理解せず AI に任せること、人が作れる唯一の堀は信頼。",
        "topbar": "動画解剖ノート / 2026.12.21",
        "kicker": "動画解剖 · 理解 · 信頼",
        "h1": "AI 時代に残るのは<br><em>理解</em>と<em>信頼</em>だけ",
        "lede": "애드(ED) が 2026 年 12 月 19 日に公開した 7 分 50 秒の動画です。ダリオ・アモデイ、グーグルのオスマニ、アンドレイ・カーパシーのインタビューを集め、「AI 時代に何をすべきか」を三本に整理します——① 最も大事な能力は<b>理解</b>、② やってはいけないのは理解せず AI に任せること、③ 人が作れる唯一の堀は<b>信頼</b>。",
        "meta": [
            ("元動画", "애드(ED)<br>「저한테 8분만 주시면, AI 시대에 뭘 해야 하는지 명확한 답을 얻으실 겁니다」"),
            ("公開", "2026.12.19 · 50,441 回視聴（取得時点）"),
            ("動画", "7:50（470.7 秒）· 1920×1080 30fps · 16:9"),
            ("引用", "Andrej Karpathy · Addy Osmani · Dario Amodei · Alex Hormozi"),
        ],
        "toc": ["ひと目で", "第 1 章——最も大事な能力：理解", "私の理解が AI になる", "第 2 章——やってはいけないこと", "知的好奇心というドライブ", "第 3 章——唯一の堀：信頼", "まとめ：理解と信頼", "制作方法・出典・原文"],
        "kpis": [("7:50", "尺（470.7 秒）"), ("3 章", "理解・やってはいけない・堀"), ("18 億", "1 週間の売上事例（ナレーション）"), ("1 文", "各インタビューが指す結論——理解")],
        "s1_title": "ひと目で",
        "s1_p": [
            "動画は診断から始まります。「たぶん今が歴史上最も混乱した時期じゃないか。多くの人が AI で何かをすべき気がするのに、<b>何をすべきかは分からない</b>時期だ」。著者も同じ状態だったので、Claude の CEO <b>ダリオ・アモデイ</b>、グーグルのエンジニア <b>オスマニ</b>、OpenAI 初期メンバー <b>アンドレイ・カーパシー</b>のインタビューを探したと言います。",
            "「そしてある程度の答えが生まれてきた」として三つに分けます。① 最も重要になる能力、② 私たちが作れる唯一の堀、③ やってはいけないこと。実際の再生順は ① → やってはいけないこと → 堀 です。",
        ],
        "s1_claims_title": "動画の主張 · 本ページでの扱い",
        "s1_claims": table(
            ["主張", "動画内の根拠", "本ページの扱い"],
            [["AI 時代に最も大事な能力は理解", "0:44 CHAPTER 1 カード · 0:56 カーパシー映像", "画面・ナレーションを引用"],
             ["思考は外注できるが理解は外注できない", "0:56–1:03 カーパシー映像＋字幕", "映像を引用"],
             ["コーディングエージェントとの相互増幅(mutual amplification)", "1:05–1:58 オスマニのポッドキャスト映像", "映像を引用（英語原文併記）"],
             ["アモデイは理解を広げるために Claude を使う", "1:40 記事カード＋1:59 ナレーション", "ナレーションを引用"],
             ["私の理解が AI になり現実になる", "2:31–2:41 ナレーション", "主張として表示"],
             ["1 週間 18 億ウォン——ゲームを深く理解した代表", "2:55–3:24 ナレーション（Slow Bound）", "ナレーション引用・未検証"],
             ["理解していないことを AI に任せるな", "3:38 CHAPTER 2 カード · 3:40–3:59 ナレーション", "ナレーションを引用"],
             ["並列エージェントの適正数はレビューできる数", "4:01 オスマニの文章（ナレーション引用）", "間接引用"],
             ["事業 9 社 → 1 社で売上が急増", "4:08–4:32 アレックス・ホルモジ事例", "ナレーション引用・未検証"],
             ["信頼は人が作れる唯一の堀", "5:50 CHAPTER 3 カード · 5:56 オスマニ映像 · 7:14", "主張として表示"]]
        ),
        "s2_title": "第 1 章——最も大事な能力：理解",
        "s2_p": [
            "0:44 黒いカード <b>CHAPTER 1 · 가장 중요한 능력</b>。「この AI エンジニアたちのインタビューを見ると驚くほど似たことを言う。たった一文を理解すればいい」。",
            "OpenAI 初期メンバー、アンドレイ・カーパシー：<b>「思考は外注できるが、理解は外注できない」</b>（0:56。画面の韓国語字幕は「全体の概要と思考は外注できるが」）。",
            "グーグルのエンジニア、オスマニ（1:05、The Pragmatic Engineer ポッドキャスト）は<b>相互増幅(mutual amplification)</b>を語ります。コーディングエージェントと組むとき、「このセッションで学んだことをログにして、下した決定やぶつかった摩擦も」、さらに intentionality と好奇心を持つことで、「モデルと働きながらも、物事の仕組みについての認知的な理解を少しは保てる」と。",
            "Claude の共同創業者ダリオ・アモデイも理解を広げるために Claude を使うと言います（1:40 記事カード、1:59 ナレーション）。「世界で最も優れたエンジニアを集めると、みんな同じことを言う。<b>もっと深く理解しなければならない</b>」。",
        ],
        "s2_fig1_cap": "<b>0:56</b> カーパシーの映像——「思考は外注できるが、理解は外注できない」。EP01 のラベルと画面字幕を合わせて転記しました。",
        "s2_fig2_cap": "<b>1:05</b> オスマニのポッドキャスト映像——ラベルは “The Pragmatic Engineer — From Chrome DevTools to AI Engineering, with Addy Osmani”。“mutual amplification” の発話とログ・決定・摩擦の問いを転記しました。",
        "s2_fig3_cap": "<b>1:40</b> 画面に出た記事カード “What does Anthropic talk to Claude about?”——アモデイが Claude をどう使うかを扱った記事です。カードのレイアウトを図で再現しました。",
        "s3_title": "私の理解が AI になる",
        "s3_p": [
            "なぜこの人たちは理解に執着するのか。著者の説明は「これらのエンジニアには、<b>AI が自分の理解しているすべてを実装してくれるという信念</b>がある」です。モデルが進歩するほど思考・理解・実装のギャップは縮まり、「結局 <b>私の理解が AI になり、私の理解が現実</b>になる」（2:31–2:41）。",
            "「実際、AI で多く稼いだ人を見ると、AI の使い手ではない。むしろ一つの分野を深く掘った、暗黙知が厚い<b>オタク</b>に近い」（2:44–2:53）。",
            "例に、1 週間で 18 億ウォンの売上を作った <b>Slow Bound</b> のキム・ミン代表。「AI はうまく使えない。でもゲームへの理解がすごく深かった」。世界で一番面白いゲームが何かを知っていて、形になるまで<b>AI を叩き続けた</b>。ユーザーも面白がり、バイラルになり、売れた（2:55–3:24）。",
            "だから「AI 時代の<b>唯一のボトルネックは私の理解</b>。理解できれば実装できる。どの領域でも」（3:26–3:38）。",
        ],
        "s3_diag_cap": "ナレーションの図——思考・理解・実装のギャップが縮むほど「私の理解＝実装＝現実」に近づく。2:31–2:41 のナレーションを図に整理しました。",
        "s3_diag_aria": "思考・理解・実装の三つの箱。思考と理解のギャップは大きく、理解と実装のギャップは縮まり、やがて私の理解が現実になる図",
        "gap_sub": "AI 時代：思考・理解・実装のギャップ",
        "gap_a": "思考", "gap_b": "理解", "gap_c": "実装",
        "gap_g1": "ギャップ大", "gap_g2": "ギャップ縮小",
        "gap_end": "理解＝現実",
        "gap_note": "モデルが強いほど実装が速くなりギャップはさらに縮む——やがて「私の理解が AI になる」（2:31–2:41）",
        "s3_case_cap": "ナレーションの事例——Slow Bound キム・ミン代表：1 週間 18 億ウォン。AI の技ではなくゲームへの深い理解がボトルネックを破りました。",
        "s3_case_aria": "1 週間 18 億ウォンの事例カード：ゲームへの深い理解、一番面白いゲームを知り AI を叩いて完成、ユーザーが面白がりバイラル",
        "cs_sub": "CASE · 2:55–3:24 · ナレーション引用（未検証）",
        "cs_big": "18億", "cs_bigsub": "1 週間で作った売上（ナレーションの表現）",
        "cs_who": "Slow Bound · キム・ミン代表（字幕表記）",
        "cs_1": "一つの分野を深く掘った暗黙知——ゲームへの理解",
        "cs_2": "世界で一番面白いゲームを知り、完成まで AI を叩き続けた",
        "cs_3": "ユーザーも面白がる → バイラル → 売上",
        "cs_note": "数値と固有名詞は動画のナレーションと自動字幕の表記をそのまま転記したもので、独自検証はしていません。",
        "s4_title": "第 2 章——やってはいけないこと",
        "s4_p": [
            "0:38 黒いカード <b>CHAPTER 2 · 하지 말아야 될 것</b>。「逆に AI 時代に最も気をつけるべきは、<b>理解していないことを AI に任せる</b>こと。あるいは自分が理解できない環境に入ること」（3:40–3:47）。",
            "「理解もしないで AI にあれこれ任せる人たちのうち、<b>まともなインパクトを作った人を一人も見たことがない</b>」（3:51–3:59）。根拠としてオスマニの文章「<b>並列エージェントの適正数は、実際にきちんとレビューできる数だ</b>」（4:01）を引きます。",
            "続いてアレックス・ホルモジの話（4:06–4:32）。事業を 9 社運営していたが売上が伸びず、翌年に最も得意な一社だけを残して他を売却したら、売上がむしろ<b>急増</b>した。常々「最も得意なワン・シングに集中せよ」と言っていると伝えます。",
            "著者は「エージェントだけを数十個回している人たち」と重なるとし、「理解できないものは、むしろ任せないほうがいい」（4:33–4:43）。ボットを並べて自動化すれば「何をしているかも分からず、頭は過負荷で、むしろ<b>理解が減る環境</b>になる」（4:43–4:53）。",
        ],
        "s4_fig1_cap": "<b>4:01</b> ナレーションが引用したオスマニの文章——「並列エージェントの適正数は、実際にきちんとレビューできる数だ」。同じ瞬間に画面上を論文・文書カードが流れます。",
        "s4_fig2_cap": "<b>4:06–4:32</b> ホルモジの映像と事業の絞り込み事例——9 社 → 最も得意な 1 社 → 売上急増（ナレーション説明）。",
        "s4_diag_cap": "ホルモジの事例を数字に整理——事業 9 社から 1 社に減らしたら売上がむしろ急増（4:08–4:32、ナレーション引用）。",
        "s4_diag_aria": "9 社の箱から矢印で一つの強調された箱へ、その後に売上が急上昇するグラフ",
        "hm_sub": "Alex Hormozi · 9 → 1 · revenue up（ナレーション引用）",
        "hm_l": "9 社", "hm_r": "最も得意な一社", "hm_one": "1",
        "hm_up": "売上急増", "hm_note": "4:08–4:32 ナレーション説明 · 動画に具体的な数値はありません",
        "s5_title": "知的好奇心というドライブ",
        "s5_p": [
            "ただし二つの場合を区別します。「忙しそうに見せるため、みんなやっているからやる」のと、「<b>本当に知的好奇心から別の分野を深く掘る場合</b>」は違う（4:58–5:07）。",
            "「<b>知的好奇心こそ、深い理解のための最も良いドライブです</b>」。著者自身もストーリーテリング・編集・サムネイルを「誰かに命じられてではなく」好奇心から深掘りしていると言います。その状態では AI にやってくれと頼むのではなく、<b>AI を通してその分野を理解しようと</b>掘り下げます（5:07–5:33）。",
            "「複数の分野を同時にやっても構わない。ただ、何をしているかも分からず、みんなやっているから・かっこよく見えるからと、理解しないまま AI に任せるのは避けよう」（5:36–5:47）。",
        ],
        "s5_fig_cap": "<b>5:07–5:33</b> 著者自身の例——ストーリーテリング・編集・サムネイル。命じられてではなく好奇心で深掘りする。",
        "s6_title": "第 3 章——唯一の堀：信頼",
        "s6_p": [
            "5:50 黒いカード <b>CHAPTER 3 · 유일한 해자</b>。問いは「AI 時代に人は果たして堀を作れるのか」です。オスマニの映像（5:56）：1〜2 年後にモデルが追いついても、<b>「エンジニアがこれらのシステムに対して答えられる(accountable / answerable)必要がある」</b>。「それは一晩では起きない。<b>あるシステムを理解し、人々があなたを信頼し、その専門性を持っているときに起きる</b>」。",
            "著者は「これまで積み上げた信頼と責任は、他人が簡単には真似できない」とつなげます（6:27）。ユ・ギユン教授は未来レポートで「プラットフォームの支配者かインフルエンサーになれ」、ソン・ギルヨン作家は「呼名社会で自分の名前を知らせよ」と言う（6:35–6:47）。",
            "だから「他の人に好かれ、<b>信頼</b>されること以外に、AI 時代に堀は作れない」（6:50–6:58）。SNS を一つはやるべき理由もここにあります——「信頼を積むには、まず人が『自分が存在する』と知る必要がある」（7:00–7:12）。",
            "「<b>信頼</b>は AI 時代、人が作れて AI が作れない唯一の堀です」（7:14–7:18）。",
        ],
        "s6_diag_cap": "オスマニの映像を順に整理——システムを理解 → 人々の信頼 → 答えられる人 → AI が作れない堀。",
        "s6_diag_aria": "システムを理解、人々の信頼、答えられる人 の三つの箱が矢印で結ばれ、最後に AI が作れない唯一の堀の箱",
        "hd_sub": "Addy Osmani · 5:56 · accountable / answerable",
        "hd_1": "システムを理解", "hd_2": "人々の信頼", "hd_3": "答えられる人",
        "hd_4": "AI が作れない唯一の堀", "hd_4b": "7:14 —— 人が作れて、AI にはできないもの",
        "hd_note": "“That happens when you understand a system, people trust you and you have that expertise.”",
        "s6_fig_cap": "<b>5:56</b> オスマニの映像——“we still need engineers to be answerable for these different systems…” 英語の発話を転記しました。",
        "s6_fig2_cap": "<b>6:35–6:47</b> ナレーションが並べた二つの言葉——ユ・ギユン教授の未来レポート（プラットフォーム支配者・インフルエンサー）とソン・ギルヨン作家の「呼名社会」。",
        "s7_title": "まとめ：理解と信頼",
        "s7_p": [
            "「AI 時代、結局最も大事なのは<b>理解と信頼</b>です」（7:20）。モデルが十分強く理解したものは実装できるので、やるべきは AI ボットを作って「私たちも分からないことをしているふり」をするのではなく、<b>本当に上手になりたい・好きな分野をいくつか深く理解し深く掘ること</b>（7:22–7:45）。",
            "二つ目は<b>信頼を積むこと</b>。「なぜならそれは AI が唯一、人の代わりにできないことだからです」（7:45–7:49）。",
        ],
        "s7_tbl": table(["やること", "動画での表現"],
            [["理解する", "「本当に上手になりたい、好きな分野をいくつか深く理解し深く掘るんです」"],
             ["任せない (X)", "「AI ボットをいくつも作って、分かりもしないことをしているふり」——「忙しいふり」"],
             ["分からなければ任せない", "「理解できないものは、むしろ任せないほうがいい」"],
             ["信頼を積む", "「AI が唯一、人の代わりにできないもの」——唯一の堀"]]),
        "s8_title": "制作方法・出典・原文",
        "s8_p": [
            "1920×1080 の横長トーキングヘッドです。灰色の背景、マイクの前の話者（濃紺の T シャツ、眼鏡）。画面構成：① 黒い CHAPTER カード（0:44 / 3:38 / 5:50）、② 左上の 3 段チャプターチップ、③ 挿入映像・カード（0:56 カーパシー、1:05 オスマニのポッドキャスト、1:40 記事カード、4:01 オスマニの文章、4:06 ホルモジ、5:56 オスマニ映像）、④ 下部の黒い字幕バー。",
            "YouTube の説明欄・タグ・公開チャプターは空です。チャプターの境界は動画内の CHAPTER カードから読み取りました。",
        ],
        "s8_metrics_title": "自動分解結果",
        "s8_metrics": "__METRICS__",
        "s8_note": "__METRICS_NOTE__",
        "s8_sources": [
            "元動画：<a href='https://youtu.be/qFfcule74rc' target='_blank' rel='noopener'>https://youtu.be/qFfcule74rc</a> — 애드(ED)「저한테 8분만 주시면…」、2026.12.19 公開、7:50。",
            "引用映像：0:56 カーパシー（EP01 ラベル）、1:05 The Pragmatic Engineer — “From Chrome DevTools to AI Engineering, with Addy Osmani”、4:06 ホルモジ、5:56 オスマニ映像。1:40 カードのタイトルは “What does Anthropic talk to Claude about?”。",
            "本ページは学習目的の非公式な解剖で、ED および引用された人物・企業とは関係ありません。数値・引用は動画の発話と画面からの転記で、独自検証はしていません。自動字幕に基づく固有名詞（オスマニ、ユ・ギユン、Slow Bound など）は表記が不正確な場合があります。",
            "すべての画面は動画のカード・字幕・図を写真・人物なしで SVG に描き直したものです（肖像権）。元の mp4 は本サイトでホストしていません。権利者の要請があれば公開を停止します。",
        ],
        "transcript_title": "原文字幕（韓国語）",
        "transcript_note": "動画の韓国語自動字幕を段落に分けた原文です。挿入された英語映像の部分は自動文字起こしの英語行が混ざっています。",
        "footer_left": "元動画：<a href='https://youtu.be/qFfcule74rc' target='_blank' rel='noopener'>애드(ED)</a><br>解剖 · 整理：dogebi",
        "footer_right": "数値は動画の発話・画面表示を引用したもので、独自検証はしていません。<br>2026.12.21 · スナップショット",
    },
}

ORDER = ["ko", "en", "zh", "ja"]
DIRS = {"ko": "", "en": "en/", "zh": "zh/", "ja": "ja/"}

METRICS_TBL = {
    "ko": table(["항목", "값"],
        [["길이 · 해상도 · fps", "470.7초 · 1920×1080 · 30fps (16:9)"],
         ["샷 수", "25개 (평균 18.8초) · 컷 18 · 점프컷 6"],
         ["자동 추정 제작 방식", "3D 렌더 74% · 코드/템플릿 16% · AI 생성 영상 11% — 신뢰도 0.385 (픽셀 통계만, VLM 미사용)"],
         ["오버레이 검출", "자막 · 타이틀 · 텍스트 라벨 · 정적 그래픽 · 스타일 텍스트(花字) · 스티커/GIF"],
         ["패키징", "자막 44줄 · 텍스트 라벨 27 · 타이틀 3 · 스티커/GIF 5 (OCR 타임라인)"],
         ["오디오", "라우드니스 -18.0 dBFS · 피크 0.0 dBFS · 음성 44.6% 구간(피치 약 143.6Hz, 남성 쪽) · 지속 음악 없음 · SFX 후보 232개(ding 75 · pop 84 · whoosh 63 · typing 8 · hit 2 — 모두 미확정)"]]),
    "en": table(["Item", "Value"],
        [["Runtime · size · fps", "470.7 s · 1920×1080 · 30 fps (16:9)"],
         ["Shots", "25 (avg 18.8 s) · cuts 18 · jump cuts 6"],
         ["Auto production guess", "3D render 74% · code/template 16% · AI-generated video 11% — confidence 0.385 (pixel statistics only, no VLM)"],
         ["Overlay detection", "subtitles · title · text labels · static graphics · styled text · sticker/GIF"],
         ["Packaging", "44 subtitle lines · 27 text labels · 3 titles · 5 stickers/GIFs (OCR timeline)"],
         ["Audio", "loudness -18.0 dBFS · peak 0.0 dBFS · voice 44.6% of duration (pitch ~143.6 Hz, male-leaning) · no sustained music · 232 SFX candidates (ding 75 · pop 84 · whoosh 63 · typing 8 · hit 2 — all unconfirmed)"]]),
    "zh": table(["项目", "数值"],
        [["时长 · 分辨率 · 帧率", "470.7 秒 · 1920×1080 · 30fps（16:9）"],
         ["镜头数", "25 个（平均 18.8 秒）· 硬切 18 · 跳切 6"],
         ["自动推断制作方式", "3D 渲染 74% · 代码/模板 16% · AI 生成视频 11%——置信度 0.385（仅像素统计，未用 VLM）"],
         ["检测到的叠加层", "字幕 · 标题 · 文字标签 · 静态图形 · 花字 · 贴纸/GIF"],
         ["包装层", "字幕 44 行 · 文字标签 27 · 标题 3 · 贴纸/GIF 5（OCR 时间线）"],
         ["音频", "响度 -18.0 dBFS · 峰值 0.0 dBFS · 人声占 44.6% 时长（音高约 143.6Hz，偏男声）· 无持续音乐 · 音效候选 232 个（ding 75 · pop 84 · whoosh 63 · typing 8 · hit 2——均未确定）"]]),
    "ja": table(["項目", "値"],
        [["尺 · 解像度 · fps", "470.7 秒 · 1920×1080 · 30fps（16:9）"],
         ["ショット数", "25（平均 18.8 秒）· カット 18 · ジャンプカット 6"],
         ["制作方法の自動推定", "3D レンダー 74% · コード/テンプレート 16% · AI 生成映像 11% — 信頼度 0.385（画素統計のみ、VLM 未使用）"],
         ["検出したオーバーレイ", "字幕 · タイトル · テキストラベル · 静的グラフィック · 装飾テキスト · ステッカー/GIF"],
         ["パッケージ層", "字幕 44 行 · テキストラベル 27 · タイトル 3 · ステッカー/GIF 5（OCR タイムライン）"],
         ["音声", "ラウドネス -18.0 dBFS · ピーク 0.0 dBFS · 音声 44.6% の区間（ピッチ約 143.6Hz、男性寄り）· 持続的な音楽なし · SFX 候補 232 件（ding 75 · pop 84 · whoosh 63 · typing 8 · hit 2 — すべて未確定）"]]),
}
METRICS_NOTE = {
    "ko": "<b>자동 분류는 참고용입니다.</b> 실제 영상은 실사 토킹헤드 + 삽입 클립/카드 + 검은 CHAPTER 카드이고, VLM 없이 픽셀 통계만으로 분류해 토킹헤드를 3D 렌더로 읽었습니다(신뢰도 0.385). 삽입된 팟캐스트·인터뷰 클립도 3D·AI 영상 비율에 섞여 있습니다.",
    "en": "<b>The automatic classification is only a hint.</b> The actual video is a live-action talking head plus inserted clips/cards and black CHAPTER cards; classified from pixel statistics alone without a VLM, the classifier read the talking head as 3D render (confidence 0.385). The inserted podcast/interview clips are mixed into the 3D and AI-video buckets too.",
    "zh": "<b>自动分类仅供参考。</b>实际是实拍口播 + 插入片段/卡片 + 黑色 CHAPTER 卡片；未使用 VLM、仅凭像素统计分类，把口播判成了 3D 渲染（置信度 0.385）。插入的播客/访谈片段也被算进了 3D 与 AI 视频比例。",
    "ja": "<b>自動分類は参考値です。</b>実際は実写トーキングヘッド + 挿入映像・カード + 黒い CHAPTER カードで、VLM なしの画素統計のみの分類がトーキングヘッドを 3D レンダーと判定しました（信頼度 0.385）。挿入されたポッドキャスト・インタビュー映像も 3D・AI 映像の比率に混ざっています。",
}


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
<div class="chartwrap">{agenda_svg(code, d["kicker"])}<p class="chartcap">{esc(AG_CAP[code])}</p></div>
<h3>{esc(d["s1_claims_title"])}</h3>
{d["s1_claims"]}
</section>'''

    s2 = f'''<section id="s2">
<p class="kicker">02</p>
<h2>{esc(d["s2_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s2_p"])}
{redrawn("karpathy", d["s2_fig1_cap"], code)}
{redrawn("osmani", d["s2_fig2_cap"], code)}
{redrawn("dario", d["s2_fig3_cap"], code)}
</section>'''

    s3 = f'''<section id="s3">
<p class="kicker">03</p>
<h2>{esc(d["s3_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s3_p"])}
<div class="chartwrap">{gap_svg(d, d["s3_diag_aria"])}<p class="chartcap">{d["s3_diag_cap"]}</p></div>
<div class="chartwrap">{case_svg(d, d["s3_case_aria"])}<p class="chartcap">{d["s3_case_cap"]}</p></div>
</section>'''

    s4 = f'''<section id="s4">
<p class="kicker">04</p>
<h2>{esc(d["s4_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s4_p"])}
{redrawn("osmani_blog", d["s4_fig1_cap"], code)}
<div class="chartwrap">{hormozi_svg(d, d["s4_diag_aria"])}<p class="chartcap">{d["s4_diag_cap"]}</p></div>
{redrawn("hormozi", d["s4_fig2_cap"], code)}
</section>'''

    s5 = f'''<section id="s5">
<p class="kicker">05</p>
<h2>{esc(d["s5_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s5_p"])}
{redrawn("curiosity", d["s5_fig_cap"], code)}
</section>'''

    s6 = f'''<section id="s6">
<p class="kicker">06</p>
<h2>{esc(d["s6_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s6_p"])}
{redrawn("hedge", d["s6_fig_cap"], code)}
<div class="chartwrap">{hedge_svg(d, d["s6_diag_aria"])}<p class="chartcap">{d["s6_diag_cap"]}</p></div>
{redrawn("social", d["s6_fig2_cap"], code)}
</section>'''

    s7 = f'''<section id="s7">
<p class="kicker">07</p>
<h2>{esc(d["s7_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s7_p"])}
{d["s7_tbl"]}
</section>'''

    s8 = f'''<section id="s8">
<p class="kicker">08</p>
<h2>{esc(d["s8_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s8_p"])}
<h3>{esc(d["s8_metrics_title"])}</h3>
{METRICS_TBL[code]}
<p class="small">{METRICS_NOTE[code]}</p>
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
