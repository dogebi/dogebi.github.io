#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the 4-locale teardown site for the Vibe Mafia Short
「AI, 몇 단계로 쓰고 계세요?」 (66 s). All visuals are inline SVG redrawn from the video's diagram."""
import json, os, re, html

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATE = "2026.12.30"
SLUG = "vibe-mafia-ai-steps"
OWNER = "dogebi"


def esc(s):
    return html.escape(str(s), quote=True)


def units(s):
    return sum(1.0 if ord(ch) > 0x2E80 else 0.56 for ch in s)


def wrap(s, maxu):
    if maxu >= units(s):
        return [s]
    lines, cur = [], ""
    if units(s) / max(1, len(s)) > 0.72:
        for ch in s:
            if units(cur + ch) > maxu:
                lines.append(cur); cur = ch
            else:
                cur += ch
        if cur:
            lines.append(cur)
        return lines
    for w in s.split(" "):
        cand = (cur + " " + w).strip()
        if units(cand) > maxu and cur:
            lines.append(cur); cur = w
        else:
            cur = cand
    if cur:
        lines.append(cur)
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


def defs(color="var(--accent)"):
    return (f'<defs><marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" '
            f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{color}"/></marker></defs>')


def chip(x, y, w, text, fill="var(--card)", stroke="var(--rule)", fs=11.5, tcol="var(--ink-2)", h=26):
    return (box(x, y, w, h, fill=fill, stroke=stroke, r=6, sw=1.1) +
            f'<text x="{x + w/2}" y="{y + h/2 + fs*0.36:.1f}" text-anchor="middle" font-size="{fs}" fill="{tcol}">{esc(text)}</text>')


def svg_steps(L):
    b = [f'<text x="20" y="34" font-size="16" font-weight="700" fill="var(--ink)">{esc(L["d_steps_t"])}</text>']
    rows = [
        ("1", "d_steps_1t", "d_steps_1s", "var(--ink-3)", False),
        ("2", "d_steps_2t", "d_steps_2s", "var(--accent)", False),
        ("3", "d_steps_3t", "d_steps_3s", "var(--accent-2)", True),
    ]
    y = 58
    for num, tk, sk, col, hl in rows:
        h = 86
        b.append(box(20, y, 860, h, fill="var(--card)" if hl else "var(--paper-2)",
                     stroke=col if hl else "var(--rule)", sw=1.8 if hl else 1.3))
        b.append(f'<circle cx="52" cy="{y + 30}" r="15" fill="{col}"/>')
        b.append(f'<text x="52" y="{y + 36}" text-anchor="middle" font-size="15" font-weight="700" fill="var(--paper)">{num}</text>')
        b.append(f'<text x="80" y="{y + 36}" font-size="14.5" font-weight="700" fill="var(--ink)">{esc(L[tk])}</text>')
        b.append(lines_at(80, y + 60, wrap(L[sk], 46), fs=12.5, fill="var(--ink-2)"))
        y += h + 12
    return svgwrap((900, y + 8), "".join(b), L["d_steps_aria"])


def svg_loop(L):
    b = [f'<text x="20" y="34" font-size="16" font-weight="700" fill="var(--ink)">{esc(L["d_loop_t"])}</text>']
    nodes = [(20, "d_loop_1"), (330, "d_loop_2"), (640, "d_loop_3")]
    y, w, h = 70, 240, 62
    for i, (x, k) in enumerate(nodes):
        b.append(box(x, y, w, h, stroke="var(--accent)" if i == 2 else "var(--rule)"))
        b.append(f'<text x="{x + w/2}" y="{y + h/2 + 5}" text-anchor="middle" font-size="14" '
                 f'font-weight="{700 if i == 2 else 500}" fill="var(--ink)">{esc(L[k])}</text>')
        if i < 2:
            b.append(f'<line x1="{x + w + 6}" y1="{y + h/2}" x2="{x + w + 60}" y2="{y + h/2}" '
                     f'stroke="var(--accent)" stroke-width="2" marker-end="url(#arr)"/>')
    # return path
    ly = y + h + 54
    b.append(f'<path d="M760,{y + h + 4} L760,{ly} L140,{ly} L140,{y + h + 6}" fill="none" '
             f'stroke="var(--accent-2)" stroke-width="2" stroke-dasharray="6 5" marker-end="url(#arr2)"/>')
    b.append(f'<text x="450" y="{ly - 10}" text-anchor="middle" font-size="12.5" fill="var(--accent-2)">{esc(L["d_loop_back"])}</text>')
    b.append(chip(560, ly + 16, 320, L["d_loop_tag"], fill="var(--paper-2)", stroke="var(--accent-2)", tcol="var(--accent-2)", fs=12.5, h=28))
    return svgwrap((900, ly + 64), defs("var(--accent)") +
                   '<marker id="arr2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" '
                   'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="var(--accent-2)"/></marker>' + "".join(b),
                   L["d_loop_aria"])


def svg_gap(L):
    """Delegation ladder: three horizontal steps, wider and higher each time."""
    b = [f'<text x="20" y="34" font-size="16" font-weight="700" fill="var(--ink)">{esc(L["d_ladder_t"])}</text>']
    rows = [("1", "d_ladder_1", 20, 300, 70, "var(--ink-3)"),
            ("2", "d_ladder_2", 20, 520, 130, "var(--accent)"),
            ("3", "d_ladder_3", 20, 780, 190, "var(--accent-2)")]
    for num, k, x, w, y, col in rows:
        b.append(f'<rect x="{x}" y="{y}" width="{w}" height="48" rx="9" fill="var(--card)" stroke="{col}" stroke-width="1.6"/>')
        b.append(f'<circle cx="{x + 26}" cy="{y + 24}" r="14" fill="{col}"/>')
        b.append(f'<text x="{x + 26}" y="{y + 29}" text-anchor="middle" font-size="14" font-weight="700" fill="var(--paper)">{num}</text>')
        b.append(f'<text x="{x + 52}" y="{y + 30}" font-size="13.5" fill="var(--ink)">{esc(L[k])}</text>')
    b.append(f'<text x="868" y="58" text-anchor="end" font-size="12.5" fill="var(--accent-2)">{esc(L["d_ladder_arrow"])}</text>')
    b.append(f'<line x1="880" y1="190" x2="880" y2="76" stroke="var(--accent)" stroke-width="2.4" marker-end="url(#arr)"/>')
    b.append(f'<text x="20" y="264" font-size="12.5" fill="var(--ink-2)">{esc(L["d_ladder_3s"])}</text>')
    return svgwrap((900, 286), defs() + "".join(b), L["d_ladder_aria"])


DIAGRAMS = {"steps": svg_steps, "loop": svg_loop, "gap": svg_gap}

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
    A('<div class="topbar"><div class="wrap">')
    A(f'<span>{esc(L["topbar"])}</span>')
    A('<span class="right">')
    A('<button class="themebtn" type="button" data-theme-toggle aria-label="Toggle dark mode"><span class="moon" aria-hidden="true"></span><span class="sun" aria-hidden="true"></span></button>')
    A('<span class="langs">')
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

    s = L["s1"]
    kpis = "".join(f'<div class="kpi"><span class="v">{esc(v)}</span><span class="k">{esc(k)}</span></div>' for v, k in s["kpis"])
    sec("s1", s["title"], f'<p>{esc(s["p1"])}</p><div class="kpis">{kpis}</div><p class="small">{esc(s["small"])}</p>')

    s = L["s2"]
    rows = "".join(f'<tr><td>{esc(a)}</td><td>{esc(b)}</td><td class="small">{esc(c)}</td></tr>' for a, b, c in s["rows"])
    tl = "".join(f'<div class="tl-row"><span class="tl-time">{esc(t)}</span><span class="tl-title">{esc(tt)}</span><span class="tl-desc">{esc(d)}</span></div>' for t, tt, d in L["chapters"])
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<table><thead><tr><th>{esc(s["th1"])}</th><th>{esc(s["th2"])}</th><th>{esc(s["th3"])}</th></tr></thead><tbody>{rows}</tbody></table>'
            f'<p class="small">{esc(s["small"])}</p>'
            f'<h3>{esc(s["tl_title"])}</h3><div class="timeline">{tl}</div>'
            f'<div class="note">{esc(s["note"])}</div>')
    sec("s2", s["title"], body)

    s = L["s3"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<div class="chartwrap">{svg["steps"]}<p class="chartcap">{esc(s["cap_steps"])}</p></div>'
            f'<p>{esc(s["p2"])}</p>')
    sec("s3", s["title"], body)

    s = L["s4"]
    sec("s4", s["title"], f'<p>{esc(s["p1"])}</p><p>{esc(s["p2"])}</p>')

    s = L["s5"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<div class="chartwrap">{svg["loop"]}<p class="chartcap">{esc(s["cap_loop"])}</p></div>'
            f'<p>{esc(s["p2"])}</p>'
            f'<div class="note">{esc(s["note"])}</div>')
    sec("s5", s["title"], body)

    s = L["s6"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<div class="chartwrap">{svg["gap"]}<p class="chartcap">{esc(s["cap_ladder"])}</p></div>'
            f'<p>{esc(s["p2"])}</p>')
    sec("s6", s["title"], body)

    s = L["s7"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<div class="big-quote">{esc(s["quote"])}</div>'
            f'<p>{esc(s["p2"])}</p>')
    sec("s7", s["title"], body)

    s = L["s8"]
    ul = "".join(f'<li>{x}</li>' for x in s["caveats"])
    body = f'<p>{esc(s["p1"])}</p><ul>{ul}</ul><p class="note">{esc(s["note"])}</p>'
    sec("refs", s["title"], body)

    s = L["s9"]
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


def build_transcript():
    vtt = open(os.path.join(BASE, "src/rUeiKZFFDy8.ko.vtt"), encoding="utf-8").read().split("\n")
    lines = []
    for i, ln in enumerate(vtt):
        s = ln.strip()
        if not s or s.isdigit() or "-->" in s or s.startswith("WEBVTT") or s.startswith("Kind") or s.startswith("Language"):
            continue
        t = re.sub(r"<[^>]+>", "", s).strip()
        # drop the blank static line used by the rolling 2-line captions
        if t and (not lines or t != lines[-1]):
            lines.append(t)
    acc = ""
    for l in lines:
        if not acc:
            acc = l; continue
        if acc.endswith(l):
            continue
        if l.startswith(acc):
            acc = l; continue
        # rolling overlap: longest k where acc ends with l[:k]
        k = 0
        for cand in range(min(len(l), 60), 1, -1):
            if acc.endswith(l[:cand]):
                k = cand; break
        if k:
            acc += l[k:]
        else:
            acc += " " + l
    acc = re.sub(r"\s+", " ", acc).strip()
    # paragraphs ~ 140 chars, split at sentence end where possible
    sents = re.split(r"(?<=[.?!])\s+", acc)
    paras, curp, n = [], [], 0
    for s in sents:
        curp.append(s); n += len(s)
        if n >= 140:
            paras.append(" ".join(curp)); curp, n = [], 0
    if curp:
        paras.append(" ".join(curp))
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
    build_transcript()
