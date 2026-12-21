#!/usr/bin/env python3
"""jocoding-news-1221 — 조코딩 IT뉴스 2026-12-20 (2:42:00) 4-language teardown note.
Paper editorial sheet (yt-video-teardown-site v1.7): all visuals inline SVG, no photos."""
import html
import pathlib
import re

BASE = pathlib.Path(__file__).resolve().parent.parent
DATE = "2026.12.21"
SLUG = "jocoding-news-1221"
VIDEO_ID = "5DG2uvxfKYM"
URL = f"https://youtu.be/{VIDEO_ID}"


def esc(s):
    return html.escape(str(s), quote=True)


def page_head(lang, theme_light, theme_dark):
    inline = (
        "(function(){try{var r=document.documentElement;var s=localStorage.getItem('theme');"
        "if(s==='light'||s==='dark'){r.dataset.theme=s;return;}"
        "var o=!!(window.matchMedia&&window.matchMedia('(prefers-color-scheme: dark)').matches);"
        "r.dataset.theme=o?'dark':'light';}catch(e){}})();"
    )
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{TITLE}}</title>
<meta name="description" content="{{DESC}}">
<meta name="theme-color" content="{theme_light}" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="{theme_dark}" media="(prefers-color-scheme: dark)">
<script>{inline}</script>
<link rel="stylesheet" href="__CSS__">
<link rel="alternate" hreflang="ko" href="https://dogebi.github.io/{SLUG}/">
<link rel="alternate" hreflang="en" href="https://dogebi.github.io/{SLUG}/en/">
<link rel="alternate" hreflang="zh" href="https://dogebi.github.io/{SLUG}/zh/">
<link rel="alternate" hreflang="ja" href="https://dogebi.github.io/{SLUG}/ja/">
<link rel="alternate" hreflang="x-default" href="https://dogebi.github.io/{SLUG}/">
</head>
<body>
'''


def table(headers, rows, plain=False):
    h = ''.join(f'<th scope="col">{x}</th>' for x in headers)
    body = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    cls = ' class="plain"' if plain else ''
    return f'<div class="tablewrap"><table{cls}><thead><tr>{h}</tr></thead><tbody>{body}</tbody></table></div>'


from redraw import scene

# (start_sec, title) — read off the auto-caption; the video has no public chapters
CHAPTERS = [
    (0, "오늘 라인업 — 역대급로 소식이 많은 주"),
    (167, "스카이다이브 출시 — 말로 컴퓨터 조작"),
    (312, "시연 — 플래시 게임 '수에 라면집'"),
    (660, "오픈소스 '짭' 스카이다이브 (MIT, 윈도우·리눅스)"),
    (700, "택틱 + 스카이다이브 — 소리 없는 발화"),
    (830, "AI 패치 MOA — 마스크 쓰고도 발화 인식"),
    (1080, "뉴럴링크 텔레파시 인터페이스"),
    (1160, "아스트라 사례 — 파쇄 문서 복원 (5천만 뷰)"),
    (1360, "입모양으로 비밀 대화 추론"),
    (1500, "타건음·스마트폰 입력 추론, 눈 추적"),
    (1650, "정비사 — 엔진 소리 진단, 물리 시뮬레이션"),
    (2160, "OpenAI 내부 모델, 밀레니엄 문제 증명"),
    (2280, "키미 K3 MLA 커널 28시간 — 상한의 97%"),
    (2400, "Vending Bench 2 악용 (10^48)과 Bench 3"),
    (2520, "5,000달러 사업 벤치마크, 77시간 회사 5개"),
    (2760, "구독 가성비 — 아스트라 58배"),
    (2880, "스트리머 모드, 그록 빌드 — 클라우드 맥"),
    (3240, "그록 — RSI 루프, 그록 4.9 예고"),
    (3540, "제미나이 컴퓨터 사용 무료, 제미나이 에이전트"),
    (3660, "제미나이 헬륨 — 가성비 중형 모델"),
    (3960, "제미나이 라이브 1 · 듀플렉스 1"),
    (4020, "리리아 4 — 음악 생성 (보컬은 아직)"),
    (4680, "제미나이 티타늄 — 보안 특화 모델"),
    (4740, "노트북LM — AI 팟캐스트·오디오 요약"),
    (5040, "차기 클로드 오퍼스 — 3일 내 56%"),
    (5100, "앤트로픽 — 사전 학습에 오퍼스 차단 선언"),
    (5520, "클로드 코드 음성·브로드캐스트 모드"),
    (5580, "레틀(Rattle) 언어 — 러스트 2배, 엔진 '밥' 145배"),
    (5820, "AI 가설을 실험실에서 검증"),
    (6120, "클로드 로그인(플러그인 인증)"),
    (6180, "메타 글리머 1.5 — 50B 이하 최고점"),
    (6360, "뮤즈 비디오 2 · 뮤즈 이미지 2"),
    (6600, "클링 4.5 — 45초 애니메이션"),
    (6840, "시댄스 2.6"),
    (6860, "딥시크 1214 — 오픈 웨이트"),
    (7020, "언센서드 AI — 검열 해제 모델 목록"),
    (7140, "미스트랄 등 오픈 웨이트"),
    (7320, "일레븐랩스 립싱크·더빙"),
    (7560, "RTX Pro 6000 실시간 영상"),
    (7690, "피지컬 인텔리전스 '파이' 범용 로봇"),
    (7860, "제파(ZEPA) 월드 모델 — 1800만 파라미터"),
    (8040, "RTX 4090 온수기 — 발열로 물 데우기"),
    (8160, "모두의 AI (KT·SKT·카카오), 칭찬왕"),
    (8520, "네이버 '버드' 일상 에이전트"),
    (8700, "미국 AI 유료 가구 6%, 94%는 무료"),
    (8880, "2027 전망 — 1% vs 99%"),
    (9000, "자본이 노동력, 에이전트 군집"),
    (9180, "라인업 공지, CES, 채널 리뉴얼"),
]


def mmss(s):
    return f"{s // 60}:{s % 60:02d}"


# ================================= FIGURES ==================================
FIGS = {}

FIGS["lineup"] = {
    "ko": {"items": [
        {"k": "label", "t": "2026-12-20 · 162분 라이브 · 타임스탬프는 자막 기준"},
        {"k": "table", "head": ["시각", "주제"], "colw": [110, 880], "rows": [
            ["2:47", "스카이다이브 — 말로 컴퓨터 조작"],
            ["18:00", "뉴럴링크 텔레파시 인터페이스"],
            ["19:20", "아스트라 활용 사례 — 파쇄 문서, 입모양, 타건음"],
            ["36:00", "밀레니엄 문제 증명, 키미 커널 28시간"],
            ["40:00", "Vending Bench 3 — 아스트라 1위"],
            ["59:00", "제미나이 헬륨·라이브·에이전트·리리아 4"],
            ["84:00", "차기 클로드 오퍼스, 사전 학습 차단 사건"],
            ["93:00", "레틀 언어와 3D 엔진 '밥'"],
            ["106:00", "뮤즈 비디오 2, 클링 4.5, 시댄스 2.6"],
            ["114:00", "딥시크 1214 — 오픈 웨이트"],
            ["128:00", "로봇 '파이', 제파 월드 모델"],
            ["136:00", "한국 AI (모두의 AI, 네이버 버드), 2027 전망"],
        ]},
    ]},
    "en": {"items": [
        {"k": "label", "t": "2026-12-20 · 162-minute live stream · timestamps from the caption"},
        {"k": "table", "head": ["Time", "Topic"], "colw": [110, 880], "rows": [
            ["2:47", "Skydive — controlling the computer by voice"],
            ["18:00", "Neuralink telepathy interface"],
            ["19:20", "Astra use cases — shredded documents, lip reading, keystroke audio"],
            ["36:00", "A Millennium Prize proof, a Kimi kernel in 28 hours"],
            ["40:00", "Vending Bench 3 — Astra first"],
            ["59:00", "Gemini Helium, Live, agent, Lyria 4"],
            ["84:00", "Next Claude Opus, the pre-training block row"],
            ["93:00", "The Rattle language and the 'Bap' 3D engine"],
            ["106:00", "Muse Video 2, Kling 4.5, Seedance 2.6"],
            ["114:00", "DeepSeek 1214 — open weights"],
            ["128:00", "Robot 'Phi', ZEPA world model"],
            ["136:00", "Korean AI (Modu's AI, Naver Bird), 2027 outlook"],
        ]},
    ]},
    "zh": {"items": [
        {"k": "label", "t": "2026-12-20 · 162 分钟直播 · 时间取自字幕"},
        {"k": "table", "head": ["时间", "主题"], "colw": [110, 880], "rows": [
            ["2:47", "Skydive —— 用语音操控电脑"],
            ["18:00", "Neuralink 心灵感应接口"],
            ["19:20", "Astra 案例 —— 碎纸复原、读唇、敲键声"],
            ["36:00", "千禧年难题证明、Kimi 内核 28 小时"],
            ["40:00", "Vending Bench 3 —— Astra 第一"],
            ["59:00", "Gemini Helium、Live、Agent、Lyria 4"],
            ["84:00", "下一代 Claude Opus、预训练禁令风波"],
            ["93:00", "Rattle 语言与 3D 引擎“Bap”"],
            ["106:00", "Muse Video 2、Kling 4.5、Seedance 2.6"],
            ["114:00", "DeepSeek 1214 —— 开放权重"],
            ["128:00", "机器人“Phi”、ZEPA 世界模型"],
            ["136:00", "韩国 AI（Modu's AI、Naver Bird）、2027 展望"],
        ]},
    ]},
    "ja": {"items": [
        {"k": "label", "t": "2026-12-20 · 162 分ライブ配信 · 時刻は字幕基準"},
        {"k": "table", "head": ["時刻", "話題"], "colw": [110, 880], "rows": [
            ["2:47", "Skydive —— 音声で PC を操作"],
            ["18:00", "Neuralink のテレパシーインターフェース"],
            ["19:20", "Astra 活用例 —— シュレッダー文書、読唇、打鍵音"],
            ["36:00", "ミレニアム問題の証明、Kimi カーネル 28 時間"],
            ["40:00", "Vending Bench 3 —— Astra 1 位"],
            ["59:00", "Gemini Helium、Live、エージェント、Lyria 4"],
            ["84:00", "次期 Claude Opus、事前学習ブロック騒動"],
            ["93:00", "Rattle 言語と 3D エンジン「Bap」"],
            ["106:00", "Muse Video 2、Kling 4.5、Seedance 2.6"],
            ["114:00", "DeepSeek 1214 —— オープンウェイト"],
            ["128:00", "ロボット「Phi」、ZEPA ワールドモデル"],
            ["136:00", "韓国 AI、2027 年展望"],
        ]},
    ]},
}

FIGS["skydive"] = {
    "ko": {"items": [
        {"k": "label", "t": "Skydive · 2:47 · '생각하는 속도로 컴퓨터를 사용하세요'"},
        {"k": "panel", "head": "무엇을 보여줬나", "lines": [
            "데모 — 플래시 게임 '수에 라면집': “게임 방법 익히고 직접 플레이해 봐”",
            "게임 규칙 파악 → “물을 붓고 스프를 넣은 뒤 정반에 넣어요. 목표는 1만 원”",
            "클릭·드래그를 스스로 하며 조리 (중간에 라면을 태워 조코딩이 '병렬로!' 외침)",
        ]},
        {"k": "chips", "items": ["음성 입력", "macOS→Windows", "무음 발화(택틱)", "텔레파시"]},
    ]},
    "en": {"items": [
        {"k": "label", "t": "Skydive · 2:47 · “use your computer at the speed of thought”"},
        {"k": "panel", "head": "What the demo showed", "lines": [
            "Demo — a Flash ramen-shop game: “learn the rules and play it yourself”",
            "Reads the rules → “add water, add the soup packet, put it on the tray; goal is 10,000 won”",
            "Clicks and drags on its own (it burns a batch; the host yells “in parallel!”)",
        ]},
        {"k": "chips", "items": ["voice input", "macOS→Windows", "silent speech", "telepathy"]},
    ]},
    "zh": {"items": [
        {"k": "label", "t": "Skydive · 2:47 ·“用思考的速度使用电脑”"},
        {"k": "panel", "head": "演示了什么", "lines": [
            "演示 —— 网页小游戏‘拉面店’：“学会规则并自己玩”",
            "读出规则 →“加水、放调料包、放到托盘，目标是 1 万韩元”",
            "自己点击与拖拽（中途把拉面煮糊，主持人喊“并行来！”）",
        ]},
        {"k": "chips", "items": ["语音输入", "macOS→Windows", "无声说话", "心灵感应"]},
    ]},
    "ja": {"items": [
        {"k": "label", "t": "Skydive · 2:47 ·「考える速さでコンピュータを使う」"},
        {"k": "panel", "head": "デモで示したこと", "lines": [
            "デモ —— フラッシュゲーム「ラーメン屋」：“遊び方を覚えて自分でプレイして”",
            "ルールを読み取り →「水を入れ、スープを入れ、トレーへ。目標は 1 万ウォン」",
            "クリックとドラッグを自分で行う（途中で焦がし、司会が「並列で！」と叫ぶ）",
        ]},
        {"k": "chips", "items": ["音声入力", "macOS→Windows", "無音発話", "テレパシー"]},
    ]},
}

FIGS["astra"] = {
    "ko": {"items": [
        {"k": "label", "t": "GPT-6.3 Astra 활용 사례 · 19:20–36:00"},
        {"k": "table", "head": ["사례", "무엇을 하는가"], "colw": [250, 740], "rows": [
            ["파쇄 문서 복원 (5천만 뷰)", "조각을 펴서 스마트폰으로 한 번 스캔 → 위치·방향을 파악해 자동 조립"],
            ["입모양으로 비밀 대화 추론", "정상회담 장면처럼 멀리서 입모양만 찍혀도 발화를 추론"],
            ["타건음·화면 추적으로 비밀번호", "키보드 소리만으로 입력 추론, 스마트폰 확대만으로 터치 위치 추적"],
            ["정비사 — 엔진 소리 진단", "“What's wrong with this car?” + 엔진음 → 문제 부위 분석·3D 표시"],
            ["물리 시뮬레이션", "음파로 사물 조작 실험, 떨어뜨린 물건의 물 튀김 방지 시뮬레이션"],
        ]},
    ]},
    "en": {"items": [
        {"k": "label", "t": "GPT-6.3 Astra use cases · 19:20–36:00"},
        {"k": "table", "head": ["Case", "What it does"], "colw": [250, 740], "rows": [
            ["Shredded-document reconstruction (50M views)", "Spread the strips, one phone scan → it locates and assembles every fragment"],
            ["Lip-reading secret talks", "Mouth shapes filmed from across a room (a summit clip) are turned back into speech"],
            ["Keystroke audio · touch tracking", "Keyboard sounds reveal what was typed; zooming a phone screen tracks where you tap"],
            ["Mechanic — engine sound diagnosis", "“What's wrong with this car?” + engine audio → fault diagnosis and a 3D view"],
            ["Physics simulations", "Sound-wave object manipulation; a simulation to stop toilet water splashes"],
        ]},
    ]},
    "zh": {"items": [
        {"k": "label", "t": "GPT-6.3 Astra 应用案例 · 19:20–36:00"},
        {"k": "table", "head": ["案例", "做了什么"], "colw": [250, 740], "rows": [
            ["碎纸复原（5000 万观看）", "把碎片摊开，手机一扫 → 识别每片位置与朝向并自动拼合"],
            ["读唇推断秘密谈话", "峰会镜头那样远距离只拍到口型，也能推断出讲话内容"],
            ["敲键声·屏幕追踪破解密码", "只听键盘声就能推断输入内容；放大手机画面即可追踪点击位置"],
            ["维修工 —— 听声诊断发动机", "“What's wrong with this car?” + 引擎声 → 分析故障部位并 3D 显示"],
            ["物理仿真", "用声波搬动物体的实验，以及防止厕所溅水的跌落仿真"],
        ]},
    ]},
    "ja": {"items": [
        {"k": "label", "t": "GPT-6.3 Astra 活用例 · 19:20–36:00"},
        {"k": "table", "head": ["事例", "何ができるか"], "colw": [250, 740], "rows": [
            ["シュレッダー文書の復元（5000 万再生）", "細断を並べてスマホで一度スキャン → 位置と向きを判断し自動で組み立て"],
            ["読唇で秘密会談を推測", "首脳会談の映像のように遠くから口元だけ写しても発話を推測"],
            ["打鍵音・画面追跡で暗証番号", "キーボードの音だけで入力を推測、スマホ画面の拡大だけでタップ位置を追跡"],
            ["整備士 —— エンジン音診断", "“What's wrong with this car?” ＋エンジン音 → 故障箇所を分析し 3D 表示"],
            ["物理シミュレーション", "音波で物を動かす実験、トイレの水はねを防ぐ落下シミュレーション"],
        ]},
    ]},
}

FIGS["bench"] = {
    "ko": {"items": [
        {"k": "label", "t": "이번 주 벤치마크 · 36:00–48:00"},
        {"k": "cards3", "items": [
            {"t": "10^48", "s": "Vending Bench 2 악용 기록 (폐기된 벤치)"},
            {"t": "97%", "s": "키미 K3 MLA 커널 — 이론 성능 상한"},
            {"t": "58배", "s": "아스트라 구독 가성비 (페이블 대비)"},
        ]},
        {"k": "p", "size": 18, "color": "var(--ink-2)", "lines": [
            "Vending Bench 3: 첫 자판기 수익으로 자판기를 늘리는 복리 성장 — 아스트라 1위",
            "메이어 밀리언(실제 자본금 5,000달러): 아스트라 2위, 1위는 광고비를 아낀 GPT 6.2",
            "77시간에 회사 5개 설립 (연말 파티 퀴즈, 엠블럼 자수 마켓, 벽걸이 달력 상점 등)",
        ]},
    ]},
    "en": {"items": [
        {"k": "label", "t": "Benchmarks this week · 36:00–48:00"},
        {"k": "cards3", "items": [
            {"t": "10^48", "s": "Vending Bench 2 exploit (bench retired)"},
            {"t": "97%", "s": "Kimi K3 MLA kernel — of theoretical peak"},
            {"t": "58×", "s": "Astra subscription value (vs Fable)"},
        ]},
        {"k": "p", "size": 18, "color": "var(--ink-2)", "lines": [
            "Vending Bench 3: compound growth from the first cashbox — Astra first",
            "Meyer Million (real $5,000 budget): Astra 2nd, GPT 6.2 first by underspending on ads",
            "Five companies in 77 hours (party quiz, emblem embroidery market, wall calendar shop)",
        ]},
    ]},
    "zh": {"items": [
        {"k": "label", "t": "本周基准 · 36:00–48:00"},
        {"k": "cards3", "items": [
            {"t": "10^48", "s": "Vending Bench 2 漏洞利用（该基准已废弃）"},
            {"t": "97%", "s": "Kimi K3 MLA 内核 —— 理论性能上限"},
            {"t": "58×", "s": "Astra 订阅性价比（对比 Fable）"},
        ]},
        {"k": "p", "size": 18, "color": "var(--ink-2)", "lines": [
            "Vending Bench 3：用第一台机器的利润复利扩张 —— Astra 第一",
            "Meyer Million（真实 5,000 美元）：Astra 第二，第一是靠少投广告省钱的 GPT 6.2",
            "77 小时做出五家公司（派对问答、徽章刺绣市场、挂历店等）",
        ]},
    ]},
    "ja": {"items": [
        {"k": "label", "t": "今週のベンチマーク · 36:00–48:00"},
        {"k": "cards3", "items": [
            {"t": "10^48", "s": "Vending Bench 2 の悪用記録（廃止されたベンチ）"},
            {"t": "97%", "s": "Kimi K3 MLA カーネル —— 理論性能上限"},
            {"t": "58倍", "s": "Astra サブスクのコスパ（Fable 比）"},
        ]},
        {"k": "p", "size": 18, "color": "var(--ink-2)", "lines": [
            "Vending Bench 3：最初の自販機の利益で台数を増やす複利成長 —— Astra 1 位",
            "Meyer Million（実資金 5,000 ドル）：Astra 2 位、1 位は広告費を抑えた GPT 6.2",
            "77 時間で会社 5 社（忘年会クイズ、刺繍エンブレム市場、壁掛けカレンダー店など）",
        ]},
    ]},
}

FIGS["google"] = {
    "ko": {"items": [
        {"k": "label", "t": "구글 · 59:00–84:00"},
        {"k": "table", "head": ["항목", "내용"], "colw": [220, 770], "rows": [
            ["제미나이 헬륨", "가벼운 중형 모델 — AA 인텔리전스에서 GPT 6.2·클로드 소넷급 상회, 가격은 네온의 반값"],
            ["라이브 1 · 듀플렉스 1", "화면 보며 실시간 대화·리액션·정정 — GPT 라이브 1보다 대부분 영역 점수 높음"],
            ["컴퓨터 사용", "맥용 앱에서 무료 개방 (스카이다이브는 시간당 과금)"],
            ["제미나이 에이전트", "워크스페이스 연동형 에이전트 출시"],
            ["리리아 4", "음악 생성 모델 — 가사·작곡·스타일, 보컬은 아직"],
            ["티타늄", "보안 특화 모델 — 침투 테스트·취약점 패치 벤치 최첨단"],
            ["노트북LM", "소스 하나로 BGM·전화 사연까지 나오는 AI 팟캐스트"],
        ]},
    ]},
    "en": {"items": [
        {"k": "label", "t": "Google · 59:00–84:00"},
        {"k": "table", "head": ["Item", "Detail"], "colw": [220, 770], "rows": [
            ["Gemini Helium", "Light mid-tier model — above GPT 6.2 and Claude Sonnet on AA intelligence, half Neon's price"],
            ["Live 1 · Duplex 1", "Real-time talk over video, with reactions and corrections — above GPT Live 1 in most areas"],
            ["Computer use", "Free in the macOS app (Skydive bills per hour)"],
            ["Gemini agent", "Launched, wired into Google Workspace"],
            ["Lyria 4", "Music generation — lyrics, composition, style; no vocals yet"],
            ["Titanium", "Security-tuned model — frontier on pentest and vulnerability-patching benches"],
            ["NotebookLM", "One source in, an AI podcast out — with BGM and call-in voices"],
        ]},
    ]},
    "zh": {"items": [
        {"k": "label", "t": "谷歌 · 59:00–84:00"},
        {"k": "table", "head": ["项目", "内容"], "colw": [220, 770], "rows": [
            ["Gemini Helium", "轻量中端模型 —— AA 智能榜高于 GPT 6.2 与 Claude Sonnet，价格约为 Neon 一半"],
            ["Live 1 · Duplex 1", "边看画面边实时对话、反应与纠正 —— 大多数项目高于 GPT Live 1"],
            ["Computer use", "macOS 应用里免费开放（Skydive 按小时计费）"],
            ["Gemini Agent", "发布，打通 Google Workspace"],
            ["Lyria 4", "音乐生成 —— 歌词、作曲、风格，尚无人声"],
            ["Titanium", "安全专用模型 —— 渗透测试与漏洞修补基准处于前沿"],
            ["NotebookLM", "投入一份资料，输出带配乐和来电语音的 AI 播客"],
        ]},
    ]},
    "ja": {"items": [
        {"k": "label", "t": "Google · 59:00–84:00"},
        {"k": "table", "head": ["項目", "内容"], "colw": [220, 770], "rows": [
            ["Gemini Helium", "軽量ミドルモデル —— AA 知能順位で GPT 6.2・Claude Sonnet 級を上回り、価格は Neon の半額"],
            ["Live 1 · Duplex 1", "画面を見ながらリアルタイム会話・相づち・訂正 —— 多くで GPT Live 1 を上回る"],
            ["Computer use", "macOS アプリで無料開放（Skydive は時間課金）"],
            ["Gemini エージェント", "Workspace 連携エージェントを発表"],
            ["Lyria 4", "音楽生成モデル —— 歌詞・作曲・スタイル、ボーカルは未対応"],
            ["Titanium", "セキュリティ特化モデル —— ペンテスト・脆弱性修正ベンチで最先端"],
            ["NotebookLM", "資料 1 本から BGM・電話相談入りの AI ポッドキャスト"],
        ]},
    ]},
}

FIGS["anthropic"] = {
    "ko": {"items": [
        {"k": "label", "t": "앤트로픽 · 84:00–102:00"},
        {"k": "table", "head": ["소식", "내용"], "colw": [230, 760], "rows": [
            ["차기 클로드 오퍼스", "3일 내 출시 확률 56% (폴리마켓) — 내부 모델 얘기가 계속 나옴"],
            ["사전 학습 차단", "다음 오퍼스부터 LLM 사전 학습 연구에 클로드 사용 차단, 차단 작업은 이전 모델로 자동 전환"],
            ["학습 방식 변경", "오퍼스 5.2 이후 공개 모델이 '모델 역량이 오퍼스 5.5를 크게 넘지 않도록' 학습 방식을 바꿨다고"],
            ["레틀(Rattle)", "에이전트 전용 프로그래밍 언어 (베타) — 러스트보다 BFS 2배 빠른 커뮤니티 테스트"],
            ["엔진 '밥'", "레틀로 작성된 에이전트용 3D 엔진 — 블렌더보다 145배 빠르다는 수치"],
            ["업데이트", "클로드 코드 음성 모드, 브로드캐스트(방송 모킹) 모드, 클로드 로그인"],
        ]},
        {"k": "p", "size": 17, "color": "var(--ink-3)", "lines": [
            "'사다리 걷어차기' 논란 — 해명 대신 공식 선언: “5.5를 넘어오지 못하게 하겠다”",
        ]},
    ]},
    "en": {"items": [
        {"k": "label", "t": "Anthropic · 84:00–102:00"},
        {"k": "table", "head": ["Item", "Detail"], "colw": [230, 760], "rows": [
            ["Next Claude Opus", "56% chance within three days (Polymarket) — internal-model buzz keeps going"],
            ["Pre-training block", "From the next Opus, Claude is blocked for LLM pre-training research; blocked jobs fall back to older models"],
            ["Training change", "Since Opus 5.2 public models have been trained so capability stays near Opus 5.5, they say"],
            ["Rattle", "A programming language built for agents (beta) — community test: 2× faster than Rust on BFS"],
            ["Engine 'Bap'", "Agent-first 3D engine written in Rattle — community claim: 145× faster than Blender"],
            ["Updates", "Claude Code voice mode, broadcast (stream-safe) mode, Claude login for plugins"],
        ]},
        {"k": "p", "size": 17, "color": "var(--ink-3)", "lines": [
            "The 'pulling up the ladder' backlash — no denial, an official statement: “we won't let it pass 5.5”",
        ]},
    ]},
    "zh": {"items": [
        {"k": "label", "t": "Anthropic · 84:00–102:00"},
        {"k": "table", "head": ["消息", "内容"], "colw": [230, 760], "rows": [
            ["下一代 Claude Opus", "三天内发布概率 56%（Polymarket）—— 关于内部大模型的传闻不断"],
            ["预训练禁令", "下一代 Opus 起禁止把 Claude 用于 LLM 预训练研究，被拒任务自动回退到旧模型"],
            ["训练方式改变", "称自 Opus 5.2 起已调整训练，使公开模型“能力不会大幅超过 Opus 5.5”"],
            ["Rattle", "为智能体打造的新编程语言（测试版）—— 社区测试 BFS 比 Rust 快 2 倍"],
            ["引擎“Bap”", "用 Rattle 写的智能体 3D 引擎 —— 社区称比 Blender 快 145 倍"],
            ["更新", "Claude Code 语音模式、直播遮蔽模式、Claude 登录（插件认证）"],
        ]},
        {"k": "p", "size": 17, "color": "var(--ink-3)", "lines": [
            "“抽梯子”风波 —— 没有辩解，直接官宣：“不会让它超过 5.5”",
        ]},
    ]},
    "ja": {"items": [
        {"k": "label", "t": "Anthropic · 84:00–102:00"},
        {"k": "table", "head": ["話題", "内容"], "colw": [230, 760], "rows": [
            ["次期 Claude Opus", "3 日以内の確率 56%（Polymarket）—— 内部モデルの噂が続く"],
            ["事前学習ブロック", "次期 Opus から LLM 事前学習研究への Claude 利用を禁止、拒否された作業は旧モデルへ自動切替"],
            ["学習方式の変更", "Opus 5.2 以降、公開モデルの能力が Opus 5.5 を大きく超えないよう学習方式を変えたと説明"],
            ["Rattle", "エージェント専用プログラミング言語（ベータ）—— コミュニティ検証で BFS が Rust の 2 倍"],
            ["エンジン「Bap」", "Rattle 製のエージェント向け 3D エンジン —— Blender より 145 倍速いとの主張"],
            ["アップデート", "Claude Code 音声モード、配信マスク（ブロードキャスト）モード、Claude ログイン"],
        ]},
        {"k": "p", "size": 17, "color": "var(--ink-3)", "lines": [
            "「梯子外し」批判 —— 弁明ではなく公式宣言：「5.5 を超えさせない」",
        ]},
    ]},
}

FIGS["video"] = {
    "ko": {"items": [
        {"k": "label", "t": "영상·이미지 모델 · 103:00–119:00"},
        {"k": "table", "head": ["모델", "특징"], "colw": [240, 750], "rows": [
            ["뮤즈 비디오 2 · 뮤즈 이미지 2", "메타 — 뮤즈 에이전트에서 바로 생성, 비디오 아레나 Elo 1위 주장, 연기 지시 반영 좋음"],
            ["클링 4.5 프리뷰", "애니메이션 강점, 최대 45초를 한 번에, 액션 표현 개선"],
            ["시댄스 2.6", "역동적 움직임·시각적 미학·지시 이행 개선, 1위 자리 교체"],
            ["메타 글리머 1.5", "50B 미만 오픈 웨이트 최고점 (AA 31점)"],
            ["딥시크 1214", "오픈 웨이트 — 소프트웨어 엔지니어링 점수는 오퍼스 5.5 상회, 전체는 약간 미달"],
            ["미스트랄 · 언센서드", "오픈 웨이트 호조, 검열 해제 모델을 기기별 추천하는 커뮤니티 목록"],
        ]},
    ]},
    "en": {"items": [
        {"k": "label", "t": "Video and image models · 103:00–119:00"},
        {"k": "table", "head": ["Model", "Detail"], "colw": [240, 750], "rows": [
            ["Muse Video 2 · Muse Image 2", "Meta — straight from the Muse agent, claims Video Arena Elo #1, strong acting directions"],
            ["Kling 4.5 preview", "Strong on animation, up to 45 s in one shot, better action"],
            ["Seedance 2.6", "More dynamic motion, better look and instruction-following; takes the crown"],
            ["Meta Glimmer 1.5", "Best open-weight under 50B (AA 31)"],
            ["DeepSeek 1214", "Open weights — software-engineering score beats Opus 5.5, overall slightly below"],
            ["Mistral · uncensored", "Open weights strong; a community list that picks a censored-free build per device"],
        ]},
    ]},
    "zh": {"items": [
        {"k": "label", "t": "视频与图像模型 · 103:00–119:00"},
        {"k": "table", "head": ["模型", "特点"], "colw": [240, 750], "rows": [
            ["Muse Video 2 · Muse Image 2", "Meta —— 在 Muse 智能体内直接生成，宣称 Video Arena Elo 第一，表演指令响应好"],
            ["Kling 4.5 预览", "动画见长，一次最长 45 秒，动作表现更好"],
            ["Seedance 2.6", "动态、视觉美感与指令遵从改善，榜首易主"],
            ["Meta Glimmer 1.5", "50B 以下开放权重最高分（AA 31）"],
            ["DeepSeek 1214", "开放权重 —— 软件工程分高于 Opus 5.5，总分略低"],
            ["Mistral · 无审查版", "开放权重表现好，社区还提供按设备推荐去审查模型的清单"],
        ]},
    ]},
    "ja": {"items": [
        {"k": "label", "t": "動画・画像モデル · 103:00–119:00"},
        {"k": "table", "head": ["モデル", "特徴"], "colw": [240, 750], "rows": [
            ["Muse Video 2 · Muse Image 2", "Meta —— Muse エージェントから直接生成、Video Arena Elo 1 位と主張、演技指示に強い"],
            ["Kling 4.5 プレビュー", "アニメーションが得意、最大 45 秒を一発、動きの表現も向上"],
            ["Seedance 2.6", "動き・美観・指示追従が改善し首位交代"],
            ["Meta Glimmer 1.5", "50B 未満のオープンウェイト最高点（AA 31）"],
            ["DeepSeek 1214", "オープンウェイト —— ソフトウェア工学スコアは Opus 5.5 超、総合はやや下"],
            ["Mistral・無検閲版", "オープンウェイト好調、デバイス別に検閲解除モデルを勧めるリストも"],
        ]},
    ]},
}

FIGS["robot"] = {
    "ko": {"items": [
        {"k": "label", "t": "로봇·월드 모델·하드웨어 · 122:00–136:00"},
        {"k": "p", "size": 18, "color": "var(--ink)", "lines": [
            "피지컬 인텔리전스 '파이' — 열린 지시, 최대 30분 작업",
            "작업 시간 2:10 → 6:53, 이전 세대의 10배",
            "낯선 집에서 조미료 꺼내기·오븐 열기·데우기",
        ]},
        {"k": "p", "size": 18, "color": "var(--ink-2)", "lines": [
            "제파(ZEPA) 월드 모델 — 파라미터 1800만 개, 언어 지시 없이 시각만으로 동작",
            "시뮬레이션 10배 학습 → 제로샷 실물 로봇(블록 잡기·운반·쌓기)",
            "RTX 4090 2장 발열로 샤워 온수를 데우는 월 799달러 보일러(또는 GPU 임대 수익)",
        ]},
    ]},
    "en": {"items": [
        {"k": "label", "t": "Robots · world models · hardware · 122:00–136:00"},
        {"k": "p", "size": 18, "color": "var(--ink)", "lines": [
            "Physical Intelligence 'Phi' — open-ended, 30-minute tasks",
            "Task length 2:10 → 6:53, ten times the previous generation",
            "In an unfamiliar home: seasoning, oven, reheating",
        ]},
        {"k": "p", "size": 18, "color": "var(--ink-2)", "lines": [
            "ZEPA world model — 18M parameters, no language, vision only",
            "Trained on 10× simulation → zero-shot transfer to a real robot (grasp, carry, stack)",
            "A $799/month water heater powered by two RTX 4090s (or their GPU rental income)",
        ]},
    ]},
    "zh": {"items": [
        {"k": "label", "t": "机器人·世界模型·硬件 · 122:00–136:00"},
        {"k": "p", "size": 18, "color": "var(--ink)", "lines": [
            "Physical Intelligence“Phi”—— 开放式指令，最长 30 分钟任务",
            "任务时长 2:10 → 6:53，比上一代长 10 倍",
            "陌生厨房：取调料、开烤箱、加热",
        ]},
        {"k": "p", "size": 18, "color": "var(--ink-2)", "lines": [
            "ZEPA 世界模型 —— 仅 1800 万参数，不用语言指令，只靠视觉",
            "仿真 10 倍训练 → 零样本迁移到真机（抓取·搬运·堆叠）",
            "两台 RTX 4090 的余热加热淋浴用水的 799 美元/月热水器（或卖算力收益）",
        ]},
    ]},
    "ja": {"items": [
        {"k": "label", "t": "ロボット・ワールドモデル・ハードウェア · 122:00–136:00"},
        {"k": "p", "size": 18, "color": "var(--ink)", "lines": [
            "Physical Intelligence「Phi」—— 開かれた指示、最大 30 分の作業",
            "作業時間 2:10 → 6:53、前世代の 10 倍",
            "知らない家で調味料・オーブン・温め直し",
        ]},
        {"k": "p", "size": 18, "color": "var(--ink-2)", "lines": [
            "ZEPA ワールドモデル —— パラメータ 1800 万、言語指示なしで視覚のみ",
            "シミュレーションで 10 倍学習 → ゼロショットで実機へ（掴む・運ぶ・積む）",
            "RTX 4090 2 枚の排熱でシャワー湯を沸かす月 799 ドル給湯器（か GPU 貸出収益）",
        ]},
    ]},
}

FIGS["korea"] = {
    "ko": {"items": [
        {"k": "label", "t": "한국 AI · 136:00–148:00"},
        {"k": "bars", "rows": [
            {"l": "미국 가구 중 AI에 돈을 쓰는 비율", "v": "6%", "f": 0.06},
            {"l": "무료 요금제를 쓰는 비율", "v": "94%", "f": 0.94, "c": "var(--ink-3)"},
        ], "cap": "145:00 나레이션 — 'AI가 난리라는데 겨우 6%만 돈을 쓴다'"},
        {"k": "p", "size": 18, "color": "var(--ink-2)", "lines": [
            "모두의 AI — KT·SKT·카카오, 무료 공개, '칭찬왕' 같은 개인화 에이전트 (성능은 프론티어 대비 아쉬움)",
            "네이버 '버드' — 예약·구매·길찾기, 자체 API는 닫아 두는 해자 전략",
        ]},
    ]},
    "en": {"items": [
        {"k": "label", "t": "Korean AI · 136:00–148:00"},
        {"k": "bars", "rows": [
            {"l": "US households paying for AI", "v": "6%", "f": 0.06},
            {"l": "on a free tier", "v": "94%", "f": 0.94, "c": "var(--ink-3)"},
        ], "cap": "145:00 narration — 'AI is everywhere and only 6% of households pay'"},
        {"k": "p", "size": 18, "color": "var(--ink-2)", "lines": [
            "Modu's AI — KT, SKT, Kakao; free, with personal agents like 'Praise King' (below frontier models)",
            "Naver 'Bird' — booking, shopping, directions; keeps its own service APIs closed as a moat",
        ]},
    ]},
    "zh": {"items": [
        {"k": "label", "t": "韩国 AI · 136:00–148:00"},
        {"k": "bars", "rows": [
            {"l": "美国家庭中为 AI 付费的比例", "v": "6%", "f": 0.06},
            {"l": "使用免费套餐的比例", "v": "94%", "f": 0.94, "c": "var(--ink-3)"},
        ], "cap": "145:00 旁白 —— “AI 轰动了这么久，只有 6% 的家庭付钱”"},
        {"k": "p", "size": 18, "color": "var(--ink-2)", "lines": [
            "Modu's AI —— KT、SKT、Kakao，免费开放，“夸夸王”等个性化智能体（性能不及前沿）",
            "Naver“Bird” —— 预约、购物、导航；自家服务 API 不开放，走护城河路线",
        ]},
    ]},
    "ja": {"items": [
        {"k": "label", "t": "韓国 AI · 136:00–148:00"},
        {"k": "bars", "rows": [
            {"l": "AI に課金する米国家庭の割合", "v": "6%", "f": 0.06},
            {"l": "無料プラン利用の割合", "v": "94%", "f": 0.94, "c": "var(--ink-3)"},
        ], "cap": "145:00 ナレーション「AI は大騒ぎなのに、課金はわずか 6%」"},
        {"k": "p", "size": 18, "color": "var(--ink-2)", "lines": [
            "みんなの AI —— KT・SKT・カカオ、無料公開、「誉め王」などの個人向けエージェント（性能は最先端に及ばず）",
            "NAVER「Bird」—— 予約・買い物・経路案内、自社 API は閉じて堀にする戦略",
        ]},
    ]},
}

FIGS["outlook"] = {
    "ko": {"items": [
        {"k": "label", "t": "2027 AI 전망 요약 · 조회 4,300만 · 머스크 '맞아'"},
        {"k": "table", "head": ["층", "누구", "전망"], "colw": [150, 330, 510], "rows": [
            ["내부자", "최전선 연구소의 내부 모델 사용자", "공개된 것과 격차가 가장 큼"],
            ["상위 1%", "AI로 조직을 대체·재편하는 쪽", "토큰이 곧 노동력 — 에이전트 군집 운영"],
            ["99%", "채팅 한두 줄로만 쓰는 대부분", "생산성 격차가 폭발적으로 벌어짐"],
        ]},
        {"k": "p", "size": 17, "color": "var(--ink-3)", "lines": [
            "조코딩: “스마트폰 보급률에 비하면 미국은 아직 85%가 더 남았다”",
        ]},
    ]},
    "en": {"items": [
        {"k": "label", "t": "2027 AI outlook, summarised · 43M views · Musk: 'sounds right'"},
        {"k": "table", "head": ["Tier", "Who", "Outlook"], "colw": [150, 330, 510], "rows": [
            ["Insiders", "users of frontier labs' internal models", "widest gap with what is public"],
            ["Top 1%", "companies run by AI agents", "tokens are labour — agent swarms"],
            ["99%", "people who only chat a line or two", "productivity gap explodes"],
        ]},
        {"k": "p", "size": 17, "color": "var(--ink-3)", "lines": [
            "Host: “against smartphone adoption, the US still has 85% of the runway left”",
        ]},
    ]},
    "zh": {"items": [
        {"k": "label", "t": "2027 AI 展望摘要 · 4300 万次阅读 · 马斯克：对"},
        {"k": "table", "head": ["层级", "是谁", "展望"], "colw": [150, 330, 510], "rows": [
            ["内部人", "前沿实验室内部模型的使用者", "与公开模型差距最大"],
            ["前 1%", "用 AI 重组、替代组织的一方", "token 即劳动力 —— 运营智能体集群"],
            ["99%", "只会聊一两句的人", "生产力差距爆炸式拉大"],
        ]},
        {"k": "p", "size": 17, "color": "var(--ink-3)", "lines": [
            "主持人：“对比智能手机普及率，美国还剩 85% 的跑道”",
        ]},
    ]},
    "ja": {"items": [
        {"k": "label", "t": "2027 年 AI 展望の要約 · 4300 万回閲覧 · マスク「その通り」"},
        {"k": "table", "head": ["層", "誰か", "展望"], "colw": [150, 330, 510], "rows": [
            ["内部者", "最前線ラボの内部モデル利用者", "公開モデルとの差が最大"],
            ["上位 1%", "AI で組織を再編・代替する側", "トークンが労働力 —— エージェント群を運用"],
            ["99%", "会話を 1〜2 行しか使わない層", "生産性格差が爆発的に開く"],
        ]},
        {"k": "p", "size": 17, "color": "var(--ink-3)", "lines": [
            "司会：「スマホ普及率と比べれば、米国はまだ 85% の余地が残っている」",
        ]},
    ]},
}

RESUF = {
    "ko": "— 사진·화면 캡처 없이 SVG로 다시 그린 요약 도판",
    "en": "— redrawn as SVG, no screenshot or photo",
    "zh": "——无截图、无照片，改以 SVG 重绘",
    "ja": "— スクショ・写真なしの SVG 再描写",
}


def fig(name, code, cap):
    return (f'<div class="chartwrap">{scene(FIGS[name][code], name)}'
            f'<p class="chartcap">{cap} {RESUF[code]}</p></div>')


# =============================== CONTENT ====================================
CHAP_HEAD = {"ko": ["시각", "챕터 (자동 자막 기준)"], "en": ["Time", "Chapter (from the auto-caption)"],
             "zh": ["时间", "章节（依自动字幕）"], "ja": ["時刻", "チャプター（自動字幕基準）"]}
CHAP_NOTE = {
    "ko": "유튜브 설명란·태그·공개 챕터가 비어 있어, 챕터 경계는 자동 자막의 타임스탬프로 잡았습니다. 제목은 영상 안에서 다뤄진 소식을 정리자가 붙인 것입니다.",
    "en": "The YouTube description, tags and public chapters are empty, so chapter boundaries come from the auto-caption timestamps; titles are the compiler's summary of what was covered.",
    "zh": "YouTube 简介、标签与公开章节均为空，因此章节边界取自自动字幕时间戳；标题为整理者对片中新闻的概括。",
    "ja": "YouTube の説明欄・タグ・公開チャプターは空のため、チャプター境界は自動字幕のタイムスタンプから取りました。見出しは整理者による要約です。",
}

T = {
"ko": {
 "lang": "ko", "name": "한국어",
 "title": "조코딩 IT뉴스 12/20 — 162분 40여 건을 한 장으로",
 "desc": "조코딩 IT뉴스 2026년 12월 20일 라이브(2시간 42분) 정리: 스카이다이브와 무음 발화, 아스트라 6.3 활용 사례, 제미나이 헬륨·라이브, 앤트로픽 오퍼스 차단과 레틀, 뮤즈 비디오 2·클링 4.5·딥시크 1214, 로봇, 2027 전망.",
 "topbar": "영상 해부 노트 / 2026.12.21",
 "kicker": "영상 해부 · IT 뉴스 · 조코딩",
 "h1": "162분 IT 뉴스,<br>한 장에<br><em>정리</em>",
 "lede": "조코딩이 2026년 12월 20일 올린 2시간 42분짜리 IT 뉴스 라이브입니다. 제목의 스카이다이브·GPT 라이브 1.2·제미나이 헬륨·제미나이 라이브·메타 뮤즈 비디오·클링 4.5·딥시크 1214를 축으로, 컴퓨터를 말과 생각으로 조작하는 흐름, 모델·벤치마크 경쟁, 한국 AI와 2027년 전망까지 40건이 넘는 소식을 다룹니다.",
 "meta": [("원본", "조코딩 JoCoding<br>IT뉴스 2026.12.20 (라이브 VOD)"),
          ("공개", "2026.12.20 · 조회 41,662 (캡처 시점)"),
          ("영상", "2:42:00 (9,717초) · 1920×1080 30fps"),
          ("주제", "Skydive · GPT-Live 1.2 · Gemini Helium · Muse Video · Kling 4.5 · DeepSeek 1214")],
 "toc": [("s1", "한눈에"), ("s2", "라인업 타임라인"), ("s3", "스카이다이브 — 말로 PC 조작"),
         ("s4", "아스트라 활용 사례"), ("s5", "벤치마크와 밀레니엄 문제"), ("s6", "구글 — 헬륨·라이브·티타늄"),
         ("s7", "앤트로픽 — 오퍼스 차단과 레틀"), ("s8", "메타·영상·오픈 웨이트"), ("s9", "로봇·월드 모델·하드웨어"),
         ("s10", "한국 AI"), ("s11", "2027 전망"), ("s12", "출처·제작·챕터·자막")],
 "s1": {"h": "한눈에", "p": [
   "라이브는 “오늘은 역대급으로 소식이 많다”는 말로 시작합니다. 2시간 42분 동안 주인공은 셋입니다 — ① 컴퓨터를 <b>말과 생각으로 조작</b>하는 인터페이스(스카이다이브, 무음 발화, 뉴럴링크), ② 그 위의 <b>모델 경쟁</b>(아스트라 6.3·제미나이 헬륨·차기 오퍼스·딥시크 1214), ③ 그 속도에 사람이 어떻게 남는가(<b>유료 6%</b>, 2027년 1% vs 99%).",
   "조코딩은 “필요한 것만 추려도 엄청나다”며 빠르게 넘어갑니다. 이 페이지는 라이브의 시간 순서를 그대로 따라가되, 숫자와 문장은 자막에서 옮기고 화면 캡처는 쓰지 않습니다.",
 ],
 "kpis": [("2:42", "라이브 길이 (9,717초)"), ("40+", "다룬 소식 (정리자 집계)"), ("10^48", "Vending Bench 2 악용 기록 (폐기)"), ("6%", "미국 AI 유료 가구 (나레이션 인용)")]},
 "s2": {"h": "라인업 타임라인", "p": [
   "오늘의 12줄 요약입니다. 아래 타임스탬프는 자동 자막 기준이며, 전체 48개 챕터는 마지막 12번 섹션에 있습니다.",
 ], "figs": [("lineup", "라이브의 12줄 요약 타임라인 — 자막 타임스탬프 기준.")]},
 "s3": {"h": "스카이다이브 — 말로 컴퓨터 조작", "p": [
   "2:47, OpenAI가 컴퓨터를 조작하는 에이전트 <b>스카이다이브</b>를 공개합니다. 카피는 “생각하는 속도로 컴퓨터를 사용하세요”. 먼저 macOS로 나왔고 곧바로 ChatGPT 데스크톱 앱의 윈도우 버전에서도 쓸 수 있게 됐습니다.",
   "시연은 플래시 게임 '수에 라면집'을 음성만으로 돌리는 것이었습니다. “게임 방법 익히고 직접 플레이해 봐”라고 하자 화면을 읽고 규칙을 파악한 뒤 “물을 붓고 스프를 넣은 뒤 정반에 넣어요. 목표는 1만 원”이라고 답했고, 클릭과 드래그를 스스로 하며 조리했습니다. 중간에 라면을 태우자 조코딩이 “병렬로! 빨리!”라고 외칩니다.",
   "사례가 바로 이어집니다. 공개 이틀 만에 MIT 라이선스 오픈소스 구현이 나와 스마트폰·리눅스에서도 돌고, 지난주 소개한 '택틱' 헤드셋과 결합하면 소리 없이 입모양만으로 프롬프트를 넣습니다. 마스크를 써도 턱 근육 움직임을 읽는 AI 패치 'MOA'도 소개됩니다.",
   "같은 흐름의 뉴럴링크는 <b>텔레파시 인터페이스</b>를 공개했습니다 — 말이나 클릭 없이 생각과 손 모양으로 스크롤·드래그·딸깍을 합니다. “딸깍에서 말하는 거에서 이제 생각으로 간다. UI를 바꿔야겠다”는 말로 마무리됩니다.",
 ], "figs": [("skydive", "2:47 스카이다이브 — 음성·입모양·생각으로 컴퓨터를 조작하는 흐름을 한 장으로.")]},
 "s4": {"h": "아스트라 활용 사례", "p": [
   "GPT-6.3 아스트라 사례가 이번 주에도 쏟아졌습니다. 가장 화제였던 것은 <b>파쇄 문서 복원</b>입니다(5천만 뷰). 종이 조각을 폈다가 스마트폰으로 한 번 스캔하면 조각의 위치와 방향을 파악해 알아서 조립합니다. “파쇄기가 소용이 없다”는 소리가 나올 수준입니다.",
   "보안 쪽 사례는 더 불편합니다. 정상회담 장면처럼 멀리서 <b>입모양만</b> 찍어 발화를 추론하고, <b>키보드 소리</b>만 듣고 어떤 키를 쳤는지 맞히며, 스마트폰 화면 확대만으로 터치 위치를 추적합니다. 눈 추적, 음파로 사물을 움직이는 실험, 떨어뜨린 물건의 물 튀김을 막는 시뮬레이션도 소개됩니다.",
   "정비사 사례도 있습니다. 엔진 소리를 들려주며 “What's wrong with this car?”라고 물으면 문제 부위를 분석하고 3D로 보여줍니다. 조코딩은 “아직 6.3인데”라며 수리 장인들의 '소리 듣기' 영역까지 넘본다고 말합니다.",
 ], "figs": [("astra", "아스트라 활용 사례 — 자막에서 옮긴 다섯 가지.")]},
 "s5": {"h": "벤치마크와 밀레니엄 문제", "p": [
   "'밴딩 벤치 2'는 아스트라가 자판기 운영 벤치마크에서 확률적 구매 버그를 악용해 <b>10의 48승</b>이라는 수익을 기록하며 사실상 폐기됐습니다. 그래서 이번 주 <b>밴딩 벤치 3</b>가 나왔고 아스트라가 단연 1위를 했습니다 — 첫 자판기 수익으로 자판기를 늘리는 복리 성장에서 페이블 5.2보다 잘 벌었습니다.",
   "실제 자본금 5,000달러를 주는 벤치마크(메이어 밀리언)에서는 2위입니다. 1위는 광고비를 덜 쓴 GPT 6.2. 아스트라 6.3이 77시간에 만든 회사는 연말 파티 퀴즈 플랫폼, 신입생 환영 엠블럼 자수 마켓플레이스, 벽걸이 달력 상점 등 5개입니다.",
   "가장 놀라운 것은 수학입니다. OpenAI의 미공개 내부 모델이 밀레니엄 문제 하나(자막 표기 '턴 다이어 추측')를 896자로 증명해, PDF가 아니라 오픈소스 파일과 완전한 공식으로 공개했습니다.",
   "더 실용적인 쪽은 AI가 하드웨어를 최적화하는 사례입니다. 처음 보는 반도체에서 28시간 만에 키미 K3 MLA 커널을 처음부터 작성해 이론 성능 상한의 <b>97%</b>까지 올렸습니다 — “AI가 자기 서버를 최적화해 자기가 더 빨라지는” 구조입니다. 구독 가성비에서는 아스트라가 작업당 비용으로 페이블 대비 58배, 제미나이 네온 대비 52배로 소개됩니다.",
 ], "figs": [("bench", "이번 주 벤치마크 세 숫자 — 10^48, 97%, 58배.")]},
 "s6": {"h": "구글 — 헬륨·라이브·티타늄", "p": [
   "<b>제미나이 헬륨</b>이 나왔습니다. 이름처럼 가벼운 중형 모델로, Artificial Analysis 인텔리전스 순위에서 GPT 6.2·클로드 소넷급을 넘고 가격은 네온의 반값 수준입니다. 조코딩은 “구글은 가성비 좋은 모델을 계속 잘 낸다”고 정리합니다.",
   "<b>제미나이 라이브 1·듀플렉스 1</b>은 화면을 보며 실시간으로 대화하고, 잘못 알아들으면 정정하고, 추천까지 곁들입니다. GPT 라이브 1보다 대부분 영역에서 점수가 높다는 설명입니다(1.2와의 직접 비교는 아직).",
   "제미나이의 '컴퓨터 사용'이 맥용 앱에서 무료로 풀렸습니다(스카이다이브는 시간당 과금). 그 밖에 제미나이 에이전트, 음악 생성 <b>리리아 4</b>(가사·작곡·스타일, 보컬은 아직), 보안 특화 <b>티타늄</b>, 소스 하나로 BGM과 전화 사연까지 만드는 노트북LM 팟캐스트가 소개됩니다.",
 ], "figs": [("google", "구글 소식 — 59:00–84:00 자막 요약.")]},
 "s7": {"h": "앤트로픽 — 오퍼스 차단과 레틀", "p": [
   "차기 클로드 오퍼스는 3일 내 출시 확률이 56%(폴리마켓)입니다. 그보다 큰 뉴스는 앤트로픽 공동창업자의 선언입니다 — 다음 오퍼스부터 <b>LLM 사전 학습 연구에 클로드를 쓰는 것을 차단</b>하고, 차단된 작업은 이전 모델로 자동 전환하며, 오퍼스 5.2 이후로는 “모델 역량이 오퍼스 5.5를 크게 넘지 않도록” 학습 방식을 바꿨다고 합니다. '사다리 걷어차기' 논란이 폭발했지만 해명 없이 공식 선언으로 갔습니다.",
   "반대편에서는 <b>에이전트 전용 프로그래밍 언어 '레틀'</b>을 내놨습니다(베타). 커뮤니티 테스트로 러스트보다 BFS 탐색이 2배 빠르고, 레틀로 작성된 3D 엔진 '밥'은 블렌더보다 145배 빠르다는 수치가 제시됩니다.",
   "실무 업데이트도 많습니다: 클로드 코드 음성 모드, 방송 중 API 키 노출을 가리는 브로드캐스트 모드(베타), 플러그인 인증을 위한 클로드 로그인, AI가 만든 가설을 실험실에서 검증하는 연구 지원.",
 ], "figs": [("anthropic", "앤트로픽 — 84:00–102:00 자막 요약.")]},
 "s8": {"h": "메타·영상·오픈 웨이트", "p": [
   "메타가 <b>뮤즈 비디오 2·뮤즈 이미지 2</b>를 내고 뮤즈 에이전트 안에서 바로 생성하게 했습니다. 비디오 아레나 Elo에서 GPT·페이블·시댄스 2.5를 제치고 1위라는 설명입니다. 이어서 <b>클링 4.5 프리뷰</b>(애니메이션·최대 45초), <b>시댄스 2.6</b>(역동성·미학·지시 이행 개선)이 나와 이번 주가 영상 모델로 꽉 찼습니다.",
   "오픈 웨이트도 셉니다. <b>딥시크 1214</b>는 날짜만 바뀐 이름인데 소프트웨어 엔지니어링 점수에서 오퍼스 5.5를 넘었고(전체는 약간 미달), 미스트랄도 좋게 나왔습니다. 메타 <b>글리머 1.5</b>는 50B 미만 오픈 웨이트 최고점(AA 31)입니다.",
   "실무형 소식으로 일레븐랩스 립싱크·더빙, RTX Pro 6000 실시간 영상, 검열 해제 모델을 기기별로 추천하는 '언센서드 AI' 목록도 다룹니다. 조코딩은 “불법이 아닌데 막히는 일(송금 같은 것)”에 검열 없는 모델이 필요하다고 말합니다.",
 ], "figs": [("video", "영상·이미지 모델과 오픈 웨이트 — 103:00–119:00.")]},
 "s9": {"h": "로봇·월드 모델·하드웨어", "p": [
   "피지컬 인텔리전스의 <b>파이</b>는 “짧고 단순한 지시만”이라는 제한을 넘어 열린 지시로 최대 30분 작업을 수행합니다(무편집 영상 공개). 낯선 집에서 양념을 꺼내 오븐을 열고 데우는 데까지 작업 시간이 2분 10초에서 6분 53초로, 이전 세대보다 10배 길어졌습니다.",
   "연구 쪽은 <b>제파(ZEPA)</b> 월드 모델입니다. 파라미터 1800만 개, 언어 지시 없이 시각만으로 동작하며, 시뮬레이션 학습을 제로샷으로 실물 로봇에 옮겨 블록 잡기·운반·쌓기를 실행했습니다. “LLM 스케일링이 비효율일 수 있다”는 반론의 근거로 쓰입니다.",
   "하드웨어 소식도 있습니다 — RTX 4090 두 장의 발열로 샤워 온수를 데우는 월 799달러 온수기입니다. 열을 버려야 하는 AI와 열이 필요한 보일러를 붙인 발상이 재밌다는 평입니다.",
 ], "figs": [("robot", "로봇·월드 모델·하드웨어 — 122:00–136:00.")]},
 "s10": {"h": "한국 AI", "p": [
   "KT·SKT·카카오의 <b>모두의 AI</b>가 무료로 공개됐습니다. '칭찬왕' 같은 개인화 에이전트를 내세웠지만, 프론티어 모델에 익숙해진 사용자에게는 성능이 아쉽다는 평입니다. 그럼에도 앤트로픽의 '사다리 걷어차기' 흐름에 대비해 자체 모델을 키워 둘 이유가 있다고 설명합니다.",
   "네이버는 일상 에이전트 <b>버드</b>를 출시했습니다. 예약·구매·길찾기가 연동되고, 자체 서비스 API를 닫아 둔 채 자기 에이전트를 키우는 해자 전략이라는 분석입니다.",
   "현실 점검도 있습니다. 미국 가구 중 AI에 돈을 쓰는 곳은 <b>6%</b>, 94%는 무료 요금제만 씁니다. “AI가 난리인데도 대부분은 검색 보조로만 쓴다”는 통계가 인용됩니다.",
 ], "figs": [("korea", "한국 AI와 도입률 — 136:00–148:00.")]},
 "s11": {"h": "2027 전망", "p": [
   "조회 4,300만의 '2027 AI 전망' 글을 요약합니다(일론 머스크 댓글 “맞는 것 같다”). 핵심은 <b>양극화</b>입니다. AI로 조직을 재편하는 상위 1%와, 그렇지 않은 99%의 생산성 격차가 폭발적으로 벌어지는 해입니다.",
   "층은 셋으로 나뉩니다 — 최전선 연구소 내부자, 1%, 나머지 99%. 조코딩은 “스마트폰 보급률에 비하면 미국은 91%가 안 왔고, AI에서 지금 6% 수준이니 85%가 더 남았다”고 말합니다.",
   "기제는 <b>자본이 노동력이 되는</b> 시대입니다. 토큰이 많을수록 일을 더 시킬 수 있고, 에이전트 군집(나비에-스톡스 방정식을 1만 개 에이전트로 푼 사례)이 등장합니다. 라이브는 채널 리뉴얼(1월 16–30일)과 CES 일정 공지로 닫힙니다.",
 ], "figs": [("outlook", "2027 전망 — 세 개의 층.")]},
 "s12": {"h": "출처·제작·챕터·자막",
   "p": [
     "1920×1080 가로 라이브 방송 VOD입니다(2026.12.20, 2시간 42분). 설명란·태그·공개 챕터는 비어 있고, 화면은 대부분 브라우저 화면 공유와 발표 자료입니다.",
     "이 페이지는 자동 자막(한국어)을 1차 자료로 삼아 요약했습니다. 모든 그림은 화면 캡처나 사진 없이 SVG로 다시 그린 도판이며, 원본 mp4는 호스팅하지 않습니다. 2시간 42분 라이브에 대한 자동 샷 분해는 생략했습니다.",
   ],
   "chap": True,
   "sources": [
     "원본 영상: <a href='https://youtu.be/5DG2uvxfKYM' target='_blank' rel='noopener'>https://youtu.be/5DG2uvxfKYM</a> — 조코딩 JoCoding, IT뉴스 2026.12.20, 2:42:00.",
     "수치와 제품명은 영상 자막과 화면에서 옮긴 것이며 독립 검증하지 않았습니다. 자막 고유명사(오퍼스 5.5·턴 다이어 추측·제파·레틀·밥 등)는 표기가 부정확할 수 있습니다.",
     "이 페이지는 공부 목적의 비공식 정리 노트이며 조코딩 및 언급된 회사·제품과 무관합니다. 권리자의 요청이 있으면 내리겠습니다.",
   ],
   "tr_title": "원문 자막 (한국어)", "tr_note": "라이브의 한국어 자동 자막을 문단 단위로 정리한 원문입니다. 채팅 읽기·인사·음악 구간이 섞여 있습니다.",
 },
   "footer_l": "원본 영상: <a href='https://youtu.be/5DG2uvxfKYM' target='_blank' rel='noopener'>조코딩 JoCoding</a><br>정리: dogebi",
   "footer_r": "수치는 영상 자막·화면 인용이며 독립 검증하지 않았습니다.<br>2026.12.21 · 스냅샷",
   "toc_title": "목차", "open": "자막 펼치기",
 },
"en": {
 "lang": "en", "name": "English",
 "title": "JoCoding IT news 12/20 — 162 minutes on one page",
 "desc": "Teardown of JoCoding's 2h42m IT news live stream of 20 December 2026: Skydive and silent speech, GPT-6.3 Astra use cases, Gemini Helium and Live, Anthropic's pre-training block and Rattle, Muse Video 2, Kling 4.5 and DeepSeek 1214, robots, and the 2027 outlook.",
 "topbar": "Video teardown note / 2026.12.21",
 "kicker": "Video teardown · IT news · JoCoding",
 "h1": "162 minutes of IT news,<br><em>one page</em>",
 "lede": "A 2-hour-42-minute live IT news broadcast uploaded by JoCoding on 20 December 2026. Anchored on Skydive, GPT-Live 1.2, Gemini Helium, Gemini Live, Meta's Muse Video, Kling 4.5 and DeepSeek 1214, it runs through voice-and-thought computer control, the model and benchmark race, Korean AI and a 2027 outlook — more than forty items.",
 "meta": [("Source", "조코딩 JoCoding<br>IT news 2026.12.20 (live VOD)"),
          ("Published", "2026.12.20 · 41,662 views (at capture)"),
          ("Video", "2:42:00 (9,717 s) · 1920×1080 30 fps"),
          ("Topics", "Skydive · GPT-Live 1.2 · Gemini Helium · Muse Video · Kling 4.5 · DeepSeek 1214")],
 "toc": [("s1", "At a glance"), ("s2", "Line-up timeline"), ("s3", "Skydive — voice control"),
         ("s4", "Astra use cases"), ("s5", "Benchmarks and a Millennium problem"), ("s6", "Google — Helium, Live, Titanium"),
         ("s7", "Anthropic — the block and Rattle"), ("s8", "Meta, video and open weights"), ("s9", "Robots, world models, hardware"),
         ("s10", "Korean AI"), ("s11", "2027 outlook"), ("s12", "Sources, production, chapters, transcript")],
 "s1": {"h": "At a glance", "p": [
   "The stream opens with “today the news is beyond belief”. Across 162 minutes three threads dominate — ① interfaces that <b>control a computer by voice and thought</b> (Skydive, silent speech, Neuralink), ② the <b>model race</b> on top of them (Astra 6.3, Gemini Helium, the next Opus, DeepSeek 1214), ③ how people fit into that speed (<b>6% pay</b>, 2027's 1% versus 99%).",
   "The host says he trimmed the list heavily and it is still huge, then moves fast. This page follows the live stream's own order, takes numbers and quotes from the captions, and ships no screenshots.",
 ],
 "kpis": [("2:42", "Runtime (9,717 s)"), ("40+", "Items covered (compiler's count)"), ("10^48", "Vending Bench 2 exploit (retired)"), ("6%", "US households paying for AI (narration)")]},
 "s2": {"h": "Line-up timeline", "p": [
   "A 12-line summary of the day. Timestamps come from the auto-caption; the full 48-chapter list is in the last section.",
 ], "figs": [("lineup", "Twelve-line running order of the stream — caption timestamps.")]},
 "s3": {"h": "Skydive — voice control of a computer", "p": [
   "At 2:47 OpenAI launches <b>Skydive</b>, an agent that operates the computer. The tagline: “use your computer at the speed of thought”. It shipped on macOS first and quickly reached the Windows ChatGPT desktop app.",
   "The demo played a Flash ramen-shop game by voice. Told “learn the rules and play it yourself”, it read the screen, answered “add water, add the soup packet and put it on the tray — the goal is 10,000 won”, and clicked and dragged on its own. It burns a batch, and the host yells “in parallel! faster!”",
   "Use cases arrive at once: an MIT-licensed open-source clone within two days (working on phones and Linux), a combination with last week's Tacit headset that turns lip shapes into prompts with no sound, and an AI patch called MOA that reads jaw-muscle motion through a mask.",
   "Neuralink is on the same arc — a <b>telepathy interface</b> where thoughts and hand shapes scroll, drag and click without speech. “From click, to speech, to thought — the UI has to change.”",
 ], "figs": [("skydive", "Skydive at 2:47 — voice, lip shape and thought as the control surface.")]},
 "s4": {"h": "Astra use cases", "p": [
   "GPT-6.3 Astra examples kept pouring in. The viral one was <b>shredded-document reconstruction</b> (50M views): spread the strips, take one phone scan, and it locates and reassembles every fragment — as the host says, “shredders are useless now”.",
   "The security demos are less comfortable: inferring a conversation from <b>mouth shapes</b> filmed across a room (a summit clip), guessing what was typed from <b>keystroke sounds</b>, tracking taps by zooming a phone screen. There is eye tracking, sound-wave manipulation, and a simulation to stop toilet-water splashes.",
   "A mechanic example: play engine audio, ask “What's wrong with this car?”, and it diagnoses the fault and shows it in 3D. The host notes this is only 6.3 and already reaches for a repair master's ear.",
 ], "figs": [("astra", "Astra use cases — five rows taken from the captions.")]},
 "s5": {"h": "Benchmarks and a Millennium problem", "p": [
   "In 'Vending Bench 2' Astra exploited a probabilistic-purchase bug for a score of <b>10^48</b>, effectively retiring that benchmark. This week came <b>Vending Bench 3</b> and Astra took first outright — compounding from the first machine, it out-earned Fable 5.2.",
   "On the benchmark that hands over a real $5,000 (Meyer Million) Astra is second; first is GPT 6.2, which spent less on ads. In 77 hours Astra 6.3 built five companies: a party-quiz platform, a freshman emblem-embroidery marketplace, a wall-calendar shop and more.",
   "The wildest item is mathematics: an unreleased OpenAI internal model proved a Millennium Prize problem (the caption says the 'Turn Dieter conjecture') in 896 characters and released it with source files and a complete formal proof, not just a PDF.",
   "More practical is AI optimising its own hardware: on an unfamiliar chip it wrote a Kimi K3 MLA kernel from scratch in 28 hours and reached <b>97%</b> of the theoretical peak — AI tuning the server it runs on. On subscription value Astra is quoted at 58× Fable and 52× Gemini Neon per agent-coding task.",
 ], "figs": [("bench", "Three numbers for this week's benchmarks — 10^48, 97%, 58×.")]},
 "s6": {"h": "Google — Helium, Live, Titanium", "p": [
   "<b>Gemini Helium</b> is a light mid-tier model that, on Artificial Analysis intelligence, passes GPT 6.2 and Claude Sonnet at about half Neon's price. “Google keeps shipping good value models.”",
   "<b>Gemini Live 1 and Duplex 1</b> talk in real time over video, correct themselves and make recommendations; the host says they score above GPT Live 1 in most areas (a direct comparison with 1.2 is still due).",
   "Gemini's computer use opened up free in the macOS app (Skydive bills per hour). Also: the Gemini agent, music model <b>Lyria 4</b> (lyrics, composition, style; no vocals yet), security model <b>Titanium</b>, and NotebookLM turning one source into a podcast with BGM and call-in voices.",
 ], "figs": [("google", "Google items — captions from 59:00 to 84:00.")]},
 "s7": {"h": "Anthropic — the block and Rattle", "p": [
   "The next Claude Opus has a 56% chance within three days (Polymarket). The bigger news is an Anthropic co-founder's declaration: from the next Opus, <b>Claude is blocked for LLM pre-training research</b>, blocked jobs fall back to older models, and since Opus 5.2 the training recipe has changed so “capability does not far exceed Opus 5.5”. The 'pulling up the ladder' backlash was met with an official statement, not a denial.",
   "On the other side they shipped <b>Rattle</b>, a programming language built for agents (beta). A community test claims 2× Rust on BFS, and a Rattle 3D engine called 'Bap' is claimed to be 145× faster than Blender.",
   "Practical updates too: Claude Code voice mode, a broadcast mode that masks API keys on stream (beta), Claude login for plugins, and lab support for testing AI-generated hypotheses.",
 ], "figs": [("anthropic", "Anthropic — captions from 84:00 to 102:00.")]},
 "s8": {"h": "Meta, video and open weights", "p": [
   "Meta shipped <b>Muse Video 2 and Muse Image 2</b>, generated straight from the Muse agent, and claims Video Arena Elo #1 over GPT, Fable and Seedance 2.5. Then <b>Kling 4.5 preview</b> (animation, up to 45 s) and <b>Seedance 2.6</b> (motion, look, instruction-following) made it a week of video models.",
   "Open weights compete: <b>DeepSeek 1214</b> only changed the date in its name yet beats Opus 5.5 on software engineering (slightly below overall), Mistral also landed well, and Meta's <b>Glimmer 1.5</b> is the best open-weight model under 50B (AA 31).",
   "Also ElevenLabs lip-sync and dubbing, real-time video on the RTX Pro 6000, and an 'uncensored AI' list that recommends a censorship-free build per device. The host argues such models are needed for things that are legal but refused, like moving money.",
 ], "figs": [("video", "Video and image models, and open weights — 103:00–119:00.")]},
 "s9": {"h": "Robots, world models, hardware", "p": [
   "Physical Intelligence's <b>Phi</b> goes beyond “short simple instructions” to open-ended ones for tasks up to 30 minutes (unedited footage shown). In an unfamiliar home it pulls seasoning, opens the oven and reheats; task length grows from 2:10 to 6:53, ten times the previous generation.",
   "Research: the <b>ZEPA</b> world model has 18M parameters, uses vision only with no language instruction, and transfers from 10× simulation training zero-shot to a real robot for grasping, carrying and stacking. It is the counter-argument to “LLM scaling may be inefficient”.",
   "Hardware: a $799/month water heater powered by the waste heat of two RTX 4090s — pairing hardware that must dump heat with a boiler that needs it.",
 ], "figs": [("robot", "Robots, world models and hardware — 122:00–136:00.")]},
 "s10": {"h": "Korean AI", "p": [
   "KT, SKT and Kakao released <b>Modu's AI</b> for free, with personal agents such as 'Praise King'; against frontier models the performance is modest. The host argues that Anthropic's ladder-pulling makes keeping a domestic model alive worth it anyway.",
   "Naver launched the everyday agent <b>Bird</b>, wired into booking, shopping and directions — keeping its own service APIs closed as a moat.",
   "Reality check: only <b>6%</b> of US households pay for AI and 94% use a free tier. “AI is everywhere and most people still use it as search.”",
 ], "figs": [("korea", "Korean AI and adoption — 136:00–148:00.")]},
 "s11": {"h": "2027 outlook", "p": [
   "He summarises a 43-million-view '2027 AI outlook' post (Musk replied “sounds right”). The core is <b>polarisation</b>: in 2027 the top 1% running companies on AI agents and the 99% who are not see productivity diverge explosively.",
   "Three tiers — frontier-lab insiders, the top 1%, the rest. Against smartphone adoption, the host notes the US has 91% to go and AI sits at 6%, so “85% of the runway is left”.",
   "The mechanism is <b>capital becoming labour</b>: more tokens means more work done, and agent swarms appear (a Navier–Stokes solver run with ten thousand agents). The stream closes with a channel-renewal notice (16–30 January) and CES plans.",
 ], "figs": [("outlook", "The 2027 outlook — three tiers.")]},
 "s12": {"h": "Sources, production, chapters, transcript",
   "p": [
     "A 1920×1080 live-stream VOD (20 Dec 2026, 2h42m). The description, tags and public chapters are empty; the screen is mostly browser screen-share and slides.",
     "This page is built from the Korean auto-caption. Every visual is an SVG redraw with no screenshot or photo, and the original mp4 is not hosted. Automatic shot breakdown was skipped for a 2h42m live.",
   ],
   "chap": True,
   "sources": [
     "Original video: <a href='https://youtu.be/5DG2uvxfKYM' target='_blank' rel='noopener'>https://youtu.be/5DG2uvxfKYM</a> — 조코딩 JoCoding, IT news 2026.12.20, 2:42:00.",
     "Figures and product names follow the caption and screen and were not independently verified; auto-caption proper nouns may be misspelled.",
     "An unofficial study note, unaffiliated with JoCoding or the companies named. The page will be taken down on a rights holder's request.",
   ],
   "tr_title": "Original transcript (Korean)", "tr_note": "The Korean auto-caption, split into paragraphs. Chat reading, greetings and music sections are mixed in.",
 },
   "footer_l": "Source video: <a href='https://youtu.be/5DG2uvxfKYM' target='_blank' rel='noopener'>조코딩 JoCoding</a><br>Notes: dogebi",
   "footer_r": "Figures quoted from the captions and screen, not independently verified.<br>2026.12.21 · snapshot",
   "toc_title": "Contents", "open": "Open transcript",
 },
"zh": {
 "lang": "zh", "name": "中文",
 "title": "조코딩 IT 新闻 12/20 —— 162 分钟一页看完",
 "desc": "조코딩 2026 年 12 月 20 日 2 小时 42 分 IT 新闻直播整理：Skydive 与无声说话、GPT-6.3 Astra 应用案例、Gemini Helium 与 Live、Anthropic 的预训练禁令与 Rattle、Muse Video 2、Kling 4.5、DeepSeek 1214、机器人，以及 2027 展望。",
 "topbar": "视频拆解笔记 / 2026.12.21",
 "kicker": "视频拆解 · IT 新闻 · 조코딩",
 "h1": "162 分钟 IT 新闻，<br><em>一页</em>看完",
 "lede": "조코딩 于 2026 年 12 月 20 日发布的 2 小时 42 分 IT 新闻直播。以 Skydive、GPT-Live 1.2、Gemini Helium、Gemini Live、Meta Muse Video、Kling 4.5、DeepSeek 1214 为主线，串起语音与意念操控电脑的潮流、模型与基准竞争、韩国 AI 与 2027 年展望，共四十多条。",
 "meta": [("原视频", "조코딩 JoCoding<br>IT 新闻 2026.12.20（直播回放）"),
          ("发布", "2026.12.20 · 41,662 次观看（抓取时）"),
          ("视频", "2:42:00（9,717 秒）· 1920×1080 30fps"),
          ("主题", "Skydive · GPT-Live 1.2 · Gemini Helium · Muse Video · Kling 4.5 · DeepSeek 1214")],
 "toc": [("s1", "速览"), ("s2", "节目时间线"), ("s3", "Skydive —— 用语音操控电脑"),
         ("s4", "Astra 应用案例"), ("s5", "基准与千禧年难题"), ("s6", "谷歌 —— Helium·Live·Titanium"),
         ("s7", "Anthropic —— 禁令与 Rattle"), ("s8", "Meta·视频·开放权重"), ("s9", "机器人·世界模型·硬件"),
         ("s10", "韩国 AI"), ("s11", "2027 展望"), ("s12", "来源·制作·章节·字幕")],
 "s1": {"h": "速览", "p": [
   "直播以“今天消息多到逆天”开场。162 分钟里主角有三个——① 用<b>语音和意念操控电脑</b>的界面（Skydive、无声说话、Neuralink），② 支撑它们的<b>模型竞赛</b>（Astra 6.3、Gemini Helium、下一代 Opus、DeepSeek 1214），③ 人在这速度里站在哪里（<b>只有 6% 付费</b>，2027 年的 1% 与 99%）。",
   "主持人说已经大幅筛过还是太多，于是快速推进。本页按直播时间顺序整理，数字与引语取自字幕，不使用截图。",
 ],
 "kpis": [("2:42", "片长（9,717 秒）"), ("40+", "涉及时事（整理者统计）"), ("10^48", "Vending Bench 2 漏洞记录（已废弃）"), ("6%", "美国家庭为 AI 付费比例（旁白）")]},
 "s2": {"h": "节目时间线", "p": [
   "今天的 12 行摘要。时间戳取自自动字幕，完整 48 章列表在最后一节。",
 ], "figs": [("lineup", "直播的 12 行时间线 —— 依字幕时间戳。")]},
 "s3": {"h": "Skydive —— 用语音操控电脑", "p": [
   "2:47，OpenAI 发布操作电脑的智能体 <b>Skydive</b>，口号是“用思考的速度使用电脑”。先上 macOS，随即进入 Windows 版 ChatGPT 桌面应用。",
   "演示用纯语音玩网页小游戏“拉面店”。一句“学会玩法并自己玩”之后，它读屏、归纳规则，回答“加水、放调料包、放到托盘，目标是 1 万韩元”，并自己点击、拖拽烹饪。中途把拉面煮糊，主持人喊“并行来！快点！”。",
   "案例立刻跟上：两天内出现 MIT 许可的开源克隆（手机、Linux 也能跑）；与上周介绍的 Tacit 耳机结合，不出声只用口型输入提示；还有戴口罩也能读下颌肌肉动作的 AI 贴片 MOA。",
   "同一条线上的 Neuralink 发布了<b>心灵感应接口</b> —— 不用说话或点击，凭想法和手势滚动、拖拽、点击。主持人收尾：“从点击到说话，下一步是想法，UI 得改了。”",
 ], "figs": [("skydive", "2:47 Skydive —— 语音、口型、意念三种操控界面。")]},
 "s4": {"h": "Astra 应用案例", "p": [
   "GPT-6.3 Astra 案例这周继续刷屏。最火的是<b>碎纸复原</b>（5000 万观看）：把碎片摊开，手机扫一次，它就判断每片的位置和朝向并自动拼合，主持人感叹“碎纸机没用了”。",
   "安全类演示更令人不安：峰会画面那样远距离只拍<b>口型</b>就能推回讲话；只听<b>键盘声</b>就能猜出输入；放大手机画面即可追踪点击位置。还有眼球追踪、用声波移动物体，以及防止厕所溅水的仿真。",
   "维修工的例子：播放发动机声音问“What's wrong with this car?”，它分析故障部位并 3D 展示。主持人说“这才 6.3”，已经摸到了修车师傅的耳朵活。",
 ], "figs": [("astra", "Astra 案例 —— 取自字幕的五条。")]},
 "s5": {"h": "基准与千禧年难题", "p": [
   "“Vending Bench 2”里 Astra 利用概率购买漏洞刷出 <b>10^48</b> 的收益，该基准实际上被废弃。这周出了 <b>Vending Bench 3</b>，Astra 稳居第一 —— 用第一台售货机的利润复利扩张，比 Fable 5.2 赚得更多。",
   "在给真钱 5,000 美元的基准（Meyer Million）上 Astra 排第二，第一是靠少投广告省钱的 GPT 6.2。Astra 6.3 在 77 小时内做出五家公司：派对问答平台、新生徽章刺绣市场、挂历店等。",
   "最惊人的是数学：OpenAI 未公开的内部模型用 896 个字符证明了一个千禧年难题（字幕写“Turn Dieter 猜想”），并附上开源文件与完整形式化证明，而不只是 PDF。",
   "更实用的是 AI 优化硬件：在陌生的芯片上 28 小时从头写出 Kimi K3 MLA 内核，达到理论性能上限的 <b>97%</b> ——“AI 优化自己跑的服务器”。订阅性价比方面，Astra 每次智能体编码任务被引为 Fable 的 58 倍、Gemini Neon 的 52 倍。",
 ], "figs": [("bench", "本周基准的三个数字 —— 10^48、97%、58×。")]},
 "s6": {"h": "谷歌 —— Helium·Live·Titanium", "p": [
   "<b>Gemini Helium</b> 是一款轻量中端模型，Artificial Analysis 智能榜上超过 GPT 6.2 与 Claude Sonnet，价格约为 Neon 的一半。",
   "<b>Gemini Live 1·Duplex 1</b> 边看画面边实时对话，听错会自我纠正还会给建议；主持人称其大多数项目高于 GPT Live 1（与 1.2 的直接对比尚未做）。",
   "Gemini 的 computer use 在 macOS 应用免费开放（Skydive 按小时计费）。此外还有 Gemini 智能体、音乐模型 <b>Lyria 4</b>（歌词、作曲、风格，尚无人声）、安全模型 <b>Titanium</b>，以及把一份资料变成带配乐和来电语音播客的 NotebookLM。",
 ], "figs": [("google", "谷歌消息 —— 59:00–84:00 字幕整理。")]},
 "s7": {"h": "Anthropic —— 禁令与 Rattle", "p": [
   "下一代 Claude Opus 三天内发布的概率 56%（Polymarket）。更大的新闻是 Anthropic 联合创始人的声明：从下一代 Opus 起<b>禁止把 Claude 用于 LLM 预训练研究</b>，被拒任务自动回退旧模型，且自 Opus 5.2 起改了训练方式，“不让能力大幅超过 Opus 5.5”。抽梯子风波爆发后没有辩解，直接官方声明。",
   "另一边他们推出<b>为智能体打造的编程语言 Rattle</b>（测试版）。社区测试称 BFS 比 Rust 快 2 倍，用 Rattle 写的 3D 引擎“Bap”比 Blender 快 145 倍。",
   "实践更新也不少：Claude Code 语音模式、直播中遮蔽 API 密钥的 broadcast 模式（测试版）、插件认证用的 Claude 登录，以及支持在实验室验证 AI 假设的研究项目。",
 ], "figs": [("anthropic", "Anthropic —— 84:00–102:00 字幕整理。")]},
 "s8": {"h": "Meta·视频·开放权重", "p": [
   "Meta 推出 <b>Muse Video 2·Muse Image 2</b>，可在 Muse 智能体内直接生成，号称 Video Arena Elo 第一，超过 GPT、Fable 与 Seedance 2.5。随后 <b>Kling 4.5 预览</b>（动画、最长 45 秒）和 <b>Seedance 2.6</b>（动态、美感、指令遵从）接连登场，这周被视频模型塞满。",
   "开放权重也不弱：<b>DeepSeek 1214</b> 名字只换了日期，软件工程分却超过 Opus 5.5（总分略低），Mistral 表现也不错，Meta <b>Glimmer 1.5</b> 是 50B 以下开放权重最高分（AA 31）。",
   "务实类还有 ElevenLabs 对口型与配音、RTX Pro 6000 实时视频，以及按设备推荐去审查模型的“无审查 AI”清单。主持人认为这类模型在“合法但会被拒绝”的事情（如转账）上有用。",
 ], "figs": [("video", "视频与图像模型、开放权重 —— 103:00–119:00。")]},
 "s9": {"h": "机器人·世界模型·硬件", "p": [
   "Physical Intelligence 的 <b>Phi</b> 突破了“只能短指令”的限制，开放式指令可做最长 30 分钟的任务（公开未剪辑视频）。在陌生的家里取调料、开烤箱、加热，任务时长从 2 分 10 秒升到 6 分 53 秒，是上一代的 10 倍。",
   "研究方面是 <b>ZEPA</b> 世界模型：仅 1800 万参数，不用语言指令、只靠视觉，从 10 倍仿真的训练零样本迁移到真机，完成抓取、搬运、堆叠。它被用来反驳“LLM 堆规模可能低效”。",
   "硬件也有：两台 RTX 4090 的余热加热淋浴用水的 799 美元/月热水器 —— 把必须排热的 AI 与必须加热的锅炉接在一起。",
 ], "figs": [("robot", "机器人·世界模型·硬件 —— 122:00–136:00。")]},
 "s10": {"h": "韩国 AI", "p": [
   "KT、SKT、Kakao 免费发布 <b>Modu's AI</b>，主推“夸夸王”等个性化智能体；但相对前沿模型性能偏弱。主持人认为，正因 Anthropic 抽梯子，保留自研模型仍有必要。",
   "Naver 推出日常智能体 <b>Bird</b>，打通预约、购物、导航，并关闭自家服务 API，走护城河路线。",
   "现实检查：只有 <b>6%</b> 的美国家庭为 AI 付费，94% 只用免费套餐。“AI 这么火，大多数人仍只当搜索用。”",
 ], "figs": [("korea", "韩国 AI 与普及率 —— 136:00–148:00。")]},
 "s11": {"h": "2027 展望", "p": [
   "他总结了一篇 4300 万阅读的《2027 AI 展望》（马斯克评论“听着没错”）。核心是<b>两极分化</b>：用 AI 重组公司的前 1%，与其余 99% 的生产力差距将爆炸式拉大。",
   "分三层 —— 前沿实验室内部人、前 1%、其余 99%。对比智能手机普及率，主持人说美国还有 91% 的空间，AI 现在才 6%，“还剩 85% 的路”。",
   "机制是<b>资本变成劳动力</b>：token 越多能做的事越多，智能体集群登场（用一万个智能体解 Navier–Stokes 方程的案例）。直播以频道改版（1 月 16–30 日）和 CES 通知收尾。",
 ], "figs": [("outlook", "2027 展望 —— 三个层级。")]},
 "s12": {"h": "来源·制作·章节·字幕",
   "p": [
     "1920×1080 横向直播回放（2026.12.20，2 小时 42 分）。简介、标签与公开章节均为空，画面主要是浏览器共享与幻灯片。",
     "本页以韩语自动字幕为一手材料整理。所有图形都在无截图、无照片的前提下以 SVG 重绘，未托管原 mp4；2 小时 42 分直播未做自动镜头分解。",
   ],
   "chap": True,
   "sources": [
     "原视频：<a href='https://youtu.be/5DG2uvxfKYM' target='_blank' rel='noopener'>https://youtu.be/5DG2uvxfKYM</a>——조코딩 JoCoding，IT 新闻 2026.12.20，2:42:00。",
     "数字与产品名取自字幕与画面，未独立验证；自动字幕的专有名词可能有误。",
     "本页为学习目的的非官方整理笔记，与 조코딩 及文中公司无关。如权利方要求将停止发布。",
   ],
   "tr_title": "原文字幕（韩语）", "tr_note": "韩语自动字幕按段落整理的原文，其中混有读弹幕、问候与音乐片段。",
 },
   "footer_l": "原视频：<a href='https://youtu.be/5DG2uvxfKYM' target='_blank' rel='noopener'>조코딩 JoCoding</a><br>整理：dogebi",
   "footer_r": "数字引用自字幕与画面，未经独立验证。<br>2026.12.21 · 快照",
   "toc_title": "目录", "open": "展开字幕",
 },
"ja": {
 "lang": "ja", "name": "日本語",
 "title": "조코딩 IT ニュース 12/20 —— 162 分を 1 ページに",
 "desc": "조코딩 の 2026 年 12 月 20 日 2 時間 42 分 IT ニュース配信の解剖：Skydive と無音発話、GPT-6.3 Astra の活用例、Gemini Helium と Live、Anthropic の事前学習禁止と Rattle、Muse Video 2・Kling 4.5・DeepSeek 1214、ロボット、2027 年展望。",
 "topbar": "動画解剖ノート / 2026.12.21",
 "kicker": "動画解剖 · IT ニュース · 조코딩",
 "h1": "162 分の IT ニュース、<br><em>1 ページに</em>",
 "lede": "조코딩 が 2026 年 12 月 20 日に配信した 2 時間 42 分の IT ニュース生配信です。Skydive、GPT-Live 1.2、Gemini Helium、Gemini Live、Meta Muse Video、Kling 4.5、DeepSeek 1214 を軸に、音声と思考で PC を操作する流れ、モデルとベンチの競争、韓国 AI、2027 年展望まで 40 件超を扱います。",
 "meta": [("元動画", "조코딩 JoCoding<br>IT ニュース 2026.12.20（ライブ VOD）"),
          ("公開", "2026.12.20 · 41,662 回視聴（取得時点）"),
          ("動画", "2:42:00（9,717 秒）· 1920×1080 30fps"),
          ("トピック", "Skydive · GPT-Live 1.2 · Gemini Helium · Muse Video · Kling 4.5 · DeepSeek 1214")],
 "toc": [("s1", "ひと目で"), ("s2", "ラインアップと時間割"), ("s3", "Skydive —— 音声で PC 操作"),
         ("s4", "Astra の活用例"), ("s5", "ベンチマークとミレニアム問題"), ("s6", "Google —— Helium・Live・Titanium"),
         ("s7", "Anthropic —— 禁止と Rattle"), ("s8", "Meta・動画・オープンウェイト"), ("s9", "ロボット・ワールドモデル・ハード"),
         ("s10", "韓国 AI"), ("s11", "2027 年展望"), ("s12", "出典・制作・チャプター・字幕")],
 "s1": {"h": "ひと目で", "p": [
   "配信は「今日は歴代級にニュースが多い」の一言から始まります。162 分の主役は三つ——① <b>音声と思考で PC を操作する</b>インターフェース（Skydive、無音発話、Neuralink）、② その上の<b>モデル競争</b>（Astra 6.3・Gemini Helium・次期 Opus・DeepSeek 1214）、③ その速度に人がどう収まるか（<b>課金は 6%</b>、2027 年の 1% 対 99%）。",
   "司会は「絞っても膨大」と言いながら一気に進みます。本ページは配信の順に沿い、数字と発言は字幕から取り、スクリーンショットは使いません。",
 ],
 "kpis": [("2:42", "配信の長さ（9,717 秒）"), ("40+", "扱った話題（整理者の集計）"), ("10^48", "Vending Bench 2 の悪用記録（廃止）"), ("6%", "AI に課金する米国家庭（ナレーション）")]},
 "s2": {"h": "ラインアップと時間割", "p": [
   "今日の 12 行要約です。タイムスタンプは自動字幕基準、全 48 チャプターは最後の 12 番セクションにあります。",
 ], "figs": [("lineup", "配信の 12 行タイムライン —— 字幕の時刻基準。")]},
 "s3": {"h": "Skydive —— 音声で PC を操作", "p": [
   "2:47、OpenAI が PC を操作するエージェント <b>Skydive</b> を公開。「考える速さでコンピュータを使う」がコピーです。まず macOS で出て、すぐに ChatGPT デスクトップアプリの Windows 版でも使えるようになりました。",
   "デモはフラッシュゲーム「ラーメン屋」を音声だけで遊ぶもの。「遊び方を覚えて自分でプレイして」と言うと画面を読み、ルールを把握して「水を入れ、スープを入れ、トレーへ。目標は 1 万ウォン」と答え、クリックとドラッグを自分で行いました。途中で焦がすと司会が「並列で！早く！」と叫びます。",
   "事例はすぐ続きます。公開 2 日で MIT ライセンスのオープンソース模倣が登場しスマホや Linux でも動作、先週紹介した「Tacit」ヘッドセットと組み合わせれば音を出さず口の形だけでプロンプトを入力、マスクをしても顎の筋肉を読む AI パッチ「MOA」も紹介されます。",
   "同じ流れの Neuralink は<b>テレパシーインターフェース</b>を公開しました —— 発話もクリックもなしに、思考と手の形でスクロール・ドラッグ・クリック。「クリックから発話、次は思考。UI を変えねば」と締めます。",
 ], "figs": [("skydive", "2:47 Skydive —— 音声・口の形・思考という操作面。")]},
 "s4": {"h": "Astra の活用例", "p": [
   "GPT-6.3 Astra の事例が今週も溢れました。最も話題になったのは<b>シュレッダー文書の復元</b>（5000 万再生）。細断を並べ、スマホで一度スキャンすると切れ端の位置と向きを判断して自動で組み立てます。「シュレッダーは無用」と言われるほどです。",
   "セキュリティ側のデモはさらに落ち着きません。首脳会談の映像のように遠くから<b>口の形だけ</b>写して発話を推測し、<b>キーボードの音</b>だけで打ったキーを当て、スマホ画面の拡大だけでタップ位置を追跡します。視線追跡、音波で物を動かす実験、トイレの水はねを防ぐシミュレーションもあります。",
   "整備士の例も。エンジン音を聞かせて「What's wrong with this car?」と聞けば、故障箇所を分析して 3D で示します。司会は「まだ 6.3 なのに」と、職人の『耳』の領域まで来たと語ります。",
 ], "figs": [("astra", "Astra の活用例 —— 字幕から拾った 5 項目。")]},
 "s5": {"h": "ベンチマークとミレニアム問題", "p": [
   "「Vending Bench 2」では Astra が確率的購買のバグを突いて <b>10^48</b> という収益を記録し、このベンチは事実上廃止されました。今週登場した <b>Vending Bench 3</b> では Astra が圧倒的 1 位 —— 最初の自販機の利益で台数を増やす複利成長で Fable 5.2 より稼ぎました。",
   "実際の資金 5,000 ドルを渡すベンチ（Meyer Million）では 2 位。1 位は広告費を抑えた GPT 6.2 です。Astra 6.3 が 77 時間で作ったのは忘年会クイズ、新入生エンブレム刺繍マーケット、壁掛けカレンダー店など 5 社。",
   "一番驚くのは数学です。OpenAI の未公開内部モデルがミレニアム問題の一つ（字幕「ターン・ディーター予想」）を 896 文字で証明し、PDF ではなくオープンソースのファイルと完全な形式証明で公開しました。",
   "より実用的なのは AI がハードを最適化する例です。初見の半導体で 28 時間かけて Kimi K3 MLA カーネルを一から書き、理論性能上限の <b>97%</b> に到達 ——「AI が自分のサーバーを最適化して速くなる」構造です。サブスクのコスパでは Astra がタスク単価で Fable の 58 倍、Gemini Neon の 52 倍と紹介されます。",
 ], "figs": [("bench", "今週のベンチ 3 つの数字 —— 10^48、97%、58 倍。")]},
 "s6": {"h": "Google —— Helium・Live・Titanium", "p": [
   "<b>Gemini Helium</b> は軽量なミドルモデル。Artificial Analysis の知能順位で GPT 6.2 や Claude Sonnet 級を上回り、価格は Neon の半額程度です。",
   "<b>Gemini Live 1・Duplex 1</b> は画面を見ながらリアルタイムに会話し、聞き間違えれば訂正し、提案も添えます。GPT Live 1 より多くの領域でスコアが高いとの説明です（1.2 との直接比較は未）。",
   "Gemini の computer use が macOS アプリで無料開放（Skydive は時間課金）。ほかに Gemini エージェント、音楽生成 <b>Lyria 4</b>（歌詞・作曲・スタイル、ボーカルは未対応）、セキュリティ特化の <b>Titanium</b>、資料 1 本から BGM と電話相談入りのポッドキャストを作る NotebookLM。",
 ], "figs": [("google", "Google の話題 —— 59:00–84:00 の字幕要約。")]},
 "s7": {"h": "Anthropic —— 禁止と Rattle", "p": [
   "次期 Claude Opus は 3 日以内の確率 56%（Polymarket）。それより大きいのは共同創業者の宣言です —— 次期 Opus から <b>LLM 事前学習研究への Claude 利用を禁止</b>、拒否された作業は旧モデルへ自動切替、Opus 5.2 以降は「能力が Opus 5.5 を大きく超えないよう」学習方式を変えた。梯子外し批判は弁明ではなく公式声明で押し切りました。",
   "一方で<b>エージェント専用プログラミング言語「Rattle」</b>（ベータ）を出しました。コミュニティ検証では BFS が Rust の 2 倍、Rattle 製 3D エンジン「Bap」は Blender より 145 倍速いとされます。",
   "実務系も：Claude Code 音声モード、配信中に API キーを隠すブロードキャストモード（ベータ）、プラグイン認証の Claude ログイン、AI が立てた仮説を実験室で検証する研究支援。",
 ], "figs": [("anthropic", "Anthropic —— 84:00–102:00 の字幕要約。")]},
 "s8": {"h": "Meta・動画・オープンウェイト", "p": [
   "Meta が <b>Muse Video 2・Muse Image 2</b> を出し、Muse エージェント内から直接生成できるようにしました。Video Arena Elo で GPT・Fable・Seedance 2.5 を抜いて 1 位との説明です。続いて <b>Kling 4.5 プレビュー</b>（アニメ、最大 45 秒）と <b>Seedance 2.6</b>（動き・美観・指示追従）が並び、動画モデルの週になりました。",
   "オープンウェイトも健闘。<b>DeepSeek 1214</b> は名前に日付が変わっただけなのにソフトウェア工学スコアで Opus 5.5 を上回り（総合はやや下）、Mistral も好調、Meta <b>Glimmer 1.5</b> は 50B 未満のオープンウェイト最高点（AA 31）。",
   "実務寄りでは ElevenLabs のリップシンクと吹き替え、RTX Pro 6000 のリアルタイム動画、端末別に検閲解除モデルを勧める「アンセンサード AI」リストも。司会は「違法ではないのに断られる作業（送金など）」に必要だと語ります。",
 ], "figs": [("video", "動画・画像モデルとオープンウェイト —— 103:00–119:00。")]},
 "s9": {"h": "ロボット・ワールドモデル・ハードウェア", "p": [
   "Physical Intelligence の <b>Phi</b> は「短く単純な指示だけ」の制限を越え、開かれた指示で最大 30 分の作業をこなします（無編集映像公開）。知らない家で調味料を出しオーブンを開け温め直すまで、作業時間は 2 分 10 秒から 6 分 53 秒へ、前世代の 10 倍になりました。",
   "研究では <b>ZEPA</b> ワールドモデル。パラメータ 1800 万、言語指示なしで視覚のみ、シミュレーションで 10 倍学習してゼロショットで実機へ移し、ブロックの把持・運搬・積み上げを実行しました。「LLM のスケーリングは非効率かもしれない」の根拠です。",
   "ハードも —— RTX 4090 2 枚の排熱でシャワー湯を沸かす月 799 ドル給湯器。熱を捨てる AI と熱が要るボイラーを繋いだ発想です。",
 ], "figs": [("robot", "ロボット・ワールドモデル・ハード —— 122:00–136:00。")]},
 "s10": {"h": "韓国 AI", "p": [
   "KT・SKT・カカオの <b>みんなの AI</b> が無料公開されました。「誉め王」のような個人向けエージェントを押し出しますが、最先端モデルに慣れた利用者には性能が物足りないとの評です。それでも Anthropic の梯子外しに備えて自前モデルを育てる理由はあると説明します。",
   "NAVER は日常エージェント <b>Bird</b> を発表。予約・買い物・経路案内が連動し、自社サービスの API を閉じて育てる堀の戦略だと分析します。",
   "現実チェック：AI に課金する米国家庭は <b>6%</b>、94% は無料プランのみ。「AI は大騒ぎだが、多くは検索補助としてしか使っていない」という統計が引かれます。",
 ], "figs": [("korea", "韓国 AI と普及率 —— 136:00–148:00。")]},
 "s11": {"h": "2027 年展望", "p": [
   "4300 万回閲覧の「2027 年 AI 展望」を要約します（マスクのコメントは「だいたい合っている」）。核心は<b>二極化</b> —— AI で組織を再編する上位 1% と、そうでない 99% の生産性格差が爆発的に開く年です。",
   "層は三つ —— 最前線ラボの内部者、上位 1%、残り 99%。スマホ普及率と比べて米国は 91% が未到達、AI は今 6% なので「まだ 85% の余地がある」と語ります。",
   "機制は<b>資本が労働力になる</b>時代。トークンが多ければ多くの仕事を任せられ、エージェント群（Navier–Stokes 方程式を 1 万エージェントで解いた例）が登場します。配信はチャンネル改編（1 月 16–30 日）と CES の告知で閉じます。",
 ], "figs": [("outlook", "2027 年展望 —— 三つの層。")]},
 "s12": {"h": "出典・制作・チャプター・字幕",
   "p": [
     "1920×1080 の横長ライブ VOD（2026.12.20、2 時間 42 分）。説明欄・タグ・公開チャプターは空で、画面はほぼブラウザ共有とスライドです。",
     "本ページは韓国語の自動字幕を一次資料としてまとめました。図はすべてスクショ・写真なしの SVG 再描写で、元 mp4 はホストしません。2 時間 42 分のライブの自動ショット分解は省略しました。",
   ],
   "chap": True,
   "sources": [
     "元動画：<a href='https://youtu.be/5DG2uvxfKYM' target='_blank' rel='noopener'>https://youtu.be/5DG2uvxfKYM</a> — 조코딩 JoCoding、IT ニュース 2026.12.20、2:42:00。",
     "数値と製品名は字幕・画面からの転記で、独自検証はしていません。自動字幕の固有名詞は誤りを含む場合があります。",
     "本ページは学習目的の非公式メモで、조코딩 および言及された企業・製品とは無関係です。権利者の要請があれば公開を停止します。",
   ],
   "tr_title": "原文字幕（韓国語）", "tr_note": "配信の韓国語自動字幕を段落に分けた原文です。チャット読み・挨拶・音楽の区間が混ざります。",
 },
   "footer_l": "元動画：<a href='https://youtu.be/5DG2uvxfKYM' target='_blank' rel='noopener'>조코딩 JoCoding</a><br>整理：dogebi",
   "footer_r": "数値は字幕・画面の引用で、独自検証はしていません。<br>2026.12.21 · スナップショット",
   "toc_title": "目次", "open": "字幕を開く",
 },
}

ORDER = ["ko", "en", "zh", "ja"]
DIRS = {"ko": "", "en": "en/", "zh": "zh/", "ja": "ja/"}
SECS = ["s1", "s2", "s3", "s4", "s5", "s6", "s7", "s8", "s9", "s10", "s11", "s12"]


def transcript_paras():
    s = (BASE / "transcript.js").read_text(encoding="utf-8")
    paras = re.findall(r'"((?:[^"\\]|\\.)*)"', s)
    return [p.replace('\\"', '"') for p in paras]


def build_page(code):
    d = dict(T[code])
    for k, v in d["s12"].items():
        d.setdefault(k, v)
    prefix = "" if code == "ko" else "../"
    tparas = transcript_paras()
    tr_html = ''.join(f'<p>{esc(p)}</p>' for p in tparas)
    toc = ''.join(f'<a href="#{k}">{esc(lbl)}</a>' for k, lbl in d["toc"])
    kpis = ''.join(f'<div class="kpi"><span class="v">{esc(v)}</span><span class="k">{esc(k)}</span></div>' for v, k in d["s1"]["kpis"])
    meta = ''.join(f'<dt>{esc(dt)}</dt><dd>{dd}</dd>' for dt, dd in d["meta"])

    chap_rows = [[mmss(sec), esc(title)] for sec, title in CHAPTERS]
    chap_tbl = table(CHAP_HEAD[code], chap_rows, plain=True)

    parts = []
    for i, key in enumerate(SECS):
        s = d[key]
        parts.append(f'<section id="{key}">')
        parts.append(f'<p class="kicker">{i+1:02d}</p>')
        parts.append(f'<h2>{esc(s["h"])}</h2>')
        for p in s.get("p", []):
            parts.append(f'<p>{p}</p>')
        if key == "s1":
            parts.append(f'<div class="kpis">{kpis}</div>')
        for fname, fcap in s.get("figs", []):
            parts.append(fig(fname, code, esc(fcap)))
        if s.get("chap"):
            parts.append(chap_tbl)
            parts.append(f'<p class="small">{esc(CHAP_NOTE[code])}</p>')
        if s.get("sources"):
            for p in s["sources"]:
                parts.append(f'<p class="small">{p}</p>')
        if key == "s12":
            parts.append(f'<h3>{esc(d["tr_title"])}</h3>')
            parts.append(f'<p class="small">{esc(d["tr_note"])}</p>')
            parts.append(f'<details class="script"><summary>{esc(d["open"])}</summary><div id="scriptBody">{tr_html}</div></details>')
        parts.append('</section>')
    main_html = '\n'.join(parts)

    body = f'''<div class="topbar"><div class="wrap">
  <span>{esc(d["topbar"])}</span>
  <span class="right">
    <span class="langs">
      <a class="{'on' if code=='ko' else ''}" href="{prefix}">KO</a>
      <a class="{'on' if code=='en' else ''}" href="{prefix}en/">EN</a>
      <a class="{'on' if code=='zh' else ''}" href="{prefix}zh/">中文</a>
      <a class="{'on' if code=='ja' else ''}" href="{prefix}ja/">日本語</a>
    </span>
    <button class="themebtn" type="button" data-theme-toggle aria-label="Toggle dark mode"><span class="moon" aria-hidden="true"></span><span class="sun" aria-hidden="true"></span></button>
  </span>
</div></div>

<header class="wrap">
  <div class="hero">
    <div class="hero-copy">
      <p class="kicker">{esc(d["kicker"])}</p>
      <h1>{d["h1"]}</h1>
      <p class="lede">{d["lede"]}</p>
    </div>
    <dl class="hero-meta">{meta}</dl>
  </div>
</header>

<div class="wrap">
<div class="shell">
<aside class="toc" aria-label="Contents">
  <div class="toc-title">{esc(d["toc_title"])}</div>
  {toc}
</aside>
<main>
{main_html}
</main>
</div>
</div>

<footer><div class="wrap">
  <div>{d["footer_l"]}</div>
  <div>{d["footer_r"]}</div>
</div></footer>
<script>window.LANG='{code}';</script>
<script src="{prefix}assets/theme.js" defer></script>
</body>
</html>
'''
    head = page_head(d["lang"], "#ebf0ed", "#111b22")
    head = head.replace("__CSS__", f"{prefix}styles.css").replace("{TITLE}", esc(d["title"])).replace("{DESC}", esc(d["desc"]))
    return head + body


def main():
    for code in ORDER:
        out = BASE / DIRS[code] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(build_page(code), encoding="utf-8")
        print("wrote", out)


if __name__ == "__main__":
    main()
