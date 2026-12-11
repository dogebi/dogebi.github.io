#!/usr/bin/env python3
"""구조 도식 SVG — 4층 묶음 ×10 과 MoE 활성화.

    python3 scripts/make_structure.py --out assets/svg

영상 슬라이드는 화자 그림에 오른쪽이 가려져 있어, 도식만 직접 그린다.
"""
import argparse, pathlib

W, H = 1600, 900
BG, PANEL, INK, MUTED, LINE = "#0b0f15", "#131a24", "#eef2f7", "#93a0b1", "#243040"
TEAL, AMBER, VIOLET, BLUE = "#2fd3a8", "#f5c66b", "#b9a6ff", "#63b3ff"
FONT = {
    "ko": "'Pretendard','Noto Sans KR','Malgun Gothic',sans-serif",
    "en": "'Inter','Helvetica Neue',Arial,sans-serif",
    "zh": "'Noto Sans SC','PingFang SC','Microsoft YaHei',sans-serif",
    "ja": "'Noto Sans JP','Hiragino Sans','Yu Gothic',sans-serif",
}
MONO = "'SF Mono','JetBrains Mono','Menlo',monospace"

T = {
 "ko": {"tag": "DRIVE TECH ODYSSEY · QWEN4 35B-A3B",
        "title": "40층은 같은 모양이 아니다",
        "sub": "선형 어텐션 3층 + Sparse Attention 1층 = 한 묶음, 그 묶음이 열 번",
        "lin": "Linear Attention", "lin_sub": "가볍게 훑는다", "sp": "Sparse Attention", "sp_sub": "필요한 묶음만 골라 읽는다",
        "rep": "× 10", "rep_sub": "열 번 반복 = 40층",
        "moe": "MoE", "moe_sub": "모든 층에 붙는다", "moe_big": "8 + 1", "moe_note": "전문가 256명 중 8명 + 공용 1명",
        "act": "3B", "act_note": "활성 파라미터 / 전체 35B",
        "sp_line": "토큰 4개를 1묶음으로 묶고, 작은 indexer 가 필요한 묶음만 고른다 — 최대 512묶음, 질의당 2,048토큰",
        "foot": "토큰 하나가 이 40층을 차례로 지나며 다음 글자를 정한다"},
 "en": {"tag": "DRIVE TECH ODYSSEY · QWEN4 35B-A3B",
        "title": "The 40 layers are not uniform",
        "sub": "Three linear-attention layers plus one sparse-attention layer, repeated ten times",
        "lin": "Linear Attention", "lin_sub": "cheap sweep", "sp": "Sparse Attention", "sp_sub": "reads only the blocks it needs",
        "rep": "× 10", "rep_sub": "ten blocks = forty layers",
        "moe": "MoE", "moe_sub": "attached to every layer", "moe_big": "8 + 1", "moe_note": "Eight of 256 experts plus one shared",
        "act": "3B", "act_note": "active parameters of 35B",
        "sp_line": "Group four tokens, let a small indexer pick the blocks needed — up to 512 blocks, 2,048 tokens per query",
        "foot": "A token walks these 40 layers in order and decides the next character"},
 "zh": {"tag": "DRIVE TECH ODYSSEY · QWEN4 35B-A3B",
        "title": "40 层并不相同",
        "sub": "3 个线性注意力层 + 1 个 Sparse Attention 层 = 一组，重复十次",
        "lin": "Linear Attention", "lin_sub": "轻量扫过", "sp": "Sparse Attention", "sp_sub": "只读需要的组",
        "rep": "× 10", "rep_sub": "重复十次 = 40 层",
        "moe": "MoE", "moe_sub": "每一层都挂", "moe_big": "8 + 1", "moe_note": "256 个专家中的 8 个 + 1 个公用",
        "act": "3B", "act_note": "激活参数 / 共 35B",
        "sp_line": "每 4 个 token 成组，小 indexer 只挑需要的组 —— 最多 512 组，每次查询 2,048 token",
        "foot": "一个 token 依次穿过这 40 层，决定下一个字"},
 "ja": {"tag": "DRIVE TECH ODYSSEY · QWEN4 35B-A3B",
        "title": "40 層は同じ形ではない",
        "sub": "線形アテンション 3 層＋Sparse Attention 1 層が 1 組、それを 10 回",
        "lin": "Linear Attention", "lin_sub": "軽く流し読み", "sp": "Sparse Attention", "sp_sub": "必要な束だけ読む",
        "rep": "× 10", "rep_sub": "10 回で 40 層",
        "moe": "MoE", "moe_sub": "すべての層に付く", "moe_big": "8 + 1", "moe_note": "256 の専門家のうち 8 個＋共用 1 個",
        "act": "3B", "act_note": "稼働パラメータ / 全体 35B",
        "sp_line": "4 トークンを 1 束にし、小さな indexer が必要な束だけ選ぶ — 最大 512 束、クエリあたり 2,048 トークン",
        "foot": "1 トークンがこの 40 層を順に通り、次の文字を決める"},
}


def box(x, y, w, h, color, label, sub, lf):
    return [
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{PANEL}" stroke="{color}" stroke-opacity=".6"/>',
        f'<rect x="{x}" y="{y}" width="8" height="{h}" rx="4" fill="{color}"/>',
        f'<text x="{x+28}" y="{y+h/2-4}" font-family="{lf}" font-size="30" font-weight="600" fill="{INK}">{label}</text>',
        f'<text x="{x+28}" y="{y+h/2+28}" font-family="{lf}" font-size="21" fill="{MUTED}">{sub}</text>',
    ]


def render(lang):
    t = T[lang]
    lf = FONT[lang]
    p = [f'<rect width="{W}" height="{H}" fill="{BG}"/>',
         f'<g stroke="{LINE}" stroke-width="1" opacity=".45"><path d="M0 120H{W}M0 812H{W}"/></g>',
         f'<text x="88" y="72" font-family="{MONO}" font-size="20" letter-spacing="3" fill="{MUTED}">{t["tag"]}</text>',
         f'<text x="88" y="196" font-family="{lf}" font-size="58" font-weight="700" fill="{INK}">{t["title"]}</text>',
         f'<text x="88" y="242" font-family="{lf}" font-size="24" fill="{MUTED}">{t["sub"]}</text>']

    # 왼쪽: 한 묶음
    p += box(88, 300, 470, 92, BLUE, t["lin"], t["lin_sub"], lf)
    p += box(88, 408, 470, 92, BLUE, t["lin"], t["lin_sub"], lf)
    p += box(88, 516, 470, 92, BLUE, t["lin"], t["lin_sub"], lf)
    p += box(88, 624, 470, 92, TEAL, t["sp"], t["sp_sub"], lf)

    # 반복 표시
    p += [f'<text x="614" y="472" font-family="{MONO}" font-size="72" font-weight="700" fill="{AMBER}">{t["rep"]}</text>',
          f'<text x="614" y="510" font-family="{lf}" font-size="21" fill="{MUTED}">{t["rep_sub"]}</text>']
    p += [f'<path d="M600 300V716" stroke="{LINE}" stroke-width="2"/>',
          f'<path d="M594 300h12M594 716h12" stroke="{LINE}" stroke-width="2"/>']

    # 오른쪽 위: MoE
    p += [f'<rect x="900" y="300" width="612" height="220" rx="16" fill="{PANEL}" stroke="{LINE}"/>',
          f'<text x="940" y="352" font-family="{lf}" font-size="30" font-weight="600" fill="{INK}">{t["moe"]}</text>',
          f'<text x="1090" y="352" font-family="{lf}" font-size="20" fill="{MUTED}">{t["moe_sub"]}</text>',
          f'<text x="940" y="448" font-family="{MONO}" font-size="62" font-weight="700" fill="{TEAL}">{t["moe_big"]}</text>',
          f'<text x="940" y="492" font-family="{lf}" font-size="21" fill="{MUTED}">{t["moe_note"]}</text>']

    # 오른쪽 아래: 활성 파라미터
    p += [f'<rect x="900" y="540" width="612" height="176" rx="16" fill="{PANEL}" stroke="{LINE}"/>',
          f'<text x="940" y="614" font-family="{MONO}" font-size="62" font-weight="700" fill="{VIOLET}">{t["act"]}</text>',
          f'<text x="1046" y="612" font-family="{lf}" font-size="21" fill="{MUTED}">{t["act_note"]}</text>',
          f'<rect x="940" y="646" width="532" height="14" rx="7" fill="#1a2330"/>',
          f'<rect x="940" y="646" width="46" height="14" rx="7" fill="{VIOLET}"/>',
          f'<text x="940" y="692" font-family="{MONO}" font-size="18" fill="{MUTED}">3B / 35B</text>']

    # 하단: sparse attention 설명
    p += [f'<text x="88" y="770" font-family="{lf}" font-size="22" fill="{TEAL}">{t["sp_line"]}</text>',
          f'<text x="88" y="858" font-family="{lf}" font-size="21" fill="{MUTED}">{t["foot"]}</text>']
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">\n'
            + "\n".join(p) + "\n</svg>\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    for lang in ("ko", "en", "zh", "ja"):
        d = pathlib.Path(a.out) / lang
        d.mkdir(parents=True, exist_ok=True)
        (d / "structure.svg").write_text(render(lang), encoding="utf-8")
        print("wrote", d / "structure.svg")


if __name__ == "__main__":
    main()
