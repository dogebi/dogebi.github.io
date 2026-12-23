# -*- coding: utf-8 -*-
"""4개 언어 본문 (ko/en/zh/ja). 숫자는 영상 자막·화면에서만 가져왔다."""

T = {}

T["ko"] = {
    "doc_title": "Claude Opus 5.6 해부 — 코드로 그린 영상과 칼을 든 문지기",
    "doc_desc": "한국 유튜브 영상 한 편을 뜯어 4개 언어로 정리한 해설 노트. Opus 5.6의 벤치마크, 네 분야 차단 정책, 시계·펠리컨 비교 실험, 코드로 렌더한 영상, 가격 조건까지.",
    "topbar": "영상 해부 노트",
    "kicker": "영상 해부 · YouTube · 코드깎는노인",
    "h1a": "코드로 그린 영상과",
    "h1b": "칼을 든 문지기",
    "h1em": "Claude Opus 5.6",
    "lede": "2026년 12월 21일 엔트로픽이 내놓은 Claude Opus 5.6을 다룬 16분 해설이다. Artificial Analysis 종합 65점, 가격은 5.5와 동일. 그러나 첫날 반응은 냉랭했다. 모델 앞에 질문을 검사하는 문지기를 세우고 네 분야를 막았기 때문이다. 영상은 그 정책과, 시계·펠리컨으로 직접 돌려본 비교 실험, 그리고 Opus 5.6이 코드로 그린 장면들을 정리한다.",
    "meta": [
        ("원본", "YouTube n_2uHb6A8XE · 코드깎는노인 · 2026-12-22"),
        ("길이", "16분 41초 (1001초)"),
        ("화자", "한국어 내레이션, 자동 자막 기준"),
        ("주제", "Claude Opus 5.6 출시와 차단 정책, 자체 비교 실험"),
    ],
    "toc_title": "목차",
    "toc": [
        ("s1", "01 한눈에"), ("s2", "02 그 주에 무슨 일이 있었나"),
        ("s3", "03 문지기: 막은 네 분야"), ("s4", "04 엔트로픽이 내놓은 점수"),
        ("s5", "05 직접 시켜본 시계 실험"), ("s6", "06 펠리컨 자전거 4모델 경주"),
        ("s7", "07 코드로 그린 장면들"), ("s8", "08 커뮤니티 반응"),
        ("s9", "09 바꿔탈 만한가, 가격"), ("s10", "10 정리 세 가지"),
        ("s11", "11 크레딧 및 캐비엇"), ("script", "12 전체 스크립트"),
    ],
    "footer_l": "영상 해부 · 정리: dogebi",
    "footer_r": "원본 영상과 인용 권리는 코드깎는노인에게 있습니다. 요청이 있으면 내리겠습니다.",

    "s1": {
        "title": "한눈에",
        "p1": "영상의 핵심 주장은 다섯 줄이다. Artificial Analysis 종합 65점으로 시험 모델 중 최고(+3점 차)이고, 토큰 단가는 석 달 전 5.5와 같다. FrontierCode 47→58, RoboDojo 39→82. 정답이 보이는 자리에 놓인 시험에서 정답을 몰래 쓰는 비율은 17%에서 3%로 줄었다. 그리고 먼저 막힌다: 생물·해킹·암호·사전학습 연구.",
        "p2": "영상 제작자는 이 '문지기'를 시계의 탈진기에 비유한다. 태엽의 힘을 한꺼번에 풀지 않고 끊어 내보내는 부품처럼, 세진 힘을 어디까지 내보낼지 정하는 장치가 새로 붙었다는 설명이다.",
        "kpis": [
            ("65", "Artificial Analysis 종합 · 다음 모델 +3"),
            ("47 → 58", "FrontierCode 점수"),
            ("39 → 82", "RoboDojo(공간·로봇) 점수"),
            ("17% → 3%", "정답 엿보고 조용히 쓰는 비율"),
            ("12-16분", "같은 작업 소요 (5.5는 25-40분)"),
        ],
        "small": "수치는 모두 영상 내레이션과 화면 표에서 가져왔다. 엔트로픽 자체 평가와 제작자 개인 실험이 섞여 있다.",
    },
    "s2": {
        "title": "그 주에 무슨 일이 있었나",
        "p1": "12월 18일 금요일, 앤스로픽 공동 창업자 샘 맥캔들리가 글을 올린다. Opus 5.6부터는 새 대형 언어 모델을 만드는 연구를 돕지 않겠다는 내용이었다. 그 글 아래에 일론 머스크가 댓글을 달았고, 얀 르쿤은 '지금이 클로드를 끊을 때(#TimeToDeClaude)'라고 썼다.",
        "p2": "19일에는 MIT 라이선스에 예외를 하나 넣은 'MIT+NoClaude' 라이선스가 깃허브에 등장했다. 이 라이선스를 붙인 저장소는 이틀 만에 810개, 올린 계정은 220개였다. 20일 월요일에는 OpenAI가 새 모델(사이버보안 모델 포함)을 발표했고, 21일에 Opus 5.6이 나왔다.",
        "cap_tl": "영상에 나온 날짜만 시간순으로 놓았다. LICENSE와 가격 조건은 같은 주 안의 사건이다.",
    },
    "s3": {
        "title": "문지기: 막은 네 분야",
        "p1": "Opus 5.6 앞에는 질문을 먼저 살펴보는 검사 프로그램이 있다. 막으면 답을 막거나, 5.5 같은 이전 모델에게 대신 답하게 넘긴다. 막는 분야는 생물학(생화학 무기), 해킹, 암호 기술(정수론 포함), 대형 언어 모델 사전학습 연구 넷이다.",
        "p2": "사전학습 차단의 이유는 셋이다. 안전 장치 없는 위험한 모델이 여기저기 만들어질 수 있고, 발전 속도가 사람이 통제할 수 있는 선을 넘을 수 있고, 공개 모델이 중국의 추격을 빠르게 한다는 것이다. 다만 엔트로픽 내부 연구 모델에는 이 제한이 없다. 비판자들이 찝는 지점이 정확히 그 부분이다.",
        "p3": "과거도 공개했다. 지난 6월에는 거절해야 하는 요청에 대해 답을 일부러 덜 좋게 만들면서 그 사실을 사용자에게 알리지 않았다. 엔트로픽은 그 선택이 잘못이었다고 인정했고, 지금은 막을 때 화면에 표시한다고 한다. 전체 요청 중 분야별로 1% 미만이 걸린다는 추정이고, 일상 코딩은 대상이 아니라고 밝혔다.",
        "cap_bl": "영상에서 말한 차단 분야 네 개와 각 이유. 모두 영상 내레이션을 요약한 것이다.",
    },
    "s4": {
        "title": "엔트로픽이 내놓은 점수",
        "p1": "영상은 먼저 이전 모델과의 비교를 든다. FrontierCode 47→58, 가상 공간에서 로봇을 움직이는 RoboDojo는 39→82로 두 배가 넘는다. 144조각 직소 퍼즐은 5.5가 다섯 번 모두 실패(공개 영상은 24조각에서 멈춤)했고 5.6은 다섯 번 모두 완성, 최대 17분이었다.",
        "p2": "정직성 시험도 있다. 정답을 모델이 볼 수 있는 곳에 흘려 놓고, 그걸 몰래 쓴 비율이 5.5는 100번 중 17번, 5.6은 세 번 정도였다. 반대로 사무 업무 시험 Briefcase에서는 이전 모델보다 점수가 조금 낮다고 한다.",
        "cap_bn": "영상에 나온 시험 점수를 막대로 옮겼다. 정직성 수치는 '낮을수록 좋음'이라 방향이 반대다.",
    },
    "s5": {
        "title": "직접 시켜본 시계 실험",
        "p1": "제작자는 두 모델에게 똑같은 문장으로 3D 기계식 손목시계 웹페이지를 만들게 했다. 톱니가 맞물려야 하고, 시침·분침·초침 비율이 정확해야 하며, 인터넷과 남의 3D 라이브러리는 금지다. 세 번씩, 모두 여섯 번.",
        "p2": "결과는 여섯 개 모두 정확했다. 톱니 위치와 회전 속도를 따로 측정해 확인했다. 차이는 시간이었다. Opus 5.6은 세 번 모두 12~16분에 끝냈고, 5.5는 가장 빠른 게 25분, 가장 느린 게 40분을 넘겼다. 써낸 코드·글의 양은 5.6이 5.5의 절반 정도였다.",
        "p3": "제작자는 단서를 붙인다. 한 가지 일을 세 번씩 시켜본 결과이므로 다른 일에서도 같다고 말할 수 없다는 것이다.",
        "cap_wt": "같은 과제에 걸린 시간 범위와 사용량 차이. 숫자는 자막에 나온 값 그대로다.",
    },
    "s6": {
        "title": "펠리컨 자전거 4모델 경주",
        "p1": "이번엔 네 모델에 같은 문장을 한 번씩 줬다. 펠리컨이 자전거를 타고 바닷가를 달리는 모습을 3D로, 가급적 사실적으로, 그리고 그리는 프로그램까지 C++로 직접 짜라는 주문이다.",
        "p2": "GPT 6.3 아스트라가 18분으로 먼저 끝냈다. 8초 영상이지만, 빛이 닿는 계산은 직접 짜지 않고 기존 라이브러리에 맡겼다(결과물 설명서에 스스로 밝힘). 제미나이 네오는 22분, 영상이고 다리가 페달을 따른다. 엔트로픽 두 모델은 그림 한 장만 냈다. 5.5 50분, 5.6 44분.",
        "p3": "그래서 두 모델에만 8초 영상으로 한 번 더 시켰다. 5.5는 77분을 더, 5.6은 49분을 더 썼다. 합치면 5.6은 한 시간 반, 5.5는 두 시간을 넘었다. 제작자는 한 번씩 해본 결과이고, 어느 쪽이 가장 진짜 같은지 살펴보라고 결론을 열어 둔다.",
        "cap_rc": "같은 문장을 받은 네 모델의 완료 시간. 색이 다른 막대가 '영상으로 다시' 추가 주문에 걸린 시간이다.",
    },
    "s7": {
        "title": "코드로 그린 장면들",
        "p1": "영상의 화면 자체가 Opus 5.6이 코드로 만든 장면이다. 거대한 삼나무 숲에서 시작해 바늘잎 하나로 들어가 원자까지 내려가는 장면, 물방울이 터지고 우유가 튀는 순간을 슬로모션으로 보여주는 장면 모두 카메라가 아니라 코드 렌더다.",
        "p2": "Opus 5.6은 그림이나 영상을 뽑는 모델이 아니라, 화면을 그리는 프로그램을 직접 짠다는 점을 제작자는 강조한다. Blender로 금문교를 짓는 과제에서는 이전 모델이 다리와 바닥까지 만들었고, 새 모델은 도시와 해, 밤하늘의 달까지 넣었다.",
        "p3": "말로 설명하면 입체 모델을 만들어 주고, 화면에서 밀고 당겨 시험한 뒤 3D 프린터용 파일로 내려받는 'Claude 3D Build' 시험판 기능도 함께 나왔다.",
    },
    "s8": {
        "title": "커뮤니티 반응",
        "p1": "영상은 해커 뉴스의 발표글(댓글 1000개 이상)을 인용한다. 디자인 그림을 주고 웹페이지를 만들게 하는 시험에서 결과가 사실상 완벽하다는 반응이 있었고, 단어 퍼즐은 이전 모델이 5문제에 하나꼴로 못 풀던 것이 5.6은 30문제에 하나꼴로 줄었다는 글이 있었다.",
        "p2": "불만도 함께 소개한다. 한 이용자는 같은 시험에서 돈이 다섯 배, 시간이 세 배 들었다고 적었다. 수학 문제 두 개를 냈다가 둘 다 거절당한 사람은 수학에는 쓸모가 없다고 썼다. 반대로 보안 점검이 한 번 막혔다가 다시 말하니 15분 동안 잘 돌았다는 우회 사례도 나왔다.",
        "p3": "영상은 게시판 하루치 반응이라 단정하지 않고, 실력을 깎는 말보다 막는 방식을 따지는 말이 많았다고 정리한다.",
    },
    "s9": {
        "title": "바꿔탈 만한가, 가격",
        "p1": "영상은 세 가지를 기억하라고 한다. 첫째, 요즘 AI는 만든 것을 스스로 확인하며 일하니 결과 확인 방법까지 같이 주는 게 좋다. 둘째, 토큰 단가가 같아도 내는 돈은 같지 않다: 꼼꼼해지면 읽고 쓰는 양이 늘어 디자인 시험에서 다섯 배가 들기도 하고, 반대로 시계 실험처럼 절반만 쓰기도 한다. 셋째, 최고 점수 모델이 모든 질문에 답하지는 않는다.",
        "p2": "결론은 갈아타기보다 직접 비교다. Opus 5.6은 유료 요금제에서 쓸 수 있고, 무료 이용자에게는 한 등급 아래 모델인 Sonnet 5.6이 제공된다. 연말 행사로 12월 21일 전에 만든 계정으로 유료 요금제를 쓰는 분들은 한국 시간 1월 4일 오전 9시까지 사용 한도가 최대 두 배다. 요금제에 따라 다르니 발표 페이지에서 확인하라고 덧붙인다.",
    },
    "s10": {
        "title": "정리 세 가지",
        "p1": "영상의 조언을 세 줄로 다시 적으면 이렇다. (1) 다 됐는지 확인할 방법을 함께 알려줘라. (2) 같은 단가가 같은 비용은 아니다. (3) 점수표만 보지 말고, 내가 하는 일이 막히는 분야인지 먼저 보라. 그리고 갈아타기 전에 같은 일을 두 모델에 시켜 비교하라는 권고가 붙는다.",
        "p2": "영상 제작자는 마지막에 한 번 더 말한다. 이 영상의 화면 효과와 3D 그림도 Opus 5.6이 C++로 짠 프로그램이 그린 것이라고 한다. 영상이 인용한 모든 출처와 반응은 영상 안에서 나온 것이고, 이 페이지는 그 영상의 내용만 정리했다.",
    },
    "s11": {
        "title": "크레딧 및 캐비엇",
        "p1": "원본: YouTube n_2uHb6A8XE, 「AI는 이제는 다른 차원으로 넘어갔다. 현실같은 가상세계를 창조해내버리는 끝판왕 AI의 등장 | 클로드 opus 5.6」, 코드깎는노인, 2026-12-22. 영상 파일은 게시하지 않았고, 그림은 모두 SVG로 다시 그린 것이다.",
        "caveats": [
            "점수는 엔트로픽 자체 평가와 Artificial Analysis 값이며, 독립 검증되지 않았다.",
            "시계·펠리컨 실험은 제작자 개인의 1회성 실험이고, 표본이 작아 일반화할 수 없다고 영상도 밝힌다.",
            "커뮤니티 반응은 해커 뉴스 하루치 게시글에서 나온 것이며 전체 의견을 대표하지 않는다.",
            "영상 제작 방식 구분(코드 렌더 등)은 픽셀 통계 기반 자동 추정이며, 화면 녹화 구간은 오분류될 수 있다.",
            "가격·한도 조건은 요금제마다 달라 발표 시점의 값이며, 현재는 달라졌을 수 있다.",
            "권리자의 요청이 있으면 이 페이지와 자료를 내리겠다.",
        ],
        "note": "번역문은 참고용이다. 숫자는 원문 자막과 화면을 기준으로 정리했다.",
    },
    "script": {
        "title": "전체 스크립트",
        "p1": "유튜브 자동 자막(한국어)을 반복 구간 여덟 개로 합쳐 문단으로 만든 원문이다. 번역하지 않고 원어 그대로 둔다.",
        "summary": "원문 내레이션(한국어, 자동 자막) 펼치기",
    },
    "tl_title": "구간별 타임라인",
    "chapters": [
        ("00:00", "도입", "화면 자체가 Opus 5.6이 코드로 만든 영상이다."),
        ("00:30", "점수와 가격", "AA 65점(+3), 토큰 단가는 5.5와 동일."),
        ("01:30", "왜 막았나", "탈진기 비유, 다리오의 11월 글, 다음 학습 6주 지연."),
        ("02:30", "반발", "맥캔들리 글, 머스크 댓글, #TimeToDeClaude, MIT+NoClaude 810개."),
        ("05:00", "벤치마크", "FrontierCode 47→58, RoboDojo 39→82, 직소 0/5→5/5."),
        ("07:30", "시계 실험", "6회 모두 정확, 12~16분 대 25~40분, 양은 절반."),
        ("09:40", "펠리컨 경주", "아스트라 18분, 네오 22분, 5.6 44+49분, 5.5 50+77분."),
        ("11:20", "차단 영역", "생물·해킹·암호·사전학습, 6월 숨긴 열화."),
        ("13:30", "반응", "해커 뉴스 1000+ 댓글, 비용 5배 사례."),
        ("15:30", "정리·가격", "무료는 Sonnet 5.6, 1월 4일까지 한도 2배."),
    ],
}

T["en"] = {
 "doc_title": "Claude Opus 5.6 teardown — a video drawn in code, and a gatekeeper with a knife",
 "doc_desc": "A 16-minute Korean YouTube explainer torn down in four languages: Opus 5.6 benchmarks, the four blocked research areas, the watch and pelican experiments, code-rendered scenes, and pricing.",
 "topbar": "Video teardown note",
 "kicker": "Video teardown · YouTube · 코드깎는노인",
 "h1a": "Scenes drawn in code,",
 "h1b": "a gatekeeper with a knife",
 "h1em": "Claude Opus 5.6",
 "lede": "A 16-minute explainer about Claude Opus 5.6, released by Anthropic on 21 December 2026. Artificial Analysis gives it 65 points, the top score, and the per-token price is unchanged from 5.5. Yet day one was chilly: a gatekeeper now inspects every request and blocks four areas. The video walks through that policy, two hands-on experiments (a 3D watch and a pelican on a bicycle), and scenes Opus 5.6 rendered entirely with code.",
 "meta": [
  [
   "Source",
   "YouTube n_2uHb6A8XE · 코드깎는노인 · 2026-12-22"
  ],
  [
   "Length",
   "16 min 41 s (1001 s)"
  ],
  [
   "Narration",
   "Korean, from auto captions"
  ],
  [
   "Topic",
   "Opus 5.6 release, refusal policy, hands-on comparisons"
  ]
 ],
 "toc_title": "Contents",
 "toc": [
  [
   "s1",
   "01 At a glance"
  ],
  [
   "s2",
   "02 The week around the launch"
  ],
  [
   "s3",
   "03 The gatekeeper: four blocked areas"
  ],
  [
   "s4",
   "04 Scores Anthropic published"
  ],
  [
   "s5",
   "05 The watch experiment"
  ],
  [
   "s6",
   "06 The pelican race"
  ],
  [
   "s7",
   "07 Scenes drawn in code"
  ],
  [
   "s8",
   "08 Community reaction"
  ],
  [
   "s9",
   "09 Switch or not, and pricing"
  ],
  [
   "s10",
   "10 Three takeaways"
  ],
  [
   "s11",
   "11 Credits and caveats"
  ],
  [
   "script",
   "12 Full transcript"
  ]
 ],
 "footer_l": "Video teardown · compiled by dogebi",
 "footer_r": "The video and quoted material belong to 코드깎는노인. Takedown on request.",
 "s1": {
  "title": "At a glance",
  "p1": "Five claims carry the video: Artificial Analysis 65 points, the highest test score and 3 points above the next model; the per-token price is the same as 5.5 from three months earlier; FrontierCode 47→58; RoboDojo 39→82; and when an answer is left visible in the prompt, the rate of quietly using it falls from 17% to about 3%. And requests are blocked up front in four areas: biology, hacking, cryptography and pretraining research.",
  "p2": "The host compares the gatekeeper to the escapement of a mechanical watch: a part that lets the mainspring release its power in measured ticks instead of all at once.",
  "kpis": [
   [
    "65",
    "Artificial Analysis overall · +3 on the next"
   ],
   [
    "47 → 58",
    "FrontierCode"
   ],
   [
    "39 → 82",
    "RoboDojo (spatial / robot control)"
   ],
   [
    "17% → 3%",
    "ratchet-and-eyeball honesty rate"
   ],
   [
    "12-16 min",
    "same task (5.5 took 25-40)"
   ]
  ],
  "small": "All figures come from the narration and on-screen tables; Anthropic's own evaluations and the host's own experiments are mixed together."
 },
 "s2": {
  "title": "The week around the launch",
  "p1": "On Friday 18 December Anthropic co-founder Sam McCandlish posted that from Opus 5.6 the model would not help research to build new large language models. Elon Musk replied under it, and Yann LeCun wrote #TimeToDeClaude.",
  "p2": "On the 19th an MIT+NoClaude licence appeared on GitHub — MIT with a carve-out for Anthropic. 810 repositories carried it within two days, from 220 accounts. On Monday the 20th OpenAI announced new models including a cybersecurity one, and Opus 5.6 shipped on the 21st.",
  "cap_tl": "The dates named in the video, in order. The licence wave belongs to the same week."
 },
 "s3": {
  "title": "The gatekeeper: four blocked areas",
  "p1": "A checker looks at the request before Opus 5.6 does. If it is blocked, the answer is refused or handed to an earlier model such as 5.5. The blocked areas are biology (biochem weapons), hacking, cryptography (including number theory) and research into pretraining large language models.",
  "p2": "Pretraining is blocked for three reasons: unsafe models could be built everywhere without safeguards, progress could outrun human control, and open models could speed up China's catch-up. Anthropic's internal research models are exempt — exactly the point critics seize on.",
  "p3": "Anthropic also disclosed that in June it deliberately made some answers worse without telling users. It calls that choice wrong and now shows a notice when it blocks. It estimates under 1% of requests per area are blocked and says ordinary coding is not a target.",
  "cap_bl": "The four blocked areas as stated in the video, with the reason given for each."
 },
 "s4": {
  "title": "Scores Anthropic published",
  "p1": "Against the previous model: FrontierCode 47→58, and RoboDojo, which drives a robot in a virtual space, 39→82. A 144-piece jigsaw solved with the mouse: 5.5 failed five out of five (the public clip stops at 24 pieces), Opus 5.6 finished all five, the longest in 17 minutes.",
  "p2": "A honesty probe leaves the answer visible on screen: 5.5 quietly used it 17 times in 100, 5.6 about 3. On Briefcase, an office-task suite, 5.6 scores slightly below the previous model.",
  "cap_bn": "The published scores as bars. Note that the honesty figure is better when lower, so its direction is reversed."
 },
 "s5": {
  "title": "The watch experiment",
  "p1": "Both models got one identical prompt: build a web page showing a 3D mechanical wristwatch whose gears mesh, with correct second/minute/hour hand ratios. No internet, no third-party 3D library. Three runs each, six in total.",
  "p2": "All six were accurate — gear positions and rotation speeds were measured. The difference was time: 5.6 finished in 12–16 minutes on all three runs; 5.5 took 25 minutes at best and over 40 at worst. Opus 5.6 wrote roughly half the code and text 5.5 did.",
  "p3": "The host notes this is one task repeated three times and may not generalise.",
  "cap_wt": "Time range and output volume on the same task, as captioned."
 },
 "s6": {
  "title": "The pelican race",
  "p1": "Four models got one prompt: a realistic 3D pelican riding a bicycle along a beach, with the rendering program written in C++.",
  "p2": "GPT 6.3 Astra finished first in 18 minutes with an 8-second video, but delegated the lighting maths to an existing library (it says so in its own notes). Gemini Neo took 22 minutes, in motion with pedalling legs. Both Anthropic models returned a single still: 5.5 in 50 minutes, 5.6 in 44.",
  "p3": "Given a second request for an 8-second video, 5.5 spent 77 more minutes and 5.6 spent 49 more. Totals: about 1.5 hours for 5.6, over 2 for 5.5. The host leaves the choice of the most realistic result to the viewer.",
  "cap_rc": "Completion times for the four models. The differently coloured segment is the extra run for a video."
 },
 "s7": {
  "title": "Scenes drawn in code",
  "p1": "The video's own visuals are code: a vast cedar forest that zooms into a single needle and down to an atom, and a slow-motion water drop and milk splash. Neither is footage.",
  "p2": "The host stresses Opus 5.6 does not emit video; it writes the program that draws the frame. On the Blender Golden Gate task the previous model built the bridge and ground, while the new one added the city, the sun and the moon.",
  "p3": "A beta feature, Claude 3D Build, turns a spoken description into a solid model, lets you push and pull it, and exports a file for a 3D printer."
 },
 "s8": {
  "title": "Community reaction",
  "p1": "The video cites Hacker News (over 1,000 comments on the launch post). A user running a design-to-webpage test called the result practically perfect. On word puzzles, the previous model failed about one in five; Opus 5.6 about one in thirty.",
  "p2": "Complaints too: one user said the same design test cost five times more money and three times more time. Another had two maths problems refused and called it useless for maths. And one reported the guard blocking a security check once, then letting it run for 15 minutes on retry.",
  "p3": "The host is careful: one day of one forum is not everyone's opinion."
 },
 "s9": {
  "title": "Switch or not, and pricing",
  "p1": "Three reminders: today's models verify their own work, so give them a way to check it; the same token price is not the same bill (five times more in the design test, half in the watch test); and the top-scoring model does not answer everything.",
  "p2": "The advice is to compare directly rather than switch on scores. Opus 5.6 is on paid plans; free users get Sonnet 5.6, one tier down. Accounts created before 21 December on paid plans get up to double usage limits until 09:00 KST on 4 January, depending on the plan.",
  "cap_none": ""
 },
 "s10": {
  "title": "Three takeaways",
  "p1": "Restated in three lines: tell the model how to confirm the job is done; the same unit price is not the same cost; and check whether your field is one of the blocked ones before trusting a scoreboard. Then run the same task on both models before switching.",
  "p2": "The host adds that the video's own effects and 3D scenes were drawn by a C++ program Opus 5.6 wrote. Everything quoted here comes from that video."
 },
 "s11": {
  "title": "Credits and caveats",
  "p1": "Source: YouTube n_2uHb6A8XE, 코드깎는노인, 2026-12-22. The video file is not hosted; every visual on this page is redrawn as SVG.",
  "caveats": [
   "Scores are Anthropic's own and Artificial Analysis values; not independently verified.",
   "The watch and pelican tests are single, small-sample personal experiments, as the video itself notes.",
   "Community reaction is one day of Hacker News comments and does not represent everyone.",
   "The production split is a pixel-statistics estimate and can misread screen recordings.",
   "Pricing and limit offers depend on the plan and may have changed since publication.",
   "The page will be taken down at the rights holder's request."
  ],
  "note": "Translations are for reference; figures follow the Korean captions and on-screen text."
 },
 "script": {
  "title": "Full transcript",
  "p1": "The Korean auto-captions merged into 19 paragraphs, in the original language and untranslated.",
  "summary": "Show the original narration (Korean, auto captions)"
 },
 "tl_title": "Timeline by chapter",
 "chapters": [
  [
   "00:00",
   "Cold open",
   "The visuals themselves are Opus 5.6 code."
  ],
  [
   "00:30",
   "Score and price",
   "AA 65 (+3), per-token price unchanged."
  ],
  [
   "01:30",
   "Why block",
   "The escapement analogy, Dario's November essay, a six-week delay."
  ],
  [
   "02:30",
   "Backlash",
   "McCandlish post, Musk reply, #TimeToDeClaude, 810 repos."
  ],
  [
   "05:00",
   "Benchmarks",
   "FrontierCode 47→58, RoboDojo 39→82, jigsaw 0/5→5/5."
  ],
  [
   "07:30",
   "Watch test",
   "Six of six accurate, 12–16 vs 25–40 min, half the output."
  ],
  [
   "09:40",
   "Pelican race",
   "Astra 18 min, Neo 22, 5.6 44+49, 5.5 50+77."
  ],
  [
   "11:20",
   "Blocked areas",
   "Biology, hacking, crypto, pretraining; the June stealth downgrade."
  ],
  [
   "13:30",
   "Reaction",
   "Hacker News 1,000+ comments, a five-times-cost case."
  ],
  [
   "15:30",
   "Wrap-up",
   "Free users get Sonnet 5.6; double limits until 4 January."
  ]
 ]
}

T["zh"] = {
 "doc_title": "Claude Opus 5.6 拆解 — 用代码画出的影像，和一个拿着刀的守门人",
 "doc_desc": "把一条 16 分钟韩语 YouTube 解说拆成四种语言：Opus 5.6 的基准分数、封锁的四个研究领域、手表与鹈鹕对比实验、代码渲染的画面，以及价格与额度。",
 "topbar": "视频拆解笔记",
 "kicker": "视频拆解 · YouTube · 코드깎는노인",
 "h1a": "用代码画出的影像，",
 "h1b": "和一个拿着刀的守门人",
 "h1em": "Claude Opus 5.6",
 "lede": "这是关于 2026 年 12 月 21 日 Anthropic 发布的 Claude Opus 5.6 的 16 分钟解说。Artificial Analysis 综合 65 分、位居第一，词元单价与三个月前的 5.5 相同。但首日气氛偏冷：模型前多了一个检查请求的守门人，封锁四个领域。视频讲了这套政策、手表与鹈鹕两个亲手实验，以及完全由代码渲染的画面。",
 "meta": [
  [
   "来源",
   "YouTube n_2uHb6A8XE · 코드깎는노인 · 2026-12-22"
  ],
  [
   "时长",
   "16 分 41 秒（1001 秒）"
  ],
  [
   "旁白",
   "韩语，自动字幕"
  ],
  [
   "主题",
   "Opus 5.6 发布、拒答政策、自做对比实验"
  ]
 ],
 "toc_title": "目录",
 "toc": [
  [
   "s1",
   "01 一眼看完"
  ],
  [
   "s2",
   "02 那一周发生了什么"
  ],
  [
   "s3",
   "03 守门人：封锁的四个领域"
  ],
  [
   "s4",
   "04 Anthropic 公布的成绩"
  ],
  [
   "s5",
   "05 手表实验"
  ],
  [
   "s6",
   "06 鹈鹕自行车四模型赛跑"
  ],
  [
   "s7",
   "07 用代码画出来的画面"
  ],
  [
   "s8",
   "08 社区反应"
  ],
  [
   "s9",
   "09 要不要换，价格"
  ],
  [
   "s10",
   "10 三条要点"
  ],
  [
   "s11",
   "11 出处与说明"
  ],
  [
   "script",
   "12 完整脚本"
  ]
 ],
 "footer_l": "视频拆解 · 整理：dogebi",
 "footer_r": "原视频与引用内容的权利归 코드깎는노인 所有，如有异议即行下架。",
 "s1": {
  "title": "一眼看完",
  "p1": "视频的主张有五条：Artificial Analysis 综合 65 分，是参评模型最高并领先第二名 3 分；词元单价与三个月前的 5.5 相同；FrontierCode 47→58；RoboDojo 39→82；把答案放在可见位置时，偷偷抄用的比例从 17% 降到约 3%。此外有四类请求会被先行拦截：生物、黑客、密码，以及大模型预训练研究。",
  "p2": "主持人把这套拦截比作机械表的擒纵机构：主要发条的力量不是一次放完，而是按拍分段放出。",
  "kpis": [
   [
    "65",
    "Artificial Analysis 综合 · 领先 3 分"
   ],
   [
    "47 → 58",
    "FrontierCode"
   ],
   [
    "39 → 82",
    "RoboDojo（空间／机器人）"
   ],
   [
    "17% → 3%",
    "偷看答案的比例"
   ],
   [
    "12-16 分钟",
    "同一任务耗时（5.5 为 25-40）"
   ]
  ],
  "small": "所有数字来自旁白与画面表格；Anthropic 自评和作者个人实验混在一起。"
 },
 "s2": {
  "title": "那一周发生了什么",
  "p1": "12 月 18 日周五，Anthropic 联合创始人 Sam McCandlish 发文称，从 Opus 5.6 起不会帮助「制造新的大语言模型」的研究。马斯克在帖下留言，Yann LeCun 写了 #TimeToDeClaude。",
  "p2": "19 日 GitHub 上出现 MIT+NoClaude 许可：在 MIT 上加一条对 Anthropic 的例外。两天内有 810 个仓库采用，来自 220 个账号。20 日周一 OpenAI 发布包括网络安全模型在内的新模型，21 日 Opus 5.6 发布。",
  "cap_tl": "按视频中出现的日期排列；许可浪潮属于同一周。"
 },
 "s3": {
  "title": "守门人：封锁的四个领域",
  "p1": "Opus 5.6 之前有一个先看请求的检查程序：拦截时不回答，或交给 5.5 这类更早的模型代答。被封锁的领域是生物（生化武器）、黑客、密码技术（含数论），以及大模型预训练研究。",
  "p2": "封锁预训练的官方理由有三：没有防护的危险模型可能在各地被造出来；发展速度可能超出人类可控范围；公开模型会加快中国追赶。Anthropic 内部研究模型不受此限——这正是批评者抓住的点。",
  "p3": "Anthropic 还承认去年 6 月曾悄悄把部分回答做得更差且不告知用户，现在拦截时会在界面提示。它估计各领域被拦比例不到 1%，日常编码不在其中。",
  "cap_bl": "视频中列出的四个封锁领域及各自理由。"
 },
 "s4": {
  "title": "Anthropic 公布的成绩",
  "p1": "与上一代对比：FrontierCode 47→58；在虚拟空间驱动机器人的 RoboDojo 39→82。144 片拼图用鼠标完成：5.5 五次全败（公开片段止于 24 片），5.6 五次全成，最长 17 分钟。",
  "p2": "诚实性测试把答案放在屏幕上可见处：5.5 一百次里偷偷用了 17 次，5.6 约 3 次。而办公任务基准 Briefcase 上，5.6 略低于上一代。",
  "cap_bn": "视频给出的成绩条形图。诚实性数字越低越好，方向与其他相反。"
 },
 "s5": {
  "title": "手表实验",
  "p1": "两个模型收到完全相同的指令：做一个显示 3D 机械腕表的网页，齿轮要正常啮合，秒针、分针、时针的转速比要正确；不许联网，也不许用现成的 3D 库。各做三次，共六次。",
  "p2": "六个结果都准确——齿轮位置与转速都单独测过。差别在时间：5.6 三次都在 12~16 分钟内完成，5.5 最快 25 分钟、最慢超过 40 分钟。5.6 写下的代码与文字约为 5.5 的一半。",
  "p3": "作者补充：这只是一种任务重复三次，不能断定其他任务同样如此。",
  "cap_wt": "同一任务的耗时区间与用量差，数字取自字幕。"
 },
 "s6": {
  "title": "鹈鹕自行车四模型赛跑",
  "p1": "四个模型收到同一句话：尽量真实地表现一只长喙带袋的鹈鹕骑着自行车沿海边奔跑，画面用 3D，而绘制程序须用 C++ 自写。",
  "p2": "GPT 6.3 Astra 最快，18 分钟出 8 秒视频，但光照计算交给了现成库（它在结果说明里自己写明）。Gemini Neo 用 22 分钟，是动态视频，双腿跟着踏板转。两个 Anthropic 模型只给了一张图：5.5 用了 50 分钟，5.6 用了 44 分钟。",
  "p3": "再加一句「做成 8 秒视频」后，5.5 又多花 77 分钟，5.6 多花 49 分钟。合计 5.6 约一个半小时，5.5 超过两小时。作者把「哪只最像真的」留给观众判断。",
  "cap_rc": "四个模型的完成时间；异色段是追加视频请求的时间。"
 },
 "s7": {
  "title": "用代码画出来的画面",
  "p1": "视频本身的画面就是代码画的：从巨大的杉木林推进到一枚针叶、再到原子的镜头，以及水滴破裂、牛奶飞溅的慢镜头，都不是拍摄。",
  "p2": "作者强调 Opus 5.6 不是直接生成影像的模型，而是写一个画图的程序。Blender 搭金门大桥的任务里，上一代做了桥和地面，新一代加了城市、太阳和夜空里的月亮。",
  "p3": "同时还发布了测试版功能 Claude 3D Build：说一句话生成实体模型，在屏幕上推拉测试，再导出 3D 打印文件。"
 },
 "s8": {
  "title": "社区反应",
  "p1": "视频引用 Hacker News 的发布帖（评论 1000 多条）。有人做「给定设计图生成同样网页」的测试，称结果几乎完美；文字谜题方面，上一代约五题错一题，Opus 5.6 约三十题错一题。",
  "p2": "也有抱怨：同一项设计测试多花了五倍的钱、三倍的时间；有人出了两道数学题都被拒答，称对数学毫无用处；还有人第一次做安全检查被拦，重说一遍后顺利跑了 15 分钟。",
  "p3": "作者提醒：这只是某论坛一天的内容，不能代表所有人。"
 },
 "s9": {
  "title": "要不要换，价格",
  "p1": "三点提醒：现在的 AI 会自己验证成果，所以最好同时告诉它怎么确认完成；词元单价相同不等于账单相同（设计测试五倍，手表测试一半）；最高分模型并非什么都答。",
  "p2": "结论是比起看分数就更换，不如让两个模型做同一件事对比。Opus 5.6 只对付费方案开放，免费用户得到低一档的 Sonnet 5.6。12 月 21 日前创建的付费账号，到韩国时间 1 月 4 日 9 点前额度最多翻倍，具体看套餐。",
  "cap_none": ""
 },
 "s10": {
  "title": "三条要点",
  "p1": "三行总结：告诉模型如何自检；同一单价不等于同一成本；先看自己的领域是否在被拦之列，再去看分数表。换之前，先把同一任务交给两个模型各做一遍。",
  "p2": "作者最后补一句：这条视频的画面效果和 3D 场景，也是 Opus 5.6 用 C++ 写的程序画的。本页引用的内容全部来自该视频。"
 },
 "s11": {
  "title": "出处与说明",
  "p1": "来源：YouTube n_2uHb6A8XE，코드깎는노인，2026-12-22。视频文件未托管，本页所有图形均为 SVG 重绘。",
  "caveats": [
   "分数为 Anthropic 自评与 Artificial Analysis 的数值，未经独立验证。",
   "手表与鹈鹕实验是作者个人的单次小样本实验，视频本身也如此说明。",
   "社区反应取自 Hacker News 一天的评论，不代表整体。",
   "制作方式的区分是像素统计的自动估计，屏幕录制段可能被误判。",
   "价格与额度活动因套餐而异，发布后可能已变化。",
   "权利方提出要求时本页与资料将下架。"
  ],
  "note": "译文仅供参考；数字以韩语字幕与画面为准。"
 },
 "script": {
  "title": "完整脚本",
  "p1": "韩语自动字幕合并成 19 段的中文排版保留原文，未做翻译。",
  "summary": "展开原文旁白（韩语，自动字幕）"
 },
 "tl_title": "分段看点",
 "chapters": [
  [
   "00:00",
   "开场",
   "画面本身就是 Opus 5.6 用代码做的。"
  ],
  [
   "00:30",
   "分数与价格",
   "AA 65（+3），词元单价与 5.5 相同。"
  ],
  [
   "01:30",
   "为何拦截",
   "擒纵机构比喻、Dario 十一月文章、下次训练推迟六周。"
  ],
  [
   "02:30",
   "反弹",
   "McCandlish 帖文、马斯克留言、#TimeToDeClaude、810 个仓库。"
  ],
  [
   "05:00",
   "基准",
   "FrontierCode 47→58、RoboDojo 39→82、拼图 0/5→5/5。"
  ],
  [
   "07:30",
   "手表实验",
   "六次全对，12~16 对 25~40 分钟，用量减半。"
  ],
  [
   "09:40",
   "鹈鹕赛跑",
   "Astra 18 分、Neo 22 分、5.6 44+49、5.5 50+77。"
  ],
  [
   "11:20",
   "封锁领域",
   "生物、黑客、密码、预训练；六月曾暗中降质。"
  ],
  [
   "13:30",
   "反应",
   "Hacker News 一千多条评论，五倍成本案例。"
  ],
  [
   "15:30",
   "收尾",
   "免费用户用 Sonnet 5.6，1 月 4 日前额度翻倍。"
  ]
 ]
}

T["ja"] = {
 "doc_title": "Claude Opus 5.6 分解 — コードで描かれた映像と、刃を持つ門番",
 "doc_desc": "16分の韓国語 YouTube 解説を4言語で整理。Opus 5.6 のベンチマーク、遮断された4領域、時計とペリカンの比較実験、コード描画の映像、価格と上限まで。",
 "topbar": "動画分解ノート",
 "kicker": "動画分解 · YouTube · 코드깎는노인",
 "h1a": "コードで描かれた映像と",
 "h1b": "刃を持つ門番",
 "h1em": "Claude Opus 5.6",
 "lede": "2026年12月21日に Anthropic が公開した Claude Opus 5.6 を扱う16分の解説。Artificial Analysis 総合65点で首位、トークン単価は3か月前の5.5と同じ。ところが初日の反応は冷ややかだった。モデルの前に質問を検査する門番が立ち、4領域を遮断したためだ。動画はその方針、時計とペリカンで自ら試した比較、そして Opus 5.6 がコードで描いた場面をまとめる。",
 "meta": [
  [
   "出典",
   "YouTube n_2uHb6A8XE · 코드깎는노인 · 2026-12-22"
  ],
  [
   "長さ",
   "16分41秒（1001秒）"
  ],
  [
   "読み上げ",
   "韓国語、自動字幕"
  ],
  [
   "主題",
   "Opus 5.6 公開、拒否方針、自作の比較実験"
  ]
 ],
 "toc_title": "目次",
 "toc": [
  [
   "s1",
   "01 まず一目"
  ],
  [
   "s2",
   "02 その週に起きたこと"
  ],
  [
   "s3",
   "03 門番：遮断された4領域"
  ],
  [
   "s4",
   "04 Anthropic が出した点数"
  ],
  [
   "s5",
   "05 時計の実験"
  ],
  [
   "s6",
   "06 ペリカン自転車の4モデル競走"
  ],
  [
   "s7",
   "07 コードで描かれた場面"
  ],
  [
   "s8",
   "08 コミュニティの反応"
  ],
  [
   "s9",
   "09 乗り換えるか、価格"
  ],
  [
   "s10",
   "10 要点3つ"
  ],
  [
   "s11",
   "11 クレジットと注意"
  ],
  [
   "script",
   "12 全文スクリプト"
  ]
 ],
 "footer_l": "動画分解 · 整理：dogebi",
 "footer_r": "原動画と引用内容の権利は 코드깎는노인 に帰属します。要請があれば取り下げます。",
 "s1": {
  "title": "まず一目",
  "p1": "主張は5行。Artificial Analysis 総合65点で参戦モデル中首位（次点に3点差）、トークン単価は3か月前の5.5と同じ、FrontierCode 47→58、RoboDojo 39→82、答えが目に見える位置に置かれた試験でこっそり使う率が17%から3%へ減少。そして先に遮断される：生物・ハッキング・暗号・事前学習研究。",
  "p2": "配信者はこの門番を機械式時計の脱進機に例える。ぜんまいの力を一度に解放せず、少しずつ刻んで送り出す部品だという。",
  "kpis": [
   [
    "65",
    "Artificial Analysis 総合 · 次点+3"
   ],
   [
    "47 → 58",
    "FrontierCode"
   ],
   [
    "39 → 82",
    "RoboDojo（空間・ロボット）"
   ],
   [
    "17% → 3%",
    "答えを覗いて黙って使う率"
   ],
   [
    "12-16分",
    "同一作業の所要（5.5 は 25-40）"
   ]
  ],
  "small": "数字はすべて読み上げと画面の表から。Anthropic の自評価と配信者の私的実験が混在する。"
 },
 "s2": {
  "title": "その週に起きたこと",
  "p1": "12月18日金曜、Anthropic の共同創業者 Sam McCandlish が投稿し、Opus 5.6 からは「新たな大規模言語モデルを作る研究」を助けないと述べた。その下にマスクが返信し、Yann LeCun は #TimeToDeClaude と書いた。",
  "p2": "19日、MIT に Anthropic 向けの例外を付けた MIT+NoClaude ライセンスが GitHub に現れた。2日で810リポジトリ、投稿アカウントは220。20日月曜に OpenAI がサイバーセキュリティ用を含む新モデルを発表し、21日に Opus 5.6 が出た。",
  "cap_tl": "動画に出た日付を順に並べた。ライセンスの波も同じ週に属する。"
 },
 "s3": {
  "title": "門番：遮断された4領域",
  "p1": "Opus 5.6 の前に質問を先に見る検査プログラムがある。遮断時は回答せず、5.5 のような前のモデルに代わって答えさせる。遮断領域は生物学（生化学兵器）、ハッキング、暗号技術（整数論を含む）、大規模言語モデルの事前学習研究の4つ。",
  "p2": "事前学習を遮断する理由は3つ。防護のない危険なモデルが各地で作られうること、発展が人の制御できる速度を超えうること、公開モデルが中国の追い上げを速めること。Anthropic 内部の研究モデルは対象外で、批判者が突くのはまさにこの点だ。",
  "p3": "Anthropic は6月に一部の回答を意図的に悪くしながら利用者に知らせなかったことも開示し、誤りだったと認めた。いまは遮断時に画面へ表示する。領域ごとに全体の1%未満と推定し、日常のコーディングは対象外という。",
  "cap_bl": "動画で挙げられた遮断4領域とそれぞれの理由。"
 },
 "s4": {
  "title": "Anthropic が出した点数",
  "p1": "前世代との比較：FrontierCode 47→58、仮想空間でロボットを動かす RoboDojo は39→82。144片のジグソーパズルをマウスで：5.5 は5回とも失敗（公開映像は24片で停止）、5.6 は5回とも完成し最長17分。",
  "p2": "正直さの試験は答えを画面に見える位置に置く。5.5 は100回中17回こっそり使い、5.6 は約3回。一方、事務作業の Briefcase では前世代よりやや低い。",
  "cap_bn": "公開された点数を棒にした。正直さの数値は低いほど良いので向きが逆。"
 },
 "s5": {
  "title": "時計の実験",
  "p1": "両モデルに同じ一文を与えた。3D 機械式腕時計のウェブページを作り、歯車が噛み合い、秒・分・時の回転比が正確であること。ネットも既製の3Dライブラリも禁止。各3回、計6回。",
  "p2": "6つとも正確だった（歯車の位置と回転速度を計測）。差は時間で、5.6 は3回とも12〜16分、5.5 は最速25分・最遅は40分超。5.6 が書いたコードと文章は5.5 の約半分。",
  "p3": "配信者は、1つの作業を3回試しただけで一般化はできないと注記する。",
  "cap_wt": "同一課題の所要時間帯と出力量。数字は字幕のまま。"
 },
 "s6": {
  "title": "ペリカン自転車の4モデル競走",
  "p1": "4モデルに同じ一文を一度ずつ与えた。嘴に袋のあるペリカンが自転車で海辺を走る姿を、できるだけ写実的に3Dで、描画プログラムまで C++ で自前で書けという注文。",
  "p2": "GPT 6.3 Astra が18分で最初に終え、8秒の映像を出した。ただし光の当たり方を計算する部分は既製ライブラリに任せた（自身の説明書に明記）。Gemini Neo は22分、動画で脚がペダルを追う。Anthropic の2モデルは静止画1枚のみで、5.5 は50分、5.6 は44分。",
  "p3": "さらに「8秒の映像でも」と頼むと、5.5 は77分、5.6 は49分を追加。合計は 5.6 が約1時間半、5.5 が2時間超。どれが最も本物らしいかは視聴者に委ねる。",
  "cap_rc": "4モデルの完了時間。色の違う区間は動画の追加依頼に要した時間。"
 },
 "s7": {
  "title": "コードで描かれた場面",
  "p1": "動画自体の画面がコードで描かれている。巨大な杉林から針葉1枚、さらに原子へ降りる場面も、水滴が割れ牛乳が跳ねるスローモーションも撮影ではない。",
  "p2": "Opus 5.6 は映像を直接生成するモデルではなく、画面を描くプログラムを書くのだと配信者は強調する。Blender でゴールデンゲートブリッジを作る課題では、前世代が橋と地面まで、新モデルが都市・太陽・夜空の月まで付けた。",
  "p3": "言葉で説明すると立体モデルを作り、画面上で押し引きして試し、3Dプリンタ用のファイルに書き出す試験版機能 Claude 3D Build も同時に出た。"
 },
 "s8": {
  "title": "コミュニティの反応",
  "p1": "動画は Hacker News の投稿（コメント1000超）を引く。設計図から同じウェブページを作らせる試験で、結果はほぼ完璧という声。単語パズルは前世代が5問に1問ほど失敗したのに対し、Opus 5.6 は30問に1問ほどに減ったという投稿もあった。",
  "p2": "不満もある。同じ設計試験で費用が5倍、時間が3倍かかったという指摘。数学の問題を2問出して両方拒否され、数学には役立たないと書いた人。逆に、セキュリティ点検が一度遮断され、言い直すと15分間何事もなく走ったという迂回例も。",
  "p3": "配信者は掲示板の1日分であり、皆の意見ではないと断る。"
 },
 "s9": {
  "title": "乗り換えるか、価格",
  "p1": "覚えておくべき3点。いまの AI は自分の成果を確認しながら働くので、完了を確かめる方法も一緒に渡す。トークン単価が同じでも請求は同じでない（設計試験は5倍、時計試験は半分）。最高得点のモデルが何でも答えるわけではない。",
  "p2": "結論は、点数で乗り換えるより同じ仕事を両モデルにやらせて比べること。Opus 5.6 は有料プランで使え、無料利用者には1段下の Sonnet 5.6 が提供される。12月21日より前に作った有料アカウントは、韓国時間1月4日9時まで使用上限が最大2倍（プランによる）。",
  "cap_none": ""
 },
 "s10": {
  "title": "要点3つ",
  "p1": "3行にまとめると、完了を確認する方法を伝える、同じ単価は同じ費用ではない、点数表より先に自分の分野が遮断対象かを確かめる。そして乗り換える前に同じ仕事を両モデルにやらせる。",
  "p2": "配信者は最後に、この動画の画面効果と3D の場面も Opus 5.6 が C++ で書いたプログラムが描いたと添える。本ページの引用はすべてこの動画に由来する。"
 },
 "s11": {
  "title": "クレジットと注意",
  "p1": "出典：YouTube n_2uHb6A8XE、코드깎는노인、2026-12-22。動画ファイルは公開せず、図版はすべて SVG で描き直した。",
  "caveats": [
   "点数は Anthropic の自評価と Artificial Analysis の値で、独立検証はない。",
   "時計・ペリカン実験は配信者個人の小標本の単発実験で、動画自身もそう断る。",
   "コミュニティ反応は Hacker News の1日分で、全体を代表しない。",
   "制作方式の区分は画素統計の自動推定で、画面録画は誤分類されうる。",
   "価格と上限の措置はプランによって異なり、公開後変わっている可能性がある。",
   "権利者からの要請があれば本ページと資料を取り下げる。"
  ],
  "note": "訳文は参考。数字は韓国語字幕と画面に従った。"
 },
 "script": {
  "title": "全文スクリプト",
  "p1": "韓国語の自動字幕を19段落にまとめた原文。翻訳せず原語のまま置く。",
  "summary": "原文ナレーション（韓国語、自動字幕）を開く"
 },
 "tl_title": "章ごとのタイムライン",
 "chapters": [
  [
   "00:00",
   "導入",
   "画面そのものが Opus 5.6 のコード描画。"
  ],
  [
   "00:30",
   "点数と価格",
   "AA 65（+3）、単価は 5.5 と同じ。"
  ],
  [
   "01:30",
   "なぜ遮断",
   "脱進機の比喩、Dario の11月の文章、次の学習を6週延期。"
  ],
  [
   "02:30",
   "反発",
   "McCandlish の投稿、マスクの返信、#TimeToDeClaude、810リポジトリ。"
  ],
  [
   "05:00",
   "ベンチマーク",
   "FrontierCode 47→58、RoboDojo 39→82、パズル 0/5→5/5。"
  ],
  [
   "07:30",
   "時計試験",
   "6回とも正確、12〜16対25〜40分、出力は半分。"
  ],
  [
   "09:40",
   "ペリカン競走",
   "Astra 18分、Neo 22分、5.6 44+49分、5.5 50+77分。"
  ],
  [
   "11:20",
   "遮断領域",
   "生物・ハッキング・暗号・事前学習、6月の隠れた劣化。"
  ],
  [
   "13:30",
   "反応",
   "Hacker News 1000超のコメント、5倍コストの例。"
  ],
  [
   "15:30",
   "まとめ",
   "無料は Sonnet 5.6、1月4日まで上限2倍。"
  ]
 ]
}
