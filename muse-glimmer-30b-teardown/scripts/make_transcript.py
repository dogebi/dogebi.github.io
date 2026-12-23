#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""화면 자막(SRT, OCR) → 문단형 transcript.js (원문 중국어, 번역 없음)"""
import re, json, pathlib, os

BASE = pathlib.Path(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
srt = (BASE / "out/packaging/subtitles.srt").read_text(encoding="utf-8")
blocks = re.split(r"\n\n+", srt.strip())
cues = []
for b in blocks:
    lines = b.splitlines()
    if len(lines) >= 3:
        m = re.match(r"(\d+):(\d+):(\d+),(\d+) --> ", lines[1])
        if not m:
            continue
        t = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + int(m.group(3)) + int(m.group(4)) / 1000
        txt = " ".join(lines[2:]).strip()
        cues.append((t, txt))

# 자막이 아닌 OCR 잡음(슬라이드 라벨/영문) 제거
NOISE = re.compile(r"^(0[0-9]|1[0-4])$|^[A-Za-z0-9\s\-:/.%+]+$|^\d+$")
LABELS = ("318.1万→198.9万", "Q4_K_M占1.53GiB", "Block128-FP8", "12.0km")
clean = []
for t, txt in cues:
    if NOISE.match(txt):
        continue
    if any(txt.startswith(lab) for lab in LABELS):
        continue
    if re.search(r"[\u4e00-\u9fff]", txt) is None:
        continue
    clean.append((t, txt.strip()))

# 주제별 문단 경계 (초)
BOUNDS = [0, 149.5, 262, 350, 444, 517, 570, 640, 668]
paras = []
for i in range(len(BOUNDS) - 1):
    a, b = BOUNDS[i], BOUNDS[i + 1]
    chunk = [re.sub(r"[\s⏎]+", "", txt) for t, txt in clean if a <= t < b]
    paras.append(" ".join(chunk))

out = "window.TRANSCRIPT = [\n" + ",\n".join(" " + json.dumps(p, ensure_ascii=False) for p in paras) + "\n];\n"
(BASE / "transcript.js").write_text(out, encoding="utf-8")
(BASE / "src/transcript.js").write_text(out, encoding="utf-8")
print("paragraphs:", len(paras), "chars:", sum(len(p) for p in paras))
for p in paras:
    print("-", p[:70])
