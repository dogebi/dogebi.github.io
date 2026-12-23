#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""4-locale teardown site — Muse-Glimmer-1.5-30B-Coder393-EfficientThink (bilibili BV1ivUmzeEaJ).
All visuals are inline SVG redrawn from the video's slides; no video frames or photos ship."""
import json, os, html, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import T

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATE = "2026.12.23"
SLUG = "muse-glimmer-30b-teardown"
OWNER = "dogebi"
LANGS = ("ko", "en", "zh", "ja")
LANG_LABEL = {"ko": "KO", "en": "EN", "zh": "中文", "ja": "日本語"}


def esc(s):
    return html.escape(str(s), quote=True)


# ---------- text helpers (CJK-safe width estimate + greedy wrap) ----------
def _cw(ch):
    return 1.0 if ord(ch) > 0x2E7F else 0.56


def _w(s, fs):
    return sum(_cw(c) for c in s) * fs


def wrap(s, maxw, fs):
    if _w(s, fs) <= maxw:
        return [s]
    out, cur, buf, tokens = [], "", "", []
    for ch in s:
        if ord(ch) > 0x2E7F or ch in " ·-—,;":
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
        out.append(f'<text x="{x}" y="{y + i * lh:.1f}" text-anchor="{anchor}" font-size="{fs}" '
                   f'font-weight="{weight}" fill="{fill}">{esc(ln)}</text>')
    return "".join(out), len(lines) * lh


def t(x, y, s, size=12.5, fill="var(--ink-3)", anchor="start", weight="400"):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}">{esc(s)}</text>')


def box(x, y, w, h, title, sub="", stroke="var(--rule)", tcol="var(--ink)",
        scoline="var(--ink-3)", fs=15, sfs=11.5, r=8, fill="var(--paper-2)", anchor="middle"):
    raws = sub if isinstance(sub, list) else ([sub] if sub else [])
    maxw = w - 18
    for _ in range(12):
        tl = wrap(title, maxw, fs)
        sl = []
        for rs in raws:
            sl.extend(wrap(rs, maxw, sfs))
        step = sfs + 4
        total = len(tl) * (fs + 3) + (len(sl) * step if sl else 0)
        if total <= h - 10 or sfs <= 8:
            break
        fs = max(fs - 0.6, 9)
        sfs = max(sfs - 0.6, 8)
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" '
           f'stroke="{stroke}" stroke-width="1.4"/>']
    tx = x + w / 2 if anchor == "middle" else x + 10
    y0 = y + (h - total) / 2 + fs * 0.92
    for i, ln in enumerate(tl):
        out.append(f'<text x="{tx:.1f}" y="{y0 + i * (fs + 3):.1f}" text-anchor="{anchor}" '
                   f'font-size="{fs:.1f}" font-weight="700" fill="{tcol}">{esc(ln)}</text>')
    yy = y0 + len(tl) * (fs + 3) + sfs * 0.3
    for i, ln in enumerate(sl):
        out.append(f'<text x="{tx:.1f}" y="{yy + i * step:.1f}" text-anchor="{anchor}" '
                   f'font-size="{sfs:.1f}" fill="{scoline}">{esc(ln)}</text>')
    return "".join(out)


def svgwrap(vb, body, aria):
    return (f'<svg viewBox="0 0 {vb[0]} {vb[1]}" role="img" aria-label="{esc(aria)}" '
            f'xmlns="http://www.w3.org/2000/svg" font-family="system-ui,-apple-system,Segoe UI,'
            f'Noto Sans CJK KR,Noto Sans CJK SC,Noto Sans CJK JP,sans-serif">{body}</svg>')


# ---------- charts ----------
def svg_board(L):
    """base vs s2_r04 per subject (percent bars)"""
    rows = [
        ("GPQA", 91.9, 91.4, "182/198 → 181/198"),
        ("MMLU", 91.4, 90.8, "457/500 → 454/500"),
        ("LiveCodeBench", 93.0, 96.0, "93/100 → 96/100"),
        ("AIME 2026", 97.5, 99.2, "117/120 → 119/120"),
    ]
    b = []
    y = 26
    b.append(t(20, y, "base", 11, "var(--ink-3)"))
    b.append(t(150, y, "s2_r04", 11, "var(--accent)", weight="700"))
    y = 52
    L0, L1, W = 210, 210, 460
    for i, (name, base, final, sub) in enumerate(rows):
        b.append(t(20, y + 17, name, 13.5, "var(--ink)", weight="700"))
        b.append(t(20, y + 34, sub, 11, "var(--ink-3)"))
        b.append(f'<rect x="{L0}" y="{y + 4}" width="{W}" height="13" rx="6" fill="var(--track)"/>')
        b.append(f'<rect x="{L0}" y="{y + 4}" width="{W * base / 100:.1f}" height="13" rx="6" fill="var(--ink-3)" opacity=".55"/>')
        b.append(t(L0 + W + 10, y + 16, f"{base:.1f}%", 12, "var(--ink-3)"))
        b.append(f'<rect x="{L1}" y="{y + 24}" width="{W}" height="13" rx="6" fill="var(--track)"/>')
        b.append(f'<rect x="{L1}" y="{y + 24}" width="{W * final / 100:.1f}" height="13" rx="6" fill="var(--accent)"/>')
        b.append(t(L1 + W + 10, y + 36, f"{final:.1f}%", 12, "var(--accent)", weight="700"))
        y += 62
    b.append(t(20, y + 10, "mean 92.11% → 92.74% (+0.63pp) · 731 / 798", 13, "var(--accent)", weight="700"))
    return svgwrap((940, y + 26), "".join(b), L["cap_board"])


def svg_arch(L):
    b = [t(20, 26, L["d_arch_t"], 14.5, "var(--ink)", weight="700")]
    # 52 layer band: 39 teal + 13 plum (interleaved every 4th)
    x0, y0, w, gap = 20, 48, 900, 5
    total = 52
    # sequence: 13 groups of 4 = 3 local + 1 global -> 36 local + ... adjust to 39/13
    seq = []
    for g in range(13):
        seq.extend(["L"] * 3 + ["G"])
    # 52 slots: 39 L, 13 G
    seq = (["L"] * 39 + ["G"] * 13)
    order = []
    li = gi = 0
    for g in range(13):
        order.extend(["L", "L", "L", "G"])
    order = order[:52]
    cw = (w - gap * (total - 1)) / total
    for i, kind in enumerate(order):
        x = x0 + i * (cw + gap)
        fill = "var(--accent)" if kind == "L" else "var(--accent-2)"
        op = ".85" if kind == "L" else ".9"
        b.append(f'<rect x="{x:.1f}" y="{y0}" width="{cw:.1f}" height="44" rx="3" fill="{fill}" opacity="{op}"/>')
        b.append(f'<text x="{x + cw / 2:.1f}" y="{y0 + 28}" text-anchor="middle" font-size="10.5" fill="var(--paper)">{i + 1}</text>')
    b.append(f'<text x="20" y="{y0 + 66}" font-size="12.5" font-weight="700" fill="var(--accent)">{esc(L["d_arch_l1"])}</text>')
    b.append(f'<text x="480" y="{y0 + 66}" font-size="12.5" font-weight="700" fill="var(--accent-2)">{esc(L["d_arch_l2"])}</text>')
    # comparison cards
    b.append(box(20, 140, 440, 108, L["d_arch_c1"], L["d_arch_c1s"], stroke="var(--accent-2)", fs=17, sfs=12))
    b.append(box(480, 140, 440, 108, L["d_arch_c2"], L["d_arch_c2s"], stroke="var(--accent)", fs=17, sfs=12))
    b.append(tf(20, 274, L["d_arch_foot"], 900, 12)[0])
    return svgwrap((940, 296), "".join(b), L["cap_arch"])


def svg_stack(L):
    b = [t(20, 26, L["d_st_t"], 14.5, "var(--ink)", weight="700")]
    rows = [
        ("01", L["d_st_1"], "432", L["d_st_1s"]),
        ("02", L["d_st_2"], "732 MB", L["d_st_2s"]),
        ("03", L["d_st_3"], "1,966", L["d_st_3s"]),
        ("04", L["d_st_4"], "90", L["d_st_4s"]),
        ("05", L["d_st_5"], "9", L["d_st_5s"]),
    ]
    y = 44
    for num, title, big, sub in rows:
        b.append(f'<rect x="20" y="{y}" width="900" height="52" rx="7" fill="var(--card)" stroke="var(--rule)" stroke-width="1.3"/>')
        b.append(t(36, y + 32, num, 15, "var(--accent)", weight="700"))
        b.append(t(72, y + 32, title, 15, "var(--ink)", weight="700"))
        b.append(t(470, y + 32, big, 17, "var(--accent-2)", anchor="end", weight="700"))
        b.append(tf(492, y + 24, sub, 414, 11.5)[0])
        y += 60
    return svgwrap((940, y + 10), "".join(b), L["cap_stack"])


def svg_sel(L):
    b = [t(20, 26, L["d_sel_t"], 14.5, "var(--ink)", weight="700")]
    data = [("R07", 87.67, "var(--ink-3)"), ("R08", 90.04, "var(--accent)")]
    x = 120
    for name, val, col in data:
        b.append(t(40, 120, name, 16, col, weight="700"))
        h = (val - 80) * 14
        b.append(f'<rect x="{x}" y="{240 - h:.1f}" width="120" height="{h:.1f}" rx="6" fill="{col}" opacity=".85"/>')
        b.append(t(x + 60, 232 - h, f"{val:.2f}%", 14, col, anchor="middle", weight="700"))
        x += 190
    b.append(f'<line x1="80" y1="240" x2="500" y2="240" stroke="var(--rule)" stroke-width="1.4"/>')
    b.append(t(80, 268, "798 / 798", 11.5, "var(--ink-3)"))
    b.append(tf(560, 90, L["d_sel_note"], 360, 12.5)[0])
    b.append(t(560, 190, "MMLU median: 896 → 352", 13, "var(--accent)", weight="700"))
    return svgwrap((940, 290), "".join(b), L["cap_sel"])


def svg_think(L):
    b = [t(20, 26, L["d_th_t"], 14.5, "var(--ink)", weight="700")]
    rows = [
        ("GPQA / 198", 17797, 10192, "2,940 → 2,220", "-42.7%"),
        ("MMLU / 500", 2696, 1313, "896 → 352", "-51.3%"),
        ("LCB / 100", 21310, 15484, "3,486 → 2,338", "-27.3%"),
    ]
    y = 52
    L0, W = 170, 470
    mx = 21310
    for name, base, final, med, pct in rows:
        b.append(t(20, y + 16, name, 13.5, "var(--ink)", weight="700"))
        b.append(t(20, y + 34, "P50 " + med, 11.5, "var(--accent)"))
        b.append(f'<rect x="{L0}" y="{y + 2}" width="{W}" height="14" rx="6" fill="var(--track)"/>')
        b.append(f'<rect x="{L0}" y="{y + 2}" width="{W * base / mx:.1f}" height="14" rx="6" fill="var(--ink-3)" opacity=".5"/>')
        b.append(t(L0 + W + 10, y + 14, f"{base:,}", 12, "var(--ink-3)"))
        b.append(f'<rect x="{L0}" y="{y + 22}" width="{W}" height="14" rx="6" fill="var(--track)"/>')
        b.append(f'<rect x="{L0}" y="{y + 22}" width="{W * final / mx:.1f}" height="14" rx="6" fill="var(--accent)"/>')
        b.append(t(L0 + W + 10, y + 34, f"{final:,}", 12, "var(--accent)", weight="700"))
        b.append(t(920, y + 20, pct, 14, "var(--accent-2)", anchor="end", weight="700"))
        y += 66
    b.append(t(20, y + 16, "total 3,181,000 → 1,989,000  (-37.5%) · truncations 0 / 918", 13, "var(--ink)", weight="700"))
    return svgwrap((940, y + 34), "".join(b), L["cap_think"])


def svg_8bit(L):
    b = [t(20, 26, L["d_8_t"], 14.5, "var(--ink)", weight="700")]
    cards = [
        (20, "INT8 / W8A8", "32.07 GiB", 731, "180 / 457 / 94", "87.0 tok/s", "var(--accent)"),
        (480, "Block128-FP8", "32.06 GiB", 728, "177 / 455 / 96", "107.6 tok/s", "var(--accent-2)"),
    ]
    for x, name, size, ok, split, spd, col in cards:
        b.append(f'<rect x="{x}" y="44" width="440" height="168" rx="9" fill="var(--paper-2)" stroke="{col}" stroke-width="1.5"/>')
        b.append(t(x + 20, 78, name, 17, "var(--ink)", weight="700"))
        b.append(t(x + 20, 100, size, 12, "var(--ink-3)"))
        b.append(t(x + 20, 142, f"{ok} / 798", 30, col, weight="700"))
        b.append(t(x + 20, 168, split, 12, "var(--ink-3)"))
        b.append(t(x + 20, 196, spd, 13, "var(--ink-2)", weight="700"))
        w = 400 * ok / 798
        b.append(f'<rect x="{x + 20}" y="204" width="{w:.1f}" height="3" rx="2" fill="{col}"/>')
    return svgwrap((940, 236), "".join(b), L["cap_8bit"])


def svg_4bit(L):
    b = [t(20, 26, L["d_4_t"], 14.5, "var(--ink)", weight="700")]
    rows = [
        ("NVFP4-W4A16", 729, "92.03%", "122.4 tok/s", "var(--accent)"),
        ("NVFP4-W4A4", 717, "89.82%", "137.9 tok/s", "var(--accent-2)"),
        ("static FP8", 728, "92.13%", "107.6 tok/s", "var(--ink-3)"),
    ]
    y = 48
    for name, ok, mean, spd, col in rows:
        b.append(t(20, y + 20, name, 13.5, "var(--ink)", weight="700"))
        b.append(f'<rect x="210" y="{y + 6}" width="460" height="18" rx="6" fill="var(--track)"/>')
        b.append(f'<rect x="210" y="{y + 6}" width="{460 * ok / 798:.1f}" height="18" rx="6" fill="{col}"/>')
        b.append(t(684, y + 21, f"{ok} / 798", 13, col, weight="700"))
        b.append(t(790, y + 21, mean, 12, "var(--ink-3)"))
        b.append(t(920, y + 21, spd, 12, "var(--ink-2)", anchor="end", weight="700"))
        y += 44
    b.append(t(20, y + 18, "23.58 GiB each · batch peak 2,139.9 tok/s (W4A4) · accept 4.84 / 4.03", 12.5, "var(--ink-3)"))
    return svgwrap((940, y + 40), "".join(b), L["cap_4bit"])


def svg_gguf(L):
    b = [t(20, 26, L["d_g_t"], 14.5, "var(--ink)", weight="700")]
    cards = [
        ("32G / Q6_K", "21.87 GiB", 726, "91.46%", "111.0 tok/s", "947", "var(--accent-2)"),
        ("24G / Q4_LynnStyle", "16.65 GiB", 733, "91.84%", "133.8 tok/s", "947", "var(--accent)"),
        ("16G / Q3_LynnStyle", "12.87 GiB", 736, "92.64%", "171.2 tok/s", "947", "var(--accent)"),
    ]
    for i, (name, size, ok, mean, spd, _x, col) in enumerate(cards):
        x = 20 + i * 306
        b.append(f'<rect x="{x}" y="44" width="288" height="176" rx="9" fill="var(--paper-2)" stroke="{col}" stroke-width="1.5"/>')
        b.append(t(x + 16, 72, name, 13.5, "var(--ink)", weight="700"))
        b.append(tf(x + 16, 92, size, 256, 12, "var(--ink-3)")[0])
        b.append(t(x + 16, 132, f"{ok} / 798", 26, col, weight="700"))
        b.append(t(x + 16, 154, mean, 12, "var(--ink-3)"))
        b.append(f'<rect x="{x + 16}" y="166" width="256" height="6" rx="3" fill="var(--track)"/>')
        b.append(f'<rect x="{x + 16}" y="166" width="{256 * ok / 798:.1f}" height="6" rx="3" fill="{col}"/>')
        b.append(t(x + 16, 196, spd, 13, "var(--ink-2)", weight="700"))
        b.append(t(x + 272, 196, "accept 4.12 / 5.74 / 4.43".split(" / ")[i], 10.5, "var(--ink-3)", anchor="end"))
    return svgwrap((940, 244), "".join(b), L["cap_gguf"])


def svg_budget(L):
    b = [t(20, 26, L["d_b_t"], 14.5, "var(--ink)", weight="700")]
    x0, W = 20, 900
    cap = 16.0
    segs = [(12.87, "var(--accent)", "12.87"), (1.78, "var(--accent-2)", "1.78"), (0.45, "var(--ink-3)", "0.45")]
    x = x0
    for val, col, lab in segs:
        w = W * val / cap
        b.append(f'<rect x="{x:.1f}" y="48" width="{w - 2:.1f}" height="34" rx="4" fill="{col}" opacity=".88"/>')
        if w > 40:
            b.append(t(x + w / 2, 70, lab, 12.5, "var(--paper)", anchor="middle", weight="700"))
        x += w
    b.append(f'<line x1="{x0 + W}" y1="40" x2="{x0 + W}" y2="90" stroke="var(--accent-2)" stroke-width="2" stroke-dasharray="5 4"/>')
    b.append(t(x0 + W, 104, "16 GiB", 12, "var(--accent-2)", anchor="end", weight="700"))
    b.append(t(x0, 88, "15.10 GiB  (measured 15,875 MiB)", 13, "var(--ink)", weight="700"))
    cards = [("35.3 tok/s", "var(--ink-3)"), ("83.5 tok/s", "var(--accent-2)"), ("171.2 tok/s", "var(--accent)")]
    for i, (v, col) in enumerate(cards):
        cx = 20 + i * 306
        b.append(f'<rect x="{cx}" y="140" width="288" height="62" rx="8" fill="var(--card)" stroke="var(--rule)" stroke-width="1.3"/>')
        b.append(t(cx + 16, 170, v, 19, col, weight="700"))
        b.append(t(cx + 16, 190, L["d_b_c"][i], 11, "var(--ink-3)"))
    return svgwrap((940, 220), "".join(b), L["cap_budget"])


def svg_guide(L):
    b = [t(20, 26, L["d_gd_t"], 14.5, "var(--ink)", weight="700")]
    rows = [
        ("16G  Q3_LynnStyle", 171.2, 736, "var(--accent)"),
        ("32G  NVFP4-W4A4", 137.9, 717, "var(--accent-2)"),
        ("24G  Q4_LynnStyle", 133.8, 733, "var(--accent)"),
        ("32G  NVFP4-W4A16", 122.4, 729, "var(--accent)"),
        ("32G  Q6_K", 111.0, 726, "var(--accent-2)"),
        ("48G+ Block128-FP8", 107.6, 728, "var(--accent)"),
        ("80G  BF16", 102.5, 731, "var(--ink-3)"),
        ("48G+ INT8 W8A8", 87.0, 731, "var(--accent)"),
    ]
    mx = 171.2
    y = 48
    for name, spd, ok, col in rows:
        b.append(t(20, y + 16, name, 12.5, "var(--ink)", weight="700"))
        b.append(f'<rect x="250" y="{y + 3}" width="520" height="16" rx="6" fill="var(--track)"/>')
        b.append(f'<rect x="250" y="{y + 3}" width="{520 * spd / mx:.1f}" height="16" rx="6" fill="{col}" opacity=".85"/>')
        b.append(t(782, y + 16, f"{spd:.1f} tok/s", 12, "var(--ink-2)", weight="700"))
        b.append(t(920, y + 16, f"{ok}/798", 12, "var(--ink-3)", anchor="end"))
        y += 34
    return svgwrap((940, y + 10), "".join(b), L["cap_guide"])


# diagrams text per language (kept next to the strings that use them)
DIAG_TEXT = {
    "ko": {
        "d_arch_t": "52층 구성: 39층 로컬 창(초록) + 13층 전역 NoPE(자주)",
        "d_arch_l1": "39층 SWA · 창 상한 54 MiB",
        "d_arch_l2": "13층 NoPE · 6.91 KiB/tok (Q8_0)",
        "d_arch_c1": "Qwen4-35B-A3B", "d_arch_c1s": ["256 미세 전문가 · 38층 선형 어텐션", "약 2주 · 다단계 보정 필요"],
        "d_arch_c2": "Muse 30B · 조밀 52층", "d_arch_c2s": ["전층 관문 + 소프트 클리핑", "2일 · 12라운드 온라인 RL"],
        "d_arch_foot": "비율(39/13)만 영상에서 가져왔고, 층 순서는 영상에 없어 임의로 배치했다.",
        "d_st_t": "학습 스택 5개 요소",
        "d_st_1": "학습 커널", "d_st_1s": "64분할 FP32 클리핑 교차엔트로피 · 줄 수",
        "d_st_2": "증분 가중치 전송", "d_st_2s": "2단 중계 · 최단 2분 43초 · LoRA 크기",
        "d_st_3": "제어기", "d_st_3s": "480 카나리아 궤적 · 48路 병렬 · 줄 수",
        "d_st_4": "합성 문제", "d_st_4s": "GPT-6.3 Astra Ultra 이중 검증 합성 문제 수",
        "d_st_5": "양자화 단계", "d_st_5s": "8비트 2단 + 4비트 2단 + GGUF 3단 + BF16 + MLX 3단",
        "d_sel_t": "1단계 라운드 비교 (통사 MMLU)",
        "d_sel_note": "7라운드는 내려갔고 8라운드는 반등했다. 8라운드를 KL 기준으로 고정했다.",
        "d_th_t": "생각 토큰: P90(위 회색) 대 정제본(아래 초록)",
        "d_8_t": "8비트 두 갈래 · 같은 798문항",
        "d_4_t": "4비트 대 정적 FP8 · 모두 23.58~32 GiB",
        "d_g_t": "GGUF 3단 · 같은 798문항",
        "d_b_t": "16GB 예산: 12.87 + 1.78 + 0.45",
        "d_b_c": ["초안 메모리 · -ngld 0", "초안 끔 · --spec-type none", "32K-64K · -ngld 99"],
        "d_gd_t": "선택 가이드 8줄 · 단일 스트림 tok/s",
    },
    "en": {
        "d_arch_t": "Layer layout: 39 sliding-window layers (teal) + 13 global NoPE layers (plum)",
        "d_arch_l1": "39 SWA · 54 MiB window cap",
        "d_arch_l2": "13 NoPE · 6.91 KiB/token at Q8_0",
        "d_arch_c1": "Qwen4-35B-A3B", "d_arch_c1s": ["256 micro-experts · 38 linear-attention layers", "~2 weeks · multi-stage correction"],
        "d_arch_c2": "Muse 30B · dense, 52 layers", "d_arch_c2s": ["gate + soft clipping in every layer", "2 days · 12 rounds of online RL"],
        "d_arch_foot": "Only the 39/13 ratio comes from the video; the layer order is not stated there, so this is one arbitrary arrangement.",
        "d_st_t": "Five pieces of the training stack",
        "d_st_1": "Training kernel", "d_st_1s": "chunk-256 FP32 clipped cross-entropy · lines",
        "d_st_2": "Incremental weight relay", "d_st_2s": "two hops · fastest 2 min 43 s · LoRA size",
        "d_st_3": "Controller", "d_st_3s": "480 canary trajectories · 48 slots · lines",
        "d_st_4": "Synthesised problems", "d_st_4s": "dual-verified frontier problems via GPT-6.3 Astra Ultra",
        "d_st_5": "Quantization tiers", "d_st_5s": "two 8-bit + two 4-bit + three GGUF + BF16 + three MLX",
        "d_sel_t": "Stage-1 round comparison (general MMLU)",
        "d_sel_note": "Round 7 fell back, round 8 rebounded. Round 8 became the KL reference.",
        "d_th_t": "Thinking tokens: P90 (grey) vs final (teal)",
        "d_8_t": "Two 8-bit routes on the same 798 items",
        "d_4_t": "4-bit vs static FP8 · 23.58–32 GiB",
        "d_g_t": "Three GGUF tiers on the same 798 items",
        "d_b_t": "16GB budget: 12.87 + 1.78 + 0.45",
        "d_b_c": ["draft in RAM · -ngld 0", "draft off · --spec-type none", "32K-64K · -ngld 99"],
        "d_gd_t": "Selection table, 8 rows · single-stream tok/s",
    },
    "zh": {
        "d_arch_t": "52层布局：39层局部窗口（青）＋13层全局 NoPE（紫）",
        "d_arch_l1": "39层 SWA · 窗口上限 54 MiB",
        "d_arch_l2": "13层 NoPE · Q8_0 每词元 6.91 KiB",
        "d_arch_c1": "Qwen4-35B-A3B", "d_arch_c1s": ["256 个微专家 · 38 层线性注意力", "约两周 · 需多阶段修正"],
        "d_arch_c2": "Muse 30B · 稠密 52 层", "d_arch_c2s": ["全层门控＋软截断", "两天 · 12 轮在线 RL"],
        "d_arch_foot": "只取视频里的 39/13 比例；层序视频未给出，此处为任意排列。",
        "d_st_t": "训练栈的五个部件",
        "d_st_1": "训练内核", "d_st_1s": "分块 256 的 FP32 软截断交叉熵 · 行数",
        "d_st_2": "增量权重中转", "d_st_2s": "两段中转 · 最快 2 分 43 秒 · LoRA 体积",
        "d_st_3": "主控", "d_st_3s": "480 条金丝雀轨迹 · 48 路并发 · 行数",
        "d_st_4": "合成题目", "d_st_4s": "GPT-6.3 Astra Ultra 双验证前沿题数",
        "d_st_5": "量化档位", "d_st_5s": "8 位 2 档 + 4 位 2 档 + GGUF 3 档 + BF16 + MLX 3 档",
        "d_sel_t": "第一阶段轮次对比（通识 MMLU）",
        "d_sel_note": "第 7 轮回落，第 8 轮反弹，并把第 8 轮固定为 KL 参考。",
        "d_th_t": "思考词元：P90（灰）对定稿（青）",
        "d_8_t": "两条 8 位路线 · 同一批 798 题",
        "d_4_t": "4 位对静态 FP8 · 23.58~32 GiB",
        "d_g_t": "GGUF 三档 · 同一批 798 题",
        "d_b_t": "16GB 预算：12.87 + 1.78 + 0.45",
        "d_b_c": ["草稿进内存 · -ngld 0", "关闭草稿 · --spec-type none", "32K-64K · -ngld 99"],
        "d_gd_t": "选择指南 8 行 · 单流 tok/s",
    },
    "ja": {
        "d_arch_t": "52層の構成：39層ローカル窓（青緑）＋13層グローバル NoPE（紫）",
        "d_arch_l1": "39層 SWA · 窓の上限 54 MiB",
        "d_arch_l2": "13層 NoPE · Q8_0 で 6.91 KiB/token",
        "d_arch_c1": "Qwen4-35B-A3B", "d_arch_c1s": ["256 マイクロエキスパート · 38層線形注意", "約2週間 · 多段の補正が必要"],
        "d_arch_c2": "Muse 30B · 稠密52層", "d_arch_c2s": ["全層にゲート＋ソフトクリッピング", "2日 · 12ラウンドのオンライン RL"],
        "d_arch_foot": "39/13 の比率だけが動画由来。層の順序は動画になく、ここでは任意に並べた。",
        "d_st_t": "学習スタックの5要素",
        "d_st_1": "学習カーネル", "d_st_1s": "チャンク256の FP32 クリップ交差エントロピー · 行数",
        "d_st_2": "増分重みの中継", "d_st_2s": "2段中継 · 最短 2分43秒 · LoRA の大きさ",
        "d_st_3": "制御器", "d_st_3s": "480 カナリア軌跡 · 48路並列 · 行数",
        "d_st_4": "合成問題", "d_st_4s": "GPT-6.3 Astra Ultra による二重検証の問題数",
        "d_st_5": "量子化の段数", "d_st_5s": "8ビット2段＋4ビット2段＋GGUF 3段＋BF16＋MLX 3段",
        "d_sel_t": "第1段階のラウンド比較（通識 MMLU）",
        "d_sel_note": "第7は落ち、第8は戻った。第8を KL 基準に固定した。",
        "d_th_t": "思考トークン：P90（灰）対 最終版（青緑）",
        "d_8_t": "8ビットの二路線 · 同じ798問",
        "d_4_t": "4ビット対 静的 FP8 · 23.58〜32 GiB",
        "d_g_t": "GGUF 3段 · 同じ798問",
        "d_b_t": "16GB 予算：12.87 + 1.78 + 0.45",
        "d_b_c": ["ドラフトをRAMへ · -ngld 0", "ドラフト停止 · --spec-type none", "32K-64K · -ngld 99"],
        "d_gd_t": "選択ガイド8行 · 単流 tok/s",
    },
}

DIAGRAMS = {"board": svg_board, "arch": svg_arch, "stack": svg_stack, "sel": svg_sel,
            "think": svg_think, "eight": svg_8bit, "four": svg_4bit, "gguf": svg_gguf,
            "budget": svg_budget, "guide": svg_guide}


def page(lang):
    L = dict(T[lang])
    L.update(DIAG_TEXT[lang])
    for sec_key, cap in (("s2", "cap_board"), ("s3", "cap_arch"), ("s4", "cap_stack"),
                         ("s5", "cap_sel"), ("s6", "cap_think"), ("s7", "cap_8bit"),
                         ("s8", "cap_4bit"), ("s9", "cap_gguf"), ("s10", "cap_budget"),
                         ("s11", "cap_guide")):
        L[cap] = L[sec_key][cap]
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
    A("<script>(function(){try{var r=document.documentElement;var s=localStorage.getItem('theme');"
      "if(s==='light'||s==='dark'){r.dataset.theme=s;return;}"
      "var o=!!(window.matchMedia&&window.matchMedia('(prefers-color-scheme: dark)').matches);"
      "r.dataset.theme=o?'dark':'light';}catch(e){}})();</script>")
    A(f'<link rel="stylesheet" href="{pre}styles.css">')
    base = f'https://{OWNER}.github.io/{SLUG}/'
    for lc in LANGS:
        h = base if lc == "ko" else f'{base}{lc}/'
        A(f'<link rel="alternate" hreflang="{lc}" href="{h}">')
    A(f'<link rel="alternate" hreflang="x-default" href="{base}">')
    A('</head><body>')
    A('<div class="topbar"><div class="wrap">')
    A(f'<span>{esc(L["topbar"])}</span>')
    A('<span class="right">')
    A('<button class="themebtn" type="button" data-theme-toggle aria-label="Toggle dark mode">'
      '<span class="moon" aria-hidden="true"></span><span class="sun" aria-hidden="true"></span></button>')
    A('<span class="langs">')
    for lc in LANGS:
        if lang == "ko":
            href = "./" if lc == "ko" else f"{lc}/"
        else:
            href = "../" if lc == "ko" else ("./" if lc == lang else f"../{lc}/")
        cls = ' class="on"' if lc == lang else ''
        A(f'<a{cls} href="{href}">{LANG_LABEL[lc]}</a>')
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
    kpis = "".join(f'<div class="kpi"><span class="v">{esc(v)}</span><span class="k">{esc(k)}</span></div>'
                   for v, k in s["kpis"])
    sec("s1", s["title"],
        f'<p>{esc(s["p1"])}</p><p>{esc(s["p2"])}</p><div class="kpis">{kpis}</div>'
        f'<p class="small">{esc(s["small"])}</p>')

    s = L["s2"]
    rows = "".join(f'<tr><td>{esc(a)}</td><td>{esc(b)}</td><td>{esc(c)}</td><td>{esc(d)}</td></tr>'
                   for a, b, c, d in s["rows"])
    tl = "".join(f'<div class="tl-row"><span class="tl-time">{esc(a)}</span>'
                 f'<span class="tl-title">{esc(b)}</span><span class="tl-desc">{esc(c)}</span></div>'
                 for a, b, c in L["chapters"])
    sec("s2", s["title"],
        f'<p>{esc(s["p1"])}</p><p>{esc(s["p2"])}</p>'
        f'<div class="tablewrap"><table><thead><tr><th>{esc(s["th1"])}</th><th>{esc(s["th2"])}</th>'
        f'<th>{esc(s["th3"])}</th><th>{esc(s["th4"])}</th></tr></thead><tbody>{rows}</tbody></table></div>'
        f'<p>{esc(s["p3"])}</p>'
        f'<div class="chartwrap">{svg["board"]}<p class="chartcap">{esc(s["cap_board"])}</p></div>'
        f'<h3>{esc(L["tl_title"])}</h3><div class="timeline">{tl}</div>')

    s = L["s3"]
    sec("s3", s["title"],
        f'<p>{esc(s["p1"])}</p>'
        f'<div class="chartwrap">{svg["arch"]}<p class="chartcap">{esc(s["cap_arch"])}</p></div>'
        f'<p>{esc(s["p2"])}</p>')

    s = L["s4"]
    sec("s4", s["title"],
        f'<p>{esc(s["p1"])}</p>'
        f'<div class="chartwrap">{svg["stack"]}<p class="chartcap">{esc(s["cap_stack"])}</p></div>'
        f'<p>{esc(s["p2"])}</p><p>{esc(s["p3"])}</p>')

    s = L["s5"]
    sec("s5", s["title"],
        f'<p>{esc(s["p1"])}</p><p>{esc(s["p2"])}</p>'
        f'<div class="chartwrap">{svg["sel"]}<p class="chartcap">{esc(s["cap_sel"])}</p></div>'
        f'<p>{esc(s["p3"])}</p>')

    s = L["s6"]
    sec("s6", s["title"],
        f'<p>{esc(s["p1"])}</p>'
        f'<div class="chartwrap">{svg["think"]}<p class="chartcap">{esc(s["cap_think"])}</p></div>'
        f'<p>{esc(s["p2"])}</p><p>{esc(s["p3"])}</p>')

    s = L["s7"]
    sec("s7", s["title"],
        f'<p>{esc(s["p1"])}</p>'
        f'<div class="chartwrap">{svg["eight"]}<p class="chartcap">{esc(s["cap_8bit"])}</p></div>'
        f'<p>{esc(s["p2"])}</p><p>{esc(s["p3"])}</p>')

    s = L["s8"]
    sec("s8", s["title"],
        f'<p>{esc(s["p1"])}</p>'
        f'<div class="chartwrap">{svg["four"]}<p class="chartcap">{esc(s["cap_4bit"])}</p></div>'
        f'<p>{esc(s["p2"])}</p><p>{esc(s["p3"])}</p>')

    s = L["s9"]
    sec("s9", s["title"],
        f'<p>{esc(s["p1"])}</p>'
        f'<div class="chartwrap">{svg["gguf"]}<p class="chartcap">{esc(s["cap_gguf"])}</p></div>'
        f'<p>{esc(s["p2"])}</p><p>{esc(s["p3"])}</p>')

    s = L["s10"]
    rows = "".join(f'<tr><td>{esc(a)}</td><td>{esc(b)}</td><td>{esc(c)}</td><td class="small">{esc(d)}</td></tr>'
                   for a, b, c, d in s["rows"])
    sec("s10", s["title"],
        f'<p>{esc(s["p1"])}</p>'
        f'<div class="chartwrap">{svg["budget"]}<p class="chartcap">{esc(s["cap_budget"])}</p></div>'
        f'<p>{esc(s["p2"])}</p>'
        f'<div class="tablewrap"><table><thead><tr><th>{esc(s["th1"])}</th><th>{esc(s["th2"])}</th>'
        f'<th>{esc(s["th3"])}</th><th>{esc(s["th4"])}</th></tr></thead><tbody>{rows}</tbody></table></div>'
        f'<p>{esc(s["p3"])}</p>')

    s = L["s11"]
    sec("s11", s["title"],
        f'<p>{esc(s["p1"])}</p>'
        f'<div class="chartwrap">{svg["guide"]}<p class="chartcap">{esc(s["cap_guide"])}</p></div>'
        f'<p>{esc(s["p2"])}</p>')

    s = L["s12"]
    sec("s12", s["title"],
        f'<p>{esc(s["p1"])}</p><p>{esc(s["p2"])}</p><p>{esc(s["p3"])}</p>')

    s = L["refs"]
    ul = "".join(f'<li>{esc(x)}</li>' for x in s["caveats"])
    sec("refs", s["title"],
        f'<p>{esc(s["p1"])}</p><ul>{ul}</ul><p class="note">{esc(s["note"])}</p>')

    s = L["script"]
    sec("script", s["title"],
        f'<p>{esc(s["p1"])}</p><details class="script"><summary>{esc(s["summary"])}</summary>'
        f'<div id="scriptBody"></div></details>')

    A('</main></div></div>')
    A(f'<footer><div class="wrap"><span>{esc(L["footer_l"])}</span>'
      f'<span>{esc(L["footer_r"])}</span></div></footer>')
    A(f'<script>window.LANG={json.dumps(lang)};</script>')
    A(f'<script src="{pre}transcript.js"></script>')
    A(f'<script src="{pre}app.js"></script>')
    A(f'<script src="{pre}theme.js" defer></script>')
    A('</body></html>')
    return "\n".join(out)


if __name__ == "__main__":
    for lang in LANGS:
        p = os.path.join(BASE, "index.html") if lang == "ko" else os.path.join(BASE, lang, "index.html")
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w", encoding="utf-8").write(page(lang))
        print("wrote", p)
