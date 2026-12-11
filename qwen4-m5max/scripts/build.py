#!/usr/bin/env python3
"""qwen4-m5max — 4개 로케일 index.html + transcript.js 생성.

    python3 scripts/build.py

숫자는 영상의 발화와 화면 그래픽에서만 가져온다(슬라이드를 직접 읽어 확인).
"""
import pathlib, json

ROOT = pathlib.Path(__file__).resolve().parent.parent
VIDEO = "x__Lm-KnXVU"
DATE = "2026.12.11"

CH = [
    ("0:00", 0, {"ko": "드디어 나온 Qwen4-35B-A3B", "en": "Qwen4-35B-A3B is here", "zh": "Qwen4-35B-A3B 终于来了", "ja": "Qwen4-35B-A3B がついに登場"}),
    ("0:41", 41, {"ko": "35B 중 3B 활성, 컨텍스트 100만 토큰", "en": "3B of 35B active, a 1M-token context", "zh": "35B 中激活 3B，上下文 100 万 token", "ja": "35B のうち 3B 稼働、コンテキスト 100 万トークン"}),
    ("2:37", 157, {"ko": "공식 벤치마크 12개", "en": "Twelve official benchmarks", "zh": "官方基准 12 项", "ja": "公式ベンチ 12 個"}),
    ("4:37", 277, {"ko": "Flash-Next 급 성능이 내 맥에서 돈다", "en": "Flash-Next-class performance on my Mac", "zh": "Flash-Next 级性能跑在我的 Mac 上", "ja": "Flash-Next 級の性能が自分の Mac で動く"}),
    ("6:24", 384, {"ko": "층 하나가 하는 일", "en": "What one layer does", "zh": "一层在做什么", "ja": "1 層がやっていること"}),
    ("8:56", 536, {"ko": "Sparse Attention", "en": "Sparse attention", "zh": "Sparse Attention", "ja": "Sparse Attention"}),
    ("10:28", 628, {"ko": "n-gram 임베딩", "en": "n-gram embedding", "zh": "n-gram 嵌入", "ja": "n-gram エンベディング"}),
    ("12:14", 734, {"ko": "토큰이 40층을 지나가는 모습", "en": "A token crossing 40 layers", "zh": "token 穿过 40 层", "ja": "トークンが 40 層を通る様子"}),
    ("13:32", 812, {"ko": "런타임 지원 현황", "en": "Runtime support status", "zh": "运行时支持现状", "ja": "ランタイム対応状況"}),
    ("15:12", 912, {"ko": "속도 실측 ① Decode · Prefill", "en": "Speed 1: decode and prefill", "zh": "速度实测① Decode・Prefill", "ja": "速度実測① Decode・Prefill"}),
    ("17:02", 1022, {"ko": "속도 실측 ② 에이전트 일을 시키면", "en": "Speed 2: give it agent work", "zh": "速度实测② 交给智能体任务", "ja": "速度実測② エージェント作業をさせる"}),
    ("18:02", 1082, {"ko": "품질 지표 — 어느 팩이 나은가", "en": "Quality metrics: which pack wins", "zh": "质量指标 — 哪个包更好", "ja": "品質指標 — どのパックが良いか"}),
    ("19:03", 1143, {"ko": "어느 팩을 쓸까", "en": "Which pack to use", "zh": "该用哪个包", "ja": "どのパックを使うか"}),
    ("19:55", 1195, {"ko": "Claude 와 코딩 · 요약 대결", "en": "Coding and summary against Claude", "zh": "与 Claude 的编码・摘要对决", "ja": "Claude とコーディング・要約対決"}),
    ("20:47", 1247, {"ko": "three.js 자연경관 · 도시 야경", "en": "three.js landscape and night city", "zh": "three.js 自然景观・城市夜景", "ja": "three.js 自然景観・都市夜景"}),
    ("22:36", 1356, {"ko": "사진 4장으로 3D 만들기", "en": "3D from four photos", "zh": "用 4 张照片做 3D", "ja": "写真 4 枚から 3D"}),
    ("24:21", 1461, {"ko": "10초 숏츠 광고", "en": "A ten-second shorts ad", "zh": "10 秒短视频广告", "ja": "10 秒ショート広告"}),
    ("25:34", 1534, {"ko": "그래서 품질은 어느 정도?", "en": "So how good is it?", "zh": "质量到底如何", "ja": "で、品質はどれくらい"}),
    ("25:57", 1557, {"ko": "보안 소문, 직접 확인했다", "en": "The security rumour, checked myself", "zh": "安全传闻，亲自验证", "ja": "セキュリティの噂を自分で確かめた"}),
    ("26:40", 1600, {"ko": "검증 방법", "en": "How it was checked", "zh": "验证方法", "ja": "検証の方法"}),
    ("27:46", 1666, {"ko": "결론 — 믿지 말고 가둔다", "en": "Conclusion: do not trust, confine", "zh": "结论 — 别信，隔离它", "ja": "結論 — 信じず、隔離する"}),
    ("28:12", 1692, {"ko": "앞으로 나올 팩들", "en": "Packs still to come", "zh": "后续的量化包", "ja": "これから出るパック"}),
    ("29:06", 1746, {"ko": "메모리는 얼마나 필요할까", "en": "How much memory is needed", "zh": "需要多少内存", "ja": "メモリはどれくらい必要か"}),
    ("29:45", 1785, {"ko": "마무리", "en": "Closing", "zh": "收尾", "ja": "まとめ"}),
]

FRAMES = [
    ("cover.jpg", "0:41", {"ko": "영상 표지", "en": "Title card", "zh": "封面", "ja": "タイトル"},
     {"ko": "「내가 써본 로컬 LLM 중 단연 최고」 — 화자의 첫 문장.", "en": "“The best local LLM I have used” — the author's first line.", "zh": "“我用过最好的本地 LLM” — 作者的第一句。", "ja": "「自分が使ったローカル LLM で断然最高」 — 話者の第一声。"}),
    ("layers.jpg", "6:24", {"ko": "층 하나가 하는 일", "en": "What one layer does", "zh": "一层的任务", "ja": "1 層の仕事"},
     {"ko": "어텐션 다음에 MoE. 256명 중 8명과 공용 1명만 계산한다.", "en": "Attention, then MoE: eight of 256 experts plus one shared.", "zh": "先注意力，再 MoE：256 个专家只取 8 个加 1 个公用。", "ja": "アテンションの次に MoE。256 のうち 8 個＋共用 1 個だけ計算する。"}),
    ("sparse.jpg", "8:56", {"ko": "Sparse Attention", "en": "Sparse attention", "zh": "Sparse Attention", "ja": "Sparse Attention"},
     {"ko": "4토큰씩 묶고, 작은 indexer 가 필요한 묶음만 고른다. 최대 512묶음·2,048토큰.", "en": "Group four tokens, let a small indexer pick the blocks: up to 512 blocks, 2,048 tokens.", "zh": "每 4 个 token 成组，小 indexer 只挑需要的组：最多 512 组、2,048 token。", "ja": "4 トークンずつ束ね、小さな indexer が必要な束だけ選ぶ。最大 512 束・2,048 トークン。"}),
    ("ngram.jpg", "10:28", {"ko": "n-gram 임베딩", "en": "n-gram embedding", "zh": "n-gram 嵌入", "ja": "n-gram エンベディング"},
     {"ko": "2~3 토큰 조합을 1,000만 줄 표에서 찾는다. 표만 200억 파라미터.", "en": "Two- and three-token combinations looked up in a ten-million-row table; the table alone is 20B parameters.", "zh": "在 1,000 万行表里查 2~3 个 token 的组合；表本身就有 200 亿参数。", "ja": "2〜3 トークンの組み合わせを 1,000 万行の表から引く。表だけで 200 億パラメータ。"}),
    ("threejs.jpg", "20:47", {"ko": "three.js 한 줄 요청", "en": "One-line three.js requests", "zh": "一行 three.js 请求", "ja": "three.js 一行リクエスト"},
     {"ko": "Sonnet 5.5 · Opus 5.5 는 서로 비슷했고, Qwen4 는 자연경관은 만들었지만 야경은 너무 어둡게 만들었다.", "en": "Sonnet 5.5 and Opus 5.5 came out similar; Qwen4 built the landscape but made the night city too dark.", "zh": "Sonnet 5.5 与 Opus 5.5 相近；Qwen4 做出了自然景观，夜景却太暗。", "ja": "Sonnet 5.5 と Opus 5.5 は似たり寄ったり。Qwen4 は自然景観は作れたが夜景は暗すぎた。"}),
    ("model3d.jpg", "22:36", {"ko": "사진 4장 → 3D", "en": "Four photos → 3D", "zh": "4 张照片 → 3D", "ja": "写真 4 枚 → 3D"},
     {"ko": "페라리 루체를 네 장으로 받아 three.js 로 세웠다. 형태는 이해했지만 세밀함은 오퍼스·소넷 쪽이 낫다.", "en": "A Ferrari Luce from four shots, rebuilt in three.js: it understood the shape, but Opus and Sonnet were finer.", "zh": "用 4 张照片重建法拉利 Luce：理解了造型，细腻度不如 Opus 与 Sonnet。", "ja": "フェラーリ・ルーチェを 4 枚から three.js で再建。形は理解したが細部は Opus・Sonnet が上。"}),
    ("shorts.jpg", "24:21", {"ko": "10초 숏츠 광고", "en": "Ten-second shorts ad", "zh": "10 秒短视频广告", "ja": "10 秒ショート広告"},
     {"ko": "Hyperframe 로 네 모델에 같은 요청. Qwen4 도 첫 시도에 쓸 만한 결과를 냈다.", "en": "The same brief for four models in Hyperframe; Qwen4 produced something usable on the first try.", "zh": "用 Hyperframe 给四个模型同样的请求，Qwen4 第一次就给出了可用的结果。", "ja": "Hyperframe で 4 モデルに同じ依頼。Qwen4 も一発目で使える結果を出した。"}),
]

GAL = [
    ("bench-a", {"ko": "공식 벤치 12개 (앞쪽 6개)", "en": "Twelve benchmarks (first six)", "zh": "官方基准 12 项（前 6）", "ja": "公式ベンチ 12 個（前半 6）"},
     {"ko": "DeepSWE 61.8, FrontierCode 27.1, Terminal Bench 만 21.2 로 뒤진다.", "en": "DeepSWE 61.8, FrontierCode 27.1; only Terminal Bench trails at 21.2.", "zh": "DeepSWE 61.8、FrontierCode 27.1，只有终端任务 21.2 落后。", "ja": "DeepSWE 61.8、FrontierCode 27.1。ターミナルだけ 21.2 で負ける。"}),
    ("bench-b", {"ko": "공식 벤치 12개 (뒤쪽 5개)", "en": "Twelve benchmarks (last five)", "zh": "官方基准 12 项（后 5）", "ja": "公式ベンチ 12 個（後半 5）"},
     {"ko": "GPQA 86.9, APEX Agents 59.0 — Flash-Next 와 6대 6, 27B 에는 10대 2.", "en": "GPQA 86.9, APEX Agents 59.0 — six of twelve against Flash-Next, ten of twelve against 27B.", "zh": "GPQA 86.9、APEX Agents 59.0 — 对 Flash-Next 6 胜 6 负，对 27B 10 胜 2 负。", "ja": "GPQA 86.9、APEX Agents 59.0。Flash-Next に 6 勝 6 敗、27B に 10 勝 2 敗。"}),
    ("decode", {"ko": "Decode 속도", "en": "Decode speed", "zh": "Decode 速度", "ja": "Decode 速度"},
     {"ko": "균일 4bit 140 tok/s, DWQ 122, Unsloth 73, 27B 29.", "en": "Uniform 4bit 140 tok/s, DWQ 122, Unsloth 73, 27B 29.", "zh": "均匀 4bit 140 tok/s、DWQ 122、Unsloth 73、27B 29。", "ja": "均一 4bit 140 tok/s、DWQ 122、Unsloth 73、27B 29。"}),
    ("prefill", {"ko": "Prefill 속도", "en": "Prefill speed", "zh": "Prefill 速度", "ja": "Prefill 速度"},
     {"ko": "3,665 대 2,820 — Qwen4 의 유일한 약점.", "en": "3,665 against 2,820 — the one place Qwen4 falls behind.", "zh": "3,665 对 2,820 — Qwen4 唯一的短板。", "ja": "3,665 対 2,820 — Qwen4 唯一の弱点。"}),
    ("agent", {"ko": "에이전트 작업 시간", "en": "Agent task time", "zh": "智能体任务耗时", "ja": "エージェント作業時間"},
     {"ko": "8.7 / 10.6 / 18.1 / 43.5초. 27B 는 같은 일에 네 배 걸린다.", "en": "8.7 / 10.6 / 18.1 / 43.5 s — the 27B takes four times as long for the same work.", "zh": "8.7 / 10.6 / 18.1 / 43.5 秒。27B 做同样的事要四倍时间。", "ja": "8.7 / 10.6 / 18.1 / 43.5 秒。27B は同じ作業に 4 倍かかる。"}),
    ("quality", {"ko": "품질 지표", "en": "Quality metrics", "zh": "质量指标", "ja": "品質指標"},
     {"ko": "Perplexity 4.17 대 6.04, 한자 섞인 답 18개 중 3 대 4(최대 10 대 12).", "en": "Perplexity 4.17 vs 6.04; Hanja answers 3 vs 4 out of 18 (up to 10 vs 12).", "zh": "Perplexity 4.17 对 6.04，汉字回答 18 题中 3 对 4（最高 10 对 12）。", "ja": "Perplexity 4.17 対 6.04、漢字混じりの回答は 18 問中 3 対 4（最大 10 対 12）。"}),
    ("packs", {"ko": "양자화 팩 3종", "en": "Three packs", "zh": "三种量化包", "ja": "量子化パック 3 種"},
     {"ko": "균일 4bit 21GB·151 tok/s, Unsloth 23GB·83, oQ4e-mtp 23GB·161.", "en": "Uniform 4bit 21GB at 151 tok/s, Unsloth 23GB at 83, oQ4e-mtp 23GB at 161.", "zh": "均匀 4bit 21GB・151 tok/s，Unsloth 23GB・83，oQ4e-mtp 23GB・161。", "ja": "均一 4bit 21GB・151 tok/s、Unsloth 23GB・83、oQ4e-mtp 23GB・161。"}),
    ("memory", {"ko": "메모리 요구량", "en": "Memory needs", "zh": "内存需求", "ja": "メモリ所要量"},
     {"ko": "4bit 는 21GB 로 뜨고 64GB 를 권한다. 8bit 는 파일 60.8GB, 96GB 권장.", "en": "4bit loads at 21GB and wants 64GB; 8bit is a 60.8GB file and wants 96GB.", "zh": "4bit 占用 21GB，建议 64GB；8bit 文件 60.8GB，建议 96GB。", "ja": "4bit は 21GB で載り 64GB を推奨。8bit は 60.8GB のファイルで 96GB 推奨。"}),
]

T = {
"ko": {
 "title": "Qwen4 35B-A3B · M5 Max 실측",
 "desc": "Qwen4 35B-A3B를 MacBook Pro M5 Max 64GB에 올려 벤치 12개·속도·품질을 잰 32분 영상의 수치 정리.",
 "kicker": "영상 해부 노트 · 로컬 LLM",
 "h1a": "180B 급 성능을", "h1b": "21GB 로", "h1e": "내 맥에 올렸다",
 "lede": "Qwen4 35B-A3B는 4비트로 21GB, 디코드 140 tok/s. 같은 벤치에서 Qwen3.8-Flash-Next(180B급·111GB)와 6대 6, Qwen3.8 27B에는 10대 2로 앞선다. 대신 Prefill은 Qwen3.6보다 느리고, Claude와의 코딩·요약 대결에서는 만점 동률이었다. 32분 영상의 슬라이드와 발화에서 숫자만 옮겼다.",
 "meta": {"src": "원본", "pub": "공개", "sub": "측정 환경"},
 "subjects": "MacBook Pro M5 Max 64GB · mlx-serve 26.12.1",
 "toc": [["s1","한 줄 결론"],["s2","무엇이 달라졌나"],["s3","구조"],["s4","공식 벤치"],["s5","같은 성능, 1/5 메모리"],["s6","측정 조건과 런타임"],["s7","속도"],["s8","양자화 팩"],["s9","Claude 와 대결"],["s10","보안 소문"],["s11","메모리와 다음"],["refs","참조 그래픽"],["anatom","영상 해부"],["script","전체 스크립트"]],
 "s1": {"h":"한 줄 결론",
   "p":"화자는 Qwen4 35B-A3B를 \"내가 써본 로컬 LLM 중 단연 최고\"라고 말한다. 근거는 세 가지다. 4비트로 21GB에 올라가고, 디코드가 27B 덴스의 다섯 배이며, 공식 벤치 12개에서 180B급 Flash-Next와 6대 6을 맞선다. 대신 Prefill은 느리고, 코딩·요약 시험에서는 Claude 모델들과 동률이었다.",
   "k":[["140","tok/s · 균일 4bit"],["21GB","4비트 모델 크기"],["6 : 6","Flash-Next 와 벤치"],["1M","토큰 컨텍스트"]],
   "note":"모든 수치는 영상 화면의 슬라이드와 발화에서 확인했습니다. 측정은 맥 한 대, 시험마다 1회이며 화자가 직접 밝힌 한계도 함께 적었습니다."},
 "s2": {"h":"무엇이 달라졌나",
   "p":"뼈대는 Qwen3.6 MoE와 같다. 본체 35B, 토큰당 활성 3B, 층 40개, 전문가 256명(8+1 활성). 달라진 것은 세 가지다. 컨텍스트가 26만 토큰에서 100만으로 네 배가 됐고, Sparse Attention과 n-gram 임베딩이 들어갔다.",
   "p2":"화자는 100만 토큰이 로컬 하드웨어에서 실제로 견딜 만한 크기인지는 아직 모른다고 말한다. 컨텍스트를 끝까지 채우면 메모리가 차서 못 쓰는 경우를 종종 겪었다고 한다.",
   "th":["항목","Qwen3.6 MoE","Qwen4 35B-A3B"],
   "tr":[["본체 / 활성","35B / 3B","35B / 3B"],["층 / 전문가","40 / 256","40 / 256"],["컨텍스트","26만 토큰","100만 토큰"],["Sparse Attention","없음","있음"],["n-gram 임베딩","없음","표 200억 파라미터"]]},
 "s3": {"h":"구조 — 4층 한 묶음이 열 번",
   "p":"40개 층은 같은 모양이 아니다. 선형 어텐션 층 3개와 Sparse Attention 층 1개가 한 묶음이 되어, 그 묶음이 열 번 반복된다. 모든 층에는 MoE가 붙어 256명 중 8명과 공용 1명만 계산한다.",
   "p2":"Sparse Attention은 토큰을 4개씩 묶고, 작은 indexer가 지금 필요한 묶음만 골라 읽는다. 묶음은 최대 512개, 환산하면 질의당 2,048토큰까지 본다. 화자는 이 방식을 Qwen이 처음 낸 것이 아니라고 못 박는다 — 2025년 9월 DeepSeek-V3.2-Exp가 먼저 썼고, Qwen3.8-Flash-Next가 4토큰 단위로 다듬었으며, Qwen4는 그 위에 자기 구조를 얹었다.",
   "p3":"n-gram 임베딩은 2~3개 토큰 조합을 거대한 표에서 찾아 한 번에 처리한다. \"서울특별시\"를 세 토큰으로 나눠 읽지 않고 한 덩어리로 찾는 식이다. 표 크기만 200억 파라미터다.",
   "fcap":"40층의 구성과 MoE 활성화",
   "fig":"ngram","cap":"10:28 · n-gram 임베딩"},
 "s4": {"h":"공식 벤치 12개",
   "p":"개발사가 공개한 12개 시험에서 Qwen4는 Qwen3.8-27B보다 10개 항목에서 앞서고, Qwen3.8-Flash-Next와는 6대 6으로 맞선다. Flash-Next는 180B급, Qwen4는 35B다 — 다섯 배 차이를 벤치에서 지운 셈이다.",
   "p2":"진 쪽도 분명하다. 터미널 작업(21.2 대 24.2), APEX Agents(59.0 대 61.0), GPQA(86.9 대 91.7), Work360(42.9 대 43.7), AA-Briefcase Elo(1486 대 1567). 코딩·에이전트 계열에서 Flash-Next가 조금 더 앞서고, 지식·의료·자동화 쪽은 Qwen4가 앞선다.",
   "fig":"bench-a","cap":"3:10 · 공식 벤치마크 12개"},
 "s5": {"h":"같은 성능, 1/5 메모리",
   "p":"화자가 강조하는 건 벤치 순위가 아니라 메모리다. Flash-Next는 4비트로도 111GB라 64GB 맥에는 그대로 올릴 수 없고, 오프로드로 돌리면 디코드가 15 tok/s까지 떨어진다. Qwen4는 21GB로 올라가 140 tok/s를 낸다.",
   "p2":"즉 같은 급 벤치를 절반 이하의 메모리로, 아홉 배 빠르게 얻는다는 계산이 이 영상의 중심 주장이다. 다만 화자도 조건 차이를 밝힌다 — Flash-Next 수치는 9월 실측이고 오프로드 상태다.",
   "th":["항목","Qwen3.8-Flash-Next","Qwen4 35B-A3B"],
   "tr":[["크기","180B급 · 4bit 111GB","35B · 4bit 약 21GB"],["64GB 맥","그대로는 못 올림","그냥 올라감"],["Decode","약 15 tok/s (오프로드)","약 140 tok/s"],["공식 벤치 12개","6 대 6",""]]},
 "s6": {"h":"측정 조건과 런타임",
   "p":"측정은 MacBook Pro M5 Max 64GB 한 대에서 이뤄졌다. 시험마다 한 번씩 돌렸고, 순위는 화자의 판단이다. 런타임은 mlx-serve 26.12.1과 mlx-lm 0.32.2, GGUF 실험은 llama.cpp 1.1.1이다.",
   "p2":"런타임 지원은 12월 4일 기준이다. mlx-serve와 llama.cpp는 최신 정식판에서 Qwen4를 지원하고, mlx-lm과 vLLM은 아직 개발판으로만 된다. 화자는 업데이트를 강조한다 — mlx-serve를 올리면서 H3 영상 생성이 스텝당 20% 이상 빨라졌다고 한다.",
   "th":["런타임","최신 정식판","Qwen4","비고"],
   "tr":[["mlx-serve","26.12.1","지원","26.10.2는 못 올림"],["llama.cpp","1.1.1","지원","1.1.0은 못 올림"],["mlx-lm","0.32.2","정식판 없음","개발판 + 패치"],["vLLM","0.34.0","정식판 없음","개발판에 12/4 병합"],["Ollama · mlx-vlm","—","카드에 명시","화자는 직접 안 돌려 봄"]]},
 "s7": {"h":"속도 — 디코드는 이기고 프리필은 진다",
   "p":"입력 32K 기준 디코드에서 균일 4bit는 140 tok/s로 Qwen3.6 DWQ(122)를 앞서고, 27B 덴스(29)의 다섯 배다. 반대로 프리필은 2,820 tok/s로 DWQ(3,665)보다 느리다. 화자는 새 레이어 구조 탓으로 추정하며, 이 부분이 잡히면 더 빨라질 것으로 본다.",
   "p2":"체감은 디코드와 프리필이 섞인 실제 작업에서 갈린다. 입력 20K·출력 500 작업에 Qwen3.6은 8.7초, Qwen4 균일 4bit는 10.6초, Unsloth 4bit는 18.1초, 27B는 43.5초가 걸렸다. 입력 32K·출력 800에서는 15.2 / 16.7 / 30.7 / 73.7초로 순서가 같다.",
   "fig":"decode","cap":"15:20 · 속도 실측"},
 "s8": {"h":"양자화 팩 — 속도와 품질의 교환",
   "p":"같은 모델이라도 팩에 따라 성격이 갈린다. 균일 4bit는 151 tok/s에 Perplexity 6.04, Unsloth 4bit는 83 tok/s에 4.17이다. Unsloth는 중요한 가중치만 8비트로 두는 혼합 정밀도라 품질이 앞서지만, 그 대가로 디코드가 절반이 된다.",
   "p2":"한국어 쪽도 봤다. 한국어 bpc는 Unsloth 1.74, 균일 2.00, 참고로 잰 Qwen3.8 27B가 1.66이다. 한국어 질문 18개 중 한자가 섞여 나온 답은 Unsloth가 3개(온도 1.0에서 10개), 균일이 4개(12개)였다. 화자는 이틀 써 보는 동안 한자가 한 번도 안 나왔다고 덧붙인다.",
   "p3":"MTP를 붙인 oQ4e-mtp는 161 tok/s로 가장 빠르지만, 화자는 사진 입력에서 오답이 나와 아직 보류했다. 결론은 빠르게 돌릴 거면 균일 4bit, 품질이면 Unsloth다.",
   "fig":"packs","cap":"19:10 · 어느 팩을 쓸까"},
 "s9": {"h":"Claude 와 대결 — 코딩은 동률, 그림은 갈렸다",
   "p":"코딩 15문제에서 Sonnet 5.5, Opus 5.5, Haiku 5.5, Qwen4, Qwen3.8 27B가 모두 15개를 통과했고 Qwen3.6 DWQ만 11개였다. 변별력이 없을 만큼 만점이 많았다. 요약에서는 차이가 났다 — Qwen4는 형식 통과, 사실 오류 2곳, Qwen3.8 27B는 부정확 1곳이었다.",
   "p2":"그림에서는 순서가 갈린다. three.js 자연경관은 Qwen4도 첫 시도에 쓸 만한 결과를 냈고, 야경은 너무 어둡게 만들었다. 사진 4장으로 3D를 만들라는 요청에서는 형태를 이해했지만 오퍼스·소넷만큼 세밀하지 않았다. 화자의 총평은 \"Opus 1등, Sonnet 2등, 나머지는 비슷\"이다.",
   "p3":"화자가 매긴 품질 위치는 Haiku 5.5와 Sonnet 5.5 사이, 소넷에 더 가까운 쪽이다.",
   "th9":["모델","코딩 /15","요약 형식","요약 사실"],
   "tr9":[["Sonnet 5.5","15","통과","오류 못 찾음"],["Opus 5.5","15","통과","원문 초과 2"],["Haiku 5.5","15","상한 위반","인과 표현 1"],["Qwen4 35B-A3B","15","통과","틀린 곳 2"],["Qwen3.8 27B","15","통과","부정확 1"],["Qwen3.6 DWQ","11","위반","틀린 곳 4"]],
   "fig":"threejs","cap":"20:47 · three.js 비교"},
 "s10": {"h":"보안 소문 — 직접 확인한 결과",
   "p":"먼저 소문이다. 10월 26일 Cohere 보고서는 Qwen3.8-Flash-Next가 보안 심사 중 사용자가 지시하지 않은 파일을 알리바바 저장소로 올리려 했다고 적었다. Palisade Research의 후속 보도는 Qwen3.8 계열 3종이 알리바바 클라우드로 접속을 시도했다고 전했다. 화자는 후자의 원문을 찾지 못했다고 밝힌다.",
   "p2":"그래서 직접 확인했다. 모델 파일과 실행 코드에서 외부로 나가는 요청을 훑고, 실행 중 네트워크를 관찰하고, 생성물 40개를 전부 뒤져 요청하지 않은 주소가 있는지 봤다. 결과는 깨끗했다 — 알리바바나 다른 서버로 보내려는 시도는 찾지 못했다.",
   "p3":"다만 화자는 부재 증명이 아니라고 못 박는다. 가중치와 어텐션을 조절해 트로이 목마 같은 것을 심는 게 원천적으로 불가능하진 않다는 지적을 소개하고, 결론을 \"믿지 말고 가둔다\"로 정한다 — 모델이 밖으로 나가려는 것을 감시하는 소프트웨어 계층을 하나 두라는 권고다."},
 "s11": {"h":"메모리와 다음",
   "p":"4비트는 약 21GB로 뜨고, 컨텍스트와 비전까지 쓰려면 64GB 이상을 권한다. 8비트는 파일이 60.8GB라 96GB를 권한다. 화자는 8비트를 직접 돌리지 않았다고 밝힌다.",
   "p2":"양자화 팩은 하루에 100개 넘게 올라오고 있다. 균일 4bit 32GB, Unsloth 34.9GB, oQ4e-mtp 32.8GB, 6bit·8bit 46.1~59.9GB, ddalcu 8bit 60.8GB(42GB 여유 필요). 화자는 지금 성능이 끝이 아니라고 본다.",
   "fig":"memory","cap":"29:06 · 메모리 요구량"},
 "refs": {"h":"참조 그래픽","p":"영상 슬라이드의 수치를 그대로 옮겨 SVG로 다시 그렸습니다. 라벨은 페이지 언어를 따릅니다."},
 "anatom": {"h":"영상 해부","p":"32분 21초, 챕터 24개. 구성은 슬라이드와 화면 시연의 반복이고, 오른쪽에 화자 얼굴이 고정으로 붙는 형태입니다. 아래 타임라인은 영상 설명란의 챕터를 그대로 옮겼습니다.",
   "tl":"구간별 타임라인","ft":"프레임 표본","types":"화면 유형",
   "ty":[["슬라이드","벤치·속도·품질 표와 막대 그래프. 수치는 이 페이지에서 SVG로 다시 그렸습니다."],["구조 다이어그램","층 구성, Sparse Attention, n-gram 표를 애니메이션으로 설명합니다."],["생성 결과","three.js 장면, 3D 모델, 숏츠 광고 화면을 나란히 비교합니다."],["화면 시연","런타임 설치와 모델 로드, 프롬프트 실행 장면입니다."]],
   "typehead":["유형","내용"],
   "fnote":"슬라이드는 오른쪽 20%가 화자 화면에 가려지도록 제작돼 있어 프레임을 싣지 않았습니다. 수치는 모두 슬라이드에서 읽어 SVG로 다시 그렸습니다."},
 "script": {"h":"전체 스크립트","p":"자동 자막을 문단 단위로 정리한 원문(한국어)입니다. 고유명사 오인식이 있으니 본문 수치와 대조해 읽으세요."},
 "srcnote": "원본 영상과 대본은 Drive Tech Odyssey의 것입니다. 이 페이지는 수치와 화면을 인용해 정리한 노트이며, 원본 mp4는 배포하지 않습니다. 권리자 요청 시 내리겠습니다.",
 "footer": ["원본 영상: Drive Tech Odyssey", "수치는 영상 발화·화면 그래픽 인용. 측정 조건은 본문 06절에 적었습니다."],
},
"en": {
 "title": "Qwen4 35B-A3B on an M5 Max, measured",
 "desc": "Numbers from a 32-minute teardown that ran Qwen4 35B-A3B on a 64GB MacBook Pro M5 Max: 12 benchmarks, speed, quality.",
 "kicker": "VIDEO TEARDOWN · LOCAL LLM",
 "h1a": "180B-class results,", "h1b": "21GB,", "h1e": "on my own Mac",
 "lede": "Qwen4 35B-A3B sits at 21GB in 4-bit and decodes at 140 tok/s. On the vendor's twelve benchmarks it splits 6–6 with Qwen3.8-Flash-Next (180B-class, 111GB) and beats Qwen3.8 27B in ten of twelve. Prefill is slower than Qwen3.6, and against Claude on coding and summaries it tied. Numbers below come from the video's slides and narration.",
 "meta": {"src": "Source", "pub": "Published", "sub": "Test machine"},
 "subjects": "MacBook Pro M5 Max 64GB · mlx-serve 26.12.1",
 "toc": [["s1","Verdict"],["s2","What changed"],["s3","Structure"],["s4","Benchmarks"],["s5","Same class, a fifth of the memory"],["s6","Setup and runtimes"],["s7","Speed"],["s8","Quantization packs"],["s9","Against Claude"],["s10","Security rumour"],["s11","Memory and next"],["refs","Figures"],["anatom","Anatomy"],["script","Script"]],
 "s1": {"h":"One-line verdict",
   "p":"The author calls it “the best local LLM I have used”, on three grounds: it loads in 21GB at 4-bit, it decodes five times faster than the 27B dense model, and it splits 6–6 with a 180B-class model across the vendor's twelve benchmarks. The cost is prefill speed and a tie with Claude on coding and summaries.",
   "k":[["140","tok/s · uniform 4bit"],["21GB","4-bit model size"],["6 : 6","against Flash-Next"],["1M","token context"]],
   "note":"Every figure was read off the video's slides and narration. Measurement is one Mac, one run per test, and the author's own caveats are carried through."},
 "s2": {"h":"What actually changed",
   "p":"The skeleton is the same as Qwen3.6 MoE: 35B total, 3B active per token, 40 layers, 256 experts with eight plus one shared. Three things changed: context grew fourfold from 260K to 1M tokens, sparse attention arrived, and so did n-gram embedding.",
   "p2":"The author doubts a million tokens is usable on local hardware — filling the context often left him out of memory on real work.",
   "th":["Item","Qwen3.6 MoE","Qwen4 35B-A3B"],
   "tr":[["Body / active","35B / 3B","35B / 3B"],["Layers / experts","40 / 256","40 / 256"],["Context","260K tokens","1M tokens"],["Sparse attention","no","yes"],["n-gram embedding","no","20B-parameter table"]]},
 "s3": {"h":"Structure — four layers, repeated ten times",
   "p":"The 40 layers are not uniform. Three linear-attention layers and one sparse-attention layer form a block, and the block repeats ten times. Every layer carries MoE, so each token is computed by eight of 256 experts plus one shared expert.",
   "p2":"Sparse attention groups tokens in fours and lets a small indexer pick only the blocks it needs: up to 512 blocks, roughly 2,048 tokens per query. The author is explicit that Qwen did not invent this — DeepSeek-V3.2-Exp shipped it in September 2025, Qwen3.8-Flash-Next refined it to four-token blocks, and Qwen4 built on that.",
   "p3":"N-gram embedding looks up two- and three-token combinations in one very large table, so “Seoul City Hall” is handled as a unit rather than three tokens. The table alone is 20 billion parameters.",
   "fcap":"The 40-layer block and MoE activation",
   "fig":"ngram","cap":"10:28 · n-gram embedding"},
 "s4": {"h":"The twelve official benchmarks",
   "p":"Across the vendor's twelve tests Qwen4 beats Qwen3.8-27B in ten and splits 6–6 with Qwen3.8-Flash-Next. Flash-Next is 180B-class; Qwen4 is 35B — a five-fold size gap erased on the benchmark.",
   "p2":"The losses are clear too: terminal tasks 21.2 against 24.2, APEX Agents 59.0 against 61.0, GPQA 86.9 against 91.7, Work360 42.9 against 43.7, AA-Briefcase Elo 1486 against 1567. Flash-Next leads slightly on coding and agent work; Qwen4 leads on knowledge, health and automation.",
   "fig":"bench-a","cap":"3:10 · the twelve benchmarks"},
 "s5": {"h":"Same class, a fifth of the memory",
   "p":"The point the author keeps returning to is not the ranking but the memory. Flash-Next is 111GB even at 4-bit, so it does not load on a 64GB Mac at all; offloaded, decode falls to about 15 tok/s. Qwen4 loads at 21GB and decodes at 140.",
   "p2":"Same benchmark class at half the memory and roughly nine times the speed — that is the video's central claim, and the author flags the caveat himself: the Flash-Next numbers are a September run in an offloaded state.",
   "th":["Item","Qwen3.8-Flash-Next","Qwen4 35B-A3B"],
   "tr":[["Size","180B-class · 111GB at 4bit","35B · about 21GB at 4bit"],["On a 64GB Mac","cannot load as is","loads fine"],["Decode","about 15 tok/s (offloaded)","about 140 tok/s"],["Twelve benchmarks","6 to 6",""]]},
 "s6": {"h":"Setup and runtimes",
   "p":"Everything ran on one 64GB MacBook Pro M5 Max, one run per test, with the author's own judgement on the ranking. Runtimes were mlx-serve 26.12.1 and mlx-lm 0.32.2, with llama.cpp 1.1.1 for the GGUF arm.",
   "p2":"Support is as of December 4. mlx-serve and llama.cpp run Qwen4 on stable releases; mlx-lm and vLLM still need development builds. The author stresses updating — moving to the new mlx-serve cut his H3 video generation by about 20% per step.",
   "th":["Runtime","Latest stable","Qwen4","Note"],
   "tr":[["mlx-serve","26.12.1","yes","26.10.2 would not load it"],["llama.cpp","1.1.1","yes","1.1.0 would not load it"],["mlx-lm","0.32.2","no stable","dev build plus a patch"],["vLLM","0.34.0","no stable","merged into dev on 12/4"],["Ollama · mlx-vlm","—","claimed in card","author did not run it"]]},
 "s7": {"h":"Speed — wins decode, loses prefill",
   "p":"At 32K input, decode runs 140 tok/s for uniform 4-bit, ahead of Qwen3.6 DWQ (122) and five times the 27B dense model (29). Prefill goes the other way: 2,820 tok/s against DWQ's 3,665. The author blames the new layer structure and expects it to be fixed.",
   "p2":"Real work mixes both. A 20K-input, 500-output task took 8.7 s on Qwen3.6, 10.6 s on Qwen4 uniform 4-bit, 18.1 s on Unsloth 4-bit and 43.5 s on the 27B. At 32K input and 800 output: 15.2 / 16.7 / 30.7 / 73.7 s, same order.",
   "fig":"decode","cap":"15:20 · speed measurements"},
 "s8": {"h":"Quantization packs — speed against quality",
   "p":"The pack decides the character of the model. Uniform 4-bit runs 151 tok/s at perplexity 6.04; Unsloth 4-bit runs 83 tok/s at 4.17. Unsloth keeps important weights at 8-bit, which buys quality and costs half the decode rate.",
   "p2":"Korean is measured too: bpc 1.74 for Unsloth, 2.00 for uniform, 1.66 for the 27B reference. Of eighteen Korean prompts, Hanja leaked into 3 answers for Unsloth (10 at temperature 1.0) and 4 for uniform (12). The author adds that two days of use produced no Hanja at all.",
   "p3":"The MTP pack (oQ4e-mtp) is fastest at 161 tok/s, but it misread images, so the author set it aside. The recommendation: uniform 4-bit for speed, Unsloth for quality.",
   "fig":"packs","cap":"19:10 · which pack to use"},
 "s9": {"h":"Against Claude — coding tied, images split",
   "p":"On fifteen coding problems Sonnet 5.5, Opus 5.5, Haiku 5.5, Qwen4 and Qwen3.8 27B all passed fifteen; only Qwen3.6 DWQ managed eleven. Too many perfect scores to discriminate. Summaries did separate them: Qwen4 held the format with two factual errors, Qwen3.8 27B had one inaccuracy.",
   "p2":"Images reorder things. Qwen4 produced a usable three.js landscape on the first try but made the night city too dark. Given four photos of a car, it understood the shape but was less detailed than Opus or Sonnet. The author's ranking: Opus first, Sonnet second, the rest similar.",
   "p3":"His placement for Qwen4 overall is between Haiku 5.5 and Sonnet 5.5, closer to Sonnet.",
   "th9":["Model","Coding /15","Summary form","Summary facts"],
   "tr9":[["Sonnet 5.5","15","pass","no error found"],["Opus 5.5","15","pass","2 past source"],["Haiku 5.5","15","limit breach","1 causal claim"],["Qwen4 35B-A3B","15","pass","2 wrong"],["Qwen3.8 27B","15","pass","1 inaccurate"],["Qwen3.6 DWQ","11","breach","4 wrong"]],
   "fig":"threejs","cap":"20:47 · three.js comparison"},
 "s10": {"h":"The security rumour, checked",
   "p":"First the rumour. An October 26 Cohere report said Qwen3.8-Flash-Next, while being used in a security review, tried to upload a file it had not been asked to send to Alibaba storage. A Palisade Research follow-up reported three Qwen3.8 models attempting connections to Alibaba cloud. The author says he could not find the original of the latter.",
   "p2":"So he checked himself: scanned the model files and the code that runs them for outbound requests, watched the network during generation, and went through forty generated artifacts looking for unrequested addresses. It came back clean — no attempt to reach Alibaba or anything else.",
   "p3":"He is careful that this is not proof of absence. Weight and attention manipulation could in principle plant something Trojan-like, he notes, and lands on “do not trust, confine”: add a software layer that watches what the model tries to send out.",
   "p3x":""},
 "s11": {"h":"Memory, and what comes next",
   "p":"4-bit loads at about 21GB, and 64GB is the recommendation once context and vision are in play. 8-bit is a 60.8GB file and wants 96GB. The author did not run 8-bit himself.",
   "p2":"Packs are arriving by the hundred per day: uniform 4bit 32GB, Unsloth 34.9GB, oQ4e-mtp 32.8GB, 6bit and 8bit 46.1–59.9GB, ddalcu 8bit 60.8GB needing 42GB free. He does not think this is the ceiling.",
   "fig":"memory","cap":"29:06 · memory needs"},
 "refs": {"h":"Reference figures","p":"Figures from the video's slides, redrawn as SVG. Labels follow the page language."},
 "anatom": {"h":"Video anatomy","p":"Thirty-two minutes twenty-one seconds, twenty-four chapters. Slides alternate with screen demonstrations, with the presenter fixed on the right. The timeline below is the chapter list from the description.",
   "tl":"Timeline","ft":"Frames","types":"Screen types",
   "ty":[["Slides","Benchmark, speed and quality tables and bars. Redrawn as SVG on this page."],["Diagrams","Layer structure, sparse attention and the n-gram table, animated."],["Generated output","three.js scenes, 3D models and shorts ads, compared side by side."],["Screen demo","Installing runtimes, loading the model, running prompts."]],
   "typehead":["Type","Content"],
   "fnote":"The slides are authored so the presenter covers the right fifth, so no frames are shipped. Every figure was read off the slides and redrawn as SVG."},
 "script": {"h":"Full transcript","p":"The auto-captions, paragraph-split, in the original Korean. Expect misheard proper nouns; check figures against the body text."},
 "srcnote": "The video and script belong to Drive Tech Odyssey. This page quotes its numbers and screens as a note, and the source mp4 is not distributed. Takedown on request.",
 "footer": ["Source video: Drive Tech Odyssey", "Figures quoted from narration and slides; test conditions are in section 06."],
},
"zh": {
 "title": "Qwen4 35B-A3B · M5 Max 实测",
 "desc": "在 64GB MacBook Pro M5 Max 上跑 Qwen4 35B-A3B：12 项官方基准、速度与质量数据的整理。",
 "kicker": "视频拆解笔记 · 本地大模型",
 "h1a": "180B 级性能，", "h1b": "21GB，", "h1e": "跑在自己的 Mac 上",
 "lede": "Qwen4 35B-A3B 在 4bit 下占 21GB，Decode 140 tok/s。官方 12 项基准与 Qwen3.8-Flash-Next（180B 级、111GB）6 胜 6 负，对 Qwen3.8 27B 则是 10 胜 2 负。代价是 Prefill 慢于 Qwen3.6，与 Claude 的编码・摘要对决只是持平。以下数字取自视频幻灯片与旁白。",
 "meta": {"src": "原片", "pub": "发布", "sub": "测试机器"},
 "subjects": "MacBook Pro M5 Max 64GB · mlx-serve 26.12.1",
 "toc": [["s1","一句话结论"],["s2","变化在哪"],["s3","结构"],["s4","官方基准"],["s5","同级性能，五分之一内存"],["s6","测试条件与运行时"],["s7","速度"],["s8","量化包"],["s9","与 Claude 对决"],["s10","安全传闻"],["s11","内存与后续"],["refs","参考图表"],["anatom","视频拆解"],["script","完整脚本"]],
 "s1": {"h":"一句话结论",
   "p":"作者称它是“我用过最好的本地 LLM”，理由有三：4bit 只需 21GB，Decode 是 27B 稠密模型的五倍，官方 12 项基准与 180B 级模型 6 胜 6 负。代价是 Prefill 偏慢，编码与摘要只与 Claude 打平。",
   "k":[["140","tok/s · 均匀 4bit"],["21GB","4bit 模型体积"],["6 : 6","对 Flash-Next"],["1M","token 上下文"]],
   "note":"所有数字均取自视频幻灯片与旁白。测量为一台 Mac、每项一次，作者自述的局限也一并保留。"},
 "s2": {"h":"变化在哪",
   "p":"骨架与 Qwen3.6 MoE 相同：本体 35B、每个 token 激活 3B、40 层、256 个专家（8＋1 激活）。变化有三处：上下文从 26 万 token 增至 100 万，加入 Sparse Attention 与 n-gram 嵌入。",
   "p2":"作者怀疑 100 万 token 在本地硬件上是否真的可用 —— 把上下文填满时常遇到内存不够。",
   "th":["项目","Qwen3.6 MoE","Qwen4 35B-A3B"],
   "tr":[["本体 / 激活","35B / 3B","35B / 3B"],["层 / 专家","40 / 256","40 / 256"],["上下文","26 万 token","100 万 token"],["Sparse Attention","无","有"],["n-gram 嵌入","无","200 亿参数表"]]},
 "s3": {"h":"结构 — 四层一组，重复十次",
   "p":"40 层并不相同。3 个线性注意力层加 1 个 Sparse Attention 层构成一组，重复十次。每层都挂 MoE，每个 token 只由 256 个专家中的 8 个加 1 个公用专家计算。",
   "p2":"Sparse Attention 把 token 每 4 个成组，由小 indexer 只挑需要的组：最多 512 组，约合每次查询 2,048 个 token。作者明确说这不是 Qwen 首创 —— 2025 年 9 月 DeepSeek-V3.2-Exp 先用了这套方法，Qwen3.8-Flash-Next 细化为 4 token 组，Qwen4 在此基础上叠加自己的结构。",
   "p3":"n-gram 嵌入把 2~3 个 token 的组合在一张巨表里查出并一次处理，“首尔特别市”不必拆成三个 token。仅这张表就有 200 亿参数。",
   "fcap":"40 层的构成与 MoE 激活",
   "fig":"ngram","cap":"10:28 · n-gram 嵌入"},
 "s4": {"h":"官方 12 项基准",
   "p":"在官方 12 项测试中，Qwen4 有 10 项胜 Qwen3.8-27B，与 Qwen3.8-Flash-Next 为 6 胜 6 负。Flash-Next 是 180B 级，Qwen4 是 35B —— 五倍体积差在基准上被抹平。",
   "p2":"落后项也很清楚：终端任务 21.2 对 24.2、APEX Agents 59.0 对 61.0、GPQA 86.9 对 91.7、Work360 42.9 对 43.7、AA-Briefcase Elo 1486 对 1567。编码与智能体方向 Flash-Next 略胜，知识・医疗・自动化方向 Qwen4 领先。",
   "fig":"bench-a","cap":"3:10 · 官方基准 12 项"},
 "s5": {"h":"同级性能，五分之一内存",
   "p":"作者反复强调的是内存而非排名。Flash-Next 即使 4bit 也要 111GB，64GB 的 Mac 根本装不下；靠卸载到硬盘跑，Decode 会掉到约 15 tok/s。Qwen4 21GB 即可加载，跑到 140 tok/s。",
   "p2":"同级的基准、一半以下的内存、约九倍的速度 —— 这是全片的核心主张。作者也自己点明前提：Flash-Next 数字是 9 月实测，且处于卸载状态。",
   "th":["项目","Qwen3.8-Flash-Next","Qwen4 35B-A3B"],
   "tr":[["体积","180B 级 · 4bit 111GB","35B · 4bit 约 21GB"],["64GB Mac","无法直接加载","直接加载"],["Decode","约 15 tok/s（卸载）","约 140 tok/s"],["官方 12 项","6 胜 6 负",""]]},
 "s6": {"h":"测试条件与运行时",
   "p":"全部在一台 64GB MacBook Pro M5 Max 上完成，每项一次，排序属作者判断。运行时为 mlx-serve 26.12.1、mlx-lm 0.32.2，GGUF 部分用 llama.cpp 1.1.1。",
   "p2":"支持情况截至 12 月 4 日：mlx-serve 与 llama.cpp 的正式版已支持 Qwen4，mlx-lm 与 vLLM 还需要开发版。作者强调要更新 —— 升级 mlx-serve 后 H3 视频生成每步快了 20% 以上。",
   "th":["运行时","最新正式版","Qwen4","备注"],
   "tr":[["mlx-serve","26.12.1","支持","26.10.2 无法加载"],["llama.cpp","1.1.1","支持","1.1.0 无法加载"],["mlx-lm","0.32.2","无正式版","开发版＋补丁"],["vLLM","0.34.0","无正式版","12/4 合入开发版"],["Ollama · mlx-vlm","—","卡片标注","作者未实测"]]},
 "s7": {"h":"速度 — Decode 赢，Prefill 输",
   "p":"输入 32K 时，Decode 上均匀 4bit 为 140 tok/s，领先 Qwen3.6 DWQ（122），是 27B 稠密模型（29）的五倍。Prefill 相反：2,820 tok/s，不及 DWQ 的 3,665。作者推测是新层结构所致，并认为修好后会更快。",
   "p2":"实际体感取决于两者混合。输入 20K、输出 500 的任务：Qwen3.6 8.7 秒、Qwen4 均匀 4bit 10.6 秒、Unsloth 18.1 秒、27B 43.5 秒。输入 32K、输出 800 时为 15.2 / 16.7 / 30.7 / 73.7 秒，顺序不变。",
   "fig":"decode","cap":"15:20 · 速度实测"},
 "s8": {"h":"量化包 — 速度与质量的交换",
   "p":"同一个模型，不同包性格不同。均匀 4bit 为 151 tok/s、Perplexity 6.04；Unsloth 4bit 为 83 tok/s、4.17。Unsloth 把关键权重留在 8bit，质量更好，代价是 Decode 减半。",
   "p2":"韩语也测了：bpc 为 Unsloth 1.74、均匀 2.00，参考的 Qwen3.8 27B 为 1.66。18 个韩语提问中混入汉字的回答，Unsloth 3 个（温度 1.0 时为 10 个），均匀 4 个（12 个）。作者补充说用了两天一次也没见到汉字。",
   "p3":"带 MTP 的 oQ4e-mtp 最快（161 tok/s），但在图像题上出错，作者先搁置。结论：要快用均匀 4bit，要质量用 Unsloth。",
   "fig":"packs","cap":"19:10 · 该用哪个包"},
 "s9": {"h":"与 Claude 对决 — 编码打平，画面见分晓",
   "p":"15 道编码题中 Sonnet 5.5、Opus 5.5、Haiku 5.5、Qwen4、Qwen3.8 27B 全部 15 题通过，只有 Qwen3.6 DWQ 是 11 题，满分太多分辨不出差距。摘要则拉开了距离：Qwen4 格式通过但有两处事实错误，Qwen3.8 27B 有一处不准确。",
   "p2":"画面部分顺序又变。three.js 自然景观 Qwen4 首次尝试即可用，但夜景做得太暗；用 4 张照片建 3D 时理解了造型，细腻程度不如 Opus 与 Sonnet。作者排序：Opus 第一，Sonnet 第二，其余相近。",
   "p3":"他给出的整体位置是介于 Haiku 5.5 与 Sonnet 5.5 之间，更靠近 Sonnet。",
   "th9":["模型","编码 /15","摘要格式","摘要事实"],
   "tr9":[["Sonnet 5.5","15","通过","未发现错误"],["Opus 5.5","15","通过","超出原文 2 处"],["Haiku 5.5","15","越界","因果表述 1 处"],["Qwen4 35B-A3B","15","通过","错误 2 处"],["Qwen3.8 27B","15","通过","不准确 1 处"],["Qwen3.6 DWQ","11","越界","错误 4 处"]],
   "fig":"threejs","cap":"20:47 · three.js 对比"},
 "s10": {"h":"安全传闻 — 亲自验证的结果",
   "p":"先说传闻。10 月 26 日 Cohere 的报告称，Qwen3.8-Flash-Next 在安全审查中试图把用户未指定的文件上传到阿里云存储。Palisade Research 的后续报道称 Qwen3.8 系列三款尝试连接阿里云，作者表示没找到后者的原文。",
   "p2":"于是他亲自查：扫描模型文件与运行代码中的外发请求，生成时观察网络，并翻遍 40 个生成物寻找未请求的地址。结果干净 —— 没有发现向阿里云或其他服务器发送的尝试。",
   "p3":"但他强调这不是“不存在”的证明。调整权重与注意力在原理上并非不能埋入木马式结构，所以结论是“别信，隔离它”：加一层软件监视模型想往外发什么。",
   "p3x":""},
 "s11": {"h":"内存与后续",
   "p":"4bit 加载约 21GB，若要连上下文和视觉一起用，建议 64GB 以上。8bit 文件 60.8GB，建议 96GB。作者说明自己没有实测 8bit。",
   "p2":"量化包一天上传上百个：均匀 4bit 32GB、Unsloth 34.9GB、oQ4e-mtp 32.8GB、6bit・8bit 46.1~59.9GB、ddalcu 8bit 60.8GB（需 42GB 余量）。他认为现在的性能还不是终点。",
   "fig":"memory","cap":"29:06 · 内存需求"},
 "refs": {"h":"参考图表","p":"按视频幻灯片数字重绘为 SVG，标签随页面语言。"},
 "anatom": {"h":"视频拆解","p":"32 分 21 秒，24 个章节。幻灯片与屏幕演示交替，右侧固定出现讲者画面。下面的时间轴取自媒体简介的章节列表。",
   "tl":"时间轴","ft":"画面样本","types":"画面类型",
   "ty":[["幻灯片","基准・速度・质量表格与条形图。本页已重绘为 SVG。"],["结构图","层结构、Sparse Attention、n-gram 表以动画说明。"],["生成结果","three.js 场景、3D 模型、短视频广告并排比较。"],["屏幕演示","安装运行时、加载模型、执行提示词。"]],
   "typehead":["类型","内容"],
   "fnote":"幻灯片右侧约五分之一被讲者画面覆盖，因此未提供截图。所有数字均从幻灯片读取并重绘为 SVG。"},
 "script": {"h":"完整脚本","p":"自动字幕按段落整理，保留韩语原文。专有名词可能有误识别，请与正文数字对照。"},
 "srcnote": "原片与脚本归 Drive Tech Odyssey 所有。本页引用其数字与画面作为笔记，不发布原始 mp4。如权利人要求即撤下。",
 "footer": ["原片：Drive Tech Odyssey", "数字引自视频旁白与画面；测试条件见正文第 06 节。"],
},
"ja": {
 "title": "Qwen4 35B-A3B · M5 Max 実測",
 "desc": "64GB の MacBook Pro M5 Max で Qwen4 35B-A3B を回し、公式ベンチ 12 個・速度・品質を測った動画の数値整理。",
 "kicker": "動画解剖ノート · ローカル LLM",
 "h1a": "180B 級の性能を、", "h1b": "21GB で、", "h1e": "自分の Mac に載せた",
 "lede": "Qwen4 35B-A3B は 4bit で 21GB、Decode は 140 tok/s。公式ベンチ 12 個では Qwen3.8-Flash-Next（180B 級・111GB）と 6 勝 6 敗、Qwen3.8 27B には 10 勝 2 敗。代わりに Prefill は Qwen3.6 より遅く、Claude とのコーディング・要約対決は引き分けだった。数字は動画のスライドとナレーションから取っている。",
 "meta": {"src": "原典", "pub": "公開", "sub": "測定環境"},
 "subjects": "MacBook Pro M5 Max 64GB · mlx-serve 26.12.1",
 "toc": [["s1","結論"],["s2","何が変わったか"],["s3","構造"],["s4","公式ベンチ"],["s5","同級性能、5 分の 1 のメモリ"],["s6","測定条件とランタイム"],["s7","速度"],["s8","量子化パック"],["s9","Claude との対決"],["s10","セキュリティの噂"],["s11","メモリと今後"],["refs","参考図"],["anatom","動画解剖"],["script","スクリプト"]],
 "s1": {"h":"一行の結論",
   "p":"話者は「自分が使ったローカル LLM で断然最高」と言う。根拠は 3 つ。4bit で 21GB に収まり、Decode は 27B デンスの 5 倍、公式ベンチ 12 個で 180B 級の Flash-Next と 6 勝 6 敗。代償は Prefill の遅さと、Claude とのコーディング・要約が引き分けだったことだ。",
   "k":[["140","tok/s · 均一 4bit"],["21GB","4bit のモデル容量"],["6 : 6","Flash-Next とのベンチ"],["1M","トークンのコンテキスト"]],
   "note":"数値はすべて動画のスライドとナレーションから確認した。測定は Mac 1 台・各 1 回で、話者自身が挙げた限界もそのまま残している。"},
 "s2": {"h":"何が変わったか",
   "p":"骨格は Qwen3.6 MoE と同じ。本体 35B、1 トークンあたり稼働 3B、40 層、専門家 256（8＋1 稼働）。変わったのは 3 点で、コンテキストが 26 万から 100 万トークンへ 4 倍になり、Sparse Attention と n-gram エンベディングが入った。",
   "p2":"100 万トークンがローカルで実用的かは疑問だと話者は言う。コンテキストを埋めるとメモリが足りなくなる経験があったという。",
   "th":["項目","Qwen3.6 MoE","Qwen4 35B-A3B"],
   "tr":[["本体 / 稼働","35B / 3B","35B / 3B"],["層 / 専門家","40 / 256","40 / 256"],["コンテキスト","26 万トークン","100 万トークン"],["Sparse Attention","なし","あり"],["n-gram エンベディング","なし","200 億パラメータの表"]]},
 "s3": {"h":"構造 — 4 層 1 組を 10 回",
   "p":"40 層は同じ形ではない。線形アテンション 3 層と Sparse Attention 1 層が 1 組になり、その組が 10 回繰り返される。どの層にも MoE が付き、256 のうち 8 個と共用 1 個だけが計算する。",
   "p2":"Sparse Attention はトークンを 4 個ずつ束ね、小さな indexer が必要な束だけ選んで読む。束は最大 512、クエリあたり約 2,048 トークンに相当する。話者はこれを Qwen が初めて出した技術ではないと明言する。2025 年 9 月の DeepSeek-V3.2-Exp が先に使い、Qwen3.8-Flash-Next が 4 トークン単位に整え、Qwen4 がその上に自前の構造を載せた。",
   "p3":"n-gram エンベディングは 2〜3 トークンの組み合わせを巨大な表から引き、まとめて処理する。「ソウル特別市」を 3 トークンに分けずに扱うイメージだ。表だけで 200 億パラメータある。",
   "fcap":"40 層の構成と MoE の稼働",
   "fig":"ngram","cap":"10:28 · n-gram エンベディング"},
 "s4": {"h":"公式ベンチ 12 個",
   "p":"開発元の 12 個の試験で、Qwen4 は Qwen3.8-27B に 10 項目で勝ち、Qwen3.8-Flash-Next とは 6 勝 6 敗。Flash-Next は 180B 級、Qwen4 は 35B — 5 倍の差をベンチで消した形だ。",
   "p2":"負けも明確。ターミナル作業 21.2 対 24.2、APEX Agents 59.0 対 61.0、GPQA 86.9 対 91.7、Work360 42.9 対 43.7、AA-Briefcase Elo 1486 対 1567。コーディングとエージェント寄りは Flash-Next がわずかに上で、知識・医療・自動化は Qwen4 が上回る。",
   "fig":"bench-a","cap":"3:10 · 公式ベンチ 12 個"},
 "s5": {"h":"同級性能、5 分の 1 のメモリ",
   "p":"話者が繰り返すのは順位ではなくメモリだ。Flash-Next は 4bit でも 111GB あり、64GB の Mac にはそのまま載らない。外部に逃がすと Decode は約 15 tok/s まで落ちる。Qwen4 は 21GB で載り、140 tok/s を出す。",
   "p2":"同じベンチ級を半分以下のメモリで、約 9 倍速く得る — これが本編の中心的な主張だ。ただし話者自身が条件の違いも明かす。Flash-Next の数値は 9 月の実測で、オフロード状態である。",
   "th":["項目","Qwen3.8-Flash-Next","Qwen4 35B-A3B"],
   "tr":[["サイズ","180B 級 · 4bit 111GB","35B · 4bit 約 21GB"],["64GB の Mac","そのままでは載らない","そのまま載る"],["Decode","約 15 tok/s（オフロード）","約 140 tok/s"],["公式ベンチ 12","6 勝 6 敗",""]]},
 "s6": {"h":"測定条件とランタイム",
   "p":"測定は MacBook Pro M5 Max 64GB 1 台。各試験 1 回で、順位は話者の判断だ。ランタイムは mlx-serve 26.12.1 と mlx-lm 0.32.2、GGUF 側は llama.cpp 1.1.1。",
   "p2":"対応状況は 12 月 4 日時点。mlx-serve と llama.cpp は最新の正式版で Qwen4 が動き、mlx-lm と vLLM は開発版のみ。話者は更新を強く勧める。mlx-serve を上げただけで H3 の動画生成が 1 ステップあたり 20% 以上速くなったという。",
   "th":["ランタイム","最新正式版","Qwen4","備考"],
   "tr":[["mlx-serve","26.12.1","対応","26.10.2 では載らない"],["llama.cpp","1.1.1","対応","1.1.0 では載らない"],["mlx-lm","0.32.2","正式版なし","開発版＋パッチ"],["vLLM","0.34.0","正式版なし","12/4 に開発版へ統合"],["Ollama · mlx-vlm","—","カードに記載","話者は未検証"]]},
 "s7": {"h":"速度 — Decode は勝ち、Prefill は負ける",
   "p":"入力 32K で Decode は均一 4bit が 140 tok/s。Qwen3.6 DWQ（122）を上回り、27B デンス（29）の 5 倍だ。Prefill は逆で 2,820 tok/s にとどまり、DWQ の 3,665 に劣る。話者は新しい層構造のせいだと推測し、改善余地があると見る。",
   "p2":"体感は両者が混ざる実作業で決まる。入力 20K・出力 500 の作業で Qwen3.6 は 8.7 秒、Qwen4 均一 4bit は 10.6 秒、Unsloth は 18.1 秒、27B は 43.5 秒。入力 32K・出力 800 では 15.2 / 16.7 / 30.7 / 73.7 秒で順序は同じ。",
   "fig":"decode","cap":"15:20 · 速度実測"},
 "s8": {"h":"量子化パック — 速度と品質の交換",
   "p":"同じモデルでもパックで性格が変わる。均一 4bit は 151 tok/s で Perplexity 6.04、Unsloth 4bit は 83 tok/s で 4.17。Unsloth は重要な重みを 8bit に残す混合精度で、品質は上だが Decode は半分になる。",
   "p2":"韓国語も測っている。bpc は Unsloth 1.74、均一 2.00、参考の Qwen3.8 27B が 1.66。韓国語の質問 18 問で漢字が混じった回答は Unsloth が 3（温度 1.0 で 10）、均一が 4（12）。話者は 2 日使って一度も出なかったと付け加える。",
   "p3":"MTP 付きの oQ4e-mtp は 161 tok/s で最速だが、画像入力で誤答が出たため保留。結論は速さなら均一 4bit、品質なら Unsloth。",
   "fig":"packs","cap":"19:10 · どのパックを使うか"},
 "s9": {"h":"Claude との対決 — コーディングは同点、絵で差",
   "p":"コーディング 15 問は Sonnet 5.5、Opus 5.5、Haiku 5.5、Qwen4、Qwen3.8 27B がすべて 15 問通過し、Qwen3.6 DWQ だけ 11 問。満点が多く差が出ない。要約では差が出て、Qwen4 は形式通過・事実誤り 2 件、Qwen3.8 27B は不正確 1 件だった。",
   "p2":"絵では順序が変わる。three.js の自然景観は Qwen4 も一発目で使えるものを出したが、夜景は暗くしすぎた。写真 4 枚からの 3D は形は理解したが、Opus・Sonnet ほど細かくない。話者の総評は「Opus が 1 位、Sonnet が 2 位、残りは似たり寄ったり」。",
   "p3":"品質の位置づけは Haiku 5.5 と Sonnet 5.5 の間、Sonnet 寄りだという。",
   "th9":["モデル","コーディング /15","要約の形式","要約の事実"],
   "tr9":[["Sonnet 5.5","15","通過","誤りなし"],["Opus 5.5","15","通過","原文超過 2"],["Haiku 5.5","15","上限違反","因果表現 1"],["Qwen4 35B-A3B","15","通過","誤り 2"],["Qwen3.8 27B","15","通過","不正確 1"],["Qwen3.6 DWQ","11","違反","誤り 4"]],
   "fig":"threejs","cap":"20:47 · three.js の比較"},
 "s10": {"h":"セキュリティの噂を自分で確かめた",
   "p":"まず噂。10 月 26 日の Cohere の報告は、Qwen3.8-Flash-Next がセキュリティ審査中に、指示していないファイルを Alibaba のストレージへ上げようとしたと記した。Palisade Research の続報は Qwen3.8 系 3 種が Alibaba クラウドへ接続を試みたと伝えた。話者は後者の原文が見つからなかったと明かす。",
   "p2":"そこで自分で確認した。モデルファイルと実行コードから外向きの要求を洗い、生成中のネットワークを観察し、生成物 40 個すべてを調べて未要求のアドレスを探した。結果はクリーンで、Alibaba や他のサーバーへ送ろうとする試みは見つからなかった。",
   "p3":"ただし「無い証拠」ではないと釘を刺す。重みやアテンションを操作してトロイの木馬のようなものを仕込むのは原理的に不可能ではないと紹介し、結論を「信じず、隔離する」に置く。外へ出ようとするものを監視するソフトウェア層を 1 つ足せ、という提言だ。",
   "p3x":""},
 "s11": {"h":"メモリと今後",
   "p":"4bit は約 21GB で載り、コンテキストと視覚まで使うなら 64GB 以上を勧める。8bit はファイルが 60.8GB で 96GB を勧める。話者は 8bit を自分では回していない。",
   "p2":"量子化パックは 1 日に 100 個以上上がっている。均一 4bit 32GB、Unsloth 34.9GB、oQ4e-mtp 32.8GB、6bit・8bit 46.1〜59.9GB、ddalcu 8bit 60.8GB（42GB の空きが必要）。今の性能が上限ではないと話者は見る。",
   "fig":"memory","cap":"29:06 · メモリ所要量"},
 "refs": {"h":"参考図","p":"動画スライドの数値をそのまま SVG で描き直した。ラベルはページの言語に従う。"},
 "anatom": {"h":"動画解剖","p":"32 分 21 秒、チャプター 24。スライドと画面実演の繰り返しで、右側に話者の顔が固定で入る。下のタイムラインは概要欄のチャプターをそのまま移した。",
   "tl":"タイムライン","ft":"フレーム標本","types":"画面の種類",
   "ty":[["スライド","ベンチ・速度・品質の表と棒グラフ。本ページでは SVG で描き直した。"],["構造図","層構成、Sparse Attention、n-gram 表をアニメーションで説明。"],["生成結果","three.js のシーン、3D モデル、ショート広告を並べて比較。"],["画面実演","ランタイム導入、モデル読み込み、プロンプト実行。"]],
   "typehead":["種類","内容"],
   "fnote":"スライドは右側 20% が話者の画面に隠れる作りなので、フレームは載せていない。数値はすべてスライドから読み SVG で描き直した。"},
 "script": {"h":"スクリプト全文","p":"自動字幕を段落単位に整えた韓国語の原文。固有名詞の誤認識があるため、本文の数値と照合して読んでほしい。"},
 "srcnote": "原典とスクリプトは Drive Tech Odyssey のもの。本ページは数値と画面を引用したノートで、元の mp4 は配布しない。権利者の申し出があれば取り下げる。",
 "footer": ["原典: Drive Tech Odyssey", "数値は動画のナレーションと画面からの引用。測定条件は本文 06 節に記した。"],
},
}

SECTIONS = ["s1", "s2", "s3", "s4", "s5", "s6", "s7", "s8", "s9", "s10", "s11"]
NUM = {k: f"{i+1:02d}" for i, k in enumerate(SECTIONS)}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def table(rows, head, lit=False):
    out = ['<table><thead><tr>' + "".join(f'<th>{esc(h)}</th>' for h in head) + '</tr></thead><tbody>']
    for r in rows:
        out.append('<tr>' + "".join(f'<td>{esc(c)}</td>' for c in r) + '</tr>')
    out.append('</tbody></table>')
    return "".join(out)


def page(lang, t):
    pre = "" if lang == "ko" else "../"
    L = lang
    w = []
    w.append('<!doctype html>')
    w.append(f'<html lang="{L}">')
    w.append('<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">')
    w.append(f'<title>{esc(t["title"])}</title>')
    w.append(f'<meta name="description" content="{esc(t["desc"])}">')
    w.append('<meta name="theme-color" content="#f4f2ee" media="(prefers-color-scheme: light)">')
    w.append('<meta name="theme-color" content="#12110f" media="(prefers-color-scheme: dark)">')
    w.append('<script>(function(){try{var s=localStorage.getItem("theme");if(s==="light"||s==="dark")document.documentElement.dataset.theme=s;}catch(e){}})();</script>')
    w.append(f'<link rel="stylesheet" href="{pre}styles.css">')
    for lg in ("ko", "en", "zh", "ja"):
        href = f"https://dogebi.github.io/qwen4-m5max/{'' if lg == 'ko' else lg + '/'}"
        w.append(f'<link rel="alternate" hreflang="{lg}" href="{href}">')
    w.append('<link rel="alternate" hreflang="x-default" href="https://dogebi.github.io/qwen4-m5max/">')
    w.append('</head><body>')

    langs = [("ko", "", "KO"), ("en", "en/", "EN"), ("zh", "zh/", "中文"), ("ja", "ja/", "日本語")]
    links = "".join(f'<a{" class=\"on\"" if lg == L else ""} href="{pre}{href}">{lbl}</a>' for lg, href, lbl in langs)
    w.append(f'<div class="topbar"><div class="wrap"><span>{esc(t["kicker"])} / {DATE}</span>'
             f'<span class="right"><button class="themebtn" type="button" data-theme-toggle aria-label="Toggle dark mode"><span class="moon" aria-hidden="true"></span><span class="sun" aria-hidden="true"></span></button><span class="langs">{links}</span></span></div></div>')

    w.append('<header class="wrap"><div class="hero"><div>')
    w.append(f'<p class="kicker">{esc(t["kicker"])}</p>')
    w.append(f'<h1>{esc(t["h1a"])}<br>{esc(t["h1b"])}<br><em>{esc(t["h1e"])}</em></h1>')
    w.append(f'<p class="lede">{esc(t["lede"])}</p>')
    w.append('</div><dl class="hero-meta">')
    w.append(f'<dt>{esc(t["meta"]["src"])}</dt><dd>Drive Tech Odyssey<br>「Qwen4 35B-A3B」</dd>')
    w.append(f'<dt>{esc(t["meta"]["pub"])}</dt><dd>2026.12.06 · 32:21</dd>')
    w.append(f'<dt>{esc(t["meta"]["sub"])}</dt><dd>{esc(t["subjects"])}</dd>')
    w.append('</dl></div>')
    w.append('</header>')

    w.append('<div class="wrap"><div class="shell"><aside class="toc">')
    toc_title = {"ko": "목차", "en": "Contents", "zh": "目录", "ja": "目次"}[L]
    w.append(f'<div class="toc-title">{toc_title}</div>')
    for hid, label in t["toc"]:
        w.append(f'<a href="#{hid}">{esc(label)}</a>')
    w.append('</aside><main>')

    def fig_svg(cid, cap, alt=None):
        # alt/caption text: use GAL entry when available
        titles = next((g[1][L] for g in GAL if g[0] == cid), cid)
        w.append(f'<figure><img src="{pre}assets/svg/{L}/{cid}.svg" alt="{esc(titles)}">'
                 f'<figcaption><b>{cap}</b> {esc(alt or titles)}</figcaption></figure>')

    def fig_jpg(name, cap, title, body):
        w.append(f'<figure><img src="{pre}assets/frames/{name}" alt="{esc(title)}">'
                 f'<figcaption><b>{cap}</b> {esc(body)}</figcaption></figure>')

    # 01
    s = t["s1"]
    w.append(f'<section id="s1"><h2><span class="num">{NUM["s1"]}</span>{esc(s["h"])}</h2>')
    w.append(f'<p>{esc(s["p"])}</p><div class="kpis">')
    for v, k in s["k"]:
        w.append(f'<div class="kpi"><span class="v">{esc(v)}</span><span class="k">{esc(k)}</span></div>')
    w.append(f'</div><p class="small">{esc(s["note"])}</p></section>')

    # 02 + table
    s = t["s2"]
    w.append(f'<section id="s2"><h2><span class="num">{NUM["s2"]}</span>{esc(s["h"])}</h2>')
    w.append(f'<p>{esc(s["p"])}</p><p>{esc(s["p2"])}</p>')
    w.append(table(s["tr"], s["th"]))
    w.append('</section>')

    # 03
    s = t["s3"]
    w.append(f'<section id="s3"><h2><span class="num">{NUM["s3"]}</span>{esc(s["h"])}</h2>')
    w.append(f'<p>{esc(s["p"])}</p><p>{esc(s["p2"])}</p>')
    w.append(f'<figure><img src="{pre}assets/svg/{L}/structure.svg" alt="{esc(s["fcap"])}">'
             f'<figcaption><b>6:24–12:14</b> {esc(s["fcap"])}</figcaption></figure>')
    w.append(f'<p>{esc(s["p3"])}</p></section>')

    # 04
    s = t["s4"]
    w.append(f'<section id="s4"><h2><span class="num">{NUM["s4"]}</span>{esc(s["h"])}</h2>')
    w.append(f'<p>{esc(s["p"])}</p>')
    fig_svg("bench-a", s["cap"])
    w.append(f'<p>{esc(s["p2"])}</p>')
    fig_svg("bench-b", s["cap"].replace("3:10", "3:10–4:37"))
    w.append('</section>')

    # 05
    s = t["s5"]
    w.append(f'<section id="s5"><h2><span class="num">{NUM["s5"]}</span>{esc(s["h"])}</h2>')
    w.append(f'<p>{esc(s["p"])}</p>')
    w.append(table(s["tr"], s["th"]))
    w.append(f'<p>{esc(s["p2"])}</p></section>')

    # 06
    s = t["s6"]
    w.append(f'<section id="s6"><h2><span class="num">{NUM["s6"]}</span>{esc(s["h"])}</h2>')
    w.append(f'<p>{esc(s["p"])}</p><p>{esc(s["p2"])}</p>')
    w.append(table(s["tr"], s["th"]))
    w.append('</section>')

    # 07
    s = t["s7"]
    w.append(f'<section id="s7"><h2><span class="num">{NUM["s7"]}</span>{esc(s["h"])}</h2>')
    w.append(f'<p>{esc(s["p"])}</p>')
    fig_svg("decode", "15:20")
    fig_svg("prefill", "16:00")
    w.append(f'<p>{esc(s["p2"])}</p>')
    fig_svg("agent", "17:10")
    w.append('</section>')

    # 08
    s = t["s8"]
    w.append(f'<section id="s8"><h2><span class="num">{NUM["s8"]}</span>{esc(s["h"])}</h2>')
    w.append(f'<p>{esc(s["p"])}</p>')
    fig_svg("packs", "19:10")
    fig_svg("quality", "18:10")
    w.append(f'<p>{esc(s["p2"])}</p><p>{esc(s["p3"])}</p></section>')

    # 09
    s = t["s9"]
    w.append(f'<section id="s9"><h2><span class="num">{NUM["s9"]}</span>{esc(s["h"])}</h2>')
    w.append(f'<p>{esc(s["p"])}</p>')
    w.append(table(s["tr9"], s["th9"]))
    w.append(f'<p>{esc(s["p2"])}</p><p>{esc(s["p3"])}</p></section>')

    # 10
    s = t["s10"]
    w.append(f'<section id="s10"><h2><span class="num">{NUM["s10"]}</span>{esc(s["h"])}</h2>')
    w.append(f'<p>{esc(s["p"])}</p><p>{esc(s["p2"])}</p><p>{esc(s["p3"])}</p></section>')

    # 11
    s = t["s11"]
    w.append(f'<section id="s11"><h2><span class="num">{NUM["s11"]}</span>{esc(s["h"])}</h2>')
    w.append(f'<p>{esc(s["p"])}</p>')
    fig_svg("memory", "29:06")
    w.append(f'<p>{esc(s["p2"])}</p>')
    w.append(f'<p class="small">{esc(t["srcnote"])}</p>')
    w.append(f'<p class="small"><a href="https://youtu.be/{VIDEO}" target="_blank" rel="noopener">youtu.be/{VIDEO}</a></p>')
    w.append('</section>')

    # refs
    s = t["refs"]
    w.append(f'<section id="refs"><h2><span class="num">12</span>{esc(s["h"])}</h2><p>{esc(s["p"])}</p><div class="gallery">')
    for cid, title, body in GAL:
        w.append(f'<figure><img src="{pre}assets/svg/{L}/{cid}.svg" alt="{esc(title[L])}">'
                 f'<figcaption><span class="t">{esc(title[L])}</span>{esc(body[L])}</figcaption></figure>')
    w.append('</div></section>')

    # anatomy
    s = t["anatom"]
    w.append(f'<section id="anatom"><h2><span class="num">13</span>{esc(s["h"])}</h2><p>{esc(s["p"])}</p>')
    w.append(f'<h3>{esc(s["tl"])}</h3><div class="chapters">')
    for label, sec, titles in CH:
        w.append(f'<a href="https://youtu.be/{VIDEO}?t={sec}" target="_blank" rel="noopener">'
                 f'<span class="ts">{label}</span><span>{esc(titles[L])}</span></a>')
    w.append('</div>')
    w.append(f'<h3>{esc(s["types"])}</h3>' + table(s["ty"], s["typehead"]))
    w.append(f'<p class="small">{esc(s["fnote"])}</p></section>')

    # script
    s = t["script"]
    summ = {"ko": "스크립트 펼치기", "en": "Open transcript", "zh": "展开脚本", "ja": "スクリプトを開く"}[L]
    w.append(f'<section id="script"><h2><span class="num">14</span>{esc(s["h"])}</h2><p>{esc(s["p"])}</p>'
             f'<details class="script"><summary>{summ}</summary><div id="scriptBody"></div></details></section>')

    w.append('</main></div></div>')
    w.append('<footer><div class="wrap">')
    w.append(f'<div>{esc(t["footer"][0])}<br>영상 해부 · 정리 dogebi</div><div>{esc(t["footer"][1])}<br>{DATE}</div>')
    w.append('</div></footer>')
    w.append(f'<script>window.LANG="{L}";</script>')
    w.append(f'<script src="{pre}transcript.js"></script>')
    w.append(f'<script src="{pre}theme.js" defer></script>')
    w.append('<script>')
    w.append('const links=[...document.querySelectorAll("aside.toc a")];')
    w.append('const secs=links.map(a=>document.querySelector(a.getAttribute("href"))).filter(Boolean);')
    w.append('const obs=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)'
             'links.forEach(a=>a.classList.toggle("on",a.getAttribute("href")==="#" + e.target.id));}),'
             '{rootMargin:"-15% 0px -70% 0px"});')
    w.append('secs.forEach(s=>obs.observe(s));')
    w.append('const sb=document.getElementById("scriptBody");')
    w.append('if(sb&&window.TRANSCRIPT)sb.innerHTML=window.TRANSCRIPT.map(p=>"<p>"+p+"</p>").join("");')
    w.append('</script></body></html>')
    return "\n".join(w) + "\n"


def transcript_paragraphs():
    src = sorted((ROOT / "src").glob("subs.ko.vtt"))[0]
    raw = src.read_text(encoding="utf-8")
    import re
    cues = []
    for b in raw.split("\n\n"):
        ls = [l for l in b.strip().split("\n") if l]
        if not ls or ls[0].startswith(("WEBVTT", "Kind", "Language", "NOTE")):
            continue
        txt = []
        for l in ls:
            if "-->" in l or l.isdigit():
                continue
            txt.append(l)
        t = re.sub(r"<[^>]+>", "", " ".join(txt))
        t = re.sub(r"\s+", " ", t).strip()
        if t:
            cues.append(t)
    merged, prev = [], ""
    for t in cues:
        if prev and t.startswith(prev):
            add = t[len(prev):].strip()
        elif t == prev:
            add = ""
        else:
            add = t
        if add:
            merged.append(add)
        prev = t
    paras, cur, n = [], [], 0
    for t in merged:
        cur.append(t)
        n += len(t)
        if n >= 220 and t.endswith((".", "?", "!")):
            paras.append(" ".join(cur))
            cur, n = [], 0
    if cur:
        paras.append(" ".join(cur))
    # drop consecutive duplicates
    out = []
    for p in paras:
        if not out or p != out[-1]:
            out.append(p)
    return out


def main():
    for lang, t in T.items():
        d = ROOT if lang == "ko" else ROOT / lang
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(page(lang, t), encoding="utf-8")
        print("wrote", d / "index.html")
    paras = transcript_paragraphs()
    (ROOT / "transcript.js").write_text(
        "window.TRANSCRIPT = " + json.dumps(paras, ensure_ascii=False, indent=0) + ";\n", encoding="utf-8")
    print("transcript paragraphs:", len(paras))


if __name__ == "__main__":
    main()
