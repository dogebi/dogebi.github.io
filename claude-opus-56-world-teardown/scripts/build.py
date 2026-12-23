#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""4-locale teardown site — Claude Opus 5.6 (YouTube n_2uHb6A8XE, 코드깎는노인).
All visuals are inline SVG redrawn from the video; no video frames or photos ship."""
import json, os, html, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import T

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "claude-opus-56-world-teardown"
OWNER = "dogebi"
LANGS = ("ko", "en", "zh", "ja")
LABEL = {"ko": "KO", "en": "EN", "zh": "中文", "ja": "日本語"}


def esc(s):
    return html.escape(str(s), quote=True)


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


def t(x, y, s, size=12.5, fill="var(--ink-3)", anchor="start", weight="400"):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}">{esc(s)}</text>')


def tf(x, y, s, maxw, fs=12, fill="var(--ink-3)", lh=None, weight="400"):
    lines = wrap(s, maxw, fs)
    lh = lh or (fs + 5)
    return "".join(f'<text x="{x}" y="{y + i * lh:.1f}" font-size="{fs}" font-weight="{weight}" '
                   f'fill="{fill}">{esc(ln)}</text>' for i, ln in enumerate(lines))


def svgwrap(vb, body, aria):
    return (f'<svg viewBox="0 0 {vb[0]} {vb[1]}" role="img" aria-label="{esc(aria)}" '
            f'xmlns="http://www.w3.org/2000/svg" font-family="system-ui,-apple-system,Segoe UI,'
            f'Noto Sans CJK KR,Noto Sans CJK SC,Noto Sans CJK JP,sans-serif">{body}</svg>')


# ---------------- diagrams ----------------
def svg_timeline(L):
    d = L["d_tl"]
    b = [t(20, 26, d["title"], 14.5, "var(--ink)", weight="700")]
    y0 = 70
    n = len(d["items"])
    pad = 60
    step = (940 - 2 * pad) / max(n - 1, 1)
    b.append(f'<line x1="{pad}" y1="{y0}" x2="{pad + step * (n - 1)}" y2="{y0}" stroke="var(--rule)" stroke-width="2"/>')
    for i, (date, label) in enumerate(d["items"]):
        x = pad + i * step
        hi = i == n - 1
        col = "var(--accent)" if hi else "var(--accent-2)"
        b.append(f'<circle cx="{x:.1f}" cy="{y0}" r="7" fill="{col}"/>')
        b.append(t(x, y0 - 16, date, 11.5, "var(--ink)", anchor="middle", weight="700"))
        lx = min(max(x - (step - 12) / 2, 12), 940 - (step - 12) - 12)
        b.append(tf(lx, y0 + 30, label, step - 12, 11, "var(--ink-3)") if i % 2 == 0
                 else tf(lx, y0 + 78, label, step - 12, 11, "var(--ink-3)"))
        b.append(f'<line x1="{x:.1f}" y1="{y0 + 6}" x2="{x:.1f}" y2="{y0 + (20 if i % 2 == 0 else 68)}" stroke="{col}" stroke-width="1"/>')
    return svgwrap((940, 196), "".join(b), L["cap_tl"])


def svg_blocked(L):
    d = L["d_bl"]
    b = [t(20, 26, d["title"], 14.5, "var(--ink)", weight="700")]
    for i, (name, why) in enumerate(d["cards"]):
        x = 20 + i * 230
        b.append(f'<rect x="{x}" y="44" width="216" height="150" rx="9" fill="var(--paper-2)" stroke="var(--accent-2)" stroke-width="1.4"/>')
        b.append(t(x + 14, 72, f"{i + 1}", 13, "var(--accent-2)", weight="700"))
        b.append(tf(x + 14, 96, name, 188, 15, "var(--ink)", weight="700"))
        b.append(tf(x + 14, 128, why, 188, 11, "var(--ink-3)"))
    return svgwrap((940, 210), "".join(b), L["cap_bl"])


def svg_bench(L):
    d = L["d_bn"]
    b = [t(20, 26, d["title"], 14.5, "var(--ink)", weight="700")]
    rows = d["rows"]
    y = 52
    L0, W = 190, 480
    mx = 100
    for name, base, final, note, col in rows:
        b.append(t(20, y + 16, name, 13, "var(--ink)", weight="700"))
        b.append(f'<rect x="{L0}" y="{y + 4}" width="{W}" height="12" rx="6" fill="var(--track)"/>')
        b.append(f'<rect x="{L0}" y="{y + 4}" width="{W * base / mx:.1f}" height="12" rx="6" fill="var(--ink-3)" opacity=".5"/>')
        b.append(t(L0 + W + 10, y + 15, base, 12, "var(--ink-3)"))
        b.append(f'<rect x="{L0}" y="{y + 24}" width="{W}" height="12" rx="6" fill="var(--track)"/>')
        b.append(f'<rect x="{L0}" y="{y + 24}" width="{W * final / mx:.1f}" height="12" rx="6" fill="{col}"/>')
        b.append(t(L0 + W + 10, y + 35, final, 12, col, weight="700"))
        b.append(t(920, y + 30, note, 11.5, "var(--ink-3)", anchor="end"))
        y += 62
    b.append(t(20, y + 12, d["foot"], 12.5, "var(--ink-3)"))
    return svgwrap((940, y + 32), "".join(b), L["cap_bn"])


def svg_watch(L):
    d = L["d_wt"]
    b = [t(20, 26, d["title"], 14.5, "var(--ink)", weight="700")]
    rows = [("Opus 5.6", 12, 16, "var(--accent)"), ("Opus 5.5", 25, 40, "var(--ink-3)")]
    y = 52
    W = 620
    mx = 44
    for name, lo, hi, col in rows:
        b.append(t(20, y + 16, name, 13.5, "var(--ink)", weight="700"))
        b.append(f'<rect x="150" y="{y + 4}" width="{W}" height="16" rx="6" fill="var(--track)"/>')
        b.append(f'<rect x="{150 + W * lo / mx:.1f}" y="{y + 4}" width="{W * (hi - lo) / mx:.1f}" height="16" rx="6" fill="{col}"/>')
        b.append(t(780, y + 17, f"{lo}–{hi} min", 12.5, col, weight="700"))
        y += 42
    b.append(t(20, y + 22, d["foot"], 12.5, "var(--ink)").replace("<text", "<text"))
    return svgwrap((940, y + 44), "".join(b), L["cap_wt"])


def svg_race(L):
    d = L["d_rc"]
    b = [t(20, 26, d["title"], 14.5, "var(--ink)", weight="700")]
    rows = d["rows"]          # (name, first_min, extra_min, label, color)
    y = 50
    mx = 140
    W = 560
    for name, first, extra, label, col in rows:
        b.append(t(20, y + 18, name, 13, "var(--ink)", weight="700"))
        b.append(f'<rect x="200" y="{y + 4}" width="{W}" height="18" rx="6" fill="var(--track)"/>')
        b.append(f'<rect x="200" y="{y + 4}" width="{W * first / mx:.1f}" height="18" rx="6" fill="{col}"/>')
        if extra:
            x2 = 200 + W * first / mx
            b.append(f'<rect x="{x2:.1f}" y="{y + 4}" width="{W * extra / mx:.1f}" height="18" rx="6" fill="{col}" opacity=".35"/>')
        b.append(t(780, y + 18, label, 12, "var(--ink-2)", weight="700"))
        y += 40
    b.append(t(200, y + 12, "+", 11, "var(--ink-3)"))
    b.append(t(214, y + 12, d["legend"], 11.5, "var(--ink-3)"))
    return svgwrap((940, y + 30), "".join(b), L["cap_rc"])


DIAG = {"tl": (svg_timeline, "cap_tl"), "bl": (svg_blocked, "cap_bl"), "bn": (svg_bench, "cap_bn"),
        "wt": (svg_watch, "cap_wt"), "rc": (svg_race, "cap_rc")}

DIAG_TEXT = {
 "ko": {
  "d_tl": {"title": "발표 전후 일정", "items": [
      ("12/11", "OpenAI, GPT 6.3 Astra 발표"),
      ("12/18", "샘 맥캔들리 글: 새 LLM 연구는 돕지 않겠다"),
      ("12/19", "MIT+NoClaude 라이선스 등장"),
      ("12/20", "OpenAI, 보안 모델 등 새 모델 발표"),
      ("12/21", "Claude Opus 5.6 출시"),
      ("01/04", "9시까지 한도 2배 행사 종료")]},
  "d_bl": {"title": "막은 네 분야", "cards": [
      ("생물학", "생화학 무기 지식. 가드 제거 시 우려 수준의 평가"),
      ("해킹", "약점 찾기는 방어자에게도 공격자에게도 유용"),
      ("암호·정수론", "최근 몇 달 AI로 암호 일부의 약점이 발견됨"),
      ("사전학습 연구", "안전장치 없는 모델, 통제 속도, 중국 추격")]},
  "d_bn": {"title": "영상에 나온 점수", "rows": [
      ("FrontierCode", 47, 58, "47 → 58", "var(--accent)"),
      ("RoboDojo", 39, 82, "39 → 82", "var(--accent)"),
      ("직소 144조각", 0, 100, "0/5 → 5/5", "var(--accent)"),
      ("정직성(낮을수록 좋음)", 17, 3, "17 → 3", "var(--accent-2)")],
      "foot": "회색이 이전 모델(Opus 5.5), 색이 Opus 5.6. 정직성은 값이 작을수록 좋다."},
  "d_wt": {"title": "시계 실험: 같은 작업에 걸린 시간", "foot": "세 번씩 여섯 번 모두 정확. 5.6이 써낸 코드·글의 양은 5.5의 절반 정도."},
  "d_rc": {"title": "펠리컨 자전거: 같은 문장을 받은 네 모델",
      "rows": [("GPT 6.3 Astra", 18, 0, "18분 · 8초 영상", "var(--ink-3)"),
               ("Gemini Neo", 22, 0, "22분 · 영상", "var(--ink-3)"),
               ("Opus 5.6", 44, 49, "44 + 49분", "var(--accent)"),
               ("Opus 5.5", 50, 77, "50 + 77분", "var(--accent-2)")],
      "legend": "색 구간은 8초 영상으로 다시 시킨 추가 시간"},
 },
 "en": {
  "d_tl": {"title": "Timeline around the launch", "items": [
      ("12/11", "OpenAI ships GPT 6.3 Astra"),
      ("12/18", "McCandlish post: no help for new LLM research"),
      ("12/19", "MIT+NoClaude licence appears"),
      ("12/20", "OpenAI ships new models, one for security"),
      ("12/21", "Claude Opus 5.6 ships"),
      ("01/04", "Double-limit offer ends at 09:00 KST")]},
  "d_bl": {"title": "Four blocked areas", "cards": [
      ("Biology", "Bioweapon expertise; concern level with the guard off"),
      ("Hacking", "Finding weaknesses helps attackers as much as defenders"),
      ("Cryptography", "Weaknesses in some crypto found with AI in recent months"),
      ("Pretraining", "Unsafe models, pace of control, China's catch-up")]},
  "d_bn": {"title": "Scores shown in the video", "rows": [
      ("FrontierCode", 47, 58, "47 → 58", "var(--accent)"),
      ("RoboDojo", 39, 82, "39 → 82", "var(--accent)"),
      ("Jigsaw, 144 pieces", 0, 100, "0/5 → 5/5", "var(--accent)"),
      ("Honesty (lower is better)", 17, 3, "17 → 3", "var(--accent-2)")],
      "foot": "Grey is the previous model, colour is Opus 5.6. The honesty figure is better when smaller."},
  "d_wt": {"title": "Watch experiment: time on the same task", "foot": "All six runs accurate. Opus 5.6 wrote about half the code and text 5.5 did."},
  "d_rc": {"title": "Pelican bicycle: four models, one prompt",
      "rows": [("GPT 6.3 Astra", 18, 0, "18 min · 8 s video", "var(--ink-3)"),
               ("Gemini Neo", 22, 0, "22 min · video", "var(--ink-3)"),
               ("Opus 5.6", 44, 49, "44 + 49 min", "var(--accent)"),
               ("Opus 5.5", 50, 77, "50 + 77 min", "var(--accent-2)")],
      "legend": "Shaded segment: the extra run requested for an 8-second video"},
 },
 "zh": {
  "d_tl": {"title": "发布前后的时间线", "items": [
      ("12/11", "OpenAI 发布 GPT 6.3 Astra"),
      ("12/18", "McCandlish 发文：不帮助新的大模型研究"),
      ("12/19", "MIT+NoClaude 许可出现"),
      ("12/20", "OpenAI 发布含安全模型的新模型"),
      ("12/21", "Claude Opus 5.6 发布"),
      ("01/04", "双倍额度活动 9 点结束")]},
  "d_bl": {"title": "封锁的四个领域", "cards": [
      ("生物学", "生化武器知识；关闭防护后达到令人担忧的水平"),
      ("黑客", "找漏洞对防御方与攻击方同样有用"),
      ("密码·数论", "近几个月已用 AI 发现部分密码的弱点"),
      ("预训练研究", "无防护的模型、可控速度、中国追赶")]},
  "d_bn": {"title": "视频里给出的分数", "rows": [
      ("FrontierCode", 47, 58, "47 → 58", "var(--accent)"),
      ("RoboDojo", 39, 82, "39 → 82", "var(--accent)"),
      ("144 片拼图", 0, 100, "0/5 → 5/5", "var(--accent)"),
      ("诚实性（越低越好）", 17, 3, "17 → 3", "var(--accent-2)")],
      "foot": "灰色为上一代模型，彩色为 Opus 5.6。诚实性数值越小越好。"},
  "d_wt": {"title": "手表实验：同一任务的耗时", "foot": "六次全部准确。5.6 写下的代码与文字约为 5.5 的一半。"},
  "d_rc": {"title": "鹈鹕自行车：四个模型同一句话",
      "rows": [("GPT 6.3 Astra", 18, 0, "18 分 · 8 秒视频", "var(--ink-3)"),
               ("Gemini Neo", 22, 0, "22 分 · 视频", "var(--ink-3)"),
               ("Opus 5.6", 44, 49, "44 + 49 分", "var(--accent)"),
               ("Opus 5.5", 50, 77, "50 + 77 分", "var(--accent-2)")],
      "legend": "浅色段为追加 8 秒视频请求所花时间"},
 },
 "ja": {
  "d_tl": {"title": "公開前後のタイムライン", "items": [
      ("12/11", "OpenAI が GPT 6.3 Astra を公開"),
      ("12/18", "McCandlish 投稿：新 LLM 研究は助けない"),
      ("12/19", "MIT+NoClaude ライセンス登場"),
      ("12/20", "OpenAI がセキュリティ用含む新モデル公開"),
      ("12/21", "Claude Opus 5.6 公開"),
      ("01/04", "上限2倍の施策が 9 時に終了")]},
  "d_bl": {"title": "遮断された4領域", "cards": [
      ("生物学", "生化学兵器の知識。防護を外すと懸念水準の評価"),
      ("ハッキング", "弱点探しは防御側にも攻撃側にも有用"),
      ("暗号・整数論", "最近の数か月で AI が暗号の弱点を一部発見"),
      ("事前学習研究", "防護のないモデル、制御できる速度、中国の追い上げ")]},
  "d_bn": {"title": "動画に出た点数", "rows": [
      ("FrontierCode", 47, 58, "47 → 58", "var(--accent)"),
      ("RoboDojo", 39, 82, "39 → 82", "var(--accent)"),
      ("144片ジグソー", 0, 100, "0/5 → 5/5", "var(--accent)"),
      ("正直さ（低いほど良い）", 17, 3, "17 → 3", "var(--accent-2)")],
      "foot": "灰色が前世代モデル、色が Opus 5.6。正直さは数値が小さいほど良い。"},
  "d_wt": {"title": "時計の実験：同一作業の所要時間", "foot": "6回とも正確。5.6 が書いたコードと文章は 5.5 の約半分。"},
  "d_rc": {"title": "ペリカン自転車：4モデルに同じ一文",
      "rows": [("GPT 6.3 Astra", 18, 0, "18分 · 8秒映像", "var(--ink-3)"),
               ("Gemini Neo", 22, 0, "22分 · 映像", "var(--ink-3)"),
               ("Opus 5.6", 44, 49, "44 + 49分", "var(--accent)"),
               ("Opus 5.5", 50, 77, "50 + 77分", "var(--accent-2)")],
      "legend": "薄い区間は 8 秒映像の追加依頼にかかった時間"},
 },
}


def page(lang):
    L = dict(T[lang])
    L.update(DIAG_TEXT[lang])
    for sk, ck in (("s2","cap_tl"),("s3","cap_bl"),("s4","cap_bn"),("s5","cap_wt"),("s6","cap_rc")):
        L[ck] = L[sk][ck]
    pre = "" if lang == "ko" else "../"
    svg = {}
    for k, (fn, capkey) in DIAG.items():
        svg[k] = fn(L)
        L[capkey] = L[capkey]  # caption is already at top level of the section dict
    out = []
    A = out.append
    A('<!doctype html>')
    A(f'<html lang="{lang}">')
    A('<head><meta charset="utf-8">')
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
        A(f'<link rel="alternate" hreflang="{lc}" href="{base if lc == "ko" else base + lc + "/"}">')
    A(f'<link rel="alternate" hreflang="x-default" href="{base}">')
    A('</head><body>')
    A('<div class="topbar"><div class="wrap">')
    A(f'<span>{esc(L["topbar"])}</span>')
    A('<span class="right"><button class="themebtn" type="button" data-theme-toggle aria-label="Toggle dark mode">'
      '<span class="moon" aria-hidden="true"></span><span class="sun" aria-hidden="true"></span></button>')
    A('<span class="langs">')
    for lc in LANGS:
        if lang == "ko":
            href = "./" if lc == "ko" else f"{lc}/"
        else:
            href = "../" if lc == "ko" else ("./" if lc == lang else f"../{lc}/")
        A(f'<a{" class=\"on\"" if lc == lang else ""} href="{href}">{LABEL[lc]}</a>')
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
    sec("s1", s["title"], f'<p>{esc(s["p1"])}</p><p>{esc(s["p2"])}</p><div class="kpis">{kpis}</div>'
                         f'<p class="small">{esc(s["small"])}</p>')

    s = L["s2"]
    sec("s2", s["title"], f'<p>{esc(s["p1"])}</p><p>{esc(s["p2"])}</p>'
                          f'<div class="chartwrap">{svg["tl"]}<p class="chartcap">{esc(s["cap_tl"])}</p></div>')

    s = L["s3"]
    sec("s3", s["title"], f'<p>{esc(s["p1"])}</p>'
                          f'<div class="chartwrap">{svg["bl"]}<p class="chartcap">{esc(s["cap_bl"])}</p></div>'
                          f'<p>{esc(s["p2"])}</p><p>{esc(s["p3"])}</p>')

    s = L["s4"]
    sec("s4", s["title"], f'<p>{esc(s["p1"])}</p>'
                          f'<div class="chartwrap">{svg["bn"]}<p class="chartcap">{esc(s["cap_bn"])}</p></div>'
                          f'<p>{esc(s["p2"])}</p>')

    s = L["s5"]
    sec("s5", s["title"], f'<p>{esc(s["p1"])}</p>'
                          f'<div class="chartwrap">{svg["wt"]}<p class="chartcap">{esc(s["cap_wt"])}</p></div>'
                          f'<p>{esc(s["p2"])}</p><p>{esc(s["p3"])}</p>')

    s = L["s6"]
    sec("s6", s["title"], f'<p>{esc(s["p1"])}</p>'
                          f'<div class="chartwrap">{svg["rc"]}<p class="chartcap">{esc(s["cap_rc"])}</p></div>'
                          f'<p>{esc(s["p2"])}</p><p>{esc(s["p3"])}</p>')

    s = L["s7"]
    sec("s7", s["title"], f'<p>{esc(s["p1"])}</p><p>{esc(s["p2"])}</p><p>{esc(s["p3"])}</p>')

    s = L["s8"]
    sec("s8", s["title"], f'<p>{esc(s["p1"])}</p><p>{esc(s["p2"])}</p><p>{esc(s["p3"])}</p>')

    s = L["s9"]
    sec("s9", s["title"], f'<p>{esc(s["p1"])}</p><p>{esc(s["p2"])}</p>')

    s = L["s10"]
    tl = "".join(f'<div class="tl-row"><span class="tl-time">{esc(a)}</span>'
                 f'<span class="tl-title">{esc(b)}</span><span class="tl-desc">{esc(c)}</span></div>'
                 for a, b, c in L["chapters"])
    sec("s10", s["title"], f'<p>{esc(s["p1"])}</p><p>{esc(s["p2"])}</p>'
                           f'<h3>{esc(L["tl_title"])}</h3><div class="timeline">{tl}</div>')

    s = L["s11"]
    ul = "".join(f'<li>{esc(x)}</li>' for x in s["caveats"])
    sec("s11", s["title"], f'<p>{esc(s["p1"])}</p><ul>{ul}</ul><p class="note">{esc(s["note"])}</p>')

    s = L["script"]
    sec("script", s["title"], f'<p>{esc(s["p1"])}</p><details class="script"><summary>{esc(s["summary"])}</summary>'
                               f'<div id="scriptBody"></div></details>')

    A('</main></div></div>')
    A(f'<footer><div class="wrap"><span>{esc(L["footer_l"])}</span><span>{esc(L["footer_r"])}</span></div></footer>')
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
