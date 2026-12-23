#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""4-locale teardown site for 「퇴근해도 일하는 AI 팀원」 — 3층 런타임, 허더(herdr).
All visuals are inline SVG redrawn from the video's slides; no video frames ship."""
import json, os, html

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATE = "2026.12.23"
SLUG = "herdr-runtime-teardown"
OWNER = "dogebi"

def esc(s):
    return html.escape(s, quote=True)


def _cw(ch):
    return 1.0 if ord(ch) > 0x2E7F else 0.56

def _w(s, fs):
    return sum(_cw(c) for c in s) * fs

def wrap(s, maxw, fs):
    """greedy wrap: latin on spaces, CJK per char"""
    if _w(s, fs) <= maxw:
        return [s]
    out, cur = [], ""
    tokens = []
    buf = ""
    for ch in s:
        if ord(ch) > 0x2E7F or ch in " ·-—":
            if buf:
                tokens.append(buf); buf = ""
            tokens.append(ch)
        else:
            buf += ch
    if buf:
        tokens.append(buf)
    for tk in tokens:
        if _w(cur + tk, fs) <= maxw:
            cur += tk
        else:
            if cur.strip():
                out.append(cur.rstrip())
            cur = ""
            if _w(tk, fs) > maxw:
                for ch in tk:
                    if _w(cur + ch, fs) <= maxw:
                        cur += ch
                    else:
                        out.append(cur); cur = ch
            else:
                cur = tk.lstrip() if tk.strip() else ""
    if cur.strip():
        out.append(cur.rstrip())
    return out or [s]

def tf(x, y, s, maxw, fs=12, fill="var(--ink-3)", anchor="start", lh=None, weight="400"):
    lines = wrap(s, maxw, fs)
    lh = lh or (fs + 5)
    out = []
    for i, ln in enumerate(lines):
        out.append(f'<text x="{x}" y="{y + i*lh:.1f}" text-anchor="{anchor}" font-size="{fs}" font-weight="{weight}" fill="{fill}">{esc(ln)}</text>')
    return "".join(out), len(lines) * lh

def box(x, y, w, h, title, sub="", stroke="var(--rule)", tcol="var(--ink)",
        scoline="var(--ink-3)", fs=16, sfs=12, r=9, fill="var(--paper-2)", lh=None, anchor="middle"):
    raws = sub if isinstance(sub, list) else ([sub] if sub else [])
    maxw = w - 16
    for _ in range(10):
        tl = wrap(title, maxw, fs)
        sl = []
        for rs in raws:
            sl.extend(wrap(rs, maxw, sfs))
        step = sfs + 4
        total = len(tl) * (fs + 3) + (len(sl) * step if sl else 0)
        if total <= h - 8 or sfs <= 9:
            break
        fs = max(fs - 0.6, 10)
        sfs = max(sfs - 0.6, 9)
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="1.4"/>']
    tx = x + w / 2
    if anchor == "start":
        tx = x + 10
    y0 = y + (h - total) / 2 + fs * 0.92
    for i, ln in enumerate(tl):
        out.append(f'<text x="{tx:.1f}" y="{y0 + i*(fs+3):.1f}" text-anchor="{anchor}" font-size="{fs:.1f}" font-weight="700" fill="{tcol}">{esc(ln)}</text>')
    yy = y0 + len(tl) * (fs + 3) + sfs * 0.3
    for i, ln in enumerate(sl):
        out.append(f'<text x="{tx:.1f}" y="{yy + i*step:.1f}" text-anchor="{anchor}" font-size="{sfs:.1f}" fill="{scoline}">{esc(ln)}</text>')
    return "".join(out)

def arrow(x1, y1, x2, y2, color="var(--accent)", curve=0, both=False):
    head = f'marker-end="url(#ah-{ "a" if color=="var(--accent)" else "b" })"'
    if both:
        return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="2" '
                f'marker-start="url(#ah-{ "a" if color=="var(--accent)" else "b" })" marker-end="url(#ah-{ "a" if color=="var(--accent)" else "b" })"/>')
    if curve:
        cy = (y1 + y2) / 2
        return f'<path d="M{x1},{y1} C{x1+curve},{y1} {x1+curve},{y2} {x2},{y2}" fill="none" stroke="{color}" stroke-width="2" {head}/>'
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="2" {head}/>'

DEFS = ('<defs>'
        '<marker id="ah-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        '<path d="M0,0 L10,5 L0,10 z" fill="var(--accent)"/></marker>'
        '<marker id="ah-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        '<path d="M0,0 L10,5 L0,10 z" fill="var(--accent-2)"/></marker>'
        '</defs>')

def svgwrap(vb, body, aria):
    return (f'<svg viewBox="0 0 {vb[0]} {vb[1]}" role="img" aria-label="{esc(aria)}" '
            f'xmlns="http://www.w3.org/2000/svg" font-family="system-ui,-apple-system,Segoe UI,Noto Sans CJK KR,Noto Sans CJK SC,sans-serif">'
            f'{DEFS}{body}</svg>')

def t(x, y, s, size=12.5, fill="var(--ink-3)", anchor="start", weight="400"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}" fill="{fill}">{esc(s)}</text>'

# ---------- diagrams ----------
def svg_layers(L):
    b = [t(20, 30, L["d_ly_t"], 15, "var(--ink)", weight="700")]
    rows = [(7, "d_ly_7"), (6, "d_ly_6"), (5, "d_ly_5"), (4, "d_ly_4"), (3, "d_ly_3"), (2, "d_ly_2"), (1, "d_ly_1")]
    y = 50
    for n, key in rows:
        hi = (n == 3)
        st = "var(--accent)" if hi else "var(--rule)"
        fill = "var(--card)" if hi else "var(--paper-2)"
        b.append(f'<rect x="20" y="{y}" width="420" height="46" rx="8" fill="{fill}" stroke="{st}" stroke-width="{2 if hi else 1.3}"/>')
        b.append(f'<text x="52" y="{y+30}" font-size="17" font-weight="700" fill="{"var(--accent)" if hi else "var(--ink-2)"}">{n}</text>')
        b.append(f'<text x="86" y="{y+30}" font-size="15" font-weight="{700 if hi else 400}" fill="var(--ink)">{esc(L[key])}</text>')
        b.append(f'<text x="424" y="{y+29}" text-anchor="end" font-size="11" fill="var(--ink-3)">{esc(L["d_ly_en_%d" % n])}</text>')
        y += 54
    b.append(f'<line x1="480" y1="120" x2="480" y2="380" stroke="var(--accent)" stroke-width="1.4" stroke-dasharray="4 4"/>')
    b.append(f'<text x="500" y="128" font-size="13" font-weight="700" fill="var(--accent)">{esc(L["d_ly_badge"])}</text>')
    b.append(t(500, 162, L["d_ly_note1"], 14, "var(--ink)"))
    b.append(t(500, 196, L["d_ly_note2"], 13))
    b.append(t(500, 222, L["d_ly_note3"], 13))
    b.append(t(500, 268, L["d_ly_note4"], 13))
    b.append(t(500, 294, L["d_ly_note5"], 13))
    return svgwrap((940, 448), "".join(b), L["d_ly_aria"])

def svg_problems(L):
    b = [t(20, 30, L["d_pb_t"], 15, "var(--ink)", weight="700")]
    cards = [(18, "1", "d_pb_1", "d_pb_1s"), (330, "2", "d_pb_2", "d_pb_2s"), (642, "3", "d_pb_3", "d_pb_3s")]
    for x, n, k, ks in cards:
        b.append(box(x, 50, 292, 140, L[k], L[ks], stroke="var(--accent-2)", fs=16, sfs=12.5))
        b.append(f'<circle cx="{x+26}" cy="{50+128}" r="0"/>')
    b.append(tf(20, 218, L["d_pb_foot"], 900, 12.5, "var(--accent-2)")[0])
    return svgwrap((940, 240), "".join(b), L["d_pb_aria"])

def svg_dots(L):
    b = [t(20, 30, L["d_dt_t"], 15, "var(--ink)", weight="700")]
    items = [("#e0675c", "d_dt_1", "d_dt_1s"), ("#e0b04a", "d_dt_2", "d_dt_2s"), ("#7cc4f0", "d_dt_3", "d_dt_3s"), ("#7fd08a", "d_dt_4", "d_dt_4s")]
    for i, (c, k, ks) in enumerate(items):
        x = 20 + i * 232
        b.append(f'<rect x="{x}" y="50" width="212" height="126" rx="10" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="1.3"/>')
        b.append(f'<circle cx="{x+106}" cy="92" r="13" fill="{c}" opacity=".85"/>')
        b.append(f'<text x="{x+106}" y="134" text-anchor="middle" font-size="15" font-weight="700" fill="var(--ink)">{esc(L[k])}</text>')
        b.append(f'<text x="{x+106}" y="158" text-anchor="middle" font-size="12" fill="var(--ink-3)">{esc(L[ks])}</text>')
    b.append(tf(20, 206, L["d_dt_foot"], 900, 12.5)[0])
    return svgwrap((940, 232), "".join(b), L["d_dt_aria"])

def svg_pty(L):
    b = [t(20, 28, L["d_pt_t"], 15, "var(--ink)", weight="700")]
    b.append(box(20, 86, 230, 78, L["d_pt_win"], L["d_pt_wins"], stroke="var(--rule)", fs=15, sfs=11.5))
    b.append(f'<rect x="310" y="86" width="300" height="78" rx="39" fill="var(--paper-2)" stroke="var(--accent)" stroke-width="1.6"/>')
    b.append(f'<text x="460" y="120" text-anchor="middle" font-size="16" font-weight="700" fill="var(--ink)">PTY · {esc(L["d_pt_pty"])}</text>')
    b.append(f'<text x="460" y="144" text-anchor="middle" font-size="11.5" fill="var(--ink-3)">{esc(L["d_pt_ptys"])}</text>')
    b.append(box(670, 86, 250, 78, "claude · codex", L["d_pt_agent_s"], stroke="var(--accent-2)", fs=15, sfs=11.5))
    b.append(arrow(250, 125, 310, 125))
    b.append(arrow(610, 125, 670, 125))
    b.append(t(300, 74, L["d_pt_endb"], 12, "var(--accent)", anchor="middle"))
    b.append(t(680, 74, L["d_pt_enda"], 12, "var(--accent-2)", anchor="middle"))
    b.append(tf(20, 198, L["d_pt_foot"], 900, 12.5)[0])
    return svgwrap((940, 220), "".join(b), L["d_pt_aria"])

def svg_arch(L):
    b = [t(20, 26, L["d_ar_t"], 15, "var(--ink)", weight="700")]
    # clients
    b.append(box(20, 44, 210, 62, L["d_ar_win"], L["d_ar_wins"], stroke="var(--rule)", fs=14, sfs=11))
    b.append(box(250, 44, 150, 62, L["d_ar_ssh"], L["d_ar_sshs"], stroke="var(--rule)", fs=14, sfs=11))
    b.append(box(690, 44, 230, 62, L["d_ar_other"], L["d_ar_others"], stroke="var(--rule)", fs=14, sfs=11))
    # sockets
    b.append(arrow(125, 106, 125, 138))
    b.append(arrow(325, 106, 325, 138))
    b.append(arrow(805, 106, 805, 138))
    b.append(tf(140, 122, L["d_ar_sock1"], 220, 11.5, "var(--accent)")[0])
    b.append(tf(926, 122, L["d_ar_sock2"], 240, 11.5, "var(--accent)", anchor="end")[0])
    # server box
    b.append('<rect x="20" y="138" width="900" height="196" rx="10" fill="var(--card)" stroke="var(--accent)" stroke-width="1.6"/>')
    b.append(t(34, 162, L["d_ar_srv"], 13.5, "var(--accent)", weight="700"))
    for i in range(3):
        x = 44 + i * 240
        b.append(box(x, 176, 200, 82, L["d_ar_pane_%d" % (i + 1)], L["d_ar_paneb"], stroke="var(--rule)", fs=14.5, sfs=11))
    b.append(arrow(244, 300, 244, 356))
    b.append(arrow(484, 300, 484, 356))
    b.append(arrow(724, 300, 724, 356))
    b.append(t(258, 330, L["d_ar_pty"], 11.5, "var(--ink-3)"))
    b.append(box(154, 356, 180, 58, L["d_ar_a1"], L["d_ar_a1s"], stroke="var(--accent-2)", fs=13.5, sfs=10.5))
    b.append(box(394, 356, 180, 58, L["d_ar_a2"], L["d_ar_a2s"], stroke="var(--accent-2)", fs=13.5, sfs=10.5))
    b.append(box(634, 356, 180, 58, L["d_ar_a3"], L["d_ar_a3s"], stroke="var(--accent-2)", fs=13.5, sfs=10.5))
    b.append(tf(926, 376, L["d_ar_loop"], 200, 11.5, anchor="end")[0])
    b.append(tf(34, 440, L["d_ar_foot"], 880, 12.5)[0])
    return svgwrap((940, 474), "".join(b), L["d_ar_aria"])

def svg_flow(L):
    b = [t(20, 26, L["d_fl_t"], 15, "var(--ink)", weight="700")]
    b.append(box(20, 44, 300, 62, L["d_fl_a"], L["d_fl_as"], stroke="var(--rule)", fs=14, sfs=11))
    b.append(box(360, 44, 560, 62, L["d_fl_b"], L["d_fl_bs"], stroke="var(--accent)", fs=14, sfs=11))
    b.append(arrow(320, 75, 360, 75))
    b.append(arrow(86, 106, 86, 140))
    b.append('<rect x="14" y="140" width="900" height="300" rx="10" fill="none" stroke="var(--rule)" stroke-width="1.4" stroke-dasharray="5 5"/>')
    b.append(t(26, 162, L["d_fl_srv"], 11.5, "var(--ink-3)"))
    b.append(box(40, 172, 420, 58, L["d_fl_c"], L["d_fl_cs"], stroke="var(--accent)", fs=13.5, sfs=10.5))
    b.append(box(40, 240, 420, 58, L["d_fl_d"], L["d_fl_ds"], stroke="var(--accent)", fs=13.5, sfs=10.5))
    b.append(arrow(250, 230, 250, 240))
    b.append(arrow(460, 298, 540, 200, "var(--accent)", curve=40))
    # A branch
    b.append(box(40, 320, 400, 46, L["d_fl_ea"], "", stroke="var(--accent-2)", fs=13.5))
    b.append(box(40, 372, 400, 46, L["d_fl_ea2"], "", stroke="var(--rule)", fs=12.5))
    b.append(arrow(240, 298, 240, 320))
    # B branch
    b.append(box(490, 180, 400, 70, L["d_fl_eb"], L["d_fl_ebs"], stroke="var(--accent-2)", fs=14, sfs=11))
    b.append(arrow(690, 250, 690, 280, "var(--accent-2)"))
    b.append(box(490, 280, 400, 64, L["d_fl_eb2"], L["d_fl_eb2s"], stroke="var(--accent-2)", fs=14, sfs=11))
    return svgwrap((940, 456), "".join(b), L["d_fl_aria"])

def svg_devices(L):
    b = [t(20, 26, L["d_dv_t"], 15, "var(--ink)", weight="700")]
    b.append(box(60, 40, 170, 50, L["d_dv_win"], "", stroke="var(--rule)", fs=14))
    b.append(box(640, 40, 250, 50, L["d_dv_other"], L["d_dv_others"], stroke="var(--rule)", fs=13.5, sfs=10.5))
    b.append(arrow(145, 90, 145, 142, "var(--accent-2)"))
    b.append(arrow(760, 90, 760, 120, "var(--accent)"))
    b.append('<rect x="20" y="142" width="900" height="250" rx="10" fill="var(--card)" stroke="var(--rule)" stroke-width="1.4"/>')
    b.append(t(34, 164, L["d_dv_srv"], 12, "var(--ink-3)"))
    b.append(box(40, 178, 240, 86, "PTY · " + L["d_dv_endb"], L["d_dv_endbs"], stroke="var(--accent)", fs=14, sfs=11))
    b.append(box(320, 178, 560, 86, L["d_dv_panes"], L["d_dv_paness"], stroke="var(--rule)", fs=14, sfs=11))
    # three device badges
    devs = [(40, L["d_dv_1"], "1"), (320, L["d_dv_2"], "2"), (660, L["d_dv_3"], "3")]
    b.append(box(34, 280, 280, 66, L["d_dv_1"], "", stroke="var(--accent)", fs=13))
    b.append(box(330, 280, 280, 66, L["d_dv_2"], "", stroke="var(--accent)", fs=13))
    b.append(box(626, 280, 280, 66, L["d_dv_3"], "", stroke="var(--accent)", fs=13))
    b.append(f'<rect x="20" y="360" width="900" height="58" rx="9" fill="var(--paper-2)" stroke="var(--accent-2)" stroke-width="1.4"/>')
    b.append(box(34, 366, 872, 46, L["d_dv_restart"], "", stroke="none", fill="none", fs=13))
    b.append(tf(20, 442, L["d_dv_foot"], 900, 12.5)[0])
    return svgwrap((940, 456), "".join(b), L["d_dv_aria"])

def svg_detect(L):
    b = [t(20, 26, L["d_de_t"], 15, "var(--ink)", weight="700")]
    y = 48
    for n, k, ks, col in [("1", "d_de_1", "d_de_1s", "var(--accent)"), ("2", "d_de_2", "d_de_2s", "var(--accent)"),
                          ("3", "d_de_3", "d_de_3s", "var(--accent-2)")]:
        sub, sh = tf(82, y + 52, L[ks], 820, 12)
        rh = 52 + sh + 10
        b.append(f'<rect x="20" y="{y}" width="900" height="{rh}" rx="9" fill="var(--paper-2)" stroke="{col}" stroke-width="1.4"/>')
        b.append(f'<text x="48" y="{y+40}" font-size="20" font-weight="700" fill="{col}">{n}</text>')
        b.append(f'<text x="82" y="{y+30}" font-size="15" font-weight="700" fill="var(--ink)">{esc(L[k])}</text>')
        b.append(sub)
        y += rh + 10
    b.append(t(20, y + 18, L["d_de_prio"], 12.5, "var(--accent)"))
    fy = y + 18
    foot, fh = tf(20, y + 44, L["d_de_foot"], 900, 12)
    b.append(foot)
    return svgwrap((940, fy + 44 + fh - 20), "".join(b), L["d_de_aria"])

def svg_restart(L):
    b = [t(20, 26, L["d_rs_t"], 15, "var(--ink)", weight="700")]
    b.append(box(20, 46, 440, 130, L["d_rs_1"], L["d_rs_1s"], stroke="var(--accent)", fs=15, sfs=12))
    b.append(box(480, 46, 440, 130, L["d_rs_2"], L["d_rs_2s"], stroke="var(--accent)", fs=15, sfs=12))
    b.append(box(20, 196, 440, 96, L["d_rs_3"], L["d_rs_3s"], stroke="var(--accent-2)", fs=15, sfs=12))
    b.append(box(480, 196, 440, 96, L["d_rs_4"], L["d_rs_4s"], stroke="var(--rule)", fs=15, sfs=12))
    b.append(tf(20, 322, L["d_rs_foot"], 900, 12.5)[0])
    return svgwrap((940, 348), "".join(b), L["d_rs_aria"])

def svg_ladder(L):
    b = [t(20, 26, L["d_ld_t"], 15, "var(--ink)", weight="700")]
    rows = [(6, "d_ld_6", "d_ld_6s", False), (5, "d_ld_5", "d_ld_5s", False),
            (4, "d_ld_4", "d_ld_4s", True), (3, "d_ld_3", "d_ld_3s", True),
            (2, "d_ld_2", "d_ld_2s", False), (1, "d_ld_1", "d_ld_1s", False),
            (0, "d_ld_0", "d_ld_0s", False)]
    y = 46
    for n, k, ks, hi in rows:
        col = "var(--accent)" if hi else "var(--rule)"
        fill = "var(--card)" if hi else "var(--paper-2)"
        sub, sh = tf(500, y + 27, L[ks], 400, 11.5, "var(--accent)" if hi else "var(--ink-3)")
        rh = max(48, 20 + sh)
        b.append(f'<rect x="20" y="{y}" width="900" height="{rh}" rx="8" fill="{fill}" stroke="{col}" stroke-width="{2 if hi else 1.2}"/>')
        b.append(f'<text x="40" y="{y+29}" font-size="15" font-weight="700" fill="{"var(--accent)" if hi else "var(--ink-2)"}">C{n}</text>')
        b.append(f'<text x="90" y="{y+29}" font-size="14" fill="var(--ink)">{esc(L[k])}</text>')
        b.append(sub)
        y += rh + 6
    b.append(tf(20, y + 12, L["d_ld_foot"], 900, 12.5)[0])
    return svgwrap((940, y + 30), "".join(b), L["d_ld_aria"])

def svg_bounds(L):
    b = [t(20, 26, L["d_bd_t"], 15, "var(--ink)", weight="700")]
    b.append(box(20, 46, 440, 120, L["d_bd_h1"], L["d_bd_h1s"], stroke="var(--accent-2)", fs=15, sfs=12))
    b.append(box(480, 46, 440, 120, L["d_bd_h2"], L["d_bd_h2s"], stroke="var(--accent-2)", fs=15, sfs=12))
    b.append(box(20, 186, 440, 120, L["d_bd_w1"], L["d_bd_w1s"], stroke="var(--rule)", fs=15, sfs=12))
    b.append(box(480, 186, 440, 120, L["d_bd_w2"], L["d_bd_w2s"], stroke="var(--rule)", fs=15, sfs=12))
    b.append(tf(20, 340, L["d_bd_foot"], 900, 12.5)[0])
    return svgwrap((940, 364), "".join(b), L["d_bd_aria"])

DIAGRAMS = {"layers": svg_layers, "problems": svg_problems, "dots": svg_dots, "pty": svg_pty,
            "arch": svg_arch, "flow": svg_flow, "devices": svg_devices, "detect": svg_detect,
            "restart": svg_restart, "ladder": svg_ladder, "bounds": svg_bounds}

from text_i18n import T
from text_intl import EXTRA

for _l in ('en', 'zh', 'ja'):
    if _l not in T:
        T[_l] = EXTRA[_l]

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
    A("<script>(function(){try{var r=document.documentElement;var s=localStorage.getItem('theme');if(s==='light'||s==='dark'){r.dataset.theme=s;return;}var d=r.getAttribute('data-theme-default')==='dark';var o=!!(window.matchMedia&&window.matchMedia('(prefers-color-scheme: dark)').matches);r.dataset.theme=d?'dark':(o?'dark':'light');}catch(e){}})();</script>")
    A(f'<link rel="stylesheet" href="{pre}styles.css">')
    base = f'https://{OWNER}.github.io/{SLUG}/'
    for lc in ("ko", "en", "zh", "ja"):
        h = base if lc == "ko" else f'{base}{lc}/'
        A(f'<link rel="alternate" hreflang="{lc}" href="{h}">')
    A(f'<link rel="alternate" hreflang="x-default" href="{base}">')
    A('</head><body>')
    A('<div class="topbar"><div class="wrap">')
    A(f'<span>{esc(L["topbar"])}</span>')
    A('<span class="right">')
    A('<button class="themebtn" type="button" data-theme-toggle aria-label="Toggle dark mode"><span class="moon" aria-hidden="true"></span><span class="sun" aria-hidden="true"></span></button>')
    A('<span class="langs">')
    for lc in ("ko", "en", "zh", "ja"):
        if lang == "ko":
            href = "./" if lc == "ko" else f"{lc}/"
        else:
            href = "../" if lc == "ko" else ("./" if lc == lang else f"../{lc}/")
        cls = ' class="on"' if lc == lang else ''
        A(f'<a{cls} href="{href}">{ {"ko":"KO","en":"EN","zh":"中文","ja":"日本語"}[lc] }</a>')
    A('</span></span></div></div>')
    A('<header class="wrap"><div class="hero"><div>')
    A(f'<p class="kicker">{esc(L["kicker"])}</p>')
    A(f'<h1>{esc(L["h1a"])}<br>{esc(L["h1b"])}<br><em>{esc(L["h1em"])}</em></h1>')
    A(f'<p class="lede">{esc(L["lede"])}</p>')
    A('</div><dl class="hero-meta">')
    for k, v in L["meta"]:
        A(f'<dt>{esc(k)}</dt><dd>{esc(v)}</dd>')
    A('</dl></div></header>')
    A('<div class="wrap"><div class="shell"><aside class="toc">')
    A(f'<div class="toc-title">{esc(L["toc_title"])}</div>')
    for sid, lab in L["toc"]:
        A(f'<a href="#{sid}">{esc(lab)}</a>')
    A('</aside><main>')
    n = 0
    def sec(sid, title, body):
        nonlocal n
        n += 1
        A(f'<section id="{sid}"><h2><span class="num">{n:02d}</span>{esc(title)}</h2>{body}</section>')

    s = L["s1"]
    kpis = "".join(f'<div class="kpi"><span class="v">{esc(v)}</span><span class="k">{esc(k)}</span></div>' for v, k in s["kpis"])
    sec("s1", s["title"], f'<p>{esc(s["p1"])}</p><p>{esc(s["p2"])}</p><div class="kpis">{kpis}</div><p class="small">{esc(s["small"])}</p>')

    s = L["s2"]
    rows = "".join(f'<tr><td>{esc(a)}</td><td>{esc(b)}</td><td class="small">{esc(c)}</td></tr>' for a, b, c in s["rows"])
    tl = "".join(f'<div class="tl-row"><span class="tl-time">{esc(a)}</span><span class="tl-title">{esc(b)}</span><span class="tl-desc">{esc(c)}</span></div>' for a, b, c in L["chapters"])
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<table><thead><tr><th>{esc(s["th1"])}</th><th>{esc(s["th2"])}</th><th>{esc(s["th3"])}</th></tr></thead><tbody>{rows}</tbody></table>'
            f'<p class="small">{esc(s["small"])}</p>'
            f'<h3>{esc(s["tl_title"])}</h3><div class="timeline">{tl}</div>'
            f'<div class="note">{s["note"]}</div>')
    sec("s2", s["title"], body)

    s = L["s3"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<div class="chartwrap">{svg["layers"]}<p class="chartcap">{esc(s["cap_layers"])}</p></div>'
            f'<p>{esc(s["p2"])}</p>'
            f'<div class="chartwrap">{svg["problems"]}<p class="chartcap">{esc(s["cap_prob"])}</p></div>'
            f'<p>{esc(s["p3"])}</p>')
    sec("s3", s["title"], body)

    s = L["s4"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<div class="chartwrap">{svg["dots"]}<p class="chartcap">{esc(s["cap_dots"])}</p></div>'
            f'<p>{esc(s["p2"])}</p>'
            f'<div class="note">{s["note"]}</div>')
    sec("s4", s["title"], body)

    s = L["s5"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<div class="chartwrap">{svg["pty"]}<p class="chartcap">{esc(s["cap_pty"])}</p></div>'
            f'<p>{esc(s["p2"])}</p>'
            f'<div class="chartwrap">{svg["arch"]}<p class="chartcap">{esc(s["cap_arch"])}</p></div>'
            f'<p>{esc(s["p3"])}</p>'
            f'<h3>{esc(s["h_sk"])}</h3>'
            f'<div class="chartwrap">{svg["flow"]}<p class="chartcap">{esc(s["cap_flow"])}</p></div>')
    sec("s5", s["title"], body)

    s = L["s6"]
    rows = "".join(f'<tr><td>{esc(a)}</td><td>{esc(b)}</td><td>{esc(c)}</td><td>{esc(d)}</td></tr>' for a, b, c, d in s["rows"])
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<table><thead><tr><th>{esc(s["th1"])}</th><th>{esc(s["th2"])}</th><th>{esc(s["th3"])}</th><th>{esc(s["th4"])}</th></tr></thead><tbody>{rows}</tbody></table>'
            f'<p>{esc(s["p2"])}</p>')
    sec("s6", s["title"], body)

    s = L["s7"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<div class="chartwrap">{svg["devices"]}<p class="chartcap">{esc(s["cap_dev"])}</p></div>'
            f'<h3>{esc(s["h_out"])}</h3>'
            f'<p>{esc(s["p_out"])}</p>'
            f'<div class="chartwrap">{svg["detect"]}<p class="chartcap">{esc(s["cap_det"])}</p></div>'
            f'<div class="note">{s["note"]}</div>')
    sec("s7", s["title"], body)

    s = L["s8"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<pre class="runlog">{esc(s["code"])}</pre>'
            f'<p class="small">{esc(s["codecap"])}</p>'
            f'<p>{esc(s["p2"])}</p>'
            f'<p>{esc(s["p3"])}</p>')
    sec("s8", s["title"], body)

    s = L["s9"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<div class="chartwrap">{svg["restart"]}<p class="chartcap">{esc(s["cap_rs"])}</p></div>'
            f'<p>{esc(s["p2"])}</p>'
            f'<p>{esc(s["p3"])}</p>')
    sec("s9", s["title"], body)

    s = L["s10"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<pre class="runlog">{esc(s["prompt"])}</pre>'
            f'<p>{esc(s["p2"])}</p>'
            f'<p>{esc(s["p3"])}</p>')
    sec("s10", s["title"], body)

    s = L["s11"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<div class="chartwrap">{svg["ladder"]}<p class="chartcap">{esc(s["cap_ld"])}</p></div>'
            f'<p>{esc(s["p2"])}</p>')
    sec("s11", s["title"], body)

    s = L["s12"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<div class="chartwrap">{svg["bounds"]}<p class="chartcap">{esc(s["cap_bd"])}</p></div>'
            f'<p>{esc(s["p2"])}</p>')
    sec("s12", s["title"], body)

    s = L["s13"]
    rows = "".join(f'<tr><td>{esc(a)}</td><td>{esc(b)}</td></tr>' for a, b in s["rows"])
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<table><thead><tr><th>{esc(s["th1"])}</th><th>{esc(s["th2"])}</th></tr></thead><tbody>{rows}</tbody></table>'
            f'<p>{esc(s["p2"])}</p>'
            f'<div class="big-quote">{s["quote"]}</div>')
    sec("s13", s["title"], body)

    s = L["refs"]
    ul = "".join(f'<li>{x}</li>' for x in s["caveats"])
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<ul>{ul}</ul>'
            f'<p class="note">{s["note"]}</p>')
    sec("refs", s["title"], body)

    s = L["script"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<details class="script"><summary>{esc(s["summary"])}</summary><div id="scriptBody"></div></details>')
    sec("script", s["title"], body)

    A('</main></div></div>')
    A(f'<footer><div class="wrap"><span>{esc(L["footer_l"])}</span><span>{esc(L["footer_r"])}</span></div></footer>')
    A(f'<script>window.LANG={json.dumps(lang)};</script>')
    A(f'<script src="{pre}transcript.js"></script>')
    A(f'<script src="{pre}app.js"></script>')
    A(f'<script src="{pre}theme.js" defer></script>')
    A('</body></html>')
    return "\n".join(out)

if __name__ == "__main__":
    for lang in ("ko", "en", "zh", "ja"):
        p = os.path.join(BASE, "index.html") if lang == "ko" else os.path.join(BASE, lang, "index.html")
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w", encoding="utf-8").write(page(lang))
        print("wrote", p)
    # transcript = original Korean paragraphs
    src = os.path.join(BASE, "src/transcript.js")
    open(os.path.join(BASE, "transcript.js"), "w", encoding="utf-8").write(open(src, encoding="utf-8").read())
    print("transcript copied")
