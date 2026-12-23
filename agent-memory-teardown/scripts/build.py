#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the 4-locale teardown site for the WeChat Channels clip
「深度解析：Agent记忆系统如何设计长期记忆」 (AI大模型老闫).
All visuals are inline SVG redrawn from the slides; no video frames ship."""
import json, os, re, html

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATE = "2026.12.16"
SLUG = "agent-memory-teardown"
OWNER = "dogebi"

# ---------- shared geometry helpers ----------
def esc(s):
    return html.escape(s, quote=True)

def box(x, y, w, h, title, sub="", stroke="var(--rule)", tcol="var(--ink)",
        scoline="var(--ink-3)", fs=17, sfs=12.5, r=10, fill="var(--paper-2)", lh=None):
    """rounded card with title + optional sub lines"""
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="1.4"/>']
    ty = y + h / 2 - (6 if sub else -fs * 0.35)
    out.append(f'<text x="{x+w/2}" y="{ty:.1f}" text-anchor="middle" font-size="{fs}" font-weight="700" fill="{tcol}">{esc(title)}</text>')
    if sub:
        lines = sub if isinstance(sub, list) else [sub]
        step = lh or (sfs + 4)
        for i, ln in enumerate(lines):
            out.append(f'<text x="{x+w/2}" y="{ty+step+i*step:.1f}" text-anchor="middle" font-size="{sfs}" fill="{scoline}">{esc(ln)}</text>')
    return "".join(out)

def arrow(x1, y1, x2, y2, color="var(--accent)", curve=0, dash=False):
    if curve:
        cy = (y1 + y2) / 2
        d = f"M{x1},{y1} C{x1+curve},{y1} {x1+curve},{y2} {x2},{y2}"
        return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="2.2"{" stroke-dasharray=\"5 5\"" if dash else ""}/>'
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="2.2"{" stroke-dasharray=\"5 5\"" if dash else ""}/>'

def svgwrap(vb, body, aria):
    return (f'<svg viewBox="0 0 {vb[0]} {vb[1]}" role="img" aria-label="{esc(aria)}" '
            f'xmlns="http://www.w3.org/2000/svg" font-family="system-ui,-apple-system,Segoe UI,Noto Sans CJK SC,sans-serif">'
            f'{body}</svg>')

# ---------- SVG diagrams (all labels come from L[lang]) ----------
def svg_cost(L):
    # qualitative schematic: full history vs task-scoped input
    b = []
    b.append('<text x="40" y="42" font-size="15" font-weight="700" fill="var(--ink)">' + esc(L["d_cost_t"]) + '</text>')
    # bar 1: full
    b.append('<text x="40" y="92" font-size="14" fill="var(--ink-2)">' + esc(L["d_cost_b1"]) + '</text>')
    b.append('<rect x="40" y="104" width="760" height="26" rx="5" fill="var(--accent-2)" opacity=".75"/>')
    b.append('<rect x="40" y="104" width="200" height="26" rx="5" fill="var(--accent)"/>')
    b.append('<text x="812" y="122" font-size="13" fill="var(--accent-2)">' + esc(L["d_cost_b1n"]) + '</text>')
    # bar 2: scoped
    b.append('<text x="40" y="176" font-size="14" fill="var(--ink-2)">' + esc(L["d_cost_b2"]) + '</text>')
    b.append('<rect x="40" y="188" width="760" height="26" rx="5" fill="var(--track, var(--paper-2))" stroke="var(--rule)"/>')
    b.append('<rect x="40" y="188" width="180" height="26" rx="5" fill="var(--accent)"/>')
    b.append('<text x="812" y="206" font-size="13" fill="var(--accent)">' + esc(L["d_cost_b2n"]) + '</text>')
    # annotations
    b.append('<text x="40" y="252" font-size="12.5" fill="var(--ink-3)">' + esc(L["d_cost_a1"]) + '</text>')
    b.append('<text x="40" y="278" font-size="12.5" fill="var(--ink-3)">' + esc(L["d_cost_a2"]) + '</text>')
    b.append('<text x="40" y="304" font-size="12.5" fill="var(--accent-2)">' + esc(L["d_cost_a3"]) + '</text>')
    return svgwrap((940, 324), "".join(b), L["d_cost_aria"])

def svg_movie(L):
    b = []
    b.append(box(30, 96, 210, 92, L["d_mv_a"], L["d_mv_a_s"], stroke="var(--accent)", fs=16))
    b.append(box(300, 96, 220, 92, L["d_mv_b"], L["d_mv_b_s"], stroke="var(--accent-2)", fs=16))
    b.append(box(580, 36, 340, 84, L["d_mv_c"], L["d_mv_c_s"], stroke="var(--accent)", fs=16))
    b.append(box(580, 168, 340, 84, L["d_mv_d"], L["d_mv_d_s"], stroke="var(--accent-2)", fs=16))
    b.append(arrow(240, 142, 300, 142, "var(--accent)"))
    b.append(arrow(520, 128, 580, 78, "var(--accent)", curve=70))
    b.append(arrow(520, 156, 580, 210, "var(--accent-2)", curve=70))
    b.append(f'<text x="30" y="40" font-size="15" font-weight="700" fill="var(--ink)">{esc(L["d_mv_t"])}</text>')
    return svgwrap((950, 280), "".join(b), L["d_mv_aria"])

def svg_layer1(L):
    b = []
    b.append(f'<text x="30" y="38" font-size="15" font-weight="700" fill="var(--ink)">{esc(L["d_l1_t"])}</text>')
    cards = [(30, L["d_l1_a"], L["d_l1_a_s"]), (330, L["d_l1_b"], L["d_l1_b_s"]), (630, L["d_l1_c"], L["d_l1_c_s"])]
    for x, t, s in cards:
        b.append(box(x, 70, 270, 96, t, s, stroke="var(--accent)", fs=17))
    # token budget bar
    b.append(f'<text x="30" y="214" font-size="12.5" fill="var(--ink-3)">{esc(L["d_l1_track"])}</text>')
    b.append('<rect x="30" y="228" width="870" height="14" rx="7" fill="var(--track, var(--paper-2))" stroke="var(--rule)"/>')
    b.append('<rect x="30" y="228" width="520" height="14" rx="7" fill="var(--accent)"/>')
    for i in range(11):
        x = 30 + i * 87
        b.append(f'<line x1="{x}" y1="222" x2="{x}" y2="248" stroke="var(--rule)" stroke-width="1"/>')
    b.append(f'<text x="30" y="278" font-size="13" fill="var(--ink-2)">{esc(L["d_l1_keep"])}</text>')
    return svgwrap((950, 296), "".join(b), L["d_l1_aria"])

def svg_profile(L):
    b = []
    b.append(f'<text x="24" y="36" font-size="15" font-weight="700" fill="var(--ink)">{esc(L["d_pf_t"])}</text>')
    row1 = [(24, L["d_pf_1"], L["d_pf_1s"]), (240, L["d_pf_2"], L["d_pf_2s"]), (456, L["d_pf_3"], L["d_pf_3s"]), (672, L["d_pf_4"], L["d_pf_4s"])]
    for i, (x, t, s) in enumerate(row1):
        b.append(box(x, 58, 196, 88, t, s, stroke="var(--accent)" if i < 3 else "var(--accent-2)", fs=15.5, sfs=11.5))
    for i in range(3):
        x = 24 + i * 216
        b.append(arrow(x + 196, 102, x + 216, 102))
    b.append(arrow(770, 146, 770, 196, "var(--accent-2)"))
    row2 = [(24, "KV", L["d_pf_kv"]), (240, L["d_pf_rel_t"], L["d_pf_rel"]),
            (456, L["d_pf_time"], L["d_pf_time_s"]), (672, L["d_pf_src"], L["d_pf_src_s"])]
    for i, (x, t, s) in enumerate(row2):
        b.append(box(x, 196, 196, 84, t, s, stroke="var(--rule)", fs=15, sfs=11.5))
    b.append(f'<text x="24" y="318" font-size="12.5" fill="var(--ink-3)">{esc(L["d_pf_row2"])}</text>')
    # query path
    b.append(f'<line x1="24" y1="344" x2="926" y2="344" stroke="var(--rule)" stroke-width="1"/>')
    b.append(f'<text x="24" y="376" font-size="15" font-weight="700" fill="var(--ink)">{esc(L["d_q_t"])}</text>')
    b.append(box(24, 392, 200, 80, L["d_q_1"], L["d_q_1s"], stroke="var(--accent)", fs=15, sfs=11.5))
    b.append(box(280, 392, 200, 80, L["d_q_2"], L["d_q_2s"], stroke="var(--accent)", fs=15, sfs=11.5))
    b.append(box(536, 392, 200, 80, L["d_q_3"], L["d_q_3s"], stroke="var(--accent-2)", fs=15, sfs=11.5))
    b.append(arrow(224, 432, 280, 432))
    b.append(arrow(480, 432, 536, 432))
    b.append(f'<text x="736" y="424" font-size="12.5" fill="var(--accent)">✓ {esc(L["d_q_ok"])}</text>')
    b.append(f'<text x="736" y="450" font-size="12" fill="var(--ink-3)">✗ {esc(L["d_q_no"])}</text>')
    return svgwrap((950, 492), "".join(b), L["d_pf_aria"])

def svg_gov(L):
    b = []
    b.append(f'<text x="24" y="36" font-size="15" font-weight="700" fill="var(--ink)">{esc(L["d_gv_t"])}</text>')
    b.append(box(24, 60, 300, 84, L["d_gv_1"], L["d_gv_1s"], stroke="var(--accent)", fs=15.5, sfs=11.5))
    b.append(box(360, 60, 300, 84, L["d_gv_2"], L["d_gv_2s"], stroke="var(--accent)", fs=15.5, sfs=11.5))
    b.append(box(696, 60, 230, 84, L["d_gv_3"], L["d_gv_3s"], stroke="var(--accent-2)", fs=15.5, sfs=11.5))
    b.append(arrow(324, 102, 360, 102))
    b.append(arrow(660, 102, 696, 102, "var(--accent-2)"))
    b.append(f'<line x1="24" y1="180" x2="926" y2="180" stroke="var(--rule)" stroke-width="1"/>')
    cards = [(24, L["d_gv_a"], L["d_gv_as"]), (324, L["d_gv_b"], L["d_gv_bs"]), (624, L["d_gv_c"], L["d_gv_cs"])]
    for x, t, s in cards:
        b.append(box(x, 204, 300, 92, t, s, stroke="var(--rule)", fs=15.5, sfs=11.5))
    b.append(f'<text x="24" y="330" font-size="13" fill="var(--accent)">{esc(L["d_gv_foot"])}</text>')
    return svgwrap((950, 352), "".join(b), L["d_gv_aria"])

def svg_episode(L):
    b = []
    b.append(f'<text x="24" y="36" font-size="15" font-weight="700" fill="var(--ink)">{esc(L["d_ep_t"])}</text>')
    seg = [(24, L["d_ep_1"], L["d_ep_1s"]), (24, L["d_ep_2"], L["d_ep_2s"]), (24, L["d_ep_3"], L["d_ep_3s"])]
    for i, (x, t, s) in enumerate(seg):
        b.append(box(x, 60 + i * 76, 250, 64, t, s, stroke="var(--accent)", fs=14.5, sfs=11))
    b.append(box(340, 60, 190, 216, L["d_ep_split"], L["d_ep_splits"], stroke="var(--accent-2)", fs=15, sfs=11))
    b.append(box(596, 110, 150, 116, L["d_ep_emb"], L["d_ep_embs"], stroke="var(--rule)", fs=14.5, sfs=11))
    b.append(box(790, 60, 150, 216, L["d_ep_db"], L["d_ep_dbs"], stroke="var(--accent)", fs=14.5, sfs=11))
    b.append(arrow(274, 136, 340, 168))
    b.append(arrow(530, 168, 596, 168))
    b.append(arrow(746, 168, 790, 168))
    b.append(f'<text x="24" y="312" font-size="13" fill="var(--ink-3)">{esc(L["d_ep_foot"])}</text>')
    return svgwrap((950, 334), "".join(b), L["d_ep_aria"])

def svg_recall(L):
    b = []
    b.append(f'<text x="24" y="36" font-size="15" font-weight="700" fill="var(--ink)">{esc(L["d_rc_t"])}</text>')
    steps = [(24, L["d_rc_1"], L["d_rc_1s"]), (216, L["d_rc_2"], L["d_rc_2s"]), (408, L["d_rc_3"], L["d_rc_3s"]),
             (600, L["d_rc_4"], L["d_rc_4s"]), (792, L["d_rc_5"], L["d_rc_5s"])]
    for i, (x, t, s) in enumerate(steps):
        st = "var(--accent-2)" if i in (3, 4) else "var(--accent)"
        b.append(box(x, 60, 158, 96, t, s, stroke=st, fs=14, sfs=11))
    for i in range(4):
        b.append(arrow(24 + i * 192 + 158, 108, 24 + (i + 1) * 192, 108))
    b.append(box(24, 196, 926, 74, L["d_rc_w"], L["d_rc_ws"], stroke="var(--rule)", fs=14.5, sfs=11.5))
    return svgwrap((950, 296), "".join(b), L["d_rc_aria"])

def svg_prompt(L):
    b = []
    b.append(f'<text x="24" y="36" font-size="15" font-weight="700" fill="var(--ink)">{esc(L["d_pr_t"])}</text>')
    b.append(box(24, 132, 190, 112, L["d_pr_mem"], L["d_pr_mems"], stroke="var(--accent-2)", fs=15, sfs=11))
    b.append(box(286, 132, 170, 112, "Prompt", L["d_pr_ps"], stroke="var(--rule)", fs=18, sfs=11))
    b.append(arrow(214, 188, 286, 188))
    parts = [(24, L["d_pr_1"], L["d_pr_1s"]), (24, L["d_pr_2"], L["d_pr_2s"]),
             (24, L["d_pr_3"], L["d_pr_3s"]), (24, L["d_pr_4"], L["d_pr_4s"])]
    y0 = 46
    for i, (_, t, s) in enumerate(parts):
        yy = y0 + i * 66
        b.append(box(540, yy, 386, 58, t, s, stroke="var(--accent)", fs=14.5, sfs=11))
        b.append(arrow(456, 188, 540, yy + 29, "var(--accent)", curve=40))
    return svgwrap((950, 322), "".join(b), L["d_pr_aria"])

def svg_write(L):
    b = []
    b.append(f'<text x="24" y="34" font-size="15" font-weight="700" fill="var(--ink)">{esc(L["d_wr_t"])}</text>')
    b.append(f'<rect x="18" y="48" width="914" height="96" rx="10" fill="none" stroke="var(--accent)" stroke-width="1.3"/>')
    b.append(f'<text x="30" y="70" font-size="12.5" font-weight="700" fill="var(--accent)">{esc(L["d_wr_front"])}</text>')
    b.append(box(40, 80, 250, 52, L["d_wr_agent"], L["d_wr_agents"], stroke="var(--accent)", fs=14.5, sfs=11))
    b.append(box(560, 80, 320, 52, L["d_wr_first"], L["d_wr_firsts"], stroke="var(--accent)", fs=14.5, sfs=11))
    b.append(arrow(290, 106, 560, 106, "var(--accent)"))
    b.append(arrow(165, 132, 165, 188, "var(--accent-2)", curve=30))
    b.append(f'<rect x="18" y="176" width="914" height="196" rx="10" fill="none" stroke="var(--accent-2)" stroke-width="1.3"/>')
    b.append(f'<text x="30" y="198" font-size="12.5" font-weight="700" fill="var(--accent-2)">{esc(L["d_wr_back"])}</text>')
    rowA = [(40, L["d_wr_bg"], L["d_wr_bgs"]), (250, "Memory Manager", L["d_wr_mm_s"]), (460, L["d_wr_val"], L["d_wr_vals"])]
    for x, t, s in rowA:
        b.append(box(x, 212, 190, 64, t, s, stroke="var(--accent-2)", fs=14, sfs=10.5))
    b.append(arrow(230, 244, 250, 244)); b.append(arrow(440, 244, 460, 244))
    b.append(arrow(650, 276, 650, 300, "var(--accent-2)"))
    rowB = [(40, L["d_wr_conf"], L["d_wr_confs"]), (250, L["d_wr_dedup"], L["d_wr_dedups"]), (460, L["d_wr_inc"] if "d_wr_inc" in L else L["d_wr_inc_t"], L["d_wr_incs"])]
    for x, t, s in rowB:
        b.append(box(x, 296, 190, 62, t, s, stroke="var(--rule)", fs=14, sfs=10.5))
    b.append(f'<text x="24" y="392" font-size="12" fill="var(--ink-3)">{esc(L["d_wr_foot"])}</text>')
    return svgwrap((950, 406), "".join(b), L["d_wr_aria"])

def svg_version(L):
    b = []
    b.append(f'<text x="24" y="34" font-size="15" font-weight="700" fill="var(--ink)">{esc(L["d_vr_t"])}</text>')
    b.append(box(24, 56, 290, 84, L["d_vr_old"], L["d_vr_olds"], stroke="var(--accent-2)", fs=15, sfs=11.5))
    b.append(box(380, 56, 290, 84, L["d_vr_new"], L["d_vr_news"], stroke="var(--accent)", fs=15, sfs=11.5))
    b.append(box(736, 56, 190, 84, L["d_vr_live"], L["d_vr_lives"], stroke="var(--accent)", fs=15, sfs=11.5))
    b.append(arrow(314, 98, 380, 98)); b.append(arrow(670, 98, 736, 98))
    b.append(box(24, 172, 646, 72, L["d_vr_retire"], L["d_vr_retires"], stroke="var(--rule)", fs=14.5, sfs=11.5))
    b.append(arrow(525, 140, 347, 172, "var(--accent-2)", curve=60))
    b.append(arrow(525, 140, 831, 140))
    b.append(f'<text x="24" y="272" font-size="12.5" fill="var(--ink-3)">{esc(L["d_vr_foot"])}</text>')
    return svgwrap((950, 292), "".join(b), L["d_vr_aria"])

def svg_life(L):
    b = []
    b.append(f'<text x="24" y="34" font-size="15" font-weight="700" fill="var(--ink)">{esc(L["d_lf_t"])}</text>')
    # left panel: lifecycle
    b.append('<rect x="18" y="48" width="452" height="196" rx="10" fill="none" stroke="var(--rule)" stroke-width="1.3"/>')
    b.append(f'<text x="32" y="70" font-size="12.5" font-weight="700" fill="var(--accent)">{esc(L["d_lf_l"])}</text>')
    lf = [(32, L["d_lf_1"], L["d_lf_1s"]), (180, L["d_lf_2"], L["d_lf_2s"]), (328, L["d_lf_3"], L["d_lf_3s"])]
    for x, t, s in lf:
        b.append(box(x, 92, 126, 84, t, s, stroke="var(--accent-2)", fs=14, sfs=10.5))
    b.append(arrow(158, 134, 180, 134)); b.append(arrow(306, 134, 328, 134))
    b.append(f'<text x="32" y="206" font-size="12" fill="var(--ink-3)">{esc(L["d_lf_f"])}</text>')
    b.append(f'<text x="32" y="226" font-size="12" fill="var(--ink-3)">{esc(L["d_lf_f2"])}</text>')
    # right panel: idempotency
    b.append('<rect x="490" y="48" width="442" height="196" rx="10" fill="none" stroke="var(--rule)" stroke-width="1.3"/>')
    b.append(f'<text x="504" y="70" font-size="12.5" font-weight="700" fill="var(--accent)">{esc(L["d_lf_r"])}</text>')
    b.append(box(504, 92, 180, 84, L["d_lf_key"], L["d_lf_keys"], stroke="var(--accent)", fs=14, sfs=10.5))
    b.append(box(720, 92, 198, 84, L["d_lf_once"], L["d_lf_onces"], stroke="var(--accent)", fs=14, sfs=10.5))
    b.append(arrow(684, 134, 720, 134))
    b.append(f'<text x="504" y="206" font-size="12" fill="var(--ink-3)">{esc(L["d_lf_f3"])}</text>')
    b.append(f'<text x="504" y="226" font-size="12" fill="var(--ink-3)">{esc(L["d_lf_f4"])}</text>')
    return svgwrap((950, 262), "".join(b), L["d_lf_aria"])

def svg_principles(L):
    b = []
    b.append(f'<text x="24" y="34" font-size="15" font-weight="700" fill="var(--ink)">{esc(L["d_pc_t"])}</text>')
    cols = [(24, L["d_pc_1"], [L["d_pc_1a"], L["d_pc_1b"], L["d_pc_1c"]]),
            (330, L["d_pc_2"], [L["d_pc_2a"], L["d_pc_2b"]]),
            (636, L["d_pc_3"], [L["d_pc_3a"], L["d_pc_3b"], L["d_pc_3c"]])]
    for x, t, items in cols:
        b.append(box(x, 54, 290, 58, t, "", stroke="var(--accent)", fs=16))
        for i, it in enumerate(items):
            b.append(box(x, 124 + i * 62, 290, 50, it, "", stroke="var(--rule)", fs=13.5, fill="var(--card)"))
    return svgwrap((950, 322), "".join(b), L["d_pc_aria"])

DIAGRAMS = {
    "cost": svg_cost, "movie": svg_movie, "l1": svg_layer1, "profile": svg_profile,
    "gov": svg_gov, "episode": svg_episode, "recall": svg_recall, "prompt": svg_prompt,
    "write": svg_write, "version": svg_version, "life": svg_life, "principles": svg_principles,
}

# ---------- per-locale copy ----------
from text_i18n import T  # keep the big dict in a separate module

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
    langs = [("ko", home), ("en", (pre or "../") + "en/" if lang == "ko" else ("../" if lang != "en" else "./")),
             ("zh", (pre or "../") + "zh/" if lang == "ko" else ("../" if lang != "zh" else "./")),
             ("ja", (pre or "../") + "ja/" if lang == "ko" else ("../" if lang != "ja" else "./"))]
    for lc, href in langs:
        cls = ' class="on"' if lc == lang else ''
        A(f'<a{cls} href="{href}">{ {"ko":"KO","en":"EN","zh":"中文","ja":"日本語"}[lc] }</a>')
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
            f'<div class="note">{s["note"]}</div>')
    sec("s2", s["title"], body)

    # 03 problem
    s = L["s3"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<div class="chartwrap">{svg["cost"]}<p class="chartcap">{esc(s["cap_cost"])}</p></div>'
            f'<p>{esc(s["p2"])}</p>'
            f'<div class="chartwrap">{svg["movie"]}<p class="chartcap">{esc(s["cap_movie"])}</p></div>'
            f'<p>{esc(s["p3"])}</p>')
    sec("s3", s["title"], body)

    # 04 layer 1
    s = L["s4"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<div class="chartwrap">{svg["l1"]}<p class="chartcap">{esc(s["cap_l1"])}</p></div>'
            f'<h3>{esc(s["ha"])}</h3><p>{esc(s["pa"])}</p>'
            f'<h3>{esc(s["hb"])}</h3><p>{esc(s["pb"])}</p>'
            f'<h3>{esc(s["hc"])}</h3><p>{esc(s["pc"])}</p>'
            f'<div class="note">{s["note"]}</div>')
    sec("s4", s["title"], body)

    # 05 profile
    s = L["s5"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<div class="chartwrap">{svg["profile"]}<p class="chartcap">{esc(s["cap_pipe"])}</p></div>'
            f'<p>{esc(s["p2"])}</p>'
            f'<p>{esc(s["p3"])}</p>')
    sec("s5", s["title"], body)

    # 06 governance
    s = L["s6"]
    ul = "".join(f'<li>{esc(x)}</li>' for x in s["bullets"])
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<div class="chartwrap">{svg["gov"]}<p class="chartcap">{esc(s["cap_gov"])}</p></div>'
            f'<ul>{ul}</ul>')
    sec("s6", s["title"], body)

    # 07 episode layer
    s = L["s7"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<div class="chartwrap">{svg["episode"]}<p class="chartcap">{esc(s["cap_ep"])}</p></div>'
            f'<p>{esc(s["p2"])}</p>'
            f'<div class="chartwrap">{svg["recall"]}<p class="chartcap">{esc(s["cap_recall"])}</p></div>'
            f'<p>{esc(s["p3"])}</p>')
    sec("s7", s["title"], body)

    # 08 prompt
    s = L["s8"]
    items = "".join(f'<li>{esc(x)}</li>' for x in s["items"])
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<div class="chartwrap">{svg["prompt"]}<p class="chartcap">{esc(s["cap_prompt"])}</p></div>'
            f'<p>{esc(s["p2"])}</p>'
            f'<h3>{esc(s["h_list"])}</h3><ul>{items}</ul>')
    sec("s8", s["title"], body)

    # 09 write path
    s = L["s9"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<div class="chartwrap">{svg["write"]}<p class="chartcap">{esc(s["cap_write"])}</p></div>'
            f'<p>{esc(s["p2"])}</p>')
    sec("s9", s["title"], body)

    # 10 write rules
    s = L["s10"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<div class="chartwrap">{svg["version"]}<p class="chartcap">{esc(s["cap_ver"])}</p></div>'
            f'<p>{esc(s["p2"])}</p>'
            f'<div class="chartwrap">{svg["life"]}<p class="chartcap">{esc(s["cap_life"])}</p></div>'
            f'<p>{esc(s["p3"])}</p>')
    sec("s10", s["title"], body)

    # 11 evaluation
    s = L["s11"]
    rows = "".join(f'<tr><td>{esc(a)}</td><td>{esc(b)}</td></tr>' for a, b in s["rows"])
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<table><thead><tr><th>{esc(s["th1"])}</th><th>{esc(s["th2"])}</th></tr></thead><tbody>{rows}</tbody></table>'
            f'<div class="note">{s["note"]}</div>')
    sec("s11", s["title"], body)

    # 12 principles + closing
    s = L["s12"]
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<div class="chartwrap">{svg["principles"]}<p class="chartcap">{esc(s["cap_prin"])}</p></div>'
            f'<div class="big-quote">{s["quote"]}</div>'
            f'<p>{esc(s["p2"])}</p>')
    sec("s12", s["title"], body)

    # 13 sources & caveats
    s = L["s13"]
    ul = "".join(f'<li>{x}</li>' for x in s["caveats"])
    body = (f'<p>{esc(s["p1"])}</p>'
            f'<ul>{ul}</ul>'
            f'<p class="note">{s["note"]}</p>')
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
    # transcript paragraphs from the on-screen caption track (original Chinese)
    tl = json.load(open(os.path.join(BASE, "out/packaging/timeline.json")))["text"]
    caps = sorted([x for x in tl if x.get("kind") == "subtitle" and x["bbox"][1] > 0.84], key=lambda x: x["t0"])
    paras, cur, nchar = [], [], 0
    for c in caps:
        cur.append(c["text"]); nchar += len(c["text"])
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

if __name__ == "__main__":
    for lang in ("ko", "en", "zh", "ja"):
        p = os.path.join(BASE, "index.html") if lang == "ko" else os.path.join(BASE, lang, "index.html")
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w", encoding="utf-8").write(page(lang))
        print("wrote", p)
    build_content_and_transcript()
