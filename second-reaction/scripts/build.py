#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the 4-locale teardown site for the WeChat Channels talk
「第一反应都想退，拉开差距的是第二反应」 by 李尚龙 (11:51).
All visuals are inline SVG redrawn from what the video says; no video frames ship."""
import json, os, re, html

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATE = "2026.12.30"
SLUG = "second-reaction"
OWNER = "dogebi"


# ---------- shared geometry helpers ----------
def esc(s):
    return html.escape(str(s), quote=True)


def units(s):
    n = 0.0
    for ch in s:
        n += 1.0 if ord(ch) > 0x2E80 else 0.56
    return n


def wrap(s, maxu):
    """Greedy wrap by estimated display width (CJK = 1, latin = 0.56)."""
    words = s.split(" ")
    lines, cur = [], ""
    def flush():
        nonlocal cur
        if cur:
            lines.append(cur)
            cur = ""
    if maxu >= units(s):
        return [s]
    # if CJK-heavy, wrap by characters; otherwise by words
    if units(s) / max(1, len(s)) > 0.75:
        for ch in s:
            if units(cur + ch) > maxu:
                lines.append(cur)
                cur = ch
            else:
                cur += ch
        if cur:
            lines.append(cur)
        return lines
    for w in words:
        cand = (cur + " " + w).strip()
        if units(cand) > maxu and cur:
            flush()
            cur = w
        else:
            cur = cand
    flush()
    return lines


def lines_at(x, y, lines, fs=12.5, fill="var(--ink-2)", anchor="start", lh=None, weight=None):
    lh = lh or fs * 1.45
    out = []
    w = f' font-weight="{weight}"' if weight else ""
    for i, ln in enumerate(lines):
        out.append(f'<text x="{x}" y="{y + i * lh:.1f}" font-size="{fs}" fill="{fill}" '
                   f'text-anchor="{anchor}"{w}>{esc(ln)}</text>')
    return "".join(out)


def svgwrap(vb, body, aria):
    return (f'<svg viewBox="0 0 {vb[0]} {vb[1]}" role="img" aria-label="{esc(aria)}" '
            f'xmlns="http://www.w3.org/2000/svg" '
            f'font-family="system-ui,-apple-system,Segoe UI,Noto Sans CJK SC,Noto Sans CJK JP,Noto Sans CJK KR,sans-serif">'
            f'{body}</svg>')


def box(x, y, w, h, fill="var(--paper-2)", stroke="var(--rule)", r=10, sw=1.4):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{sw}"/>')


def arrow_r(x1, y, x2, color="var(--accent)"):
    return (f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{color}" stroke-width="2" '
            f'marker-end="url(#arr)"/>')


def arrow_defs(color="var(--accent)"):
    return (f'<defs><marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" '
            f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{color}"/></marker></defs>')


# ---------- diagrams ----------
def svg_fear(L):
    b = [f'<text x="20" y="40" font-size="16" font-weight="700" fill="var(--ink)">{esc(L["d_fear_t"])}</text>']
    rows = [("91×", "var(--accent)", L["d_fear_r1"]),
            ("30×", "var(--accent-2)", L["d_fear_r2"]),
            ("+100%", "var(--ink-3)", L["d_fear_r3"])]
    w, gap = 276, 16
    x = 20
    for i, (val, col, lab) in enumerate(rows):
        b.append(box(x, 62, w, 150))
        b.append(f'<rect x="{x}" y="62" width="{w}" height="5" rx="2" fill="{col}"/>')
        b.append(f'<text x="{x + 18}" y="{62 + 62}" font-size="38" font-weight="700" fill="var(--ink)">{esc(val)}</text>')
        b.append(lines_at(x + 18, 62 + 96, wrap(lab, 22), fs=12, fill="var(--ink-3)"))
        x += w + gap
    b.append(f'<text x="20" y="248" font-size="11.5" fill="var(--ink-3)">{esc(L["d_fear_foot"])}</text>')
    return svgwrap((900, 268), "".join(b), L["d_fear_aria"])


def svg_hist(L):
    ws, ns, fs_, os_ = L["d_hist_w"], L["d_hist_n"], L["d_hist_f"], L["d_hist_o"]
    b = [f'<text x="20" y="34" font-size="16" font-weight="700" fill="var(--ink)">{esc(L["d_hist_t"])}</text>']
    # column header
    cols = [(20, 6), (112, 17), (300, 25), (628, 21)]
    y = 66
    heights = []
    for i in range(6):
        l1 = wrap(fs_[i], cols[2][1])
        l2 = wrap(os_[i], cols[3][1])
        h = 26 + max(len(l1), len(l2)) * 17 + 16
        heights.append(h)
    total = 66 + sum(heights) + 40
    y = 62
    for i in range(6):
        h = heights[i]
        fill = "var(--paper-2)" if i % 2 == 0 else "var(--card)"
        b.append(f'<rect x="10" y="{y}" width="880" height="{h - 8}" rx="8" fill="{fill}" stroke="var(--rule)" stroke-width="1"/>')
        b.append(f'<text x="26" y="{y + 26}" font-size="12.5" font-weight="700" fill="var(--accent)">{esc(ws[i])}</text>')
        b.append(lines_at(112, y + 26, wrap(ns[i], cols[1][1]), fs=13, fill="var(--ink)", weight="700"))
        b.append(lines_at(300, y + 26, wrap(fs_[i], cols[2][1]), fs=12.5, fill="var(--ink-2)"))
        b.append(lines_at(628, y + 26, wrap(os_[i], cols[3][1]), fs=12.5, fill="var(--ink-3)"))
        y += h
    b.append(f'<text x="20" y="{y + 20}" font-size="12" fill="var(--ink-3)">{esc(L["d_hist_foot"])}</text>')
    return svgwrap((900, total), "".join(b), L["d_hist_aria"])


def svg_paper(L):
    b = [f'<text x="20" y="34" font-size="16" font-weight="700" fill="var(--ink)">{esc(L["d_paper_t"])}</text>']
    # left box
    b.append(box(20, 62, 380, 118))
    b.append(f'<text x="210" y="96" text-anchor="middle" font-size="14" font-weight="700" fill="var(--accent)">{esc(L["d_paper_lt"])}</text>')
    b.append(lines_at(210, 126, wrap(L["d_paper_ls"], 26), fs=13, anchor="middle", fill="var(--ink)"))
    # right box
    b.append(box(500, 62, 380, 118))
    b.append(f'<text x="690" y="96" text-anchor="middle" font-size="14" font-weight="700" fill="var(--accent-2)">{esc(L["d_paper_rt"])}</text>')
    b.append(lines_at(690, 126, wrap(L["d_paper_rs"], 26), fs=13, anchor="middle", fill="var(--ink)"))
    # middle double arrow
    b.append('<line x1="410" y1="112" x2="490" y2="112" stroke="var(--ink-3)" stroke-width="2" stroke-dasharray="5 5" marker-end="url(#arr)" marker-start="url(#arr)"/>')
    b.append(f'<text x="450" y="210" text-anchor="middle" font-size="12.5" fill="var(--ink-3)">{esc(L["d_paper_mid"])}</text>')
    b.append(f'<text x="20" y="250" font-size="12.5" fill="var(--ink-2)">{esc(L["d_paper_foot"])}</text>')
    return svgwrap((900, 272), arrow_defs("var(--ink-3)") + "".join(b), L["d_paper_aria"])


def svg_hydro(L):
    b = [f'<text x="20" y="34" font-size="16" font-weight="700" fill="var(--ink)">{esc(L["d_hydro_t"])}</text>']
    steps = [(L["d_hydro_1t"], L["d_hydro_1s"]), (L["d_hydro_2t"], L["d_hydro_2s"]),
             (L["d_hydro_3t"], L["d_hydro_3s"]), (L["d_hydro_4t"], L["d_hydro_4s"])]
    w, gap = 196, 24
    x = 20
    for i, (t, s) in enumerate(steps):
        b.append(box(x, 58, w, 132))
        b.append(f'<text x="{x + 14}" y="{58 + 30}" font-size="12" font-weight="700" fill="var(--accent)">{i + 1:02d}</text>')
        b.append(lines_at(x + 14, 58 + 54, wrap(t, 15), fs=12.5, fill="var(--ink)", weight="700"))
        b.append(lines_at(x + 14, 58 + 96, wrap(s, 16), fs=11.5, fill="var(--ink-3)"))
        if i < 3:
            b.append(arrow_r(x + w + 2, 124, x + w + gap - 4))
        x += w + gap
    b.append(box(20, 206, 860, 40, fill="var(--card)"))
    b.append(f'<text x="34" y="232" font-size="12.5" fill="var(--ink-2)">{esc(L["s6"]["hydro_seen"])}</text>')
    b.append(f'<text x="20" y="274" font-size="12" fill="var(--ink-3)">{esc(L["d_hydro_foot"])}</text>')
    return svgwrap((900, 292), arrow_defs() + "".join(b), L["d_hydro_aria"])


def svg_kodak(L):
    b = [f'<text x="20" y="34" font-size="16" font-weight="700" fill="var(--ink)">{esc(L["d_kodak_t"])}</text>']
    # Kodak panel
    b.append(box(20, 58, 420, 158))
    b.append(f'<text x="40" y="88" font-size="15" font-weight="700" fill="var(--ink)">{esc(L["d_kodak_kn"])}</text>')
    b.append(f'<text x="40" y="116" font-size="12.5" fill="var(--ink-2)">{esc(L["d_kodak_k1"])}</text>')
    b.append('<line x1="40" y1="128" x2="420" y2="128" stroke="var(--rule)" stroke-width="1.2"/>')
    b.append(f'<text x="40" y="154" font-size="12.5" fill="var(--ink-2)">{esc(L["d_kodak_k2"])}</text>')
    # Xerox panel
    b.append(box(460, 58, 420, 158))
    b.append(f'<text x="480" y="88" font-size="15" font-weight="700" fill="var(--ink)">{esc(L["d_kodak_xn"])}</text>')
    b.append(f'<text x="480" y="116" font-size="12.5" fill="var(--ink-2)">{esc(L["d_kodak_x1"])}</text>')
    b.append('<line x1="480" y1="128" x2="860" y2="128" stroke="var(--rule)" stroke-width="1.2"/>')
    b.append(f'<text x="480" y="154" font-size="12.5" fill="var(--ink-2)">{esc(L["d_kodak_x2"])}</text>')
    b.append(f'<text x="20" y="252" font-size="12.5" fill="var(--ink-2)">{esc(L["d_kodak_foot"])}</text>')
    return svgwrap((900, 272), "".join(b), L["d_kodak_aria"])


def svg_three(L):
    b = [f'<text x="20" y="34" font-size="16" font-weight="700" fill="var(--ink)">{esc(L["d_three_t"])}</text>']
    w, gap = 276, 16
    x = 20
    for i in range(1, 4):
        t, s = L[f"d_three_{i}t"], L[f"d_three_{i}s"]
        b.append(box(x, 58, w, 158))
        b.append(f'<circle cx="{x + 26}" cy="{58 + 28}" r="13" fill="var(--accent)"/>')
        b.append(f'<text x="{x + 26}" y="{58 + 33}" text-anchor="middle" font-size="13" font-weight="700" fill="var(--paper)">{i}</text>')
        b.append(lines_at(x + 48, 58 + 34, wrap(t, 15), fs=13, fill="var(--ink)", weight="700"))
        b.append(lines_at(x + 16, 58 + 74, wrap(s, 20), fs=12, fill="var(--ink-2)"))
        x += w + gap
    b.append(f'<text x="20" y="248" font-size="12.5" fill="var(--ink-2)">{esc(L["d_three_foot"])}</text>')
    return svgwrap((900, 266), "".join(b), L["d_three_aria"])


def svg_q(L):
    b = [f'<text x="20" y="34" font-size="16" font-weight="700" fill="var(--ink)">{esc(L["d_q_t"])}</text>']
    qs = [L["d_q_1"], L["d_q_2"], L["d_q_3"]]
    y = 62
    for i, q in enumerate(qs):
        b.append(box(20, y, 860, 50))
        b.append(f'<text x="40" y="{y + 30}" font-size="13.5" fill="var(--ink)">{esc(q)}</text>')
        y += 60
    b.append(box(20, y + 6, 410, 44, fill="var(--paper-2)", stroke="var(--accent)"))
    b.append(f'<text x="225" y="{y + 33}" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--accent)">{esc(L["d_q_ok"])}</text>')
    b.append(box(450, y + 6, 430, 44, fill="var(--paper-2)", stroke="var(--accent-2)"))
    b.append(f'<text x="665" y="{y + 33}" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--accent-2)">{esc(L["d_q_no"])}</text>')
    b.append(f'<text x="20" y="{y + 80}" font-size="12.5" fill="var(--ink-2)">{esc(L["d_q_paper"])}</text>')
    return svgwrap((900, y + 104), "".join(b), L["d_q_aria"])


DIAGRAMS = {"fear": svg_fear, "hist": svg_hist, "paper": svg_paper,
            "hydro": svg_hydro, "kodak": svg_kodak, "three": svg_three, "q": svg_q}

from text_i18n import T


def page(lang):
    L = T[lang]
    pre = "" if lang == "ko" else "../"
    svg = {k: fn(L) for k, fn in DIAGRAMS.items()}
    out = []
    A = out.append
    A('<!doctype html>')
    A(f'<html lang="{lang}">')
    A('<head>')
    A('<meta charset="utf-8">')
    A('<meta name="viewport" content="width=device-width, initial-scale=1">')
    A(f'<title>{esc(L["doc_title"])}</title>')
    A(f'<meta name="description" content="{esc(L["doc_desc"])}">')
    A('<meta name="theme-color" content="#ebf0ed" media="(prefers-color-scheme: light)">')
    A('<meta name="theme-color" content="#111b22" media="(prefers-color-scheme: dark)">')
    A('<script>(function(){try{var r=document.documentElement;var s=localStorage.getItem(\'theme\');if(s===\'light\'||s===\'dark\'){r.dataset.theme=s;return;}var d=r.getAttribute(\'data-theme-default\')===\'dark\';var o=!!(window.matchMedia&&window.matchMedia(\'(prefers-color-scheme: dark)\').matches);r.dataset.theme=d?\'dark\':(o?\'dark\':\'light\');}catch(e){}})();</script>')
    A(f'<link rel="stylesheet" href="{pre}styles.css">')
    base = f'https://{OWNER}.github.io/{SLUG}/'
    A(f'<link rel="alternate" hreflang="ko" href="{base}">')
    A(f'<link rel="alternate" hreflang="en" href="{base}en/">')
    A(f'<link rel="alternate" hreflang="zh" href="{base}zh/">')
    A(f'<link rel="alternate" hreflang="ja" href="{base}ja/">')
    A(f'<link rel="alternate" hreflang="x-default" href="{base}">')
    A('</head>')
    A('<body>')
    # topbar
    A('<div class="topbar"><div class="wrap">')
    A(f'<span>{esc(L["topbar"])}</span>')
    A('<span class="right">')
    A('<button class="themebtn" type="button" data-theme-toggle aria-label="Toggle dark mode"><span class="moon" aria-hidden="true"></span><span class="sun" aria-hidden="true"></span></button>')
    A('<span class="langs">')
    home = pre or "./"
    if lang == "ko":
        hrefs = {"ko": "./", "en": "en/", "zh": "zh/", "ja": "ja/"}
    else:
        hrefs = {"ko": "../", "en": "./" if lang == "en" else "../en/",
                 "zh": "./" if lang == "zh" else "../zh/", "ja": "./" if lang == "ja" else "../ja/"}
    labels = {"ko": "KO", "en": "EN", "zh": "中文", "ja": "日本語"}
    for lc in ("ko", "en", "zh", "ja"):
        cls = ' class="on"' if lc == lang else ''
        A(f'<a{cls} href="{hrefs[lc]}">{labels[lc]}</a>')
    A('</span></span></div></div>')
    # hero
    A('<header class="wrap"><div class="hero"><div>')
    A(f'<p class="kicker">{esc(L["kicker"])}</p>')
    A(f'<h1>{esc(L["h1a"])}<br>{esc(L["h1b"])}<br><em>{esc(L["h1em"])}</em></h1>')
    A(f'<p class="lede">{esc(L["lede"])}</p>')
    A('</div>')
    A('<dl class="hero-meta">')
    for k, v in L["meta"]:
        A(f'<dt>{esc(k)}</dt><dd>{esc(v)}</dd>')
    A('</dl></div></header>')
    A('<div class="wrap"><div class="shell">')
    # toc
    A('<aside class="toc">')
    A(f'<div class="toc-title">{esc(L["toc_title"])}</div>')
    for sid, lab in L["toc"]:
        A(f'<a href="#{sid}">{esc(lab)}</a>')
    A('</aside>')
    A('<main>')
    n = 0

    def sec(sid, title, body):
        nonlocal n
        n += 1
        A(f'<section id="{sid}">')
        A(f'<h2><span class="num">{n:02d}</span>{esc(title)}</h2>')
        A(body)
        A('</section>')

    # 01 summary
    s = L["s1"]
    kpis = "".join(f'<div class="kpi"><span class="v">{esc(v)}</span><span class="k">{esc(k)}</span></div>' for v, k in s["kpis"])
    sec("s1", s["title"], f'<p>{esc(s["p1"])}</p><div class="kpis">{kpis}</div><p class="small">{esc(s["small"])}</p>')

    # 02 anatomy
    s = L["s2"]
    rows = "".join(f'<tr><td>{esc(a)}</td><td>{esc(b)}</td><td class="small">{esc(c)}</td></tr>' for a, b, c in s["rows"])
    tl = "".join(f'<div class="tl-row"><span class="tl-time">{esc(t)}</span><span class="tl-title">{esc(tt)}</span><span class="tl-desc">{esc(d)}</span></div>' for t, tt, d in L["chapters"])
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<table><thead><tr><th>{esc(s["th1"])}</th><th>{esc(s["th2"])}</th><th>{esc(s["th3"])}</th></tr></thead><tbody>{rows}</tbody></table>'
            f'<p class="small">{esc(s["small"])}</p>'
            f'<h3>{esc(s["tl_title"])}</h3><div class="timeline">{tl}</div>'
            f'<div class="note">{esc(s["note"])}</div>')
    sec("s2", s["title"], body)

    # 03 fear
    s = L["s3"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<div class="chartwrap">{svg["fear"]}<p class="chartcap">{esc(s["cap_fear"])}</p></div>'
            f'<p>{esc(s["p2"])}</p><p>{esc(s["p3"])}</p>')
    sec("s3", s["title"], body)

    # 04 history
    s = L["s4"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<div class="chartwrap">{svg["hist"]}<p class="chartcap">{esc(s["cap_hist"])}</p></div>'
            f'<p>{esc(s["p2"])}</p><p>{esc(s["p3"])}</p>')
    sec("s4", s["title"], body)

    # 05 paper paradox
    s = L["s5"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<div class="chartwrap">{svg["paper"]}<p class="chartcap">{esc(s["cap_paper"])}</p></div>'
            f'<div class="big-quote">{esc(s["quote"])}</div>'
            f'<p>{esc(s["p2"])}</p>')
    sec("s5", s["title"], body)

    # 06 hydro
    s = L["s6"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<div class="chartwrap">{svg["hydro"]}<p class="chartcap">{esc(s["cap_hydro"])}</p></div>'
            f'<p>{esc(s["p2"])}</p><p>{esc(s["p3"])}</p>')
    sec("s6", s["title"], body)

    # 07 1981 study
    s = L["s7"]
    body = f'<p>{esc(s["p1"])}</p><p>{esc(s["p2"])}</p><p>{esc(s["p3"])}</p>'
    sec("s7", s["title"], body)

    # 08 kodak
    s = L["s8"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<div class="chartwrap">{svg["kodak"]}<p class="chartcap">{esc(s["cap_kodak"])}</p></div>'
            f'<p>{esc(s["p2"])}</p>'
            f'<div class="big-quote">{esc(s["quote"])}</div>'
            f'<p>{esc(s["p3"])}</p>')
    sec("s8", s["title"], body)

    # 09 second reaction
    s = L["s9"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<div class="chartwrap">{svg["three"]}<p class="chartcap">{esc(s["cap_three"])}</p></div>'
            f'<h3>{esc(s["h1"])}</h3><p>{esc(s["p1x"])}</p>'
            f'<h3>{esc(s["h2"])}</h3><p>{esc(s["p2x"])}</p>'
            f'<h3>{esc(s["h3"])}</h3><p>{esc(s["p3x"])}</p>'
            f'<p>{esc(s["p2"])}</p>')
    sec("s9", s["title"], body)

    # 10 three questions
    s = L["s10"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<div class="chartwrap">{svg["q"]}<p class="chartcap">{esc(s["cap_q"])}</p></div>'
            f'<p>{esc(s["p2"])}</p>'
            f'<div class="note">{esc(s["note"])}</div>')
    sec("s10", s["title"], body)

    # 11 applications
    s = L["s11"]
    rows = "".join(f'<tr><td>{esc(a)}</td><td>{esc(b)}</td><td>{esc(c)}</td></tr>' for a, b, c in s["rows"])
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<table><thead><tr><th>{esc(s["th1"])}</th><th>{esc(s["th2"])}</th><th>{esc(s["th3"])}</th></tr></thead><tbody>{rows}</tbody></table>'
            f'<p>{esc(s["p2"])}</p>')
    sec("s11", s["title"], body)

    # 12 closing
    s = L["s12"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<div class="big-quote">{esc(s["quote"])}</div>'
            f'<p>{esc(s["p2"])}</p>')
    sec("s12", s["title"], body)

    # 13 sources
    s = L["s13"]
    ul = "".join(f'<li>{x}</li>' for x in s["caveats"])
    body = (f'<p>{esc(s["p1"])}</p><ul>{ul}</ul>'
            f'<p class="note">{esc(s["note"])}</p>')
    sec("refs", s["title"], body)

    # 14 transcript
    s = L["s14"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<details class="script"><summary>{esc(s["summary"])}</summary><div id="scriptBody"></div></details>')
    sec("script", s["title"], body)

    A('</main></div></div>')
    A(f'<footer><div class="wrap"><span>{esc(L["footer_l"])}</span><span>{esc(L["footer_r"])}</span></div></footer>')
    A(f'<script>window.LANG={json.dumps(lang)};window.ASSET_BASE="../assets/";</script>')
    A(f'<script src="{pre}content.js"></script>')
    A(f'<script src="{pre}transcript.js"></script>')
    A(f'<script src="{pre}app.js"></script>')
    A(f'<script src="{pre}theme.js" defer></script>')
    A('</body></html>')
    return "\n".join(out)


def build_content_and_transcript():
    tl = json.load(open(os.path.join(BASE, "out/packaging/timeline.json"), encoding="utf-8"))["text"]
    caps = [x for x in tl if x.get("kind") == "subtitle"]
    caps.sort(key=lambda x: x["t0"])
    seen, zh = set(), []
    for c in caps:
        t = c.get("text", "")
        # two-line cues come as "中文/English" — keep the Chinese half
        parts = t.split("/")
        zhp = next((p for p in parts if re.search(r"[\u4e00-\u9fff]", p)), "")
        zhp = zhp.strip()
        if not zhp or zhp in seen:
            continue
        seen.add(zhp)
        zh.append((c["t0"], zhp))
    paras, cur, nchar = [], [], 0
    for _, s in zh:
        cur.append(s); nchar += len(s)
        if nchar >= 120:
            paras.append("".join(cur)); cur, nchar = [], 0
    if cur:
        paras.append("".join(cur))
    with open(os.path.join(BASE, "transcript.js"), "w", encoding="utf-8") as f:
        f.write("window.TRANSCRIPT = " + json.dumps(paras, ensure_ascii=False, indent=1) + ";\n")
    ch = {lang: T[lang]["chapters"] for lang in T}
    content = {"chapters": {lang: [[t, tt] for t, tt, _ in ch[lang]] for lang in ch}}
    with open(os.path.join(BASE, "content.js"), "w", encoding="utf-8") as f:
        f.write("window.CONTENT = " + json.dumps(content, ensure_ascii=False, indent=1) + ";\n")
    print("transcript paragraphs:", len(paras), "chars:", sum(len(p) for p in paras))


if __name__ == "__main__":
    for lang in ("ko", "en", "zh", "ja"):
        p = os.path.join(BASE, "index.html") if lang == "ko" else os.path.join(BASE, lang, "index.html")
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w", encoding="utf-8").write(page(lang))
        print("wrote", p)
    build_content_and_transcript()
