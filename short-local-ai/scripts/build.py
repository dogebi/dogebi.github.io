#!/usr/bin/env python3
"""short-local-ai — YouTube Shorts 해부 사이트 생성기 (ko/en/zh/ja) + charts.json.

실행: python3 scripts/build.py
그 다음: python3 scripts/make_svgs.py --spec charts.json --out assets/svg
"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
VID = "mgH7oL3wZGo"
DATE = "2026.12.10"
CH = "ai_study_ever"

T = {
"ko": dict(
 lang="ko", toc_label="목차", s4h=['기기', '메모리', '버스', '대역폭'], title="로컬 AI, 메모리로 고르는 법",
 kicker="Shorts 해부 · ai_study_ever",
 h1=["집에서 AI 돌리려면", "뭘 사야 할까.", "답은 메모리."],
 lede="RTX 5090 · DGX Spark · Mac mini 중에 무엇을 살지, 2분 동안 메모리 하나로 정리합니다. 모델 크기는 이름에 적혀 있고(8B = 80억 개), 4비트로 줄이면 1/4이 되며, 속도는 메모리를 읽는 속도가 정합니다.",
 meta=[("원본","ai_study_ever (YouTube Shorts)<br>2026-10-31 · 2:05 · 9,685회"),
       ("한 줄","모델 메모리 ≈ 파라미터 수 × 숫자 하나의 바이트"),
       ("비교","RTX 5090 · DGX Spark · Mac mini (M5 Pro)")],
 kpis=[("2:05","길이"),("35GB","70B 4비트"),("6×","5090 대역폭"),("−0.1p","72B 손실")],
 s1="한눈에", s1p="영상의 주장은 세 문장입니다. ① 모델을 돌리려면 먼저 메모리에 올린다. ② 4비트로 줄여도 큰 모델은 점수가 거의 그대로다. ③ 글자를 뽑는 속도는 메모리 대역폭이 정한다.",
 s2="먼저 볼 건 메모리", s2p="모델 이름의 B는 10억입니다. 8B는 숫자 80억 개, 즉 파라미터 80억 개라는 뜻입니다. 숫자 하나를 보통 2바이트(16비트)로 저장하니 8B는 약 16GB가 됩니다.",
 s2f="모델 메모리 ≈ 파라미터 수 × 숫자 하나의 바이트",
 s2ex=[("Qwen3-Embedding-0.6B","1.19GB","실제 파일 크기"),
       ("Qwen3-8B · MLX 4bit","4.35GB","실제 파일 크기"),
       ("8B · 16비트","≈16GB","이론값 (8 × 2바이트)"),
       ("70B · 4bit","≈35GB","이론값 (70 × 0.5바이트)")],
 s3="4비트는 얼마나 손해인가", s3p="숫자를 더 거칠게 적는 것을 양자화라고 합니다. 4비트면 크기가 1/4로 줄지만, 점수는 모델이 클수록 거의 그대로입니다.",
 s3t="원본 vs 4비트 (Qwen2 평균 점수)", s3a="72B는 0.1점만 떨어졌고, 7B는 2.8점, 0.5B는 4.7점 떨어집니다. 작은 모델일수록 손해가 커지는 구조입니다.",
 s3b="그래서 같은 메모리라면 작은 모델 원본보다 큰 모델 4비트가 낫다는 연구도 있습니다 (Dettmers &amp; Zettlemoyer, &lsquo;The case for 4-bit precision&rsquo;).",
 s4="세 기기", s4p="RTX 5090은 그래픽카드에 붙은 VRAM 32GB를 씁니다. DGX Spark와 Mac mini는 CPU·GPU가 메모리 하나를 공유하는 통합 메모리입니다.",
 s4t=[("RTX 5090","32GB GDDR7","512-bit","1,792 GB/s"),
      ("Mac mini (M5 Pro)","64GB 통합","—","307 GB/s"),
      ("DGX Spark","128GB LPDDR5x","256-bit","273 GB/s")],
 s4a="작게 담고 빨리 돌리는 5090, 크게 담고 느리게 도는 스파크. 맥 미니는 그 사이에서 MLX로 돌립니다.",
 s5="왜 6배 빠른가", s5p="글자를 뽑는 단계는 메모리를 읽는 일이 대부분입니다. 그래서 메모리에서 칩으로 가는 길이 넓고 빠를수록 토큰이 빨리 나옵니다.",
 s5a="버스 폭이 512줄로 스파크(256줄)의 2배, 줄마다 보내는 속도가 3배 — 2 × 3 = 6배.",
 s6="무엇이 들어가나", s6p="4비트 기준으로 필요한 메모리는 파라미터의 절반(GB)입니다. 이 숫자만 보면 기기가 갈립니다.",
 s6m=[("15GB","30B · 4bit","세 기기 모두"),("35GB","70B · 4bit","맥 미니 · 스파크"),("100GB","200B · 4bit","스파크만")],
 s6n="실제 파일은 묶음 기준값 때문에 이론값보다 조금 큽니다. 5090에서 35GB는 넘칩니다.",
 s7="계산기", s7p="파라미터 수와 비트 수를 넣으면 필요한 메모리와 들어가는 기기를 바로 보여 줍니다.",
 s7l=["파라미터 (B)","정밀도"], s7h=["필요 메모리","들어가는 기기"],
 s8="영상 해부", s8p="2분 남짓한 세로 영상입니다. 인물 없이 코드로 그린 슬라이드·애니메이션만 쓰고, 아래쪽에 자막과 마스코트가 고정됩니다.",
 s8t=[("41%","도입","세 기기 이름과 질문. 로봇 마스코트 등장."),
      ("6%","전환","양자화 표가 화면을 채움."),
      ("67%","본론","버스 폭·대역폭·적재 가능성 비교."),
      ("5%","마무리","팔로우 요청.")],
 s8n="rea-video 판정: 코드·템플릿 렌더 100%, 컷 4개, 자막 43줄, 음성+음악(184 BPM 추정). 세로 608×1080.",
 s9="프레임", s9p="슬라이드가 완성된 지점만 골라 뽑았습니다.",
 s10="스크립트", s10p="자동 자막을 문단 단위로 정리한 원문입니다. 숫자는 본문 표와 대조해 읽으세요.",
 foot=["원본: ai_study_ever · YouTube Shorts (2:05)", "정리: "+DATE],
 toc=["한눈에","먼저 볼 건 메모리","4비트 손실","세 기기","6배 이유","적재 가능성","계산기","영상 해부","프레임","스크립트"],
 note="수치는 영상 발화와 설명란의 공식 사양 인용입니다. &lsquo;실제 파일 크기&rsquo;는 Hugging Face 공개 파일 기준, 나머지는 계산값입니다.",
),
"en": dict(
 lang="en", toc_label="Contents", s4h=['Machine', 'Memory', 'Bus', 'Bandwidth'], title="Choosing a local-AI box by memory",
 kicker="Shorts teardown · ai_study_ever",
 h1=["To run AI at home,","what do you buy?", "The answer is memory."],
 lede="Two minutes, three machines — RTX 5090, DGX Spark, Mac mini — decided by one number. Model size is in the name (8B = 8 billion numbers), 4-bit shrinks it to a quarter, and token speed is set by how fast memory can be read.",
 meta=[("Source","ai_study_ever (YouTube Shorts)<br>2026-10-31 · 2:05 · 9,685 views"),
       ("Thesis","model memory ≈ parameters × bytes per number"),
       ("Compared","RTX 5090 · DGX Spark · Mac mini (M5 Pro)")],
 kpis=[("2:05","length"),("35GB","70B at 4-bit"),("6×","5090 bandwidth"),("−0.1p","72B loss")],
 s1="At a glance", s1p="The video makes three claims: ① a model has to fit in memory first; ② 4-bit barely costs a large model; ③ token speed is decided by memory bandwidth.",
 s2="Memory first", s2p="The B in a model name means billion. 8B is 8 billion numbers — 8 billion parameters. Each number is usually stored in 2 bytes (16 bits), so an 8B model lands near 16GB.",
 s2f="model memory ≈ parameters × bytes per number",
 s2ex=[("Qwen3-Embedding-0.6B","1.19GB","measured file"),
       ("Qwen3-8B · MLX 4bit","4.35GB","measured file"),
       ("8B · 16-bit","≈16GB","calculated"),
       ("70B · 4-bit","≈35GB","calculated")],
 s3="What 4-bit costs", s3p="Writing numbers more coarsely is quantization. At 4-bit the file becomes a quarter, and the scores barely move — the larger the model, the smaller the loss.",
 s3t="Original vs 4-bit (Qwen2 average)", s3a="72B loses 0.1 points, 7B loses 2.8, 0.5B loses 4.7. The smaller the model, the worse the trade.",
 s3b="That is why you will find research arguing a large model at 4-bit beats a small model kept at full precision in the same memory (Dettmers &amp; Zettlemoyer, &lsquo;The case for 4-bit precision&rsquo;).",
 s4="Three machines", s4p="The RTX 5090 uses its own 32GB of VRAM on the card. DGX Spark and Mac mini use unified memory that the CPU and GPU share.",
 s4t=[("RTX 5090","32GB GDDR7","512-bit","1,792 GB/s"),
      ("Mac mini (M5 Pro)","64GB unified","—","307 GB/s"),
      ("DGX Spark","128GB LPDDR5x","256-bit","273 GB/s")],
 s4a="The 5090 holds less and runs faster; the Spark holds far more and runs slower. The Mac mini sits between them on MLX.",
 s5="Why six times", s5p="Generating a token is mostly reading memory, so the wider and faster the path from memory to chip, the faster tokens arrive.",
 s5a="The bus is 512 lanes against the Spark's 256 — twice as wide — and each lane moves data more than three times faster. 2 × 3 = 6.",
 s6="What fits", s6p="At 4-bit a model needs about half its parameter count in GB. That single number splits the machines.",
 s6m=[("15GB","30B · 4-bit","all three"),("35GB","70B · 4-bit","Mac mini · Spark"),("100GB","200B · 4-bit","Spark only")],
 s6n="Real files run slightly larger than the calculation because of block padding. 35GB overflows the 5090.",
 s7="Calculator", s7p="Enter the parameter count and precision to see the memory it needs and which machines take it.",
 s7l=["Parameters (B)","Precision"], s7h=["Memory needed","Fits on"],
 s8="Teardown", s8p="A vertical video just over two minutes: no people, only code-rendered slides, with captions and a mascot pinned to the bottom.",
 s8t=[("41%","Opening","Three machine names and the question; the robot mascot enters."),
      ("6%","Pivot","The quantization table fills the frame."),
      ("67%","Body","Bus width, bandwidth and what fits."),
      ("5%","Close","Follow request.")],
 s8n="rea-video verdict: code/template render 100%, 4 cuts, 43 caption lines, voice + music (~184 BPM estimate). 608×1080 vertical.",
 s9="Frames", s9p="Pulled only where the slide is fully built.",
 s10="Transcript", s10p="Auto-captions cleaned into paragraphs. Read the numbers against the tables above.",
 foot=["Source: ai_study_ever · YouTube Shorts (2:05)", "Compiled "+DATE],
 toc=["Overview","Memory first","4-bit cost","Machines","The 6×","What fits","Calculator","Teardown","Frames","Transcript"],
 note="Figures are quoted from the narration and the official specs in the description. &lsquo;Measured file&rsquo; values come from public Hugging Face files; the rest are calculated.",
),
"zh": dict(
 lang="zh", toc_label="目录", s4h=['机器', '内存', '总线', '带宽'], title="本地跑 AI，用内存来选",
 kicker="Shorts 拆解 · ai_study_ever",
 h1=["在家跑 AI，", "该买哪台？", "答案看内存。"],
 lede="两分钟讲清 RTX 5090、DGX Spark、Mac mini 怎么选。模型大小写在名字里（8B = 80 亿个数字），4bit 能把体积压到四分之一，而出字速度由内存读取速度决定。",
 meta=[("原片","ai_study_ever（YouTube Shorts）<br>2026-10-31 · 2:05 · 9,685 次"),
       ("一句话","模型内存 ≈ 参数量 × 每个数字的字节数"),
       ("对比","RTX 5090 · DGX Spark · Mac mini（M5 Pro）")],
 kpis=[("2:05","时长"),("35GB","70B 4bit"),("6×","5090 带宽"),("−0.1 分","72B 损失")],
 s1="一眼看", s1p="视频只有三句话：① 先要能装进内存；② 4bit 对大模型几乎无损；③ 出字速度由内存带宽决定。",
 s2="先看内存", s2p="模型名字里的 B 是十亿。8B 就是 80 亿个数字，也就是 80 亿参数。一个数字通常用 2 字节（16bit）存，所以 8B 大约是 16GB。",
 s2f="模型内存 ≈ 参数量 × 每个数字的字节数",
 s2ex=[("Qwen3-Embedding-0.6B","1.19GB","实际文件"),
       ("Qwen3-8B · MLX 4bit","4.35GB","实际文件"),
       ("8B · 16bit","≈16GB","理论值"),
       ("70B · 4bit","≈35GB","理论值")],
 s3="4bit 亏多少", s3p="把数字记得更粗叫量化。4bit 能把体积压到四分之一，而模型越大，分数几乎不动。",
 s3t="原始 vs 4bit（Qwen2 平均分）", s3a="72B 只掉 0.1 分，7B 掉 2.8 分，0.5B 掉 4.7 分。模型越小，代价越大。",
 s3b="所以也有研究认为：同样的内存里，大模型跑 4bit 比小模型跑原始精度更好（Dettmers &amp; Zettlemoyer，《The case for 4-bit precision》）。",
 s4="三台机器", s4p="RTX 5090 用显卡上自己的 32GB VRAM。DGX Spark 和 Mac mini 用 CPU、GPU 共享的统一内存。",
 s4t=[("RTX 5090","32GB GDDR7","512-bit","1,792 GB/s"),
      ("Mac mini (M5 Pro)","64GB 统一","—","307 GB/s"),
      ("DGX Spark","128GB LPDDR5x","256-bit","273 GB/s")],
 s4a="5090 装得少、跑得快；Spark 装得多、跑得慢；Mac mini 夹在中间，用 MLX。",
 s5="为什么快 6 倍", s5p="生成一个字基本都在读内存，所以内存到芯片的通道越宽越快，出字就越快。",
 s5a="通道 512 条，是 Spark（256 条）的两倍；每条再快三倍以上。2 × 3 = 6。",
 s6="装得下什么", s6p="4bit 下，需要的内存约等于参数量的二分之一（GB）。只看这个数就能分出机器。",
 s6m=[("15GB","30B · 4bit","三台都行"),("35GB","70B · 4bit","Mac mini · Spark"),("100GB","200B · 4bit","只有 Spark")],
 s6n="实际文件因分块对齐会略大于理论值。35GB 在 5090 上装不下。",
 s7="计算器", s7p="填入参数量和精度，立刻算出需要的内存和能装的机器。",
 s7l=["参数量（B）","精度"], s7h=["需要内存","能装"],
 s8="拆解", s8p="两分多钟的竖屏视频：没有人出镜，全是代码渲染的幻灯片，底部固定字幕和机器人吉祥物。",
 s8t=[("41%","开场","三台机器名字与问题；吉祥物登场。"),
      ("6%","转折","量化表格占满画面。"),
      ("67%","主体","总线宽度、带宽、装得下什么。"),
      ("5%","收尾","求关注。")],
 s8n="rea-video 判定：代码/模板渲染 100%，4 个镜头，43 行字幕，人声+音乐（约 184 BPM 估计）。608×1080 竖屏。",
 s9="画面", s9p="只挑幻灯片完全画好的时间点。",
 s10="脚本", s10p="自动字幕按段整理的原话。数字请和上面的表对照。",
 foot=["来源：ai_study_ever · YouTube Shorts（2:05）", "整理 "+DATE],
 toc=["一眼看","先看内存","4bit 亏多少","三台机器","6 倍","装得下","计算器","拆解","画面","脚本"],
 note="数字引自视频讲述与简介里的官方规格。「实际文件」取自 Hugging Face 公开文件，其余为计算值。",
),
"ja": dict(
 lang="ja", toc_label="目次", s4h=['機種', 'メモリ', 'バス', '帯域'], title="ローカル AI はメモリで選ぶ",
 kicker="Shorts 解剖 · ai_study_ever",
 h1=["家で AI を回すなら、", "何を買う？", "答えはメモリ。"],
 lede="2 分で RTX 5090・DGX Spark・Mac mini を一つの数字で整理します。モデルの大きさは名前に入っていて（8B = 80 億個）、4bit にすると 1/4 になり、速度はメモリを読む速さが決めます。",
 meta=[("原典","ai_study_ever（YouTube Shorts）<br>2026-10-31 · 2:05 · 9,685 回"),
       ("主張","モデルのメモリ ≈ パラメータ数 × 1 個あたりのバイト数"),
       ("比較","RTX 5090 · DGX Spark · Mac mini（M5 Pro）")],
 kpis=[("2:05","長さ"),("35GB","70B 4bit"),("6×","5090 の帯域"),("−0.1 点","72B の損失")],
 s1="ひと目で", s1p="主張は三つ。① まずメモリに載る必要がある ② 4bit でも大きなモデルはほぼ無傷 ③ 生成速度はメモリ帯域で決まる。",
 s2="まずメモリ", s2p="モデル名の B は 10 億。8B は 80 億個の数字、つまり 80 億パラメータです。1 個を通常 2 バイト（16bit）で保存するので、8B はおよそ 16GB になります。",
 s2f="モデルのメモリ ≈ パラメータ数 × 1 個あたりのバイト数",
 s2ex=[("Qwen3-Embedding-0.6B","1.19GB","実ファイル"),
       ("Qwen3-8B · MLX 4bit","4.35GB","実ファイル"),
       ("8B · 16bit","≈16GB","計算値"),
       ("70B · 4bit","≈35GB","計算値")],
 s3="4bit の代償", s3p="数字をより粗く記録するのが量子化です。4bit でサイズは 1/4 になり、スコアはモデルが大きいほどほとんど動きません。",
 s3t="元 vs 4bit（Qwen2 平均）", s3a="72B は 0.1 点、7B は 2.8 点、0.5B は 4.7 点落ちます。小さいモデルほど損が大きい構造です。",
 s3b="同じメモリなら小さいモデルの元精度より、大きいモデルの 4bit が良いという研究もあります（Dettmers &amp; Zettlemoyer、&lsquo;The case for 4-bit precision&rsquo;）。",
 s4="三台", s4p="RTX 5090 はカード上の VRAM 32GB を使います。DGX Spark と Mac mini は CPU と GPU が共有する統合メモリです。",
 s4t=[("RTX 5090","32GB GDDR7","512-bit","1,792 GB/s"),
      ("Mac mini (M5 Pro)","64GB 統合","—","307 GB/s"),
      ("DGX Spark","128GB LPDDR5x","256-bit","273 GB/s")],
 s4a="少なく載せて速く回す 5090、大きく載せてゆっくり回す Spark。Mac mini はその間を MLX で走ります。",
 s5="なぜ 6 倍", s5p="トークン生成はほとんどメモリの読み出しです。メモリからチップへの道が広く速いほど、トークンが速く出ます。",
 s5a="バス幅は 512 本で Spark（256 本）の 2 倍、さらに 1 本あたり 3 倍以上。2 × 3 = 6 倍。",
 s6="何が載るか", s6p="4bit では必要なメモリはパラメータ数の半分（GB）。この数字だけで機種が分かれます。",
 s6m=[("15GB","30B · 4bit","三台とも"),("35GB","70B · 4bit","Mac mini · Spark"),("100GB","200B · 4bit","Spark のみ")],
 s6n="実ファイルはブロック境界の都合で計算値より少し大きくなります。35GB は 5090 に載りません。",
 s7="計算機", s7p="パラメータ数と精度を入れると、必要なメモリと載る機種がすぐ出ます。",
 s7l=["パラメータ（B）","精度"], s7h=["必要メモリ","載る機種"],
 s8="解剖", s8p="2 分強の縦動画。人物は出ず、コードで描いたスライドだけ。下に字幕とマスコットが固定されます。",
 s8t=[("41%","導入","三機種の名前と問い。ロボットのマスコット登場。"),
      ("6%","転換","量子化の表が画面を満たす。"),
      ("67%","本編","バス幅・帯域・載るかどうか。"),
      ("5%","締め","フォロー依頼。")],
 s8n="rea-video 判定：コード/テンプレート描画 100%、4 カット、字幕 43 行、音声＋音楽（184 BPM 推定）。608×1080 縦。",
 s9="フレーム", s9p="スライドが描き切られた時点だけを抜きました。",
 s10="スクリプト", s10p="自動字幕を段落に整えた原文。数字は上の表と照らして読んでください。",
 foot=["原典：ai_study_ever · YouTube Shorts（2:05）", "整理 "+DATE],
 toc=["ひと目で","まずメモリ","4bit の代償","三台","6 倍","載るか","計算機","解剖","フレーム","スクリプト"],
 note="数値は動画の発話と概要欄の公式仕様の引用です。「実ファイル」は Hugging Face の公開ファイル、それ以外は計算値です。",
),
}

TR = [
 "로컬에서 AI 모델을 돌릴 때 제일 먼저 볼 건 메모리예요. 모델 이름에 크기가 적혀 있어요: 8B = 숫자(파라미터) 80억 개, 4bit = 숫자 하나를 4비트로 저장.",
 "모델 메모리 ≈ 파라미터 수 × 숫자 하나의 바이트. bfloat16(2바이트)이면 약 2 × X GB. 확인: Qwen3-Embedding-0.6B 파일 1.19GB, Qwen3-8B-MLX-4bit 파일 4.35GB.",
 "숫자를 더 거칠게 적으면 줄일 수 있어요. 이걸 양자화라고 하고, 4비트면 크기가 1/4이에요. 직접 재보니 72B는 4비트로 줄여도 점수가 거의 그대로였어요. 작은 모델일수록 조금 더 떨어지고요.",
 "RTX 5090은 그래픽 카드에 따로 붙은 메모리 VRAM이 32GB예요. DGX 스파크와 맥 미니는 CPU와 GPU가 메모리 하나를 같이 쓰는 통합 메모리예요. 스파크는 128GB, 맥 미니는 64GB까지 고를 수 있고 맥에선 MLX로 돌려요.",
 "그럼 왜 비싼 5090을 살까요? 글자를 뽑을 땐 메모리를 읽는 속도가 속도를 정하는데 5090이 여섯 배쯤 빨라요. 메모리에서 칩으로 가는 길이 512줄로 스파크의 두 배, 줄마다 세 배 넘게 빨라서 두 배 곱하기 세 배, 여섯 배가 돼요.",
 "30B를 4비트로 줄인 15GB 모델이면 5090이 제일 빨라요. 70B는 35GB라 5090에 안 들어가고 맥 미니엔 들어가요. 200B는 100GB라서 셋 중엔 스파크에만 들어가요.",
]

FRAMES = [("f12.jpg","00:12","grid"),("f25.jpg","00:25","bits"),("f40.jpg","00:40","quant"),
          ("f85.jpg","01:25","bus"),("f100.jpg","01:40","fit"),("f112.jpg","01:52","formula")]


def esc(s):
    return s


def page(t):
    lang = t["lang"]; pre = "" if lang == "ko" else "../"
    nav = "".join(f'<a href="#s{i+1}">{n}</a>' for i, n in enumerate(t["toc"]))
    kpi = "".join(f'<div class="kpi"><span class="v">{v}</span><span class="k">{k}</span></div>' for v, k in t["kpis"])
    meta = "".join(f'<dt>{k}</dt><dd>{v}</dd>' for k, v in t["meta"])
    ex = "".join(f"<tr><td>{a}</td><td class=\"mono\">{b}</td><td class=\"dim\">{c}</td></tr>" for a, b, c in t["s2ex"])
    spec = "".join(f"<tr><td><b>{a}</b></td><td class=\"mono\">{b}</td><td class=\"mono\">{c}</td><td class=\"mono\">{d}</td></tr>"
                   for a, b, c, d in t["s4t"])
    mat = "".join(f'<div class="mrow"><span class="gb">{a}</span><span class="ml">{b}</span><span class="dev">{c}</span></div>'
                  for a, b, c in t["s6m"])
    shots = "".join(f'<tr><td class="mono">{a}</td><td><b>{b}</b></td><td>{c}</td></tr>' for a, b, c in t["s8t"])
    frames = "".join(f'<figure><img src="{pre}assets/frames/{f}" alt="{ts}"><figcaption><span class="t">{ts}</span></figcaption></figure>'
                     for f, ts, _ in FRAMES)
    script = "".join(f"<p>{p}</p>" for p in TR)
    langlinks = "".join(
        f'<a href="{pre}{l}/"{" class=\"on\"" if l==lang else ""}>{n}</a>'
        for l, n in (("ko","KO"),("en","EN"),("zh","中文"),("ja","日本語")))
    langlinks = langlinks.replace(f'href="{pre}"', f'href="{pre}"')

    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t["title"]}</title>
<meta name="description" content="{t["lede"][:130]}">
<meta property="og:title" content="{t["title"]}">
<meta property="og:image" content="{pre}assets/frames/f40.jpg">
<link rel="stylesheet" href="{pre}styles.css">
<link rel="alternate" hreflang="ko" href="https://dogebi.github.io/short-local-ai/">
<link rel="alternate" hreflang="en" href="https://dogebi.github.io/short-local-ai/en/">
<link rel="alternate" hreflang="zh" href="https://dogebi.github.io/short-local-ai/zh/">
<link rel="alternate" hreflang="ja" href="https://dogebi.github.io/short-local-ai/ja/">
</head>
<body>
<div class="topbar"><div class="wrap">
  <span>{t["kicker"]}</span>
  <span class="right"><span class="langs">{langlinks}</span>
    <a href="https://www.youtube.com/shorts/{VID}" target="_blank" rel="noopener">YouTube</a></span>
</div></div>

<header class="wrap hero">
  <div>
    <p class="kicker">{t["kicker"]}</p>
    <h1>{t["h1"][0]}<br>{t["h1"][1]}<br><em>{t["h1"][2]}</em></h1>
    <p class="lede">{t["lede"]}</p>
  </div>
  <dl class="hero-meta">{meta}</dl>
</header>

<div class="wrap shell">
<aside class="toc"><div class="toc-title">{t["toc_label"]}</div>{nav}</aside>
<main>

<section id="s1"><h2><span class="num">01</span>{t["s1"]}</h2>
  <div class="kpis">{kpi}</div><p>{t["s1p"]}</p></section>

<section id="s2"><h2><span class="num">02</span>{t["s2"]}</h2>
  <p>{t["s2p"]}</p>
  <p class="formula">{t["s2f"]}</p>
  <table class="plain"><tbody>{ex}</tbody></table></section>

<section id="s3"><h2><span class="num">03</span>{t["s3"]}</h2>
  <p>{t["s3p"]}</p>
  <figure class="chart"><img src="{pre}assets/svg/{lang}/quant.svg" alt="{t["s3t"]}">
    <figcaption>{t["s3t"]}</figcaption></figure>
  <p>{t["s3a"]}</p><p class="small">{t["s3b"]}</p></section>

<section id="s4"><h2><span class="num">04</span>{t["s4"]}</h2>
  <p>{t["s4p"]}</p>
  <figure class="chart"><img src="{pre}assets/svg/{lang}/mem.svg" alt="memory"></figure>
  <table class="plain spec"><thead><tr>{''.join(f"<th>{x}</th>" for x in t["s4h"])}</tr></thead>
    <tbody>{spec}</tbody></table>
  <p>{t["s4a"]}</p></section>

<section id="s5"><h2><span class="num">05</span>{t["s5"]}</h2>
  <p>{t["s5p"]}</p>
  <figure class="chart"><img src="{pre}assets/svg/{lang}/bw.svg" alt="bandwidth"></figure>
  <p>{t["s5a"]}</p></section>

<section id="s6"><h2><span class="num">06</span>{t["s6"]}</h2>
  <p>{t["s6p"]}</p>
  <div class="matrix">{mat}</div>
  <p class="small">{t["s6n"]}</p></section>

<section id="s7"><h2><span class="num">07</span>{t["s7"]}</h2>
  <p>{t["s7p"]}</p>
  <div class="calc">
    <div class="calc-row">
      <label for="params">{t["s7l"][0]}</label>
      <input id="params" type="range" min="0.5" max="200" step="0.5" value="70">
      <output id="pv">70</output>
    </div>
    <div class="calc-row">
      <span>{t["s7l"][1]}</span>
      <div class="bits" id="bits">
        <button data-b="16">16bit</button><button data-b="8">8bit</button><button data-b="4" class="on">4bit</button>
      </div>
    </div>
    <div class="calc-out">
      <div><span class="v" id="gb">35.0</span><span class="k">{t["s7h"][0]}</span></div>
      <div><span class="v fit" id="fit">Mac mini · Spark</span><span class="k">{t["s7h"][1]}</span></div>
    </div>
  </div></section>

<section id="s8"><h2><span class="num">08</span>{t["s8"]}</h2>
  <p>{t["s8p"]}</p>
  <table class="plain shots"><tbody>{shots}</tbody></table>
  <p class="small">{t["s8n"]}</p></section>

<section id="s9"><h2><span class="num">09</span>{t["s9"]}</h2>
  <p>{t["s9p"]}</p>
  <div class="phone-gallery">{frames}</div></section>

<section id="s10"><h2><span class="num">10</span>{t["s10"]}</h2>
  <p>{t["s10p"]}</p>
  <div class="script">{script}</div></section>

<p class="small note">{t["note"]}</p>
</main></div>

<footer><div class="wrap"><div>{t["foot"][0]}</div><div>{t["foot"][1]}</div></div></footer>

<script>
(function(){{
  var P=document.getElementById('params'), B=document.getElementById('bits'),
      pv=document.getElementById('pv'), gb=document.getElementById('gb'), fit=document.getElementById('fit'),
      bits=4;
  function up(){{
    var p=parseFloat(P.value), g=p*bits/8;
    pv.textContent=P.value;
    gb.textContent=g.toFixed(1);
    var can=[]; if(g<=32)can.push('RTX 5090'); if(g<=64)can.push('Mac mini'); if(g<=128)can.push('DGX Spark');
    fit.textContent = can.length? can.join(' · ') : '—';
    fit.className = 'v fit' + (can.length? '' : ' none');
  }}
  P.addEventListener('input', up);
  B.querySelectorAll('button').forEach(function(b){{
    b.addEventListener('click', function(){{
      B.querySelectorAll('button').forEach(function(x){{x.classList.remove('on')}});
      b.classList.add('on'); bits=parseInt(b.dataset.b,10); up();
    }});
  }});
  up();
}})();
</script>
</body></html>
'''


def charts_spec():
    L = lambda **kw: kw
    return {
        "tag": "SHORTS / LOCAL AI",
        "charts": [
            {"id": "quant", "type": "rows",
             "title": {"ko":"4비트로 줄이면 점수가 얼마나 떨어지나","en":"How much 4-bit costs","zh":"4bit 掉多少分","ja":"4bit でどれだけ落ちるか"},
             "sub": {"ko":"Qwen2 평균 점수 · 원본 대비","en":"Qwen2 average, original vs 4-bit","zh":"Qwen2 平均分 · 对比原始","ja":"Qwen2 平均 · 元との比較"},
             "columns": {"value": {"ko":"원본","en":"original","zh":"原始","ja":"元"},
                         "cap": {"ko":"4비트","en":"4-bit","zh":"4bit","ja":"4bit"}},
             "y0": 360, "step": 200,
             "rows": [
                 {"label":"72B","value":81.3,"cap":"81.2 (−0.1)","color":"teal"},
                 {"label":"7B","value":66.9,"cap":"64.1 (−2.8)","color":"amber"},
                 {"label":"0.5B","value":34.4,"cap":"29.7 (−4.7)","color":"red"}],
             "foot": {"ko":"출처: Qwen 공식 Quantization Benchmark","en":"Source: Qwen quantization benchmark","zh":"来源：Qwen 官方量化基准","ja":"出典：Qwen 公式量子化ベンチ"}},
            {"id": "mem", "type": "rows",
             "title": {"ko":"모델별 4비트 메모리와 들어가는 기기","en":"4-bit memory by model, and what takes it","zh":"各模型 4bit 内存与能装的机器","ja":"4bit のメモリと載る機種"},
             "sub": {"ko":"이론값 · 실제 파일은 조금 더 큼","en":"calculated; real files run slightly larger","zh":"理论值，实际文件略大","ja":"計算値、実ファイルは少し大きい"},
             "columns": {"value": {"ko":"필요 메모리","en":"memory","zh":"需要内存","ja":"必要メモリ"},
                         "cap": {"ko":"들어가는 기기","en":"fits on","zh":"能装","ja":"載る機種"}},
             "rows": [
                 {"label":"30B","value":15,"cap":"5090 · mini · Spark","color":"teal"},
                 {"label":"70B","value":35,"cap":"mini · Spark","color":"amber"},
                 {"label":"200B","value":100,"cap":"Spark","color":"red"}],
             "foot": {"ko":"4비트 = 파라미터 수 × 0.5바이트","en":"4-bit = parameters × 0.5 bytes","zh":"4bit = 参数量 × 0.5 字节","ja":"4bit = パラメータ数 × 0.5 バイト"}},
            {"id": "bw", "type": "bars",
             "title": {"ko":"메모리 대역폭","en":"Memory bandwidth","zh":"内存带宽","ja":"メモリ帯域"},
             "sub": {"ko":"GB/s · 공식 사양 · 5090이 6.5배","en":"GB/s · official specs · 5090 is 6.5×","zh":"GB/s · 官方规格 · 5090 快 6.5 倍","ja":"GB/s · 公式仕様 · 5090 は 6.5 倍"},
             "rows": [
                 {"label":"RTX 5090","value":1792,"unit":"GB/s","color":"teal"},
                 {"label":"Mac mini M5 Pro","value":307,"unit":"GB/s","color":"blue"},
                 {"label":"DGX Spark","value":273,"unit":"GB/s","color":"violet"}],
             "scale": 2000, "track": 880,
             "foot": {"ko":"NVIDIA · Apple 공식 사양 · 영상은 6배로 설명","en":"NVIDIA and Apple spec sheets; the video rounds to 6×","zh":"NVIDIA、Apple 官方规格；视频说成 6 倍","ja":"NVIDIA・Apple 公式仕様、動画では 6 倍と説明"}}
        ]}


def main():
    spec = charts_spec()
    (ROOT / "charts.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
    for lang, t in T.items():
        d = ROOT if lang == "ko" else ROOT / lang
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(page(t), encoding="utf-8")
        print("wrote", d / "index.html")
    print("charts.json ok")


if __name__ == "__main__":
    main()
