#!/usr/bin/env python3
"""ainews-1214 — 조코딩 AI뉴스 2026-12-14 (42챕터) 해부 노트, 4개 언어."""
import pathlib, json, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
VIDEO = "eQYWLvffDRY"
DATE = "2026.12.15"
CHANNEL = "조코딩 JoCoding"

CHAPTERS = [
    (0, "GPT-6.3 Astra 출시"), (475, "OpenAI 수학 논문 12편 발표"), (496, "Dots Email"),
    (508, "OpenAI 학습 사이트 한국어 지원"), (532, "챗GPT 성수동 팝업 닷생본부"),
    (542, "Nano Banana 3"), (647, "Gemini Notebook 만화 생성"),
    (676, "앤트로픽 Model 7 공개와 Model 8 루머"), (749, "Claude Duet"),
    (769, "Claude 아티팩트 Explore"), (790, "Meta Muse 한국 출시"), (828, "뇌 지각 디코더"),
    (866, "Meta Universal Brain Model"), (893, "Muse Ember 1.1"),
    (915, "Gemini Transcribe 1 · Live 1"), (985, "MAI Transcribe 2.5"),
    (1026, "Cohere Transcribe 2"), (1071, "ACE Music v1 Flash"),
    (1125, "YuE2-RS-FTW-4.6B"), (1143, "Tavus PAL Portal"), (1183, "Vidu S3"),
    (1225, "Alibaba HappyWan"), (1291, "Qwen-SVG"), (1313, "에이전트 메모리의 쓰라린 교훈"),
    (1388, "프롬프트 기법은 이제 필요 없다"), (1466, "Cofounder 3 — AI가 운영하는 회사"),
    (1503, "Free Social API"), (1555, "Pixelcore"), (1574, "GTA 속 TV·휴대폰 개조 모드"),
    (1600, "잇따르는 해킹 사고"), (1645, "DayHack"), (1668, "Kimi K3.1 Pro"),
    (1751, "Starlink Mini 2"), (1788, "소리 없는 말로 타이핑 — Subtle VoiceBuds"),
    (1855, "Tacit 헤드폰"), (1879, "로봇 실시간 동작 따라하기"), (1901, "Unitree RobotSkills"),
    (1925, "농구하는 휴머노이드 AnyShot"), (1958, "머무르법 입법 추진"),
    (2015, "조코딩의 바이브코딩 1인 창업"), (2046, "조코헌트 50주차 1등"), (2088, "VVIP 감사 인사"),
]


def mmss(s):
    return f"{s // 60}:{s % 60:02d}"


T = {
"ko": {
 "title": "AI 뉴스 12/14 — 42개 챕터를 한 장으로 (GPT-6.3 아스트라부터 해킹 사태까지)",
 "desc": "조코딩 AI뉴스 2026년 12월 14일 방송 42개 챕터 정리. GPT-6.3 Astra, Nano Banana 3, Anthropic Model 7·8 루머, Meta 뮤즈 한국 출시와 뇌 모델, 전사 모델 3종, 에이전트 메모리의 쓰라린 교훈, 해킹 사태와 Kimi K3.1 Pro, 로봇·법안까지.",
 "kicker": "영상 해부 노트 · AI 뉴스",
 "h1a": "이번 주 AI 뉴스 42개", "h1b": "한 장에", "h1e": "조코딩 AI뉴스 12/14",
 "lede": "35분 동안 42개 챕터를 몰아넣은 조코딩 AI뉴스 12월 14일 방송. 절반 가까이가 GPT-6.3 아스트라 이야기이고, 나머지는 구글(나노바나나 3·제미나이 노트북·트랜스크라이브), 앤트로픽(Model 7 공개·Model 8 루머·Claude Duet), 메타(뮤즈 한국 출시·뇌 모델 2종), 전사·음악·영상 모델 9종, 에이전트 메모리와 프롬프트 논쟁, 그리고 이번 주 내내 터진 해킹 사태입니다.",
 "meta": {"src": "원본", "pub": "공개", "sub": "대상"},
 "subjects": "GPT-6.3 Astra · Nano Banana 3 · Anthropic Model 7 · Meta Muse · Kimi K3.1 Pro",
 "toc": [["s1","한 줄 결론"],["s2","톱 스토리"],["s3","OpenAI · GPT-6.3 Astra"],["s4","구글 · 나노바나나 3"],["s5","앤트로픽 · Model 7과 Duet"],["s6","메타 · 뮤즈와 뇌 모델"],["s7","전사·음악·영상 9종"],["s8","에이전트 메모리와 프롬프트"],["s9","해킹 사태와 Kimi"],["s10","하드웨어·로봇·법안"],["s11","전체 챕터 42개"],["script","대본"]],
 "s1": {"h":"한 줄 결론",
   "p":"이 주의 중심은 단연 GPT-6.3 아스트라입니다. 종합 1위는 아니지만(페이브 5.2와 1점 차) 가격이 압도적으로 낮고, 에이전트 코딩에서는 점수도 높으면서 비용이 11분의 1입니다. 영상 이해·3D·게임·광고까지 한 번에 된다는 사례가 쏟아졌고, 그 뒤로는 전사 모델 3종, 오픈 웨이트 음악 모델, 뇌 해독, 그리고 해킹 사태와 오픈 웨이트 모델의 공격 능력이 이어집니다.",
   "k":[["42개","영상에 담긴 챕터"],["35:00","영상 길이"],["$4.40","에이전트 코딩 작업당 비용 (페이브 5.2 $49.98)"],["28%","AI가 2주간 운영한 회사 7곳 중 매출 발생"]],
   "note":"수치는 영상 내레이션과 화면에서 읽었습니다. 챕터 목록은 영상 설명란 기준."},
 "s2": {"h":"톱 스토리 — 이 주에 무엇이 나왔나",
   "th":["스토리","한 줄 요약"],
   "tr":[["GPT-6.3 Astra","종합 1점 차 2위, 코드 아레나 1위, 에이전트 코딩 비용 1/11"],
         ["Nano Banana 3","레이어 분리·투명 배경·단계별 편집, 캐릭터 시트 한 장으로 47파트 리깅"],
         ["Anthropic Model 7·8","내부 모델 7 공개, 8은 격리 클러스터·재귀적 자기 개선 루머"],
         ["Meta","뮤즈 한국 출시, 뇌 활동으로 본 장면 재구성, 5종 뇌 신호 단일 모델"],
         ["해킹 사태","LG CNS·NHN 클라우드·사이버사령부, 6개국 500만 여행 기록 노출"],
         ["에이전트","메모리는 로그 직접 검색이 낫다, 프롬프트 기법은 필요 없다, Cofounder 3"]],
   "p2":"영상은 \"1년 전 육각형 테스트에 모두 감탄했는데 이제는 그 수준을 보고도 시큰둥하다\"는 대비로 시작합니다. 그리고 그 사이에 해킹 사태가 그만큼 커졌다는 점을 후반부에 붙입니다."},
 "s3": {"h":"OpenAI — GPT-6.3 아스트라",
   "p":"가격이 핵심입니다. Artificial Analysis의 비용 대비 지능에서 페이브 5.2급 성능을 훨씬 싼값에 냈고, 제미나이 4 니온보다도 저렴합니다. 추론 강도를 로우까지 낮추면 딥시크보다도 싸집니다. 코드 아레나에서 1위, 웹 개발 아레나에서도 페이브·오퍼스를 넘고 1위입니다. 에이전트 코딩에서는 67.3점·작업당 $4.40으로, 49.98달러를 내는 쪽보다 점수가 높습니다.",
   "p2":"멀티모달 영상 이해가 크게 좋아졌습니다. 테니스 랠리를 보고 3D·2D로 재구성하고, 펜 끝의 움직임과 소리만으로 화면 밖에서 쓴 글씨를 추적합니다 — 브이로그를 잘못 찍으면 무슨 말을 하는지 들킨다는 농담이 나올 정도입니다. 스포츠 경기 분석, 다리오 아마데이 영상으로 만든 거짓말 탐지기(반복 단어·입 모양) 같은 사례도 소개됩니다.",
   "p3":"3D는 손 하나를 코드로 모델링해 3js로 돌리고, 브라우저에서 도는 GTA급 3D 공간, 해양 시뮬레이터, 사그라다 파밀리아 144년 건설 과정 숏츠를 만듭니다. 저자는 이제 쓰리제이스·블렌더 대신 C++로 만든다고 말합니다. 2D는 쿠르게츠크 스타일, 코드+블렌더 애니메이션 재현, 레이어가 나뉜 드로잉(고쿠 변신 5분), 그리고 앱 소개만 넣으면 스토리·다국어·가로세로를 한 번에 뽑는 광고까지 나옵니다.",
   "p4":"게임도 직접 만듭니다 — C++ 물리 엔진 3D 게임. 모드는 울트라(서브 에이전트 여러 개 동원)와 지속 추론(퍼시스턴트)이 차례로 배포됩니다. 티보에 따르면 이렇게 빠른 모델 도입은 처음이고 트래픽이 정점을 찍는 시간대에도 계속 늘어, 기본·고속 모드 속도가 조금 느려질 정도로 컴퓨팅을 재배치하고 있습니다.",
   "th":["지표","GPT-6.3 Astra","비교"],
   "tr":[["에이전트 코딩 (Terminal-Bench)","67.3점 · $4.40","페이브 5.2: 더 낮은 점수 · $49.98"],
         ["코드 아레나","1위","오퍼스·페이브 상회"],
         ["가격","제미나이 4 니온보다 저렴 · 로우 effort는 딥시크보다 저렴","—"],
         ["종합 지능","2위","페이브 5.2와 1점 차"]],
   "figs":[["gpt.jpg","GPT-6.3 아스트라 소개 장면","0:00:10","영상 캡처"]],
   "p5":"같은 날 OpenAI는 수학 미해결 문제에 대한 논문 12편(확장 리만 가설, ABC 추측, 샤누엘 추측 등)을 냈고, 에이전트 '닷'에 자체 이메일 주소를 붙였으며, 학습 사이트 learn.chatgpt.com의 한국어 지원과 성수동 팝업 '닷생본부'도 소개됩니다."},
 "s4": {"h":"구글 — 나노바나나 3, 제미나이 노트북, 트랜스크라이브",
   "p":"나노바나나 3는 이번엔 '단계별 편집'이 무기입니다. 객체를 분리하고 장면을 레이어로 나누고 투명 배경을 만듭니다. 개구리를 바꾸면 거울에 비친 개구리도 같이 바뀌고, 2.1처럼 화면 전체가 미세하게 바뀌는 대신 원하는 부분만 깔끔하게 바뀝니다. 안경을 유지한 채 광고를 만드는 물체 일관성, 한글 텍스트 렌더링도 좋아졌습니다.",
   "p2":"응용 사례가 바로 나옵니다. 레이어가 나뉘니 패럴랙스 웹사이트와 2D 게임을 만들고, 라이브 투디용 캐릭터 시트 한 장에서 47개 파트를 분해해 리깅을 끝냅니다. 제미나이 노트북에는 만화(웹툰) 생성이 들어와 소설을 웹툰으로 바꾸고, 제미나이 트랜스크라이브 1·라이브 1은 ElevenLabs Scribe·MAI·GPT 트랜스크라이브보다 나은 점수를 냅니다. 라이브 1은 소음 속에서도 빠르고, 트랜스크라이브 1은 6시간짜리 파일을 단어별 타임스탬프까지 정확하게 뽑습니다.",
   "figs":[["nanobanana.jpg","나노바나나 3 — 레이어로 나뉜 이미지 편집","0:09:20","영상 캡처"]]},
 "s5": {"h":"앤트로픽 — Model 7 공개와 Model 8 루머",
   "p":"앤트로픽이 내부 모델 발전 보고서를 냈습니다. 합성 추론 평가에서 Model 7과 클로드 오퍼스 4.6의 점수 차가, 미소스 5.2와 오퍼스 4.6의 차이보다 약 세 배 큽니다. 아직 Model 4·6도 나오지 않았는데 내부에는 훨씬 강력한 모델이 있다는 뜻입니다.",
   "p2":"루머도 바이럴입니다. Model 8은 11월 10일 재귀적 자기 개선에 도달했고 스파이를 막기 위해 격리된 클러스터에 잠겨 있고, 사전 학습을 6주 동안 동결했으며 위험 등급을 '불확실'로 올렸다는 이야기입니다. 영상은 \"GPT-6.3 아스트라도 엄청난데 오픈AI 내부는 이미 그걸 훨씬 전부터 쓰고 있던 것 아니냐\"는 반응을 붙입니다.",
   "p3":"실제로 쓸 수 있게 나온 것은 두 가지입니다. 에이전트 Claude Duet은 연구 프리뷰를 끝내고 Pro·Max·Ultra·Team 요금제에서 150개 이상 국가(한국 포함)에 즉시 공개됐습니다. Claude 아티팩트 Explore는 사람들이 만든 아티팩트를 서로 구경하고 공유하며, 회사 전용 페이지도 만들 수 있습니다."},
 "s6": {"h":"메타 — 뮤즈 한국 출시와 뇌 모델",
   "p":"메타 뮤즈가 한국에도 출시됐습니다. 장점은 메타 계열 서비스 연동입니다. 인스타그램·스레드·페이스북 댓글 자동화가 바로 되고, 서드파티 자동화 도구는 차단당할 명분이 있지만 메타 자체 에이전트는 그렇지 않습니다. 저자도 직접 최신 댓글을 정리시키고 답글을 달아 봤다고 합니다.",
   "p2":"연구 쪽은 뇌 지각 디코더입니다. 뇌 활동을 보고 듣고 이해하는 장면의 뇌파를 읽어, 보고 있는 장면을 역으로 생성합니다 — 약간 다르지만 해석 가능한 수준입니다. Meta Universal Brain Model은 뇌파, EEG 2종, fMRI, fNIRS 다섯 가지 뇌 활동 기록을 한 모델로 분석합니다. 가중치는 비상업 조건의 MIT 라이선스로 공개됐습니다.",
   "p3":"작은 모델도 나왔습니다. Muse Ember 1.1은 하이쿠·루나와 비견되는 소형 모델로 비용 대비 가성비를 노렸고, 12월 15일까지 무료입니다.",
   "figs":[["muse.jpg","메타 뮤즈 관련 소개 장면","0:13:15","영상 캡처"]]},
 "s7": {"h":"전사·음악·영상 모델 9종",
   "p":"이번 주는 전사 모델만 세 개 나왔습니다. 마이크로소프트 MAI Whisper 2.5는 워드 에러율 1.95%로 Whisper V3보다 정확하고 빠릅니다. 코히어 Transcribe 2는 오픈 웨이트로 WER 4.39 — Transcribe 2와 유료 Scribe V3보다 좋습니다. 저자는 로컬에서 Whisper를 쓰고 있다면 갈아타라고 말합니다. 구글 Gemini Transcribe 1·Live 1도 소음 속에서 잘 듣습니다.",
   "th":["모델","무엇","숫자 · 특징"],
   "tr":[["MAI Whisper 2.5 (Microsoft)","전사","WER 1.95% · 빠름"],
         ["Cohere Transcribe 2","오픈 웨이트 전사","WER 4.39 · 유료 Scribe V3보다 우수"],
         ["Gemini Transcribe 1 · Live 1","전사(배치 · 실시간)","ElevenLabs Scribe · MAI · GPT Transcribe 상회 · 6시간 파일 단어 타임스탬프"],
         ["ACE Music v1 Flash","오픈 웨이트 음악","AA 보컬 랭킹 1위 · 5090 첫 소리 4.4초 · 3분 40초 곡 55초"],
         ["YuE2-RS-FTW-4.6B","오픈 웨이트 음악","락·발라드"],
         ["Tavus PAL Portal","실시간 키오스크","얼굴 인식 · 단골 주문 기억"],
         ["Vidu S3 · Avatar · Editing","오픈 웨이트 실시간 영상","130B MoE · 의상 실시간 교체"],
         ["Alibaba HappyWan","영상 생성","45초 싱글 패스(시댄스 2.5는 30초) · 레퍼런스 70개"],
         ["Qwen-SVG","SVG 생성","아스트라가 잘해 효용성은 낮아짐"]],
   "p2":"수노 구독 얘기가 나올 정도입니다. ACE Music v1 Flash가 오픈 웨이트로 풀려 5090에서 4.4초 만에 첫 소리가 나오고 3분 40초 곡을 55초에 다 뽑습니다. 영상 쪽은 알리바바 HappyWan이 45초 싱글 패스를 만들고, 시댄스 2.5와 같은 프롬프트 비교에서 카메라 앵글·원근·변형이 더 낫다는 평을 받았습니다. 타버스 PAL Portal은 카페에서 얼굴을 기억하고 늘 먹던 걸로 알아듣는 실시간 AI 키오스크입니다."},
 "s8": {"h":"에이전트 — 메모리의 쓰라린 교훈과 프롬프트 없는 시대",
   "p":"에이전트 메모리는 '쓰라린 교훈'으로 돌아갔습니다. 에이전트가 똑똑해지면 원본 이벤트 로그를 SQL과 전문 검색으로 직접 탐색하는 게 전용 메모리 시스템과 대등하거나 더 낫습니다. 벡터화도, LLM 위키도 필요 없다는 것입니다. 위키 정리는 작은 모델에만 도움이 됐고 가장 강력한 모델에는 추가 이득이 없었습니다.",
   "p2":"프롬프트 기법도 필요 없다는 주장이 1,000만 회 가까이 조회됐습니다. 인터넷에서 실제 차를 찾아 블루프린트를 받고 3D로 렌더링해 블렌더에 올리라는 식의 거친 지시가 그대로 먹힌다는 영상입니다. 저자는 하이퍼프레임·리모션 같은 하네스도 모델이 좋아지면 흡수된다고 봅니다.",
   "p3":"AI가 운영하는 회사 실험도 나왔습니다. Cofounder 3은 7개 회사를 2주간 AI에 맡겼고, 그중 28%가 매출을 올렸으며 SNS 33,000회 이상 조회, 웹사이트 9,412회 방문을 기록했습니다. Free Social API는 레딧·틱톡·유튜브를 무료로 읽게 해 트렌드 조회·후킹 분석에 쓰라고 오픈소스로 풀렸고, Pixelcore는 픽셀아트 게임 스킬입니다."},
 "s9": {"h":"해킹 사태와 Kimi K3.1 Pro",
   "p":"이번 주 해킹 소식은 굵직했습니다. LG CNS와 LG 공장이 해킹으로 멈췄고, 금융권 대기업과 NHN 클라우드, 사이버사령부까지 털렸습니다. 특히 6개국 국경 시스템에서 500만 건의 여행 기록이 노출되며 비탈릭 부테린·빌 게이츠·샘 올트먼의 여권 정보까지 유출됐습니다.",
   "p2":"영상은 원인을 오픈 웨이트 모델에서 찾습니다. Kimi K3.1 Pro가 모의 기업 공격 평가에서 미소스 5급 성능을 냈습니다. 미소스 5는 프로젝트 글래스윙으로 승인된 기업에만 풀리고 페이브도 사이버 보안 용도로는 막히는데, 오픈 웨이트에 무검열 버전까지 있으면 누구나 해킹에 쓸 수 있다는 것입니다.",
   "p3":"배경에는 40년간 쌓인 취약점 부채가 있습니다. AI가 없던 시절에는 사이트 하나하나 공격하는 효율이 안 나와서 방치된 취약 코드가 많았는데, 이제는 한 번에 수십·수백 개 사이트를 뒤집을 수 있습니다. 영상의 결론은 공격에 에이전트를 쓰는 만큼 방어에도 에이전트를 써야 한다는 것입니다."},
 "s10": {"h":"하드웨어·로봇·법안·채널",
   "p":"스타링크 미니 2는 내장 배터리를 넣어 최대 4.5시간 인터넷을 씁니다. 한국에는 아직 출시되지 않았고 미국에서 일부에게 풀렸습니다. Subtle VoiceBuds는 속삭이는 목소리를 극한 소음 속에서 분리해 전사하고, Tacit 헤드폰은 입 모양만으로 말을 알아듣는 사일런트 스피치입니다.",
   "p2":"로봇은 실시간 모방이 거의 제로 레이턴시로 따라옵니다. Unitree RobotSkills는 에이전트의 스킬처럼 로봇에 작업을 붙이는 구조이고, AnyShot의 농구 휴머노이드는 여러 위치에서 50번 연속 슛을 던져 100%를 기록했습니다.",
   "p3":"마지막은 법안입니다. 머무르법은 AI가 만든 음악을 제한하는 쪽으로 추진되고 있고, 저자는 반대 입장입니다 — 게임을 AI로 만들었다고 수익을 못 가져가면 안 된다는 논리입니다. 개발 분야는 아직 입법이 없어 AI로 만든 앱·게임 수익화가 가능하다며, 게임을 3일 만에 만들어 8억을 번 사례와 일주일에 18억을 번 사례를 언급합니다. 조코헌트 50주차 1등은 아이폰·태블릿·PC 사용 시간을 약속으로 묶는 앱 '가드 팩트'입니다."},
 "s11": {"h":"전체 챕터 42개",
   "p":"영상 설명란의 챕터 목록입니다. 제목은 영상 표기 그대로입니다.",
   "chap": True},
 "script": {"h":"대본","p":"자동 자막을 정리한 원문(한국어)입니다. 숫자와 고유명사는 본문과 대조해 읽으세요."},
 "srcnote": "원본 영상과 대본은 조코딩의 것입니다. 수치와 화면을 인용해 정리한 노트이며, 원본 mp4는 배포하지 않습니다. 권리자 요청 시 내리겠습니다.",
 "footer": ["원본 영상: 조코딩 JoCoding", "수치는 영상 내레이션과 화면에서 읽었습니다."],
 "toc_title": "목차", "open": "대본 펼치기",
},
"en": {
 "title": "AI news 12/14 — 42 chapters in one page (GPT-6.3 Astra to the hacking wave)",
 "desc": "Teardown of JoCoding's AI news broadcast of 14 December 2026: 42 chapters covering GPT-6.3 Astra, Nano Banana 3, Anthropic Model 7 and the Model 8 rumour, Meta Muse in Korea and its brain models, three transcription models, the bitter lesson for agent memory, the hacking wave and Kimi K3.1 Pro, robots and a music bill.",
 "kicker": "VIDEO TEARDOWN · AI NEWS",
 "h1a": "42 AI news items", "h1b": "on one page", "h1e": "JoCoding 12.14",
 "lede": "Thirty-five minutes, 42 chapters. Nearly half of JoCoding's 14 December AI news is GPT-6.3 Astra; then Google (Nano Banana 3, Gemini Notebook, Transcribe), Anthropic (Model 7 report, Model 8 rumour, Claude Duet), Meta (Muse in Korea, two brain models), nine transcription, music and video models, the argument that agent memory and prompt craft are obsolete, and the hacking wave that ran all week.",
 "meta": {"src": "Source", "pub": "Published", "sub": "Subject"},
 "subjects": "GPT-6.3 Astra · Nano Banana 3 · Anthropic Model 7 · Meta Muse · Kimi K3.1 Pro",
 "toc": [["s1","Verdict"],["s2","Top stories"],["s3","OpenAI · GPT-6.3 Astra"],["s4","Google · Nano Banana 3"],["s5","Anthropic · Model 7 and Duet"],["s6","Meta · Muse and brain models"],["s7","Nine speech, music and video models"],["s8","Agent memory and prompts"],["s9","The hacking wave and Kimi"],["s10","Hardware, robots, a bill"],["s11","All 42 chapters"],["script","Transcript"]],
 "s1": {"h":"One-line verdict",
   "p":"GPT-6.3 Astra is the centre of the week. It is not first overall (one point behind Fable 5.2), but it is far cheaper, and in agentic coding it scores higher while costing a eleventh as much. Video understanding, 3D, games and ads all landed in one drop; behind it come three transcription models, open-weight music, brain decoding, and a week of hacks plus what open weights can now do.",
   "k":[["42","chapters in the video"],["35:00","running time"],["$4.40","agentic coding, cost per task (Fable 5.2: $49.98)"],["28%","of seven AI-run companies made revenue in two weeks"]],
   "note":"Figures read from the narration and on-screen. Chapter list from the video description."},
 "s2": {"h":"Top stories — what shipped this week",
   "th":["Story","In one line"],
   "tr":[["GPT-6.3 Astra","second overall by one point, first on Code Arena, 1/11 the agentic coding cost"],
         ["Nano Banana 3","layers, transparent background, stepwise edits; 47-part rig from one character sheet"],
         ["Anthropic Model 7 and 8","internal model 7 disclosed; model 8 rumoured to be quarantined and self-improving"],
         ["Meta","Muse launches in Korea; reconstructing seen scenes from brain activity; one model for five brain signals"],
         ["Hacking wave","LG CNS, NHN Cloud, Cyber Command; 5 million travel records across six countries"],
         ["Agents","log search beats memory systems, prompt craft is over, Cofounder 3"]],
   "p2":"The video opens on the contrast: a year ago a hexagon test had everyone amazed; now the same level draws a shrug. The hacking wave in the second half is the counterweight to that speed."},
 "s3": {"h":"OpenAI — GPT-6.3 Astra",
   "p":"Price is the point. On Artificial Analysis' cost-for-intelligence it delivers Fable 5.2-class results far cheaper, and cheaper than Gemini 4 Neon; drop the effort level to low and it is cheaper than DeepSeek. It is first on Code Arena and first on Web Dev Arena, beating Fable and Opus. In agentic coding it scores 67.3 at $4.40 per task while the side paying $49.98 scores lower.",
   "p2":"Video understanding improved sharply: it reconstructs a tennis rally in 3D and 2D, and follows handwriting off-screen from nothing but pen-tip motion and sound — enough to joke that a badly filmed vlog gives away what you wrote. Sports analysis and a lie detector built on a Dario Amodei clip (repeated words, mouth shape) are shown too.",
   "p3":"In 3D it models a hand in code and runs it in three.js, builds a GTA-class 3D space in the browser, an ocean simulator, and a 144-year construction short of the Sagrada Família — the host says people now write it in C++ instead of three.js or Blender. In 2D: a Kurzgesagt-style channel, animations recreated in code plus Blender, layered drawings (Goku's transformation in five minutes), and ads generated from an app description in every language and both aspect ratios.",
   "p4":"It also writes games (a C++ physics engine 3D game). New modes roll out: Ultra, which drafts several sub-agents, and persistent mode (continuous reasoning). Tibo says he has never seen a model adopted this fast, with traffic still climbing at peak hours — fast and standard modes got slightly slower as compute was reallocated.",
   "th":["Metric","GPT-6.3 Astra","Compared with"],
   "tr":[["Agentic coding (Terminal-Bench)","67.3 · $4.40","Fable 5.2: lower score, $49.98"],
         ["Code Arena","first","ahead of Opus and Fable"],
         ["Price","below Gemini 4 Neon; low effort below DeepSeek","—"],
         ["Overall intelligence","second","one point behind Fable 5.2"]],
   "figs":[["gpt.jpg","GPT-6.3 Astra intro segment","0:00:10","video frame"]],
   "p5":"The same day OpenAI published 12 papers on open mathematics problems (extended Riemann hypothesis, ABC conjecture, Schanuel conjecture), gave its agent Dots its own email address, and showed Korean support for learn.chatgpt.com plus a Seongsu pop-up."},
 "s4": {"h":"Google — Nano Banana 3, Gemini Notebook, Transcribe",
   "p":"Nano Banana 3's headline is stepwise editing: split objects into layers, cut a transparent background, and change one thing cleanly instead of nudging the whole frame the way 2.1 did. Swap a frog and its reflection swaps too; keep a pair of glasses consistent for an ad; Korean text rendering improved.",
   "p2":"The applications follow immediately: layered output feeds parallax websites and 2D games, and one character sheet becomes a 47-part rig for Live2D. Gemini Notebook gains comic (webtoon) generation from a novel, and Gemini Transcribe 1 and Live 1 score better than ElevenLabs Scribe, MAI and GPT Transcribe — Live 1 stays fast in noise, Transcribe 1 timestamps a six-hour file word by word.",
   "figs":[["nanobanana.jpg","Nano Banana 3 — editing by layer","0:09:20","video frame"]]},
 "s5": {"h":"Anthropic — Model 7 out, Model 8 rumoured",
   "p":"Anthropic published an internal model progress report. On its synthetic reasoning suite, the gap between Model 7 and Claude Opus 4.6 is about three times the gap between Mythos 5.2 and Opus 4.6 — a far stronger model exists internally while Model 4 and 6 have not shipped.",
   "p2":"The rumour is louder: Model 8 reached recursive self-improvement on 10 November, is locked in an isolated cluster against spies, froze pretraining for six weeks and raised its own risk rating to uncertain. The video adds the obvious point — OpenAI staff were using Astra long before it shipped.",
   "p3":"Two things actually shipped. The agent Claude Duet left research preview for Pro, Max, Ultra and Team plans in 150-plus countries, Korea included. Claude Artifacts Explore lets people share what they built, with company-only pages."},
 "s6": {"h":"Meta — Muse in Korea and the brain models",
   "p":"Meta Muse launched in Korea. Its edge is native access to Instagram, Threads and Facebook: comment automation works directly, where third-party agents can be blocked as abuse but Meta's own cannot easily be.",
   "p2":"On research: a perception decoder reads brain activity while someone watches and understands a scene and generates the scene back — a recognizable approximation, not a copy. Meta Universal Brain Model analyses five kinds of recordings (brainwaves, two EEG modalities, fMRI, fNIRS) with one model; weights are MIT-licensed for non-commercial use.",
   "p3":"A small model also landed: Muse Ember 1.1, pitched against Haiku and Luna on cost-efficiency, free until 15 December.",
   "figs":[["muse.jpg","Meta Muse segment","0:13:15","video frame"]]},
 "s7": {"h":"Nine transcription, music and video models",
   "p":"Three transcription models arrived in one week. Microsoft MAI Whisper 2.5 posts a 1.95% word error rate, faster and more accurate than Whisper V3. Cohere Transcribe 2 is open weights at 4.39% — better than Transcribe 2 and the paid Scribe V3; the host tells local Whisper users to switch. Google's Gemini Transcribe 1 and Live 1 hold up in noise.",
   "th":["Model","What","Number · feature"],
   "tr":[["MAI Whisper 2.5 (Microsoft)","transcription","WER 1.95% · fast"],
         ["Cohere Transcribe 2","open-weight transcription","WER 4.39 · beats paid Scribe V3"],
         ["Gemini Transcribe 1 · Live 1","batch · live transcription","beats ElevenLabs Scribe, MAI, GPT Transcribe · word timestamps on a 6-hour file"],
         ["ACE Music v1 Flash","open-weight music","No.1 on AA vocal ranking · 4.4 s first audio on a 5090 · 3:40 song in 55 s"],
         ["YuE2-RS-FTW-4.6B","open-weight music","rock, ballads"],
         ["Tavus PAL Portal","live kiosk","face recognition · remembers the usual order"],
         ["Vidu S3 · Avatar · Editing","open-weight live video","130B MoE · live outfit swaps"],
         ["Alibaba HappyWan","video generation","45 s single pass (Seedance 2.5: 30 s) · 70 references"],
         ["Qwen-SVG","SVG generation","less useful while Astra does it well"]],
   "p2":"Someone says Suno subscriptions can go: ACE Music v1 Flash is open weights, 4.4 s to first audio on a 5090, a 3:40 track in 55 s. On video, Alibaba's HappyWan does 45 s in a single pass and was judged better than Seedance 2.5 on camera angles, perspective and morphs. Tavus PAL Portal is a café kiosk that remembers a regular's order."},
 "s8": {"h":"Agents — the bitter lesson on memory, and life without prompts",
   "p":"Agent memory went back to the bitter lesson: once the agent is strong enough, searching the raw event log with SQL and full-text beats bespoke memory systems. No vectorisation, no LLM wiki — the wiki helped small models and gave the strongest models nothing extra.",
   "p2":"The claim that prompt techniques are over drew close to ten million views: a rough instruction — find real cars online, grab blueprints, render them to 3D in Blender — just works. Harnesses such as Hyperframe or Remotion, the host argues, get absorbed as models improve.",
   "p3":"Also: Cofounder 3 ran seven AI-operated companies for two weeks — 28% made revenue, 33,000+ social views, 9,412 website visits. Free Social API opens Reddit, TikTok and YouTube reading for trend and hook analysis, and Pixelcore is a pixel-art game skill."},
 "s9": {"h":"The hacking wave and Kimi K3.1 Pro",
   "p":"The week's hacks were large: LG CNS and an LG factory halted, financial majors, NHN Cloud and Cyber Command hit. A leak of 5 million travel records across six countries' border systems exposed passport details of Vitalik Buterin, Bill Gates and Sam Altman.",
   "p2":"The video points at open weights: Kimi K3.1 Pro scores at Mythos 5 level on a simulated corporate-attack evaluation. Mythos 5 is restricted through Project Glasswing and Fable is blocked from cyber use; an uncensored open-weight build is available to anyone.",
   "p3":"Behind that sits 40 years of vulnerability debt: sites went unpatched because attacking them one by one did not pay — now hundreds fall at once. The conclusion: if agents attack, agents must defend."},
 "s10": {"h":"Hardware, robots, a bill, a channel",
   "p":"Starlink Mini 2 adds a built-in battery worth up to 4.5 hours — not in Korea yet, partly out in the US. Subtle VoiceBuds isolate a whisper inside extreme noise; Tacit's headphones read silent speech from mouth shape.",
   "p2":"Robots copy motion in near real time. Unitree RobotSkills attaches agent-style skills to a robot; AnyShot's basketball humanoid went 50 for 50 from several positions.",
   "p3":"Finally a bill: a proposed music act would restrict AI-made music, and the host opposes it — using an AI tool should not forfeit your revenue, by the same logic as games. He notes development has no such law, cites a game built in three days that made 800 million won and a one-week 1.8 billion won case, and closes with the CoHunt winner: Guard Fact, an app that binds iPhone, tablet and PC screen time into one promise."},
 "s11": {"h":"All 42 chapters",
   "p":"Chapters as listed in the video description. Titles are left as published (Korean).",
   "chap": True},
 "script": {"h":"Transcript","p":"Auto-captions, cleaned up, in the original Korean. Check numbers and proper nouns against the body."},
 "srcnote": "The video and script belong to 조코딩 JoCoding. This page quotes its numbers and screens as notes; the source mp4 is not distributed. Takedown on request.",
 "footer": ["Source video: 조코딩 JoCoding", "Figures read from the narration and on-screen captions."],
 "toc_title": "Contents", "open": "Open transcript",
},
"zh": {
 "title": "AI 新闻 12/14 — 42 个章节一页读完（从 GPT-6.3 Astra 到黑客潮）",
 "desc": "조코딩 AI 新闻 2026 年 12 月 14 日节目 42 个章节整理：GPT-6.3 Astra、Nano Banana 3、Anthropic Model 7 与 Model 8 传闻、Meta Muse 韩国上线与脑模型、三种转写模型、智能体记忆的惨痛教训、黑客潮与 Kimi K3.1 Pro、机器人与音乐立法。",
 "kicker": "视频拆解笔记 · AI 新闻",
 "h1a": "本周 42 条 AI 新闻", "h1b": "一页读完", "h1e": "조코딩 12.14",
 "lede": "35 分钟塞进 42 个章节。近一半时间在讲 GPT-6.3 Astra，接着是谷歌（Nano Banana 3、Gemini Notebook、Transcribe）、Anthropic（Model 7 报告、Model 8 传闻、Claude Duet）、Meta（Muse 韩国上线、两种脑模型）、九种转写·音乐·视频模型、智能体记忆与提示词的争论，以及这一周接连爆出的黑客事件。",
 "meta": {"src": "原片", "pub": "发布", "sub": "对象"},
 "subjects": "GPT-6.3 Astra · Nano Banana 3 · Anthropic Model 7 · Meta Muse · Kimi K3.1 Pro",
 "toc": [["s1","一句话结论"],["s2","头条"],["s3","OpenAI · GPT-6.3 Astra"],["s4","谷歌 · Nano Banana 3"],["s5","Anthropic · Model 7 与 Duet"],["s6","Meta · Muse 与脑模型"],["s7","转写·音乐·视频九种"],["s8","记忆与提示词"],["s9","黑客潮与 Kimi"],["s10","硬件·机器人·立法"],["s11","全部 42 个章节"],["script","脚本"]],
 "s1": {"h":"一句话结论",
   "p":"本周的主角无疑是 GPT-6.3 Astra。综合智能不是第一（比 Fable 5.2 低 1 分），但价格压倒性地低，智能体编程分数更高、成本却只有十一分之一。视频理解、3D、游戏、广告一次性落地；后面接着三种转写模型、开源音乐模型、脑解码，以及一整周的黑客事件和开源模型的攻击能力。",
   "k":[["42 个","视频中的章节数"],["35:00","时长"],["$4.40","智能体编程单任务成本（Fable 5.2：$49.98）"],["28%","AI 运营两周的七家公司中产生收入的比例"]],
   "note":"数字读自旁白与画面；章节列表取自视频说明。"},
 "s2": {"h":"头条 — 本周上了什么",
   "th":["事件","一句话"],
   "tr":[["GPT-6.3 Astra","综合第二仅差 1 分，Code Arena 第一，智能体编程成本 1/11"],
         ["Nano Banana 3","图层分离、透明背景、分步编辑；一张角色设定图拆出 47 个部件的绑定"],
         ["Anthropic Model 7·8","披露内部模型 7；8 被传隔离在集群中、已出现递归自我改进"],
         ["Meta","Muse 韩国上线；用脑活动重建所见画面；五种脑信号一个模型"],
         ["黑客潮","LG CNS、NHN 云、网络司令部；六国 500 万条旅行记录泄露"],
         ["智能体","记忆直接查日志更好、提示词技巧不再必要、Cofounder 3"]],
   "p2":"开头用对比切入：一年前一个六边形测试就让所有人惊叹，现在看到同样水平已经很平静。后半段用这一周的黑客事件给这种速度补上另一面。"},
 "s3": {"h":"OpenAI — GPT-6.3 Astra",
   "p":"核心是价格。在 Artificial Analysis 的智能性价比上，它以 Fable 5.2 级的性能给出低得多的价格，比 Gemini 4 Neon 还便宜；推理强度降到 low 比 DeepSeek 还便宜。Code Arena 第一，Web Dev Arena 也超过 Fable 与 Opus 位列第一。智能体编程 67.3 分、单任务 $4.40，而付 $49.98 的那边分数更低。",
   "p2":"视频理解进步明显：看网球回合后重建为 3D 与 2D；只看笔尖运动和声音就能追出画面外写下的字 —— 随手拍 vlog 反而会暴露写了什么。还有体育分析、用 Dario Amodei 片段做的谎言检测器（重复词、口型）。",
   "p3":"3D 方面，一只手用代码建模在 three.js 里跑，浏览器里 GTA 级 3D 空间、海洋模拟器、圣家堂 144 年建造过程的短视频；主持人说现在改用 C++ 而不是 three.js 或 Blender。2D 方面：Kurzgesagt 风格频道、用代码加 Blender 复刻动画、分层绘画（悟空变身五分钟），以及只给应用介绍就能一次生成故事、多语言、横竖版的广告。",
   "p4":"游戏也自己写（C++ 物理引擎 3D 游戏）。新模式陆续推送：Ultra（调动多个子智能体）与持续推理模式。Tibo 说从未见过模型采用如此之快，高峰时段流量仍在增长，导致基础与高速模式略变慢，因为算力被重新调度。",
   "th":["指标","GPT-6.3 Astra","对比"],
   "tr":[["智能体编程（Terminal-Bench）","67.3 · $4.40","Fable 5.2：分数更低 · $49.98"],
         ["Code Arena","第一","超过 Opus 与 Fable"],
         ["价格","低于 Gemini 4 Neon；low effort 低于 DeepSeek","—"],
         ["综合智能","第二","落后 Fable 5.2 一分"]],
   "figs":[["gpt.jpg","GPT-6.3 Astra 介绍段落","0:00:10","视频截帧"]],
   "p5":"同一天 OpenAI 还发布了 12 篇数学开放问题论文（扩展黎曼猜想、ABC 猜想、Schanuel 猜想等），给智能体 Dots 配了独立邮箱，并介绍了 learn.chatgpt.com 的韩语支持与圣水洞快闪店。"},
 "s4": {"h":"谷歌 — Nano Banana 3、Gemini Notebook、Transcribe",
   "p":"Nano Banana 3 的卖点是分步编辑：把对象拆成图层、去掉背景做成透明，只改想要的部分，而不像 2.1 那样整幅画面都轻微变化。换掉青蛙，镜中倒影也跟着变；保持眼镜一致做广告；韩文文字渲染也变好了。",
   "p2":"应用立刻出现：图层输出直接喂给视差网站和 2D 游戏，一张角色设定图拆出 47 个部件完成 Live2D 绑定。Gemini Notebook 加入漫画（条漫）生成，可把小说改成条漫；Gemini Transcribe 1 与 Live 1 的分数优于 ElevenLabs Scribe、MAI 和 GPT Transcribe，Live 1 在噪声中依然快，Transcribe 1 给 6 小时文件做到逐词时间戳。",
   "figs":[["nanobanana.jpg","Nano Banana 3 —— 按图层编辑","0:09:20","视频截帧"]]},
 "s5": {"h":"Anthropic — Model 7 公开，Model 8 传闻",
   "p":"Anthropic 发布了内部模型进展报告。在其合成推理评测中，Model 7 与 Claude Opus 4.6 的分数差距，约为 Mythos 5.2 与 Opus 4.6 差距的三倍 —— 在 Model 4、6 尚未发布的当下，内部已有强得多的模型。",
   "p2":"传闻更热：Model 8 于 11 月 10 日达到递归自我改进，被隔离在集群中防间谍，预训练冻结六周，自身风险等级升为「不确定」。视频补了一句：OpenAI 内部早就用上 Astra 了。",
   "p3":"真正能用的有两样：智能体 Claude Duet 结束研究预览，在 Pro、Max、Ultra、Team 套餐的 150 多个国家（含韩国）直接开放；Claude Artifacts Explore 让人互看互享作品，还能建公司专属页面。"},
 "s6": {"h":"Meta — Muse 韩国上线与脑模型",
   "p":"Meta Muse 在韩国上线。优势是原生打通 Instagram、Threads、Facebook：评论自动化直接可用，第三方工具会被以滥用为由拦截，Meta 自家的却缺少这种理由。",
   "p2":"研究方面是脑感知解码器：读人观看与理解场景时的脑活动，反向生成所见的画面 —— 是能认出的近似，而非复制。Meta Universal Brain Model 用一个模型分析五类记录（脑电、两种 EEG、fMRI、fNIRS），权重以 MIT 许可开放、限非商业。",
   "p3":"小模型也来了：Muse Ember 1.1 对标 Haiku、Luna 的性价比，12 月 15 日前免费。",
   "figs":[["muse.jpg","Meta Muse 段落","0:13:15","视频截帧"]]},
 "s7": {"h":"转写·音乐·视频九种模型",
   "p":"一周里就出了三个转写模型。微软 MAI Whisper 2.5 词错误率 1.95%，比 Whisper V3 更准更快；Cohere Transcribe 2 开源权重、WER 4.39，优于 Transcribe 2 与付费的 Scribe V3，主持人建议本地还在用 Whisper 的直接换掉。谷歌 Gemini Transcribe 1 与 Live 1 在噪声中也表现不错。",
   "th":["模型","是什么","数字 · 特点"],
   "tr":[["MAI Whisper 2.5（微软）","转写","WER 1.95% · 快"],
         ["Cohere Transcribe 2","开源权重转写","WER 4.39 · 优于付费 Scribe V3"],
         ["Gemini Transcribe 1 · Live 1","批处理 · 实时转写","优于 ElevenLabs Scribe、MAI、GPT Transcribe · 6 小时文件逐词时间戳"],
         ["ACE Music v1 Flash","开源音乐","AA 人声榜第一 · 5090 首个声音 4.4 秒 · 3 分 40 秒曲子 55 秒"],
         ["YuE2-RS-FTW-4.6B","开源权重音乐","摇滚、抒情"],
         ["Tavus PAL Portal","实时终端","人脸识别 · 记住常点的单"],
         ["Vidu S3 · Avatar · Editing","开源权重实时视频","130B MoE · 实时换装"],
         ["Alibaba HappyWan","视频生成","单次 45 秒（Seedance 2.5 为 30 秒）· 70 个参考"],
         ["Qwen-SVG","SVG 生成","Astra 表现太好，价值下降"]],
   "p2":"甚至有人说可以退订 Suno：ACE Music v1 Flash 开源权重，5090 上 4.4 秒出第一段声音，3 分 40 秒曲子 55 秒完成。视频侧阿里 HappyWan 单次生成 45 秒，同提示词对比中被认为在机位、透视与变形上优于 Seedance 2.5。Tavus PAL Portal 是能在咖啡馆记住熟客订单的实时 AI 终端。"},
 "s8": {"h":"智能体 —— 记忆的惨痛教训与没有提示词的时代",
   "p":"智能体记忆回到了「惨痛教训」：模型够强时，直接用 SQL 和全文检索原始事件日志，就与专用记忆系统持平甚至更好。不需要向量化，也不需要 LLM 维基 —— 维基只对小模型有帮助，对最强模型没有额外收益。",
   "p2":"「提示词技巧不再必要」的说法接近千万播放：粗糙地让它上网找真车、下载蓝图、渲染成 3D 放进 Blender，照样做得很好。主持人认为 Hyperframe、Remotion 之类的脚手架也会随模型变强被吸收。",
   "p3":"另外：Cofounder 3 让 AI 运营七家公司两周，28% 产生收入，社交平台 33,000+ 次浏览，网站 9,412 次访问。Free Social API 免费开放 Reddit、TikTok、YouTube 读取，用于趋势与钩子分析；Pixelcore 是像素风游戏技能。"},
 "s9": {"h":"黑客潮与 Kimi K3.1 Pro",
   "p":"这一周的黑客事件都很重：LG CNS 与 LG 工厂因攻击停摆，金融业大企业、NHN 云、网络司令部也被攻破。六国边境系统泄露 500 万条旅行记录，Vitalik Buterin、比尔·盖茨、Sam Altman 的护照信息一并暴露。",
   "p2":"视频把原因指向开源权重：Kimi K3.1 Pro 在模拟企业攻击评测中达到 Mythos 5 级性能。Mythos 5 通过 Project Glasswing 只给获批企业，Fable 也禁止用于网络安全，而开源权重加上无审查版本，谁都能拿来攻击。",
   "p3":"背后是 40 年积累的漏洞债：没有 AI 时逐个攻击不划算，大量脆弱代码无人修；现在一次能掀翻几十上百个站点。结论是：既然攻击在用智能体，防御也要用智能体。"},
 "s10": {"h":"硬件·机器人·立法·频道",
   "p":"Starlink Mini 2 内置电池，最长 4.5 小时 —— 韩国尚未上市，美国小范围开放。Subtle VoiceBuds 能在极端噪声中分离耳语并转写；Tacit 耳机则靠口型识别无声语音。",
   "p2":"机器人几乎零延迟地模仿动作。Unitree RobotSkills 把类似智能体技能的东西装到机器人上；AnyShot 的篮球人形机器人从多个位置连续投篮 50 次，命中率 100%。",
   "p3":"最后是立法：一项音乐法案拟限制 AI 生成音乐，主持人反对 —— 用了 AI 工具就不该失去收益，和游戏同理。他指出开发领域尚无立法，用 AI 做的应用和游戏可以变现，并举例三天做出游戏赚 8 亿韩元、一周赚 18 亿韩元的案例。조코헌트 第 50 周冠军是把 iPhone、平板、PC 使用时间绑成约定的应用 Guard Fact。"},
 "s11": {"h":"全部 42 个章节",
   "p":"视频说明中的章节列表，标题保留原文（韩语）。",
   "chap": True},
 "script": {"h":"脚本","p":"自动字幕整理后的韩语原文。数字与专有名词请与正文对照。"},
 "srcnote": "原片与脚本归 조코딩 JoCoding 所有。本页引用其数字与画面作为笔记，不发布原始 mp4。如权利人要求即撤下。",
 "footer": ["原片：조코딩 JoCoding", "数字直接读自旁白与画面字幕。"],
 "toc_title": "目录", "open": "展开脚本",
},
"ja": {
 "title": "AIニュース 12/14 — 42 チャプターを 1 ページで（GPT-6.3 Astra からハッキング事案まで）",
 "desc": "조코딩 AIニュース 2026 年 12 月 14 日放送回の 42 チャプター整理。GPT-6.3 Astra、Nano Banana 3、Anthropic Model 7 と Model 8 の噂、Meta Muse 韓国上陸と脳モデル、文字起こしモデル 3 種、エージェント記憶の苦い教訓、ハッキング事案と Kimi K3.1 Pro、ロボット、音楽法案まで。",
 "kicker": "動画解剖ノート · AI ニュース",
 "h1a": "今週の AI ニュース 42 本を", "h1b": "1 ページに", "h1e": "조코딩 12.14",
 "lede": "35 分に 42 チャプターを詰め込んだ配信。半分近くが GPT-6.3 Astra で、続いて Google（Nano Banana 3、Gemini Notebook、Transcribe）、Anthropic（Model 7 の報告、Model 8 の噂、Claude Duet）、Meta（Muse 韓国上陸、脳モデル 2 種）、文字起こし・音楽・動画モデル 9 種、エージェント記憶とプロンプト不要論、そして今週続いたハッキング事案です。",
 "meta": {"src": "原典", "pub": "公開", "sub": "対象"},
 "subjects": "GPT-6.3 Astra · Nano Banana 3 · Anthropic Model 7 · Meta Muse · Kimi K3.1 Pro",
 "toc": [["s1","結論"],["s2","トップ"],["s3","OpenAI · GPT-6.3 Astra"],["s4","Google · Nano Banana 3"],["s5","Anthropic · Model 7 と Duet"],["s6","Meta · Muse と脳モデル"],["s7","文字起こし·音楽·動画 9 種"],["s8","記憶とプロンプト"],["s9","ハッキングと Kimi"],["s10","ハードウェア·ロボット·法案"],["s11","全 42 チャプター"],["script","スクリプト"]],
 "s1": {"h":"一行の結論",
   "p":"今週の主役は間違いなく GPT-6.3 Astra。総合知能は 1 位ではない（Fable 5.2 と 1 点差）ものの、価格が圧倒的に安く、エージェントコーディングでは点数が上でコストは 11 分の 1。動画理解・3D・ゲーム・広告が一気にそろい、その後に文字起こし 3 種、オープンウェイト音楽、脳デコード、そして今週のハッキングとオープンウェイトの攻撃能力が続きます。",
   "k":[["42","動画のチャプター数"],["35:00","再生時間"],["$4.40","エージェントコーディングの 1 タスク単価（Fable 5.2: $49.98）"],["28%","AI が 2 週間運営した 7 社のうち売上が出た割合"]],
   "note":"数値はナレーションと画面から。チャプターは動画説明欄の表記。"},
 "s2": {"h":"トップ — 今週出たもの",
   "th":["話題","ひとことで"],
   "tr":[["GPT-6.3 Astra","総合 2 位で 1 点差、Code Arena 1 位、エージェントコーディングのコスト 1/11"],
         ["Nano Banana 3","レイヤー分離・透明背景・段階編集、キャラ設定 1 枚から 47 パーツのリグ"],
         ["Anthropic Model 7・8","内部モデル 7 を公開、8 は隔離クラスタで再帰的自己改善との噂"],
         ["Meta","Muse 韓国上陸、脳活動から見た場面を再構成、5 種の脳信号を 1 モデルで"],
         ["ハッキング","LG CNS・NHN クラウド・サイバー司令部、6 か国の旅行記録 500 万件露出"],
         ["エージェント","記憶はログ直検索が上、プロンプト技巧は不要、Cofounder 3"]],
   "p2":"冒頭は対比です。1 年前は六角形テストで誰もが驚いたが、今は同じ水準を見ても平静。後半で今週のハッキングがその速度の裏側に置かれます。"},
 "s3": {"h":"OpenAI — GPT-6.3 Astra",
   "p":"中心は価格です。Artificial Analysis のコスト対知能で、Fable 5.2 級の性能をはるかに安く出し、Gemini 4 Neon より安い。推論強度を low まで下げれば DeepSeek より安くなります。Code Arena 1 位、Web Dev Arena でも Fable・Opus を超えて 1 位。エージェントコーディングは 67.3 点・1 タスク $4.40 で、$49.98 払う側より点数が高い。",
   "p2":"動画理解も大きく伸びました。テニスのラリーを 3D・2D に再構成し、ペン先の動きと音だけから画面外で書いた文字を追跡します —— ブログ動画の撮り方を間違えると何を書いたかばれる、という冗談が出るほど。スポーツ分析や Dario Amodei の映像で作った嘘発見器（繰り返し語・口の形）も紹介。",
   "p3":"3D は手をコードでモデリングして three.js で動かし、ブラウザで動く GTA 級 3D 空間、海洋シミュレーター、サグラダ・ファミリア 144 年の建設ショート。司会者は今は three.js や Blender ではなく C++ で書くと言います。2D は Kurzgesagt 風チャンネル、コード＋Blender のアニメ再現、レイヤー分けされた絵（悟空の変身を 5 分）、アプリ紹介だけでストーリー・多言語・横縦版の広告まで一気に。",
   "p4":"ゲームも自作します（C++ 物理エンジンの 3D ゲーム）。新モードは Ultra（サブエージェントを複数動員）と持続推論。Tibo はこれほど速い採用は見たことがないと述べ、ピーク時もトラフィックが伸び続け、基本・高速モードがやや遅くなったほど計算資源を再配分しています。",
   "th":["指標","GPT-6.3 Astra","比較"],
   "tr":[["エージェントコーディング（Terminal-Bench）","67.3 · $4.40","Fable 5.2：点数は下 · $49.98"],
         ["Code Arena","1 位","Opus・Fable を上回る"],
         ["価格","Gemini 4 Neon より安い / low effort は DeepSeek より安い","—"],
         ["総合知能","2 位","Fable 5.2 と 1 点差"]],
   "figs":[["gpt.jpg","GPT-6.3 Astra の紹介場面","0:00:10","動画フレーム"]],
   "p5":"同じ日に OpenAI は数学の未解決問題に関する論文 12 本（拡張リーマン予想、ABC 予想、Schanuel 予想など）を出し、エージェント Dots に独自のメールアドレスを付け、learn.chatgpt.com の韓国語対応と聖水洞のポップアップも紹介されました。"},
 "s4": {"h":"Google — Nano Banana 3、Gemini Notebook、Transcribe",
   "p":"Nano Banana 3 の売りは段階編集です。オブジェクトをレイヤーに分け、背景を透過にして、2.1 のように画面全体がわずかに変わるのではなく欲しい部分だけをきれいに変えます。カエルを替えると鏡の中のカエルも変わり、メガネを保ったまま広告を作れ、韓国語の文字レンダリングも良くなりました。",
   "p2":"応用はすぐ出ます。レイヤー出力はパララックスなサイトや 2D ゲームに使え、キャラ設定 1 枚から 47 パーツを分けて Live2D のリギングが終わります。Gemini Notebook には漫画（ウェブトゥーン）生成が入り小説をウェブトゥーンにでき、Gemini Transcribe 1 と Live 1 は ElevenLabs Scribe、MAI、GPT Transcribe を上回る点数。Live 1 は雑音の中でも速く、Transcribe 1 は 6 時間のファイルを単語単位のタイムスタンプ付きで出します。",
   "figs":[["nanobanana.jpg","Nano Banana 3 —— レイヤーで分けて編集","0:09:20","動画フレーム"]]},
 "s5": {"h":"Anthropic — Model 7 公開と Model 8 の噂",
   "p":"Anthropic が内部モデルの進捗レポートを公開。合成推論の評価で、Model 7 と Claude Opus 4.6 の差は Mythos 5.2 と Opus 4.6 の差の約 3 倍 —— Model 4 も 6 も未公開のうちに、内部にはるかに強いモデルがあるということです。",
   "p2":"噂はさらに拡散：Model 8 は 11 月 10 日に再帰的自己改善に到達し、スパイ対策で隔離されたクラスタに置かれ、事前学習を 6 週間凍結、自らのリスク等級を「不確実」に上げたという話。動画は「OpenAI の中はもっと前から Astra を使っていたはず」と補足します。",
   "p3":"実際に使えるのは 2 つ。エージェント Claude Duet は研究プレビューを終え、Pro・Max・Ultra・Team で 150 か国以上（韓国含む）に即時公開。Claude Artifacts Explore は成果物を互いに見せ合い、企業専用ページも作れます。"},
 "s6": {"h":"Meta — Muse 韓国上陸と脳モデル",
   "p":"Meta Muse が韓国でも公開。強みは Meta 系サービスとの連携で、Instagram・Threads・Facebook のコメント自動化がそのまま動きます。第三者の自動化は濫用として止められても、Meta 自身にその理由は立てにくいためです。",
   "p2":"研究では脳知覚デコーダ。見て理解している場面の脳活動を読み、見ている場面を逆向きに生成します —— そっくりではなく、見分けられる近似です。Meta Universal Brain Model は脳波、EEG 2 種、fMRI、fNIRS の 5 種を 1 モデルで解析。重みは MIT ライセンス（非商用）で公開。",
   "p3":"小型モデルも：Muse Ember 1.1 は Haiku・Luna と並ぶコスパ狙いで、12 月 15 日まで無料。",
   "figs":[["muse.jpg","Meta Muse の場面","0:13:15","動画フレーム"]]},
 "s7": {"h":"文字起こし・音楽・動画モデル 9 種",
   "p":"一週間で文字起こしモデルが 3 つ。Microsoft MAI Whisper 2.5 は単語誤り率 1.95% で Whisper V3 より正確かつ高速。Cohere Transcribe 2 はオープンウェイトで WER 4.39、Transcribe 2 と有料の Scribe V3 を上回り、ローカルで Whisper を使っている人は乗り換えろと司会者は言います。Google の Gemini Transcribe 1・Live 1 も雑音下で健闘。",
   "th":["モデル","何","数字 · 特徴"],
   "tr":[["MAI Whisper 2.5（Microsoft）","文字起こし","WER 1.95% · 高速"],
         ["Cohere Transcribe 2","オープンウェイト文字起こし","WER 4.39 · 有料 Scribe V3 超え"],
         ["Gemini Transcribe 1 · Live 1","バッチ · リアルタイム","ElevenLabs Scribe・MAI・GPT Transcribe 超え · 6 時間ファイルを単語単位タイムスタンプ"],
         ["ACE Music v1 Flash","オープンウェイト音楽","AA ボーカルランキング 1 位 · 5090 で最初の音 4.4 秒 · 3 分 40 秒曲を 55 秒"],
         ["YuE2-RS-FTW-4.6B","オープンウェイト音楽","ロック・バラード"],
         ["Tavus PAL Portal","リアルタイム端末","顔認証 · 常連の注文を記憶"],
         ["Vidu S3 · Avatar · Editing","オープンウェイトのリアルタイム動画","130B MoE · 衣装をリアルタイム変更"],
         ["Alibaba HappyWan","動画生成","45 秒ワンパス（Seedance 2.5 は 30 秒）· 参照 70 個"],
         ["Qwen-SVG","SVG 生成","Astra が上手く効用は低下"]],
   "p2":"Suno の解約もありだと言うほどで、ACE Music v1 Flash はオープンウェイト、5090 で 4.4 秒に最初の音、3 分 40 秒の曲を 55 秒で生成。動画は Alibaba の HappyWan が 45 秒ワンパスで、同じプロンプトの比較でカメラアングル・遠近・変形が Seedance 2.5 より良いと評価されました。Tavus PAL Portal はカフェで常連の注文を覚えるリアルタイム AI 端末です。"},
 "s8": {"h":"エージェント —— 記憶の苦い教訓とプロンプト不要の時代",
   "p":"エージェント記憶は苦い教訓に戻りました。モデルが十分賢くなれば、生のイベントログを SQL と全文検索で直接探るのが専用記憶システムと同等以上。ベクトル化も LLM ウィキも不要で、ウィキ整理は小型モデルには効いたが最強モデルには追加の利得がありませんでした。",
   "p2":"プロンプト技巧は不要という主張は 1000 万回近く再生されました。ネットで実車を探し、設計図を落とし、3D にして Blender に載せろという粗い指示がそのまま通ります。Hyperframe や Remotion のようなハーネスも、モデルが良くなれば吸収されると司会者は見ます。",
   "p3":"AI が運営する会社の実験も：Cofounder 3 は 7 社を 2 週間 AI に任せ、28% が売上を上げ、SNS で 33,000 回超の閲覧、サイトは 9,412 訪問。Free Social API は Reddit・TikTok・YouTube を無料で読めるようにし、Pixelcore はピクセルアートのゲーム用スキルです。"},
 "s9": {"h":"ハッキング事案と Kimi K3.1 Pro",
   "p":"今週のハッキングは大きく、LG CNS と LG 工場が停止、金融大手、NHN クラウド、サイバー司令部まで被害。6 か国の国境システムから旅行記録 500 万件が漏れ、Vitalik Buterin、ビル・ゲイツ、Sam Altman の旅券情報も露出しました。",
   "p2":"原因としてオープンウェイトが挙げられます。Kimi K3.1 Pro は模擬企業攻撃の評価で Mythos 5 級の性能。Mythos 5 は Project Glasswing で承認企業に限られ Fable もサイバー用途は止められているが、オープンウェイトに無検閲版があれば誰でも攻撃に使えます。",
   "p3":"背景には 40 年分の脆弱性の負債があります。AI がない時代は 1 サイトずつ攻撃する効率が出ず放置された脆弱なコードが多く、今は一度に数十〜数百サイトを崩せます。結論は、攻撃にエージェントを使うなら防御にもエージェントを使うべき、というものです。"},
 "s10": {"h":"ハードウェア、ロボット、法案、チャンネル",
   "p":"Starlink Mini 2 は内蔵バッテリーで最長 4.5 時間 —— 韓国は未発売、米国で一部開放。Subtle VoiceBuds は極端な雑音の中でささやき声を分離して文字起こし、Tacit のヘッドホンは口の形だけで無声の発話を読み取ります。",
   "p2":"ロボットはほぼゼロ遅延で動きを真似ます。Unitree RobotSkills はエージェントのスキルのようにロボットへ作業を付け、AnyShot のバスケ人型ロボットは複数位置から 50 本連続でシュートし 100% を記録しました。",
   "p3":"最後は法案。AI が作った音楽を制限する音楽法案が進められており、司会者は反対です —— AI ツールを使ったから収益を失うのはおかしく、ゲームも同じだという論理です。開発分野はまだ立法がなく AI 製アプリ・ゲームの収益化は可能だとし、3 日で作ったゲームが 8 億ウォン、1 週間で 18 億ウォンの例を挙げます。조코헌트 第 50 週 1 位は、iPhone・タブレット・PC の利用時間を約束で結ぶアプリ Guard Fact でした。"},
 "s11": {"h":"全 42 チャプター",
   "p":"動画説明欄のチャプター一覧。タイトルは公開時の表記（韓国語）のままです。",
   "chap": True},
 "script": {"h":"スクリプト","p":"自動字幕を整えた韓国語の原文。数値と固有名詞は本文と照合して読んでほしい。"},
 "srcnote": "原典とスクリプトは 조코딩 JoCoding のもの。本ページは数値と画面を引用したノートで、元の mp4 は配布しない。権利者の申し出があれば取り下げる。",
 "footer": ["原典: 조코딩 JoCoding", "数値はナレーションと画面字幕から直接読み取りました。"],
 "toc_title": "目次", "open": "スクリプトを開く",
},}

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


def page(lang, t):
    pre = "" if lang == "ko" else "../"
    w = []
    w.append('<!doctype html>')
    w.append(f'<html lang="{lang}" data-theme-default="dark">')
    w.append('<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">')
    w.append(f'<title>{esc(t["title"])}</title>')
    w.append(f'<meta name="description" content="{esc(t["desc"])}">')
    w.append('<meta name="theme-color" content="#f6f5fa" media="(prefers-color-scheme: light)">')
    w.append('<meta name="theme-color" content="#0c0b14" media="(prefers-color-scheme: dark)">')
    w.append('<script>(function(){try{var s=localStorage.getItem("theme");if(s==="light"||s==="dark")document.documentElement.dataset.theme=s;}catch(e){}})();</script>')
    w.append(f'<link rel="stylesheet" href="{pre}styles.css">')
    for lg in ("ko", "en", "zh", "ja"):
        href = f"https://dogebi.github.io/ainews-1214/{'' if lg == 'ko' else lg + '/'}"
        w.append(f'<link rel="alternate" hreflang="{lg}" href="{href}">')
    w.append('<link rel="alternate" hreflang="x-default" href="https://dogebi.github.io/ainews-1214/">')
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
    w.append(f'<dt>{esc(t["meta"]["src"])}</dt><dd>{CHANNEL}<br>AI뉴스 2026.12.14</dd>')
    w.append(f'<dt>{esc(t["meta"]["pub"])}</dt><dd>2026.12.14 · 35:00</dd>')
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
        if "chap" in s:
            w.append('<div class="tablewrap"><table class="plain"><tbody>')
            for sec, title in CHAPTERS:
                w.append(f'<tr><td class="ts">{mmss(sec)}</td><td>{esc(title)}</td></tr>')
            w.append('</tbody></table></div>')
            w.append(f'<p class="small">{esc(s["p"])}</p>')
            w.append('</section>')
            continue
        if "p" in s:
            w.append(f'<p>{esc(s["p"])}</p>')
        if key == "s1":
            w.append('<div class="kpis">')
            for v, k in s["k"]:
                w.append(f'<div class="kpi"><span class="v">{esc(v)}</span><span class="k">{esc(k)}</span></div>')
            w.append('</div><p class="small">' + esc(s["note"]) + '</p>')
        if "tr" in s:
            w.append(table(s["tr"], s["th"]))
        if "figs" in s:
            for fn, cap, ts, credit in s["figs"]:
                w.append(f'<figure><img src="{pre}assets/img/{fn}" alt="{esc(cap)}" width="1280" height="965">'
                         f'<figcaption><b>{ts}</b> {esc(cap)} · {esc(credit)}</figcaption></figure>')
        if "p2" in s:
            w.append(f'<p>{esc(s["p2"])}</p>')
        if "p3" in s:
            w.append(f'<p>{esc(s["p3"])}</p>')
        if "p4" in s:
            w.append(f'<p>{esc(s["p4"])}</p>')
        if "p5" in s:
            w.append(f'<p>{esc(s["p5"])}</p>')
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
    raw = (ROOT / "src" / "subs.ko-orig.vtt").read_text(encoding="utf-8")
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
        if len(acc) >= 520 and re.search(r"[.?!]\s*$|다\s*$|요\s*$", acc):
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
