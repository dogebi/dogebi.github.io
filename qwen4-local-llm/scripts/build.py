#!/usr/bin/env python3
"""4개 로케일 index.html + transcript.js 를 한 번에 만든다.

    python3 scripts/build.py

숫자는 영상 내 발화·화면 그래픽에서만 가져온다. 언어별 문장은 각각 새로 쓴다.
"""
import pathlib, json

ROOT = pathlib.Path(__file__).resolve().parent.parent
VIDEO = "hb7BoGkT0jE"
DATE = "2026.12.11"

CH = [
    ("0:00", 0, {"ko": "미리 보기", "en": "Preview", "zh": "预告", "ja": "予告"}),
    ("0:12", 12, {"ko": "Qwen4, 직접 돌려 봤습니다", "en": "I ran Qwen4 myself", "zh": "亲自跑了一遍 Qwen4", "ja": "Qwen4 を自分で回した"}),
    ("0:39", 39, {"ko": "이름 풀이: 35B-A3B", "en": "Reading the name: 35B-A3B", "zh": "解读名字：35B-A3B", "ja": "名前の読み解き：35B-A3B"}),
    ("1:18", 78, {"ko": "MoE(전문가 혼합) 원리", "en": "How MoE works", "zh": "MoE（专家混合）原理", "ja": "MoE（専門家混合）の仕組み"}),
    ("2:16", 136, {"ko": "Qwen4만의 구조: 엔그램(PLE) · 긴 글 · MTP", "en": "Qwen4's own structure: engram (PLE) · long context · MTP", "zh": "Qwen4 独有结构：N-gram（PLE）·长文本·MTP", "ja": "Qwen4 固有の構造：エングラム（PLE）・長文・MTP"}),
    ("3:17", 197, {"ko": "개발사 공식 벤치마크", "en": "The vendor's benchmarks", "zh": "开发方官方基准", "ja": "開発元の公式ベンチ"}),
    ("3:51", 231, {"ko": "우리 실험: 에코타운 NPC", "en": "Our test: Ecotown NPCs", "zh": "我们的实验：Ecotown NPC", "ja": "私たちの実験：エコタウン NPC"}),
    ("4:18", 258, {"ko": "결과 ① 속도", "en": "Result 1: speed", "zh": "结果①：速度", "ja": "結果①：速度"}),
    ("4:40", 280, {"ko": "결과 ② 한국어 판단", "en": "Result 2: Korean judgment", "zh": "结果②：韩语判断", "ja": "結果②：韓国語の判断"}),
    ("5:43", 343, {"ko": "결과 ③ NPC 대사 · 한자 섞임", "en": "Result 3: NPC lines, Hanja mixing", "zh": "结果③：NPC 台词·汉字混入", "ja": "結果③：NPC 台詞・漢字混入"}),
    ("6:43", 403, {"ko": "세 모델 실제 대화", "en": "Three models, real dialogue", "zh": "三个模型的真实对话", "ja": "3 モデルの実際の会話"}),
    ("8:16", 496, {"ko": "정리", "en": "Summary", "zh": "总结", "ja": "まとめ"}),
    ("9:00", 540, {"ko": "다음 기대: Qwen4 덴스", "en": "What's next: dense Qwen4", "zh": "下一个期待：稠密 Qwen4", "ja": "次に期待：Qwen4 デンス"}),
]

FRAMES = [
    ("cover.jpg", "0:22", {"ko": "에코타운 플레이 화면", "en": "Ecotown gameplay", "zh": "Ecotown 游戏画面", "ja": "エコタウン プレイ画面"},
     {"ko": "이 게임의 NPC 판단과 대화에 세 모델을 번갈아 넣었다.",
      "en": "The three models were swapped into this game's NPC judgment and dialogue.",
      "zh": "三个模型轮流接入这款游戏的 NPC 判断与对话。",
      "ja": "このゲームの NPC 判断と会話に 3 モデルを入れ替えた。"}),
    ("name.jpg", "0:52", {"ko": "모델 이름과 발표", "en": "Model name and release", "zh": "模型名称与发布", "ja": "モデル名と発表"},
     {"ko": "이번 공개는 35B-A3B 한 종류. 35B는 본체, A3B는 토큰당 실제 계산량이다.",
      "en": "One model this time: 35B-A3B. 35B is the body, A3B is what actually gets computed per token.",
      "zh": "本次只公开 35B-A3B 一种：35B 是本体，A3B 是每个 token 实际计算量。",
      "ja": "今回の公開は 35B-A3B の 1 種類。35B が本体、A3B が 1 トークンあたりの実計算量。"}),
    ("moe.jpg", "1:25", {"ko": "MoE 슬라이드", "en": "MoE slide", "zh": "MoE 幻灯片", "ja": "MoE スライド"},
     {"ko": "전문가 256개 중 8개 + 공용 1개, 토큰마다 9개만 활성화된다.",
      "en": "Eight of 256 experts plus one shared expert: nine active per token.",
      "zh": "256 个专家中取 8 个、加 1 个公用专家，每个 token 只激活 9 个。",
      "ja": "256 のエキスパートのうち 8 個＋共用 1 個、トークンごとに 9 個だけ稼働する。"}),
    ("setup.jpg", "4:08", {"ko": "실험 구성", "en": "Test setup", "zh": "实验构成", "ja": "実験の構成"},
     {"ko": "H200 NVL 한 장에 세 모델을 각각 올리고 요청을 하나씩 보냈다.",
      "en": "Each model sat alone on one H200 NVL, one request at a time.",
      "zh": "同一张 H200 NVL 上分别加载三个模型，逐条发送请求。",
      "ja": "H200 NVL 1 枚に各モデルを単独で載せ、1 リクエストずつ送った。"}),
    ("npc-setting.jpg", "5:15", {"ko": "판단 실험 설정", "en": "Judgment test setting", "zh": "判断实验设置", "ja": "判断実験の設定"},
     {"ko": "외로움 수치를 올려 '누군가를 찾아가는' 행동이 늘어나는지 봤다.",
      "en": "Raising the loneliness value: does the NPC go looking for someone?",
      "zh": "提高孤独值，观察“去找人”的行为是否增加。",
      "ja": "孤独値を上げ、「誰かを探しに行く」行動が増えるかを見た。"}),
    ("gemma4.jpg", "7:12", {"ko": "플로라 × Gemma4 31B", "en": "Flora × Gemma4 31B", "zh": "Flora × Gemma4 31B", "ja": "フローラ × Gemma4 31B"},
     {"ko": "드래곤 알바 면접 시나리오. 젬마 4는 상황극을 정중하게 받아 준다.",
      "en": "The dragon part-timer interview. Gemma4 plays along politely.",
      "zh": "巨龙兼职面试场景。Gemma4 客气地配合演出。",
      "ja": "ドラゴンのバイト面接シナリオ。Gemma4 は丁寧に乗ってくる。"}),
    ("qwen38.jpg", "7:22", {"ko": "플로라 × Qwen3.8 27B", "en": "Flora × Qwen3.8 27B", "zh": "Flora × Qwen3.8 27B", "ja": "フローラ × Qwen3.8 27B"},
     {"ko": "같은 장난에 사투리로 다시 해 보라는 요구까지 붙는다.",
      "en": "Same prank, and then the demand to redo it in dialect.",
      "zh": "同样的玩笑，还追加了“用方言再说一遍”的要求。",
      "ja": "同じ悪戯に、方言でやり直せという要求まで付く。"}),
    ("qwen4.jpg", "7:26", {"ko": "플로라 × Qwen4 35B-A3B", "en": "Flora × Qwen4 35B-A3B", "zh": "Flora × Qwen4 35B-A3B", "ja": "フローラ × Qwen4 35B-A3B"},
     {"ko": "놀림을 가장 잘 받아 주지만, 이 대사에도 한자가 섞여 나왔다.",
      "en": "It takes the teasing best of the three, and still mixes Hanja into the line.",
      "zh": "最会接梗，可这句台词里还是混进了汉字。",
      "ja": "一番うまく乗ってくれるが、その台詞にも漢字が混ざった。"}),
]

GAL = [
    ("anatomy", {"ko": "113GB의 정체", "en": "What the 113GB consists of", "zh": "113GB 的构成", "ja": "113GB の中身"},
     {"ko": "본체 35B는 GPU에, 엔그램 20B는 CPU 메모리에. 토큰당 계산은 3B.", "en": "35B body on GPU, 20B engram table in CPU RAM, 3B computed per token.", "zh": "35B 本体在 GPU，20B N-gram 表在 CPU 内存，每 token 计算 3B。", "ja": "本体 35B は GPU、エングラム 20B は CPU メモリ。1 トークン 3B 計算。"}),
    ("lineup", {"ko": "같은 H200 한 장, 세 모델", "en": "Three models, one H200", "zh": "同一张 H200，三个模型", "ja": "同じ H200 1 枚に 3 モデル"},
     {"ko": "147 대 51 대 48 tok/s. MoE의 이점이 가장 선명하게 나온 항목.", "en": "147 vs 51 vs 48 tok/s — where the MoE advantage is clearest.", "zh": "147 对 51 对 48 tok/s，MoE 优势最明显的一项。", "ja": "147 対 51 対 48 tok/s。MoE の利点が最もはっきり出た項目。"}),
    ("vendor", {"ko": "개발사가 공개한 시험", "en": "The vendor's own benchmarks", "zh": "开发方公开的测试", "ja": "開発元が公開したベンチ"},
     {"ko": "코드 42→62, 터미널 6→21, 지식 추론 89→87. 한국어 항목은 없다.", "en": "Code 42→62, terminal 6→21, knowledge 89→87. No Korean row.", "zh": "代码 42→62、终端 6→21、知识推理 89→87。没有韩语项。", "ja": "コード 42→62、ターミナル 6→21、知識推論 89→87。韓国語の項目はない。"}),
    ("korean", {"ko": "한국어 1,130문제", "en": "1,130 Korean items", "zh": "韩语 1,130 题", "ja": "韓国語 1,130 問"},
     {"ko": "90.4 / 89.5 / 85.8. 추론을 켜도 순서는 그대로였다.", "en": "90.4 / 89.5 / 85.8 — the order held with reasoning on.", "zh": "90.4 / 89.5 / 85.8，开启推理后顺序不变。", "ja": "90.4 / 89.5 / 85.8。推論をオンにしても順位は同じ。"}),
    ("judgment", {"ko": "게임 안의 판단", "en": "Judgment inside the game", "zh": "游戏内的判断", "ja": "ゲーム内の判断"},
     {"ko": "외로움→누군가 찾기 91% 대 57%, 11%는 반대로 움직였다.", "en": "Loneliness→seeking: 91% vs 57%, with 11% moving the other way.", "zh": "孤独→找人 91% 对 57%，另有 11% 反向行动。", "ja": "孤独→誰かを探す 91% 対 57%、11% は逆方向に動いた。"}),
    ("mixing", {"ko": "한자·일본어가 섞인 대사", "en": "Lines with Hanja or Japanese", "zh": "混入汉字或日语的台词", "ja": "漢字・日本語が混ざった台詞"},
     {"ko": "150개 중 32개. 설정이 아니라 모델 쪽 문제로 확인됐다.", "en": "32 of 150 — confirmed as a model-side problem, not a setting.", "zh": "150 条中 32 条，确认不是设置而是模型侧问题。", "ja": "150 本中 32 本。設定ではなくモデル側の問題と確認された。"}),
]

T = {
"ko": {
 "title": "Qwen4 35B-A3B · 로컬 LLM 3종 실측",
 "desc": "Qwen4 35B-A3B를 한국어 게임 NPC에 넣어 Gemma4 31B·Qwen3.8 27B와 비교한 영상의 수치 정리.",
 "kicker": "영상 해부 노트 · 로컬 LLM",
 "h1a": "세 배 빠른 모델이", "h1b": "한국어에서는", "h1e": "한 걸음 물러섰다",
 "lede": "Qwen4 35B-A3B는 같은 H200 한 장에서 초당 147토큰을 냈다. Gemma4 31B는 51, Qwen3.8 27B는 48이었다. 대신 한국어 판단과 대사에서는 덴스 모델에 밀렸고, 150개 대사 중 32개에 한자나 일본어가 섞였다. 영상의 수치와 화면 그래픽만 옮겨 정리했다.",
 "meta": {"src": "원본", "pub": "공개", "sub": "비교 대상"},
 "subjects": "Qwen4 35B-A3B · Gemma4 31B · Qwen3.8 27B",
 "toc": [["s1","한 줄 결론"],["s2","모델과 조건"],["s3","구조"],["s4","개발사 벤치마크"],["s5","우리 실험"],["s6","속도"],["s7","한국어 판단"],["s8","게임 안 판단"],["s9","대사와 글자 섞임"],["s10","정리"],["refs","참조 그래픽"],["anatom","영상 해부"],["script","전체 스크립트"]],
 "s1": {"h":"한 줄 결론",
   "p":"속도는 MoE의 승리, 한국어는 덴스의 승리다. 세 모델을 같은 조건에 놓았을 때 Qwen4는 세 배 가까이 빨랐지만, 한국어 객관식·게임 판단·대사 평가에서 모두 3위였다. 화자가 결론 내린 용도는 코딩과 에이전트 작업이다.",
   "k":[["147","tok/s · Qwen4"],["85.8%","한국어 1,130문제"],["32/150","한자·일본어 섞인 대사"],["3B","토큰당 실제 계산"]],
   "note":"수치는 모두 영상 내 발화와 화면 그래픽에서 가져왔습니다. 개발사 자체 측정과 화자의 자체 측정이 섞여 있으므로 항목마다 출처를 표기했습니다."},
 "s2": {"h":"모델과 조건",
   "p":"이번에 공개된 것은 Qwen4 35B-A3B 한 종류다. 35B는 본체 파라미터 수, A3B는 토큰 하나를 만들 때 실제로 계산하는 파라미터가 30억 개라는 뜻이다. 전체의 10분의 1도 쓰지 않는 셈인데, 원본 파일은 113GB다. 본체 옆에 엔그램이라는 200억 개짜리 표가 따로 붙어 있기 때문이다.",
   "p2":"비교 대상은 화자가 게임에 이미 쓰고 있던 두 덴스 모델이다. NPC 행동 판단은 Qwen3.8 27B가, 1대1 대화는 Gemma4 31B가 맡고 있었다. 덴스 모델은 토큰을 만들 때마다 파라미터 전부를 계산한다.",
   "th":["모델","구조","활성 파라미터","맡던 역할"],
   "tr":[["Qwen4 35B-A3B","MoE · 전문가 256","3B","(신규 투입)"],["Qwen3.8 27B","덴스","27B","NPC 행동 판단"],["Gemma4 31B","덴스","31B","1대1 대화"]]},
 "s3": {"h":"구조 — 왜 빠른가",
   "p":"MoE는 모델 안에 작은 전문가를 256개 두고, 토큰마다 그중 8개만 골라 일을 시킨다. 여기에 늘 참여하는 공용 전문가 1개를 더해 9개가 활성화된다. 계산은 3B만 하니 빠르다. 다만 어떤 전문가가 불릴지 미리 알 수 없어서, 메모리에는 35B 전부를 올려 둬야 한다.",
   "p2":"그 위에 세 가지가 더 얹혔다. ① 엔그램(공식 명칭 PLE): 자주 붙어 나오는 두세 토큰 조합을 1,000만 줄 표로 만들어 두고, 토큰마다 16줄만 찾아 읽는다. 계산이 아니라 조회라서 CPU 메모리에 둘 수 있다. ② 긴 글: 40개 레이어 중 30개를 메모리를 적게 쓰는 방식으로 바꿔 한 번에 100만 토큰까지 읽는다. ③ MTP: 다음 토큰들의 초안을 미리 써 두는 작은 모듈이다.",
   "p3":"화자 서버에서 실제로 관측된 배치는 GPU 40GB, CPU 메모리 20GB였다. 표 20기가가 GPU 밖에 있었다는 뜻이다.",
   "fig":"anatomy","cap":"2:16 · 구조 설명 구간"},
 "s4": {"h":"개발사가 공개한 벤치마크",
   "p":"코드 버그 수정 시험이 42점에서 62점으로, 터미널 작업 시험이 6점에서 21점으로 올랐다. 반면 지식 추론은 89점에서 87점으로 내려갔다. 개발사가 밝힌 방향은 코딩·에이전트 쪽이다.",
   "p2":"이 표에는 두 가지가 빠져 있다. 한국어 점수, 그리고 제3자 검증이다. 전부 개발사가 직접 측정한 숫자다.",
   "fig":"vendor","cap":"3:17 · 개발사 벤치마크 구간",
   "call":"영상에서 화자는 이 표를 '출발점'으로만 쓰고, 곧바로 자기 측정으로 넘어간다."},
 "s5": {"h":"우리 실험 조건",
   "p":"같은 H200 NVL 한 장에 세 모델을 각각 올리고, 게임에서 실제로 오간 요청을 다시 보냈다. 요청은 하나씩 순차로 보냈다. 모델별 운영 설정은 달랐다 — Gemma4는 W4A16, Qwen 계열은 FP8이다.",
   "p2":"한국어 평가는 1,130문제(KLUE YNAT·NLI, KoBEST HellaSwag·COPA·BoolQ·SentiNeg)로 했다. 대화 실험은 시나리오 8개 × 설정 4개 × 2회, 각 7마디씩 총 64번이었다. 점수는 모델 이름을 가린 채 다른 AI(Claude)가 매겼고, 설정당 대화가 16개라 0.3점 안팎 차이는 우연일 수 있다고 화자가 밝혔다.",
   "p3":"대화 화면은 기록된 토큰 시각대로 다시 그린 것이라고 밝히고 있다.",
   "p4":"실제로 올린 체크포인트는 FP8 양자화로 56.03GiB였고 GPU KV 캐시는 703,548토큰이었다. 원본 113GB와의 차이는 양자화와 형식에서 온다.",
   "f4cap":"4:13 · 모델 로드 화면"},
 "s6": {"h":"결과 ① 속도 — 세 배",
   "p":"초당 토큰 수는 Qwen3.8 27B가 48개, Gemma4 31B가 51개, Qwen4가 147개였다. 같은 하드웨어, 같은 요청 하나씩이라는 조건에서 MoE의 이점이 가장 선명하게 드러난 항목이다. 다만 모델별 양자화와 운영 설정이 달라 완전한 통제 비교는 아니다.",
   "fig":"lineup","cap":"4:18 · 속도 측정 구간"},
 "s7": {"h":"결과 ② 한국어 판단 — 3위",
   "p":"1,130문제에서 Gemma4 31B가 90.4%, Qwen3.8 27B가 89.5%, Qwen4가 85.8%였다. 100문제를 풀면 네 문제 정도를 더 틀리는 차이다. 추론 기능을 켜면 둘 다 올랐지만 90.8% 대 88.8%로 순서는 그대로였다.",
   "fig":"korean","cap":"4:40 · 한국어 벤치마크 구간"},
 "s8": {"h":"결과 ③ 게임 안의 판단 — 더 벌어졌다",
   "p":"객관식 점수보다 게임 안 판단에서 차이가 컸다. NPC의 외로움 수치를 올리면 누군가를 찾아가는 행동이 늘어나도록 설계되어 있는데, Qwen3.8 27B는 91%가 그렇게 움직였고 Qwen4는 57%에 그쳤다. 오히려 11%는 반대 방향으로 움직였다. 메모리 압축 설정을 끄고 다시 돌려도 결과는 거의 같았다 — 설정이 아니라 모델 자체의 차이라는 뜻이다.",
   "fig":"judgment","cap":"4:40–5:43 · 판단 실험 구간"},
 "s9": {"h":"결과 ④ 대사 — 섞임과 평가",
   "p":"두 모델이 만든 대사를 이름을 가리고 다른 AI에게 비교시킨 결과는 추론을 껐을 때 60 대 58, 켰을 때 75 대 35로 Qwen3.8 27B가 앞섰다. 150번을 비교한 숫자다.",
   "p2":"더 큰 문제는 글자 섞임이었다. Qwen4가 만든 150개 대사 중 32개에 한자나 일본어가 섞였다. 다섯 개 중 하나꼴이다. Qwen3.8 27B는 2개였다. 개발사 문서에는 반복을 막는 값(presence_penalty)을 올리면 언어가 섞일 수 있다는 경고가 있는데, 화자 설정에서는 이 값이 0이었고 섞였던 요청 20개를 다시 보내도 12개가 또 섞였다.",
   "fig":"mixing","cap":"5:43–6:43 · 대사 실험 구간",
   "p3":"대화 전체를 세어 보니 모델마다 112번씩 답한 것 가운데 한자·일본어가 낀 답은 Gemma4 0번, Qwen3.8 7번, Qwen4 16번이었다. 불필요한 영어까지 포함하면 Qwen4는 34번이었다. 반대로 재치 점수는 Qwen4가 가장 높았고, 자연스러움 점수는 Gemma4가 1등, Qwen4가 꼴등이었다."},
 "s10": {"h":"정리 — 무엇에 쓸 것인가",
   "p":"화자의 결론은 용도 분리다. 코딩과 에이전트 작업에는 Qwen4를 써 볼 만하고, 한국어로 판단하고 대화하는 용도에는 덴스 모델이 여전히 낫다. 30억 개를 골라 쓰는 모델이 270억 개를 통째로 쓰는 모델을 넘지 못했다는 것이 이 실험의 요약이다.",
   "p2":"다음 기대는 덴스 버전이다. 허깅페이스 코드에는 27B 덴스 모델이 이미 추가되어 있지만 출시일은 공개되지 않았다."},
 "refs": {"h":"참조 그래픽","p":"영상의 수치와 구성을 그대로 옮겨 SVG로 다시 그렸습니다. 라벨은 페이지 언어를 따릅니다."},
 "anatom": {"h":"영상 해부","p":"9분 27초, 챕터 13개. 구성은 게임 화면 녹화와 슬라이드, 실험 결과 그래픽의 반복이다. 아래 타임라인은 영상 설명란의 챕터를 그대로 옮겼습니다.",
   "tl":"구간별 타임라인","ft":"프레임 표본","types":"화면 유형",
   "ty":[["게임 화면","에코타운 플레이·대화 패널. 대화 화면은 기록된 토큰 시각대로 다시 그린 것."],["슬라이드","MoE·구조·실험 조건 설명. 어두운 배경에 큰 제목."],["결과 그래픽","속도·한국어·대사 비교 막대. 수치는 이 페이지에서 SVG로 다시 그렸다."],["코드·설정","모델 파일 설정과 평가 기준 표."]],
   "typehead":["유형","내용"]},
 "script": {"h":"전체 스크립트","p":"자동 자막을 문단 단위로 정리한 원문(한국어)입니다. 오인식 구간이 있으니 본문 수치와 대조해 읽으세요."},
 "srcnote": "원본 영상과 대본은 화자(Future, Already)의 것입니다. 이 페이지는 수치와 화면을 인용해 정리한 노트이며, 원본 mp4는 배포하지 않습니다. 권리자 요청 시 내리겠습니다.",
 "footer": ["원본 영상: Future, Already", "수치는 영상 발화·화면 그래픽 인용. 개발사 측정과 화자 측정을 구분해 표기."],
},
"en": {
 "title": "Qwen4 35B-A3B — three local LLMs, measured",
 "desc": "Numbers from a Korean teardown that ran Qwen4 35B-A3B against Gemma4 31B and Qwen3.8 27B on game NPC work.",
 "kicker": "VIDEO TEARDOWN · LOCAL LLM",
 "h1a": "Three times faster,", "h1b": "one step behind", "h1e": "in Korean",
 "lede": "On one H200, Qwen4 35B-A3B produced 147 tokens per second. Gemma4 31B did 51, Qwen3.8 27B did 48. On Korean judgment and dialogue it lost to both dense models, and 32 of its 150 NPC lines carried Hanja or Japanese characters. Everything below is taken from the video's narration and on-screen graphics.",
 "meta": {"src": "Source", "pub": "Published", "sub": "Compared"},
 "subjects": "Qwen4 35B-A3B · Gemma4 31B · Qwen3.8 27B",
 "toc": [["s1","Verdict"],["s2","Models and setup"],["s3","Structure"],["s4","Vendor benchmarks"],["s5","Our test"],["s6","Speed"],["s7","Korean scores"],["s8","In-game judgment"],["s9","Dialogue"],["s10","Summary"],["refs","Figures"],["anatom","Anatomy"],["script","Script"]],
 "s1": {"h":"One-line verdict",
   "p":"Speed goes to the MoE, Korean goes to the dense models. On identical hardware Qwen4 was nearly three times faster, and still placed third on Korean multiple choice, in-game NPC judgment, and blind dialogue comparison. The author's own recommendation is to use it for coding and agent work.",
   "k":[["147","tok/s · Qwen4"],["85.8%","Korean, 1,130 items"],["32/150","lines with Hanja"],["3B","computed per token"]],
   "note":"Every number comes from the video's narration or on-screen graphics. Vendor measurements and the author's own measurements are mixed, so each figure is tagged with its source."},
 "s2": {"h":"The model and the setup",
   "p":"Only one model shipped: Qwen4 35B-A3B. 35B is the body; A3B means three billion parameters are actually computed per token — under a tenth of the whole. The original file is still 113GB, because a separate 20-billion-parameter engram table rides alongside the body.",
   "p2":"The comparison targets are the two dense models already in the author's game: Qwen3.8 27B decided NPC behaviour, Gemma4 31B handled one-on-one conversation. A dense model computes all of its parameters for every token.",
   "th":["Model","Structure","Active params","Role in the game"],
   "tr":[["Qwen4 35B-A3B","MoE · 256 experts","3B","(new entrant)"],["Qwen3.8 27B","dense","27B","NPC behaviour"],["Gemma4 31B","dense","31B","one-on-one dialogue"]]},
 "s3": {"h":"Structure — why it's fast",
   "p":"MoE keeps 256 small experts inside the model and picks eight of them per token. One shared expert always joins, so nine are active. Computing 3B is what makes it fast. But you cannot predict which expert will be called, so all 35B must stay in memory.",
   "p2":"Three more pieces sit on top. (1) Engram, officially PLE: frequent two-and-three-token combinations are pre-built into a table of 10 million rows, and 16 rows are looked up per token. It is a lookup, not arithmetic, so it can live in CPU memory. (2) Long context: 30 of the 40 layers switched to a low-memory attention scheme, allowing a million tokens at once. (3) MTP: a small module that drafts the next few tokens ahead of time.",
   "p3":"On the author's server the split was 40GB on the GPU and 20GB in CPU memory — the table sat outside the GPU.",
   "fig":"anatomy","cap":"2:16 · structure section"},
 "s4": {"h":"What the vendor published",
   "p":"The code bug-fixing benchmark went from 42 to 62, and the terminal-task benchmark from 6 to 21. Knowledge reasoning moved the other way, 89 down to 87. The direction the vendor claims is coding and agents.",
   "p2":"Two things are missing from that table: a Korean score, and any third-party verification. All of it is self-reported.",
   "fig":"vendor","cap":"3:17 · vendor benchmark section",
   "call":"In the video the table is used only as a starting point before the author switches to his own measurements."},
 "s5": {"h":"How the test was run",
   "p":"Each model ran alone on one H200 NVL, and real requests captured from the game were replayed one at a time. Runtime settings differed by model: W4A16 for Gemma4, FP8 for the Qwen models.",
   "p2":"Korean was measured on 1,130 items (KLUE YNAT and NLI, KoBEST HellaSwag, COPA, BoolQ, SentiNeg). The dialogue test was 8 scenarios × 4 settings × 2 runs, seven turns each, 64 conversations in total. Scores were assigned by another AI (Claude) with the model names hidden; with 16 dialogues per setting, the author notes a difference of about 0.3 points could be chance.",
   "p3":"The dialogue panels were redrawn to follow the recorded token timings, as stated in the video.",
   "p4":"The checkpoint actually served was FP8 at 56.03GiB with a GPU KV cache of 703,548 tokens; the gap to the 113GB original comes from quantization and format.",
   "f4cap":"4:13 · model load screen"},
 "s6": {"h":"Result 1: speed, three-fold",
   "p":"Tokens per second: 48 for Qwen3.8 27B, 51 for Gemma4 31B, 147 for Qwen4. Same hardware, one request at a time — the item where the MoE advantage is clearest. It is not a fully controlled comparison, since quantization and runtime settings differ per model.",
   "fig":"lineup","cap":"4:18 · speed section"},
 "s7": {"h":"Result 2: Korean, third place",
   "p":"On the 1,130 items Gemma4 31B scored 90.4%, Qwen3.8 27B 89.5%, and Qwen4 85.8% — roughly four extra wrong answers per hundred. Turning reasoning on raised both, but the order held: 90.8% against 88.8%.",
   "fig":"korean","cap":"4:40 · Korean benchmark section"},
 "s8": {"h":"Result 3: in-game judgment, a wider gap",
   "p":"The gap was larger inside the game than on multiple choice. When an NPC's loneliness value is raised, it is supposed to go looking for someone: Qwen3.8 27B did so 91% of the time, Qwen4 only 57%, and 11% moved the opposite way. Rerunning with memory compression off changed almost nothing — a model difference, not a setting.",
   "fig":"judgment","cap":"4:40–5:43 · judgment section"},
 "s9": {"h":"Result 4: dialogue, mixing and scores",
   "p":"With model names hidden, another AI compared 150 generated lines. Qwen3.8 27B came out ahead, 60 to 58 with reasoning off and 75 to 35 with it on.",
   "p2":"The bigger problem was character mixing. Of 150 lines Qwen4 produced, 32 carried Hanja or Japanese — one in five, against 2 for Qwen3.8 27B. The vendor docs warn that raising the repetition penalty (presence_penalty) can mix languages; in this setup that value was 0, and 12 of 20 re-sent requests mixed again.",
   "fig":"mixing","cap":"5:43–6:43 · dialogue section",
   "p3":"Counting whole conversations, each model answered 112 times: Gemma4 had 0 answers with Hanja or Japanese, Qwen3.8 7, Qwen4 16 — 34 if unnecessary English is included. Wit was the one axis Qwen4 won; naturalness ranked Gemma4 first and Qwen4 last."},
 "s10": {"h":"Summary — pick by job",
   "p":"The author's conclusion is a split by use: Qwen4 is worth trying for coding and agent work, while Korean judgment and dialogue still favour the dense models. A model that selects three billion parameters did not beat one that computes 27 billion in full.",
   "p2":"Next up is the dense version. A 27B dense model is already in the Hugging Face code, with no release date announced."},
 "refs": {"h":"Reference figures","p":"Numbers and composition from the video, redrawn as SVG. Labels follow the page language."},
 "anatom": {"h":"Video anatomy","p":"Nine minutes twenty-seven seconds, thirteen chapters. The structure repeats: game capture, slides, result graphics. The timeline below is the chapter list from the description.",
   "tl":"Timeline","ft":"Frames","types":"Screen types",
   "ty":[["Game capture","Ecotown gameplay and dialogue panels. The dialogue panels were redrawn from recorded token timings."],["Slides","MoE, structure and test conditions. Large titles on a dark background."],["Result graphics","Speed, Korean and dialogue comparisons. Redrawn as SVG on this page."],["Code and settings","Model file settings and the scoring rubric."]],
   "typehead":["Type","Content"]},
 "script": {"h":"Full transcript","p":"The auto-captions, paragraph-split, in the original Korean. Expect recognition errors; check any figure against the body text."},
 "srcnote": "The video and script belong to Future, Already. This page quotes its numbers and screens as a note, and the source mp4 is not distributed here. Takedown on request.",
 "footer": ["Source video: Future, Already", "Figures quoted from narration and on-screen graphics; vendor and author measurements are labelled separately."],
},
"zh": {
 "title": "Qwen4 35B-A3B — 三个本地大模型实测",
 "desc": "把 Qwen4 35B-A3B 放进韩语游戏 NPC，与 Gemma4 31B、Qwen3.8 27B 对比的数据整理。",
 "kicker": "视频拆解笔记 · 本地大模型",
 "h1a": "快了三倍，", "h1b": "在韩语上", "h1e": "却退了一步",
 "lede": "在同一张 H200 上，Qwen4 35B-A3B 每秒产出 147 个 token，Gemma4 31B 为 51，Qwen3.8 27B 为 48。但在韩语判断与对话上，它输给了两个稠密模型，150 条 NPC 台词中有 32 条混入汉字或日文。以下数字全部取自视频旁白与画面。",
 "meta": {"src": "原片", "pub": "发布", "sub": "对比对象"},
 "subjects": "Qwen4 35B-A3B · Gemma4 31B · Qwen3.8 27B",
 "toc": [["s1","一句话结论"],["s2","模型与条件"],["s3","结构"],["s4","官方基准"],["s5","我们的实验"],["s6","速度"],["s7","韩语成绩"],["s8","游戏内判断"],["s9","台词"],["s10","总结"],["refs","参考图表"],["anatom","视频拆解"],["script","完整脚本"]],
 "s1": {"h":"一句话结论",
   "p":"速度属于 MoE，韩语属于稠密模型。在同等条件下 Qwen4 快了近三倍，但在韩语选择题、游戏内判断、盲测对话三项上都排第三。作者给出的适用场景是编码与智能体任务。",
   "k":[["147","tok/s · Qwen4"],["85.8%","韩语 1,130 题"],["32/150","混入汉字的台词"],["3B","每个 token 实际计算"]],
   "note":"所有数字均来自视频旁白与画面。开发方自测与作者自测混在一起，因此逐项标注来源。"},
 "s2": {"h":"模型与条件",
   "p":"本次只公开了一个型号：Qwen4 35B-A3B。35B 是本体参数量，A3B 指每个 token 实际只计算 30 亿参数——不到整体的十分之一。原始文件仍有 113GB，因为本体旁边还挂着一张 200 亿参数的 N-gram 表。",
   "p2":"对比对象是作者游戏里已在使用的两个稠密模型：NPC 行为判断用 Qwen3.8 27B，一对一对话用 Gemma4 31B。稠密模型每生成一个 token 都要计算全部参数。",
   "th":["模型","结构","激活参数","原本负责"],
   "tr":[["Qwen4 35B-A3B","MoE · 256 个专家","3B","（新加入）"],["Qwen3.8 27B","稠密","27B","NPC 行为判断"],["Gemma4 31B","稠密","31B","一对一对话"]]},
 "s3": {"h":"结构 —— 为什么快",
   "p":"MoE 在模型内放 256 个小专家，每个 token 只挑 8 个干活，再加 1 个常驻的公用专家，共 9 个被激活。只算 3B 所以快。但无法预知会调用哪个专家，内存里必须常驻全部 35B。",
   "p2":"其上再叠三层。(1) N-gram（官方名 PLE）：把高频的两三个 token 组合预先做成 1,000 万行的表，每个 token 只查 16 行。这是查表而非计算，所以可以放在 CPU 内存。(2) 长文本：40 层中有 30 层改为低内存注意力，一次可读 100 万 token。(3) MTP：预先起草后续 token 的小模块。",
   "p3":"作者服务器上实测的分布是 GPU 40GB、CPU 内存 20GB —— 那张表在 GPU 之外。",
   "fig":"anatomy","cap":"2:16 · 结构讲解段"},
 "s4": {"h":"开发方公开的基准",
   "p":"代码修 bug 测试从 42 升到 62，终端任务从 6 升到 21。知识推理反向下降，从 89 到 87。开发方给出的方向是编码与智能体。",
   "p2":"这张表缺两样东西：韩语成绩，以及第三方验证。数字全部为自测。",
   "fig":"vendor","cap":"3:17 · 官方基准段",
   "call":"视频里作者只把它当起点，随即转到自己的测量。"},
 "s5": {"h":"实验条件",
   "p":"三个模型各自独占一张 H200 NVL，把游戏里真实发生的请求逐条重放。运行设置因模型而异：Gemma4 为 W4A16，Qwen 系列为 FP8。",
   "p2":"韩语用 1,130 题（KLUE YNAT、NLI，KoBEST HellaSwag、COPA、BoolQ、SentiNeg）。对话实验为 8 个场景 × 4 种设置 × 2 轮，每轮 7 句，共 64 次对话。评分由另一个 AI（Claude）在隐藏模型名的条件下给出；每种设置只有 16 次对话，作者说明 0.3 分左右的差异可能是偶然。",
   "p3":"视频注明：对话画面是按记录下来的 token 时间重新绘制的。",
   "p4":"实际加载的权重是 FP8 量化的 56.03GiB，GPU KV 缓存为 703,548 个 token；与原始 113GB 的差距来自量化与格式。",
   "f4cap":"4:13 · 模型加载画面"},
 "s6": {"h":"结果① 速度：三倍",
   "p":"每秒 token 数：Qwen3.8 27B 为 48，Gemma4 31B 为 51，Qwen4 为 147。相同硬件、逐条请求的条件下，这是 MoE 优势最明显的一项。但各模型的量化与运行设置不同，并非完全受控的对比。",
   "fig":"lineup","cap":"4:18 · 速度测量段"},
 "s7": {"h":"结果② 韩语：第三名",
   "p":"1,130 题中 Gemma4 31B 为 90.4%，Qwen3.8 27B 为 89.5%，Qwen4 为 85.8% —— 每 100 题多错约 4 题。开启推理后两者都上升，但顺序不变：90.8% 对 88.8%。",
   "fig":"korean","cap":"4:40 · 韩语基准段"},
 "s8": {"h":"结果③ 游戏内判断：差距更大",
   "p":"差距在游戏内比在选择题上更大。把 NPC 的孤独值调高后，它本应去找人：Qwen3.8 27B 有 91% 这么做，Qwen4 只有 57%，另有 11% 反向行动。关闭内存压缩后重跑，结果几乎一致 —— 是模型本身的差异，不是设置。",
   "fig":"judgment","cap":"4:40–5:43 · 判断实验段"},
 "s9": {"h":"结果④ 台词：混字与评分",
   "p":"隐藏模型名后由另一个 AI 比较两家生成的台词，共 150 次。关闭推理时 60 对 58，开启推理后 75 对 35，Qwen3.8 27B 领先。",
   "p2":"更大的问题是文字混入。Qwen4 生成的 150 条台词中有 32 条混入汉字或日文，约五分之一；Qwen3.8 27B 只有 2 条。开发方文档警告：提高抑制重复的参数（presence_penalty）可能导致语言混入。作者的设置为 0，把混过的 20 条请求重发，仍有 12 条再次混入。",
   "fig":"mixing","cap":"5:43–6:43 · 台词实验段",
   "p3":"统计整段对话，每个模型各回答 112 次：混入汉字或日文 Gemma4 为 0 次，Qwen3.8 为 7 次，Qwen4 为 16 次（若把多余的英文也算上则为 34 次）。幽默感得分 Qwen4 最高，自然度则是 Gemma4 第一、Qwen4 垫底。"},
 "s10": {"h":"总结 —— 按用途选",
   "p":"作者的结论是按用途分工：编码与智能体任务可以试 Qwen4，而用韩语判断与对话，稠密模型仍然更好。挑选 30 亿参数计算的模型，没能超过整块计算 270 亿参数的模型。",
   "p2":"下一个期待是稠密版本。Hugging Face 代码里已经加入了 27B 稠密模型，但发布日期未公布。"},
 "refs": {"h":"参考图表","p":"按视频中的数字与构图重绘为 SVG，标签随页面语言。"},
 "anatom": {"h":"视频拆解","p":"9 分 27 秒，13 个章节。结构是游戏画面、幻灯片、结果图表的循环。下面的时间轴取自媒体简介中的章节列表。",
   "tl":"时间轴","ft":"画面样本","types":"画面类型",
   "ty":[["游戏画面","Ecotown 实机与对话框。对话画面按记录的 token 时间重绘。"],["幻灯片","MoE、结构与实验条件说明，深色底大字。"],["结果图表","速度、韩语、台词对比条形图。本页已重绘为 SVG。"],["代码与设置","模型文件设置与评分标准表。"]],
   "typehead":["类型","内容"]},
 "script": {"h":"完整脚本","p":"自动字幕按段落整理，保留韩语原文。存在识别错误，请与正文数字对照阅读。"},
 "srcnote": "原片与脚本归 Future, Already 所有。本页引用其数字与画面作为笔记，不发布原始 mp4。如权利人要求即撤下。",
 "footer": ["原片：Future, Already", "数字引自视频旁白与画面；开发方测量与作者测量分别标注。"],
},
"ja": {
 "title": "Qwen4 35B-A3B — ローカル LLM 3 モデル実測",
 "desc": "Qwen4 35B-A3B を韓国語ゲームの NPC に入れ、Gemma4 31B・Qwen3.8 27B と比較した動画の数値整理。",
 "kicker": "動画解剖ノート · ローカル LLM",
 "h1a": "3 倍速いモデルが、", "h1b": "韓国語では", "h1e": "一歩譲った",
 "lede": "同じ H200 1 枚で、Qwen4 35B-A3B は毎秒 147 トークンを出した。Gemma4 31B は 51、Qwen3.8 27B は 48。一方で韓国語の判断と台詞ではデンスモデルに負け、150 本の台詞のうち 32 本に漢字や日本語が混ざった。以下の数字はすべて動画のナレーションと画面から取っている。",
 "meta": {"src": "原典", "pub": "公開", "sub": "比較対象"},
 "subjects": "Qwen4 35B-A3B · Gemma4 31B · Qwen3.8 27B",
 "toc": [["s1","結論"],["s2","モデルと条件"],["s3","構造"],["s4","開発元ベンチ"],["s5","私たちの実験"],["s6","速度"],["s7","韓国語"],["s8","ゲーム内判断"],["s9","台詞"],["s10","まとめ"],["refs","参考図"],["anatom","動画解剖"],["script","スクリプト"]],
 "s1": {"h":"一行の結論",
   "p":"速度は MoE の勝ち、韓国語はデンスの勝ち。同じ条件に並べると Qwen4 は 3 倍近く速く、それでも韓国語の選択式・ゲーム内判断・台詞の盲比較で 3 位だった。話者が挙げた用途はコーディングとエージェント作業である。",
   "k":[["147","tok/s · Qwen4"],["85.8%","韓国語 1,130 問"],["32/150","漢字が混ざった台詞"],["3B","1 トークンあたりの計算"]],
   "note":"数値はすべて動画のナレーションと画面から。開発元の測定と話者自身の測定が混在するため、項目ごとに出所を記している。"},
 "s2": {"h":"モデルと条件",
   "p":"今回公開されたのは Qwen4 35B-A3B の 1 種類だけ。35B は本体、A3B は 1 トークンあたり実際に計算するのが 30 億パラメータという意味で、全体の 10 分の 1 にも満たない。それでも元ファイルは 113GB ある。本体の隣に 200 億パラメータのエングラム表が付いているためだ。",
   "p2":"比較相手は話者がゲームで既に使っていた 2 つのデンスモデル。NPC の行動判断が Qwen3.8 27B、1 対 1 の会話が Gemma4 31B だった。デンスモデルはトークンごとに全パラメータを計算する。",
   "th":["モデル","構造","稼働パラメータ","元の役割"],
   "tr":[["Qwen4 35B-A3B","MoE · 専門家 256","3B","（新規投入）"],["Qwen3.8 27B","デンス","27B","NPC の行動判断"],["Gemma4 31B","デンス","31B","1 対 1 の会話"]]},
 "s3": {"h":"構造 — なぜ速いのか",
   "p":"MoE はモデル内に小さな専門家を 256 個持ち、トークンごとに 8 個だけ選んで働かせる。常時参加する共用の専門家 1 個を足して 9 個が稼働する。計算は 3B だけなので速い。ただしどの専門家が呼ばれるか予測できないため、メモリには 35B すべてを載せておく必要がある。",
   "p2":"さらに 3 つが載る。① エングラム（正式名 PLE）：頻出する 2〜3 トークンの組み合わせを 1,000 万行の表にし、トークンごとに 16 行だけ参照する。計算ではなく参照なので CPU メモリに置ける。② 長文：40 レイヤーのうち 30 を低メモリの方式に変え、一度に 100 万トークンまで読める。③ MTP：次のトークンの下書きを先に作る小さなモジュール。",
   "p3":"話者のサーバーで実際に見えた配置は GPU 40GB、CPU メモリ 20GB。表 20GB が GPU の外にあったということだ。",
   "fig":"anatomy","cap":"2:16 · 構造の説明"},
 "s4": {"h":"開発元が公開したベンチ",
   "p":"コードのバグ修正テストが 42 から 62 へ、ターミナル作業が 6 から 21 へ上がった。知識推論は逆に 89 から 87 へ下がった。開発元が示す方向はコーディングとエージェント。",
   "p2":"この表には 2 つ足りない。韓国語の点数と、第三者による検証だ。すべて自社測定である。",
   "fig":"vendor","cap":"3:17 · 開発元ベンチの区間",
   "call":"動画ではこの表を出発点に使うだけで、すぐ自分の測定に移る。"},
 "s5": {"h":"実験の条件",
   "p":"H200 NVL 1 枚に各モデルを単独で載せ、ゲームで実際にやり取りされたリクエストを 1 件ずつ再送した。実行設定はモデルごとに違い、Gemma4 は W4A16、Qwen 系は FP8。",
   "p2":"韓国語は 1,130 問（KLUE の YNAT・NLI、KoBEST の HellaSwag・COPA・BoolQ・SentiNeg）。会話実験はシナリオ 8 × 設定 4 × 2 回、各 7 往復で計 64 会話。採点はモデル名を伏せた状態で別の AI（Claude）が行い、設定あたり 16 会話なので 0.3 点程度の差は偶然であり得ると話者は断っている。",
   "p3":"会話画面は記録されたトークンの時刻どおりに描き直したもの、と動画は明記している。",
   "p4":"実際に載せたチェックポイントは FP8 で 56.03GiB、GPU の KV キャッシュは 703,548 トークン。元の 113GB との差は量子化と形式による。",
   "f4cap":"4:13 · モデル読み込み画面"},
 "s6": {"h":"結果① 速度 — 3 倍",
   "p":"毎秒トークン数は Qwen3.8 27B が 48、Gemma4 31B が 51、Qwen4 が 147。同じハード、1 件ずつという条件で、MoE の利点が最もはっきり出た項目だ。ただし量子化と実行設定がモデルごとに異なり、完全な統制比較ではない。",
   "fig":"lineup","cap":"4:18 · 速度の測定"},
 "s7": {"h":"結果② 韓国語 — 3 位",
   "p":"1,130 問で Gemma4 31B が 90.4%、Qwen3.8 27B が 89.5%、Qwen4 が 85.8%。100 問あたり 4 問ほど多く間違える差だ。推論をオンにすると両方上がるが、90.8% 対 88.8% で順位は変わらない。",
   "fig":"korean","cap":"4:40 · 韓国語ベンチの区間"},
 "s8": {"h":"結果③ ゲーム内の判断 — 差は広がる",
   "p":"選択式よりゲーム内判断のほうが差が大きかった。NPC の孤独値を上げると誰かを探しに行く設計で、Qwen3.8 27B は 91% がそう動き、Qwen4 は 57% にとどまった。むしろ 11% は逆方向に動いた。メモリ圧縮を切って回し直しても結果はほぼ同じ — 設定ではなくモデル自体の差である。",
   "fig":"judgment","cap":"4:40–5:43 · 判断実験の区間"},
 "s9": {"h":"結果④ 台詞 — 混入と評価",
   "p":"モデル名を伏せて別の AI に 150 回比較させた結果、推論オフで 60 対 58、オンで 75 対 35 と Qwen3.8 27B が上回った。",
   "p2":"より大きな問題は文字の混入だった。Qwen4 が作った 150 本のうち 32 本に漢字や日本語が混ざった。5 本に 1 本の割合で、Qwen3.8 27B は 2 本。開発元の文書には繰り返しを抑える値（presence_penalty）を上げると言語が混ざり得るとの警告があるが、話者の設定では 0 で、混ざった 20 件を再送しても 12 件が再び混ざった。",
   "fig":"mixing","cap":"5:43–6:43 · 台詞実験の区間",
   "p3":"会話全体を数えると、各モデル 112 回の返答のうち漢字・日本語が入ったのは Gemma4 が 0、Qwen3.8 が 7、Qwen4 が 16。不要な英語まで含めると Qwen4 は 34 だった。一方で機知の点数は Qwen4 が最も高く、自然さは Gemma4 が 1 位、Qwen4 が最下位だった。"},
 "s10": {"h":"まとめ — 用途で選ぶ",
   "p":"話者の結論は用途の分離だ。コーディングとエージェント作業なら Qwen4 を試す価値があり、韓国語で判断し会話する用途ではデンスモデルがまだ上。30 億を選んで使うモデルが、270 億を丸ごと使うモデルを超えなかった、というのがこの実験の要約である。",
   "p2":"次はデンス版に期待が集まる。Hugging Face のコードには 27B のデンスモデルが既に追加されているが、公開日は未定。"},
 "refs": {"h":"参考図","p":"動画の数値と構成をそのまま SVG で描き直した。ラベルはページの言語に従う。"},
 "anatom": {"h":"動画解剖","p":"9 分 27 秒、チャプター 13。構成はゲーム画面、スライド、結果グラフィックの繰り返し。下のタイムラインは概要欄のチャプターをそのまま移したもの。",
   "tl":"タイムライン","ft":"フレーム標本","types":"画面の種類",
   "ty":[["ゲーム画面","エコタウン実機と会話パネル。会話画面は記録されたトークン時刻で描き直されている。"],["スライド","MoE・構造・実験条件の説明。暗い背景に大きな見出し。"],["結果グラフィック","速度・韓国語・台詞の比較バー。本ページでは SVG で描き直した。"],["コード・設定","モデルファイルの設定と評価基準の表。"]],
   "typehead":["種類","内容"]},
 "script": {"h":"スクリプト全文","p":"自動字幕を段落単位に整えた韓国語の原文。誤認識があるため、本文の数値と照合して読んでほしい。"},
 "srcnote": "原典とスクリプトは Future, Already のもの。本ページは数値と画面を引用したノートで、元の mp4 は配布しない。権利者の申し出があれば取り下げる。",
 "footer": ["原典: Future, Already", "数値は動画のナレーションと画面からの引用。開発元の測定と話者の測定を区別して記す。"],
},
}

SECTIONS = ["s1", "s2", "s3", "s4", "s5", "s6", "s7", "s8", "s9", "s10"]
NUM = {k: f"{i+1:02d}" for i, k in enumerate(SECTIONS)}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def figure(asset_prefix, cid, cap, alt):
    return (f'<figure><img src="{asset_prefix}assets/svg/{{L}}/{cid}.svg" alt="{esc(alt)}">'
            f'<figcaption><b>{cap}</b> {esc(alt)}</figcaption></figure>')


def page(lang, t):
    pre = "" if lang == "ko" else "../"
    L = lang
    out = []
    w = out.append
    w('<!doctype html>')
    w(f'<html lang="{L}">')
    w('<head>')
    w('<meta charset="utf-8">')
    w('<meta name="viewport" content="width=device-width, initial-scale=1">')
    w(f'<title>{esc(t["title"])}</title>')
    w(f'<meta name="description" content="{esc(t["desc"])}">')
    w('<meta name="theme-color" content="#f4f2ee" media="(prefers-color-scheme: light)">')
    w('<meta name="theme-color" content="#12110f" media="(prefers-color-scheme: dark)">')
    w('<script>(function(){try{var s=localStorage.getItem("theme");if(s==="light"||s==="dark")document.documentElement.dataset.theme=s;}catch(e){}})();</script>')
    w(f'<link rel="stylesheet" href="{pre}styles.css">')
    for lg in ("ko", "en", "zh", "ja"):
        href = f"https://dogebi.github.io/qwen4-local-llm/{'' if lg == 'ko' else lg + '/'}"
        w(f'<link rel="alternate" hreflang="{lg}" href="{href}">')
    w('<link rel="alternate" hreflang="x-default" href="https://dogebi.github.io/qwen4-local-llm/">')
    w('</head>')
    w('<body>')

    # topbar: kicker left, language switcher only on the right
    langs = [("ko", "", "KO"), ("en", "en/", "EN"), ("zh", "zh/", "中文"), ("ja", "ja/", "日本語")]
    links = "".join(f'<a{" class=\"on\"" if lg == L else ""} href="{pre}{href}">{lbl}</a>' for lg, href, lbl in langs)
    w(f'<div class="topbar"><div class="wrap"><span>{esc(t["kicker"])} / {DATE}</span>'
      f'<span class="right"><button class="themebtn" type="button" data-theme-toggle aria-label="Toggle dark mode"><span class="moon" aria-hidden="true"></span><span class="sun" aria-hidden="true"></span></button><span class="langs">{links}</span></span></div></div>')

    w('<header class="wrap"><div class="hero"><div>')
    w(f'<p class="kicker">{esc(t["kicker"])}</p>')
    w(f'<h1>{esc(t["h1a"])} {esc(t["h1b"])}<br><em>{esc(t["h1e"])}</em></h1>')
    w(f'<p class="lede">{esc(t["lede"])}</p>')
    w('</div><dl class="hero-meta">')
    w(f'<dt>{esc(t["meta"]["src"])}</dt><dd>Future, Already<br>「Qwen4 35B-A3B」</dd>')
    w(f'<dt>{esc(t["meta"]["pub"])}</dt><dd>2026.12.06 · 9:27</dd>')
    w(f'<dt>{esc(t["meta"]["sub"])}</dt><dd>{esc(t["subjects"])}</dd>')
    w('</dl></div></header>')

    w('<div class="wrap"><div class="shell"><aside class="toc">')
    w(f'<div class="toc-title">{"목차" if L == "ko" else ("Contents" if L == "en" else ("目录" if L == "zh" else "目次"))}</div>')
    for hid, label in t["toc"]:
        w(f'<a href="#{hid}">{esc(label)}</a>')
    w('</aside><main>')

    # 01
    s = t["s1"]
    w(f'<section id="s1"><h2><span class="num">{NUM["s1"]}</span>{esc(s["h"])}</h2>')
    w(f'<p>{esc(s["p"])}</p><div class="kpis">')
    for v, k in s["k"]:
        w(f'<div class="kpi"><span class="v">{esc(v)}</span><span class="k">{esc(k)}</span></div>')
    w(f'</div><p class="small">{esc(s["note"])}</p></section>')

    # 02
    s = t["s2"]
    w(f'<section id="s2"><h2><span class="num">{NUM["s2"]}</span>{esc(s["h"])}</h2>')
    w(f'<p>{esc(s["p"])}</p><p>{esc(s["p2"])}</p>')
    w('<table><thead><tr>' + "".join(f'<th>{esc(x)}</th>' for x in s["th"]) + '</tr></thead><tbody>')
    for row in s["tr"]:
        w('<tr>' + "".join(f'<td>{esc(x)}</td>' for x in row) + '</tr>')
    w('</tbody></table></section>')

    # 03
    s = t["s3"]
    w(f'<section id="s3"><h2><span class="num">{NUM["s3"]}</span>{esc(s["h"])}</h2>')
    w(f'<p>{esc(s["p"])}</p><p>{esc(s["p2"])}</p>')
    cap = GAL[0][2][L]
    w(f'<figure><img src="{pre}assets/svg/{L}/{s["fig"]}.svg" alt="{esc(cap)}">'
      f'<figcaption><b>{s["cap"]}</b> {esc(cap)}</figcaption></figure>')
    w(f'<p>{esc(s["p3"])}</p></section>')

    # 04
    s = t["s4"]
    cap = GAL[2][2][L]
    w(f'<section id="s4"><h2><span class="num">{NUM["s4"]}</span>{esc(s["h"])}</h2>')
    w(f'<p>{esc(s["p"])}</p><p>{esc(s["p2"])}</p>')
    w(f'<figure><img src="{pre}assets/svg/{L}/{s["fig"]}.svg" alt="{esc(cap)}">'
      f'<figcaption><b>{s["cap"]}</b> {esc(cap)}</figcaption></figure>')
    w(f'<p class="note">{esc(s["call"])}</p></section>')

    # 05
    s = t["s5"]
    w(f'<section id="s5"><h2><span class="num">{NUM["s5"]}</span>{esc(s["h"])}</h2>')
    w(f'<p>{esc(s["p"])}</p><p>{esc(s["p2"])}</p><p class="small">{esc(s["p3"])}</p>')
    w(f'<figure><img src="{pre}assets/frames/setup.jpg" alt="{esc(FRAMES[3][2][L])}">'
      f'<figcaption><b>{FRAMES[3][1]}</b> {esc(FRAMES[3][2][L])} — {esc(FRAMES[3][3][L])}</figcaption></figure>')
    w(f'<p>{esc(s["p4"])}</p>')
    w(f'<figure><img src="{pre}assets/frames/fp8.jpg" alt="{esc(s["f4cap"])}">'
      f'<figcaption><b>{s["f4cap"]}</b> FP8 · 56.03GiB · KV 703,548</figcaption></figure>')
    w('</section>')

    # 06
    s = t["s6"]
    cap = GAL[1][2][L]
    w(f'<section id="s6"><h2><span class="num">{NUM["s6"]}</span>{esc(s["h"])}</h2>')
    w(f'<p>{esc(s["p"])}</p>')
    w(f'<figure><img src="{pre}assets/svg/{L}/{s["fig"]}.svg" alt="{esc(cap)}">'
      f'<figcaption><b>{s["cap"]}</b> {esc(cap)}</figcaption></figure></section>')

    # 07
    s = t["s7"]
    cap = GAL[3][2][L]
    w(f'<section id="s7"><h2><span class="num">{NUM["s7"]}</span>{esc(s["h"])}</h2>')
    w(f'<p>{esc(s["p"])}</p>')
    w(f'<figure><img src="{pre}assets/svg/{L}/{s["fig"]}.svg" alt="{esc(cap)}">'
      f'<figcaption><b>{s["cap"]}</b> {esc(cap)}</figcaption></figure></section>')

    # 08
    s = t["s8"]
    cap = GAL[4][2][L]
    w(f'<section id="s8"><h2><span class="num">{NUM["s8"]}</span>{esc(s["h"])}</h2>')
    w(f'<p>{esc(s["p"])}</p>')
    w(f'<figure><img src="{pre}assets/svg/{L}/{s["fig"]}.svg" alt="{esc(cap)}">'
      f'<figcaption><b>{s["cap"]}</b> {esc(cap)}</figcaption></figure>')
    w(f'<figure><img src="{pre}assets/frames/npc-setting.jpg" alt="{esc(FRAMES[4][2][L])}">'
      f'<figcaption><b>{FRAMES[4][1]}</b> {esc(FRAMES[4][3][L])}</figcaption></figure></section>')

    # 09
    s = t["s9"]
    cap = GAL[5][2][L]
    w(f'<section id="s9"><h2><span class="num">{NUM["s9"]}</span>{esc(s["h"])}</h2>')
    w(f'<p>{esc(s["p"])}</p><p>{esc(s["p2"])}</p>')
    w(f'<figure><img src="{pre}assets/svg/{L}/{s["fig"]}.svg" alt="{esc(cap)}">'
      f'<figcaption><b>{s["cap"]}</b> {esc(cap)}</figcaption></figure>')
    w('<div class="gallery">')
    for name, ts, title, body in FRAMES[5:8]:
        w(f'<figure><img src="{pre}assets/frames/{name}" alt="{esc(title[L])}">'
          f'<figcaption><span class="t">{ts} · {esc(title[L])}</span>{esc(body[L])}</figcaption></figure>')
    w('</div>')
    w(f'<p>{esc(s["p3"])}</p></section>')

    # 10
    s = t["s10"]
    w(f'<section id="s10"><h2><span class="num">{NUM["s10"]}</span>{esc(s["h"])}</h2>')
    w(f'<p>{esc(s["p"])}</p><p>{esc(s["p2"])}</p>')
    w(f'<p class="small">{esc(t["srcnote"])}</p>')
    w(f'<p class="small"><a href="https://youtu.be/{VIDEO}" target="_blank" rel="noopener">youtu.be/{VIDEO}</a></p>')
    w('</section>')

    # refs
    s = t["refs"]
    w(f'<section id="refs"><h2><span class="num">11</span>{esc(s["h"])}</h2><p>{esc(s["p"])}</p><div class="gallery">')
    for cid, title, body in GAL:
        w(f'<figure><img src="{pre}assets/svg/{L}/{cid}.svg" alt="{esc(title[L])}">'
          f'<figcaption><span class="t">{esc(title[L])}</span>{esc(body[L])}</figcaption></figure>')
    w('</div></section>')

    # anatomy
    s = t["anatom"]
    w(f'<section id="anatom"><h2><span class="num">12</span>{esc(s["h"])}</h2><p>{esc(s["p"])}</p>')
    w(f'<h3>{esc(s["tl"])}</h3><div class="chapters">')
    for label, sec, titles in CH:
        w(f'<a href="https://youtu.be/{VIDEO}?t={sec}" target="_blank" rel="noopener">'
          f'<span class="ts">{label}</span><span>{esc(titles[L])}</span></a>')
    w('</div>')
    w(f'<h3>{esc(s["types"])}</h3><table><thead><tr>' +
      "".join(f'<th>{esc(x)}</th>' for x in s["typehead"]) + '</tr></thead><tbody>')
    for row in s["ty"]:
        w('<tr>' + "".join(f'<td>{esc(x)}</td>' for x in row) + '</tr>')
    w('</tbody></table>')
    w(f'<h3>{esc(s["ft"])}</h3><div class="gallery">')
    for name, ts, title, body in FRAMES[:5]:
        w(f'<figure><img src="{pre}assets/frames/{name}" alt="{esc(title[L])}">'
          f'<figcaption><span class="t">{ts} · {esc(title[L])}</span>{esc(body[L])}</figcaption></figure>')
    w('</div></section>')

    # script
    s = t["script"]
    w(f'<section id="script"><h2><span class="num">13</span>{esc(s["h"])}</h2><p>{esc(s["p"])}</p>'
      '<details class="script"><summary>'
      f'{"스크립트 펼치기" if L == "ko" else ("Open transcript" if L == "en" else ("展开脚本" if L == "zh" else "スクリプトを開く"))}'
      '</summary><div id="scriptBody"></div></details></section>')

    w('</main></div></div>')
    w('<footer><div class="wrap">')
    w(f'<div>{esc(t["footer"][0])}<br>영상 해부 · 정리 dogebi</div><div>{esc(t["footer"][1])}<br>{DATE}</div>')
    w('</div></footer>')
    w(f'<script>window.LANG="{L}";</script>')
    w(f'<script src="{pre}transcript.js"></script>')
    w(f'<script src="{pre}theme.js" defer></script>')
    w('<script>')
    w('const links=[...document.querySelectorAll("aside.toc a")];')
    w('const secs=links.map(a=>document.querySelector(a.getAttribute("href"))).filter(Boolean);')
    w('const obs=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)'
      'links.forEach(a=>a.classList.toggle("on",a.getAttribute("href")==="#" + e.target.id));}),'
      '{rootMargin:"-15% 0px -70% 0px"});')
    w('secs.forEach(s=>obs.observe(s));')
    w('const sb=document.getElementById("scriptBody");')
    w('if(sb&&window.TRANSCRIPT)sb.innerHTML=window.TRANSCRIPT.map(p=>"<p>"+p+"</p>").join("");')
    w('</script></body></html>')
    return "\n".join(out) + "\n"


def transcript_paragraphs():
    src = sorted((ROOT / "src").glob("subs.ko.vtt"))[0]
    raw = src.read_text(encoding="utf-8")
    seen, lines = set(), []
    for block in raw.split("\n\n"):
        ls = [l for l in block.strip().split("\n") if l]
        if not ls or ls[0].startswith(("WEBVTT", "Kind", "Language", "NOTE")):
            continue
        text = " ".join(l for l in ls if "-->" not in l and not l.isdigit()).strip()
        if text and text not in seen:
            seen.add(text)
            lines.append(text)
    paras, cur = [], []
    for t in lines:
        cur.append(t)
        if len(cur) >= 5 or t.rstrip().endswith((".", "?", "!")):
            paras.append(" ".join(cur))
            cur = []
    if cur:
        paras.append(" ".join(cur))
    return paras


def main():
    for lang, t in T.items():
        d = ROOT if lang == "ko" else ROOT / lang
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(page(lang, t), encoding="utf-8")
        print("wrote", d / "index.html")
    paras = transcript_paragraphs()
    js = "window.TRANSCRIPT = " + json.dumps(paras, ensure_ascii=False, indent=0) + ";\n"
    (ROOT / "transcript.js").write_text(js, encoding="utf-8")
    print("transcript paragraphs:", len(paras))


if __name__ == "__main__":
    main()
