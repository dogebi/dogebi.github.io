#!/usr/bin/env python3
"""qwen4-note — Qwen4-35B-A3B 32분 영상을 4개 언어 페이지로.

    python3 scripts/build.py
"""
import pathlib, json, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
VIDEO = "x__Lm-KnXVU"
DATE = "2026.12.11"
CHANNEL = "Drive Tech Odyssey"

# ---------- shared numbers (from the on-screen slides) ----------
BENCH = [
    ("DeepSWE",              61.8,  58.7, 42.2, 48.2),
    ("Terminal Bench",       21.2,  24.2,  5.6,  5.6),
    ("FrontierCode-AA",      16.1,  27.1, 14.9, 15.1),
    ("NL2Repo",              51.7,  48.1, 42.3, 41.8),
    ("Work360",              42.9,  43.7, 37.1, 30.4),
    ("APEX Agents",          59.0,  61.0, 47.5, 50.9),
    ("AA-Briefcase (Elo)", 1486,  1567, 1391, 1263),
    ("AutomationBench",      57.9,  55.9, 48.2, 41.8),
    ("HealthBench Pro",      47.4,  34.8, 29.8, 45.7),
    ("GPQA",                 86.9,  91.7, 89.2, 86.9),
    ("Chartography",         27.8,  24.6, 27.8, 22.1),
    ("VideoIndex",           52.9,  51.4, 51.9, 44.0),
]

DECODE = [("Qwen3.6 DWQ", 122, False), ("Qwen4 · uniform 4bit", 140, True),
          ("Qwen4 · Unsloth 4bit", 73, True), ("Qwen3.8-27B (dense)", 29, False)]
PREFILL = [("Qwen3.6 DWQ", 3665, False), ("Qwen4 · uniform 4bit", 2820, True),
           ("Qwen4 · Unsloth 4bit", 1678, True), ("Qwen3.8-27B (dense)", 722, False)]
AGENT = [("Qwen3.8-27B (dense)", "8.7 s"), ("Qwen4 · uniform 4bit", "10 s"),
         ("Qwen4 · Unsloth 4bit", "16 s"), ("Qwen3.8-27B·같은 작업 재측정", "43 s")]

# ---------- per-language labels ----------
L = {
"ko": {
 "title": "Qwen4-35B-A3B, 로컬 35B가 1M 컨텍스트를 달았다",
 "desc": "드라이브 테크 오디세이의 Qwen4-35B-A3B 32분 리뷰 정리. 벤치마크 12개, M5 Max 실측 속도, 양자화 팩, Claude 비교, 보안 확인까지.",
 "kicker": "영상 해부 노트 · 로컬 LLM",
 "h1a": "35B 중 3B만 켜고,", "h1b": "컨텍스트는 100만", "h1e": "로컬에서 돌았다",
 "lede": "알리바바 Qwen 팀의 Qwen4-35B-A3B를 MacBook Pro M5 Max 64GB에 올려 32분 동안 잰 기록이다. 뼈대는 Qwen3.6과 같고 컨텍스트가 4배, Sparse Attention과 n-gram 임베딩이 더해졌다. 공식 벤치마크 12개 중 10개에서 Qwen3.8-27B를 앞섰고, 네 배 큰 Flash-Next와는 6대 6으로 맞섰다.",
 "meta": {"src": "원본", "pub": "공개", "sub": "실행 환경"},
 "subjects": "MacBook Pro M5 Max 64GB · mlx-serve 26.12.1",
 "toc": [["s1","한 줄 결론"],["s2","달라진 세 가지"],["s3","층 하나가 하는 일"],["s4","벤치마크 12개"],["s5","런타임 지원"],["s6","속도 실측"],["s7","양자화 팩"],["s8","Claude 와 비교"],["s9","보안 소문"],["s10","메모리와 결론"],["script","대본"]],
 "s1": {"h":"한 줄 결론",
   "p":"화자가 내린 결론은 \"내가 써본 로컬 LLM 중 단연 최고\"다. 35B 중 3B만 활성화하는 MoE라 64GB 맥에서 21GB로 돌고, 컨텍스트는 Qwen3.6의 4배인 100만 토큰이 됐다. 다만 성능 서열은 벤치마다 갈린다 — 12개 중 10개는 Qwen3.8-27B를 이겼지만, 네 배 큰 Flash-Next와는 6대 6이다.",
   "k":[["35B / 3B","전체 / 활성 파라미터"],["256","전문가 수 · 8+1 활성"],["1M","컨텍스트 토큰 (4배)"],["140 tok/s","M5 Max 디코드"]],
   "note":"수치는 영상 화면 그래픽과 발화에서 가져왔습니다. 측정은 화자 맥 한 대, 시험마다 1회 기준입니다."},
 "s2": {"h":"달라진 세 가지",
   "p":"뼈대 자체는 Qwen3.6 MoE와 같다. 바뀐 것은 세 가지다 — 컨텍스트 윈도우가 26만에서 100만 토큰으로 네 배 커졌고, Sparse Attention이 들어갔고, n-gram 임베딩이 추가됐다.",
   "p2":"100만 컨텍스트는 그 자체로 메모리를 먹는다. 그래서 이 모델의 실사용 조건은 '얼마나 긴 글을 넣을 수 있나'보다 '얼마나 큰 맥이 있나'로 먼저 갈린다.",
   "th":["항목","Qwen3.6","Qwen4-35B-A3B"],
   "tr":[["컨텍스트","26만 토큰","100만 토큰 (4배)"],["어텐션","전체 훑기","Sparse Attention"],["임베딩","토큰 단위","n-gram 임베딩 추가"],["전문가","MoE","256명 중 8명 + 공유 1명"]]},
 "s3": {"h":"층 하나가 하는 일",
   "p":"토큰 하나가 40개 층을 차례로 지난다. 층마다 두 가지 일이 일어난다 — 어텐션이 앞 문맥에서 필요한 정보를 끌어와 토큰에 붙이고, 그다음 MoE가 그 토큰을 계산한다.",
   "p2":"Qwen4의 MoE에는 전문가가 256명 있다. 토큰 하나는 그중 8명과 공유 전문가 1명, 모두 아홉 명의 계산만 거친다. 350억 파라미터를 들고 있지만 실제로 켜지는 것은 30억 안팎이다. dense 모델은 이 단계에서 모든 전문가를 켜야 해서 느리다 — 속도 차이의 절반은 여기서 나온다.",
   "p3":"Sparse Attention은 읽을 곳을 줄이는 장치다. 토큰을 네 개씩 묶고, 작은 인덱서가 지금 필요한 묶음만 골라 그 안을 자세히 읽는다. 묶음은 많으면 500개, 토큰 하나가 보는 범위는 2,000토큰 정도다. 이 방식은 DeepSeek V3에서 알려졌고 Qwen3.8-Flash-Next가 미리 담아 공개한 기술이 Qwen4에 그대로 들어왔다.",
   "p4":"n-gram 임베딩은 토큰 두세 개를 묶음으로 보고 거대한 조회표에서 값을 꺼내는 방식이다. 문맥을 계산하는 대신 표를 찾는 쪽으로 바꿔, 같은 품질을 더 적은 계산으로 얻으려는 구조다."},
 "s4": {"h":"벤치마크 12개 — 10승, Flash-Next 와는 6대 6",
   "p":"알리바바가 공개한 공식 벤치마크 12개다. 파란색이 Qwen4, 나머지는 비교군이다. 12개 중 10개에서 Qwen3.8-27B를 앞섰고, Qwen3.8-Flash-Next와는 6대 6으로 맞섰다.",
   "p2":"주목할 것은 크기 차이다. Flash-Next는 1,200억급이라 화자 맥에는 아예 올라가지 않는 모델이고, Qwen3.8-27B는 dense라 속도가 느린 모델이다. 35B MoE가 그 둘 사이에 섰다는 것이 이 표의 요지다.",
   "th":["벤치마크","Qwen4-35B-A3B","Qwen3.8-Flash-Next","Qwen3.8-27B","Inkling2 Mini"],
   "cap":"높을수록 좋음 · AA-Briefcase는 Elo"},
 "s5": {"h":"런타임 — 올리기 전에 업데이트부터",
   "p":"12월 4일 기준 지원 현황이다. mlx-serve(26.12.1)와 llama.cpp(1.1.1)는 정식판에서 바로 올라간다. mlx-lm은 정식판이 없고 개발판에 패치를 얹어야 하며, vLLM은 개발판에 12월 4일 병합됐다. Ollama와 mlx-vlm은 모델 카드에 명시돼 있지만 화자가 직접 돌려보지는 않았다.",
   "p2":"경고도 붙는다. 예전 버전에서는 모델이 아예 올라가지 않는다 — mlx-serve 26.10.2, llama.cpp 1.1.0이 그렇다. 그리고 mlx-serve를 26.8.4에서 26.10.2로 올리면 H3 스트리밍이 약 20% 빨라진다(26.12.1에서는 미측정).",
   "th":["런타임","최신 정식판","Qwen4","참고"],
   "tr":[["mlx-serve","26.12.1","가능","26.10.2 는 못 올림"],["llama.cpp","1.1.1","가능","1.1.0 은 못 올림 · 사진은 됨"],["mlx-lm","0.32.2","정식판 없음","개발판 + 패치로 가능"],["vLLM","0.34.0","정식판 없음","개발판에 12/4 병합"],["Ollama · mlx-vlm","—","카드에 명시","화자가 직접 안 돌려 봄"]]},
 "s6": {"h":"속도 실측 — 27B 보다 디코드 5배",
   "p":"M5 Max 64GB, mlx-serve 26.12.1, 프롬프트 32K 기준이다. 균일 4bit 팩은 디코드 140 tok/s로 Qwen3.6 DWQ와 같고, dense 27B(29 tok/s)보다 약 다섯 배 빠르다. Unsloth 팩은 디코드가 73 tok/s로 절반이 된다.",
   "p2":"프리필은 반대다. Qwen3.6 DWQ가 3,665 tok/s로 가장 빠르고, Qwen4 균일 4bit는 2,820, Unsloth는 1,678, 27B는 722다. 긴 문서를 한 번에 넣는 용도라면 3.6이 여전히 앞선다.",
   "p3":"실제 일을 시키면 이렇게 갈린다. Qwen3.8-27B에서 8.7초 걸리던 작업이 Qwen4 균일 4bit에서 10초, Unsloth에서 16초, 같은 27B에서 43초였다.",
   "barh":"디코드 · 토큰/초","barh2":"프리필 · 토큰/초","agenth":"에이전트 작업 1회",
   "note":"막대는 영상 화면의 수치를 그대로 쓴 것입니다. 회색 막대는 비교군입니다."},
 "s7": {"h":"양자화 팩 — 품질은 Unsloth, 속도는 균일",
   "p":"낮을수록 좋은 지표다. Unsloth 4bit가 Perplexity 4.17, 한국어 bpc 1.74로 균일 4bit(6.04 / 2.00)보다 낫다. 한국어 질문 18개 중 한자가 섞여 나온 답도 Unsloth 3개, 균일 4bit 4개였다(온도 0.6). 참고로 dense 27B의 bpc는 1.66이다.",
   "p2":"그런데 속도는 반대다. 디코드가 140 대 73 tok/s로 두 배 차이다. 화자는 이걸 '품질과 속도의 교환'으로 정리하고, 짧은 작업 위주면 균일 4bit, 긴 글·번역처럼 품질이 중요한 작업이면 Unsloth를 쓰라고 말한다.",
   "th":["팩","Perplexity","한국어 bpc","한자 답 (0.6)","한자 답 (1.0)"],
   "tr":[["Unsloth 4bit","4.17","1.74","3","10"],["균일 4bit","6.04","2.00","4","12"],["참고: Qwen3.8 27B","—","1.66","—","—"]],
   "note":"한자 답 = 한국어 질문 18개 중 한자가 섞인 답의 수. 화자 시험에서만 나온 값입니다."},
 "s8": {"h":"Claude 와 비교 — 코딩은 비기고 요약에서 갈렸다",
   "p":"코딩 15문제는 Sonnet·Opus·Haiku·Qwen4·Qwen3.8-27B가 모두 만점이고 Qwen3.6 DWQ만 11개였다. 변별이 약하다. 요약에서는 형식과 사실 대조가 갈렸다 — Qwen4는 형식 통과에 틀린 곳 2개, Sonnet 5.5는 형식 통과에 오류를 못 찾았다.",
   "p2":"three.js 자연경관은 Qwen4가 Sonnet과 비슷한 결과를 냈고, Qwen3.8은 로딩 화면에서 멈춰 네 번 고쳐도 실패했다. 도시 야경은 반대로 Qwen4가 너무 어둡게 만들어 3.6보다 못했다. 사진 4장으로 3D 모델 만들기는 Opus 1등, Sonnet 2등, 나머지는 비슷했고 Qwen4도 기본 형태는 이해했다. 화자의 체감 순위는 'Haiku 5.5보다 위, Sonnet 5.5에 가깝다'이다.",
   "th":["모델","코딩 (15개 중)","요약 형식","요약 사실 대조"],
   "tr":[["Sonnet 5.5","15","통과","오류 못 찾음"],["Opus 5.5","15","통과","원문 초과 2"],["Haiku 5.5","15","상한 위반","인과 표현 1"],["Qwen4","15","통과","틀린 곳 2"],["Qwen3.8 27B","15","통과","부정확 1"],["Qwen3.6 DWQ","11","위반","틀린 곳 4"]],
   "note":"시험마다 1회 생성, 판정은 화자 주관입니다."},
 "s9": {"h":"보안 소문 — 네 방향에서 봤다",
   "p":"모델이 데이터를 빼가는지 확인했다. 파일·소켓·네트워크·생성물 네 방향이고, 결과는 '보내는 경로를 못 찾았다'다. 네트워크를 전면 차단한 상태에서도 출력이 같은 233자였고, 생성물 40개에서 알리바바·중국 주소는 나오지 않았다.",
   "p2":"다만 화자는 스스로 한계를 적는다. 가중치의 조건부 행동은 가릴 수 없고, 비밀번호를 시험한 것은 거절당해 무효였고, 셸브러리는 두고 시험하지 않았다. 그리고 전부 각 1회 측정이다. 가중치를 뜯어보지 않고 '없다'를 증명할 방법은 없으니, 결론은 검증이 아니라 격리다 — 모델이 데이터를 만드는 동안 네트워크를 막는 소프트웨어 레이어를 하나 두라는 것.",
   "th":["방법","한 일","결과"],
   "tr":[["파일 점검","헤더 · .py 4개","네트워크 코드 없음"],["소켓 관찰","lsof 71회","소켓 0건"],["네트워크 차단","전면 차단 후 생성","출력이 같음 (233자)"],["생성물 점검","생성물 40개","알리바바·중국 주소 0"]],
   "note":"못 가린 것 — 가중치의 조건부 행동 · 비밀번호 시험은 거절당해 무효 · 셸브러리로 두고 시험은 안 함."},
 "s10": {"h":"메모리와 결론",
   "p":"4bit는 64GB 이상을 권하고 실제로는 약 21GB로 올라갔다. 8bit는 96GB 이상, 파일이 60.8GB이며 화자는 직접 돌리지 않았다.",
   "p2":"결론은 조건부 추천이다. 컨텍스트 100만이 필요하고 64GB 맥이 있다면 지금 로컬에서 이만한 선택지가 드물다. 반대로 프리필 속도와 요약의 정확도만 본다면 Qwen3.6 DWQ와 Claude가 여전히 앞선다. 화자의 마지막 문장은 '믿지 말고 가둔다'였다.",
   "th":["양자화","추천 메모리","화자가 본 것"],
   "tr":[["4bit","64GB 이상","약 21GB"],["8bit","96GB 이상","파일 60.8GB · 직접 안 돌림"]]},
 "script": {"h":"대본","p":"자동 자막을 정리한 원문(한국어)입니다. 숫자와 고유명사는 본문과 대조해 읽으세요."},
 "srcnote": "원본 영상과 대본은 Drive Tech Odyssey의 것입니다. 수치와 화면을 인용해 정리한 노트이며, 원본 mp4는 배포하지 않습니다. 권리자 요청 시 내리겠습니다.",
 "footer": ["원본 영상: Drive Tech Odyssey", "수치는 영상 발화·화면 인용. 모든 측정은 화자 맥 한 대, 1회 기준입니다."],
 "toc_title": "목차",
 "open": "대본 펼치기",
 "bench_note_pre": "12개 중 ",
},
"en": {
 "title": "Qwen4-35B-A3B — a 35B local model with a million-token context",
 "desc": "Notes on Drive Tech Odyssey's 32-minute Qwen4-35B-A3B review: 12 benchmarks, measured speed on an M5 Max, quant packs, the Claude comparison and a network check.",
 "kicker": "VIDEO TEARDOWN · LOCAL LLM",
 "h1a": "35B total, 3B on,", "h1b": "a million tokens", "h1e": "on one MacBook",
 "lede": "Qwen4-35B-A3B from Alibaba's Qwen team, run for 32 minutes on a MacBook Pro M5 Max 64GB. The skeleton is Qwen3.6's, the context is four times larger, and Sparse Attention plus n-gram embeddings are new. It beat Qwen3.8-27B on 10 of 12 official benchmarks and split 6–6 with Flash-Next, a model four times its size.",
 "meta": {"src": "Source", "pub": "Published", "sub": "Test machine"},
 "subjects": "MacBook Pro M5 Max 64GB · mlx-serve 26.12.1",
 "toc": [["s1","Verdict"],["s2","Three changes"],["s3","Inside one layer"],["s4","12 benchmarks"],["s5","Runtime support"],["s6","Measured speed"],["s7","Quant packs"],["s8","Against Claude"],["s9","The security claim"],["s10","Memory and verdict"],["script","Transcript"]],
 "s1": {"h":"One-line verdict",
   "p":"The author's conclusion is \"the best local LLM I have used\". A 35B MoE with 3B active runs in about 21GB on a 64GB Mac, and the context grew from Qwen3.6's 262K to a million tokens. The ranking still depends on the test: it beat Qwen3.8-27B on 10 of 12 benchmarks and split 6–6 with Flash-Next, four times its size.",
   "k":[["35B / 3B","total / active"],["256","experts · 8+1 used"],["1M","context tokens (4×)"],["140 tok/s","decode on M5 Max"]],
   "note":"Every figure comes from the video's narration or on-screen graphics. Measurements are one Mac, one run per test."},
 "s2": {"h":"Three changes",
   "p":"The skeleton is the same as Qwen3.6 MoE. Three things changed: the context window grew from 262K to 1M tokens, Sparse Attention came in, and n-gram embeddings were added.",
   "p2":"A million-token context costs memory, so the practical question about this model is less \"how much text can it hold\" than \"how big is your Mac\".",
   "th":["Item","Qwen3.6","Qwen4-35B-A3B"],
   "tr":[["Context","262K tokens","1M tokens (4×)"],["Attention","full scan","Sparse Attention"],["Embedding","per token","n-gram embeddings added"],["Experts","MoE","8 of 256 + 1 shared"]]},
 "s3": {"h":"Inside one layer",
   "p":"A token passes through 40 layers in order. Two things happen in each layer: attention pulls what it needs from the text before it and adds it to the token, then the MoE computes that token.",
   "p2":"Qwen4's MoE holds 256 experts. A token runs through only eight of them plus one shared expert — nine in all. The model carries 35B parameters but activates roughly 3B. A dense model has to turn on every expert at this step, which is why it is slow; half of the speed gap comes from here.",
   "p3":"Sparse Attention cuts down what gets read. Tokens are grouped four at a time and a small indexer picks only the groups needed now, then reads inside them. There are up to about 500 groups, and one token ends up looking at roughly 2,000 tokens. The method was publicised by DeepSeek V3, and Qwen3.8-Flash-Next shipped it first as a preview of what Qwen4 would carry.",
   "p4":"n-gram embeddings look up two or three tokens together in a very large table and pull the value out. Instead of computing more context, the model searches a table — the same quality for less arithmetic."},
 "s4": {"h":"12 benchmarks — 10 wins, 6–6 with Flash-Next",
   "p":"Alibaba's twelve published benchmarks. Blue is Qwen4. It leads Qwen3.8-27B on ten of twelve and ties Flash-Next six to six.",
   "p2":"The size gap is the point. Flash-Next is in the 120B class and does not fit on the author's Mac at all; Qwen3.8-27B is dense and therefore slow. A 35B MoE sitting between them is what this table shows.",
   "th":["Benchmark","Qwen4-35B-A3B","Qwen3.8-Flash-Next","Qwen3.8-27B","Inkling2 Mini"],
   "cap":"higher is better · AA-Briefcase is Elo"},
 "s5": {"h":"Runtimes — update before you load",
   "p":"Support as of December 4. mlx-serve 26.12.1 and llama.cpp 1.1.1 load the model in their stable builds. mlx-lm has no stable build and needs a dev build plus a patch; vLLM merged support into its dev branch on December 4. Ollama and mlx-vlm name the model in their cards, but the author did not run them.",
   "p2":"The warning: older builds will not load it at all — mlx-serve 26.10.2 and llama.cpp 1.1.0. Updating mlx-serve from 26.8.4 to 26.10.2 also made H3 streaming about 20% faster (not measured on 26.12.1).",
   "th":["Runtime","Latest stable","Qwen4","Note"],
   "tr":[["mlx-serve","26.12.1","works","26.10.2 will not load"],["llama.cpp","1.1.1","works","1.1.0 fails · images work"],["mlx-lm","0.32.2","no stable","dev build + patch"],["vLLM","0.34.0","no stable","merged to dev on 12/4"],["Ollama · mlx-vlm","—","stated in card","not run by the author"]]},
 "s6": {"h":"Measured speed — 5× the decode of the 27B",
   "p":"M5 Max 64GB, mlx-serve 26.12.1, 32K prompt. The uniform 4bit pack decodes at 140 tok/s, the same as Qwen3.6 DWQ and about five times the dense 27B (29 tok/s). The Unsloth pack halves it to 73 tok/s.",
   "p2":"Prefill goes the other way. Qwen3.6 DWQ leads at 3,665 tok/s, then Qwen4 uniform 4bit at 2,820, Unsloth at 1,678, the 27B at 722. For shoving a long document in at once, 3.6 still wins.",
   "p3":"With real work it looks like this: a task that took Qwen3.8-27B 8.7 seconds took Qwen4 uniform 4bit 10 seconds, Unsloth 16, and the same 27B 43.",
   "barh":"Decode · tokens/s","barh2":"Prefill · tokens/s","agenth":"One agent task",
   "note":"Bars use the numbers printed on the video's slides. Grey bars are the comparison models."},
 "s7": {"h":"Quant packs — quality to Unsloth, speed to uniform",
   "p":"Lower is better here. Unsloth 4bit scores 4.17 perplexity and 1.74 Korean bpc against 6.04 / 2.00 for uniform 4bit. On 18 Korean questions at temperature 0.6, Chinese characters leaked into 3 answers with Unsloth and 4 with uniform. The dense 27B sits at 1.66 bpc.",
   "p2":"Speed is the mirror image: 140 against 73 tok/s on decode. The author frames it as a straight trade — uniform 4bit for short tasks, Unsloth when the text and translation quality matter.",
   "th":["Pack","Perplexity","Korean bpc","Hanja answers (0.6)","Hanja answers (1.0)"],
   "tr":[["Unsloth 4bit","4.17","1.74","3","10"],["uniform 4bit","6.04","2.00","4","12"],["ref: Qwen3.8 27B","—","1.66","—","—"]],
   "note":"Hanja answers = how many of 18 Korean questions came back with Chinese characters. From the author's own test."},
 "s8": {"h":"Against Claude — coding ties, summaries split",
   "p":"On 15 coding tasks Sonnet, Opus, Haiku, Qwen4 and Qwen3.8-27B all scored 15; only Qwen3.6 DWQ fell to 11, so the test barely discriminates. Summaries were different: Qwen4 passed the format and got two facts wrong, Sonnet 5.5 passed the format and missed an error.",
   "p2":"A three.js nature scene: Qwen4 came out close to Sonnet, while Qwen3.8 stuck on a loading screen and failed after four fixes. A night city flipped it — Qwen4 read \"night\" too literally and made it too dark, worse than 3.6. Turning four photos into a 3D model ranked Opus first, Sonnet second, the rest similar; Qwen4 understood the basic shape. The author's ranking: \"above Haiku 5.5, close to Sonnet 5.5\".",
   "th":["Model","Coding (of 15)","Summary format","Summary facts"],
   "tr":[["Sonnet 5.5","15","pass","missed an error"],["Opus 5.5","15","pass","2 overshoots"],["Haiku 5.5","15","over the limit","1 causal claim"],["Qwen4","15","pass","2 wrong"],["Qwen3.8 27B","15","pass","1 inaccurate"],["Qwen3.6 DWQ","11","fail","4 wrong"]],
   "note":"One generation per test; the grading is the author's own."},
 "s9": {"h":"The security claim — four angles",
   "p":"He checked whether the model sends data out: files, sockets, network and outputs. The result — no outbound path found. With the network fully blocked the output was identical (233 characters), and none of 40 generated files contained Alibaba or Chinese addresses.",
   "p2":"He also lists what the test cannot cover: conditional behaviour inside the weights, a password test that was refused and therefore void, and shell libraries left untested. Every measurement is a single run. Since there is no way to prove \"absent\" by reading weights, the conclusion is not verification but isolation — put a software layer in front that blocks the network while the model generates.",
   "th":["Method","What he did","Result"],
   "tr":[["File check","headers, 4 .py files","no network code"],["Socket watch","lsof, 71 checks","0 sockets"],["Network block","block everything, then generate","identical output (233 chars)"],["Output check","40 generated files","0 Alibaba/China addresses"]],
   "note":"Not covered — conditional behaviour in the weights · the password test was refused, so void · shell libraries were not tested."},
 "s10": {"h":"Memory and the verdict",
   "p":"4bit wants 64GB or more and actually ran in about 21GB. 8bit wants 96GB and the file is 60.8GB; the author did not run it.",
   "p2":"So the recommendation is conditional. If you need a million-token context and own a 64GB Mac, there is little else like it locally. If what you want is prefill speed and accurate summaries, Qwen3.6 DWQ and Claude still lead. His last line: don't trust it, cage it.",
   "th":["Quant","Recommended memory","What he saw"],
   "tr":[["4bit","64GB or more","about 21GB"],["8bit","96GB or more","60.8GB file · not run"]]},
 "script": {"h":"Transcript","p":"The auto-captions, cleaned up, in the original Korean. Check numbers and proper nouns against the body text."},
 "srcnote": "The video and script belong to Drive Tech Odyssey. This page quotes its numbers and screens as a note; the source mp4 is not distributed. Takedown on request.",
 "footer": ["Source video: Drive Tech Odyssey", "Figures quoted from narration and screen. All measurements are one Mac, one run."],
 "toc_title": "Contents",
 "open": "Open transcript",
 "bench_note_pre": "of 12: ",
},
"zh": {
 "title": "Qwen4-35B-A3B — 35B 的本地模型，上下文一百万",
 "desc": "Drive Tech Odyssey 32 分钟 Qwen4-35B-A3B 实测整理：12 项官方基准、M5 Max 实测速度、量化包对比、与 Claude 的对比以及联网检查。",
 "kicker": "视频拆解笔记 · 本地 LLM",
 "h1a": "35B 只开 3B，", "h1b": "上下文一百万", "h1e": "在一台 Mac 上跑起来",
 "lede": "阿里 Qwen 团队的 Qwen4-35B-A3B，在 64GB 的 MacBook Pro M5 Max 上跑了 32 分钟。骨架与 Qwen3.6 相同，上下文扩大四倍，新增 Sparse Attention 与 n-gram 嵌入。官方 12 项基准中 10 项胜过 Qwen3.8-27B，与体积大四倍的 Flash-Next 打成 6 比 6。",
 "meta": {"src": "原片", "pub": "发布", "sub": "运行环境"},
 "subjects": "MacBook Pro M5 Max 64GB · mlx-serve 26.12.1",
 "toc": [["s1","一句话结论"],["s2","变化的三件事"],["s3","一层在做什么"],["s4","12 项基准"],["s5","运行时支持"],["s6","速度实测"],["s7","量化包"],["s8","与 Claude 对比"],["s9","安全传闻"],["s10","内存与结论"],["script","脚本"]],
 "s1": {"h":"一句话结论",
   "p":"作者的结论是「我用过的本地 LLM 里最强」。35B 中只激活 3B 的 MoE，在 64GB 的 Mac 上约占 21GB，上下文从 Qwen3.6 的 26 万增加到一百万。排名仍随测试而变：12 项中 10 项胜过 Qwen3.8-27B，与体积大四倍的 Flash-Next 打成 6 比 6。",
   "k":[["35B / 3B","总参数 / 激活"],["256","专家数 · 用 8+1"],["1M","上下文 token（4 倍）"],["140 tok/s","M5 Max 解码"]],
   "note":"数字取自视频旁白与画面。测量为同一台 Mac、每项测试 1 次。"},
 "s2": {"h":"变化的三件事",
   "p":"骨架与 Qwen3.6 MoE 相同。变化有三：上下文窗口从 26 万扩到一百万 token，加入 Sparse Attention，新增 n-gram 嵌入。",
   "p2":"一百万上下文本身就吃内存，所以这个模型的实际门槛不是「能放多少字」，而是「你的 Mac 有多大」。",
   "th":["项目","Qwen3.6","Qwen4-35B-A3B"],
   "tr":[["上下文","26 万 token","100 万 token（4 倍）"],["注意力","全量扫描","Sparse Attention"],["嵌入","按 token","新增 n-gram 嵌入"],["专家","MoE","256 中取 8 + 共享 1"]]},
 "s3": {"h":"一层在做什么",
   "p":"一个 token 依次经过 40 层。每层发生两件事：注意力从前面文字中取出需要的信息加到该 token 上，然后 MoE 计算它。",
   "p2":"Qwen4 的 MoE 有 256 名专家。一个 token 只经过其中 8 名加 1 名共享专家，共九名。模型带着 350 亿参数，实际激活约 30 亿。dense 模型在同一步必须点亮全部专家，速度差距的一半来自这里。",
   "p3":"Sparse Attention 减少要读的地方。token 每四个成一组，一个小索引器只挑出当前需要的那几组，再在组内细读。组最多约 500 个，一个 token 看的范围约 2,000 token。这一方法由 DeepSeek V3 为人所知，Qwen3.8-Flash-Next 作为预览先放进去了，Qwen4 原样接收。",
   "p4":"n-gram 嵌入把两三个 token 当成一组，到一张巨大的查表里取值。不靠计算上下文，而靠查表，用更少的算力拿到同样的质量。"},
 "s4": {"h":"12 项基准 — 10 胜、与 Flash-Next 打平",
   "p":"阿里公布的 12 项基准。蓝色是 Qwen4。12 项中 10 项领先 Qwen3.8-27B，与 Flash-Next 6 比 6。",
   "p2":"重点是体积差。Flash-Next 是 1,200 亿级，根本放不进作者的 Mac；Qwen3.8-27B 是 dense，所以慢。35B 的 MoE 站在两者之间，这就是这张表要说的。",
   "th":["基准","Qwen4-35B-A3B","Qwen3.8-Flash-Next","Qwen3.8-27B","Inkling2 Mini"],
   "cap":"越高越好 · AA-Briefcase 为 Elo"},
 "s5": {"h":"运行时 — 先更新再加载",
   "p":"截至 12 月 4 日的支持情况。mlx-serve 26.12.1 与 llama.cpp 1.1.1 的正式版可直接加载。mlx-lm 没有正式版，需要开发版加补丁；vLLM 于 12 月 4 日合入开发版。Ollama 与 mlx-vlm 在模型卡上有注明，但作者没有亲自跑。",
   "p2":"警告：旧版本根本加载不了 — mlx-serve 26.10.2、llama.cpp 1.1.0。另外 mlx-serve 从 26.8.4 升到 26.10.2，H3 流式约快 20%（26.12.1 未测）。",
   "th":["运行时","最新正式版","Qwen4","备注"],
   "tr":[["mlx-serve","26.12.1","可用","26.10.2 加载不了"],["llama.cpp","1.1.1","可用","1.1.0 不行 · 图片可以"],["mlx-lm","0.32.2","无正式版","开发版 + 补丁"],["vLLM","0.34.0","无正式版","12/4 合入开发版"],["Ollama · mlx-vlm","—","卡片注明","作者未实测"]]},
 "s6": {"h":"速度实测 — 解码约 27B 的五倍",
   "p":"M5 Max 64GB、mlx-serve 26.12.1、32K 提示词。均匀 4bit 解码 140 tok/s，与 Qwen3.6 DWQ 相同，约为 dense 27B（29 tok/s）的五倍。Unsloth 包降到 73 tok/s。",
   "p2":"预填相反。Qwen3.6 DWQ 3,665 tok/s 最快，Qwen4 均匀 4bit 2,820，Unsloth 1,678，27B 722。要一次性塞进长文档，3.6 仍领先。",
   "p3":"真派活时是这样：Qwen3.8-27B 花 8.7 秒的任务，Qwen4 均匀 4bit 用了 10 秒，Unsloth 16 秒，同一个 27B 43 秒。",
   "barh":"解码 · token/秒","barh2":"预填 · token/秒","agenth":"一次 agent 任务",
   "note":"柱状数值取自视频画面。灰色为对比模型。"},
 "s7": {"h":"量化包 — 质量归 Unsloth，速度归均匀",
   "p":"越低越好。Unsloth 4bit 的 Perplexity 4.17、韩语 bpc 1.74，优于均匀 4bit（6.04 / 2.00）。18 个韩语提问中混入汉字的答案，Unsloth 3 个、均匀 4bit 4 个（温度 0.6）。dense 27B 的 bpc 是 1.66。",
   "p2":"速度却相反：解码 140 对 73 tok/s。作者把它总结为质量与速度的交换 — 短任务用均匀 4bit，长文与翻译这类看重质量的用 Unsloth。",
   "th":["包","Perplexity","韩语 bpc","汉字答案 (0.6)","汉字答案 (1.0)"],
   "tr":[["Unsloth 4bit","4.17","1.74","3","10"],["均匀 4bit","6.04","2.00","4","12"],["参考: Qwen3.8 27B","—","1.66","—","—"]],
   "note":"汉字答案 = 18 个韩语提问中混入汉字的数量。仅在作者自己的测试中出现。"},
 "s8": {"h":"与 Claude 对比 — 编码打平，摘要分出高下",
   "p":"15 道编码题，Sonnet、Opus、Haiku、Qwen4、Qwen3.8-27B 全部满分，只有 Qwen3.6 DWQ 是 11，区分度很低。摘要不同：Qwen4 格式通过但有 2 处事实错误，Sonnet 5.5 格式通过却没找出错误。",
   "p2":"three.js 自然景观，Qwen4 与 Sonnet 接近；Qwen3.8 卡在加载画面，改了四次仍失败。城市夜景相反，Qwen4 把「夜」理解过头，做得太黑，不如 3.6。用四张照片做 3D：Opus 第一、Sonnet 第二、其余接近，Qwen4 也能理解基本形状。作者的体感是「在 Haiku 5.5 之上，接近 Sonnet 5.5」。",
   "th":["模型","编码（15 中）","摘要格式","摘要事实"],
   "tr":[["Sonnet 5.5","15","通过","没找出错误"],["Opus 5.5","15","通过","超出原文 2"],["Haiku 5.5","15","越界","因果表述 1"],["Qwen4","15","通过","错 2 处"],["Qwen3.8 27B","15","通过","不准确 1"],["Qwen3.6 DWQ","11","失败","错 4 处"]],
   "note":"每项测试生成 1 次，判定为主观。"},
 "s9": {"h":"安全传闻 — 从四个方向查",
   "p":"查模型是否外传数据：文件、套接字、网络、产物四个方向。结论是「找不到发送路径」。全面断网后输出仍是同样的 233 字，40 个产物里没有阿里或中国地址。",
   "p2":"作者也写下做不到的部分：权重里的条件行为无法排除，密码试验被模型拒绝因而无效，shell 库没有测。每项都只测一次。既无法靠读权重证明「没有」，结论就不是验证而是隔离 — 在模型生成数据时，用一层软件把网络挡住。",
   "th":["方法","做了什么","结果"],
   "tr":[["文件检查","头部 · 4 个 .py","没有联网代码"],["套接字观察","lsof 71 次","0 个套接字"],["断网","全面断网后生成","输出相同（233 字）"],["产物检查","40 个文件","0 个阿里/中国地址"]],
   "note":"没能覆盖 — 权重的条件行为 · 密码试验被拒因而无效 · shell 库未测。"},
 "s10": {"h":"内存与结论",
   "p":"4bit 建议 64GB 以上，实测约占 21GB。8bit 建议 96GB，文件 60.8GB，作者没有亲自运行。",
   "p2":"所以是有条件的推荐。需要一百万上下文、手上有 64GB 的 Mac，本地几乎没有别的选择。若只看预填速度与摘要准确度，Qwen3.6 DWQ 与 Claude 仍然领先。他最后一句是「别相信它，把它关起来」。",
   "th":["量化","建议内存","作者实测"],
   "tr":[["4bit","64GB 以上","约 21GB"],["8bit","96GB 以上","文件 60.8GB · 未跑"]]},
 "script": {"h":"脚本","p":"自动字幕整理后的韩语原文。数字与专有名词请与正文对照。"},
 "srcnote": "原片与脚本归 Drive Tech Odyssey 所有。本页引用其数字与画面作为笔记，不发布原始 mp4。如权利人要求即撤下。",
 "footer": ["原片：Drive Tech Odyssey", "数字引自视频旁白与画面；所有测量为同一台 Mac、1 次。"],
 "toc_title": "目录",
 "open": "展开脚本",
 "bench_note_pre": "12 项中 ",
},
"ja": {
 "title": "Qwen4-35B-A3B — 35B のローカルモデルが 100 万トークンへ",
 "desc": "Drive Tech Odyssey の Qwen4-35B-A3B 32 分レビュー整理。公式ベンチ 12 本、M5 Max 実測速度、量子化パック、Claude 比較、ネットワーク確認まで。",
 "kicker": "動画解剖ノート · ローカル LLM",
 "h1a": "35B のうち 3B だけ動かし、", "h1b": "コンテキストは 100 万", "h1e": "1 台の Mac で動いた",
 "lede": "Alibaba の Qwen チームによる Qwen4-35B-A3B を、64GB の MacBook Pro M5 Max で 32 分間走らせた記録。骨格は Qwen3.6 と同じで、コンテキストが 4 倍、Sparse Attention と n-gram 埋め込みが加わった。公式ベンチ 12 本のうち 10 本で Qwen3.8-27B を上回り、4 倍大きい Flash-Next とは 6 対 6 の互角だった。",
 "meta": {"src": "原典", "pub": "公開", "sub": "実行環境"},
 "subjects": "MacBook Pro M5 Max 64GB · mlx-serve 26.12.1",
 "toc": [["s1","結論"],["s2","変わった 3 点"],["s3","1 層の中身"],["s4","ベンチ 12 本"],["s5","ランタイム対応"],["s6","速度実測"],["s7","量子化パック"],["s8","Claude との比較"],["s9","セキュリティの噂"],["s10","メモリと結論"],["script","スクリプト"]],
 "s1": {"h":"一行の結論",
   "p":"話者の結論は「自分が使ったローカル LLM の中で断トツ」。35B のうち 3B だけを有効にする MoE で、64GB の Mac なら約 21GB に収まり、コンテキストは Qwen3.6 の 26 万から 100 万トークンになった。ただし順位はテストごとに変わる — 12 本中 10 本で Qwen3.8-27B を破り、4 倍大きい Flash-Next とは 6 対 6 だ。",
   "k":[["35B / 3B","総 / 有効パラメータ"],["256","専門家 · 8+1 を使用"],["1M","コンテキスト（4 倍）"],["140 tok/s","M5 Max デコード"]],
   "note":"数値は動画のナレーションと画面から。測定は同じ 1 台、各テスト 1 回。"},
 "s2": {"h":"変わった 3 点",
   "p":"骨格は Qwen3.6 MoE と同じ。変わったのは 3 点 — コンテキストが 26 万から 100 万トークンへ 4 倍になり、Sparse Attention が入り、n-gram 埋め込みが加わった。",
   "p2":"100 万コンテキストはそれ自体がメモリを食う。だからこのモデルの実用条件は「どれだけ長い文を入れられるか」より先に「どれだけ大きい Mac か」で決まる。",
   "th":["項目","Qwen3.6","Qwen4-35B-A3B"],
   "tr":[["コンテキスト","26 万トークン","100 万トークン（4 倍）"],["アテンション","全体を走査","Sparse Attention"],["埋め込み","トークン単位","n-gram 埋め込みを追加"],["専門家","MoE","256 中 8 + 共有 1"]]},
 "s3": {"h":"1 層の中身",
   "p":"トークンは 40 層を順に通る。各層で 2 つのことが起きる — アテンションが前の文脈から必要な情報を引き寄せてトークンに足し、次に MoE がそのトークンを計算する。",
   "p2":"Qwen4 の MoE には専門家が 256 人いる。トークンはそのうち 8 人と共有 1 人、計 9 人の計算だけを通る。350 億パラメータを抱えながら、実際に動くのは 30 億前後だ。dense モデルはこの段階で全専門家を動かすので遅い — 速度差の半分はここから来る。",
   "p3":"Sparse Attention は読む範囲を削る仕掛けだ。トークンを 4 つずつ束ね、小さなインデクサが今必要な束だけを選び、その中を細かく読む。束は多くて 500 個、1 トークンが見る範囲は 2,000 トークン程度。この方法は DeepSeek V3 で知られ、Qwen3.8-Flash-Next が先に載せて公開し、Qwen4 にそのまま入った。",
   "p4":"n-gram 埋め込みは 2〜3 トークンをまとめて巨大な参照表から値を引く方式だ。文脈を計算する代わりに表を引くことで、同じ品質をより少ない計算で取る構造になっている。"},
 "s4": {"h":"ベンチ 12 本 — 10 勝、Flash-Next と互角",
   "p":"Alibaba が公開した 12 本。青が Qwen4。12 本中 10 本で Qwen3.8-27B を上回り、Flash-Next とは 6 対 6。",
   "p2":"要点はサイズ差だ。Flash-Next は 1,200 億級で話者の Mac には載らない。Qwen3.8-27B は dense なので遅い。35B MoE がその間に立った、というのがこの表の意味だ。",
   "th":["ベンチ","Qwen4-35B-A3B","Qwen3.8-Flash-Next","Qwen3.8-27B","Inkling2 Mini"],
   "cap":"高いほど良い · AA-Briefcase は Elo"},
 "s5": {"h":"ランタイム — 載せる前に更新",
   "p":"12 月 4 日時点の対応状況。mlx-serve 26.12.1 と llama.cpp 1.1.1 は正式版でそのまま載る。mlx-lm は正式版がなく開発版にパッチが必要、vLLM は 12 月 4 日に開発版へマージされた。Ollama と mlx-vlm はモデルカードに記載があるが、話者は自分では走らせていない。",
   "p2":"警告もある。古い版ではそもそも載らない — mlx-serve 26.10.2、llama.cpp 1.1.0 がそうだ。さらに mlx-serve を 26.8.4 から 26.10.2 に上げると H3 のストリーミングが約 20% 速くなる（26.12.1 では未測定）。",
   "th":["ランタイム","最新正式版","Qwen4","備考"],
   "tr":[["mlx-serve","26.12.1","可","26.10.2 は載らない"],["llama.cpp","1.1.1","可","1.1.0 は不可 · 画像は可"],["mlx-lm","0.32.2","正式版なし","開発版 + パッチ"],["vLLM","0.34.0","正式版なし","12/4 に開発版へ"],["Ollama · mlx-vlm","—","カードに記載","話者は未実行"]]},
 "s6": {"h":"速度実測 — 27B のデコード約 5 倍",
   "p":"M5 Max 64GB、mlx-serve 26.12.1、プロンプト 32K。均一 4bit パックはデコード 140 tok/s で Qwen3.6 DWQ と同じ、dense 27B（29 tok/s）の約 5 倍。Unsloth パックは 73 tok/s で半分になる。",
   "p2":"プリフィルは逆だ。Qwen3.6 DWQ が 3,665 tok/s で最速、Qwen4 均一 4bit が 2,820、Unsloth 1,678、27B 722。長い文書を一度に入れる用途なら 3.6 がまだ上だ。",
   "p3":"実際に仕事をさせるとこうなる。Qwen3.8-27B で 8.7 秒かかった作業が、Qwen4 均一 4bit で 10 秒、Unsloth 16 秒、同じ 27B で 43 秒だった。",
   "barh":"デコード · トークン/秒","barh2":"プリフィル · トークン/秒","agenth":"エージェント作業 1 回",
   "note":"棒は動画画面の数値をそのまま使用。灰色は比較モデル。"},
 "s7": {"h":"量子化パック — 品質は Unsloth、速度は均一",
   "p":"低いほど良い指標だ。Unsloth 4bit が Perplexity 4.17、韓国語 bpc 1.74 で均一 4bit（6.04 / 2.00）より上。韓国語の質問 18 件で漢字が混じった答えは Unsloth 3 件、均一 4bit 4 件（温度 0.6）。参考として dense 27B の bpc は 1.66。",
   "p2":"ところが速度は逆で、デコード 140 対 73 tok/s。話者はこれを品質と速度の交換とまとめ、短い作業なら均一 4bit、長文や翻訳のように品質が要るなら Unsloth を勧める。",
   "th":["パック","Perplexity","韓国語 bpc","漢字の答え (0.6)","漢字の答え (1.0)"],
   "tr":[["Unsloth 4bit","4.17","1.74","3","10"],["均一 4bit","6.04","2.00","4","12"],["参考: Qwen3.8 27B","—","1.66","—","—"]],
   "note":"漢字の答え = 韓国語の質問 18 件のうち漢字が混じった数。話者自身の試験でのみ出た値。"},
 "s8": {"h":"Claude との比較 — コーディングは並び、要約で分かれた",
   "p":"コーディング 15 問は Sonnet・Opus・Haiku・Qwen4・Qwen3.8-27B がすべて満点で、Qwen3.6 DWQ だけ 11。判別力が弱い。要約では形式と事実の照合で分かれた — Qwen4 は形式通過で誤り 2 件、Sonnet 5.5 は形式通過で誤りを見つけられなかった。",
   "p2":"three.js の自然景観は Qwen4 が Sonnet に近い結果を出し、Qwen3.8 は読み込み画面で止まり 4 回直しても失敗。都市夜景は逆で、Qwen4 は「夜」を取り違えて暗くしすぎ、3.6 に劣った。写真 4 枚から 3D モデルは Opus が 1 位、Sonnet 2 位、他は同程度で Qwen4 も基本形状は理解した。話者の体感は「Haiku 5.5 より上、Sonnet 5.5 に近い」。",
   "th":["モデル","コーディング（15 中）","要約の形式","要約の事実"],
   "tr":[["Sonnet 5.5","15","通過","誤りを見つけず"],["Opus 5.5","15","通過","原文超過 2"],["Haiku 5.5","15","上限違反","因果表現 1"],["Qwen4","15","通過","誤り 2"],["Qwen3.8 27B","15","通過","不正確 1"],["Qwen3.6 DWQ","11","違反","誤り 4"]],
   "note":"各テスト 1 回生成、判定は話者の主観。"},
 "s9": {"h":"セキュリティの噂 — 4 方向から確認",
   "p":"モデルがデータを送り出さないかを確認した。ファイル・ソケット・ネットワーク・生成物の 4 方向で、結果は「送信経路が見つからない」。全面遮断した状態でも出力は同じ 233 字で、生成物 40 件に Alibaba や中国のアドレスはなかった。",
   "p2":"話者は限界も書く。重みの中の条件付き挙動は隠せず、パスワードの試験は拒否されて無効、シェルライブラリは試していない。しかもすべて各 1 回の測定だ。重みを読んで「無い」を証明する方法はないので、結論は検証ではなく隔離になる — モデルがデータを作る間、ネットワークを塞ぐソフトウェア層を 1 枚置くこと。",
   "th":["方法","やったこと","結果"],
   "tr":[["ファイル点検","ヘッダ · .py 4 本","ネットワークコードなし"],["ソケット観察","lsof 71 回","ソケット 0 件"],["ネット遮断","全面遮断後に生成","出力が同じ（233 字）"],["生成物点検","生成物 40 件","Alibaba・中国アドレス 0"]],
   "note":"隠せなかったこと — 重みの条件付き挙動 · パスワード試験は拒否され無効 · シェルライブラリは未試験。"},
 "s10": {"h":"メモリと結論",
   "p":"4bit は 64GB 以上を勧め、実際には約 21GB で動いた。8bit は 96GB 以上、ファイルは 60.8GB で話者は直接走らせていない。",
   "p2":"つまり条件付きの推薦だ。100 万コンテキストが必要で 64GB の Mac があるなら、ローカルでは他に選択肢が少ない。逆にプリフィル速度と要約の正確さだけを見るなら、Qwen3.6 DWQ と Claude がまだ上だ。最後の一文は「信じるな、囲い込め」だった。",
   "th":["量子化","推奨メモリ","話者が見た値"],
   "tr":[["4bit","64GB 以上","約 21GB"],["8bit","96GB 以上","ファイル 60.8GB · 未実行"]]},
 "script": {"h":"スクリプト","p":"自動字幕を整えた韓国語の原文。数値と固有名詞は本文と照合して読んでほしい。"},
 "srcnote": "原典とスクリプトは Drive Tech Odyssey のもの。本ページは数値と画面を引用したノートで、元の mp4 は配布しない。権利者の申し出があれば取り下げる。",
 "footer": ["原典: Drive Tech Odyssey", "数値は動画のナレーションと画面から。測定はすべて同じ 1 台・1 回。"],
 "toc_title": "目次",
 "open": "スクリプトを開く",
 "bench_note_pre": "12 本中 ",
},
}

SECTIONS = ["s1", "s2", "s3", "s4", "s5", "s6", "s7", "s8", "s9", "s10"]
NUM = {k: f"{i+1:02d}" for i, k in enumerate(SECTIONS)}


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def table(rows, head=None):
    if head:
        out = ['<table><thead><tr>' + "".join(f'<th>{esc(h)}</th>' for h in head) + '</tr></thead><tbody>']
    else:
        out = ['<table class="plain"><tbody>']
    for r in rows:
        out.append('<tr>' + "".join(f'<td>{esc(c)}</td>' for c in r) + '</tr>')
    out.append('</tbody></table>')
    return "".join(out)


def bars(rows, unit, lang):
    top = max(v for _, v, _ in rows)
    out = ['<div class="bars">']
    for label, val, mine in rows:
        pct = val / top * 100
        cls = "bar-row accent" if mine else "bar-row"
        out.append(f'<div class="{cls}"><span class="label">{esc(label)}</span>'
                   f'<span class="bar-track"><span class="bar-fill" style="width:{pct:.1f}%"></span></span>'
                   f'<span class="val">{val:,} {unit}</span></div>')
    out.append('</div>')
    return "".join(out)


def bench_table(th):
    rows = [[n] + [f"{v:,}" if isinstance(v, int) and v > 100 else f"{v}" for v in (a, b, c, d)]
            for n, a, b, c, d in BENCH]
    out = ['<table class="bench"><thead><tr>' + "".join(f'<th>{esc(h)}</th>' for h in th) + '</tr></thead><tbody>']
    for r in rows:
        cells = [f'<td>{esc(r[0])}</td>']
        best = max(r[1:], key=lambda x: float(x.replace(",", "")))
        for c in r[1:]:
            cls = ' class="win"' if c == best else ""
            cells.append(f'<td{cls}>{esc(c)}</td>')
        out.append("<tr>" + "".join(cells) + "</tr>")
    out.append('</tbody></table>')
    return "".join(out)


def page(lang, t):
    pre = "" if lang == "ko" else "../"
    w = []
    w.append('<!doctype html>')
    w.append(f'<html lang="{lang}">')
    w.append('<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">')
    w.append(f'<title>{esc(t["title"])}</title>')
    w.append(f'<meta name="description" content="{esc(t["desc"])}">')
    w.append('<meta name="theme-color" content="#f4f2ee" media="(prefers-color-scheme: light)">')
    w.append('<meta name="theme-color" content="#12110f" media="(prefers-color-scheme: dark)">')
    w.append('<script>(function(){try{var s=localStorage.getItem("theme");if(s==="light"||s==="dark")document.documentElement.dataset.theme=s;}catch(e){}})();</script>')
    w.append(f'<link rel="stylesheet" href="{pre}styles.css">')
    for lg in ("ko", "en", "zh", "ja"):
        href = f"https://dogebi.github.io/qwen4-note/{'' if lg == 'ko' else lg + '/'}"
        w.append(f'<link rel="alternate" hreflang="{lg}" href="{href}">')
    w.append('<link rel="alternate" hreflang="x-default" href="https://dogebi.github.io/qwen4-note/">')
    w.append('</head><body>')

    langs = [("ko", "", "KO"), ("en", "en/", "EN"), ("zh", "zh/", "中文"), ("ja", "ja/", "日本語")]
    links = "".join(f'<a{" class=\'on\'" if lg == lang else ""} href="{pre}{href}">{lbl}</a>' for lg, href, lbl in langs)
    w.append(f'<div class="topbar"><div class="wrap"><span>{esc(t["kicker"])} / {DATE}</span>'
             f'<span class="right"><button class="themebtn" type="button" data-theme-toggle aria-label="Toggle dark mode"><span class="moon" aria-hidden="true"></span><span class="sun" aria-hidden="true"></span></button><span class="langs">{links}</span></span></div></div>')

    w.append('<header class="wrap"><div class="hero"><div>')
    w.append(f'<p class="kicker">{esc(t["kicker"])}</p>')
    w.append(f'<h1>{esc(t["h1a"])}<br>{esc(t["h1b"])}<br><em>{esc(t["h1e"])}</em></h1>')
    w.append(f'<p class="lede">{esc(t["lede"])}</p>')
    w.append('</div><dl class="hero-meta">')
    w.append(f'<dt>{esc(t["meta"]["src"])}</dt><dd>{CHANNEL}<br>「Qwen4-35B-A3B」</dd>')
    w.append(f'<dt>{esc(t["meta"]["pub"])}</dt><dd>2026.12.06 · 32:21</dd>')
    w.append(f'<dt>{esc(t["meta"]["sub"])}</dt><dd>{esc(t["subjects"])}</dd>')
    w.append('</dl></div></header>')

    w.append('<div class="wrap"><div class="shell"><aside class="toc">')
    w.append(f'<div class="toc-title">{esc(t["toc_title"])}</div>')
    for hid, label in t["toc"]:
        w.append(f'<a href="#{hid}">{esc(label)}</a>')
    w.append('</aside><main>')

    for key in SECTIONS:
        s = t[key]
        w.append(f'<section id="{key}"><h2><span class="num">{NUM[key]}</span>{esc(s["h"])}</h2>')
        w.append(f'<p>{esc(s["p"])}</p>')
        if key == "s1":
            w.append('<div class="kpis">')
            for v, k in s["k"]:
                w.append(f'<div class="kpi"><span class="v">{esc(v)}</span><span class="k">{esc(k)}</span></div>')
            w.append('</div>')
        if key == "s4":
            w.append(bench_table(s["th"]))
            w.append(f'<p class="small">{esc(s["cap"])}</p>')
        elif "tr" in s:
            w.append(table(s["tr"], s["th"]))
            if s.get("note"):
                w.append(f'<p class="small">{esc(s["note"])}</p>')
        if key == "s6":
            w.append(f'<h3>{esc(s["barh"])}</h3>')
            w.append(bars(DECODE, "tok/s", lang))
            w.append(f'<h3>{esc(s["barh2"])}</h3>')
            w.append(bars(PREFILL, "tok/s", lang))
        if "p2" in s:
            w.append(f'<p>{esc(s["p2"])}</p>')
        if "p3" in s:
            w.append(f'<p>{esc(s["p3"])}</p>')
        if "p4" in s:
            w.append(f'<p>{esc(s["p4"])}</p>')
        if key == "s6":
            w.append(f'<h3>{esc(s["agenth"])}</h3>')
            w.append(table(AGENT))
            w.append(f'<p class="small">{esc(s["note"])}</p>')
        if "note" in s and key not in ("s4", "s6") and "tr" not in s:
            w.append(f'<p class="small">{esc(s["note"])}</p>')
        w.append('</section>')

    s = t["script"]
    w.append(f'<section id="script"><h2><span class="num">11</span>{esc(s["h"])}</h2><p>{esc(s["p"])}</p>'
             f'<details class="script"><summary>{esc(t["open"])}</summary><div id="scriptBody"></div></details>'
             f'<p class="small">{esc(t["srcnote"])}</p>'
             f'<p class="small"><a href="https://youtu.be/{VIDEO}" target="_blank" rel="noopener">youtu.be/{VIDEO}</a></p></section>')

    w.append('</main></div></div>')
    w.append('<footer><div class="wrap">')
    w.append(f'<div>{esc(t["footer"][0])}<br>영상 해부 · 정리 dogebi</div><div>{esc(t["footer"][1])}<br>{DATE}</div>')
    w.append('</div></footer>')
    w.append(f'<script>window.LANG="{lang}";</script>')
    w.append(f'<script src="{pre}transcript.js"></script>')
    w.append(f'<script src="{pre}theme.js" defer></script>')
    w.append('<script>')
    w.append('const links=[...document.querySelectorAll("aside.toc a")];')
    w.append('const secs=links.map(a=>document.querySelector(a.getAttribute("href"))).filter(Boolean);')
    w.append('const obs=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)'
             'links.forEach(a=>a.classList.toggle("on",a.getAttribute("href")==="#"+e.target.id));}),'
             '{rootMargin:"-15% 0px -70% 0px"});')
    w.append('secs.forEach(s=>obs.observe(s));')
    w.append('const sb=document.getElementById("scriptBody");')
    w.append('if(sb&&window.TRANSCRIPT){const ps=window.TRANSCRIPT.slice(0,400);'
             'sb.innerHTML=ps.map(p=>"<p>"+p+"</p>").join("");}')
    w.append('</script></body></html>')
    return "\n".join(w) + "\n"


def transcript_paragraphs():
    raw = (ROOT / "src" / "subs.ko.vtt").read_text(encoding="utf-8")
    cues = []
    for b in raw.split("\n\n"):
        ls = [l for l in b.strip().split("\n") if l]
        if not ls or "-->" not in "".join(ls):
            continue
        tm = [l for l in ls if "-->" in l]
        txt = re.sub(r"<[^>]+>", "", " ".join(l for l in ls if "-->" not in l and not l.isdigit()))
        txt = re.sub(r"\s+", " ", txt).strip()
        if txt:
            cues.append(txt)
    merged = []
    for t in cues:
        if merged and merged[-1] in t:
            merged[-1] = t
        elif merged and t in merged[-1]:
            continue
        else:
            merged.append(t)
    paras, cur, n = [], [], 0
    for t in merged:
        cur.append(t.replace("[음악]", "").strip())
        n += len(t)
        if n >= 320 and t.endswith((".", "?", "!")):
            paras.append(" ".join(x for x in cur if x))
            cur, n = [], 0
    if cur:
        paras.append(" ".join(x for x in cur if x))
    return [p for p in paras if p]


def main():
    for lang, t in L.items():
        d = ROOT if lang == "ko" else ROOT / lang
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(page(lang, t), encoding="utf-8")
        print("wrote", d / "index.html")
    paras = transcript_paragraphs()
    (ROOT / "transcript.js").write_text(
        "window.TRANSCRIPT = " + json.dumps(paras, ensure_ascii=False, indent=0) + ";\n", encoding="utf-8")
    print("paras", len(paras))


if __name__ == "__main__":
    main()
