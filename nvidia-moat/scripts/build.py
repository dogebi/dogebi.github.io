# -*- coding: utf-8 -*-
"""Build the 4-locale nvidia-moat teardown site. All visuals are inline SVG."""
import html, json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
SITE = HERE.parent
sys.path.insert(0, str(HERE))
from texts import T  # noqa: E402

ESC = html.escape
OWNER = "dogebi"
SLUG = "nvidia-moat"

S = {
"ko": dict(
    card_price="$30,000–40,000", card_label="AI 카드 한 장",
    free="2006 → 2026 무료", devs="11M+ 개발자", devs_note="엔비디아 자체 발표",
    store="APP STORE", store_only="NVIDIA 버전만",
    ds="2026.04.24 DeepSeek V4", att="Attention 注意力", moe="MoE",
    ascend="ASCEND 昇腾", rework="20년 소프트웨어를 다시 깔아야", one="× 1 · 모델 하나",
    tsag="② TSMC 생산", wafer="TSMC 台积电", cowos="CoWoS 선진 패키징", over50="> 50%",
    over50_note="보도 · 2026년 생산능력", queue="대기", amd="AMD", others="기타",
    nvidia="NVIDIA", orders="③ ORDERS 주문", quarter="2026.08–10 한 분기",
    rev="$107.6B", rev_note="데이터센터 매출", yoy="+110%", yoy_note="전년 동기 대비",
    share="AI 카드 점유율 70~80% 이상", share_note="기관마다 추정 다름",
    loop_h="세 관문이 서로 잠근다", loop_arrow="카드가 더 팔릴수록 세 관문이 굳어진다",
    china="CHINA 中国", cn_share="55% → 34%", cn_note="IDC 출하량 · 2026 상반기",
    hw="화웨이 28%", domestic="국산 카드", d1="昇腾", d2="海光", d3="摩尔线程", road="20년에 걸쳐 깔린 길",
    top_badge="① CUDA 소프트웨어",
),
"en": dict(
    card_price="$30,000–40,000", card_label="one AI card",
    free="2006 → 2026 free", devs="11M+ developers", devs_note="NVIDIA's own figure",
    store="APP STORE", store_only="NVIDIA builds only",
    ds="2026-04-24 DeepSeek V4", att="Attention", moe="MoE",
    ascend="ASCEND 昇腾", rework="20 years of software re-laid", one="× 1 · a single model",
    tsag="② TSMC production", wafer="TSMC 台积电", cowos="CoWoS advanced packaging", over50="> 50%",
    over50_note="reported · 2026 capacity", queue="queue", amd="AMD", others="others",
    nvidia="NVIDIA", orders="③ ORDERS", quarter="2026-08–10, one quarter",
    rev="$107.6B", rev_note="data-center revenue", yoy="+110%", yoy_note="year on year",
    share="AI card share 70–80%+", share_note="estimates differ by analyst",
    loop_h="the three gates lock each other", loop_arrow="the more cards sell, the tighter all three",
    china="CHINA 中国", cn_share="55% → 34%", cn_note="IDC shipments · H1 2026",
    hw="Huawei 28%", domestic="domestic cards", d1="昇腾", d2="海光", d3="摩尔线程", road="a road laid over twenty years",
    top_badge="① CUDA software",
),
"zh": dict(
    card_price="$30,000–40,000", card_label="一张 AI 卡",
    free="2006 → 2026 免费", devs="11M+ 开发者", devs_note="英伟达自报",
    store="APP STORE 应用商店", store_only="只出 NVIDIA 版",
    ds="2026.04.24 DeepSeek V4", att="Attention 注意力", moe="MoE",
    ascend="ASCEND 昇腾", rework="20年的软件 都要重铺", one="× 1 一个模型",
    tsag="② TSMC 生产", wafer="TSMC 台积电", cowos="CoWoS 先进封装", over50="> 50%",
    over50_note="据报道 · 2026年产能", queue="排队", amd="AMD", others="其他",
    nvidia="NVIDIA", orders="③ ORDERS 订单", quarter="2026.08–10 一个季度",
    rev="$107.6B", rev_note="数据中心收入", yoy="+110%", yoy_note="比去年同期",
    share="AI 卡份额 七八成以上", share_note="各家估计不一",
    loop_h="三道关互相锁死", loop_arrow="英伟达的卡卖得越多，三道关越紧",
    china="CHINA 中国", cn_share="55% → 34%", cn_note="IDC 出货量 · 2026上半年",
    hw="华为 28%", domestic="国产卡", d1="昇腾", d2="海光", d3="摩尔线程", road="二十年铺好的路",
    top_badge="① CUDA 软件",
),
"ja": dict(
    card_price="$30,000–40,000", card_label="AIカード1枚",
    free="2006 → 2026 無料", devs="11M+ 開発者", devs_note="NVIDIA自己発表",
    store="APP STORE", store_only="NVIDIA版のみ",
    ds="2026.04.24 DeepSeek V4", att="Attention", moe="MoE",
    ascend="ASCEND 昇騰", rework="20年のソフトを敷き直す", one="× 1 · モデル1つ",
    tsag="② TSMC 生産", wafer="TSMC 台積電", cowos="CoWoS 先進パッケージ", over50="> 50%",
    over50_note="報道 · 2026年生産能力", queue="待ち", amd="AMD", others="その他",
    nvidia="NVIDIA", orders="③ ORDERS 注文", quarter="2026.08–10 四半期",
    rev="$107.6B", rev_note="データセンター売上", yoy="+110%", yoy_note="前年同期比",
    share="AIカードシェア 7〜8割超", share_note="機関ごとに推定が違う",
    loop_h="三つの関門が互いを締める", loop_arrow="カードが売れるほど三つの関門が固まる",
    china="CHINA 中国", cn_share="55% → 34%", cn_note="IDC 出荷量 · 2026上期",
    hw="ファーウェイ 28%", domestic="国産カード", d1="昇騰", d2="海光", d3="摩尔线程", road="20年かけて敷いた道",
    top_badge="① CUDA ソフト",
),
}

FONT = 'font-family="system-ui, \'Noto Sans KR\', \'Noto Sans CJK JP\', \'Noto Sans CJK SC\', sans-serif"'


def T_(x):
    return ESC(str(x))


def svg_open(w, h, aria):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{T_(aria)}" '
            f'xmlns="http://www.w3.org/2000/svg" {FONT}>')


def chip(x, y, w, h, label, accent=False, sub=None):
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="var(--paper-2)" '
         f'stroke="{"var(--accent)" if accent else "var(--rule)"}" stroke-width="2"/>')
    # pins
    for i in range(6):
        px = x + 14 + i * (w - 28) / 5
        s += f'<line x1="{px:.1f}" y1="{y-6}" x2="{px:.1f}" y2="{y}" stroke="var(--ink-3)" stroke-width="2"/>'
        s += f'<line x1="{px:.1f}" y1="{y+h}" x2="{px:.1f}" y2="{y+h+6}" stroke="var(--ink-3)" stroke-width="2"/>'
    s += f'<text x="{x+w/2}" y="{y+h/2 + (0 if not sub else -4)}" text-anchor="middle" font-size="{max(12, min(19, h/3.2)):.0f}" font-weight="700" fill="var(--ink)">{T_(label)}</text>'
    if sub:
        s += f'<text x="{x+w/2}" y="{y+h/2+16}" text-anchor="middle" font-size="11.5" fill="var(--ink-3)">{T_(sub)}</text>'
    return s


def badge(x, y, w, h, text, strong=False):
    fill = "var(--accent)" if strong else "var(--card)"
    col = "var(--paper)" if strong else "var(--ink-2)"
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{fill}" stroke="var(--rule)"/>'
            f'<text x="{x+w/2}" y="{y+h/2+5}" text-anchor="middle" font-size="13" font-weight="650" fill="{col}">{T_(text)}</text>')


def pcb_grid(w, h, step=28):
    st = max(step, 28)
    return ('<defs><pattern id="pdots" width="' + str(st) + '" height="' + str(st) + '" patternUnits="userSpaceOnUse">'
            '<circle cx="14" cy="14" r="1.6" fill="var(--rule)" opacity=".55"/></pattern></defs>'
            f'<rect width="{w}" height="{h}" fill="url(#pdots)"/>')


def price_svg(lg):
    L = S[lg]
    g = [svg_open(960, 340, L["card_price"])]
    g.append(pcb_grid(960, 340))
    g.append(chip(360, 40, 240, 150, "NVIDIA"))
    g.append(badge(300, 210, 360, 54, L["card_price"], strong=True))
    g.append(f'<text x="480" y="296" text-anchor="middle" font-size="13" fill="var(--ink-3)">{T_(L["card_label"])}</text>')
    g.append(f'<line x1="70" y1="115" x2="300" y2="115" stroke="var(--rule)" stroke-width="2" stroke-dasharray="5 5"/>')
    g.append(f'<text x="70" y="86" font-size="15" font-weight="700" fill="var(--accent)">2006</text>')
    g.append(f'<text x="70" y="66" font-size="12" fill="var(--ink-3)">{T_(L["free"])}</text>')
    g.append(f'<line x1="660" y1="115" x2="890" y2="115" stroke="var(--rule)" stroke-width="2" stroke-dasharray="5 5"/>')
    g.append(f'<text x="890" y="86" text-anchor="end" font-size="15" font-weight="700" fill="var(--accent)">2026</text>')
    g.append("</svg>")
    return "".join(g)


def cuda_svg(lg):
    L = S[lg]
    g = [svg_open(960, 400, L["top_badge"])]
    g.append(pcb_grid(960, 400, 30))
    g.append(badge(30, 26, 250, 40, L["top_badge"]))
    g.append(chip(660, 90, 240, 180, "CUDA", accent=True))
    for i in range(6):
        y = 120 + i * 28
        g.append(f'<line x1="90" y1="{y}" x2="660" y2="{y}" stroke="var(--rule)" stroke-width="2"/>')
    g.append(badge(30, 88, 230, 44, L["free"]))
    g.append(badge(30, 146, 300, 44, L["devs"] + " · " + L["devs_note"]))
    g.append(badge(30, 204, 250, 44, L["store"]))
    g.append(badge(300, 204, 230, 44, L["store_only"], strong=True))
    g.append(f'<text x="480" y="350" text-anchor="middle" font-size="14" fill="var(--ink-3)">2006 → 2026 · CUDA</text>')
    g.append("</svg>")
    return "".join(g)


def ascend_svg(lg):
    L = S[lg]
    g = [svg_open(960, 420, L["ascend"])]
    g.append(pcb_grid(960, 420, 30))
    g.append(badge(30, 26, 300, 42, L["ds"]))
    g.append(chip(620, 90, 270, 200, L["ascend"], accent=True))
    g.append(badge(360, 120, 220, 46, L["att"]))
    g.append(badge(400, 196, 120, 46, L["moe"]))
    for i in range(4):
        y = 132 + i * 34
        g.append(f'<line x1="120" y1="{y}" x2="620" y2="{y}" stroke="var(--rule)" stroke-width="2" stroke-dasharray="{6 if i>1 else 0} 6"/>')
    g.append(badge(300, 318, 330, 46, L["rework"], strong=True))
    g.append(badge(650, 318, 210, 46, L["one"]))
    g.append(f'<text x="30" y="382" font-size="12.5" fill="var(--ink-3)">2026.04.24 · DeepSeek V4 → 昇腾</text>')
    g.append("</svg>")
    return "".join(g)


def tsmc_svg(lg):
    L = S[lg]
    g = [svg_open(960, 400, L["tsag"])]
    g.append(pcb_grid(960, 400, 30))
    g.append(badge(30, 24, 250, 42, L["tsag"]))
    # wafer
    g.append('<circle cx="170" cy="180" r="86" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="2"/>')
    g.append('<rect x="112" y="122" width="116" height="116" rx="6" fill="var(--card)" stroke="var(--rule)"/>')
    for i in range(1, 4):
        g.append(f'<line x1="{112 + i*29}" y1="122" x2="{112 + i*29}" y2="238" stroke="var(--rule)"/>')
        g.append(f'<line x1="112" y1="{122 + i*29}" x2="228" y2="{122 + i*29}" stroke="var(--rule)"/>')
    g.append(f'<text x="170" y="292" text-anchor="middle" font-size="15" font-weight="700" fill="var(--ink-2)">{T_(L["wafer"])}</text>')
    g.append(badge(80, 312, 260, 40, L["cowos"]))
    # path to nvidia
    g.append('<line x1="256" y1="180" x2="640" y2="180" stroke="var(--accent)" stroke-width="4"/>')
    g.append('<polygon points="640,170 660,180 640,190" fill="var(--accent)"/>')
    g.append(chip(660, 110, 260, 140, L["nvidia"], accent=True))
    g.append(badge(360, 100, 270, 44, L["over50"] + " " + L["over50_note"], strong=True))
    g.append(badge(300, 250, 130, 38, L["amd"]))
    g.append(badge(300, 300, 130, 38, L["others"]))
    g.append(f'<text x="300" y="230" font-size="12" fill="var(--ink-3)">{T_(L["queue"])} →</text>')
    g.append("</svg>")
    return "".join(g)


def orders_svg(lg):
    L = S[lg]
    g = [svg_open(960, 400, L["orders"])]
    g.append(pcb_grid(960, 400, 30))
    g.append(badge(30, 24, 250, 42, L["orders"]))
    g.append(badge(30, 78, 320, 40, L["quarter"]))
    g.append(badge(380, 26, 520, 44, L["share"] + " · " + L["share_note"]))
    g.append(chip(690, 130, 230, 160, "NVIDIA", accent=True))
    for i in range(5):
        y = 160 + i * 30
        g.append(f'<line x1="60" y1="{y}" x2="690" y2="{y}" stroke="var(--rule)" stroke-width="2"/>')
    g.append(badge(50, 290, 300, 62, L["rev"], strong=True))
    g.append(f'<text x="200" y="374" text-anchor="middle" font-size="12.5" fill="var(--ink-3)">{T_(L["rev_note"])}</text>')
    g.append(badge(420, 290, 200, 62, L["yoy"], strong=True))
    g.append(f'<text x="520" y="374" text-anchor="middle" font-size="12.5" fill="var(--ink-3)">{T_(L["yoy_note"])}</text>')
    g.append("</svg>")
    return "".join(g)


def loop_svg(lg):
    L = S[lg]
    g = [svg_open(960, 300, L["loop_h"])]
    g.append(f'<text x="480" y="46" text-anchor="middle" font-size="18" font-weight="700" fill="var(--ink)">{T_(L["loop_h"])}</text>')
    xs = [130, 480, 830]
    for i, k in enumerate(["s6_l1", "s6_l2", "s6_l3"]):
        g.append(f'<rect x="{xs[i]-110}" y="110" width="220" height="70" rx="35" fill="var(--card)" stroke="var(--accent)" stroke-width="2"/>')
        g.append(f'<text x="{xs[i]}" y="152" text-anchor="middle" font-size="17" font-weight="700" fill="var(--ink)">{T_(T[lg][k])}</text>')
    g.append('<line x1="240" y1="145" x2="370" y2="145" stroke="var(--accent)" stroke-width="3"/>')
    g.append('<polygon points="370,137 386,145 370,153" fill="var(--accent)"/>')
    g.append('<line x1="590" y1="145" x2="720" y2="145" stroke="var(--accent)" stroke-width="3"/>')
    g.append('<polygon points="720,137 736,145 720,153" fill="var(--accent)"/>')
    g.append('<path d="M830 180 Q830 250 480 250 Q130 250 130 180" fill="none" stroke="var(--rule)" stroke-width="3" stroke-dasharray="6 6"/>')
    g.append('<polygon points="122,182 130,166 138,182" fill="var(--rule)"/>')
    g.append(f'<text x="480" y="284" text-anchor="middle" font-size="14" fill="var(--ink-3)">{T_(L["loop_arrow"])}</text>')
    g.append("</svg>")
    return "".join(g)


def china_svg(lg):
    L = S[lg]
    g = [svg_open(960, 380, L["china"])]
    g.append(pcb_grid(960, 380, 30))
    g.append(badge(30, 22, 250, 40, L["china"]))
    # bar 55 -> 34
    g.append(f'<text x="50" y="112" font-size="14" fill="var(--ink-3)">NVIDIA</text>')
    g.append('<rect x="170" y="92" width="700" height="26" rx="5" fill="var(--track)"/>')
    g.append('<rect x="170" y="92" width="385" height="26" rx="5" fill="var(--ink-3)" opacity=".55"/>')
    g.append('<rect x="170" y="92" width="238" height="26" rx="5" fill="var(--accent)"/>')
    g.append(f'<text x="556" y="84" font-size="14" fill="var(--ink-3)">55%</text>')
    g.append(f'<text x="408" y="84" font-size="14" font-weight="700" fill="var(--accent)">34%</text>')
    g.append(f'<text x="866" y="146" text-anchor="end" font-size="12" fill="var(--ink-3)">{T_(L["cn_note"])}</text>')
    # huawei bar
    g.append(f'<text x="50" y="192" font-size="14" fill="var(--ink-3)">{T_(L["hw"])}</text>')
    g.append('<rect x="170" y="172" width="700" height="26" rx="5" fill="var(--track)"/>')
    g.append('<rect x="170" y="172" width="196" height="26" rx="5" fill="var(--accent-2)"/>')
    g.append(f'<text x="376" y="192" font-size="14" font-weight="700" fill="var(--accent-2)">28%</text>')
    # domestic chips
    g.append(f'<text x="50" y="252" font-size="13" fill="var(--ink-3)">{T_(L["domestic"])}</text>')
    for i, k in enumerate(["d1", "d2", "d3"]):
        g.append(badge(170 + i * 190, 224, 170, 44, L[k]))
    g.append(badge(170, 300, 420, 46, L["road"], strong=True))
    g.append(f'<text x="850" y="330" text-anchor="end" font-size="12.5" fill="var(--ink-3)">{T_(L["cn_share"])}</text>')
    g.append("</svg>")
    return "".join(g)


def fig(svg, cap):
    return f'<div class="chartwrap">{svg}<p class="chartcap">{cap}</p></div>'


def section(sid, num, title, body, toc, toc_label):
    toc.append((sid, toc_label))
    return (f'<section id="{sid}"><h2><span class="num">{num}</span>{title}</h2>\n{body}\n</section>\n')


def build(lang, verdict, ocr_paras):
    L = T[lang]
    toc, secs, n = [], [], 0

    def add(sid, key_t, body):
        nonlocal n
        n += 1
        toc.append((sid, L[key_t]))
        secs.append(section(sid, f"{n:02d}", L[key_t], body, toc, L[key_t]))

    body = f'<p>{L["s1_p"]}</p><div class="kpis">' + "".join(
        f'<div class="kpi"><span class="v">{v}</span><span class="k">{k}</span></div>' for v, k in L["s1_k"]) + "</div>"
    body += f'<p class="small">{L["s1_note"]}</p>'
    add("s1", "s1_t", body)

    add("s2", "s2_t", f'<p>{L["s2_p1"]}</p><p>{L["s2_p2"]}</p>' + fig(price_svg(lang), L["s2_cap"]))
    add("s3", "s3_t", f'<p>{L["s3_p1"]}</p>' + fig(cuda_svg(lang), L["s3_cap"]) + f'<p>{L["s3_p2"]}</p>' + fig(ascend_svg(lang), L["s3_cap2"]))
    add("s4", "s4_t", f'<p>{L["s4_p1"]}</p><p>{L["s4_p2"]}</p>' + fig(tsmc_svg(lang), L["s4_cap"]))
    add("s5", "s5_t", f'<p>{L["s5_p1"]}</p>' + fig(orders_svg(lang), L["s5_cap"]) + f'<p>{L["s5_p2"]}</p>')
    add("s6", "s6_t", f'<p>{L["s6_p1"]}</p>' + fig(loop_svg(lang), L["s6_cap"]))
    add("s7", "s7_t", f'<p>{L["s7_p1"]}</p>' + fig(china_svg(lang), L["s7_cap"]) + f'<p>{L["s7_p2"]}</p><p class="small">{L["s7_cap2"]}</p>')

    src = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{ESC(name)}</a> — <code>{ESC(u)}</code></li>' for name, u in L["s8_src"])
    body = '<ul class="caveats">' + "".join(f"<li>{x}</li>" for x in L["s8_list"]) + \
           f'</ul><h3>{L["s8_src_title"]}</h3><ul class="sourcelist">{src}</ul>'
    add("s8", "s8_t", body)

    rows = "".join(f'<tr><td>{ESC(a)}</td><td>{ESC(b)}</td><td class="num">{ESC(c)}</td></tr>' for a, b, c in L["s9_rows"])
    table = ('<div class="tablewrap"><table><thead><tr>' + "".join(f"<th>{ESC(h)}</th>" for h in L["s9_th"]) + f"</tr></thead><tbody>{rows}</tbody></table></div>")
    body = f'<p>{L["s9_p"]}</p>{table}<p class="note"><b>{L["s9_verdict_l"]}</b> — {ESC(verdict)}</p><p class="small">{L["s9_cap"]}</p>'
    add("s9", "s9_t", body)

    tp = "".join(f"<p>{ESC(p)}</p>" for p in ocr_paras)
    body = f'<p class="small">{L["s10_p"]}</p><details class="script"><summary>{L["s10_sum"]}</summary><div id="scriptBody">{tp}</div></details>'
    add("s10", "s10_t", body)

    tochtml = f'<div class="toc-title">{ESC(L["toc_title"])}</div>' + "".join(f'<a href="#{sid}">{ESC(lbl)}</a>' for sid, lbl in toc)

    page = f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{ESC(L['h1a'])} {ESC(L['h1em'])} — NVIDIA moat teardown</title>
<meta name="description" content="{ESC(L['lede'][:150])}">
<meta name="theme-color" content="#ebf0ed" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#111b22" media="(prefers-color-scheme: dark)">
<script>(function(){{try{{var r=document.documentElement;var s=localStorage.getItem('theme');if(s==='light'||s==='dark'){{r.dataset.theme=s;return;}}var o=!!(window.matchMedia&&window.matchMedia('(prefers-color-scheme: dark)').matches);r.dataset.theme=o?'dark':'light';}}catch(e){{}}}})();</script>
<link rel="stylesheet" href="{{PRE}}styles.css">
<link rel="alternate" hreflang="ko" href="https://{OWNER}.github.io/{SLUG}/">
<link rel="alternate" hreflang="en" href="https://{OWNER}.github.io/{SLUG}/en/">
<link rel="alternate" hreflang="zh" href="https://{OWNER}.github.io/{SLUG}/zh/">
<link rel="alternate" hreflang="ja" href="https://{OWNER}.github.io/{SLUG}/ja/">
<link rel="alternate" hreflang="x-default" href="https://{OWNER}.github.io/{SLUG}/">
</head>
<body>
<div class="topbar">
  <div class="wrap">
    <span>{ESC(L['kicker'])} / {ESC(L['top_date'])}</span>
    <span class="right">
      <button class="themebtn" type="button" data-theme-toggle aria-label="Toggle dark mode"><span class="moon" aria-hidden="true"></span><span class="sun" aria-hidden="true"></span></button>
      <span class="langs">{langs(lang)}</span>
    </span>
  </div>
</div>
<header class="wrap">
  <div class="hero">
    <div>
      <p class="kicker">{ESC(L['kicker'])}</p>
      <h1>{ESC(L['h1a'])}<br>{ESC(L['h1b'])} <em>{ESC(L['h1em'])}</em></h1>
      <p class="lede">{ESC(L['lede'])}</p>
    </div>
    <dl class="hero-meta">
      <dt>{ESC(L['meta_l1'])}</dt><dd>{L['meta_v1']}</dd>
      <dt>{ESC(L['meta_l2'])}</dt><dd>{ESC(L['meta_v2'])}</dd>
      <dt>{ESC(L['meta_l3'])}</dt><dd>{ESC(L['meta_v3'])}</dd>
    </dl>
  </div>
</header>
<div class="wrap">
<div class="shell">
<aside class="toc">
{tochtml}
</aside>
<main>
{''.join(secs)}
</main>
</div>
</div>
<footer>
  <div class="wrap">
    <span>{ESC(L['footer_l'])}</span>
    <span>{ESC(L['footer_r'])}</span>
  </div>
</footer>
<script src="{{PRE}}theme.js" defer></script>
</body>
</html>
"""
    return page


def langs(cur):
    if cur == "ko":
        mapping = [("ko", ""), ("en", "en/"), ("zh", "zh/"), ("ja", "ja/")]
    else:
        mapping = [(l, "../" if l == "ko" else f"../{l}/") for l in ["ko", "en", "zh", "ja"]]
    labels = {"ko": "KO", "en": "EN", "zh": "中文", "ja": "日本語"}
    return "".join(f'<a{" class=\"on\"" if l == cur else ""} href="{href}">{labels[l]}</a>' for l, href in mapping)


VERDICT = {
    "ko": "실사 77% · AI 20% · 3D 3% — 신뢰도 0.54 (자동 분류, PCB 애니메이션에는 부적합한 추정)",
    "en": "live action 77% · AI 20% · 3D 3% — confidence 0.54 (automatic estimate, unreliable for a PCB animation)",
    "zh": "实拍 77% · AI 20% · 3D 3% —— 置信度 0.54（自动估计，对 PCB 动画不可靠）",
    "ja": "実写 77% · AI 20% · 3D 3% — 信頼度 0.54（自動推定、PCBアニメーションには不適）",
}


def load_ocr():
    pj = SITE / "scripts" / "ocr_paras.json"
    if pj.exists():
        try:
            return json.loads(pj.read_text(encoding="utf-8"))
        except Exception:
            pass
    return ["(OCR 없음)"]


def main():
    paras = load_ocr()
    for lang, pre, sub in [("ko", "", ""), ("en", "../", "en/"), ("zh", "../", "zh/"), ("ja", "../", "ja/")]:
        htmltxt = build(lang, VERDICT[lang], paras).replace("{PRE}", pre)
        target = SITE / sub / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(htmltxt, encoding="utf-8")
        print("wrote", target, len(htmltxt))


if __name__ == "__main__":
    main()
