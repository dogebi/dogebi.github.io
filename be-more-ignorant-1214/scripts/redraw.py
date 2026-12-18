"""Photo-free SVG scene renderer shared by the teardown builders.

Every frame that used to be a cropped still is redrawn as an inline SVG card:
quoted on-screen text, quoted numbers, a simple schematic — never a photo and
never a person. Colours come from the site's CSS tokens so the drawing follows
the light/dark theme.
"""
import html

SANS = "system-ui,'Malgun Gothic',sans-serif"
MONO = "ui-monospace,Consolas,monospace"


def esc(s):
    return html.escape(str(s), quote=True)


def _wrap(x, y, text, size, fill, weight="400", family=None, anchor="start", extra=""):
    fam = family or SANS
    w = f' font-weight="{weight}"' if weight != "400" else ""
    a = f' text-anchor="{anchor}"' if anchor != "start" else ""
    return (f'<text x="{x:.0f}" y="{y:.0f}" font-family="{fam}" font-size="{size}"{w}{a} '
            f'fill="{fill}"{extra}>{esc(text)}</text>')


def scene(spec, aria, W=1080):
    P = spec.get("pad", 44)
    GAP = spec.get("gap", 26)
    CW = W - 2 * P

    def height(it):
        k = it["k"]
        if k == "label":
            return 28
        if k == "h":
            return 54 * len(it.get("lines", [it.get("t", "")]))
        if k == "p":
            return 34 * len(it.get("lines", [it.get("t", "")]))
        if k == "chips":
            return 50
        if k == "quote":
            return 38 * len(it["lines"]) + (32 if it.get("by") else 0) + 30
        if k == "code":
            return 40 + 28 * len(it["lines"]) + 26
        if k == "table":
            return 48 + 40 * len(it["rows"]) + 14
        if k == "bars":
            return 56 * len(it["rows"]) + (30 if it.get("cap") else 0) + 8
        if k == "two":
            h = max(len(it["l"].get("lines", [])), len(it["r"].get("lines", [])))
            return 56 + 30 * h + (26 if it["l"].get("sub") or it["r"].get("sub") else 0) + 28
        if k == "phone":
            return 70 + 38 * len(it.get("lines", [])) + 70
        if k == "panel":
            return 46 + 30 * len(it.get("lines", [])) + 28 + (10 if it.get("head") else 0)
        if k == "sketch":
            return it.get("h", 250)
        if k == "cards3":
            return 200
        if k == "endterm":
            return 150
        return 60

    H = P * 2 + sum(height(i) for i in spec["items"]) + GAP * (len(spec["items"]) - 1)
    if spec.get("H"):
        H = max(H, spec["H"])
    parts = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}" xmlns="http://www.w3.org/2000/svg">',
             f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="10" fill="var(--card)" stroke="var(--rule)" stroke-width="1.2"/>']

    y = P
    for it in spec["items"]:
        k = it["k"]
        if k == "label":
            parts.append(_wrap(P, y + 16, it["t"], 15, "var(--ink-3)", family=MONO))
        elif k == "h":
            for i, ln in enumerate(it.get("lines", [it.get("t", "")])):
                col = it.get("color", "var(--ink)")
                parts.append(_wrap(P, y + 40 + i * 54, ln, it.get("size", 36), col, weight="700"))
        elif k == "p":
            for i, ln in enumerate(it.get("lines", [it.get("t", "")])):
                parts.append(_wrap(P, y + 24 + i * 34, ln, it.get("size", 21), it.get("color", "var(--ink-2)")))
        elif k == "chips":
            x = P
            for i, c in enumerate(it["items"]):
                txt = c if isinstance(c, str) else c.get("t", "")
                col = "var(--accent-2)" if (isinstance(c, dict) and c.get("c") == "2") else it.get("color", "var(--accent)")
                w = 26 + int(len(txt) * (15 if any(ord(ch) > 255 for ch in txt) else 9.2))
                parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="34" rx="17" fill="{col}" opacity="0.16"/>')
                parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="34" rx="17" fill="none" stroke="{col}" stroke-width="1.4"/>')
                parts.append(_wrap(x + 13, y + 22, txt, 15, col, weight="600"))
                x += w + 10
        elif k == "quote":
            parts.append(f'<rect x="{P}" y="{y}" width="5" height="{height(it)-14}" fill="var(--accent)"/>')
            for i, ln in enumerate(it["lines"]):
                parts.append(_wrap(P + 26, y + 30 + i * 38, ln, it.get("size", 24), "var(--ink)", weight="600"))
            if it.get("by"):
                parts.append(_wrap(P + 26, y + 30 + len(it["lines"]) * 38 + 4, it["by"], 16, "var(--ink-3)", family=MONO))
        elif k == "code":
            hh = height(it)
            parts.append(f'<rect x="{P}" y="{y}" width="{CW}" height="{hh}" rx="8" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="1.2"/>')
            if it.get("head"):
                parts.append(f'<rect x="{P}" y="{y}" width="{CW}" height="36" rx="8" fill="var(--thead)"/>')
                parts.append(_wrap(P + 16, y + 24, it["head"], 15, "var(--ink-2)", weight="600"))
            hl = set(it.get("hl", []))
            for i, ln in enumerate(it["lines"]):
                ly = y + 46 + i * 28
                if i in hl:
                    parts.append(f'<rect x="{P+10}" y="{ly-20}" width="{CW-20}" height="27" rx="4" fill="var(--accent)" opacity="0.18"/>')
                parts.append(_wrap(P + 20, ly, ln, 16.5, "var(--ink)", family=MONO))
        elif k == "table":
            hh = height(it)
            cw = it.get("colw") or [CW // len(it["head"])] * len(it["head"])
            parts.append(f'<rect x="{P}" y="{y}" width="{CW}" height="{hh}" rx="8" fill="none" stroke="var(--rule)" stroke-width="1.2"/>')
            parts.append(f'<rect x="{P}" y="{y}" width="{CW}" height="44" fill="var(--thead)"/>')
            x = P
            for j, c in enumerate(it["head"]):
                parts.append(_wrap(x + 12, y + 28, c, 16, "var(--ink-2)", weight="600"))
                x += cw[j]
            for r, row in enumerate(it["rows"]):
                ry = y + 44 + r * 40
                parts.append(f'<line x1="{P}" y1="{ry}" x2="{P+CW}" y2="{ry}" stroke="var(--rule)" stroke-width="1"/>')
                x = P
                for j, c in enumerate(row):
                    wt = "700" if it.get("hlcol") == j else "400"
                    col = "var(--ink)" if j == 0 or it.get("hlcol") == j else "var(--ink-2)"
                    parts.append(_wrap(x + 12, ry + 27, c, 17, col, weight=wt))
                    x += cw[j]
            x = P
            for j in range(len(it["head"]) - 1):
                x += cw[j]
                parts.append(f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y+hh}" stroke="var(--rule)" stroke-width="1"/>')
        elif k == "bars":
            for r, row in enumerate(it["rows"]):
                ry = y + r * 56
                parts.append(_wrap(P, ry + 22, row["l"], 20, "var(--ink)", weight="600"))
                parts.append(_wrap(P + CW, ry + 22, row["v"], 20, row.get("c", "var(--accent)"), weight="700", anchor="end", family=MONO))
                parts.append(f'<rect x="{P}" y="{ry+30}" width="{CW}" height="14" rx="4" fill="var(--track)" opacity="0.55"/>')
                parts.append(f'<rect x="{P}" y="{ry+30}" width="{CW * row["f"]:.0f}" height="14" rx="4" fill="{row.get("c", "var(--accent)")}"/>')
            if it.get("cap"):
                parts.append(_wrap(P, y + len(it["rows"]) * 56 + 22, it["cap"], 15, "var(--ink-3)"))
        elif k == "two":
            hh = height(it) - 18
            half = (CW - 20) / 2
            for j, side in enumerate(("l", "r")):
                sd = it[side]
                col = "var(--accent)" if j == 0 else "var(--accent-2)"
                x = P + j * (half + 20)
                parts.append(f'<rect x="{x:.0f}" y="{y}" width="{half:.0f}" height="{hh}" rx="8" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="1.2"/>')
                parts.append(f'<rect x="{x:.0f}" y="{y}" width="{half:.0f}" height="6" rx="3" fill="{col}"/>')
                parts.append(_wrap(x + 18, y + 42, sd["head"], 24, col, weight="700"))
                off = 42
                if sd.get("sub"):
                    parts.append(_wrap(x + 18, y + 68, sd["sub"], 16, "var(--ink-3)"))
                    off = 68
                for i, ln in enumerate(sd.get("lines", [])):
                    parts.append(_wrap(x + 18, y + off + 26 + i * 30, ln, 17, "var(--ink-2)"))
        elif k == "phone":
            hh = height(it)
            px, pw = W / 2 - 180, 360
            parts.append(f'<rect x="{px:.0f}" y="{y}" width="{pw}" height="{hh}" rx="28" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="2"/>')
            parts.append(_wrap(W / 2, y + 46, it["head"], 22, "var(--ink)", weight="700", anchor="middle"))
            for i, ln in enumerate(it.get("lines", [])):
                parts.append(_wrap(px + 28, y + 84 + i * 38, ln, 18, "var(--ink-2)", family=MONO))
            parts.append(f'<rect x="{px+40:.0f}" y="{y+hh-58}" width="{pw-80}" height="42" rx="10" fill="var(--accent)"/>')
            parts.append(_wrap(W / 2, y + hh - 30, it.get("btn", "OK"), 19, "var(--paper)", weight="700", anchor="middle"))
        elif k == "panel":
            hh = height(it)
            parts.append(f'<rect x="{P}" y="{y}" width="{CW}" height="{hh}" rx="8" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="1.2"/>')
            if it.get("head"):
                parts.append(_wrap(P + 18, y + 36, it["head"], 20, "var(--ink)", weight="700"))
                base = y + 68
            else:
                base = y + 36
            for i, ln in enumerate(it.get("lines", [])):
                parts.append(_wrap(P + 18, base + i * 30, ln, 18, "var(--ink-2)"))
        elif k == "sketch":
            hh = it.get("h", 250)
            kind = it.get("kind", "forest")
            parts.append(f'<rect x="{P}" y="{y}" width="{CW}" height="{hh}" rx="8" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="1.2"/>')
            if kind == "forest":
                for i in range(7):
                    tx = P + 70 + i * 140
                    parts.append(f'<rect x="{tx}" y="{y+24}" width="18" height="{hh-80}" fill="var(--ink)" opacity="0.75"/>')
                    for j in range(4):
                        parts.append(f'<path d="M{tx-26} {y+46+j*38} h70" stroke="var(--ink)" stroke-width="5" opacity="0.55"/>')
                parts.append(f'<path d="M{P+40} {y+hh-18} Q{W/2} {y+hh-80} {P+CW-40} {y+hh-24}" stroke="var(--accent)" stroke-width="4" stroke-dasharray="12 10" fill="none"/>')
            elif kind == "village":
                for i, hx in enumerate((P + 170, W / 2 - 60, P + CW - 250)):
                    parts.append(f'<path d="M{hx} {y+120} l70 -58 l70 58 z" fill="var(--ink)" opacity="0.78"/>')
                    parts.append(f'<rect x="{hx+18}" y="{y+120}" width="104" height="76" fill="var(--ink)" opacity="0.55"/>')
                parts.append(f'<rect x="{W/2-70}" y="{y+hh-70}" width="140" height="14" fill="var(--accent)" opacity="0.7"/>')
                parts.append(f'<path d="M{W/2} {y+hh-84} q14 -26 0 -44 q-14 18 0 44 z" fill="var(--accent)"/>')
            elif kind == "whiteboard":
                parts.append(f'<rect x="{P+40}" y="{y+22}" width="{CW-80}" height="{hh-50}" rx="6" fill="var(--card)" stroke="var(--ink-3)" stroke-width="2"/>')
                cx, cy = W / 2, y + hh / 2
                if it.get("draw") == "banana":
                    parts.append(f'<path d="M{cx-90} {cy+30} q30 -70 130 -60 q-40 20 -96 64 z" fill="none" stroke="var(--ink)" stroke-width="4"/>')
                else:
                    parts.append(f'<path d="M{cx-120} {cy+34} h240 l-30 40 h-180 z" fill="none" stroke="var(--ink)" stroke-width="4"/>')
                    parts.append(f'<rect x="{cx-40}" y="{cy-30}" width="80" height="62" fill="none" stroke="var(--ink)" stroke-width="4"/>')
                    for kx in (-18, 0, 18):
                        parts.append(f'<circle cx="{cx+kx}" cy="{cy}" r="7" fill="none" stroke="var(--ink)" stroke-width="3"/>')
        elif k == "cards3":
            half = (CW - 40) / 3
            for i, c in enumerate(it["items"]):
                x = P + i * (half + 20)
                parts.append(f'<rect x="{x:.0f}" y="{y}" width="{half:.0f}" height="200" rx="10" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="1.2"/>')
                cx, cy = x + half / 2, y + 62
                if i == 0:
                    parts.append(f'<ellipse cx="{cx:.0f}" cy="{cy}" rx="34" ry="20" fill="none" stroke="var(--accent)" stroke-width="3"/>')
                    parts.append(f'<circle cx="{cx:.0f}" cy="{cy}" r="9" fill="var(--accent)"/>')
                elif i == 1:
                    parts.append(f'<path d="M{cx-18:.0f} {cy+18} q-16 -30 8 -44 q22 -12 26 12 q2 18 -18 30" fill="none" stroke="var(--accent)" stroke-width="3"/>')
                else:
                    for kx, bh in ((-22, 20), (-6, 34), (10, 26), (26, 16)):
                        parts.append(f'<rect x="{cx+kx:.0f}" y="{cy-bh/2:.0f}" width="8" height="{bh}" rx="3" fill="var(--accent)"/>')
                parts.append(_wrap(cx, y + 128, c["t"], 22, "var(--ink)", weight="700", anchor="middle"))
                parts.append(_wrap(cx, y + 158, c.get("s", ""), 16, "var(--ink-3)", anchor="middle"))
        elif k == "endterm":
            parts.append(f'<rect x="{P}" y="{y}" width="{CW}" height="150" rx="10" fill="#10161b" stroke="var(--rule)" stroke-width="1.2"/>')
            for i, col in enumerate(("#e0655a", "#e2b33c", "#58a65c")):
                parts.append(f'<circle cx="{P+24+i*20}" cy="{y+22}" r="6" fill="{col}"/>')
            parts.append(_wrap(P + 22, y + 70, it["t1"], 22, "#d7e5e2", family=MONO))
            if it.get("t2"):
                parts.append(_wrap(P + 22, y + 108, it["t2"], 19, "#79d1c5", family=MONO))
        y += height(it) + GAP

    parts.append('</svg>')
    return ''.join(parts)
