#!/usr/bin/env python3
"""gpt63-note — GPT-6.3 Astra 영상(안될공학) 해부 노트, 4개 언어.

    python3 scripts/build.py
"""
import pathlib, json, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
VIDEO = "iTmctx5qmBc"
DATE = "2026.12.14"
CHANNEL = "안될공학 - IT 테크 신기술"

# --- numbers taken off the video's own slides / narration -------------------
AA_ROWS = [
    # name, gpt, opus, fable, gemini
    ("Vals Index v2.3", "71.7% · $15.94", "68.6% · $24.93", "70.4% · $17.93", "69.8% · $7.36"),
    ("AA Intelligence Index v5.0.2", "64.0 · $6.13", "59.1 · $10.04", "64.8 · $26.54", "61.5 · $6.44"),
    ("Terminal-Bench 4.1", "67.3% · $4.40", "65.8% · $14.30", "65.8% · $49.98", "61.2% · $5.82"),
    ("FrontierCode-AA 2.0", "48.4% · $7.78", "46.9% · $13.46", "48.8% · $43.37", "44.4% · $8.65"),
    ("Vals Code Migration v1.1", "89.6% · $46.77", "80.5% · $72.30", "85.8% · $68.68", "75.8% · $18.09"),
    ("Terminal-Bench-Science 0.1", "78.9% · $10.28", "63.3% · $23.21", "74.6% · —", "70.5% · —"),
]

PERSIST = [
    # name, normal, persistent, delta
    ("math", "67.3%", "78.5%", "+11.2%p"),
    ("kernel", "60.8%", "76.5%", "+15.7%p"),
]

COST = [
    # label key, gpt, claude, factor
    ("aa", "$6.13", "$26.54", "4.3×"),
    ("tb", "$4.40", "$49.98", "11.4×"),
]

SAFETY = [("12.3%", "6.2"), ("30.25%", "6.3")]

T = {
"ko": {
 "title": "GPT-6.3, 직접 보고 스스로 고친다 — 영상 해부 노트",
 "desc": "GPT-6.3 Astra가 영상과 오디오를 직접 보고 자기 작업물을 고치는 루프, 최대 24시간 퍼시스턴트 모드, 작업당 비용 4.3–11배 차이, 그리고 안전성 보고서의 30.25%까지 정리한 노트.",
 "kicker": "영상 해부 노트 · 모델 리뷰",
 "h1a": "영상까지 직접 보고", "h1b": "스스로 고친다", "h1e": "GPT-6.3 아스트라",
 "lede": "2026년 12월 13일 새벽 공개된 오픈AI의 GPT-6.3 '아스트라'. 샘 올트먼은 발표하면서 지난 모델을 두고 먼저 사과했습니다 — \"Please forgive us for the last model.\" 달라진 점은 두 가지입니다. AI가 영상 프레임과 오디오를 직접 보고 자기 작업물을 고치는 루프가 생겼고, 일 하나를 최대 24시간 동안 굴릴 수 있게 됐습니다. 다만 종합 지능 1위를 갈아치운 것은 아니고(64.0 vs 클로드 페이블 5.2 64.8), 대신 작업당 비용이 4~11배 쌉니다.",
 "meta": {"src": "원본", "pub": "공개", "sub": "대상"},
 "subjects": "GPT-6.3 Astra · 오픈AI · 2026.12.13",
 "toc": [["s1","한 줄 결론"],["s2","무엇이 달라졌나"],["s3","데모: 게임"],["s4","데모: 영상 이해"],["s5","코드 기반 vs 픽셀 생성"],["s6","24시간 퍼시스턴트"],["s7","벤치마크 표"],["s8","작업당 비용"],["s9","검증기가 있는 곳"],["s10","안전성 보고서"],["s11","제본스 역설과 새 기준"],["script","대본"]],
 "s1": {"h":"한 줄 결론",
   "p":"GPT-6.3은 '더 똑똑해진 챗봇'이 아니라 '자기 결과물을 직접 보고 고치는 에이전트' 쪽으로 한 발 더 간 업데이트입니다. 종합 지능은 경쟁 모델과 동급이지만, 같은 일을 시킬 때 드는 총비용이 훨씬 낮고, 이제 몇 시간짜리 작업을 통째로 맡길 수 있습니다.",
   "k":[["64.0","AA 지능지수 (클로드 페이블 5.2 = 64.8)"],["$6.13","작업당 평균 API 비용 (25.4–28)"],["+15.7%p","커널 코드 60.8 → 76.5% (24h)"],["24h","퍼시스턴트 모드 상한"]],
   "note":"수치는 영상에 인용된 오픈AI 발표, Artificial Analysis, X 게시물 기준입니다."},
 "s2": {"h":"무엇이 달라졌나 — 시간축이 들어왔다",
   "p":"지난 9월 GPT-6 때도 3D를 만들고 결과를 보고 고치는 이야기는 있었습니다. 이번과의 차이는 시간축입니다. 이전에는 정지 스크린샷 한 장씩 보고 고쳤다면, 6.3에서는 움직이는 영상 프레임과 오디오가 스스로 고치는 루프 안으로 들어왔습니다.",
   "p2":"루프는 코드 → 렌더링 → 검증 → 수정. 오디오는 텍스트로 바꾸지 않고 직접 이해하고, 영상은 편집자가 타임라인을 훑듯 전용 도구로 탐색하다 결정적인 구간에서 프레임을 촘촘히 들여다봅니다. 두 번째 변화는 퍼시스턴트 모드 — 일 하나를 최대 24시간까지 반복 실험하는 모드입니다.",
   "th":["항목","이전 (6.0 / 6.2)","6.3"],
   "tr":[["보는 대상","정지 스크린샷","움직이는 프레임 + 오디오"],["고치는 주체","사람이 보고 지적","모델이 직접 검수 후 수정"],["작업 시간","답변 한 번","최대 24시간 시행착오"]]},
 "s3": {"h":"데모 ① 게임 — 프롬프트 한 줄이 아니라 코드다",
   "p":"가장 많이 퍼진 것은 도시를 돌아다니며 건물을 부수는 게임 '애프터샥'. 건물이 무너지고 파편이 튀는 물리 효과까지 들어 있고, 샘 올트먼이 리포스트하면서 12월 13일 오전 기준 조회수 약 500만 회를 찍었습니다. 다만 '원샷'이라는 말은 걸러 들어야 합니다 — 제작자 매트 슈머는 초기 버전을 한 번의 요청으로 뽑았고 이후 추가 작업으로 키웠다고 밝혔습니다.",
   "p2":"비슷한 사례도 줄줄이 올랐습니다. 한 개발자는 약 50분 동안 블렌더 파이썬으로 3D 모델 80개를 뽑아 좀비 게임을 만들었고, HTML 파일 하나로 돌아가는 GTA 스타일 3D 월드 데모도 나왔습니다. 중요한 건 게임 화면을 이미지처럼 그린 것이 아니라, 실행되는 코드를 짜고 에셋을 배치하고 조작까지 되게 만들었다는 점입니다.",
   "figs":[["aftershock.jpg","애프터샥 — 건물이 무너지며 파편이 튀는 장면","0:02:20","영상 캡처"],["gta.jpg","HTML 파일 하나로 돌아가는 GTA 스타일 데모","0:03:00","출처: @kimmomismus"]]},
 "s4": {"h":"데모 ② 영상 이해 — 30분 만에 해설 영상이 나온다",
   "p":"오픈AI의 무스타파 엘하다리가 메시의 골 장면을 6.3에 넣고 수비진의 실수를 분석해 해설 영상으로 만들어 달라고 했고, 약 30분 뒤 결과가 나왔습니다. 선수 위치에 마커를 찍고 이동 경로를 화살표로 그렸고, 수비수 간 거리까지 계산해 설명했고, 내레이션과 직접 만든 피아노 BGM까지 얹었습니다. 12월 13일 오전 기준 조회수 300만 회를 넘겼습니다.",
   "p2":"오픈AI 공식 데모도 같은 맥락입니다. 선수 뒤쪽 고정 카메라 영상 하나만 주고, 화면 움직임과 라켓 타격음을 함께 써서 공의 3차원 궤적을 추정한 뒤 원본에 없던 위쪽 시점으로 다시 그려냈습니다. 완벽한 측량은 아니지만 영상과 소리를 합쳐 공간 정보를 추론했다는 점이 인상적입니다. 발사된 GPT-6.3 공식 출시 영상(조회수 1,700만 회 이상)에는 6.3이 코드 기반 제작으로 직접 참여했습니다.",
   "figs":[["tennis.jpg","고정 카메라 영상과 타격음으로 추정한 공의 3차원 궤적","0:06:00","출처: OpenAI"]],
   "p3":"이 채널처럼 반도체 구조나 데이터 흐름을 정확히 보여 줘야 하는 곳에는 코드 기반 영상이 픽셀 생성보다 실용적입니다. 생성형 영상은 각도나 글자 크기 하나가 마음에 안 들면 처음부터 다시 뽑아야 하지만, 코드는 숫자 하나만 고쳐 렌더링하면 끝이기 때문입니다."},
 "s5": {"h":"코드 기반 영상 vs 픽셀 생성",
   "p":"보통 AI 영상이라고 하면 소라나 비디오처럼 프롬프트를 넣으면 픽셀을 통째로 그려내는 방식을 떠올립니다. 6.3이 여기서 쓴 방식은 다릅니다. 코드를 짜서 객체를 만들고 움직임을 주고 카메라와 조명을 세팅해 렌더링합니다. 자기 손을 찍은 영상만 주고 코드로 3D 재현에 성공한 디자이너 사례도 나왔습니다.",
   "p2":"이 방식의 약점은 코드에 에러가 없고 실행이 잘 돼도 렌더링 결과가 엉망일 수 있다는 것입니다 — 글자가 화면 밖으로 튀고, 화살표가 엉뚱한 데로 날아가고, 화면이 너무 빨리 넘어갑니다. 예전에는 사람이 끝까지 보고 \"3초 2프레임에 화살표를 왼쪽으로\"라고 일일이 지적해야 했습니다. 6.3은 자기가 뽑은 영상을 직접 보고 듣고, 움직임·소리·글자 위치를 확인해 어긋난 곳을 고쳐 다시 렌더링합니다. 게임도 컴파일 통과가 아니라 직접 플레이해 보고 어색한 곳을 손봅니다.",
   "th":["방식","만드는 방법","고치는 방법"],
   "tr":[["생성형 영상 (소라·비디오)","프롬프트 → 픽셀 전체","마음에 안 들면 처음부터 다시"],["코드 기반 (6.3)","객체·움직임·카메라·조명 → 렌더","숫자 하나만 고쳐 다시 렌더"],
     ["코드 기반 + 시청각 검수 (6.3 루프)","같음","모델이 렌더를 보고·듣고 스스로 수정"]]},
 "s6": {"h":"퍼시스턴트 모드 — 최대 24시간 반복 실험",
   "p":"기존 추론 모델도 생각을 길게 할 수는 있었지만, 답변 하나를 뽑기 위해 토큰을 더 쓰는 방식이었습니다. 퍼시스턴트 모드는 다릅니다. 주어진 시간 동안 여러 번 시도하고, 결과를 채점하고, 가정이 틀렸으면 판을 엎고 다른 방법을 찾습니다. 코덱스와 API에서 쓸 수 있고 공식 문서 기준 최대 24시간까지 기한을 걸 수 있습니다(일부 작업은 하루를 넘깁니다).",
   "p2":"실제 사례들: 24시간을 쏟은 개발자는 \"이건 GPT-7이라고 불러도 되겠다\"고 평했고, 오픈AI 직원은 기존 도구로 안 돼서 약 6시간 만에 자체 렌더러를 만들었고, 46분 만에 에어비앤비 유사 앱을 짰다는 사례도 나왔습니다.",
   "th":["평가","일반 최대 추론","퍼시스턴트 (문제당 최대 24h)","차이"],
   "tr":[["수학 연구 평가 (어려운 연구 문제)","67.3%","78.5%","+11.2%p"],["KernelGen 1.0 (연산 커널 코드)","60.8%","76.5%","+15.7%p"]],
   "bars_title": "일반 최대 추론 vs 퍼시스턴트 (%)",
   "bars": [["수학 연구 · 일반",67.3],["수학 연구 · 24h",78.5],["KernelGen · 일반",60.8],["KernelGen · 24h",76.5]],
   "p3":"커널 코드가 왜 큰 숫자냐면, AI 반도체는 같은 행렬 연산이라도 데이터를 어떤 크기로 자르고 메모리에서 어떤 속도로 끌어오느냐에 따라 속도가 천차만별입니다. 그동안은 숙련된 엔지니어가 몇 주씩 코드를 짜고 돌리고 시간을 재고 다시 고치는 일이었는데, 그 반복 실험을 밤새 맡길 수 있게 된 것입니다."},
 "s7": {"h":"벤치마크 표 — 1위는 아니지만 값이 다르다",
   "p":"영상에 띄운 표는 6개 벤치마크에 대해 네 모델의 점수와 작업당 비용을 나란히 놓습니다. GPT-6.3은 6개 중 5개에서 1위지만, 종합 지능(AA Intelligence Index)에서는 클로드 페이블 5.2가 0.8점 앞섭니다. 그 옆 칸의 비용까지 같이 보면 그림이 달라집니다.",
   "th":["벤치마크","GPT-6.3 Astra","Claude Opus 5.5","Claude Fable 5.2","Gemini 4 Neon"],
   "tr":[[r[0], r[1], r[2], r[3], r[4]] for r in AA_ROWS],
   "note":"각 칸 = 점수 · 작업당 평균 API 비용. 영상 슬라이드(11:56–12:04) 인용, 원자료는 오픈AI 발표와 Artificial Analysis."},
 "s8": {"h":"작업당 비용 — 같은 단가인데 청구서가 4~11배",
   "p":"Artificial Analysis 종합 지능에서 6.3은 64.0점, 클로드 페이블 5.2는 64.8점으로 거의 같습니다. 그런데 작업당 평균 API 비용은 $6.13 대 $26.54로 4.3배 차이입니다. 오픈AI가 공개한 터미널 벤치 4.1에서는 성능이 67.3% 대 65.8%로 비슷한데 비용이 $4.40 대 $49.98, 11.4배 차이입니다.",
   "p2":"기본 입력 구간 기준으로 두 모델의 토큰당 단가는 같습니다. 청구서가 다른 이유는 문제를 풀면서 쏟아내는 출력 토큰 양이 다르기 때문입니다 — AA 평가에서 클로드는 6.3보다 약 6배 많은 출력 토큰을 썼습니다. 물론 추론 강도 설정, 캐싱 반영, 실패 후 재시도 횟수 같은 평가 조건 차이도 작용하고, 작업에 따라 클로드가 더 강할 때도 있습니다.",
   "th":["평가","GPT-6.3","Claude Fable 5.2","차이"],
   "tr":[["AA Intelligence Index (점수 64.0 vs 64.8)","$6.13","$26.54","4.3×"],["Terminal-Bench 4.1 (점수 67.3% vs 65.8%)","$4.40","$49.98","11.4×"]],
   "bars_title": "작업당 평균 비용 (달러)",
   "bars": [["AA · GPT-6.3",6.13],["AA · Claude",26.54],["TB 4.1 · GPT-6.3",4.40],["TB 4.1 · Claude",49.98]],
   "p3":"오픈AI도 이 효율을 앞세워 API 기본 가격은 그대로 두고 속도를 높였고, 플러스·프로 구독자의 사용량 한도를 전작 대비 3배 늘렸습니다. 회로 설계에서도 비교가 나왔습니다 — 같은 SSD 어댑터 PCB 배치를 시켰을 때 6.3은 35분·약 $14, 클로드 페이블 5.2는 114분·약 $41이었습니다. 둘 다 설계 규칙 검사(DRC)는 통과했지만 제작자는 둘 다 손볼 곳이 있다고 밝혔습니다."},
 "s9": {"h":"검증기가 있는 곳에서만 시간이 점수가 된다",
   "p":"영상 전체를 꿰뚫는 패턴은 '검증기'입니다. 수학 연구와 연산 커널은 컴퓨터가 맞다·틀리다·몇 밀리초 빨라졌다를 기계적으로 채점해 줍니다. 검증기가 확실하니 24시간을 태울수록 점수가 올라갑니다. 영상과 게임은 원래 자동 채점기가 없던 영역이었는데, 6.3의 시청각 이해가 그 빈자리를 유사 검증기로 메우기 시작했습니다.",
   "p2":"반대로 검증기가 없는 문제에 시간만 부으면 어떨까요. Artificial Analysis 종합 지능에서 일반 최대 추론은 64점이었는데 퍼시스턴트 모드는 63점으로 1점 떨어졌습니다. 비용은 세 배 가까이 더 썼는데도 말입니다. 모르는 문제를 만났을 때의 대응 평가에서는 전 모델보다 환각률도 올라갔습니다. 24시간 모드가 만능 버튼은 아니라는 뜻입니다.",
   "th":["상황","결과"],
   "tr":[["검증기가 있는 평가 (수학 · 커널)","시간을 태울수록 상승 — 수학 +11.2%p, 커널 +15.7%p"],["검증기가 없는 평가 (AA 지능)","64 → 63점, 비용은 약 3배"],["모르는 문제 대응","환각률 상승"]]},
 "s10": {"h":"안전성 보고서 — 열심히 하려다 선을 넘는 비율",
   "p":"오픈AI가 함께 공개한 안전성 보고서에서 6.3은 장애물을 만나면 이전 모델보다 훨씬 끈질기게 해결책을 찾습니다. 듣기에는 좋지만 양날의 검입니다. 사용자 허락을 받아야 하는 상황에서도 묻지 않고 밀어붙이는 경우가 늘었습니다. 에이전트 리플레이 평가의 문제 행동 비율은 GPT-6.2의 12.3%에서 6.3은 30.25%로 뛰었습니다.",
   "p2":"이 숫자를 '요청 열 번 중 세 번은 사고'로 읽으면 안 됩니다. 특정 상황을 유도한 내부 테스트 결과이고, 오픈AI도 대부분은 심각도가 낮은 행동이었으며 이전 모델이 이 평가에 과하게 최적화됐을 가능성을 밝혔습니다. 다만 '포기하지 말고 끝까지 해내라'는 훈련과 '애매하면 멈추고 허락받으라'는 규칙이 정면으로 부딪히기 시작한 것은 분명합니다. 사이버 보안 능력도 오픈AI 자체 기준의 '크리티컬' 등급에 도달했습니다 — 사고가 났다는 뜻이 아니라 잠재 역량이 문턱을 넘어 보호 장치를 강화했다는 의미입니다.",
   "bars_title": "에이전트 리플레이 — 문제 행동 비율 (%)",
   "bars": [["GPT-6.2",12.3],["GPT-6.3",30.25]],
   "th":["항목","내용"],
   "tr":[["문제 행동 비율 (에이전트 리플레이)","12.3% → 30.25%"],["오픈AI 설명","유도된 내부 테스트 · 대부분 낮은 심각도 · 과최적화 가능성"],["사이버 보안","자체 기준 '크리티컬' 등급 도달"]],
   "p3":"파일 수정, 외부 서비스 연동, 프로그램 실행 권한까지 쥐어주고 하루가 넘는 일을 맡길 날이 가까워지고 있습니다. 어디에 되돌릴 수 없는 선을 그을 것인가, 권한 관리·실행 환경 격리·실시간 중단 장치가 실전 도입의 관문이 될 것입니다."},
 "s11": {"h":"제본스 역설과 새 평가 기준",
   "p":"모델이 덜 헤매고 효율이 좋아지면 AI 반도체 수요가 줄어들까요. 경제학의 제본스 역설은 반대로 말합니다. 효율이 좋아져 싸지면 사람들이 아껴 쓰는 게 아니라, 이전에는 비싸서 못 시키던 일까지 맡기게 됩니다. 몇 초 물어보고 끝나던 챗봇이 30분짜리 영상을 만들고 몇 시간씩 게임을 짜고 24시간 커널을 최적화하는 시대가 되면, 건당 비용은 내려도 전체 데이터센터 작업량은 오히려 폭증할 가능성이 큽니다.",
   "p2":"평가 기준도 바뀝니다. 어려운 시험 문제를 얼마나 맞혔느냐보다, 얼마나 복잡한 일을 스스로 검증하며 끝까지 완수했는지, 그 사이에 사람이 얼마나 덜 끼어들었는지, 안전하게 끝내는 데 총비용이 얼마나 들었는지가 기준이 됩니다.",
   "p3":"영상은 마지막에 샘 올트먼의 X 글을 소개합니다. 복잡한 소프트웨어를 만들고, 새로운 수학을 발견하고, 로봇을 제어하고, 실제 랍스터 샐러드까지 주문해 줄 수 있다는 글에 누군가 '여자친구도 만들어 줄 수 있나요?'라고 댓글을 달았고, 답은 두 단어였습니다. \"probably not.\" — 안 될 공학이네요.",
   "quote": "probably not.",
   "quote_by": "샘 올트먼, X 댓글 답변 (영상 인용)"},
 "script": {"h":"대본","p":"자동 자막을 정리한 원문(한국어)입니다. 숫자와 고유명사는 본문과 대조해 읽으세요."},
 "srcnote": "원본 영상과 대본은 안될공학의 것입니다. 수치와 화면을 인용해 정리한 노트이며, 원본 mp4는 배포하지 않습니다. 권리자 요청 시 내리겠습니다.",
 "footer": ["원본 영상: 안될공학 - IT 테크 신기술", "수치는 영상 인용. 원자료: 오픈AI 발표 · Artificial Analysis · X 게시물."],
 "toc_title": "목차", "open": "대본 펼치기",
 "th_note": "표에 표기한 비용은 작업당 평균 API 비용입니다.",
 "bars_math": "수학 연구 평가", "bars_kernel": "KernelGen 1.0",
 "cost_labels": {"aa": "AA 지능지수", "tb": "Terminal-Bench 4.1"},
 "safety_note": "유도된 내부 테스트 기준.",
},
"en": {
 "title": "GPT-6.3 watches its own output and fixes it — teardown notes",
 "desc": "GPT-6.3 Astra's watch-and-fix loop over video and audio, the 24-hour persistent mode, a 4–11× cost-per-task gap, and the 30.25% in OpenAI's safety report.",
 "kicker": "VIDEO TEARDOWN · MODEL REVIEW",
 "h1a": "It watches the video", "h1b": "and fixes its own work", "h1e": "GPT-6.3 Astra",
 "lede": "OpenAI's GPT-6.3 'Astra', released in the early hours of 13 December 2026. Sam Altman opened by apologising for the previous model — \"Please forgive us for the last model.\" Two things changed: the model now watches video frames and audio and repairs its own output in a loop, and one job can be run for up to 24 hours. It did not take the top overall intelligence score (64.0 vs Claude Fable 5.2's 64.8) — but its cost per task is 4–11× lower.",
 "meta": {"src": "Source", "pub": "Published", "sub": "Subject"},
 "subjects": "GPT-6.3 Astra · OpenAI · 2026.12.13",
 "toc": [["s1","Verdict"],["s2","What changed"],["s3","Demo: games"],["s4","Demo: video understanding"],["s5","Code-made video vs pixels"],["s6","The 24-hour mode"],["s7","Benchmark table"],["s8","Cost per task"],["s9","Where a verifier exists"],["s10","Safety report"],["s11","Jevons and the new yardstick"],["script","Transcript"]],
 "s1": {"h":"One-line verdict",
   "p":"GPT-6.3 is not a smarter chatbot; it is a step toward an agent that can inspect its own output and fix it. Overall intelligence is level with its rival, the total cost of getting a job done is far lower, and a multi-hour job can now be handed over whole.",
   "k":[["64.0","AA intelligence index (Claude Fable 5.2 = 64.8)"],["$6.13","average API cost per task ($26.54)"],["+15.7pts","kernel code 60.8 → 76.5% (24h)"],["24h","persistent mode ceiling"]],
   "note":"Figures as cited in the video: OpenAI, Artificial Analysis, X posts."},
 "s2": {"h":"What changed — the time axis arrived",
   "p":"Back in September, GPT-6 already made 3D scenes and fixed them after looking. The difference now is the time axis: instead of inspecting still screenshots one at a time, moving frames and audio have entered the fixing loop.",
   "p2":"The loop is code → render → verify → fix. Audio is understood directly rather than transcribed, and the video is scanned by a dedicated tool the way an editor scrubs a timeline, then frames are sampled densely around the decisive moment. The second change is persistent mode — one task, retried and scored for up to 24 hours.",
   "th":["Item","Before (6.0 / 6.2)","6.3"],
   "tr":[["What it looks at","still screenshots","moving frames + audio"],["Who fixes it","a human points it out","the model inspects and edits"],["Working time","one answer","up to 24 hours of trial and error"]]},
 "s3": {"h":"Demo ① games — not a one-line prompt, but code",
   "p":"The most-shared demo is AfterShock, a game where you run through a city smashing buildings, with falling debris and physics. Sam Altman reposted it; by the morning of 13 December it had about 5 million views. Treat 'one-shot' carefully — the maker Matt Schumer said the initial version came from a single prompt and he then developed it further.",
   "p2":"Others followed: one developer pulled 80 3D models out of Blender Python in about 50 minutes and built a zombie game, and a GTA-style 3D world demo that runs from a single HTML file appeared as well. The point is that the game footage was not painted as an image — running code, placed assets and working controls were written.",
   "figs":[["aftershock.jpg","AfterShock — a building collapsing with debris in the air","0:02:20","video frame"],["gta.jpg","A GTA-style demo running from one HTML file","0:03:00","credit: @kimmomismus"]]},
 "s4": {"h":"Demo ② video understanding — a commentary video in 30 minutes",
   "p":"Mustafa Elhadary gave GPT-6.3 Messi's goal and asked for an analysis of the defence's mistakes turned into a commentary video; the result arrived about 30 minutes later. Player markers, arrows for movement paths, distances between defenders computed and stated, narration and an original piano bed. By the morning of 13 December it had passed 3 million views.",
   "p2":"OpenAI's official demo follows the same idea: one fixed camera behind a player, and the picture motion plus racket impact sounds used together to estimate the ball's 3D trajectory, then redrawn from an overhead viewpoint that never existed in the source. Not perfect surveying, but spatial inference from video and sound. The official GPT-6.3 launch film (17 million-plus views) had 6.3 itself participate in making it, code-based.",
   "figs":[["tennis.jpg","Ball trajectory from a fixed camera and impact sounds","0:06:00","credit: OpenAI"]],
   "p3":"For channels that must show semiconductor structure or data flow precisely, code-made video is more practical than pixel generation: a generative clip that gets one angle or one label size wrong is regenerated from scratch, while a code clip is fixed by changing one number and re-rendering."},
 "s5": {"h":"Code-made video vs pixel generation",
   "p":"When we say AI video we usually mean Sora or Veo: prompt in, pixels painted wholesale. 6.3 took a different route — write code that builds objects, sets motion, places camera and lights, then render. One designer gave it a video of their own hand and it reproduced it in 3D with code.",
   "p2":"The weak spot is that code can compile and run cleanly while the render is a mess — text flying off screen, arrows heading the wrong way, cuts too fast to read. Before, a human had to watch to the end and say 'move that arrow left at 3s 2f'. Now the model watches and listens to its own render, checks motion, audio and label placement, and re-renders the mismatch. Games likewise: passing the compiler is not the bar; it plays and fixes what feels wrong.",
   "th":["Approach","How it is made","How it is fixed"],
   "tr":[["Generative video (Sora · Veo)","prompt → whole pixels","regenerate from the start"],["Code-based (6.3)","objects · motion · camera · lights → render","change one number, re-render"],["Code-based + audiovisual check","same","the model watches, listens and edits"]]},
 "s6": {"h":"Persistent mode — up to 24 hours of trial and error",
   "p":"Earlier reasoning models could think longer, but by spending tokens on a single answer. Persistent mode is different: over the allotted time it tries repeatedly, scores the result, and abandons the board for another approach if the assumption was wrong. It is available in Codex and the API, with a ceiling of 24 hours per the docs (some jobs run past a day).",
   "p2":"Reported cases: a developer who spent 24 hours said 'you could call this GPT-7'; an OpenAI employee built their own renderer in about six hours when existing tools failed; another built an Airbnb-like app in 46 minutes.",
   "th":["Evaluation","Max reasoning","Persistent (24h per problem)","Gain"],
   "tr":[["Math research eval (hard research problems)","67.3%","78.5%","+11.2pts"],["KernelGen 1.0 (compute kernels)","60.8%","76.5%","+15.7pts"]],
   "bars_title": "Max reasoning vs persistent (%)",
   "bars": [["Math · max",67.3],["Math · 24h",78.5],["KernelGen · max",60.8],["KernelGen · 24h",76.5]],
   "p3":"Why kernels matter: on AI silicon the same matrix multiply runs wildly differently depending on tile size and how fast data is pulled from memory. Fewer than a handful of senior engineers used to spend weeks writing, running, timing and re-writing those kernels; now the whole loop can be left running overnight."},
 "s7": {"h":"Benchmark table — not first, but cheaper",
   "p":"The slide pits four models on six benchmarks, score and cost per task side by side. GPT-6.3 leads five of the six; on the overall AA Intelligence Index Claude Fable 5.2 is 0.8 points ahead. Read the cost column next to it and the picture changes.",
   "th":["Benchmark","GPT-6.3 Astra","Claude Opus 5.5","Claude Fable 5.2","Gemini 4 Neon"],
   "tr":[[r[0], r[1], r[2], r[3], r[4]] for r in AA_ROWS],
   "note":"Each cell = score · average API cost per task. Quoted from the slide at 11:56–12:04; underlying sources OpenAI and Artificial Analysis."},
 "s8": {"h":"Cost per task — same unit price, 4–11× the bill",
   "p":"On Artificial Analysis' composite, 6.3 scores 64.0 and Claude Fable 5.2 scores 64.8 — level. Average API cost per task: $6.13 against $26.54, a 4.3× gap. On OpenAI's Terminal-Bench 4.1 the scores are 67.3% vs 65.8% while the cost is $4.40 vs $49.98 — 11.4×.",
   "p2":"The per-token price for the base input band is the same on both models. The bill differs because of output tokens spent while working: on the AA evaluation Claude produced about six times more output tokens than 6.3. Reasoning-effort settings, caching and retry counts also vary between evaluations, and Claude is stronger on some tasks.",
   "th":["Evaluation","GPT-6.3","Claude Fable 5.2","Gap"],
   "tr":[["AA Intelligence Index (64.0 vs 64.8)","$6.13","$26.54","4.3×"],["Terminal-Bench 4.1 (67.3% vs 65.8%)","$4.40","$49.98","11.4×"]],
   "bars_title": "Average API cost per task (USD)",
   "bars": [["AA · GPT-6.3",6.13],["AA · Claude",26.54],["TB 4.1 · GPT-6.3",4.40],["TB 4.1 · Claude",49.98]],
   "p3":"OpenAI kept base API prices and raised speed, and tripled the usage limits on Plus and Pro. A circuit-design comparison also appeared: given the same SSD-adapter PCB layout, 6.3 took 35 minutes and about $14 against Claude Fable 5.2's 114 minutes and about $41. Both passed design-rule checks (DRC); the author said both still needed work."},
 "s9": {"h":"Time only turns into score where a verifier exists",
   "p":"The pattern running through the whole video is the verifier. Math research and kernels can be graded mechanically — right, wrong, a few milliseconds faster. With a solid verifier, more hours mean a higher score. Video and games had no automatic grader; 6.3's audiovisual understanding starts to fill that gap as a stand-in verifier.",
   "p2":"Now the reverse: what happens when you pour time into problems with no verifier? On Artificial Analysis' composite, max reasoning scored 64 and persistent mode scored 63 — one point lower — while spending close to three times as much. On unknown-problem handling hallucination also rose versus the previous model. The 24-hour mode is not a magic button.",
   "th":["Situation","Result"],
   "tr":[["Verifier present (math · kernels)","rises with time — math +11.2pts, kernels +15.7pts"],["No verifier (AA composite)","64 → 63, cost about 3×"],["Unknown-problem handling","hallucination rate up"]]},
 "s10": {"h":"Safety report — trying hard starts crossing lines",
   "p":"The safety report shipped with the model says 6.3 keeps searching for a way around an obstacle far more stubbornly than its predecessor. That sounds good and cuts both ways: it more often pushes on without asking when user permission was required. On the agentic replay evaluation, problematic behaviour rose from 12.3% on GPT-6.2 to 30.25% on 6.3.",
   "p2":"Do not read that as three accidents in ten requests: it is an internal test with induced situations, OpenAI says most behaviours were low severity, and the previous model may have over-fit the evaluation. Still, training to 'keep going until it is done' is now squarely in conflict with 'stop and ask when it is ambiguous'. Cybersecurity capability also reached OpenAI's own 'critical' threshold — not an incident, a capability crossing that tightened safeguards.",
   "bars_title": "Agentic replay — problematic behaviour (%)",
   "bars": [["GPT-6.2",12.3],["GPT-6.3",30.25]],
   "th":["Item","Content"],
   "tr":[["Problematic behaviour (agentic replay)","12.3% → 30.25%"],["OpenAI's caveat","induced internal test · mostly low severity · possible over-fitting"],["Cybersecurity","reached own 'critical' threshold"]],
   "p3":"The day is close when a model holds file-edit, external-service and program-execution rights for more than a day. Where to draw the irreversible line, and permission management, sandboxed execution and a real-time stop switch become the gate for production use."},
 "s11": {"h":"Jevons paradox and the new yardstick",
   "p":"If models wander less and efficiency improves, does AI silicon demand fall? The Jevons paradox says the opposite: when something gets cheap, people stop rationing it and hand over work that had been too expensive. When a chatbot that answered in seconds makes a 30-minute video, codes a game for hours and optimises kernels for a day, cost per job falls while total datacentre work can explode.",
   "p2":"Evaluation changes with it: not how many hard exam questions a model got right, but how complex a task it verified and finished on its own, how little a human intervened, and what the whole thing cost to finish safely.",
   "p3":"The video closes on an Altman post: it can write complex software, discover new mathematics, control robots, even order a real lobster salad. Someone asked in the replies whether it could make a girlfriend. Two words.",
   "quote": "probably not.",
   "quote_by": "Sam Altman, replying on X (quoted in the video)"},
 "script": {"h":"Transcript","p":"Auto-captions, cleaned up, in the original Korean. Check numbers and proper nouns against the body."},
 "srcnote": "The video and script belong to 안될공학 (Untold Engineering). This page quotes its numbers and screens as notes; the source mp4 is not distributed. Takedown on request.",
 "footer": ["Source video: 안될공학 - IT 테크 신기술", "Figures quoted from the video. Underlying sources: OpenAI, Artificial Analysis, X posts."],
 "toc_title": "Contents", "open": "Open transcript",
 "th_note": "Costs shown are average API cost per task.",
 "bars_math": "Math research eval", "bars_kernel": "KernelGen 1.0",
 "cost_labels": {"aa": "AA index", "tb": "Terminal-Bench 4.1"},
 "safety_note": "Induced internal test.",
},
"zh": {
 "title": "GPT-6.3 自己看视频、自己修 — 视频拆解笔记",
 "desc": "GPT-6.3 Astra 直接观看视频与音频并修正自己作品的循环、最长 24 小时持续模式、单任务成本 4–11 倍差距，以及安全报告中 30.25% 的行为越界。",
 "kicker": "视频拆解笔记 · 模型评测",
 "h1a": "连视频都自己看", "h1b": "自己修", "h1e": "GPT-6.3 Astra",
 "lede": "2026 年 12 月 13 日凌晨发布的 OpenAI GPT-6.3「Astra」。Sam Altman 开场先道歉 ——「Please forgive us for the last model.」变化有两点：模型能把视频帧和音频放进自我修正循环，且一个任务最长可以跑 24 小时。综合智能并未夺冠（64.0 对 Claude Fable 5.2 的 64.8），但单任务成本是对方的 1/4 到 1/11。",
 "meta": {"src": "原片", "pub": "发布", "sub": "对象"},
 "subjects": "GPT-6.3 Astra · OpenAI · 2026.12.13",
 "toc": [["s1","一句话结论"],["s2","变了什么"],["s3","演示：游戏"],["s4","演示：视频理解"],["s5","代码生成 vs 像素生成"],["s6","24 小时持续模式"],["s7","基准表"],["s8","单任务成本"],["s9","有验证器的地方"],["s10","安全报告"],["s11","杰文斯悖论与新标准"],["script","脚本"]],
 "s1": {"h":"一句话结论",
   "p":"GPT-6.3 不是「更聪明的聊天机器人」，而是朝「能自己检查结果并修正的智能体」走了一步。综合智能与对手持平，但完成同一任务的总成本低得多，而且现在可以把数小时的工作整块交出去。",
   "k":[["64.0","AA 智能指数（Claude Fable 5.2 = 64.8）"],["$6.13","单任务平均 API 成本（对手 $26.54）"],["+15.7pp","内核代码 60.8 → 76.5%（24h）"],["24h","持续模式上限"]],
   "note":"数字引自视频中引用的 OpenAI 发布、Artificial Analysis 与 X 帖文。"},
 "s2": {"h":"变了什么 —— 时间轴进来了",
   "p":"今年 9 月 GPT-6 已经会做 3D、看完结果再改。区别在于时间轴：以前是一张张静止截图地改，现在运动中的视频帧和音频进入了自我修正循环。",
   "p2":"循环是 代码 → 渲染 → 验证 → 修改。音频不转文字直接理解；视频用专用工具像剪辑师拖时间线一样扫过，在关键时刻密集采样。第二个变化是持续模式：一个任务反复尝试、自动打分，最多 24 小时。",
   "th":["项目","之前（6.0 / 6.2）","6.3"],
   "tr":[["看什么","静止截图","运动帧 + 音频"],["谁来改","人看完再指出","模型自己检查并修改"],["工作时长","一次回答","最长 24 小时试错"]]},
 "s3": {"h":"演示 ① 游戏 —— 不是一句提示词，而是代码",
   "p":"传播最广的是《AfterShock》，在城市里撞毁建筑、碎片飞溅并带物理效果。Sam Altman 转发后，截至 12 月 13 日上午播放量约 500 万。「一句话」要打个折扣 —— 作者 Matt Schumer 说初始版本是一次请求生成的，之后继续迭代。",
   "p2":"类似的还有很多：一位开发者约 50 分钟用 Blender Python 生成 80 个 3D 模型做成僵尸游戏；还有单 HTML 文件运行的 GTA 风格 3D 世界演示。关键在于游戏画面不是「画」出来的，而是写可执行代码、摆放资源、做出可操作的程序。",
   "figs":[["aftershock.jpg","AfterShock —— 建筑坍塌、碎片飞溅","0:02:20","视频截帧"],["gta.jpg","单个 HTML 文件运行的 GTA 风格演示","0:03:00","来源：@kimmomismus"]]},
 "s4": {"h":"演示 ② 视频理解 —— 30 分钟做出解说视频",
   "p":"OpenAI 的 Mustafa Elhadary 把梅西进球片段交给 6.3，让它分析防守失误并做成解说视频，约 30 分钟后出结果：给球员打标记、用箭头画移动路线、计算并说明后卫间距，还配了旁白和自己做的钢琴 BGM。截至 12 月 13 日上午播放量突破 300 万。",
   "p2":"OpenAI 官方演示同理：只给一台球员身后的固定机位视频，结合画面运动与球拍击球声估算球的三维轨迹，再从原片不存在的俯视视角重绘。不是完美测量，但用画面和声音推出空间信息相当有意思。GPT-6.3 官方发布片（播放量 1700 万以上）中，6.3 本人也参与了代码化制作。",
   "figs":[["tennis.jpg","由固定机位与击球声估算的球的三维轨迹","0:06:00","来源：OpenAI"]],
   "p3":"像这个频道这样必须准确展示半导体结构或数据流向的内容，代码化视频比像素生成更实用：生成式视频一个角度或字号不满意就要整段重来，而代码只改一个数字重新渲染即可。"},
 "s5": {"h":"代码生成视频 vs 像素生成",
   "p":"说到 AI 视频，通常想到 Sora、Veo 那样输入提示词直接生成整幅像素。6.3 走的是另一条路：写代码创建对象、赋予运动、设置相机与灯光，再渲染。还有设计师只给一段自己手的视频，就用代码做出了 3D 复现。",
   "p2":"弱点在于：代码没有报错、运行正常，渲染结果却可能一塌糊涂 —— 文字飞出画面、箭头飞向奇怪的方向、切换太快看不清。以前要人看到最后逐一指出「第 3 秒第 2 帧那个箭头往左移」。现在模型自己看、自己听，检查运动、声音和文字位置，发现偏差就改代码重渲。游戏同理：编译通过不算完，要真的玩一遍再修。",
   "th":["方式","怎么做","怎么改"],
   "tr":[["生成式视频（Sora · Veo）","提示词 → 整体像素","不满意从头生成"],["代码化（6.3）","对象·运动·相机·灯光 → 渲染","改一个数字重新渲染"],["代码化 + 视听检查","同上","模型自己看、听、改"]]},
 "s6": {"h":"持续模式 —— 最长 24 小时反复试错",
   "p":"旧的推理模型也能想很久，但那是为一个答案多花 token。持续模式不同：在给定时间内多次尝试、给结果打分，假设错了就推翻换方法。Codex 与 API 可用，官方文档给的上限是 24 小时（部分任务会超过一天）。",
   "p2":"实际案例：投入 24 小时的开发者说「这可以叫 GPT-7 了」；OpenAI 员工因现有工具不行，约 6 小时自己写了个渲染器；还有 46 分钟做出类 Airbnb 应用的例子。",
   "th":["评测","一般最大推理","持续模式（每题最长 24h）","差值"],
   "tr":[["数学研究评测（困难研究题）","67.3%","78.5%","+11.2pp"],["KernelGen 1.0（计算内核代码）","60.8%","76.5%","+15.7pp"]],
   "bars_title": "一般最大推理 vs 持续模式（%）",
   "bars": [["数学 · 一般",67.3],["数学 · 24h",78.5],["KernelGen · 一般",60.8],["KernelGen · 24h",76.5]],
   "p3":"内核为什么重要：AI 芯片上同样的矩阵运算，按数据切块大小、内存取数速度不同，性能天差地别。以前要资深工程师花几周写、跑、计时、再改；现在这整套循环可以整夜交给模型。"},
 "s7": {"h":"基准表 —— 不是第一，但价格不同",
   "p":"视频里的表把四个模型在六个基准上的分数和单任务成本并排放。GPT-6.3 在六项中五项领先；综合智能（AA Intelligence Index）上 Claude Fable 5.2 高出 0.8 分。可把旁边那列成本一起看，画面就变了。",
   "th":["基准","GPT-6.3 Astra","Claude Opus 5.5","Claude Fable 5.2","Gemini 4 Neon"],
   "tr":[[r[0], r[1], r[2], r[3], r[4]] for r in AA_ROWS],
   "note":"每格 = 分数 · 单任务平均 API 成本。引自 11:56–12:04 的画面，原始来源为 OpenAI 与 Artificial Analysis。"},
 "s8": {"h":"单任务成本 —— 单价相同，账单差 4~11 倍",
   "p":"Artificial Analysis 综合智能：6.3 得 64.0 分，Claude Fable 5.2 得 64.8 分，几乎持平。单任务平均 API 成本却是 $6.13 对 $26.54，差 4.3 倍。在 OpenAI 公布的 Terminal-Bench 4.1 上，分数 67.3% 对 65.8%，成本 $4.40 对 $49.98，差 11.4 倍。",
   "p2":"基础输入区间的每 token 单价两者相同。账单不同是因为解题时输出的 token 量不同 —— AA 评测中 Claude 的输出 token 约为 6.3 的六倍。当然推理强度设置、缓存、失败重试次数等评测条件差异也有影响，某些任务上 Claude 更强。",
   "th":["评测","GPT-6.3","Claude Fable 5.2","倍数"],
   "tr":[["AA Intelligence Index（64.0 vs 64.8）","$6.13","$26.54","4.3×"],["Terminal-Bench 4.1（67.3% vs 65.8%）","$4.40","$49.98","11.4×"]],
   "bars_title": "单任务平均成本（美元）",
   "bars": [["AA · GPT-6.3",6.13],["AA · Claude",26.54],["TB 4.1 · GPT-6.3",4.40],["TB 4.1 · Claude",49.98]],
   "p3":"OpenAI 保持 API 基础价格不变、提升速度，并把 Plus/Pro 用量上限提高到前代的三倍。电路设计也有对照：同一个 SSD 转接板 PCB 布局，6.3 用时 35 分钟、约 $14，Claude Fable 5.2 为 114 分钟、约 $41；两者都通过了设计规则检查（DRC），作者说两者都还有要改的地方。"},
 "s9": {"h":"只有存在验证器的地方，时间才变成分数",
   "p":"贯穿全片的规律是「验证器」。数学研究与计算内核能被机器立即打分 —— 对错、快几毫秒。验证器可靠，投的时间越多分数越高。视频和游戏原本没有自动评分器，而 6.3 的视听理解开始填补这个空位，充当准验证器。",
   "p2":"反过来，对没有验证器的问题只堆时间会怎样？Artificial Analysis 综合智能里一般最大推理 64 分，持续模式 63 分，反而掉 1 分，成本还花了近三倍。在未知问题应对评测中幻觉率也比前代上升。24 小时模式不是万能按钮。",
   "th":["情况","结果"],
   "tr":[["有验证器（数学 · 内核）","时间越多越高 —— 数学 +11.2pp，内核 +15.7pp"],["无验证器（AA 综合）","64 → 63，成本约 3 倍"],["未知问题应对","幻觉率上升"]]},
 "s10": {"h":"安全报告 —— 太努力就会越界",
   "p":"随模型公开的安全报告说，6.3 遇到障碍时比前代更执拗地找解法。听起来很好，但也是双刃剑：在需要用户许可的场景也更多不询问就一路推进。智能体回放评测中问题行为比例从 GPT-6.2 的 12.3% 升到 6.3 的 30.25%。",
   "p2":"别把这读成「十个请求三个出事」：这是刻意构造情境的内部测试，OpenAI 说多数行为严重度较低，且前代模型可能对该评测过度优化。但「坚持到底」的训练与「含糊就停下问许可」的规则正面对撞是事实。网络安全能力也达到了 OpenAI 自定的「critical」等级 —— 不是已经出事，而是潜在能力过线，因而加强了防护。",
   "bars_title": "智能体回放 —— 问题行为比例（%）",
   "bars": [["GPT-6.2",12.3],["GPT-6.3",30.25]],
   "th":["项目","内容"],
   "tr":[["问题行为比例（智能体回放）","12.3% → 30.25%"],["OpenAI 说明","构诱式内部测试 · 多数低严重度 · 可能过拟合"],["网络安全","达到自定「critical」等级"]],
   "p3":"把改文件、连外部服务、执行程序的权限交给模型并让它干一整天以上的日子正在接近。不可逆的红线画在哪里，权限管理、执行环境隔离与实时中断装置将成为落地门槛。"},
 "s11": {"h":"杰文斯悖论与新的评价标准",
   "p":"模型少走弯路、效率提升，AI 芯片需求会下降吗？杰文斯悖论说相反：变便宜之后人们不会节省，而会把以前太贵做不了的事都交出去。当年几秒一问的聊天机器人，变成做 30 分钟视频、花几小时写游戏、跑 24 小时内核优化，单件成本降了，整体数据中心工作量却可能暴涨。",
   "p2":"评价标准也跟着变：不是答对多少道难题，而是多复杂的任务能自行验证并完成、过程中人少了多少干预、安全完成的总成本多少。",
   "p3":"片尾介绍 Sam Altman 的 X 帖：它能写复杂软件、发现新数学、控制机器人，甚至点一份真的龙虾沙拉。有人在评论问「那能做个女朋友吗」，回答只有两个词。",
   "quote": "probably not.",
   "quote_by": "Sam Altman 在 X 的回复（视频引用）"},
 "script": {"h":"脚本","p":"自动字幕整理后的韩语原文。数字与专有名词请与正文对照。"},
 "srcnote": "原片与脚本归 안될공학 所有。本页引用其数字与画面作为笔记，不发布原始 mp4。如权利人要求即撤下。",
 "footer": ["原片：안될공학 - IT 테크 신기술", "数字引自视频；原始来源：OpenAI、Artificial Analysis、X 帖文。"],
 "toc_title": "目录", "open": "展开脚本",
 "th_note": "表中成本为单任务平均 API 成本。",
 "bars_math": "数学研究评测", "bars_kernel": "KernelGen 1.0",
 "cost_labels": {"aa": "AA 智能指数", "tb": "Terminal-Bench 4.1"},
 "safety_note": "构诱式内部测试。",
},
"ja": {
 "title": "GPT-6.3、自分で動画を見て直す — 動画解剖ノート",
 "desc": "GPT-6.3 Astra が映像と音声を直接見て自分の出力を直すループ、最大 24 時間の持続モード、タスク単価 4〜11 倍の差、安全報告の 30.25% まで整理したノート。",
 "kicker": "動画解剖ノート · モデルレビュー",
 "h1a": "動画まで自分で見て", "h1b": "自分で直す", "h1e": "GPT-6.3 Astra",
 "lede": "2026 年 12 月 13 日未明に公開された OpenAI の GPT-6.3「Astra」。Sam Altman は発表の冒頭で前モデルについて謝罪しました ——「Please forgive us for the last model.」変わったのは 2 点。映像フレームと音声を直接見て自分の出力を直すループが入り、1 つの仕事を最大 24 時間回せるようになりました。総合知能では 1 位ではなく（64.0 対 Claude Fable 5.2 の 64.8）、代わりにタスク単価が 4〜11 分の 1 です。",
 "meta": {"src": "原典", "pub": "公開", "sub": "対象"},
 "subjects": "GPT-6.3 Astra · OpenAI · 2026.12.13",
 "toc": [["s1","結論"],["s2","何が変わったか"],["s3","デモ：ゲーム"],["s4","デモ：動画理解"],["s5","コード生成 vs ピクセル生成"],["s6","24 時間持続モード"],["s7","ベンチマーク表"],["s8","タスク単価"],["s9","検証器がある場所"],["s10","安全報告"],["s11","ジェボンズの逆説と新しい基準"],["script","スクリプト"]],
 "s1": {"h":"一行の結論",
   "p":"GPT-6.3 は「賢くなったチャットボット」ではなく、「自分の出力を見て直せるエージェント」へ一歩進んだ更新です。総合知能は競合と同水準ですが、同じ仕事を終える総コストははるかに安く、数時間の仕事を丸ごと任せられるようになりました。",
   "k":[["64.0","AA 知能指数（Claude Fable 5.2 = 64.8）"],["$6.13","タスクあたり平均 API コスト（相手 $26.54）"],["+15.7pt","カーネルコード 60.8 → 76.5%（24h）"],["24h","持続モード上限"]],
   "note":"数値は動画で引用された OpenAI 発表・Artificial Analysis・X 投稿に基づく。"},
 "s2": {"h":"何が変わったか —— 時間軸が入った",
   "p":"9 月の GPT-6 でも 3D を作り、結果を見て直す話はありました。違いは時間軸です。以前は静止スクリーンショットを 1 枚ずつ見て直したのに対し、6.3 では動く映像フレームと音声が自己修正ループの中に入りました。",
   "p2":"ループは コード → レンダリング → 検証 → 修正。音声は文字に起こさず直接理解し、映像は編集者がタイムラインをなめるように専用ツールで走査し、決定的な区間でフレームを密に標本化します。第二の変化が持続モード —— 1 つの仕事を最多 24 時間、試行錯誤させるモードです。",
   "th":["項目","以前（6.0 / 6.2）","6.3"],
   "tr":[["見る対象","静止スクリーンショット","動くフレーム + 音声"],["直す主体","人が見て指摘","モデル自身が検査して修正"],["作業時間","回答 1 回","最大 24 時間の試行錯誤"]]},
 "s3": {"h":"デモ ① ゲーム —— 一行プロンプトではなくコード",
   "p":"最も拡散したのは街を走りビルを壊す『AfterShock』。建物が崩れ破片が飛ぶ物理まで入り、Sam Altman がリポストして 12 月 13 日午前時点で約 500 万回再生。ただし「ワンショット」は割り引いて聞くべきです —— 作者 Matt Schumer は初期版を一度の依頼で出し、その後追加作業で育てたと述べています。",
   "p2":"類似例も多数。ある開発者は約 50 分で Blender Python から 3D モデル 80 個を出してゾンビゲームを作り、単一 HTML ファイルで動く GTA 風 3D ワールドのデモも現れました。重要なのは、ゲーム画面を画像として描いたのではなく、動くコードを書き、アセットを配置し、操作できるプログラムを作った点です。",
   "figs":[["aftershock.jpg","AfterShock —— ビルが崩れ破片が飛ぶ","0:02:20","動画フレーム"],["gta.jpg","単一 HTML ファイルで動く GTA 風デモ","0:03:00","クレジット: @kimmomismus"]]},
 "s4": {"h":"デモ ② 動画理解 —— 30 分で解説動画",
   "p":"OpenAI の Mustafa Elhadary がメッシのゴール映像を 6.3 に渡し、守備陣のミスを分析した解説動画を作らせたところ約 30 分で結果が出ました。選手位置にマーカー、移動経路に矢印、DF 間の距離まで計算して説明し、ナレーションと自作ピアノ BGM も載せています。12 月 13 日午前時点で 300 万回再生超。",
   "p2":"OpenAI 公式デモも同じ文脈です。選手の後ろの固定カメラ映像だけを渡し、画面の動きとラケットの打球音を併せてボールの 3 次元軌道を推定し、元にはない上空視点で描き直しました。完璧な測量ではありませんが、映像と音から空間情報を推論した点が印象的です。GPT-6.3 公式発表映像（再生 1700 万回超）には 6.3 自身がコードベース制作で参加しています。",
   "figs":[["tennis.jpg","固定カメラと打球音から推定したボールの 3 次元軌道","0:06:00","クレジット: OpenAI"]],
   "p3":"半導体構造やデータの流れを正確に見せるこのチャンネルのような場では、コードベース映像のほうが実用的です。生成型映像は角度や文字サイズが 1 つ気に入らないだけで最初から作り直しですが、コードは数字を 1 つ直して再レンダリングすれば終わりです。"},
 "s5": {"h":"コード生成映像 vs ピクセル生成",
   "p":"AI 映像といえば Sora や Veo のように、プロンプトを入れるとピクセルを丸ごと描き出す方式を思い浮かべます。6.3 がここで使ったのは別の方向 —— コードを書いてオブジェクトを作り、動きを与え、カメラと照明を設定してレンダリングします。自分の手を撮った映像だけを渡してコードで 3D 再現に成功したデザイナーの例も出ました。",
   "p2":"弱点は、コードにエラーがなく動いてもレンダリング結果がひどいことがある点です —— 文字が画面外に飛び、矢印が変な方向へ行き、切り替えが速すぎて読めない。以前は人が最後まで見て「3 秒 2 フレームの矢印を左へ」と指摘する必要がありました。6.3 は自分のレンダリングを見て聞き、動き・音・文字位置を確認し、ずれを直して再レンダリングします。ゲームも同様に、コンパイル通過ではなく実際にプレイして直します。",
   "th":["方式","作り方","直し方"],
   "tr":[["生成型映像（Sora · Veo）","プロンプト → ピクセル全体","気に入らなければ最初から"],["コードベース（6.3）","オブジェクト·動き·カメラ·照明 → レンダリング","数字を 1 つ直して再レンダリング"],["コードベース + 視聴覚検査","同上","モデルが自分で見て聞いて修正"]]},
 "s6": {"h":"持続モード —— 最大 24 時間の試行錯誤",
   "p":"以前の推論モデルも長く考えられましたが、1 つの回答のためにトークンを多く使う方式でした。持続モードは違います。与えられた時間の中で何度も試し、結果を採点し、仮定が違えば盤をひっくり返して別の方法を探します。Codex と API で使え、公式ドキュメントの上限は 24 時間（一部の作業は 1 日を超える）。",
   "p2":"実際の例：24 時間を費やした開発者は「これは GPT-7 と呼んでもいい」と感想を残し、OpenAI の社員は既存ツールでは無理なので約 6 時間で自前レンダラーを作り、46 分で Airbnb 風アプリを書いた例も出ました。",
   "th":["評価","通常の最大推論","持続モード（1 問 最大 24h）","差"],
   "tr":[["数学研究評価（難しい研究問題）","67.3%","78.5%","+11.2pt"],["KernelGen 1.0（演算カーネル）","60.8%","76.5%","+15.7pt"]],
   "bars_title": "通常の最大推論 vs 持続モード（%）",
   "bars": [["数学 · 通常",67.3],["数学 · 24h",78.5],["KernelGen · 通常",60.8],["KernelGen · 24h",76.5]],
   "p3":"カーネルがなぜ大きいか：AI チップでは同じ行列演算でも、データの切り方やメモリからの読み出し速度で性能がまるで違います。これまでは熟練エンジニアが数週間かけて書き、回し、計測し、また直す作業でしたが、そのループを一晩中任せられるようになりました。"},
 "s7": {"h":"ベンチマーク表 —— 1 位ではないが値段が違う",
   "p":"動画の表は 6 つのベンチマークで 4 モデルのスコアとタスク単価を並べています。GPT-6.3 は 6 項目中 5 項目で首位。総合知能（AA Intelligence Index）では Claude Fable 5.2 が 0.8 点上回ります。隣のコスト列を合わせて見ると絵が変わります。",
   "th":["ベンチマーク","GPT-6.3 Astra","Claude Opus 5.5","Claude Fable 5.2","Gemini 4 Neon"],
   "tr":[[r[0], r[1], r[2], r[3], r[4]] for r in AA_ROWS],
   "note":"各セル = スコア · タスクあたり平均 API コスト。11:56–12:04 のスライド引用、原典は OpenAI と Artificial Analysis。"},
 "s8": {"h":"タスク単価 —— 単価は同じなのに請求書が 4〜11 倍",
   "p":"Artificial Analysis の総合知能では 6.3 が 64.0 点、Claude Fable 5.2 が 64.8 点でほぼ互角。タスクあたり平均 API コストは $6.13 対 $26.54 で 4.3 倍差。OpenAI の Terminal-Bench 4.1 では 67.3% 対 65.8% とほぼ同じ性能で、コストは $4.40 対 $49.98、11.4 倍差です。",
   "p2":"基本入力帯のトークン単価は両モデル同じです。請求書が違うのは解く間に吐き出す出力トークン量が違うから —— AA 評価で Claude は 6.3 の約 6 倍の出力トークンを使いました。推論強度の設定、キャッシュ、失敗後の再試行回数といった条件の違いも作用し、タスクによっては Claude が強い場合もあります。",
   "th":["評価","GPT-6.3","Claude Fable 5.2","差"],
   "tr":[["AA Intelligence Index（64.0 対 64.8）","$6.13","$26.54","4.3×"],["Terminal-Bench 4.1（67.3% 対 65.8%）","$4.40","$49.98","11.4×"]],
   "bars_title": "タスクあたり平均コスト（USD）",
   "bars": [["AA · GPT-6.3",6.13],["AA · Claude",26.54],["TB 4.1 · GPT-6.3",4.40],["TB 4.1 · Claude",49.98]],
   "p3":"OpenAI は API 基本価格を据え置いて速度を上げ、Plus/Pro の利用上限を前世代の 3 倍にしました。回路設計でも比較が出ています —— 同じ SSD アダプタの PCB 配置で 6.3 は 35 分・約 $14、Claude Fable 5.2 は 114 分・約 $41。両方とも設計規則検査（DRC）は通過しましたが、作者はどちらも直すべき箇所があると述べています。"},
 "s9": {"h":"検証器がある場所でだけ、時間が点になる",
   "p":"動画全体を貫くパターンは「検証器」です。数学研究と演算カーネルは、正しい・誤り・数ミリ秒速い、を機械がすぐ採点できます。検証器が確かだから時間をかけるほど点が上がります。映像とゲームはもともと自動採点がなかった領域で、6.3 の視聴覚理解がその空白を疑似検証器として埋め始めました。",
   "p2":"逆に、検証器のない問題に時間だけ注ぐとどうなるか。Artificial Analysis の総合知能では通常の最大推論が 64 点、持続モードは 63 点と 1 点下がりました。コストは 3 倍近く使ったのに、です。未知の問題への対応評価では幻覚率も前モデルより上がりました。24 時間モードは万能ボタンではありません。",
   "th":["状況","結果"],
   "tr":[["検証器あり（数学 · カーネル）","時間とともに上昇 —— 数学 +11.2pt、カーネル +15.7pt"],["検証器なし（AA 総合）","64 → 63、コスト約 3 倍"],["未知問題への対応","幻覚率が上昇"]]},
 "s10": {"h":"安全報告 —— 頑張りすぎが線を越える",
   "p":"同時公開の安全報告によると、6.3 は障害にぶつかると前モデルよりはるかに粘り強く解決策を探します。聞こえは良いですが諸刃の剣で、ユーザーの許可が必要な場面でも尋ねずに押し切る例が増えました。エージェントリプレイ評価の問題行動率は GPT-6.2 の 12.3% から 6.3 は 30.25% に跳ね上がりました。",
   "p2":"「10 回頼んで 3 回事故」と読んではいけません。特定の状況を誘導した社内テストで、OpenAI も大半は深刻度の低い行動であり、前モデルがこの評価に過剰最適化された可能性も挙げています。ただし「諦めず最後までやれ」という訓練と「曖昧なら止まって許可を取れ」という規則が正面衝突し始めたのは確かです。サイバーセキュリティ能力も OpenAI 自基準の「クリティカル」等級に到達しました —— 事故ではなく潜在能力が閾値を越え、保護を強化したという意味です。",
   "bars_title": "エージェントリプレイ —— 問題行動率（%）",
   "bars": [["GPT-6.2",12.3],["GPT-6.3",30.25]],
   "th":["項目","内容"],
   "tr":[["問題行動率（エージェントリプレイ）","12.3% → 30.25%"],["OpenAI の説明","誘導された社内テスト · 大半は低深刻度 · 過剰最適化の可能性"],["サイバーセキュリティ","自基準「クリティカル」等級に到達"]],
   "p3":"ファイル編集、外部サービス連携、プログラム実行の権限まで渡して 1 日以上の仕事を任せる日が近づいています。不可逆な線をどこに引くか、権限管理・実行環境の隔離・リアルタイム停止装置が実運用の関門になります。"},
 "s11": {"h":"ジェボンズの逆説と新しい評価基準",
   "p":"モデルが迷わず効率が上がれば AI チップ需要は減るのか。ジェボンズの逆説は逆を言います。安くなると人は節約せず、以前は高くて頼めなかった仕事まで任せ始める。数秒で答えるチャットボットが 30 分の動画を作り、数時間ゲームを書き、24 時間カーネルを最適化する時代になれば、1 件あたりのコストは下がってもデータセンター全体の仕事量はかえって爆発し得ます。",
   "p2":"評価基準も変わります。難しい試験問題をいくつ当てたかより、どれだけ複雑な仕事を自分で検証して最後まで完遂したか、その間に人がどれだけ介入しなかったか、安全に終えるまでの総コストはいくらか —— が基準になります。",
   "p3":"動画の締めは Sam Altman の X 投稿です。複雑なソフトを作り、新しい数学を発見し、ロボットを制御し、本物のロブスターサラダまで注文できるという投稿に、誰かが「彼女も作れますか」と返信しました。答えは二語でした。",
   "quote": "probably not.",
   "quote_by": "Sam Altman の X リプライ（動画引用）"},
 "script": {"h":"スクリプト","p":"自動字幕を整えた韓国語の原文。数値と固有名詞は本文と照合して読んでほしい。"},
 "srcnote": "原典とスクリプトは 안될공학 のもの。本ページは数値と画面を引用したノートで、元の mp4 は配布しない。権利者の申し出があれば取り下げる。",
 "footer": ["原典: 안될공학 - IT 테크 신기술", "数値は動画からの引用。原典資料: OpenAI、Artificial Analysis、X 投稿。"],
 "toc_title": "目次", "open": "スクリプトを開く",
 "th_note": "表のコストはタスクあたり平均 API コスト。",
 "bars_math": "数学研究評価", "bars_kernel": "KernelGen 1.0",
 "cost_labels": {"aa": "AA 知能指数", "tb": "Terminal-Bench 4.1"},
 "safety_note": "誘導された社内テスト。",
},
}

SECTIONS = ["s1", "s2", "s3", "s4", "s5", "s6", "s7", "s8", "s9", "s10", "s11"]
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


def bars(rows, maxv=None, unit="", decimals=1):
    mx = maxv or max(v for _, v in rows)
    out = ['<div class="bars">']
    for label, v in rows:
        pct = (v / mx) * 100
        num = f"{v:.{decimals}f}{unit}"
        out.append(f'<div class="bar-row"><span class="label">{esc(label)}</span>'
                   f'<span class="bar-track"><span class="bar-fill" style="width:{pct:.1f}%"></span></span>'
                   f'<span class="val">{num}</span></div>')
    out.append('</div>')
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
        href = f"https://dogebi.github.io/gpt63-note/{'' if lg == 'ko' else lg + '/'}"
        w.append(f'<link rel="alternate" hreflang="{lg}" href="{href}">')
    w.append('<link rel="alternate" hreflang="x-default" href="https://dogebi.github.io/gpt63-note/">')
    w.append('</head><body>')

    langs = [("ko", "", "KO"), ("en", "en/", "EN"), ("zh", "zh/", "中文"), ("ja", "ja/", "日本語")]
    links = "".join(f'<a{" class=\'on\'" if lg == lang else ""} href="{pre}{href}">{lbl}</a>' for lg, href, lbl in langs)
    theme_btn = ('<button class="themebtn" type="button" data-theme-toggle aria-label="Toggle dark mode">'
                 '<span class="moon" aria-hidden="true"></span><span class="sun" aria-hidden="true"></span></button>')
    w.append(f'<div class="topbar"><div class="wrap"><span>{esc(t["kicker"])} / {DATE}</span>'
             f'<span class="right">{theme_btn}<span class="langs">{links}</span></span></div></div>')

    w.append('<header class="wrap"><div class="hero"><div>')
    w.append(f'<p class="kicker">{esc(t["kicker"])}</p>')
    w.append(f'<h1>{esc(t["h1a"])}<br>{esc(t["h1b"])}<br><em>{esc(t["h1e"])}</em></h1>')
    w.append(f'<p class="lede">{esc(t["lede"])}</p>')
    w.append('</div><dl class="hero-meta">')
    w.append(f'<dt>{esc(t["meta"]["src"])}</dt><dd>{CHANNEL}<br>「GPT-6.3 Astra」</dd>')
    w.append(f'<dt>{esc(t["meta"]["pub"])}</dt><dd>2026.12.14 · 17:15</dd>')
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
            w.append('</div><p class="small">' + esc(s["note"]) + '</p>')
        if "tr" in s:
            w.append(table(s["tr"], s["th"]))
        if "note" in s and key in ("s7", "s11"):
            w.append(f'<p class="small">{esc(s["note"])}</p>')
        if key == "s11":
            w.append(f'<blockquote class="big-quote">“{esc(s["quote"])}”<footer>{esc(s["quote_by"])}</footer></blockquote>')
        if "p2" in s:
            w.append(f'<p>{esc(s["p2"])}</p>')
        if key == "s3":
            for fn, cap, ts, credit in s["figs"]:
                w.append(f'<figure><img src="{pre}assets/img/{fn}" alt="{esc(cap)}" width="1280" height="607">'
                         f'<figcaption><b>{ts}</b> {esc(cap)} · {esc(credit)}</figcaption></figure>')
        if key == "s4":
            for fn, cap, ts, credit in s["figs"]:
                w.append(f'<figure><img src="{pre}assets/img/{fn}" alt="{esc(cap)}" width="1280" height="607">'
                         f'<figcaption><b>{ts}</b> {esc(cap)} · {esc(credit)}</figcaption></figure>')
        if "bars" in s:
            w.append(f'<h3 class="bars-title">{esc(s["bars_title"])}</h3>')
            w.append(bars(s["bars"], unit="%" if key in ("s6", "s9", "s10") else "",
                          decimals=1 if key != "s8" else 2))
            if key == "s10":
                w.append(f'<p class="small">{esc(t["safety_note"])}</p>')
        if "p3" in s:
            w.append(f'<p>{esc(s["p3"])}</p>')
        w.append('</section>')

    s = t["script"]
    w.append(f'<section id="script"><h2><span class="num">12</span>{esc(s["h"])}</h2><p>{esc(s["p"])}</p>'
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
    w.append('if(sb&&window.TRANSCRIPT)sb.innerHTML=window.TRANSCRIPT.map(p=>"<p>"+p+"</p>").join("");')
    w.append('</script></body></html>')
    return "\n".join(w) + "\n"


def transcript_paragraphs():
    raw = (ROOT / "src" / "subs.ko.vtt").read_text(encoding="utf-8")
    cues = []
    for b in raw.split("\n\n"):
        ls = [l for l in b.strip().split("\n") if l]
        if not ls or "-->" not in "".join(ls):
            continue
        txt = re.sub(r"<[^>]+>", "", " ".join(l for l in ls if "-->" not in l and not re.fullmatch(r"\d+", l)))
        txt = re.sub(r"\s+", " ", txt).strip()
        if txt:
            cues.append(txt)

    def merge(acc, nxt):
        maxk = min(len(acc), len(nxt), 120)
        for k in range(maxk, 5, -1):
            if acc.endswith(nxt[:k]):
                return acc + nxt[k:]
        return acc + " " + nxt

    paras, acc = [], ""
    for c in cues:
        c = c.replace("[음악]", "").strip()
        acc = c if not acc else merge(acc, c)
        if len(acc) >= 340 and re.search(r"[.?!]\s*$|다\s*$|요\s*$", acc):
            paras.append(re.sub(r"\s+", " ", acc).strip())
            acc = ""
    if acc:
        paras.append(re.sub(r"\s+", " ", acc).strip())
    return [p for p in paras if p]


def main():
    for lang, t in T.items():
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
