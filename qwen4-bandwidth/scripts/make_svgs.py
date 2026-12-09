#!/usr/bin/env python3
"""Qwen4 노트 — 영상 그래픽 8종을 벡터(SVG)로 재작성.

assets/svg/<lang>/refNN.svg 를 생성한다. 각 로케일은 라벨만 다르고 기하 구조는 같다.
실행: python3 scripts/make_svgs.py
"""
import os

W, H = 1600, 900
BG = "#0b0f15"
PANEL = "#131a24"
INK = "#eef2f7"
MUTED = "#93a0b1"
LINE = "#243040"
TEAL = "#2fd3a8"
AMBER = "#f5c66b"
RED = "#ff6b5e"
BLUE = "#63b3ff"
VIOLET = "#b9a6ff"

FONT = {
    "ko": "'Pretendard','Noto Sans KR','Malgun Gothic',sans-serif",
    "en": "'Inter','Helvetica Neue',Arial,sans-serif",
    "zh": "'Noto Sans SC','PingFang SC','Microsoft YaHei',sans-serif",
    "ja": "'Noto Sans JP','Hiragino Sans','Yu Gothic',sans-serif",
}
MONO = "'SF Mono','JetBrains Mono','Menlo',monospace"

T = {
"ko": dict(
  c01_t="33GB의 정체", c01_s="Q4_K_M · 4비트 양자화", c01_a="모델 본체", c01_a_v="350억",
  c01_b="N-gram 참조표", c01_b_v="200억", c01_c="MTP · 다음 토큰 예측", c01_c_v="보조 모듈",
  c01_total="합계 ≈ 570억 파라미터급", c01_foot="토큰 1개 생성 시 참조표는 16줄만 읽는다 → 실제 읽기 ≈2GB",
  c02_t="담는 양과 읽는 양", c02_s="4비트 기준 · 토큰 1개당", c02_file="파일 약 33GB",
  c02_read="약 2.2GB 읽기", c02_dense="Dense 27B", c02_dense_read="16~19GB 전부 읽기",
  c02_foot="토큰당 활성 가중치 추정 · 4bit · MoE 3B 활성",
  c03_t="같은 대역폭, 다른 속도", c03_s="300GB/s 기기 기준 이론 상한",
  c03_a="Qwen4-35B-A3B", c03_b="Dense 27B", c03_foot="토큰당 읽는 양이 다르면 속도가 갈린다",
  c03_ratio="약 8배 차이",
  c04_t="코딩 지능: 한 세대에 +19.6p", c04_s="DeepSWE v1.1 · 에이전트 코딩 벤치마크",
  c04_a="Qwen3.8 27B", c04_b="Qwen4-35B-A3B", c04_d="+19.6p", c04_foot="점수는 리더보드 원본 모델 기준",
  c05_t="대역폭 2배 → 속도 2배", c05_s="같은 Qwen4 · 커뮤니티 실측",
  c05_a="M4 Max Mac Studio", c05_b="DGX Spark", c05_x="×2", c05_foot="실행기·양자화가 달라 완전한 통제 비교는 아님",
  c06_t="데스크톱 · 노트북", c06_s="GB/s", c06_cap="메모리 용량", c06_cap_v="최대",
  c06_foot="DDR5-6400 기준 102.4 GB/s · X2 Elite Extreme 228 GB/s",
  c07_t="통합 메모리", c07_s="GB/s", c07_cap="메모리 용량", c07_cap_v="최대",
  c07_foot="CPU·GPU가 한 메모리를 공유 · 납땜이라 증설 불가",
  c08_t="외장 GPU", c08_s="GB/s", c08_cap="VRAM", c08_cap_v="",
  c08_foot="대역폭은 압도적이지만 33GB 파일이 들어가지 않는다 → PCIe로 넘침",
  m5600="DDR5-5600 · 2ch", m6400="DDR5-6400 · 2ch", mlpddr="원도우 LPDDR5X-8533",
  mx2="Snapdragon X2 Elite", mdgx="DGX Spark", mrtx="RTX Spark 데스크톱",
  mm5="M5 Pro 맥북 프로", m5060="노트북 RTX 5060", m5070="RTX 5070", m5090="RTX 5090",
  tok="tok/s", bw="GB/s", cap256="256GB", cap32="32GB", cap128="128GB", cap64="64GB",
  cap8="8GB", cap12="12GB", cap32g="32GB", none="—",
),
"en": dict(
  c01_t="What the 33GB is", c01_s="Q4_K_M · 4-bit quantization", c01_a="Model body", c01_a_v="35B",
  c01_b="N-gram reference table", c01_b_v="20B", c01_c="MTP · multi-token prediction", c01_c_v="aux module",
  c01_total="Total ≈ 57B parameters", c01_foot="Generating one token reads only 16 rows of the table → ≈2GB actually read",
  c02_t="Resident size vs read size", c02_s="At 4-bit · per token", c02_file="file ≈33GB",
  c02_read="≈2.2GB read", c02_dense="Dense 27B", c02_dense_read="reads all 16–19GB",
  c02_foot="Active-weight estimate per token · 4-bit · 3B active in MoE",
  c03_t="Same bandwidth, different speed", c03_s="Theoretical ceiling on a 300GB/s machine",
  c03_a="Qwen4-35B-A3B", c03_b="Dense 27B", c03_foot="Different bytes per token → different speed",
  c03_ratio="≈8× difference",
  c04_t="Coding: +19.6 points in one generation", c04_s="DeepSWE v1.1 · agentic coding benchmark",
  c04_a="Qwen3.8 27B", c04_b="Qwen4-35B-A3B", c04_d="+19.6p", c04_foot="Scores are the original models on the leaderboard",
  c05_t="2× bandwidth → 2× speed", c05_s="Same Qwen4 · community measurements",
  c05_a="M4 Max Mac Studio", c05_b="DGX Spark", c05_x="×2", c05_foot="Runtime and quantization differ, so not fully controlled",
  c06_t="Desktop · laptop", c06_s="GB/s", c06_cap="Memory capacity", c06_cap_v="up to",
  c06_foot="DDR5-6400 baseline 102.4 GB/s · X2 Elite Extreme 228 GB/s",
  c07_t="Unified memory", c07_s="GB/s", c07_cap="Memory capacity", c07_cap_v="up to",
  c07_foot="CPU and GPU share one memory · soldered, not upgradable",
  c08_t="Discrete GPUs", c08_s="GB/s", c08_cap="VRAM", c08_cap_v="",
  c08_foot="Bandwidth is huge, but a 33GB file does not fit → spills over PCIe",
  m5600="DDR5-5600 · 2ch", m6400="DDR5-6400 · 2ch", mlpddr="Windows LPDDR5X-8533",
  mx2="Snapdragon X2 Elite", mdgx="DGX Spark", mrtx="RTX Spark desktop",
  mm5="M5 Pro MacBook Pro", m5060="RTX 5060 laptop", m5070="RTX 5070", m5090="RTX 5090",
  tok="tok/s", bw="GB/s", cap256="256GB", cap32="32GB", cap128="128GB", cap64="64GB",
  cap8="8GB", cap12="12GB", cap32g="32GB", none="—",
),
"zh": dict(
  c01_t="33GB 的构成", c01_s="Q4_K_M · 4 位量化", c01_a="模型本体", c01_a_v="350 亿",
  c01_b="N-gram 参考表", c01_b_v="200 亿", c01_c="MTP · 预测下一个 token", c01_c_v="辅助模块",
  c01_total="合计约 570 亿参数规模", c01_foot="生成一个 token 只读表中 16 行 → 实际读取约 2GB",
  c02_t="装进内存的量与读取的量", c02_s="4 位基准 · 每个 token", c02_file="文件约 33GB",
  c02_read="约读 2.2GB", c02_dense="Dense 27B", c02_dense_read="16~19GB 全读",
  c02_foot="每 token 激活权重估算 · 4bit · MoE 激活 3B",
  c03_t="同样带宽，不同速度", c03_s="300GB/s 机器的理论上限",
  c03_a="Qwen4-35B-A3B", c03_b="Dense 27B", c03_foot="每 token 读取量不同，速度就分开",
  c03_ratio="约 8 倍差距",
  c04_t="编程智能：一代 +19.6 分", c04_s="DeepSWE v1.1 · 智能体编程基准",
  c04_a="Qwen3.8 27B", c04_b="Qwen4-35B-A3B", c04_d="+19.6 分", c04_foot="分数为榜单上的原始模型",
  c05_t="带宽两倍 → 速度两倍", c05_s="同一 Qwen4 · 社区实测",
  c05_a="M4 Max Mac Studio", c05_b="DGX Spark", c05_x="×2", c05_foot="运行器与量化不同，并非完全受控对比",
  c06_t="台式机 · 笔记本", c06_s="GB/s", c06_cap="内存容量", c06_cap_v="最高",
  c06_foot="以 DDR5-6400 为基准 102.4 GB/s · X2 Elite Extreme 228 GB/s",
  c07_t="统一内存", c07_s="GB/s", c07_cap="内存容量", c07_cap_v="最高",
  c07_foot="CPU 与 GPU 共用一份内存 · 焊死不可升级",
  c08_t="独立显卡", c08_s="GB/s", c08_cap="VRAM", c08_cap_v="",
  c08_foot="带宽压倒性，但 33GB 文件装不下 → 经 PCIe 溢出",
  m5600="DDR5-5600 · 双通道", m6400="DDR5-6400 · 双通道", mlpddr="Windows LPDDR5X-8533",
  mx2="骁龙 X2 Elite", mdgx="DGX Spark", mrtx="RTX Spark 台式机",
  mm5="M5 Pro MacBook Pro", m5060="RTX 5060 笔记本", m5070="RTX 5070", m5090="RTX 5090",
  tok="tok/s", bw="GB/s", cap256="256GB", cap32="32GB", cap128="128GB", cap64="64GB",
  cap8="8GB", cap12="12GB", cap32g="32GB", none="—",
),
"ja": dict(
  c01_t="33GB の中身", c01_s="Q4_K_M · 4bit 量子化", c01_a="モデル本体", c01_a_v="350 億",
  c01_b="N-gram 参照表", c01_b_v="200 億", c01_c="MTP · 次トークン予測", c01_c_v="補助モジュール",
  c01_total="合計 ≈ 570 億パラメータ相当", c01_foot="トークン 1 個で表は 16 行だけ読む → 実読 ≈2GB",
  c02_t="載せる量と読む量", c02_s="4bit 基準 · トークン 1 個あたり", c02_file="ファイル約 33GB",
  c02_read="約 2.2GB を読む", c02_dense="Dense 27B", c02_dense_read="16〜19GB を全読",
  c02_foot="トークンあたり活性重みの推定 · 4bit · MoE 3B 稼働",
  c03_t="同じ帯域、違う速度", c03_s="300GB/s 機での理論上限",
  c03_a="Qwen4-35B-A3B", c03_b="Dense 27B", c03_foot="トークンあたりの読む量が違えば速度も分かれる",
  c03_ratio="約 8 倍の差",
  c04_t="コーディング知能：一世代で +19.6 点", c04_s="DeepSWE v1.1 · エージェント向けコーディング基準",
  c04_a="Qwen3.8 27B", c04_b="Qwen4-35B-A3B", c04_d="+19.6 点", c04_foot="スコアはリーダーボードの元モデル",
  c05_t="帯域 2 倍 → 速度 2 倍", c05_s="同じ Qwen4 · コミュニティ実測",
  c05_a="M4 Max Mac Studio", c05_b="DGX Spark", c05_x="×2", c05_foot="ランタイムと量子化が異なり完全な統制比較ではない",
  c06_t="デスクトップ · ノート", c06_s="GB/s", c06_cap="メモリ容量", c06_cap_v="最大",
  c06_foot="DDR5-6400 基準 102.4 GB/s · X2 Elite Extreme 228 GB/s",
  c07_t="統合メモリ", c07_s="GB/s", c07_cap="メモリ容量", c07_cap_v="最大",
  c07_foot="CPU と GPU が 1 つのメモリを共有 · 半田付けで増設不可",
  c08_t="外付け GPU", c08_s="GB/s", c08_cap="VRAM", c08_cap_v="",
  c08_foot="帯域は圧倒的だが 33GB のファイルが載らない → PCIe へあふれる",
  m5600="DDR5-5600 · 2ch", m6400="DDR5-6400 · 2ch", mlpddr="Windows LPDDR5X-8533",
  mx2="Snapdragon X2 Elite", mdgx="DGX Spark", mrtx="RTX Spark デスクトップ",
  mm5="M5 Pro MacBook Pro", m5060="RTX 5060 ノート", m5070="RTX 5070", m5090="RTX 5090",
  tok="tok/s", bw="GB/s", cap256="256GB", cap32="32GB", cap128="128GB", cap64="64GB",
  cap8="8GB", cap12="12GB", cap32g="32GB", none="—",
),
}

MONO_LANGS = ("en",)

def font(lang):
    return MONO if lang in MONO_LANGS else FONT[lang]


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def header(lang, t, title, sub, tag="QWEN4 / LOCAL INFERENCE"):
    f = font(lang)
    return f"""  <rect width="{W}" height="{H}" fill="{BG}"/>
  <g stroke="{LINE}" stroke-width="1" opacity=".45">
    <path d="M0 0H{W}M0 120H{W}M0 812H{W}"/>
  </g>
  <text x="88" y="72" font-family="{MONO}" font-size="20" letter-spacing="3" fill="{MUTED}">{tag}</text>
  <text x="88" y="196" font-family="{f}" font-size="58" font-weight="700" fill="{INK}">{esc(title)}</text>
  <text x="88" y="242" font-family="{f}" font-size="24" fill="{MUTED}">{esc(sub)}</text>
"""


def footer(lang, note):
    f = font(lang)
    return f"""  <text x="88" y="858" font-family="{f}" font-size="21" fill="{MUTED}">{esc(note)}</text>
"""


def svg(body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
            f'width="{W}" height="{H}" role="img">\n' + body + "</svg>\n")


def num_unit(x, y, num, unit, lang, size=44, color=INK, unit_size=None):
    """숫자 + 단위를 tspan으로 붙여 폭 계산 없이 정렬."""
    f = font(lang)
    us = unit_size or max(18, int(size * 0.5))
    return (f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="{size}" font-weight="700" '
            f'fill="{color}">{esc(num)}<tspan font-family="{f}" font-size="{us}" font-weight="400" '
            f'dx="12" fill="{MUTED}">{esc(unit)}</tspan></text>')


# ---------------------------------------------------------------- ref01
def ref01(lang):
    t = T[lang]; f = font(lang)
    parts = [
        (t["c01_a"], t["c01_a_v"], 46, TEAL, "35B"),
        (t["c01_b"], t["c01_b_v"], 32, VIOLET, "20B"),
        (t["c01_c"], t["c01_c_v"], 14, AMBER, "aux"),
    ]
    b = header(lang, t, t["c01_t"], t["c01_s"])
    y = 306
    heights = {"35B": 150, "20B": 96, "aux": 64}
    acc = ""
    for name, val, share, color, code in parts:
        h = heights[code]
        acc += f"""  <g>
    <rect x="88" y="{y}" width="1010" height="{h}" rx="12" fill="{PANEL}" stroke="{color}" stroke-opacity=".55"/>
    <rect x="88" y="{y}" width="9" height="{h}" rx="4" fill="{color}"/>
    <text x="126" y="{y + h/2 + 11}" font-family="{f}" font-size="34" font-weight="600" fill="{INK}">{esc(name)}</text>
    <text x="1064" y="{y + h/2 + 10}" text-anchor="end" font-family="{MONO}" font-size="30" fill="{color}">{esc(val)}</text>
  </g>
"""
        y += h + 22
    b += acc
    # right: 33GB badge
    b += f"""  <g>
    <rect x="1150" y="306" width="362" height="332" rx="16" fill="{PANEL}" stroke="{LINE}"/>
    <text x="1331" y="412" text-anchor="middle" font-family="{MONO}" font-size="94" font-weight="700" fill="{INK}">33GB</text>
    <text x="1331" y="452" text-anchor="middle" font-family="{f}" font-size="23" fill="{MUTED}">Q4_K_M</text>
    <path d="M1190 490H1472" stroke="{LINE}"/>
    <text x="1331" y="544" text-anchor="middle" font-family="{f}" font-size="23" fill="{MUTED}">{esc(t["c01_total"])}</text>
  </g>
"""
    b += footer(lang, t["c01_foot"])
    return svg(b)


# ---------------------------------------------------------------- ref02
def ref02(lang):
    t = T[lang]; f = font(lang)
    b = header(lang, t, t["c02_t"], t["c02_s"])
    x0, w = 88, 1240
    # Qwen row
    y = 340
    read_w = int(w * 2.2 / 33)
    b += f"""  <text x="{x0}" y="{y-18}" font-family="{f}" font-size="30" font-weight="600" fill="{INK}">Qwen4 Q4_K_M</text>
  <text x="{x0+w+40}" y="{y-18}" text-anchor="end" font-family="{f}" font-size="24" fill="{MUTED}">{esc(t["c02_file"])}</text>
  <rect x="{x0}" y="{y}" width="{w}" height="56" rx="8" fill="#2a3242"/>
  <rect x="{x0}" y="{y}" width="{read_w}" height="56" rx="8" fill="{VIOLET}"/>
  <text x="{x0+read_w+24}" y="{y+37}" font-family="{f}" font-size="26" font-weight="600" fill="{VIOLET}">{esc(t["c02_read"])}</text>
"""
    # Dense row
    y2 = 520
    dw = int(w * 18 / 33)
    b += f"""  <text x="{x0}" y="{y2-18}" font-family="{f}" font-size="30" font-weight="600" fill="{INK}">{esc(t["c02_dense"])}</text>
  <rect x="{x0}" y="{y2}" width="{w}" height="56" rx="8" fill="#2a3242"/>
  <rect x="{x0}" y="{y2}" width="{dw}" height="56" rx="8" fill="{AMBER}"/>
  <text x="{x0+w+40}" y="{y2+38}" font-family="{f}" font-size="26" font-weight="600" fill="{AMBER}">{esc(t["c02_dense_read"])}</text>
"""
    b += footer(lang, t["c02_foot"])
    return svg(b)


# ---------------------------------------------------------------- ref03
def ref03(lang):
    t = T[lang]; f = font(lang)
    b = header(lang, t, t["c03_t"], t["c03_s"])
    rows = [(t["c03_a"], 136, TEAL, "136"), (t["c03_b"], 18.1, RED, "15.5–18.1")]
    x0, w, maxv = 88, 880, 160
    y = 346
    for name, v, color, label in rows:
        bw = int(w * v / maxv)
        b += f"""  <text x="{x0}" y="{y-24}" font-family="{f}" font-size="30" font-weight="600" fill="{INK}">{esc(name)}</text>
  <rect x="{x0}" y="{y}" width="{w}" height="72" rx="10" fill="#161e29"/>
  <rect x="{x0}" y="{y}" width="{max(bw,10)}" height="72" rx="10" fill="{color}"/>
  {num_unit(x0 + w + 42, y + 48, label, t["tok"], lang, size=44, color=color)}
"""
        y += 168
    b += f"""  <g>
    <rect x="88" y="712" width="240" height="62" rx="10" fill="{TEAL}" fill-opacity=".10" stroke="{TEAL}" stroke-opacity=".5"/>
    <text x="208" y="752" text-anchor="middle" font-family="{f}" font-size="24" fill="{TEAL}">{esc(t["c03_ratio"])}</text>
  </g>
"""
    b += footer(lang, t["c03_foot"])
    return svg(b)


# ---------------------------------------------------------------- ref04
def ref04(lang):
    t = T[lang]; f = font(lang)
    b = header(lang, t, t["c04_t"], t["c04_s"])
    rows = [(t["c04_a"], 42.2, MUTED, "42.2"), (t["c04_b"], 61.8, TEAL, "61.8")]
    x0, w, maxv = 88, 820, 70
    y = 346
    for name, v, color, label in rows:
        bw = int(w * v / maxv)
        b += f"""  <text x="{x0}" y="{y-24}" font-family="{f}" font-size="30" font-weight="600" fill="{INK}">{esc(name)}</text>
  <rect x="{x0}" y="{y}" width="{w}" height="72" rx="10" fill="#161e29"/>
  <rect x="{x0}" y="{y}" width="{bw}" height="72" rx="10" fill="{color}"/>
  <text x="{x0+w+38}" y="{y+48}" font-family="{MONO}" font-size="44" font-weight="700" fill="{color}">{esc(label)}</text>
"""
        y += 168
    b += f"""  <g>
    <rect x="1186" y="392" width="326" height="112" rx="14" fill="{TEAL}" fill-opacity=".10" stroke="{TEAL}" stroke-opacity=".55"/>
    <text x="1349" y="464" text-anchor="middle" font-family="{MONO}" font-size="46" font-weight="700" fill="{TEAL}">+19.6p</text>
  </g>
"""
    b += footer(lang, t["c04_foot"])
    return svg(b)


# ---------------------------------------------------------------- ref05
def ref05(lang):
    t = T[lang]; f = font(lang)
    b = header(lang, t, t["c05_t"], t["c05_s"])
    cards = [
        (t["c05_a"], "546", "170.7", BLUE, 88),
        (t["c05_b"], "273", "88.7", VIOLET, 838),
    ]
    for name, bwv, tokv, color, x in cards:
        barw = int(560 * int(bwv) / 546)
        b += f"""  <g>
    <rect x="{x}" y="316" width="674" height="392" rx="16" fill="{PANEL}" stroke="{LINE}"/>
    <text x="{x+40}" y="384" font-family="{f}" font-size="28" font-weight="600" fill="{INK}">{esc(name)}</text>
    {num_unit(x+40, 472, bwv, t["bw"], lang, size=76, color=color, unit_size=24)}
    <rect x="{x+40}" y="502" width="560" height="16" rx="8" fill="#1a2330"/>
    <rect x="{x+40}" y="502" width="{max(barw,14)}" height="16" rx="8" fill="{color}"/>
    <path d="M{x+40} 556H{x+600}" stroke="{LINE}"/>
    {num_unit(x+40, 634, tokv, t["tok"], lang, size=60, color=INK, unit_size=24)}
  </g>
"""
    b += f"""  <text x="790" y="500" text-anchor="middle" font-family="{MONO}" font-size="44" font-weight="700" fill="{MUTED}">{esc(t["c05_x"])}</text>
"""
    b += footer(lang, t["c05_foot"])
    return svg(b)


# ---------------------------------------------------------------- bar rows (ref06/07/08)
def bar_rows(lang, title, sub, rows, foot, cap_head, cap_prefix=""):
    t = T[lang]; f = font(lang)
    b = header(lang, t, title, sub)
    x_label, x_bar, w_bar, x_val, x_cap = 88, 560, 520, 1110, 1280
    maxv = max(r[1] for r in rows) * 1.12
    b += f"""  <text x="{x_bar}" y="292" font-family="{f}" font-size="22" fill="{MUTED}">{esc(t["bw"])}</text>
  <text x="{x_cap}" y="292" font-family="{f}" font-size="22" fill="{MUTED}">{esc(cap_head)}</text>
"""
    y = 340
    step = 108 if len(rows) == 3 else 92
    for name, v, cap, color, label in rows:
        bw = int(w_bar * v / maxv)
        cap_txt = (cap_prefix + " " + cap) if (cap_prefix and cap and cap != t["none"]) else cap
        b += f"""  <text x="{x_label}" y="{y+26}" font-family="{f}" font-size="26" font-weight="600" fill="{INK}">{esc(name)}</text>
  <rect x="{x_bar}" y="{y}" width="{w_bar}" height="38" rx="6" fill="#1a2330"/>
  <rect x="{x_bar}" y="{y}" width="{max(bw,8)}" height="38" rx="6" fill="{color}"/>
  <text x="{x_val}" y="{y+29}" font-family="{MONO}" font-size="28" fill="{INK}">{esc(label)}</text>
  <text x="{x_cap}" y="{y+29}" font-family="{f}" font-size="23" fill="{MUTED}">{esc(cap_txt)}</text>
"""
        y += step
    b += footer(lang, foot)
    return svg(b)


def ref06(lang):
    t = T[lang]
    rows = [
        (t["m5600"], 89.6, t["cap256"], TEAL, "89.6"),
        (t["m6400"], 102.4, t["cap256"], TEAL, "102.4"),
        (t["mlpddr"], 136.5, t["cap32"], TEAL, "136.5"),
        (t["mx2"], 152, t["none"], TEAL, "152"),
    ]
    return bar_rows(lang, t["c06_t"], t["c06_s"], rows, t["c06_foot"], t["c06_cap"], t["c06_cap_v"])


def ref07(lang):
    t = T[lang]
    rows = [
        (t["mdgx"], 273, t["cap128"], BLUE, "273"),
        (t["mrtx"], 300, t["cap128"], BLUE, "300"),
        (t["mm5"], 307, t["cap64"], BLUE, "307"),
    ]
    return bar_rows(lang, t["c07_t"], t["c07_s"], rows, t["c07_foot"], t["c07_cap"], t["c07_cap_v"])


def ref08(lang):
    t = T[lang]
    rows = [
        (t["m5060"], 384, t["cap8"], AMBER, "384"),
        (t["m5070"], 672, t["cap12"], AMBER, "672"),
        (t["m5090"], 1792, t["cap32g"], RED, "1,792"),
    ]
    return bar_rows(lang, t["c08_t"], t["c08_s"], rows, t["c08_foot"], t["c08_cap"], t["c08_cap_v"])


CHARTS = {1: ref01, 2: ref02, 3: ref03, 4: ref04, 5: ref05, 6: ref06, 7: ref07, 8: ref08}


def main():
    root = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "svg")
    for lang in T:
        d = os.path.join(root, lang)
        os.makedirs(d, exist_ok=True)
        for i, fn in CHARTS.items():
            path = os.path.join(d, f"ref0{i}.svg")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(fn(lang))
            print(f"{path}  {os.path.getsize(path)}B")


if __name__ == "__main__":
    main()
