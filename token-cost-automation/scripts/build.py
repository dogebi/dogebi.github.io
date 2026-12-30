#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the 4-locale teardown site for the YouTube video
「AI 자동화, 토큰 비용 90% 줄인 방법」 (12:28).
All visuals are inline SVG redrawn from what the video says; no video frames ship."""
import json, os, re, html

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATE = "2026.12.30"
SLUG = "token-cost-automation"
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
    if maxu >= units(s):
        return [s]
    lines, cur = [], ""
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
    for w in s.split(" "):
        cand = (cur + " " + w).strip()
        if units(cand) > maxu and cur:
            lines.append(cur)
            cur = w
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
        out.append(f'<text x="{x:.1f}" y="{y + i * lh:.1f}" font-size="{fs}" fill="{fill}" '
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


def arrow_d(x, y1, y2, color="var(--accent)"):
    return (f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2}" stroke="{color}" stroke-width="2" '
            f'marker-end="url(#arr)"/>')


def arrow_defs(color="var(--accent)"):
    return (f'<defs><marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" '
            f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{color}"/></marker></defs>')


# ---------- diagrams ----------
def svg_machine(L):
    b = [f'<text x="20" y="36" font-size="16" font-weight="700" fill="var(--ink)">{esc(L["d_mac_t"])}</text>']
    # left: old computer
    b.append(box(20, 58, 420, 172))
    b.append(f'<text x="40" y="88" font-size="14" font-weight="700" fill="var(--accent)">{esc(L["d_mac_l1"])}</text>')
    b.append(lines_at(40, 116, wrap(L["d_mac_l2"], 30), fs=12.5, fill="var(--ink-2)"))
    b.append('<line x1="40" y1="160" x2="420" y2="160" stroke="var(--rule)" stroke-width="1.2"/>')
    b.append(f'<text x="40" y="188" font-size="20" font-weight="700" fill="var(--ink)">0</text>')
    b.append(lines_at(80, 188, wrap(L["d_mac_l3"], 28), fs=12, fill="var(--ink-3)"))
    # right: AI computer
    b.append(box(460, 58, 420, 172, stroke="var(--accent-2)"))
    b.append(f'<text x="480" y="88" font-size="14" font-weight="700" fill="var(--accent-2)">{esc(L["d_mac_r1"])}</text>')
    b.append(lines_at(480, 116, wrap(L["d_mac_r2"], 30), fs=12.5, fill="var(--ink-2)"))
    b.append('<line x1="480" y1="160" x2="860" y2="160" stroke="var(--rule)" stroke-width="1.2"/>')
    b.append(f'<text x="480" y="188" font-size="20" font-weight="700" fill="var(--accent-2)">N</text>')
    b.append(lines_at(522, 188, wrap(L["d_mac_r3"], 28), fs=12, fill="var(--ink-3)"))
    b.append(f'<text x="20" y="262" font-size="12.5" fill="var(--ink-2)">{esc(L["d_mac_foot"])}</text>')
    return svgwrap((900, 282), "".join(b), L["d_mac_aria"])


def svg_reread(L):
    b = [f'<text x="20" y="36" font-size="16" font-weight="700" fill="var(--ink)">{esc(L["d_re_t"])}</text>']
    steps = [L["d_re_s1"], L["d_re_s2"], L["d_re_s3"], L["d_re_s4"]]
    x = 20
    w, gap = 198, 22
    for i, s in enumerate(steps):
        b.append(box(x, 60, w, 108))
        b.append(f'<text x="{x + 14}" y="{60 + 28}" font-size="11.5" font-weight="700" fill="var(--accent)">{i + 1:02d}</text>')
        b.append(lines_at(x + 14, 60 + 52, wrap(s, 17), fs=12.5, fill="var(--ink)", weight="700"))
        # every step re-reads the prompt + previous step
        b.append(f'<rect x="{x + 12}" y="{60 + 84}" width="{w - 24}" height="14" rx="3" fill="var(--track)"/>')
        b.append(f'<text x="{x + w / 2:.1f}" y="{60 + 95}" text-anchor="middle" font-size="10" fill="var(--ink-3)">{esc(L["d_re_bar"])}</text>')
        if i < 3:
            b.append(arrow_r(x + w + 2, 114, x + w + gap - 4))
        x += w + gap
    b.append(box(20, 186, 860, 46, fill="var(--card)"))
    b.append(f'<text x="34" y="214" font-size="12.5" fill="var(--ink-2)">{esc(L["d_re_note"])}</text>')
    b.append(f'<text x="20" y="258" font-size="12" fill="var(--ink-3)">{esc(L["d_re_foot"])}</text>')
    return svgwrap((900, 276), arrow_defs() + "".join(b), L["d_re_aria"])


def svg_split(L):
    b = [f'<text x="20" y="36" font-size="16" font-weight="700" fill="var(--ink)">{esc(L["d_sp_t"])}</text>']
    # left: code
    b.append(box(20, 58, 420, 200, stroke="var(--accent)"))
    b.append(f'<text x="40" y="88" font-size="14" font-weight="700" fill="var(--accent)">{esc(L["d_sp_l1"])}</text>')
    y = 116
    for it in L["d_sp_l2"]:
        b.append(f'<text x="40" y="{y}" font-size="12.5" fill="var(--ink-2)">· {esc(it)}</text>')
        y += 26
    b.append(f'<text x="40" y="{y + 6}" font-size="12" font-weight="700" fill="var(--accent)">{esc(L["d_sp_l3"])}</text>')
    # right: AI
    b.append(box(460, 58, 420, 200, stroke="var(--accent-2)"))
    b.append(f'<text x="480" y="88" font-size="14" font-weight="700" fill="var(--accent-2)">{esc(L["d_sp_r1"])}</text>')
    y = 116
    for it in L["d_sp_r2"]:
        b.append(f'<text x="480" y="{y}" font-size="12.5" fill="var(--ink-2)">· {esc(it)}</text>')
        y += 26
    b.append(f'<text x="480" y="{y + 6}" font-size="12" font-weight="700" fill="var(--accent-2)">{esc(L["d_sp_r3"])}</text>')
    b.append(f'<text x="20" y="284" font-size="12" fill="var(--ink-3)">{esc(L["d_sp_foot"])}</text>')
    return svgwrap((900, 300), "".join(b), L["d_sp_aria"])


def svg_skill(L):
    b = [f'<text x="20" y="36" font-size="16" font-weight="700" fill="var(--ink)">{esc(L["d_sk_t"])}</text>']
    steps = [(L["d_sk_1"], False), (L["d_sk_2"], False), (L["d_sk_3"], False),
             (L["d_sk_4"], True), (L["d_sk_5"], False)]
    x = 20
    w, gap = 158, 18
    for i, (s, is_ai) in enumerate(steps):
        stroke = "var(--accent-2)" if is_ai else "var(--rule)"
        fill = "var(--card)" if is_ai else "var(--paper-2)"
        b.append(box(x, 62, w, 116, fill=fill, stroke=stroke, sw=2 if is_ai else 1.4))
        tag = L["d_sk_ai"] if is_ai else L["d_sk_code"]
        col = "var(--accent-2)" if is_ai else "var(--accent)"
        b.append(f'<text x="{x + 12}" y="{62 + 24}" font-size="10.5" font-weight="700" fill="{col}">{i + 1:02d} · {esc(tag)}</text>')
        b.append(lines_at(x + 12, 62 + 50, wrap(s, 13), fs=12, fill="var(--ink)", weight="700"))
        if i < 4:
            b.append(arrow_r(x + w + 1, 120, x + w + gap - 3))
        x += w + gap
    b.append(box(20, 196, 860, 44, fill="var(--card)"))
    b.append(f'<text x="34" y="223" font-size="12.5" fill="var(--ink-2)">{esc(L["d_sk_note"])}</text>')
    b.append(f'<text x="20" y="266" font-size="12" fill="var(--ink-3)">{esc(L["d_sk_foot"])}</text>')
    return svgwrap((900, 284), arrow_defs() + "".join(b), L["d_sk_aria"])


def svg_exp(L):
    b = [f'<text x="20" y="34" font-size="16" font-weight="700" fill="var(--ink)">{esc(L["d_ex_t"])}</text>']
    rows = [(L["d_ex_a1"], "86,000", 170, "var(--accent-2)"),
            (L["d_ex_a2"], "0", 4, "var(--accent)"),
            (L["d_ex_b1"], "180,000", 340, "var(--accent-2)"),
            (L["d_ex_b2"], "<2,000", 8, "var(--accent)")]
    y = 76
    for lab, txt, bw, col in rows:
        b.append(f'<text x="20" y="{y}" font-size="12.5" fill="var(--ink-2)">{esc(lab)}</text>')
        b.append(f'<rect x="300" y="{y - 13}" width="{max(4, bw)}" height="18" rx="3" fill="{col}"/>')
        b.append(f'<text x="{300 + max(4, bw) + 8:.1f}" y="{y + 2}" font-size="12.5" font-weight="700" fill="var(--ink)">{esc(txt)}</text>')
        y += 56
    b.append(f'<text x="20" y="{y + 6}" font-size="12.5" fill="var(--ink)">{esc(L["d_ex_foot"])}</text>')
    return svgwrap((900, y + 34), "".join(b), L["d_ex_aria"])


DIAGRAMS = {"machine": svg_machine, "reread": svg_reread, "split": svg_split,
            "skill": svg_skill, "exp": svg_exp}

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
    A('<script>(function(){try{var r=document.documentElement;var s=localStorage.getItem(\'theme\');if(s===\'light\'||s===\'dark\'){r.dataset.theme=s;return;}var o=!!(window.matchMedia&&window.matchMedia(\'(prefers-color-scheme: dark)\').matches);r.dataset.theme=o?\'dark\':\'light\';}catch(e){}})();</script>')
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

    # 02 anatomy + machine diagram
    s = L["s2"]
    rows = "".join(f'<tr><td>{esc(a)}</td><td>{esc(b)}</td><td class="small">{esc(c)}</td></tr>' for a, b, c in s["rows"])
    tl = "".join(f'<div class="tl-row"><span class="tl-time">{esc(t)}</span><span class="tl-title">{esc(tt)}</span><span class="tl-desc">{esc(d)}</span></div>' for t, tt, d in L["chapters"])
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<div class="chartwrap">{svg["machine"]}<p class="chartcap">{esc(s["cap_machine"])}</p></div>'
            f'<p>{esc(s["p2"])}</p>'
            f'<table><thead><tr><th>{esc(s["th1"])}</th><th>{esc(s["th2"])}</th><th>{esc(s["th3"])}</th></tr></thead><tbody>{rows}</tbody></table>'
            f'<p class="small">{esc(s["small"])}</p>'
            f'<h3>{esc(s["tl_title"])}</h3><div class="timeline">{tl}</div>'
            f'<div class="note">{esc(s["note"])}</div>')
    sec("s2", s["title"], body)

    # 03 why tokens explode
    s = L["s3"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<div class="chartwrap">{svg["reread"]}<p class="chartcap">{esc(s["cap_reread"])}</p></div>'
            f'<p>{esc(s["p2"])}</p><p>{esc(s["p3"])}</p>')
    sec("s3", s["title"], body)

    # 04 split
    s = L["s4"]
    rows = "".join(f'<tr><td>{esc(a)}</td><td>{esc(b)}</td><td class="small">{esc(c)}</td></tr>' for a, b, c in s["rows"])
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<div class="chartwrap">{svg["split"]}<p class="chartcap">{esc(s["cap_split"])}</p></div>'
            f'<p>{esc(s["p2"])}</p>'
            f'<table><thead><tr><th>{esc(s["th1"])}</th><th>{esc(s["th2"])}</th><th>{esc(s["th3"])}</th></tr></thead><tbody>{rows}</tbody></table>'
            f'<p>{esc(s["p3"])}</p>'
            f'<div class="big-quote">{esc(s["quote"])}</div>'
            f'<p>{esc(s["p4"])}</p>')
    sec("s4", s["title"], body)

    # 05 skill with code
    s = L["s5"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<div class="chartwrap">{svg["skill"]}<p class="chartcap">{esc(s["cap_skill"])}</p></div>'
            f'<p>{esc(s["p2"])}</p><p>{esc(s["p3"])}</p>')
    sec("s5", s["title"], body)

    # 06 experiment 1
    s = L["s6"]
    body = (f'<p>{esc(s["p1"])}</p><p>{esc(s["p2"])}</p>'
            f'<div class="big-quote">{esc(s["quote"])}</div>'
            f'<p>{esc(s["p3"])}</p>')
    sec("s6", s["title"], body)

    # 07 experiment 2 + chart
    s = L["s7"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<div class="chartwrap">{svg["exp"]}<p class="chartcap">{esc(s["cap_exp"])}</p></div>'
            f'<p>{esc(s["p2"])}</p><p>{esc(s["p3"])}</p>')
    sec("s7", s["title"], body)

    # 08 angry customer
    s = L["s8"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<div class="big-quote">{esc(s["quote"])}</div>'
            f'<p>{esc(s["p2"])}</p>'
            f'<div class="note">{esc(s["note"])}</div>')
    sec("s8", s["title"], body)

    # 09 apply to my skill
    s = L["s9"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<div class="big-quote">{esc(s["quote"])}</div>'
            f'<p>{esc(s["p2"])}</p><p>{esc(s["p3"])}</p>')
    sec("s9", s["title"], body)

    # 10 closing
    s = L["s10"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<div class="big-quote">{esc(s["quote"])}</div>'
            f'<p>{esc(s["p2"])}</p>')
    sec("s10", s["title"], body)

    # 11 sources
    s = L["s11"]
    ul = "".join(f'<li>{x}</li>' for x in s["caveats"])
    body = (f'<p>{esc(s["p1"])}</p><ul>{ul}</ul>'
            f'<p class="small">{esc(L["metrics"])}</p>'
            f'<p class="note">{esc(s["note"])}</p>')
    sec("refs", s["title"], body)

    # 12 transcript
    s = L["s12"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<details class="script"><summary>{esc(s["summary"])}</summary><div id="scriptBody"></div></details>')
    sec("script", s["title"], body)

    A('</main></div></div>')
    A(f'<footer><div class="wrap"><span>{esc(L["footer_l"])}</span><span>{esc(L["footer_r"])}</span></div></footer>')
    A(f'<script>window.LANG={json.dumps(lang)};window.ASSET_BASE="{pre}assets/";</script>')
    A(f'<script src="{pre}content.js"></script>')
    A(f'<script src="{pre}transcript.js"></script>')
    A(f'<script src="{pre}app.js"></script>')
    A(f'<script src="{pre}theme.js" defer></script>')
    A('</body></html>')
    return "\n".join(out)


def build_content_and_transcript():
    # transcript from the clean json3 track (original Korean)
    src_json = os.path.join(BASE, "src", "subs_json.ko.json3")
    paras, cur, nchar = [], [], 0
    if os.path.exists(src_json):
        j = json.load(open(src_json, encoding="utf-8"))
        seen = set()
        for ev in j.get("events", []):
            txt = "".join(s.get("utf8", "") for s in (ev.get("segs") or [])).replace("\n", " ").strip()
            if not txt or txt in seen:
                continue
            if "노인" in txt or "코드 깎는" in txt:   # strip the sign-off credit line
                continue
            seen.add(txt)
            cur.append(txt)
            nchar += len(txt)
            if nchar >= 170:
                paras.append(" ".join(cur))
                cur, nchar = [], 0
        if cur:
            paras.append(" ".join(cur))
    else:
        tl = json.load(open(os.path.join(BASE, "out/packaging/timeline.json"), encoding="utf-8"))["text"]
        caps = sorted([x for x in tl if x.get("kind") == "subtitle"], key=lambda x: x["t0"])
        seen = set()
        for c in caps:
            t = (c.get("text") or "").strip()
            if t and t not in seen:
                seen.add(t)
                cur.append(t)
                nchar += len(t)
                if nchar >= 170:
                    paras.append(" ".join(cur))
                    cur, nchar = [], 0
        if cur:
            paras.append(" ".join(cur))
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
