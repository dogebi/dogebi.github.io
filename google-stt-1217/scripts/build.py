#!/usr/bin/env python3
"""Build the 4-language teardown site for https://www.youtube.com/shorts/aNhTmFN3EiY.
Paper editorial sheet (yt-video-teardown-site v1.5 default)."""
import html
import pathlib

BASE = pathlib.Path(__file__).resolve().parent.parent
DATE = "2026.12.18"
SLUG = "google-stt-1217"
VIDEO_ID = "aNhTmFN3EiY"
URL = f"https://www.youtube.com/shorts/{VIDEO_ID}"

# ---------- measured (ffprobe / rea-video out/breakdown.json) ----------
DUR = "33.5"
FPS = "30"
DIM = "608×1080"
SHOTS = 5
CONF = "0.412"

# Noise Robustness table as shown on screen (Streaming · WER · Lower is better)
WER_SYS = ["Gemini Transcribe Live 1", "Gemini 3.5 Transcribe Live", "Scribe v3 Live"]
WER_ROWS = [
    ("clean", {"ko": ["깨끗한", "음성"], "en": ["Clean", "Speech"], "zh": ["清晰", "语音"], "ja": ["クリーン", "音声"]}, (10.34, 10.82, 19.09)),
    ("bg", {"ko": ["배경", "음성"], "en": ["Bg.", "Speech"], "zh": ["背景", "语音"], "ja": ["背景", "音声"]}, (11.88, 14.39, 30.53)),
    ("media", {"ko": ["미디어", "소음"], "en": ["Media", "Noise"], "zh": ["媒体", "噪声"], "ja": ["メディア", "ノイズ"]}, (11.18, 12.21, 21.36)),
    ("traffic", {"ko": ["교통", "소음"], "en": ["Traffic", "Noise"], "zh": ["交通", "噪声"], "ja": ["交通", "ノイズ"]}, (13.78, 14.88, 19.72)),
]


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


def wer_svg(lang, aria, legend):
    """Grouped bars: 4 benchmarks x 3 systems, WER lower is better."""
    W, H = 920, 452
    left, right, top, bottom = 54, 900, 66, 352
    vmax = 35.0
    sy = (bottom - top) / vmax
    n = len(WER_ROWS)
    step = (right - left) / n
    colors = ["var(--accent)", "var(--accent-2)", "var(--ink-3)"]
    parts = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}" xmlns="http://www.w3.org/2000/svg">']
    # legend
    lx = left
    for i, name in enumerate(legend):
        parts.append(f'<rect x="{lx}" y="20" width="12" height="12" rx="2" fill="{colors[i]}"/>')
        parts.append(f'<text x="{lx+18}" y="31" font-family="system-ui,\'Malgun Gothic\',sans-serif" font-size="13" fill="var(--ink-2)">{esc(name)}</text>')
        lx += 18 + len(name) * 7.4 + 26
    # grid + y ticks
    for v in (0, 10, 20, 30):
        y = round(bottom - v * sy, 1)
        parts.append(f'<line x1="{left}" y1="{y}" x2="{right}" y2="{y}" stroke="var(--rule)" stroke-width="1" stroke-dasharray="{"0" if v == 0 else "3 4"}"/>')
        parts.append(f'<text x="{left-10}" y="{y+4}" text-anchor="end" font-family="ui-monospace,Consolas,monospace" font-size="12" fill="var(--ink-3)">{v}</text>')
    bw, gap = 38, 5
    for gi, (key, labels, vals) in enumerate(WER_ROWS):
        center = left + step * gi + step / 2
        x0 = center - (3 * bw + 2 * gap) / 2
        for si, val in enumerate(vals):
            x = x0 + si * (bw + gap)
            h = round(val * sy, 1)
            y = round(bottom - h, 1)
            parts.append(f'<rect x="{x:.1f}" y="{y}" width="{bw}" height="{h}" fill="{colors[si]}"/>')
            parts.append(f'<text x="{x+bw/2:.1f}" y="{y-6}" text-anchor="middle" font-family="ui-monospace,Consolas,monospace" font-size="11.5" fill="var(--ink)">{val:.2f}</text>')
        lab = labels[lang]
        parts.append(f'<text x="{center:.1f}" y="{bottom+24}" text-anchor="middle" font-family="system-ui,\'Malgun Gothic\',sans-serif" font-size="13.5" font-weight="600" fill="var(--ink)">{esc(lab[0])}</text>')
        parts.append(f'<text x="{center:.1f}" y="{bottom+43}" text-anchor="middle" font-family="system-ui,\'Malgun Gothic\',sans-serif" font-size="13.5" font-weight="600" fill="var(--ink)">{esc(lab[1])}</text>')
    parts.append('</svg>')
    return ''.join(parts)


def layout_svg(lang, aria, labels):
    """Vertical-short anatomy diagram: phone frame with bands + legend."""
    W, H = 920, 420
    parts = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}" xmlns="http://www.w3.org/2000/svg">']
    # phone
    parts.append('<rect x="70" y="18" width="190" height="380" rx="14" fill="var(--card)" stroke="var(--rule)" stroke-width="1.5"/>')
    # slide band
    parts.append('<rect x="82" y="38" width="166" height="170" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="1"/>')
    # slide mock lines
    parts.append('<rect x="100" y="72" width="130" height="16" fill="var(--rule)"/>')
    parts.append('<rect x="100" y="104" width="96" height="24" fill="var(--track)"/>')
    parts.append('<rect x="100" y="146" width="118" height="8" fill="var(--track)"/>')
    parts.append('<rect x="100" y="162" width="84" height="8" fill="var(--track)"/>')
    # caption band (blue chip)
    parts.append('<rect x="96" y="214" width="138" height="22" rx="11" fill="var(--accent)"/>')
    parts.append('<rect x="112" y="223" width="106" height="4" rx="2" fill="var(--paper)"/>')
    # presenter band
    parts.append('<rect x="82" y="246" width="166" height="118" fill="var(--track)"/>')
    parts.append('<circle cx="165" cy="290" r="22" fill="var(--ink-3)"/>')
    parts.append('<path d="M118 364 Q165 312 212 364 Z" fill="var(--ink-3)"/>')
    # footer credit
    parts.append('<rect x="82" y="372" width="166" height="16" fill="var(--paper-2)"/>')
    parts.append('<rect x="132" y="378" width="66" height="4" rx="2" fill="var(--accent)"/>')
    # annotations
    ly = [70, 150, 232, 300, 362]
    lx = 330
    for i, (head, body, color) in enumerate(labels):
        y = ly[i]
        parts.append(f'<line x1="262" y1="{y+2}" x2="{lx-18}" y2="{y+2}" stroke="var(--rule)" stroke-width="1.2"/>')
        parts.append(f'<circle cx="262" cy="{y+2}" r="3.5" fill="{color}"/>')
        parts.append(f'<text x="{lx}" y="{y+6}" font-family="ui-monospace,Consolas,monospace" font-size="12" fill="var(--ink-3)">{esc(head)}</text>')
        parts.append(f'<text x="{lx}" y="{y+26}" font-family="system-ui,\'Malgun Gothic\',sans-serif" font-size="14" fill="var(--ink)">{esc(body)}</text>')
    parts.append('</svg>')
    return ''.join(parts)



MONO = "ui-monospace,Consolas,monospace"
SANS = "system-ui,'Malgun Gothic',sans-serif"


def _panel(W, H):
    return [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{{ARIA}}" xmlns="http://www.w3.org/2000/svg">',
            f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="8" fill="var(--card)" stroke="var(--rule)" stroke-width="1"/>']


def title_svg(aria):
    W, H = 608, 434
    q = _panel(W, H); q[0] = q[0].replace('{ARIA}', esc(aria))
    q.append(f'<text x="{W/2}" y="168" text-anchor="middle" font-family="{SANS}" font-size="19" fill="var(--ink-2)">Introducing</text>')
    q.append(f'<rect x="62" y="196" width="484" height="44" rx="3" fill="var(--accent)" opacity="0.18"/>')
    q.append(f'<text x="{W/2}" y="228" text-anchor="middle" font-family="{SANS}" font-size="31" font-weight="700" fill="var(--ink)">Gemini Transcribe Live 1</text>')
    q.append(f'<rect x="104" y="246" width="400" height="42" rx="3" fill="var(--accent)" opacity="0.18"/>')
    q.append(f'<text x="{W/2}" y="277" text-anchor="middle" font-family="{SANS}" font-size="29" font-weight="700" fill="var(--ink)">&amp; Gemini Transcribe 1</text>')
    # four-point sparkle
    q.append(f'<path d="M304 344 q4 18 20 22 q-16 4 -20 22 q-4 -18 -20 -22 q16 -4 20 -22 z" fill="var(--accent-2)"/>')
    q.append('</svg>')
    return ''.join(q)


NOISE_ROWS = [("Clean Speech", "10.34", "10.82", "19.09"),
              ("Bg. Speech", "11.88", "14.39", "30.53"),
              ("Media Noise", "11.18", "12.21", "21.36"),
              ("Traffic Noise", "13.78", "14.88", "19.72")]


def noise_svg(aria):
    W, H = 608, 374
    q = _panel(W, H); q[0] = q[0].replace('{ARIA}', esc(aria))
    q.append(f'<text x="30" y="42" font-family="{SANS}" font-size="19" font-weight="700" fill="var(--ink)">Noise Robustness</text>')
    q.append(f'<text x="232" y="42" font-family="{SANS}" font-size="12.5" fill="var(--ink-3)">Streaming · WER · Lower is better</text>')
    x0, y0 = 30, 62
    cw = [172, 134, 134, 134]
    xs = [x0]
    for w in cw:
        xs.append(xs[-1] + w)
    # header
    hh = 50
    q.append(f'<rect x="{x0}" y="{y0}" width="{xs[-1]-x0}" height="{hh}" fill="var(--thead)"/>')
    q.append(f'<text x="{x0+10}" y="{y0+30}" font-family="{SANS}" font-size="12.5" font-weight="600" fill="var(--ink-2)">Benchmark</text>')
    heads = [("Gemini", "Transcribe", "Live 1"), ("Gemini 3.5", "Transcribe", "Live"), ("Scribe", "v3 Live", "")]
    for i, (h1, h2, h3) in enumerate(heads):
        cx = (xs[i+1] + xs[i+2]) / 2
        col = "var(--ink)" if i == 0 else "var(--ink-2)"
        q.append(f'<text x="{cx}" y="{y0+19}" text-anchor="middle" font-family="{SANS}" font-size="11.5" font-weight="600" fill="{col}">{esc(h1)}</text>')
        q.append(f'<text x="{cx}" y="{y0+34}" text-anchor="middle" font-family="{SANS}" font-size="11.5" font-weight="600" fill="{col}">{esc(h2)}</text>')
        if h3:
            q.append(f'<text x="{cx}" y="{y0+48}" text-anchor="middle" font-family="{SANS}" font-size="11.5" font-weight="600" fill="{col}">{esc(h3)}</text>')
    # rows
    rh = 52
    for r, row in enumerate(NOISE_ROWS):
        ry = y0 + hh + r * rh
        q.append(f'<line x1="{x0}" y1="{ry}" x2="{xs[-1]}" y2="{ry}" stroke="var(--rule)" stroke-width="1"/>')
        q.append(f'<text x="{x0+10}" y="{ry+31}" font-family="{SANS}" font-size="12.5" fill="var(--ink)">{esc(row[0])}</text>')
        for c in range(3):
            cx = (xs[c+1] + xs[c+2]) / 2
            val = row[c+1]
            col = "var(--ink)" if c == 0 else "var(--ink-2)"
            wt = "700" if c == 0 else "400"
            q.append(f'<text x="{cx}" y="{ry+31}" text-anchor="middle" font-family="{SANS}" font-size="13.5" font-weight="{wt}" fill="{col}">{esc(val)}</text>')
    # grid + highlighted column (Gemini Transcribe Live 1)
    by = y0 + hh + len(NOISE_ROWS) * rh
    for i, x in enumerate(xs):
        q.append(f'<line x1="{x}" y1="{y0}" x2="{x}" y2="{by}" stroke="var(--rule)" stroke-width="1"/>')
    q.append(f'<rect x="{xs[1]}" y="{y0}" width="{xs[2]-xs[1]}" height="{by-y0}" fill="var(--accent)" opacity="0.10"/>')
    q.append(f'<rect x="{xs[1]}" y="{y0}" width="{xs[2]-xs[1]}" height="{by-y0}" fill="none" stroke="var(--accent)" stroke-width="2"/>')
    q.append(f'<rect x="{x0}" y="{y0}" width="{xs[-1]-x0}" height="{by-y0}" fill="none" stroke="var(--rule)" stroke-width="1"/>')
    q.append(f'<line x1="{xs[-1]}" y1="{y0+hh}" x2="{xs[-1]}" y2="{by}" stroke="var(--rule)" stroke-width="1"/>')
    q.append('</svg>')
    return ''.join(q)


DIALOG = [
    ("0:00", "Maya · Priority Desk", "accent", ["Bramble Air priority desk, Maya", "speaking. How can I help?"]),
    ("0:03", "Caller · Mobile PSTN", "accent-2", ["Hi. Maya. My flight to Chicago just got canceled.", "Is there anything else leaving tonight?"]),
    ("0:09", "Maya · Priority Desk", "accent", ["Oh, sorry to hear that. Which flight were you", "on and have you got your booking reference?"]),
    ("0:14", "Caller · Mobile PSTN", "accent-2", ["It was flight 719."]),
]


def dialog_svg(aria):
    W, H = 608, 470
    q = _panel(W, H); q[0] = q[0].replace('{ARIA}', esc(aria))
    y = 26
    for t, spk, col, lines in DIALOG:
        q.append(f'<text x="26" y="{y+14}" font-family="{MONO}" font-size="10.5" fill="var(--ink-3)">{esc(t)}</text>')
        chipw = 10 + len(spk) * 6.6
        q.append(f'<rect x="66" y="{y-2}" width="{chipw:.0f}" height="22" rx="11" fill="var(--{col})" opacity="0.16"/>')
        q.append(f'<circle cx="80" cy="{y+9}" r="3.4" fill="var(--{col})"/>')
        q.append(f'<text x="89" y="{y+13}" font-family="{SANS}" font-size="11" font-weight="600" fill="var(--{col})">{esc(spk)}</text>')
        q.append(f'<rect x="66" y="{y+28}" width="{W-66-26}" height="{len(lines)*25+18}" rx="8" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="1"/>')
        for i, ln in enumerate(lines):
            q.append(f'<text x="82" y="{y+50+i*25}" font-family="{SANS}" font-size="14.5" fill="var(--ink)">{esc(ln)}</text>')
        if len(lines) == 1:
            q.append(f'<line x1="{82 + len(lines[0])*7.6 + 6:.0f}" y1="{y+38}" x2="{82 + len(lines[0])*7.6 + 6:.0f}" y2="{y+56}" stroke="var(--accent)" stroke-width="2"/>')
        y += 28 + len(lines) * 25 + 18 + 16
    q.append('</svg>')
    return ''.join(q)


EIGHT_LINES = [
    "Meetings, earnings calls, and podcasts often",
    "run for hours. Gemini Transcribe 1 can handle",
    "continuous audio up to 8 hours long without",
    "losing track of the recording, processing pre-",
    "recorded audio ~30% faster than Gemini 3.5",
    "Transcribe. Word-level timestamps let teams",
    "build synced captions, subtitle alignment,",
    "and compliance review tools out of the box.",
]


def eight_svg(aria):
    W, H = 608, 590
    q = _panel(W, H); q[0] = q[0].replace('{ARIA}', esc(aria))
    q.append(f'<text x="30" y="52" font-family="{SANS}" font-size="24" font-weight="700" fill="var(--ink)">Up to</text>')
    q.append(f'<rect x="100" y="28" width="98" height="34" rx="4" fill="var(--accent)" opacity="0.22"/>')
    q.append(f'<text x="108" y="52" font-family="{SANS}" font-size="24" font-weight="700" fill="var(--ink)" textLength="82" lengthAdjust="spacingAndGlyphs">8-hour</text>')
    q.append(f'<text x="214" y="52" font-family="{SANS}" font-size="24" font-weight="700" fill="var(--ink)">transcription with</text>')
    q.append(f'<text x="30" y="86" font-family="{SANS}" font-size="24" font-weight="700" fill="var(--ink)">word-level timestamps</text>')
    y = 136
    for ln in EIGHT_LINES:
        q.append(f'<text x="30" y="{y}" font-family="{SANS}" font-size="15.5" fill="var(--ink-2)">{esc(ln)}</text>')
        y += 29
    # abstract app UI mock (no screenshot)
    mx, my, mw, mh = 128, 392, 352, 168
    q.append(f'<rect x="{mx}" y="{my}" width="{mw}" height="{mh}" rx="10" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="1.2"/>')
    q.append(f'<rect x="{mx}" y="{my}" width="{mw}" height="30" rx="10" fill="var(--thead)"/>')
    q.append(f'<text x="{mx+14}" y="{my+20}" font-family="{SANS}" font-size="11.5" font-weight="600" fill="var(--ink-2)">Gemini Transcribe 1</text>')
    q.append(f'<rect x="{mx+mw-70}" y="{my+9}" width="56" height="12" rx="6" fill="var(--accent)" opacity="0.5"/>')
    # waveform bars
    import math
    for i in range(44):
        bx = mx + 16 + i * 7
        hgt = 8 + int(26 * abs(math.sin(i * 0.55) * math.cos(i * 0.21)) + 6 * ((i * 37) % 5) / 5)
        q.append(f'<rect x="{bx}" y="{my+58 + (34-hgt)//2}" width="4" height="{hgt}" rx="1.5" fill="var(--accent)" opacity="{0.45 if i % 9 else 0.9}"/>')
    q.append(f'<rect x="{mx+16}" y="{my+104}" width="{mw-32}" height="6" rx="3" fill="var(--track)"/>')
    q.append(f'<rect x="{mx+16}" y="{my+104}" width="{(mw-32)*0.46:.0f}" height="6" rx="3" fill="var(--accent)"/>')
    q.append(f'<circle cx="{mx+16 + (mw-32)*0.46:.0f}" cy="{my+107}" r="7" fill="var(--accent)"/>')
    q.append(f'<text x="{mx+16}" y="{my+136}" font-family="{MONO}" font-size="10.5" fill="var(--ink-3)">00:00:00</text>')
    q.append(f'<text x="{mx+mw-16}" y="{my+136}" text-anchor="end" font-family="{MONO}" font-size="10.5" fill="var(--ink-3)">08:00:00</text>')
    q.append('</svg>')
    return ''.join(q)


WORD_LINES = [
    ("Sir Walter Elliot of Kellynch Hall in", None, None),
    ("Somersetshire, was a man who for his", "Somersetshire", "00:00:03.80"),
    ("own amusement never took up any", None, None),
    ("book but the Baronetage. There he", None, None),
    ("found occupation for an idle hour, and", None, None),
    ("consolation in a distressed one. There", None, None),
]


def word_svg(aria):
    W, H = 608, 590
    q = _panel(W, H); q[0] = q[0].replace('{ARIA}', esc(aria))
    # top range pill
    q.append(f'<rect x="30" y="24" width="380" height="32" rx="16" fill="var(--accent)"/>')
    q.append(f'<text x="48" y="45" font-family="{SANS}" font-size="14" font-weight="700" fill="var(--paper)">“Somersetshire”</text>')
    q.append(f'<text x="196" y="45" font-family="{MONO}" font-size="13" fill="var(--paper)">00:00:03.80 – 00:00:05.08</text>')
    # first-line chip
    q.append(f'<rect x="30" y="80" width="84" height="24" rx="5" fill="var(--accent)" opacity="0.14"/>')
    q.append(f'<text x="42" y="97" font-family="{MONO}" font-size="12.5" font-weight="700" fill="var(--accent)">00:00:01</text>')
    y = 170
    for ln, hi, chip in WORD_LINES:
        if hi:
            # word-start chip sits between the previous line and this one
            q.append(f'<rect x="28" y="{y-54}" width="104" height="22" rx="5" fill="var(--accent)" opacity="0.18"/>')
            q.append(f'<text x="40" y="{y-38}" font-family="{MONO}" font-size="12" font-weight="700" fill="var(--accent)">{esc(chip)}</text>')
            q.append(f'<rect x="28" y="{y-25}" width="164" height="33" rx="4" fill="var(--accent)" opacity="0.20"/>')
            q.append(f'<text x="32" y="{y}" font-family="{SANS}" font-size="18" font-weight="700" fill="var(--ink)" textLength="154" lengthAdjust="spacingAndGlyphs">{esc(hi)}</text>')
            rest = ln[len(hi):]
            q.append(f'<text x="194" y="{y}" font-family="{SANS}" font-size="18" fill="var(--ink)">{esc(rest)}</text>')
        else:
            q.append(f'<text x="30" y="{y}" font-family="{SANS}" font-size="18" fill="var(--ink)">{esc(ln)}</text>')
        y += 62
    q.append('</svg>')
    return ''.join(q)


def table(headers, rows):
    h = ''.join(f'<th scope="col">{x}</th>' for x in headers)
    body = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div class="tablewrap"><table><thead><tr>{h}</tr></thead><tbody>{body}</tbody></table></div>'




# =============================== CONTENT ====================================
CONFIG = {
    "ko": {
        "lang": "ko", "name": "한국어", "home": "../", "prefix": "../",
        "title": "일레븐랩스 잡아버린 구글 음성인식 — 34초 쇼츠 해부",
        "desc": "구글 Gemini Transcribe Live 1·Transcribe 1을 소개하는 조코딩 34초 세로 쇼츠를 장면별로 해부: WER 표, 라이브 통화 전사 데모, 8시간·단어 타임스탬프 데모.",
        "topbar": "영상 해부 노트 / 2026.12.18",
        "kicker": "쇼츠 해부 · Gemini Transcribe · WER",
        "h1": "34초 안에<br>음성인식 3종을<br><em>표 하나로</em>",
        "lede": "조코딩이 2026년 12월 17일 올린 34초 세로 쇼츠입니다. 구글의 <b>Gemini Transcribe Live 1</b>과 <b>Gemini Transcribe 1</b>을 소개하며, 슬라이드 3장(타이틀·노이즈 강건성 표·8시간/단어 타임스탬프)과 UI 데모 2장(라이브 통화 전사·단어 타임스탬프)을 번갈아 보여 줍니다. 이 페이지는 영상에 나온 표·문구·화면을 장면별로 옮기고 다시 그렸습니다.",
        "meta": [
            ("원본", "조코딩 JoCoding<br>「일레븐랩스 잡아버린 구글 음성인식 ㄷㄷ」 (Shorts)"),
            ("공개", "2026.12.17 · 조회 5,679 (캡처 시점)"),
            ("영상", "0:34 (33.5초) · 608×1080 30fps · 세로 9:16"),
            ("화면 표기 출처", "blog.google (영상 하단에 고정 표시)"),
        ],
        "toc": ["한눈에", "슬라이드 3장 + 데모 2장", "노이즈 강건성 표", "라이브 통화 전사 데모", "8시간·단어 타임스탬프", "단어 타임스탬프 데모", "제작 방식", "출처"],
        "kpis": [("0:34", "영상 길이 (33.5초)"), ("608×1080", "세로 9:16 · 30fps"), ("4개 벤치마크", "WER 표 — 낮을수록 좋음"), ("8시간", "연속 오디오 상한 (슬라이드 주장)")],
        # 01
        "s1_title": "한눈에",
        "s1_p": [
            "영상의 주장은 세 줄입니다. 첫째, 구글이 <b>Gemini Transcribe Live 1</b>(실시간 스트리밍)과 <b>Gemini Transcribe 1</b>(녹음 파일 전사)을 공개했다는 것. 둘째, 나레이션 기준으로 “성능이 꽤 괜찮게 나왔고, 일레븐랩스 같은 것보다도 괜찮고, 워드 에러 레이트도 굉장히 잘 나왔다”는 것. 셋째, 라이브 전사·8시간 전사·단어 단위 타임스탬프를 데모 화면으로 보여 준다는 것입니다.",
            "표와 문구의 출처는 영상 하단에 고정 표시된 <code>blog.google</code>입니다. 이 페이지는 영상에 나온 숫자와 화면을 그대로 옮겼을 뿐, 모델 성능이나 가용성을 독립적으로 검증하지 않았습니다.",
        ],
        "s1_claims_title": "영상이 주장하는 것 · 확인 방법",
        "s1_claims": table(
            ["주장", "영상에서 확인되는 근거", "이 페이지의 태도"],
            [["두 모델 공개", "0:00–0:04 타이틀 카드 “Introducing Gemini Transcribe Live 1 & Gemini Transcribe 1”", "영상 인용"],
             ["“일레븐랩스보다 낫다”", "0:06–0:08 나레이션 — 표의 세 번째 열은 Scribe v3 Live", "나레이션 인용 (표 비교 대상은 Scribe v3 Live)"],
             ["노이즈 강건성 WER", "0:04–0:10 표 4행 × 3열", "수치 그대로 옮기고 SVG로 재작성"],
             ["8시간 전사 · ~30% 빠름", "0:27–0:29 슬라이드 문단", "슬라이드 주장 (미검증)"],
             ["단어별 타임스탬프", "0:29–0:33 데모 UI — 단어에 00:00:03.80–00:00:05.08 표시", "화면 인용"]]
        ),
        # 02
        "s2_title": "슬라이드 3장 + 데모 2장",
        "s2_p": [
            "쇼츠는 상단 슬라이드 화면과 하단 발표자(마이크 앞 토킹헤드)로 나뉜 세로 포맷입니다. 33.5초 동안 화면은 다섯 장면으로 바뀝니다: 타이틀 카드 → 노이즈 강건성 표 → 라이브 통화 전사 데모 → 8시간 슬라이드 → 단어 타임스탬프 데모.",
        ],
        "s2_tl_title": "장면 순서",
        "s2_tl": [
            ("0:00–0:04", "타이틀 카드", "“Introducing Gemini Transcribe Live 1 & Gemini Transcribe 1” — 원본은 보라·파랑 그라디언트 배경에 제미나이 스파클(이 페이지 도판은 SVG 재현)."),
            ("0:04–0:10", "노이즈 강건성 표", "Clean Speech · Bg. Speech · Media Noise · Traffic Noise 4개 벤치마크 WER 비교."),
            ("0:10–0:27", "라이브 통화 전사 데모", "항공사 우선 창구 통화가 화자 칩·타임코드·타이핑 커서와 함께 실시간 전사."),
            ("0:27–0:29", "8시간 슬라이드", "“Up to 8-hour transcription with word-level timestamps” 문단 + 앱 UI 스크린샷."),
            ("0:29–0:33", "단어 타임스탬프 데모", "한 단어(Somersetshire)에 00:00:03.80–00:00:05.08 구간이 강조 표시."),
        ],
        "s2_fig_cap": "<b>0:01</b> 타이틀 카드 — 상단 45px 검은 띠와 하단 한글 자막·발표자는 잘라냈습니다.",
        # 03
        "s3_title": "노이즈 강건성 표: 4개 벤치마크 WER",
        "s3_p": [
            "영상 0:04–0:10에 나오는 표입니다. 제목은 <b>Noise Robustness</b>, 부제는 “Streaming · WER · Lower is better” — 스트리밍 환경의 단어 오류율(WER)이며 낮을수록 좋습니다. 세 열은 Gemini Transcribe Live 1, Gemini 3.5 Transcribe Live, Scribe v3 Live입니다.",
            "네 행 모두 <b>Gemini Transcribe Live 1</b>이 가장 낮습니다. Gemini 3.5 Transcribe Live 대비 차이는 0.48–2.51점, Scribe v3 Live 대비로는 5.94–18.65점입니다. 가장 큰 격차는 배경 음성(Bg. Speech)에서 Scribe v3 Live 30.53 대 11.88입니다.",
        ],
        "s3_svg_cap": "영상의 표를 다시 그린 것 — 단어 오류율(WER), 낮을수록 좋음. 화면 값 그대로, 구분선·강조열은 재구성.",
        "s3_svg_aria": "노이즈 강건성 WER 비교 막대 그래프: 깨끗한 음성 10.34·10.82·19.09, 배경 음성 11.88·14.39·30.53, 미디어 소음 11.18·12.21·21.36, 교통 소음 13.78·14.88·19.72",
        "s3_fig_cap": "<b>0:05</b> 영상 속 노이즈 강건성 표 화면 — 상단 검은 띠·하단 자막·발표자는 잘라냈습니다.",
        "s3_table": table(["벤치마크", "Gemini Transcribe Live 1", "Gemini 3.5 Transcribe Live", "Scribe v3 Live"],
            [["Clean Speech", "10.34", "10.82", "19.09"],
             ["Bg. Speech", "11.88", "14.39", "30.53"],
             ["Media Noise", "11.18", "12.21", "21.36"],
             ["Traffic Noise", "13.78", "14.88", "19.72"]]),
        "s3_note": "수치는 0:05·0:08 슬라이드에 표시된 값 그대로입니다. <b>표와 수치는 벤치마크 이름·측정 조건을 영상이 제시하지 않으므로</b> 재현할 수 없고, 이 페이지는 별도 측정을 하지 않았습니다. 나레이션은 “일레븐랩스 이런 것보다도 괜찮고요”라고 말하지만 표의 세 번째 열 이름은 <b>Scribe v3 Live</b>이며, 두 이름의 연결(제품명)은 화면에 적혀 있지 않습니다.",
        # 04
        "s4_title": "라이브 통화 전사 데모 (0:10–0:27)",
        "s4_p": [
            "쇼츠에서 가장 긴 장면입니다. 항공사 우선 창구 통화를 화자별로 나누어 실시간 전사하는 UI를 보여 줍니다. 각 발화는 왼쪽 타임코드(0:00 · 0:03 · 0:09 · 0:14)와 화자 칩(<b>Maya · Priority Desk</b> 청록, <b>Caller · Mobile PSTN</b> 파랑)으로 구분되고, 마지막 발화에는 타이핑 커서(|)가 붙습니다.",
        ],
        "s4_tbl": table(["타임코드", "화자 칩", "화면에 표시된 전사문"],
            [["0:00", "Maya · Priority Desk", "Bramble Air priority desk, Maya speaking. How can I help?"],
             ["0:03", "Caller · Mobile PSTN", "Hi, Maya. My flight to Chicago just got canceled. Is there anything else leaving tonight?"],
             ["0:09", "Maya · Priority Desk", "Oh, sorry to hear that. Which flight were you on and have you got your booking reference?"],
             ["0:14", "Caller · Mobile PSTN", "It was flight 719."]]),
        "s4_fig_cap": "<b>0:25</b> 라이브 전사 UI — 4턴까지 누적된 화면. 노란색 데모 번역 자막·발표자는 잘라냈습니다. 타임코드로 추정하면 ~15초 분량 통화가 0:14 시점에 전사되어 있습니다.",
        "s4_note": "통화 내용은 데모용 영어 시나리오이고, 한국어 나레이션 위에 별도 노란 자막으로 번역이 붙습니다(예: “시카고행 비행기가 방금 취소됐어요”, “예약 번호도 갖고 계세요?”). 자동 자막은 마지막 줄을 “781편”으로 받아쓰지만 화면에는 <b>flight 719</b>로 표시됩니다 — 화면 텍스트가 우선입니다.",
        # 05
        "s5_title": "8시간 전사 · 단어 단위 타임스탬프 (0:27–0:29)",
        "s5_p": [
            "슬라이드 제목은 <b>“Up to 8-hour transcription with word-level timestamps”</b>입니다. 문단은 “회의·실적 발표·팟캐스트는 보통 몇 시간씩 이어지는데, Gemini Transcribe 1은 최대 8시간 연속 오디오를 녹음 흐름을 잃지 않고 처리하며, 사전 녹음 오디오를 Gemini 3.5 Transcribe보다 ~30% 빠르게 처리한다. 단어 단위 타임스탬프로 싱크된 자막·자막 정렬·컴플라이언스 검토 도구를 기본으로 만들 수 있다”고 설명합니다.",
            "문단 아래에는 작은 앱 UI 스크린샷이 걸려 있습니다(재생 버튼이 겹쳐 보이는 화면). 이 슬라이드의 숫자와 문장은 <code>blog.google</code> 자료를 옮긴 것으로 보이며, 영상이 자체 측정을 보여 주지는 않습니다.",
        ],
        "s5_fig_cap": "<b>0:27.8</b> 8시간 슬라이드 — 문단과 하단 UI 스크린샷. 슬라이드 아래 파란 나레이션 자막·발표자는 잘라냈습니다.",
        "s5_note": "<b>미검증 주장:</b> “8시간”, “~30% 빠름”은 슬라이드에 적힌 값 그대로이며 이 페이지에서 측정하지 않았습니다. 비교 대상 표기도 슬라이드에는 <b>Gemini 3.5 Transcribe</b>, 표에는 <b>Gemini 3.5 Transcribe Live</b>로 나옵니다.",
        # 06
        "s6_title": "단어 단위 타임스탬프 데모 (0:29–0:33)",
        "s6_p": [
            "마지막 장면은 전사된 문단에서 한 단어를 짚으면 시작·끝 시각이 함께 표시되는 UI입니다. 상단 초록 알약에 <b>“Somersetshire” · 00:00:03.80 - 00:00:05.08</b>, 본문에서 그 단어가 초록 밑줄로 강조되고 위에 <b>00:00:03.80</b> 칩이 붙습니다. 첫 줄에는 <b>00:00:01</b> 칩이 있어 줄 단위 시각도 함께 보여 줍니다.",
        ],
        "s6_tbl": table(["화면 요소", "표시된 값", "의미 (읽는 법)"],
            [["상단 초록 알약", "“Somersetshire” · 00:00:03.80 – 00:00:05.08", "선택한 단어의 시작·끝 시각"],
             ["단어 위 초록 칩", "00:00:03.80", "그 단어가 시작되는 지점"],
             ["첫 줄 위 칩", "00:00:01", "첫 줄(문장 시작) 시각"],
             ["강조 표시", "Somersetshire 밑줄", "단어 단위로 맞춰진 구간"],
             ["본문", "Sir Walter Elliot of Kellynch Hall in Somersetshire, was a man who for his own amusement never took up any book but the Baronetage. …", "데모용 영어 지문 (소설 첫 문단)"]]
        ),
        "s6_fig_cap": "<b>0:32.5</b> 단어 타임스탬프 데모 — Somersetshire에 00:00:03.80–00:00:05.08 구간 표시. 하단 파란 자막·발표자는 잘라냈습니다.",
        "s6_note": "하단 자막은 “딱딱 정확하게 맞춰 가지고”라고 말합니다. 화면에 표시된 시각은 00:00:03.80–00:00:05.08 두 값뿐이며, 다른 단어의 타임스탬프는 영상에 나오지 않습니다.",
        # 07
        "s7_title": "제작 방식과 스펙",
        "s7_p": [
            "포맷은 세로 9:16 쇼츠(608×1080, 30fps)입니다. 화면 위쪽 약 60%에 슬라이드/데모가 들어가고, 아래에는 책장을 배경으로 마이크 앞 발표자가 앉습니다. 자막은 두 겹입니다 — <b>파란 자막</b>은 나레이션, <b>노란 자막</b>은 데모 속 통화 내용의 번역입니다. 맨 아래에는 <code>출처 : blog.google</code> 표기가 고정됩니다.",
        ],
        "s7_diag_cap": "세로 쇼츠 화면 구성 — 위에서부터 슬라이드 밴드 · 파란 나레이션 자막 · 발표자 밴드 · 출처 표기.",
        "s7_diag_aria": "세로 9:16 쇼츠 레이아웃 도식: 상단 슬라이드 밴드, 그 아래 파란 나레이션 자막, 하단 발표자, 맨 아래 출처 표기",
        "s7_diag_labels": [
            ["slide band", "슬라이드 / UI 데모 (상단, 약 60%)", "var(--paper-2)"],
            ["caption", "파란 자막 = 나레이션 (노란 자막 = 데모 번역)", "var(--accent)"],
            ["presenter", "발표자 토킹헤드 + 마이크 (하단)", "var(--ink-3)"],
            ["credit", "고정 표기 “출처 : blog.google”", "var(--accent-2)"],
            ["caption bottom", "하단 잘라내기: 사람·자막 제외", "var(--rule)"],
        ],
        "s7_metrics_title": "rea-video 자동 분해 결과",
        "s7_metrics": table(["항목", "값"],
            [["길이 · 해상도 · fps", "33.53초 · 608×1080 · 30fps (9:16)"],
             ["샷 수", "5개 (0.0–4.2 / 4.2–10.0 / 10.0–27.1 / 27.1–29.5 / 29.5–33.5초)"],
             ["자동 추정 제작 방식", "CG/3D 83% · 코드/템플릿 17% — 신뢰도 0.412 (픽셀 통계만 사용, VLM 미사용)"],
             ["오버레이 검출", "자막 · 타이틀 · 텍스트 라벨"],
             ["오디오", "음성 64% 구간 · 지속 음악 없음 · SFX 후보 4개(모두 저신뢰 신호 후보) · 라우드니스 -14.9 dBFS"],
             ["음성 추정", "피치 약 212Hz(여성 쪽) · TTS 여부 미확정"]]
        ),
        "s7_note": "<b>자동 분류는 참고용입니다.</b> 5개 장면은 실제로는 슬라이드 화면 + 발표자 토킹헤드 구성인데, 픽셀 통계 기반 분류기가 슬라이드 카드를 3D/코드 렌더로 읽었습니다(신뢰도 0.412). 발표자 컷은 인물이 나오므로 프레임을 쓰지 않고, 모든 화면을 사진·인물 없이 SVG로 다시 그렸습니다(초상권).",
        # 08
        "s8_title": "출처·면책",
        "s8_p": [
            "원본 영상: <a href='https://www.youtube.com/shorts/aNhTmFN3EiY' target='_blank' rel='noopener'>https://www.youtube.com/shorts/aNhTmFN3EiY</a> — 조코딩 JoCoding, 「일레븐랩스 잡아버린 구글 음성인식 ㄷㄷ」, 2026.12.17 공개, 33.5초.",
            "영상에 표시된 자료 출처: <code>blog.google</code> (화면 하단 고정 표기). 영상 설명란에는 조코딩의 책·AX 컨설팅·조코헌트 링크와 해시태그 #Gemini #음성인식 #구글 이 있습니다.",
            "이 페이지는 공부 목적의 비공식 해부이며 구글·조코딩과 무관합니다. 표 수치·화면 문구·나레이션은 영상에서 옮긴 것이고, 모델 성능·가용성·벤치마크 조건을 독립 검증하지 않았습니다.",
            "영상 화면은 슬라이드·UI를 사진이나 인물 없이 SVG로 다시 그린 것입니다(초상권). 원본 mp4는 이 사이트에 호스팅하지 않으며, 권리자의 요청이 있으면 게시를 중단하겠습니다.",
        ],
        "footer_left": "원본 영상: <a href='https://www.youtube.com/shorts/aNhTmFN3EiY' target='_blank' rel='noopener'>조코딩 JoCoding</a><br>영상 해부: rea-video · 정리: dogebi",
        "footer_right": "수치는 영상 화면 표시 인용이며 독립 검증하지 않았습니다.<br>2026.12.18 · 스냅샷",
        's2_fig_cap': '<b>0:01</b> 타이틀 카드 — 영상 화면을 사진 없이 SVG로 다시 그린 것. 상단 검은 띠·한글 자막·발표자는 넣지 않았습니다.',
        's2_fig_alt': '타이틀 카드 재현: Introducing Gemini Transcribe Live 1 & Gemini Transcribe 1',
        's3_fig_cap': '<b>0:05</b> 노이즈 강건성 표 화면 — 영상 화면을 SVG로 다시 그린 것(사진·인물 없음).',
        's3_fig_alt': 'Noise Robustness 표 재현: 4개 벤치마크 × 3개 시스템 WER 값',
        's4_fig_cap': '<b>0:25</b> 라이브 전사 UI — 4턴이 누적된 화면을 SVG로 다시 그린 것. 타임코드로 추정하면 ~15초 분량 통화가 0:14 시점에 전사되어 있습니다.',
        's4_fig_alt': '라이브 통화 전사 UI 재현: 4개 턴의 타임코드·화자 칩·영문 발화',
        's5_fig_cap': '<b>0:27.8</b> 8시간 슬라이드 — 문단과 하단 UI를 SVG로 다시 그린 것. 슬라이드 아래 자막·발표자는 넣지 않았습니다.',
        's5_fig_alt': '8시간 슬라이드 재현: Up to 8-hour transcription with word-level timestamps 문단과 추상 UI 카드',
        's6_fig_cap': '<b>0:32.5</b> 단어 타임스탬프 데모 — Somersetshire에 00:00:03.80–00:00:05.08 구간 표시. 하단 자막·발표자 없이 SVG로 다시 그렸습니다.',
        's6_fig_alt': '단어 타임스탬프 데모 재현: Somersetshire 00:00:03.80–00:00:05.08 하이라이트',
    },
    "en": {
        "lang": "en", "name": "English", "home": "../", "prefix": "../",
        "title": "The Google speech model that beat ElevenLabs — a 34-second Short, torn down",
        "desc": "Shot-by-shot teardown of a 34-second Korean vertical Short introducing Google's Gemini Transcribe Live 1 and Gemini Transcribe 1: WER table, live call transcription demo, 8-hour and word-timestamp demos.",
        "topbar": "Video teardown note / 2026.12.18",
        "kicker": "Short teardown · Gemini Transcribe · WER",
        "h1": "Three speech models,<br>one table,<br><em>34 seconds</em>",
        "lede": "A 34-second vertical Short published by JoCoding on 17 December 2026 introducing Google's <b>Gemini Transcribe Live 1</b> and <b>Gemini Transcribe 1</b>. It alternates three slides (title card, noise-robustness table, 8-hour/word-timestamp slide) with two UI demos (live call transcription, word-level timestamps). This page restates the numbers and redraws the screens the video shows.",
        "meta": [
            ("Source", "조코딩 JoCoding<br>“일레븐랩스 잡아버린 구글 음성인식 ㄷㄷ” (Shorts)"),
            ("Published", "2026.12.17 · 5,679 views (at capture)"),
            ("Video", "0:34 (33.5 s) · 608×1080 30 fps · vertical 9:16"),
            ("On-screen credit", "blog.google (pinned at the bottom of the video)"),
        ],
        "toc": ["At a glance", "3 slides + 2 demos", "Noise-robustness table", "Live call demo", "8 hours · word timestamps", "Word-timestamp demo", "How it is made", "Sources"],
        "kpis": [("0:34", "Runtime (33.5 s)"), ("608×1080", "Vertical 9:16 · 30 fps"), ("4 benchmarks", "WER table — lower is better"), ("8 hours", "Continuous-audio ceiling (slide claim)")],
        "s1_title": "At a glance",
        "s1_p": [
            "The video makes three claims. First, Google has released <b>Gemini Transcribe Live 1</b> (real-time streaming) and <b>Gemini Transcribe 1</b> (recorded-file transcription). Second, in the narration, that performance “came out quite good — better than things like ElevenLabs — and the word error rate also came out very well.” Third, it demonstrates live transcription, 8-hour transcription and word-level timestamps on screen.",
            "The table and copy are credited on screen to <code>blog.google</code> (shown pinned at the bottom). This page copies the numbers and screens as shown; it does not independently verify performance or availability.",
        ],
        "s1_claims_title": "What the video claims · how the page treats it",
        "s1_claims": table(
            ["Claim", "Evidence in the video", "How this page treats it"],
            [["Two models launched", "0:00–0:04 title card: “Introducing Gemini Transcribe Live 1 & Gemini Transcribe 1”", "Quoted"],
             ["“Better than ElevenLabs”", "0:06–0:08 narration — the table's third column is Scribe v3 Live", "Narration quote (the table compares against Scribe v3 Live)"],
             ["Noise-robustness WER", "0:04–0:10 table, 4 rows × 3 columns", "Copied verbatim, redrawn as SVG"],
             ["8-hour transcription · ~30% faster", "0:27–0:29 slide paragraph", "Slide claim (not verified)"],
             ["Word-level timestamps", "0:29–0:33 demo UI: a word shows 00:00:03.80–00:00:05.08", "Quoted from screen"]]
        ),
        "s2_title": "Three slides and two demos",
        "s2_p": [
            "The Short is split top and bottom: a slide screen above, a presenter at a microphone below. Across 33.5 seconds the screen changes five times: title card → noise-robustness table → live call transcription demo → 8-hour slide → word-timestamp demo.",
        ],
        "s2_tl_title": "Scene order",
        "s2_tl": [
            ("0:00–0:04", "Title card", "“Introducing Gemini Transcribe Live 1 & Gemini Transcribe 1” — original: Gemini sparkle on a purple-blue gradient (redrawn as SVG here)."),
            ("0:04–0:10", "Noise-robustness table", "Word error rate across four benchmarks: Clean Speech, Bg. Speech, Media Noise, Traffic Noise."),
            ("0:10–0:27", "Live call demo", "An airline priority-desk call transcribed live, with speaker chips, timestamps and a typing cursor."),
            ("0:27–0:29", "8-hour slide", "“Up to 8-hour transcription with word-level timestamps” paragraph plus a small app screenshot."),
            ("0:29–0:33", "Word-timestamp demo", "A single word (Somersetshire) highlighted with the range 00:00:03.80–00:00:05.08."),
        ],
        "s2_fig_cap": "<b>0:01</b> Title card — top 45 px black bar, Korean caption and presenter cropped out.",
        "s3_title": "The noise-robustness table: WER over four benchmarks",
        "s3_p": [
            "This is the table at 0:04–0:10. Its heading is <b>Noise Robustness</b> and its subhead reads “Streaming · WER · Lower is better” — word error rate under streaming conditions, where lower is better. The three columns are Gemini Transcribe Live 1, Gemini 3.5 Transcribe Live and Scribe v3 Live.",
            "<b>Gemini Transcribe Live 1</b> is lowest on all four rows. Against Gemini 3.5 Transcribe Live the gaps are 0.48–2.51 points; against Scribe v3 Live they are 5.94–18.65 points. The widest gap is Bg. Speech: 11.88 versus 30.53 for Scribe v3 Live.",
        ],
        "s3_svg_cap": "The video's table, redrawn — WER, lower is better. Values as shown; gridlines and highlighted column reconstructed.",
        "s3_svg_aria": "Grouped bar chart of noise-robustness WER: Clean Speech 10.34/10.82/19.09, Bg. Speech 11.88/14.39/30.53, Media Noise 11.18/12.21/21.36, Traffic Noise 13.78/14.88/19.72",
        "s3_fig_cap": "<b>0:05</b> The noise-robustness table as shown — top bar, caption and presenter cropped out.",
        "s3_table": table(["Benchmark", "Gemini Transcribe Live 1", "Gemini 3.5 Transcribe Live", "Scribe v3 Live"],
            [["Clean Speech", "10.34", "10.82", "19.09"],
             ["Bg. Speech", "11.88", "14.39", "30.53"],
             ["Media Noise", "11.18", "12.21", "21.36"],
             ["Traffic Noise", "13.78", "14.88", "19.72"]]),
        "s3_note": "Numbers are exactly as printed on the 0:05 and 0:08 slides. <b>The video does not state benchmark conditions</b>, so the figures cannot be reproduced here and this page ran no measurements. The narration says “better than things like ElevenLabs,” while the table's third column is labelled <b>Scribe v3 Live</b>; the link between those names is not written on screen.",
        "s4_title": "Live call transcription demo (0:10–0:27)",
        "s4_p": [
            "This is the longest scene. A UI transcribes an airline priority-desk call in real time, split by speaker. Each turn carries a timestamp on the left (0:00 · 0:03 · 0:09 · 0:14) and a speaker chip (<b>Maya · Priority Desk</b> in teal, <b>Caller · Mobile PSTN</b> in blue); the last turn ends in a typing cursor (|).",
        ],
        "s4_tbl": table(["Time", "Speaker chip", "Transcript shown on screen"],
            [["0:00", "Maya · Priority Desk", "Bramble Air priority desk, Maya speaking. How can I help?"],
             ["0:03", "Caller · Mobile PSTN", "Hi, Maya. My flight to Chicago just got canceled. Is there anything else leaving tonight?"],
             ["0:09", "Maya · Priority Desk", "Oh, sorry to hear that. Which flight were you on and have you got your booking reference?"],
             ["0:14", "Caller · Mobile PSTN", "It was flight 719."]]),
        "s4_fig_cap": "<b>0:25</b> Live transcription UI with four turns accumulated. Yellow demo-translation captions and the presenter are cropped out. By the timestamps, roughly 15 seconds of call are transcribed by the 0:14 mark.",
        "s4_note": "The call is an English demo scenario, with a separate yellow Korean translation caption layered on the narration (e.g. “시카고행 비행기가 방금 취소됐어요”, “예약 번호도 갖고 계세요?”). The auto-caption hears the last line as “781편”, but the screen says <b>flight 719</b> — the on-screen text is authoritative.",
        "s5_title": "8-hour transcription · word-level timestamps (0:27–0:29)",
        "s5_p": [
            "The slide title is <b>“Up to 8-hour transcription with word-level timestamps”</b>. The paragraph reads: “Meetings, earnings calls, and podcasts often run for hours. Gemini Transcribe 1 can handle continuous audio up to 8 hours long without losing track of the recording, processing pre-recorded audio ~30% faster than Gemini 3.5 Transcribe. Word-level timestamps let teams build synced captions, subtitle alignment, and compliance review tools out of the box.”",
            "Below the paragraph sits a small app UI screenshot (with a play button overlaid). The slide's numbers and wording appear to be taken from <code>blog.google</code> material; the video shows no measurement of its own.",
        ],
        "s5_fig_cap": "<b>0:27.8</b> 8-hour slide — paragraph and bottom UI screenshot. Blue narration caption and presenter cropped out.",
        "s5_note": "<b>Unverified claims:</b> “8 hours” and “~30% faster” are exactly the slide's values and were not measured here. The slide names the comparison model <b>Gemini 3.5 Transcribe</b> while the table labels it <b>Gemini 3.5 Transcribe Live</b>.",
        "s6_title": "Word-level timestamp demo (0:29–0:33)",
        "s6_p": [
            "The final scene shows a UI where clicking a word in a transcript displays its start and end time. A green pill at the top reads <b>“Somersetshire” · 00:00:03.80 - 00:00:05.08</b>; the word is underlined in green with a <b>00:00:03.80</b> chip above it. A <b>00:00:01</b> chip on the first line shows a line-level time as well.",
        ],
        "s6_tbl": table(["Screen element", "Value shown", "Reading"],
            [["Top green pill", "“Somersetshire” · 00:00:03.80 – 00:00:05.08", "Start and end time of the selected word"],
             ["Chip above word", "00:00:03.80", "Where that word begins"],
             ["Chip on first line", "00:00:01", "Time of the first line"],
             ["Highlight", "Somersetshire underline", "Word-aligned segment"],
             ["Body text", "Sir Walter Elliot of Kellynch Hall in Somersetshire, was a man who for his own amusement never took up any book but the Baronetage. …", "Demo English passage (opening paragraph of a novel)"]]
        ),
        "s6_fig_cap": "<b>0:32.5</b> Word-timestamp demo — Somersetshire marked 00:00:03.80–00:00:05.08. Blue caption and presenter cropped out.",
        "s6_note": "The caption underneath says “딱딱 정확하게 맞춰 가지고” (“locking it on precisely”). The only timestamps shown are 00:00:03.80–00:00:05.08 for this word; timestamps for other words do not appear in the video.",
        "s7_title": "How it is made, and specs",
        "s7_p": [
            "The format is a 9:16 vertical Short (608×1080, 30 fps). Roughly the top 60% is the slide/demo band; below it the presenter sits in front of a bookshelf with a microphone. There are two caption layers — <b>blue captions</b> for the narration and <b>yellow captions</b> translating the demo call. A fixed <code>출처 : blog.google</code> credit sits at the very bottom.",
        ],
        "s7_diag_cap": "Vertical-Short anatomy — from the top: slide band, blue narration caption, presenter band, credit line.",
        "s7_diag_aria": "Vertical 9:16 Short layout diagram: slide band at top, blue narration caption below it, presenter at the bottom, credit line at the very bottom",
        "s7_diag_labels": [
            ["slide band", "Slide / UI demo (top, about 60%)", "var(--paper-2)"],
            ["caption", "Blue = narration; yellow = demo translation", "var(--accent)"],
            ["presenter", "Talking head + microphone (bottom)", "var(--ink-3)"],
            ["credit", "Fixed credit “출처 : blog.google”", "var(--accent-2)"],
            ["caption bottom", "Crop rule: no people, no captions", "var(--rule)"],
        ],
        "s7_metrics_title": "rea-video automatic breakdown",
        "s7_metrics": table(["Item", "Value"],
            [["Runtime · size · fps", "33.53 s · 608×1080 · 30 fps (9:16)"],
             ["Shots", "5 (0.0–4.2 / 4.2–10.0 / 10.0–27.1 / 27.1–29.5 / 29.5–33.5 s)"],
             ["Auto production guess", "CG/3D 83% · code/template 17% — confidence 0.412 (pixel statistics only, no VLM)"],
             ["Overlay detection", "Subtitles · title · text labels"],
             ["Audio", "Voice 64% of duration · no sustained music bed · 4 SFX candidates (all low-confidence signal candidates) · loudness -14.9 dBFS"],
             ["Voice guess", "Pitch ~212 Hz (female-leaning) · TTS or human unconfirmed"]]
        ),
        "s7_note": "<b>The automatic classification is only a hint.</b> The five scenes are actually slide screens plus a presenter talking head, but the pixel-statistics classifier read the slide cards as 3D/code renders (confidence 0.412). Because the presenter cuts show a person, the page ships no video frames at all — every screen is an SVG redraw with no photo or person (portrait rights).",
        "s8_title": "Sources and caveats",
        "s8_p": [
            "Original video: <a href='https://www.youtube.com/shorts/aNhTmFN3EiY' target='_blank' rel='noopener'>https://www.youtube.com/shorts/aNhTmFN3EiY</a> — 조코딩 JoCoding, “일레븐랩스 잡아버린 구글 음성인식 ㄷㄷ”, published 2026.12.17, 33.5 s.",
            "Source credited in the video: <code>blog.google</code> (pinned at the bottom). The description links JoCoding's book, AX consulting and JoCoHunt, and carries #Gemini #음성인식 #구글.",
            "This page is an unofficial study teardown, unaffiliated with Google or JoCoding. Table values, on-screen copy and narration are transcribed from the video; model performance, availability and benchmark conditions were not independently verified.",
            "Every screen is an SVG redraw of the video's slides and UI, with no photo or person in it (portrait rights). The original mp4 is not hosted here; the page will be taken down on a rights holder's request.",
        ],
        "footer_left": "Source video: <a href='https://www.youtube.com/shorts/aNhTmFN3EiY' target='_blank' rel='noopener'>조코딩 JoCoding</a><br>Teardown: rea-video · Notes: dogebi",
        "footer_right": "Figures are quoted from the video and not independently verified.<br>2026.12.18 · snapshot",
        's2_fig_cap': '<b>0:01</b> Title card — the screen redrawn as SVG, no photo. Top bar, Korean caption and presenter omitted.',
        's2_fig_alt': 'Redrawn title card: Introducing Gemini Transcribe Live 1 & Gemini Transcribe 1',
        's3_fig_cap': '<b>0:05</b> The noise-robustness table screen — redrawn as SVG, no photo or person.',
        's3_fig_alt': 'Redrawn Noise Robustness table: four benchmarks × three systems WER',
        's4_fig_cap': '<b>0:25</b> Live transcription UI with four turns accumulated, redrawn as SVG. By the timestamps, roughly 15 seconds of call are transcribed by the 0:14 mark.',
        's4_fig_alt': 'Redrawn live call transcription UI: four turns with timecodes, speaker chips and English speech',
        's5_fig_cap': '<b>0:27.8</b> 8-hour slide — paragraph and bottom UI redrawn as SVG; the caption and presenter below are omitted.',
        's5_fig_alt': 'Redrawn 8-hour slide: Up to 8-hour transcription with word-level timestamps paragraph and abstract UI card',
        's6_fig_cap': '<b>0:32.5</b> Word-timestamp demo — Somersetshire marked 00:00:03.80–00:00:05.08, redrawn as SVG without caption or presenter.',
        's6_fig_alt': 'Redrawn word-timestamp demo: Somersetshire 00:00:03.80–00:00:05.08 highlight',
    },
    "zh": {
        "lang": "zh", "name": "中文", "home": "../", "prefix": "../",
        "title": "把 ElevenLabs 比下去的谷歌语音识别——34 秒短视频拆解",
        "desc": "조코딩 34 秒竖屏短视频逐镜头拆解：谷歌 Gemini Transcribe Live 1 与 Gemini Transcribe 1、噪声鲁棒性 WER 表、实时通话转写与词级时间戳演示。",
        "topbar": "视频拆解笔记 / 2026.12.18",
        "kicker": "短视频拆解 · Gemini Transcribe · WER",
        "h1": "34 秒，<br>三个语音模型<br><em>一张表</em>",
        "lede": "这是 조코딩 于 2026 年 12 月 17 日发布的 34 秒竖屏短视频，介绍谷歌的 <b>Gemini Transcribe Live 1</b> 与 <b>Gemini Transcribe 1</b>。画面在 3 张幻灯片（标题卡、噪声鲁棒性表、8 小时/词级时间戳）与 2 段界面演示（实时通话转写、词级时间戳）之间切换。本页按镜头转述片中的表格、文案与界面，并重新绘制了数据图。",
        "meta": [
            ("原视频", "조코딩 JoCoding<br>「일레븐랩스 잡아버린 구글 음성인식 ㄷㄷ」（Shorts）"),
            ("发布", "2026.12.17 · 5,679 次观看（抓取时）"),
            ("视频", "0:34（33.5 秒）· 608×1080 30fps · 竖屏 9:16"),
            ("画面标注来源", "blog.google（视频底部固定显示）"),
        ],
        "toc": ["速览", "3 张幻灯片与 2 段演示", "噪声鲁棒性表", "实时通话转写演示", "8 小时·词级时间戳", "词级时间戳演示", "制作方式", "来源"],
        "kpis": [("0:34", "片长（33.5 秒）"), ("608×1080", "竖屏 9:16 · 30fps"), ("4 项基准", "WER 表——越低越好"), ("8 小时", "连续音频上限（幻灯片主张）")],
        "s1_title": "速览",
        "s1_p": [
            "视频有三层主张。第一，谷歌发布了 <b>Gemini Transcribe Live 1</b>（实时流式）与 <b>Gemini Transcribe 1</b>（录音文件转写）。第二，旁白称其“性能相当不错，比 ElevenLabs 之类还要好，词错误率也表现得非常好”。第三，用演示画面展示实时转写、8 小时转写与词级时间戳。",
            "表格与文案的画面来源标注为底部固定的 <code>blog.google</code>。本页只照录片中数字与画面，未独立验证模型性能与可用性。",
        ],
        "s1_claims_title": "视频主张 · 本页处理方式",
        "s1_claims": table(
            ["主张", "片中依据", "本页处理"],
            [["发布两个模型", "0:00–0:04 标题卡“Introducing Gemini Transcribe Live 1 & Gemini Transcribe 1”", "引用画面"],
             ["“比 ElevenLabs 强”", "0:06–0:08 旁白——表格第三列是 Scribe v3 Live", "引用旁白（表格对比对象为 Scribe v3 Live）"],
             ["噪声鲁棒性 WER", "0:04–0:10 表格 4 行 × 3 列", "照录数值并重绘为 SVG"],
             ["8 小时转写 · 快约 30%", "0:27–0:29 幻灯片段落", "幻灯片主张（未验证）"],
             ["词级时间戳", "0:29–0:33 演示界面：单词显示 00:00:03.80–00:00:05.08", "引用画面"]]
        ),
        "s2_title": "3 张幻灯片与 2 段演示",
        "s2_p": [
            "短视频采用上下分屏：上方是幻灯片画面，下方是麦克风前的讲述者。33.5 秒内画面切换五次：标题卡 → 噪声鲁棒性表 → 实时通话转写演示 → 8 小时幻灯片 → 词级时间戳演示。",
        ],
        "s2_tl_title": "镜头顺序",
        "s2_tl": [
            ("0:00–0:04", "标题卡", "“Introducing Gemini Transcribe Live 1 & Gemini Transcribe 1”——原画面为紫蓝渐变底上的 Gemini 星标（本页为 SVG 重绘）。"),
            ("0:04–0:10", "噪声鲁棒性表", "Clean Speech、Bg. Speech、Media Noise、Traffic Noise 四项基准的 WER 对比。"),
            ("0:10–0:27", "实时通话转写演示", "航空公司优先服务台通话实时转写，带说话人标签、时间码与打字光标。"),
            ("0:27–0:29", "8 小时幻灯片", "“Up to 8-hour transcription with word-level timestamps”段落配一张小型应用界面截图。"),
            ("0:29–0:33", "词级时间戳演示", "单个单词（Somersetshire）高亮并标出 00:00:03.80–00:00:05.08。"),
        ],
        "s2_fig_cap": "<b>0:01</b> 标题卡——顶部 45px 黑边、韩文字幕与讲述者均已裁掉。",
        "s3_title": "噪声鲁棒性表：四项基准的 WER",
        "s3_p": [
            "这是片中 0:04–0:10 的表格。标题 <b>Noise Robustness</b>，副标题“Streaming · WER · Lower is better”——流式条件下的词错误率，越低越好。三列分别是 Gemini Transcribe Live 1、Gemini 3.5 Transcribe Live 与 Scribe v3 Live。",
            "四行中都是 <b>Gemini Transcribe Live 1</b> 最低。与 Gemini 3.5 Transcribe Live 相差 0.48–2.51 分，与 Scribe v3 Live 相差 5.94–18.65 分。差距最大的是背景语音（Bg. Speech）：11.88 对 30.53。",
        ],
        "s3_svg_cap": "按片中表格重绘——WER，越低越好。数值照录，网格线与高亮列由本页重构。",
        "s3_svg_aria": "噪声鲁棒性 WER 分组柱状图：清晰语音 10.34/10.82/19.09，背景语音 11.88/14.39/30.53，媒体噪声 11.18/12.21/21.36，交通噪声 13.78/14.88/19.72",
        "s3_fig_cap": "<b>0:05</b> 片中的噪声鲁棒性表画面——顶部黑边、字幕与讲述者已裁掉。",
        "s3_table": table(["基准", "Gemini Transcribe Live 1", "Gemini 3.5 Transcribe Live", "Scribe v3 Live"],
            [["Clean Speech", "10.34", "10.82", "19.09"],
             ["Bg. Speech", "11.88", "14.39", "30.53"],
             ["Media Noise", "11.18", "12.21", "21.36"],
             ["Traffic Noise", "13.78", "14.88", "19.72"]]),
        "s3_note": "数值与 0:05、0:08 画面完全一致。<b>视频没有给出基准名称与测试条件</b>，因此无法复现，本页也没有另行测量。旁白说“比 ElevenLabs 之类还要好”，而表格第三列标注的是 <b>Scribe v3 Live</b>，两者的名称对应关系画面中并未写明。",
        "s4_title": "实时通话转写演示（0:10–0:27）",
        "s4_p": [
            "这是全片最长的镜头。界面实时转写一段航空公司优先服务台通话，并按说话人分段。每条发言左侧有时间码（0:00 · 0:03 · 0:09 · 0:14），旁边是说话人标签（<b>Maya · Priority Desk</b> 青色，<b>Caller · Mobile PSTN</b> 蓝色）；最后一条末尾有打字光标（|）。",
        ],
        "s4_tbl": table(["时间码", "说话人标签", "画面转写文本"],
            [["0:00", "Maya · Priority Desk", "Bramble Air priority desk, Maya speaking. How can I help?"],
             ["0:03", "Caller · Mobile PSTN", "Hi, Maya. My flight to Chicago just got canceled. Is there anything else leaving tonight?"],
             ["0:09", "Maya · Priority Desk", "Oh, sorry to hear that. Which flight were you on and have you got your booking reference?"],
             ["0:14", "Caller · Mobile PSTN", "It was flight 719."]]),
        "s4_fig_cap": "<b>0:25</b> 实时转写界面，已累积四轮发言。黄色演示翻译字幕与讲述者已裁掉。按时间码估算，到 0:14 时约 15 秒通话已完成转写。",
        "s4_note": "通话是英文演示脚本，旁白之上另叠一层黄色韩文翻译字幕（如“시카고행 비행기가 방금 취소됐어요”“예약 번호도 갖고 계세요?”）。自动字幕把最后一句听成“781편”，但画面显示 <b>flight 719</b>——以画面文字为准。",
        "s5_title": "8 小时转写 · 词级时间戳（0:27–0:29）",
        "s5_p": [
            "幻灯片标题为 <b>“Up to 8-hour transcription with word-level timestamps”</b>。段落写道：会议、财报电话会和播客常常持续数小时；Gemini Transcribe 1 可处理最长 8 小时的连续音频而不丢失录音进度，预处理录音比 Gemini 3.5 Transcribe 快约 30%；词级时间戳可直接用来构建同步字幕、字幕对齐与合规审查工具。",
            "段落下方是一张小型应用界面截图（上面叠着播放按钮）。该页数字与文案看起来取自 <code>blog.google</code> 资料，视频本身没有展示测量过程。",
        ],
        "s5_fig_cap": "<b>0:27.8</b> 8 小时幻灯片——段落与底部界面截图。下方蓝色旁白字幕与讲述者已裁掉。",
        "s5_note": "<b>未经核实的说法：</b>“8 小时”“快约 30%”只是幻灯片上的数值，本页未做测量。对比模型名称在幻灯片写作 <b>Gemini 3.5 Transcribe</b>，在表格中写作 <b>Gemini 3.5 Transcribe Live</b>。",
        "s6_title": "词级时间戳演示（0:29–0:33）",
        "s6_p": [
            "最后一个镜头展示点击转写文本中的单词后显示起止时间的界面。顶部绿色胶囊写着 <b>“Somersetshire” · 00:00:03.80 - 00:00:05.08</b>；正文中该词绿色下划线，上方有 <b>00:00:03.80</b> 小标签。第一行上方还有 <b>00:00:01</b> 标签，同时给出整行时间。",
        ],
        "s6_tbl": table(["界面元素", "显示值", "读法"],
            [["顶部绿色胶囊", "“Somersetshire” · 00:00:03.80 – 00:00:05.08", "所选单词的开始与结束时间"],
             ["单词上方标签", "00:00:03.80", "该单词开始的位置"],
             ["首行标签", "00:00:01", "首行的起始时间"],
             ["高亮", "Somersetshire 下划线", "按词对齐的区间"],
             ["正文", "Sir Walter Elliot of Kellynch Hall in Somersetshire, was a man who for his own amusement never took up any book but the Baronetage. …", "演示用英文段落（小说开篇）"]]
        ),
        "s6_fig_cap": "<b>0:32.5</b> 词级时间戳演示——Somersetshire 标注 00:00:03.80–00:00:05.08。蓝色字幕与讲述者已裁掉。",
        "s6_note": "下方字幕说“딱딱 정확하게 맞춰 가지고”（对得极其精确）。画面中只出现 00:00:03.80–00:00:05.08 这两个时间值，其他单词的时间戳未在片中显示。",
        "s7_title": "制作方式与规格",
        "s7_p": [
            "格式为 9:16 竖屏短视频（608×1080，30fps）。上方约 60% 是幻灯片/演示，下方是书架前、麦克风边的讲述者。字幕有两层——<b>蓝色字幕</b>是旁白，<b>黄色字幕</b>是演示通话的翻译。最底部固定显示 <code>출처 : blog.google</code>。",
        ],
        "s7_diag_cap": "竖屏短视频画面结构——自上而下：幻灯片带、蓝色旁白字幕、讲述者带、来源标注。",
        "s7_diag_aria": "9:16 竖屏短视频布局示意图：上方幻灯片带，其下蓝色旁白字幕，底部讲述者，最底部来源标注",
        "s7_diag_labels": [
            ["slide band", "幻灯片 / 界面演示（上方，约 60%）", "var(--paper-2)"],
            ["caption", "蓝色 = 旁白；黄色 = 演示翻译", "var(--accent)"],
            ["presenter", "讲述者 + 麦克风（下方）", "var(--ink-3)"],
            ["credit", "固定标注“출처 : blog.google”", "var(--accent-2)"],
            ["caption bottom", "裁剪规则：不保留人物与字幕", "var(--rule)"],
        ],
        "s7_metrics_title": "rea-video 自动分解结果",
        "s7_metrics": table(["项目", "数值"],
            [["时长 · 分辨率 · 帧率", "33.53 秒 · 608×1080 · 30fps（9:16）"],
             ["镜头数", "5 个（0.0–4.2 / 4.2–10.0 / 10.0–27.1 / 27.1–29.5 / 29.5–33.5 秒）"],
             ["自动推断制作方式", "CG/3D 83% · 代码/模板 17%——置信度 0.412（仅像素统计，未用 VLM）"],
             ["检测到的叠加层", "字幕 · 标题 · 文字标签"],
             ["音频", "人声占 64% 时长 · 无持续背景音乐 · 4 个音效候选（均为低置信信号候选）· 响度 -14.9 dBFS"],
             ["人声推断", "音高约 212Hz（偏女声）· 是否 TTS 未确定"]]
        ),
        "s7_note": "<b>自动分类仅供参考。</b>五个镜头实际是幻灯片画面加讲述者上下分屏，但像素统计分类器把幻灯片卡片判成了 3D/代码渲染（置信度 0.412）。讲述者镜头含人物，因此本页不放入任何视频帧，所有画面都重绘为无照片、无人物的 SVG（肖像权）。",
        "s8_title": "来源与免责",
        "s8_p": [
            "原视频：<a href='https://www.youtube.com/shorts/aNhTmFN3EiY' target='_blank' rel='noopener'>https://www.youtube.com/shorts/aNhTmFN3EiY</a>——조코딩 JoCoding，「일레븐랩스 잡아버린 구글 음성인식 ㄷㄷ」，2026.12.17 发布，33.5 秒。",
            "片中标注来源：<code>blog.google</code>（画面底部固定显示）。视频简介含 조코딩 的书籍、AX 咨询与 JoCoHunt 链接，以及话题标签 #Gemini #음성인식 #구글。",
            "本页为学习目的的非官方拆解，与谷歌及 조코딩 无关。表格数值、画面文案与旁白均转述自视频，未独立验证模型性能、可用性与基准条件。",
            "所有画面都是将视频中的幻灯片与界面重绘的无照片、无人物 SVG（肖像权）。本网站不托管原 mp4；如权利方提出要求，将停止发布本页。",
        ],
        "footer_left": "原视频：<a href='https://www.youtube.com/shorts/aNhTmFN3EiY' target='_blank' rel='noopener'>조코딩 JoCoding</a><br>拆解：rea-video · 整理：dogebi",
        "footer_right": "数值引用自视频画面，未经独立验证。<br>2026.12.18 · 快照",
        's2_fig_cap': '<b>0:01</b> 标题卡——以 SVG 重画画面，无照片。未放入顶部黑边、韩文字幕与讲述者。',
        's2_fig_alt': '标题卡重绘：Introducing Gemini Transcribe Live 1 & Gemini Transcribe 1',
        's3_fig_cap': '<b>0:05</b> 片中的噪声鲁棒性表画面——以 SVG 重画，无照片、无人物。',
        's3_fig_alt': 'Noise Robustness 表重绘：四个基准 × 三个系统的 WER',
        's4_fig_cap': '<b>0:25</b> 实时转写界面，已累积四轮发言，以 SVG 重画。按时间码估算，到 0:14 时约 15 秒通话已完成转写。',
        's4_fig_alt': '实时通话转写界面重绘：四轮发言的时间码、说话人标签与英文台词',
        's5_fig_cap': '<b>0:27.8</b> 8 小时幻灯片——段落与底部界面以 SVG 重画；未放入字幕与讲述者。',
        's5_fig_alt': '8 小时幻灯片重绘：Up to 8-hour transcription with word-level timestamps 段落与抽象界面卡',
        's6_fig_cap': '<b>0:32.5</b> 词级时间戳演示——Somersetshire 标注 00:00:03.80–00:00:05.08，以 SVG 重画，无字幕与讲述者。',
        's6_fig_alt': '词级时间戳演示重绘：Somersetshire 00:00:03.80–00:00:05.08 高亮',
    },
    "ja": {
        "lang": "ja", "name": "日本語", "home": "../", "prefix": "../",
        "title": "ElevenLabs を上回った Google の音声認識 — 34 秒ショートの解剖",
        "desc": "조코딩 の 34 秒縦型ショートをショットごとに解剖：Google の Gemini Transcribe Live 1・Gemini Transcribe 1、ノイズ耐性 WER 表、ライブ通話文字起こしと単語タイムスタンプのデモ。",
        "topbar": "動画解剖ノート / 2026.12.18",
        "kicker": "ショート解剖 · Gemini Transcribe · WER",
        "h1": "34 秒で<br>3 つの音声モデルを<br><em>1 つの表に</em>",
        "lede": "조코딩 が 2026 年 12 月 17 日に公開した 34 秒の縦型ショートです。Google の <b>Gemini Transcribe Live 1</b> と <b>Gemini Transcribe 1</b> を紹介し、スライド 3 枚（タイトル、ノイズ耐性の表、8 時間・単語タイムスタンプ）と UI デモ 2 本（ライブ通話文字起こし、単語タイムスタンプ）を交互に見せます。本ページは動画に出てくる表・文言・画面をシーンごとに書き起こし、グラフを描き直しました。",
        "meta": [
            ("元動画", "조코딩 JoCoding<br>「일레븐랩스 잡아버린 구글 음성인식 ㄷㄷ」（Shorts）"),
            ("公開", "2026.12.17 · 5,679 回視聴（取得時点）"),
            ("動画", "0:34（33.5 秒）· 608×1080 30fps · 縦 9:16"),
            ("画面クレジット", "blog.google（動画下部に固定表示）"),
        ],
        "toc": ["ひと目で", "スライド 3 枚とデモ 2 本", "ノイズ耐性の表", "ライブ通話デモ", "8 時間・単語タイムスタンプ", "単語タイムスタンプのデモ", "制作方法", "出典"],
        "kpis": [("0:34", "尺（33.5 秒）"), ("608×1080", "縦 9:16 · 30fps"), ("4 ベンチマーク", "WER 表 — 低いほど良い"), ("8 時間", "連続音声の上限（スライドの主張）")],
        "s1_title": "ひと目で",
        "s1_p": [
            "動画の主張は 3 つです。第一に、Google が <b>Gemini Transcribe Live 1</b>（リアルタイム配信）と <b>Gemini Transcribe 1</b>（録音ファイルの文字起こし）を公開したこと。第二に、ナレーションによれば「性能がかなり良く、ElevenLabs のようなものより良く、単語誤り率も非常によく出た」こと。第三に、ライブ文字起こし・8 時間文字起こし・単語単位タイムスタンプを画面で見せることです。",
            "表と文言のクレジットは、動画下部に固定表示される <code>blog.google</code> です。本ページは動画の数字と画面を写しただけで、モデルの性能と提供状況を独自に検証していません。",
        ],
        "s1_claims_title": "動画の主張 · 本ページでの扱い",
        "s1_claims": table(
            ["主張", "動画内の根拠", "本ページの扱い"],
            [["2 モデルを公開", "0:00–0:04 タイトルカード「Introducing Gemini Transcribe Live 1 & Gemini Transcribe 1」", "画面を引用"],
             ["「ElevenLabs より良い」", "0:06–0:08 ナレーション — 表の 3 列目は Scribe v3 Live", "ナレーションを引用（比較対象は Scribe v3 Live）"],
             ["ノイズ耐性 WER", "0:04–0:10 表 4 行 × 3 列", "数値をそのまま記載し SVG で再作成"],
             ["8 時間文字起こし・約 30% 高速", "0:27–0:29 スライドの段落", "スライドの主張（未検証）"],
             ["単語単位タイムスタンプ", "0:29–0:33 デモ UI：単語に 00:00:03.80–00:00:05.08", "画面を引用"]]
        ),
        "s2_title": "スライド 3 枚とデモ 2 本",
        "s2_p": [
            "ショートは上下 2 段で、上にスライド画面、下にマイク前の話者が座ります。33.5 秒のあいだに画面は 5 回切り替わります：タイトルカード → ノイズ耐性の表 → ライブ通話デモ → 8 時間スライド → 単語タイムスタンプのデモ。",
        ],
        "s2_tl_title": "シーンの順序",
        "s2_tl": [
            ("0:00–0:04", "タイトルカード", "「Introducing Gemini Transcribe Live 1 & Gemini Transcribe 1」— 元は紫と青のグラデーションに Gemini のスパークル（本ページは SVG 再現）。"),
            ("0:04–0:10", "ノイズ耐性の表", "Clean Speech・Bg. Speech・Media Noise・Traffic Noise の 4 ベンチマークの WER 比較。"),
            ("0:10–0:27", "ライブ通話デモ", "航空会社の優先デスク通話が、話者チップ・タイムコード・入力カーソル付きでリアルタイム文字起こし。"),
            ("0:27–0:29", "8 時間スライド", "「Up to 8-hour transcription with word-level timestamps」の段落と小さなアプリ画面。" ),
            ("0:29–0:33", "単語タイムスタンプのデモ", "1 語（Somersetshire）に 00:00:03.80–00:00:05.08 の区間がハイライト表示。"),
        ],
        "s2_fig_cap": "<b>0:01</b> タイトルカード — 上部 45px の黒帯・韓国語字幕・話者は切り落としました。",
        "s3_title": "ノイズ耐性の表：4 ベンチマークの WER",
        "s3_p": [
            "動画 0:04–0:10 の表です。見出しは <b>Noise Robustness</b>、副題は「Streaming · WER · Lower is better」— 配信条件での単語誤り率で、低いほど良い指標です。3 列は Gemini Transcribe Live 1、Gemini 3.5 Transcribe Live、Scribe v3 Live。",
            "4 行すべてで <b>Gemini Transcribe Live 1</b> が最も低い数値です。Gemini 3.5 Transcribe Live との差は 0.48–2.51 ポイント、Scribe v3 Live との差は 5.94–18.65 ポイント。最大の差は背景音声（Bg. Speech）で、11.88 対 30.53 です。",
        ],
        "s3_svg_cap": "動画の表を描き直したもの — WER、低いほど良い。数値は画面どおり、枠線と強調列は再構成。",
        "s3_svg_aria": "ノイズ耐性 WER のグループ棒グラフ：クリーン音声 10.34/10.82/19.09、背景音声 11.88/14.39/30.53、メディアノイズ 11.18/12.21/21.36、交通ノイズ 13.78/14.88/19.72",
        "s3_fig_cap": "<b>0:05</b> 動画のノイズ耐性の表画面 — 上部の黒帯・字幕・話者は切り落としています。",
        "s3_table": table(["ベンチマーク", "Gemini Transcribe Live 1", "Gemini 3.5 Transcribe Live", "Scribe v3 Live"],
            [["Clean Speech", "10.34", "10.82", "19.09"],
             ["Bg. Speech", "11.88", "14.39", "30.53"],
             ["Media Noise", "11.18", "12.21", "21.36"],
             ["Traffic Noise", "13.78", "14.88", "19.72"]]),
        "s3_note": "数値は 0:05・0:08 の画面表示どおりです。<b>動画はベンチマーク名と測定条件を示していない</b>ため再現できず、本ページも別途測定していません。ナレーションは「ElevenLabs のようなものより良い」と言いますが、表の 3 列目の名前は <b>Scribe v3 Live</b> で、両者の対応は画面に書かれていません。",
        "s4_title": "ライブ通話文字起こしのデモ（0:10–0:27）",
        "s4_p": [
            "動画で最も長いシーンです。航空会社の優先デスクの通話を、話者ごとに分けてリアルタイム文字起こしする UI を見せます。各発話には左にタイムコード（0:00 · 0:03 · 0:09 · 0:14）、話者チップ（<b>Maya · Priority Desk</b> は青緑、<b>Caller · Mobile PSTN</b> は青）、最後の発話には入力カーソル（|）が付きます。",
        ],
        "s4_tbl": table(["タイムコード", "話者チップ", "画面の文字起こし"],
            [["0:00", "Maya · Priority Desk", "Bramble Air priority desk, Maya speaking. How can I help?"],
             ["0:03", "Caller · Mobile PSTN", "Hi, Maya. My flight to Chicago just got canceled. Is there anything else leaving tonight?"],
             ["0:09", "Maya · Priority Desk", "Oh, sorry to hear that. Which flight were you on and have you got your booking reference?"],
             ["0:14", "Caller · Mobile PSTN", "It was flight 719."]]),
        "s4_fig_cap": "<b>0:25</b> ライブ文字起こし UI — 4 ターン分が蓄積された画面。黄色のデモ翻訳字幕と話者は切り落としています。タイムコードから見て、0:14 の時点で約 15 秒の通話が文字起こし済みです。",
        "s4_note": "通話はデモ用の英語シナリオで、韓国語のナレーションに別レイヤーの黄色字幕が翻訳を付けます（例：「시카고행 비행기가 방금 취소됐어요」「예약 번호도 갖고 계세요?」）。自動字幕は最後の行を「781편」と聞き取りますが、画面は <b>flight 719</b> と表示します — 画面の文字が優先です。",
        "s5_title": "8 時間文字起こし · 単語単位タイムスタンプ（0:27–0:29）",
        "s5_p": [
            "スライドの見出しは <b>「Up to 8-hour transcription with word-level timestamps」</b>。段落は、会議・決算説明会・ポッドキャストは数時間に及ぶことが多く、Gemini Transcribe 1 は最大 8 時間の連続音声を記録の流れを失わずに処理し、事前録音の音声を Gemini 3.5 Transcribe より約 30% 速く処理すると述べます。単語単位タイムスタンプで同期字幕・字幕整列・コンプライアンス確認ツールをそのまま作れる、としています。",
            "段落の下には小さなアプリ画面のスクリーンショットがあります（再生ボタンが重なって見えます）。このスライドの数字と文言は <code>blog.google</code> の資料を写したものに見え、動画自体は測定を示していません。",
        ],
        "s5_fig_cap": "<b>0:27.8</b> 8 時間スライド — 段落と下部の UI スクリーンショット。青いナレーション字幕と話者は切り落としています。",
        "s5_note": "<b>未検証の主張：</b>「8 時間」「約 30% 高速」はスライド記載の値そのままで、本ページでは測定していません。比較モデル名はスライドでは <b>Gemini 3.5 Transcribe</b>、表では <b>Gemini 3.5 Transcribe Live</b> と表記されています。",
        "s6_title": "単語単位タイムスタンプのデモ（0:29–0:33）",
        "s6_p": [
            "最後のシーンは、文字起こし文中の単語を指すと開始・終了時刻が表示される UI です。上部の緑のピルには <b>「Somersetshire」· 00:00:03.80 - 00:00:05.08</b>、本文ではその単語が緑の下線で強調され、上に <b>00:00:03.80</b> のチップが付きます。1 行目には <b>00:00:01</b> のチップもあり、行の時刻も示します。",
        ],
        "s6_tbl": table(["画面要素", "表示値", "読み方"],
            [["上部の緑のピル", "「Somersetshire」· 00:00:03.80 – 00:00:05.08", "選択した単語の開始・終了時刻"],
             ["単語上のチップ", "00:00:03.80", "その単語が始まる位置"],
             ["1 行目のチップ", "00:00:01", "1 行目（文頭）の時刻"],
             ["ハイライト", "Somersetshire の下線", "単語単位で揃えた区間"],
             ["本文", "Sir Walter Elliot of Kellynch Hall in Somersetshire, was a man who for his own amusement never took up any book but the Baronetage. …", "デモ用の英語文章（小説の冒頭）"]]
        ),
        "s6_fig_cap": "<b>0:32.5</b> 単語タイムスタンプのデモ — Somersetshire に 00:00:03.80–00:00:05.08 を表示。青い字幕と話者は切り落としています。",
        "s6_note": "下部の字幕は「딱딱 정확하게 맞춰 가지고」（ぴたりと正確に合わせて）と言います。画面に出る時刻は 00:00:03.80–00:00:05.08 の 2 値だけで、他の単語のタイムスタンプは動画にありません。",
        "s7_title": "制作方法とスペック",
        "s7_p": [
            "形式は 9:16 の縦型ショート（608×1080、30fps）。上部約 60% がスライド/デモ、下部に本棚を背景にマイク前の話者が座ります。字幕は 2 層です — <b>青い字幕</b>はナレーション、<b>黄色い字幕</b>はデモ通話の翻訳。最下部には <code>출처 : blog.google</code> が固定表示されます。",
        ],
        "s7_diag_cap": "縦型ショートの画面構成 — 上からスライド帯、青いナレーション字幕、話者帯、クレジット表示。",
        "s7_diag_aria": "9:16 縦型ショートのレイアウト図：上部にスライド帯、その下に青いナレーション字幕、下部に話者、最下部にクレジット",
        "s7_diag_labels": [
            ["slide band", "スライド / UI デモ（上部、約 60%）", "var(--paper-2)"],
            ["caption", "青 = ナレーション、黄 = デモ翻訳", "var(--accent)"],
            ["presenter", "話者 + マイク（下部）", "var(--ink-3)"],
            ["credit", "固定表示「출처 : blog.google」", "var(--accent-2)"],
            ["caption bottom", "切り抜き規則：人物・字幕は入れない", "var(--rule)"],
        ],
        "s7_metrics_title": "rea-video の自動分解結果",
        "s7_metrics": table(["項目", "値"],
            [["尺 · 解像度 · fps", "33.53 秒 · 608×1080 · 30fps（9:16）"],
             ["ショット数", "5（0.0–4.2 / 4.2–10.0 / 10.0–27.1 / 27.1–29.5 / 29.5–33.5 秒）"],
             ["制作方法の自動推定", "CG/3D 83% · コード/テンプレート 17% — 信頼度 0.412（画素統計のみ、VLM 未使用）"],
             ["検出したオーバーレイ", "字幕 · タイトル · テキストラベル"],
             ["音声", "音声 64% の区間 · 持続的な音楽なし · SFX 候補 4 件（すべて低信頼の信号候補）· ラウドネス -14.9 dBFS"],
             ["声の推定", "ピッチ約 212Hz（女性寄り）· TTS かどうかは未確定"]]
        ),
        "s7_note": "<b>自動分類はあくまで参考です。</b>5 シーンは実際にはスライド画面＋話者のトーキングヘッドですが、画素統計ベースの分類器はスライドカードを 3D/コードレンダーと判定しました（信頼度 0.412）。話者のカットには人物が出るため、本ページは動画フレームを一切使わず、すべての画面を写真・人物なしの SVG で描き直しています（肖像権）。",
        "s8_title": "出典・免責",
        "s8_p": [
            "元動画：<a href='https://www.youtube.com/shorts/aNhTmFN3EiY' target='_blank' rel='noopener'>https://www.youtube.com/shorts/aNhTmFN3EiY</a> — 조코딩 JoCoding、「일레븐랩스 잡아버린 구글 음성인식 ㄷㄷ」、2026.12.17 公開、33.5 秒。",
            "動画内のクレジット：<code>blog.google</code>（下部に固定表示）。説明欄には 조코딩 の書籍・AX コンサル・JoCoHunt のリンクと #Gemini #음성인식 #구글 のハッシュタグがあります。",
            "本ページは学習目的の非公式な解剖で、Google や 조코딩 とは関係ありません。表の数値・画面文言・ナレーションは動画からの転記で、モデルの性能・提供状況・ベンチマーク条件は独自に検証していません。",
            "すべての画面は動画のスライド・UI を写真・人物なしで SVG に描き直したものです（肖像権）。元の mp4 は本サイトでホストしていません。権利者の要請があれば公開を停止します。",
        ],
        "footer_left": "元動画：<a href='https://www.youtube.com/shorts/aNhTmFN3EiY' target='_blank' rel='noopener'>조코딩 JoCoding</a><br>解剖：rea-video · 整理：dogebi",
        "footer_right": "数値は動画の画面表示を引用したもので、独自検証はしていません。<br>2026.12.18 · スナップショット",
        's2_fig_cap': '<b>0:01</b> タイトルカード — 画面を SVG で描き直したもの（写真なし）。黒帯・韓国語字幕・話者は入れていません。',
        's2_fig_alt': 'タイトルカード再現：Introducing Gemini Transcribe Live 1 & Gemini Transcribe 1',
        's3_fig_cap': '<b>0:05</b> ノイズ耐性の表画面 — 画面を SVG で描き直したもの（写真・人物なし）。',
        's3_fig_alt': 'Noise Robustness 表の再現：4 ベンチマーク × 3 システムの WER',
        's4_fig_cap': '<b>0:25</b> ライブ文字起こし UI — 4 ターン蓄積した画面を SVG で描き直したもの。タイムコードから見て、0:14 時点で約 15 秒の通話が文字起こし済みです。',
        's4_fig_alt': 'ライブ通話文字起こし UI の再現：4 ターンのタイムコード・話者チップ・英語発話',
        's5_fig_cap': '<b>0:27.8</b> 8 時間スライド — 段落と下部 UI を SVG で描き直したもの。字幕と話者は入れていません。',
        's5_fig_alt': '8 時間スライドの再現：Up to 8-hour transcription with word-level timestamps の段落と抽象 UI カード',
        's6_fig_cap': '<b>0:32.5</b> 単語タイムスタンプのデモ — Somersetshire に 00:00:03.80–00:00:05.08 を表示。字幕・話者なしで SVG に描き直しました。',
        's6_fig_alt': '単語タイムスタンプのデモ再現：Somersetshire 00:00:03.80–00:00:05.08 ハイライト',
    },
}

ORDER = ["ko", "en", "zh", "ja"]
DIRS = {"ko": "", "en": "en/", "zh": "zh/", "ja": "ja/"}


def build_page(code):
    d = CONFIG[code]
    prefix = "" if code == "ko" else "../"
    toc = ''.join(f'<a href="#s{i+1}">{esc(t)}</a>' for i, t in enumerate(d["toc"]))
    kpis = ''.join(f'<div class="kpi"><span class="v">{esc(v)}</span><span class="k">{esc(k)}</span></div>' for v, k in d["kpis"])
    meta = ''.join(f'<dt>{esc(dt)}</dt><dd>{dd}</dd>' for dt, dd in d["meta"])

    # section 1
    s1 = f'''<section id="s1">
<p class="kicker">01</p>
<h2>{esc(d["s1_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s1_p"])}
<div class="kpis">{kpis}</div>
<h3>{esc(d["s1_claims_title"])}</h3>
{d["s1_claims"]}
</section>'''

    # section 2
    tl_rows = ''.join(
        f'<div class="tl-row"><span class="tl-time">{esc(t)}</span><span class="tl-title">{esc(ti)}</span><span class="tl-desc">{esc(de)}</span></div>'
        for t, ti, de in d["s2_tl"])
    s2 = f'''<section id="s2">
<p class="kicker">02</p>
<h2>{esc(d["s2_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s2_p"])}
<div class="chartwrap">{title_svg(d["s2_fig_alt"])}<p class="chartcap">{d["s2_fig_cap"]}</p></div>
<h3>{esc(d["s2_tl_title"])}</h3>
<div class="timeline">{tl_rows}</div>
</section>'''

    # section 3
    legend = WER_SYS
    s3 = f'''<section id="s3">
<p class="kicker">03</p>
<h2>{esc(d["s3_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s3_p"])}
<div class="chartwrap">{wer_svg(code, d["s3_svg_aria"], legend)}<p class="chartcap">{esc(d["s3_svg_cap"])}</p></div>
{d["s3_table"]}
<p class="note">{d["s3_note"]}</p>
<div class="chartwrap">{noise_svg(d["s3_fig_alt"])}<p class="chartcap">{d["s3_fig_cap"]}</p></div>
</section>'''

    # section 4
    s4 = f'''<section id="s4">
<p class="kicker">04</p>
<h2>{esc(d["s4_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s4_p"])}
{d["s4_tbl"]}
<div class="chartwrap">{dialog_svg(d["s4_fig_alt"])}<p class="chartcap">{d["s4_fig_cap"]}</p></div>
<p class="note">{d["s4_note"]}</p>
</section>'''

    # section 5
    s5 = f'''<section id="s5">
<p class="kicker">05</p>
<h2>{esc(d["s5_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s5_p"])}
<div class="chartwrap">{eight_svg(d["s5_fig_alt"])}<p class="chartcap">{d["s5_fig_cap"]}</p></div>
<p class="note">{d["s5_note"]}</p>
</section>'''

    # section 6
    s6 = f'''<section id="s6">
<p class="kicker">06</p>
<h2>{esc(d["s6_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s6_p"])}
{d["s6_tbl"]}
<div class="chartwrap">{word_svg(d["s6_fig_alt"])}<p class="chartcap">{d["s6_fig_cap"]}</p></div>
<p class="note">{d["s6_note"]}</p>
</section>'''

    # section 7
    s7 = f'''<section id="s7">
<p class="kicker">07</p>
<h2>{esc(d["s7_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s7_p"])}
<div class="chartwrap">{layout_svg(code, d["s7_diag_aria"], d["s7_diag_labels"])}<p class="chartcap">{esc(d["s7_diag_cap"])}</p></div>
<h3>{esc(d["s7_metrics_title"])}</h3>
{d["s7_metrics"]}
<p class="small">{d["s7_note"]}</p>
</section>'''

    # section 8
    s8 = f'''<section id="s8">
<p class="kicker">08</p>
<h2>{esc(d["s8_title"])}</h2>
{''.join(f'<p>{p}</p>' for p in d["s8_p"])}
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
