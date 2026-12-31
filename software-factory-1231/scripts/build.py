#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the 4-locale teardown page for the 24 s X clip 「Software Factory」 (@0xCodila).

Every visual is an inline <svg> drawn here (no photos, no frames, no faces).
Run: python3 scripts/build.py
"""
import html
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SLUG = "software-factory-1231"
OWNER = "dogebi"
LANGS = ["ko", "en", "zh", "ja"]
DATE = "2026.12.31"
SRC_URL = "https://x.com/0xCodila/status/2138427593892536455"

# timeline: t (s), experiments, elapsed clock shown on screen
EXP = [(2, 1, "0h05"), (4, 11, "0h55"), (6, 25, "2h05"), (8, 40, "3h20"),
       (10, 56, "4h40"), (12, 74, "6h10"), (14, 92, "7h40"), (16, 110, "9h10"),
       (18, 126, "10h30")]
# score read off the corner panel (lower is better)
SCORE = [(2, 0.9979), (4, 0.9747), (6, 0.9728), (8, 0.9728), (12, 0.9721),
         (16, 0.9704), (20, 0.9697)]
# kept / undone counters
KEPT = [(4, 1, 1), (6, 11, 9), (8, 11, 24), (12, 15, 54), (16, 20, 85), (20, 22, 102)]
# mean luma at 2 fps (0.5 s buckets), 64x36 gray
LUMA = [225, 225, 200, 45, 41, 42, 42, 43, 43, 43, 43, 43, 43, 43, 43, 43, 43, 43,
        43, 44, 43, 44, 43, 44, 43, 44, 44, 44, 44, 44, 44, 44, 44, 44, 44, 44, 49,
        198, 227, 227, 226, 225, 225, 225, 225, 225, 225, 225]

T = {}

T["ko"] = {
    "title": "Software Factory — 126개 실험을 밤새 돌리는 대시보드, 24초 클립 해부",
    "desc": "X @0xCodila의 24초 영상 해부: 'Night shift' 대시보드에서 실험 126개·점수 0.9979→0.9697이 실시간으로 움직이고, 아침 보고에 22개 채택·102개 되돌림이 뜬다. 화면을 SVG로 다시 그리고 측정값을 정리했다.",
    "kicker": "영상 해부 노트 · X @0xCodila · 2026.12.31",
    "h1": "잠든 사이 126개 실험,<br>아침에 22개만 남는다 —<br><em>6단계 파이프라인 한 화면</em>",
    "lede": "24초짜리 화면 시연이다. 어두운 'Night shift' 대시보드에서 실험 수가 1에서 126까지 올라가고, 점수는 0.9979에서 0.9697로 내려간다. 마지막에 화면이 밝아지며 아침 보고가 뜬다 — 126개 실험, 22개 채택, 102개 되돌림, 1번의 크래시, 그리고 밤을 지켜본 에이전트가 사람에게 묻는 결정 두 가지.",
    "meta": [
        ("원본", "X · codila (@0xCodila)<br>「applying this Software Factory should be your #1 mission for 2027…」"),
        ("공개", "2026.12.31 · 24.0초<br>1920×1080 · 60fps"),
        ("반응", "조회 9,173 · 좋아요 126 · 리포스트 8 (수집 시점)"),
        ("소리", "음악만 (≈120 BPM, C 메이저) — 나레이션 없음"),
    ],
    "toc": ["한눈에", "영상 해부", "아침 보고", "밤샘 대시보드", "6단계 파이프라인", "숫자 추이", "배경과 출처"],
    "s1_t": "한눈에",
    "s1_p": [
        "소프트웨어 공장(Software Factory) UI 시연 영상이다. 창 크기 1920×1080의 데스크톱 앱 화면이 24초 동안 돌아가며, 밝은 화면(아침 요약) → 어두운 화면(밤샘 실행) → 다시 밝은 화면(아침 보고) 순서로 흐른다. 자막도 나레이션도 없다.",
        "게시물 설명은 이렇다 — 「applying this Software Factory should be your #1 mission for 2027… Andrej Karpathy shared his own Software Factory + 10 GitHub repos to outperform 99% of other devs in 2027 … here are all the materials to build your own team of coding agents」.",
    ],
    "kpis": [("24.0초", "영상 길이"), ("1920×1080", "60fps · 3컷"),
             ("126", "밤사이 실험 수"), ("0.9979→0.9697", "점수 (낮을수록 좋음)")],
    "s1_note": "수치는 영상 파일을 직접 측정한 값과 화면에 표시된 숫자에서만 가져왔다. 게시물의 주장(카파시가 공개했다는 10개 저장소·‘99%보다 잘한다’)은 이 노트가 검증하지 않았다.",
    "s2_t": "영상 해부",
    "s2_p": [
        "전체가 코드로 그린 템플릿 렌더 100%이고, 자동 분해는 샷을 3개로 잡는다 — 0.0~1.4초(밝은 요약 화면), 1.4~18.5초(어두운 밤샘 화면), 18.5~24.0초(다시 밝은 아침 보고). 경계는 화면 밝기로도 그대로 확인된다(평균 휘도 225 → 43 → 225).",
    ],
    "s2_rows": [
        ("길이 / 해상도", "24.0초 · 1920×1080 · 60fps 고정 · 1,440프레임", "ffprobe"),
        ("코덱 / 비트레이트", "h264 2.36 Mbps + aac 128 kbps · 7.15 MB", "ffprobe"),
        ("자동 검출 샷", "3개 (0.0–1.4 · 1.4–18.517 · 18.517–24.0초)", "자동 분해 결과"),
        ("제작 방식", "코드/템플릿 렌더 100% (확신도 0.453 — 참고용)", "자동 분류"),
        ("화면 밝기", "휘도 225(밝음) → 43(어두움, 1.4초) → 225(18.5초)", "2fps 평균 휘도"),
        ("화면 텍스트", "앱 UI 라벨 다수 — 자막·제목 오버레이 없음", "단일 프레임 육안 판독"),
        ("소리", "음악 있음(≈120.2 BPM, C 메이저) · 나레이션 없음 · 평균 −19.4 dBFS", "오디오 분석"),
    ],
    "s2_note": "자동 분류(코드/템플릿 렌더 100%, 확신도 0.453)는 픽셀 통계 추정이다. 화면에 실제 UI 스크린샷이 쓰였는지 여부도 자동 분해는 '힌트'로만 보고한다.",
    "s2_tl_t": "장면 흐름 (시간순)",
    "tl": [
        ("0.0", "아침 요약", "밝은 화면 — 126개 실험 요약, 결정 2건 카드"),
        ("1.4", "밤으로 전환", "어두운 'Night shift' 화면, 실험 1개 · 점수 0.9979"),
        ("4.0", "카운트 시작", "11개 · 0h55 · 점수 0.9747, 입력창에 문장 타이핑"),
        ("8.0", "중반", "40개 · 3h20 · 시도 41/126"),
        ("12.0", "후반", "74개 · 6h10 · 15개 채택 / 54개 되돌림"),
        ("16.0", "마무리", "110개 · 9h10 · 20개 채택 / 85개 되돌림"),
        ("18.0", "종료", "126개 · 10h30 · 'Done for tonight'"),
        ("18.5", "아침 보고", "밝은 화면 복귀 — 22개 채택 · 102개 되돌림 · 결정 2건"),
    ],
    "s2_tl_note": "타임코드는 0.5초 간격 프레임과 2fps 휘도 변화에서 확인했다(±0.3초).",
    "s3_t": "아침 보고 화면 — 126개 중 22개만 남았다",
    "s3_p": [
        "클립의 시작과 끝에 같은 밝은 화면이 나온다. 제목은 「Morning. What did you do while I was asleep?」, 본문은 「While you slept, I ran 126 experiments.」 네 줄 요약이다 — 22개는 점수를 낮춰서 채택했고, 102개는 아니어서 되돌렸고, 1번 크래시가 났지만 계속 갔고, 점수는 0.9979에서 0.9697로 내려갔다(낮을수록 좋음).",
        "오른쪽에는 사람에게 묻는 결정 두 건이 카드로 놓인다 — 「Keep the smaller batch size」(첫 번째 시도의, 그날 밤 최대 성과)와 「Run 8 agents tonight?」(지난번엔 엉망이었다). 각 카드에 Look·Approve 버튼이 붙는다. 맨 아래 입력창은 「Give Claude one page and go to bed」.",
    ],
    "s3_cap": "밝은 아침 화면의 재구성. 원본의 캐릭터·아이콘은 그리지 않고, 숫자와 카드 문구만 옮겼다.",
    "s4_t": "밤샘 대시보드 — 1에서 126까지 세는 화면",
    "s4_p": [
        "어두운 화면으로 넘어가면 상단 제목이 「Night shift」로 바뀌고, 실험 수가 크게 표시된다. 그 옆에는 경과 시간이 「0 h 05 min of 10.5 hours」처럼 표시되고, 아래 격자에 실험들이 하나씩 채워진다 — 채택은 주황, 되돌림은 회색, 지금 돌고 있는 칸이 흰색 하나다.",
        "오른쪽 패널은 「Trying now」로 지금 시도 중인 변경 이름과 5개의 시도·점수 목록을 보여 준다(16초 기준: Halve the output decay, 시도 111/126, 점수 0.9704~0.9721). 왼쪽 사이드바에는 앱 이름 「Andrej Karpathy · Software Factory」, Experiments 126, Repos 10, 그리고 단계 메뉴와 스킬 목록(/overnight, /council, /read-arxiv-paper), 핀 고정된 spawn.sh(deleted)가 보인다.",
        "18초에 격자가 다 차고 「Done for tonight」이 뜬다. 그리고 화면이 밝아지며 3번 절의 아침 보고로 돌아간다.",
    ],
    "s4_cap": "밤샘 대시보드 16초 화면의 재구성(실험 110개, 9h10). 격자 126칸은 채택·되돌림·진행 중을 칸 색으로만 옮긴 것.",
    "s5_t": "6단계 파이프라인 — 화면 아래 다이어그램",
    "s5_p": [
        "화면 아래 절반은 이 시스템의 구조도다. 왼쪽에서 오른쪽으로 여섯 단계가 지나간다 — You → What the agents get (1 Aim · 2 Remember · 3 Show) → Launcher (4 Split) → Agents (Opus · Sonnet · Codex) → Night (5 Loop) → Morning (6 Judge).",
        "각 단계의 문구가 그대로 적혀 있다: 1 Aim 「one goal, one file, one score」, 2 Remember 「a wiki that Claude writes by itself」, 3 Show 「the whole project and all of GitHub」, 4 Split 「a copy for each, makes the idea」에 「deleted in 5 min」 표시, 5 Loop 「change / test → keep / score → better? it stays / worse? git takes it back」, 6 Judge 「no names, only answers」. 맨 아래에는 「every try goes into the notes, even the bad ones」.",
    ],
    "s5_cap": "다이어그램의 6단계를 SVG로 옮긴 것. 문구는 화면에 적힌 영어 원문 그대로다.",
    "s6_t": "숫자 추이 — 화면이 세는 속도와 점수",
    "s6_p": [
        "영상 2초부터 18초까지 실험 수는 거의 직선으로 오른다(1 → 126). 화면에 표시된 경과 시간은 0h05에서 10h30까지 10.5시간이므로, 실제 10시간 반이 영상 16초 남짓으로 압축된 셈이다.",
        "점수는 앞부분에서 가장 크게 떨어진다 — 2초 0.9979에서 4초 0.9747로 내려가고, 그 뒤로는 천천히 0.9697까지 간다. 채택·되돌림은 마지막에 22 대 102다.",
    ],
    "s6_cap": "세 패널: 위 실험 수(점)와 화면 표시 경과 시간 · 가운데 점수(왼쪽 축, 낮을수록 좋음) · 아래 채택/되돌림 누적 막대.",
    "s7_t": "배경 · 출처 · 주의",
    "s7_items": [
        ("원본 게시물", "<a href=\"{u}\" target=\"_blank\" rel=\"noopener\">x.com/0xCodila/status/2138427593892536455</a> · 작성자 codila (@0xCodila) · 2026.12.31. 설명란에는 「Andrej Karpathy shared his own Software Factory + 10 GitHub repos to outperform 99% of other devs in 2027」과 함께 자료 링크(t.co/F4PvcOG3)가 붙는다 — 이 노트 작성 시점에 그 단축 링크는 프록시에서 404를 돌려주었다."),
        ("배경 (3자 정리, 미검증)", "같은 작성자의 이전 스레드(2026.12.x)와 이를 요약한 기사(wink.run)는 이렇게 말한다 — 카파시가 Software Factory를 실수로 공개했다가 5분 만에 지웠고, 게시 이력에 파일이 남았으며, 시스템은 기억·문맥·에이전트 관리·검증 4묶음의 저장소 10개(LLM Wiki, qmd, Obsidian Web Clipper, rendergit, GitHub CLI, nanochat, tmux, NanoClaw, llm-council, autoresearch)로 이뤄진다. 영상의 사이드바에 있는 「Repos 10」, 「deleted in 5 min」, 스킬 /overnight·/council·/read-arxiv-paper 표기는 이 목록과 맞물린다. 확인은 원문에서 할 것."),
        ("측정", "길이·해상도·프레임레이트·비트레이트는 ffprobe, 샷 수와 제작 방식 분류는 자동 분해, 휘도·점수·실험 수는 프레임 판독과 픽셀 측정값이다."),
        ("권리", "화면 재현은 모두 SVG 재구성이며 원본 영상 파일과 프레임 이미지, 인물 사진(사이드바 아바타 포함)은 싣지 않았다. 권리자가 요청하면 이 페이지를 내린다."),
        ("검증", "나레이션이 없는 클립이라 인용은 게시물 문장과 화면 UI 문구뿐이다. 게시물의 주장(‘99%보다 잘한다’ 등)은 이 노트가 검증하지 않았다."),
    ],
    "s7_note": "수치는 영상 안에서만 가져왔다. 배경 절만 외부 출처를 인용했으며 그 사실을 표시했다.",
    "foot_left": "원본 영상",
    "foot_right": "측정값은 영상 파일과 프레임에서 직접 잰 값. 비공식 개인 노트.",
    "credit": "영상 해부 · 정리: dogebi",
    "svg": {
        "s1": "아침 요약 화면 재구성: 실험 126개, 22개 채택, 102개 되돌림, 크래시 1, 점수 0.9979에서 0.9697, 결정 카드 두 건.",
        "s2": "밤샘 대시보드 재구성: 실험 110개, 9시간 10분, 126칸 격자, 시도 목록과 점수.",
        "s3": "6단계 파이프라인 다이어그램: Aim, Remember, Show, Split, Loop, Judge.",
        "s4": "실험 수와 점수 추이 그래프 및 채택·되돌림 막대.",
        "expt": "실험", "elapsed": "경과", "score": "점수", "kept": "채택", "undone": "되돌림",
        "decisions": "결정 요청", "try": "시도", "pal": "",
        "s3head": "Software Factory — 6단계",
    },
}

T["en"] = {
    "title": "Software Factory — a dashboard that runs 126 experiments overnight, 24-second clip teardown",
    "desc": "Teardown of @0xCodila's 24-second clip: the 'Night shift' board counts experiments 1→126 and the score 0.9979→0.9697, then the morning report shows 22 kept and 102 undone. Screens redrawn as SVG with measured numbers.",
    "kicker": "Video teardown note · X @0xCodila · 2026.12.31",
    "h1": "126 experiments while you slept,<br>22 survive the morning —<br><em>a six-step pipeline on one screen</em>",
    "lede": "A 24-second screen demo. On a dark 'Night shift' dashboard the experiment count climbs from 1 to 126 while the score falls from 0.9979 to 0.9697. Then the screen turns light and the morning report appears — 126 experiments, 22 kept, 102 undone, one crash and a request for two decisions from the person who woke up.",
    "meta": [
        ("Source", "X · codila (@0xCodila)<br>「applying this Software Factory should be your #1 mission for 2027…」"),
        ("Posted", "2026.12.31 · 24.0 s<br>1920×1080 · 60 fps"),
        ("Reach", "9,173 views · 126 likes · 8 reposts (at capture)"),
        ("Audio", "music only (≈120 BPM, C major) — no narration"),
    ],
    "toc": ["At a glance", "Anatomy", "Morning report", "Night shift board", "Six-step pipeline", "Numbers over time", "Background & sources"],
    "s1_t": "At a glance",
    "s1_p": [
        "A UI demo of a 'Software Factory'. A 1920×1080 desktop app window runs for 24 seconds and walks through three looks: light (morning summary) → dark (overnight run) → light again (morning report). There are no captions and no narration.",
        "The post text reads: 「applying this Software Factory should be your #1 mission for 2027… Andrej Karpathy shared his own Software Factory + 10 GitHub repos to outperform 99% of other devs in 2027 … here are all the materials to build your own team of coding agents」.",
    ],
    "kpis": [("24.0 s", "length"), ("1920×1080", "60 fps · 3 shots"),
             ("126", "experiments overnight"), ("0.9979→0.9697", "score (lower is better)")],
    "s1_note": "Every figure comes from measuring the video file or from numbers printed on screen. The post's claims (the 10 repositories Karpathy 'shared', 'outperform 99%') are not verified by this note.",
    "s2_t": "Anatomy of the clip",
    "s2_p": [
        "The whole clip is a code/template render (100% by the automatic classifier) and the shot detector finds three shots: 0.0–1.4 s (light summary), 1.4–18.5 s (dark overnight board), 18.5–24.0 s (light morning report). The boundaries show up in brightness too — mean luma 225 → 43 → 225.",
    ],
    "s2_rows": [
        ("Length / frame size", "24.0 s · 1920×1080 · constant 60 fps · 1,440 frames", "ffprobe"),
        ("Codec / bitrate", "h264 2.36 Mbps + aac 128 kbps · 7.15 MB", "ffprobe"),
        ("Detected shots", "3 (0.0–1.4 · 1.4–18.517 · 18.517–24.0 s)", "automatic breakdown"),
        ("Production", "code/template render 100% (confidence 0.453 — hint only)", "classifier"),
        ("Screen brightness", "luma 225 (light) → 43 (dark at 1.4 s) → 225 (at 18.5 s)", "mean luma at 2 fps"),
        ("On-screen text", "many app UI labels — no captions or title overlay", "single-frame read"),
        ("Audio", "music present (≈120.2 BPM, C major) · no narration · mean −19.4 dBFS", "audio analysis"),
    ],
    "s2_note": "The automatic split (code/template render 100%, confidence 0.453) is a pixel-statistics estimate. Whether the UI in the video is a real screen capture is also only reported by the breakdown as a hint.",
    "s2_tl_t": "Timeline (in seconds)",
    "tl": [
        ("0.0", "Morning summary", "light screen — 126 experiments, two decision cards"),
        ("1.4", "To night", "dark 'Night shift' screen, 1 experiment, score 0.9979"),
        ("4.0", "Counting starts", "11 experiments · 0h55 · score 0.9747; text types into the input bar"),
        ("8.0", "Mid-run", "40 experiments · 3h20 · try 41/126"),
        ("12.0", "Later", "74 · 6h10 · 15 kept / 54 undone"),
        ("16.0", "Wrapping up", "110 · 9h10 · 20 kept / 85 undone"),
        ("18.0", "Done", "126 · 10h30 · 'Done for tonight'"),
        ("18.5", "Morning report", "back to light — 22 kept · 102 undone · two decisions"),
    ],
    "s2_tl_note": "Timestamps come from frames sampled every 0.5 s and the 2 fps luma curve (±0.3 s).",
    "s3_t": "The morning report — 22 out of 126 survive",
    "s3_p": [
        "The same light screen opens and closes the clip. Its heading is 「Morning. What did you do while I was asleep?」 and the body starts 「While you slept, I ran 126 experiments.」 Four lines: 22 changes made it better so they were kept, 102 did not so they were undone, there was 1 crash and it kept going, and the score went from 0.9979 to 0.9697 (lower is better).",
        "On the right sit two decisions it asks the human for — 「Keep the smaller batch size」 (the biggest win of the night, on try 1) and 「Run 8 agents tonight?」 (last time it was a mess). Each card has Look and Approve buttons. The bar at the bottom reads 「Give Claude one page and go to bed」.",
    ],
    "s3_cap": "Reconstruction of the light morning screen. The original mascot and icons are not drawn; only the numbers and card copy are carried over.",
    "s4_t": "The night-shift board — counting from 1 to 126",
    "s4_p": [
        "On the dark screen the heading becomes 「Night shift」 with a large experiment counter, an elapsed clock such as 「0 h 05 min of 10.5 hours」 and a grid that fills cell by cell — orange for kept, grey for undone, one white cell for the run in progress.",
        "The right panel is 「Trying now」: the name of the change being tried plus five attempts with their scores (at 16 s: Halve the output decay, try 111/126, scores 0.9704–0.9721). The left sidebar carries the app name 「Andrej Karpathy · Software Factory」, Experiments 126, Repos 10, the step menu, skills (/overnight, /council, /read-arxiv-paper) and a pinned spawn.sh marked deleted.",
        "At 18 s the grid is full and the panel says 「Done for tonight」. Then the screen turns light and returns to the morning report of section 03.",
    ],
    "s4_cap": "Reconstruction of the 16 s night-shift screen (110 experiments, 9h10). The 126-cell grid only encodes kept / undone / running by cell colour.",
    "s5_t": "The six-step pipeline — the diagram under the board",
    "s5_p": [
        "The lower half of the screen is the system diagram. Six steps run left to right — You → What the agents get (1 Aim · 2 Remember · 3 Show) → Launcher (4 Split) → Agents (Opus · Sonnet · Codex) → Night (5 Loop) → Morning (6 Judge).",
        "Each step carries its own line: 1 Aim 「one goal, one file, one score」, 2 Remember 「a wiki that Claude writes by itself」, 3 Show 「the whole project and all of GitHub」, 4 Split 「a copy for each, makes the idea」 with a 「deleted in 5 min」 tag, 5 Loop 「change / test → keep / score → better? it stays / worse? git takes it back」, 6 Judge 「no names, only answers」. Along the bottom: 「every try goes into the notes, even the bad ones」.",
    ],
    "s5_cap": "The diagram's six steps, redrawn as SVG. The wording is the English text printed in the video.",
    "s6_t": "Numbers over time — how fast the screen counts",
    "s6_p": [
        "From 2 s to 18 s the experiment count rises almost in a straight line (1 → 126). The elapsed clock on screen runs from 0h05 to 10h30, so ten and a half hours are compressed into about sixteen seconds of video.",
        "The score drops fastest at the start — 0.9979 at 2 s to 0.9747 at 4 s — then drifts down to 0.9697. Kept versus undone ends at 22 to 102.",
    ],
    "s6_cap": "Three panels: top, the experiment count (dots) with the on-screen elapsed clock; middle, the score (left axis, lower is better); bottom, kept/undone stacked bars.",
    "s7_t": "Background · sources · caveats",
    "s7_items": [
        ("Source post", "<a href=\"{u}\" target=\"_blank\" rel=\"noopener\">x.com/0xCodila/status/2138427593892536455</a> · author codila (@0xCodila) · 2026.12.31. The post adds 「Andrej Karpathy shared his own Software Factory + 10 GitHub repos to outperform 99% of other devs in 2027」 plus a materials link (t.co/F4PvcOG3) — that short link answered 404 through the proxy when this note was written."),
        ("Background (third-party, unverified)", "An earlier thread by the same account (2026.12.x) and a write-up on wink.run say: Karpathy accidentally made his Software Factory public, deleted it five minutes later, the files stayed in the GitHub history, and the system covers ten repositories in four groups — memory, context, agent management, validation (LLM Wiki, qmd, Obsidian Web Clipper, rendergit, GitHub CLI, nanochat, tmux, NanoClaw, llm-council, autoresearch). The video's 「Repos 10」, 「deleted in 5 min」 and the /overnight · /council · /read-arxiv-paper skills line up with that list. Check the originals."),
        ("Measurement", "length, frame size, frame rate and bitrate from ffprobe; shot count and production split from the automatic breakdown; luma, scores and counters from frame reading and pixel measurements."),
        ("Rights", "Every reconstruction is an SVG redraw; the source file, frame images and any person's photo (including the sidebar avatar) are not reproduced. This page comes down if the rights holder asks."),
        ("Verification", "There is no narration, so the only quotations are the post text and the UI strings. The post's claims ('outperform 99%' and so on) are not verified by this note."),
    ],
    "s7_note": "Figures come only from the video; the background section is the only place that cites an outside source, and it says so.",
    "foot_left": "Source video",
    "foot_right": "Figures measured from the video file and frames. An unofficial personal note.",
    "credit": "Teardown: dogebi",
    "svg": {
        "s1": "Morning summary screen reconstruction: 126 experiments, 22 kept, 102 undone, 1 crash, score 0.9979 to 0.9697, two decision cards.",
        "s2": "Night-shift board reconstruction: 110 experiments, 9 hours 10 minutes, a 126-cell grid, the try list with scores.",
        "s3": "Six-step pipeline diagram: Aim, Remember, Show, Split, Loop, Judge.",
        "s4": "Experiment count and score curves with kept/undone bars.",
        "expt": "experiments", "elapsed": "elapsed", "score": "score", "kept": "kept", "undone": "undone",
        "decisions": "I need you for 2 decisions", "try": "try",
        "s3head": "Software Factory — six steps",
    },
}

T["zh"] = {
    "title": "Software Factory — 一个晚上跑 126 个实验的仪表盘，24 秒视频拆解",
    "desc": "X @0xCodila 的 24 秒视频拆解：'Night shift' 面板上实验数从 1 涨到 126、分数从 0.9979 降到 0.9697，早上报告显示 22 个保留、102 个回滚。画面用 SVG 重绘并附实测数值。",
    "kicker": "视频拆解笔记 · X @0xCodila · 2026.12.31",
    "h1": "你睡着时跑了 126 个实验，<br>早上只留下 22 个 ——<br><em>一屏看完六步流水线</em>",
    "lede": "24 秒的界面演示。深色 'Night shift' 面板上，实验数从 1 涨到 126，分数从 0.9979 降到 0.9697。最后画面变亮，出现早上的报告 —— 126 个实验、22 个保留、102 个回滚、1 次崩溃，以及它向醒来的人提出的两个决定。",
    "meta": [
        ("出处", "X · codila（@0xCodila）<br>「applying this Software Factory should be your #1 mission for 2027…」"),
        ("发布", "2026.12.31 · 24.0 秒<br>1920×1080 · 60fps"),
        ("互动", "查看 9,173 · 喜欢 126 · 转发 8（采集时）"),
        ("声音", "只有音乐（≈120 BPM，C 大调）— 无旁白"),
    ],
    "toc": ["一览", "视频解剖", "早上报告", "夜班面板", "六步流水线", "数字走势", "背景与来源"],
    "s1_t": "一览",
    "s1_p": [
        "一个“软件工厂”（Software Factory）的界面演示。1920×1080 的桌面窗口跑 24 秒，顺序是浅色（早上汇总）→ 深色（夜间运行）→ 再浅色（早上报告）。没有字幕，也没有旁白。",
        "帖子文字：「applying this Software Factory should be your #1 mission for 2027… Andrej Karpathy shared his own Software Factory + 10 GitHub repos to outperform 99% of other devs in 2027 … here are all the materials to build your own team of coding agents」。",
    ],
    "kpis": [("24.0 秒", "时长"), ("1920×1080", "60fps · 3 个镜头"),
             ("126", "一夜实验数"), ("0.9979→0.9697", "分数（越低越好）")],
    "s1_note": "数值只来自视频文件的实测和画面上的数字。帖子里的说法（卡帕西“公开”的 10 个仓库、“超过 99% 的开发者”）本笔记没有验证。",
    "s2_t": "视频解剖",
    "s2_p": [
        "整段是代码/模板渲染（自动分类 100%），自动检测出 3 个镜头：0.0–1.4 秒（浅色汇总）、1.4–18.5 秒（深色夜班）、18.5–24.0 秒（浅色早报）。边界在亮度上也对得上 —— 平均亮度 225 → 43 → 225。",
    ],
    "s2_rows": [
        ("时长 / 分辨率", "24.0 秒 · 1920×1080 · 恒定 60fps · 1,440 帧", "ffprobe"),
        ("编码 / 码率", "h264 2.36 Mbps + aac 128 kbps · 7.15 MB", "ffprobe"),
        ("自动检测镜头", "3 个（0.0–1.4 · 1.4–18.517 · 18.517–24.0 秒）", "自动分解结果"),
        ("制作方式", "代码/模板渲染 100%（置信度 0.453 — 仅供参考）", "自动分类"),
        ("画面亮度", "亮度 225（浅）→ 43（1.4 秒转深）→ 225（18.5 秒）", "2fps 平均亮度"),
        ("画面文字", "大量应用 UI 标签 — 无字幕或标题叠层", "单帧肉眼判读"),
        ("声音", "有音乐（≈120.2 BPM，C 大调）· 无旁白 · 平均 −19.4 dBFS", "音频分析"),
    ],
    "s2_note": "自动分类（代码/模板渲染 100%，置信度 0.453）是按像素统计的估计。画面里的 UI 是真实截图还是重绘，自动分解也只当提示。",
    "s2_tl_t": "时间线（秒）",
    "tl": [
        ("0.0", "早上汇总", "浅色画面 — 126 个实验，两张决定卡片"),
        ("1.4", "转入夜间", "深色 'Night shift'，1 个实验，分数 0.9979"),
        ("4.0", "开始计数", "11 个 · 0h55 · 分数 0.9747，输入栏在打字"),
        ("8.0", "中段", "40 个 · 3h20 · 第 41/126 次尝试"),
        ("12.0", "后段", "74 个 · 6h10 · 保留 15 / 回滚 54"),
        ("16.0", "收尾", "110 个 · 9h10 · 保留 20 / 回滚 85"),
        ("18.0", "结束", "126 个 · 10h30 · 'Done for tonight'"),
        ("18.5", "早上报告", "回到浅色 — 保留 22 · 回滚 102 · 两个决定"),
    ],
    "s2_tl_note": "时间码按 0.5 秒间隔帧与 2fps 亮度曲线确认（±0.3 秒）。",
    "s3_t": "早上报告画面 — 126 个里只留下 22 个",
    "s3_p": [
        "开头和结尾是同一张浅色画面。标题「Morning. What did you do while I was asleep?」，正文第一句「While you slept, I ran 126 experiments.」。四行摘要 —— 22 个让分数变好所以保留，102 个没有所以回滚，崩了 1 次但继续跑，分数从 0.9979 降到 0.9697（越低越好）。",
        "右边是它请人拍板的两件事 ——「Keep the smaller batch size」（第一个尝试，当夜最大收获）与「Run 8 agents tonight?」（上一次很乱）。每张卡片都有 Look 和 Approve 按钮。底部输入栏写着「Give Claude one page and go to bed」。",
    ],
    "s3_cap": "浅色早上画面的重绘。原图的角色和图标没有画，只搬了数字与卡片文案。",
    "s4_t": "夜班面板 — 从 1 数到 126",
    "s4_p": [
        "切到深色后，标题变成「Night shift」，实验数用大字显示；旁边是耗时，例如「0 h 05 min of 10.5 hours」；下方格子逐个填满 —— 橙色为保留，灰色为回滚，白色那一格是正在运行。",
        "右侧面板「Trying now」显示正在尝试的改动名和 5 条尝试与分数（16 秒时：Halve the output decay，第 111/126 次，分数 0.9704~0.9721）。左侧栏是应用名「Andrej Karpathy · Software Factory」、Experiments 126、Repos 10，以及步骤菜单、技能列表（/overnight、/council、/read-arxiv-paper）和置顶的 spawn.sh（deleted）。",
        "18 秒格子填满，面板显示「Done for tonight」；随后画面变亮，回到第 03 节的早上报告。",
    ],
    "s4_cap": "夜班面板 16 秒画面的重绘（110 个实验、9h10）。126 格只用品色表示保留 / 回滚 / 进行中。",
    "s5_t": "六步流水线 — 画面下方的结构图",
    "s5_p": [
        "画面下半部分是系统结构图，从左到右六步 —— You → What the agents get（1 Aim · 2 Remember · 3 Show）→ Launcher（4 Split）→ Agents（Opus · Sonnet · Codex）→ Night（5 Loop）→ Morning（6 Judge）。",
        "每一步都写着原句：1 Aim「one goal, one file, one score」，2 Remember「a wiki that Claude writes by itself」，3 Show「the whole project and all of GitHub」，4 Split「a copy for each, makes the idea」并标注「deleted in 5 min」，5 Loop「change / test → keep / score → better? it stays / worse? git takes it back」，6 Judge「no names, only answers」。最下方：「every try goes into the notes, even the bad ones」。",
    ],
    "s5_cap": "结构图六步用 SVG 重绘。文字是画面上的英文原文。",
    "s6_t": "数字走势 — 画面计数的速度",
    "s6_p": [
        "从 2 秒到 18 秒，实验数几乎是直线上升（1 → 126）。画面上的耗时从 0h05 到 10h30，也就是十个半小时被压缩进约十六秒的视频。",
        "分数在开头掉得最快 —— 2 秒 0.9979，4 秒 0.9747，之后缓慢降到 0.9697。最终保留与回滚是 22 比 102。",
    ],
    "s6_cap": "三个面板：上为实验数（点）与画面耗时，中为分数（左轴，越低越好），下为保留/回滚累积柱。",
    "s7_t": "背景 · 来源 · 注意",
    "s7_items": [
        ("原帖", "<a href=\"{u}\" target=\"_blank\" rel=\"noopener\">x.com/0xCodila/status/2138427593892536455</a> · 作者 codila（@0xCodila）· 2026.12.31。帖子另写「Andrej Karpathy shared his own Software Factory + 10 GitHub repos to outperform 99% of other devs in 2027」并附资料链接（t.co/F4PvcOG3）——写本笔记时该短链经代理返回 404。"),
        ("背景（第三方整理，未验证）", "同一账号更早的串（2026.12.x）与 wink.run 的整理文章称：卡帕西误把自己的 Software Factory 公开，5 分钟后删除，文件仍留在 GitHub 历史里；系统由四类共 10 个仓库组成 —— 记忆、上下文、代理管理、验证（LLM Wiki、qmd、Obsidian Web Clipper、rendergit、GitHub CLI、nanochat、tmux、NanoClaw、llm-council、autoresearch）。视频里的「Repos 10」「deleted in 5 min」和 /overnight · /council · /read-arxiv-paper 与这份清单对得上。请以原文为准。"),
        ("测量", "时长、分辨率、帧率、码率来自 ffprobe；镜头数与制作方式来自自动分解；亮度、分数与计数来自帧判读和像素实测。"),
        ("权利", "所有画面重绘都是 SVG，不收录原视频文件、帧图片和人物照片（含侧边栏头像）。权利人提出即撤下本页。"),
        ("验证", "片中无旁白，引用只有帖子文字和画面 UI 文案。帖子的说法（“超过 99%”等）本笔记未做验证。"),
    ],
    "s7_note": "数值只取自视频；只有背景一节引用外部来源，并已标注。",
    "foot_left": "原视频",
    "foot_right": "数值取自视频文件与帧的直接测量。非官方个人笔记。",
    "credit": "拆解整理：dogebi",
    "svg": {
        "s1": "早上汇总画面重绘：126 个实验、保留 22、回滚 102、崩溃 1 次、分数 0.9979 到 0.9697、两张决定卡片。",
        "s2": "夜班面板重绘：110 个实验、9 小时 10 分、126 格网格、尝试列表与分数。",
        "s3": "六步流水线结构图：Aim、Remember、Show、Split、Loop、Judge。",
        "s4": "实验数与分数走势图，以及保留/回滚柱。",
        "expt": "实验", "elapsed": "耗时", "score": "分数", "kept": "保留", "undone": "回滚",
        "decisions": "需要你决定两件事", "try": "尝试",
        "s3head": "Software Factory — 六步",
    },
}

T["ja"] = {
    "title": "Software Factory — 一晩で126の実験を回すダッシュボード、24秒クリップの解剖",
    "desc": "X @0xCodila の24秒動画を解剖：'Night shift' パネルで実験数が 1→126、スコアが 0.9979→0.9697 と動き、朝のレポートに 22 件採用・102 件取り消しが出る。画面は SVG で描き直し、実測値を整理した。",
    "kicker": "動画解剖ノート · X @0xCodila · 2026.12.31",
    "h1": "寝ている間に126の実験、<br>朝に残るのは22だけ —<br><em>6段パイプラインが1画面に</em>",
    "lede": "24秒の画面デモ。暗い 'Night shift' ダッシュボードで実験数が1から126へ、スコアは0.9979から0.9697へ下がる。最後に画面が明るくなり朝のレポートが出る — 126の実験、22件採用、102件取り消し、1回のクラッシュ、そして起きた人に出す2つの判断依頼。",
    "meta": [
        ("出典", "X · codila（@0xCodila）<br>「applying this Software Factory should be your #1 mission for 2027…」"),
        ("公開", "2026.12.31 · 24.0 秒<br>1920×1080 · 60fps"),
        ("反応", "表示 9,173 · いいね 126 · リポスト 8（取得時点）"),
        ("音声", "音楽のみ（≈120 BPM、C メジャー）— ナレーションなし"),
    ],
    "toc": ["一目で", "動画の解剖", "朝のレポート", "夜勤ボード", "6段パイプライン", "数字の推移", "背景と出典"],
    "s1_t": "一目で",
    "s1_p": [
        "「Software Factory」の UI デモ動画だ。1920×1080 のデスクトップアプリ画面が24秒動き、明るい画面（朝のサマリー）→ 暗い画面（夜間の実行）→ また明るい画面（朝のレポート）と進む。字幕もナレーションもない。",
        "投稿の文：「applying this Software Factory should be your #1 mission for 2027… Andrej Karpathy shared his own Software Factory + 10 GitHub repos to outperform 99% of other devs in 2027 … here are all the materials to build your own team of coding agents」。",
    ],
    "kpis": [("24.0 秒", "長さ"), ("1920×1080", "60fps · 3 ショット"),
             ("126", "一晩の実験数"), ("0.9979→0.9697", "スコア（低いほど良い）")],
    "s1_note": "数値は動画ファイルの実測と画面に出ている数字だけから取った。投稿の主張（カーパシーが「公開した」10 リポジトリ、99% より上）は本ノートでは検証していない。",
    "s2_t": "動画の解剖",
    "s2_p": [
        "全体がコード/テンプレート描画（自動分類で 100%）で、ショット検出は3つ — 0.0〜1.4 秒（明るいサマリー）、1.4〜18.5 秒（暗い夜勤画面）、18.5〜24.0 秒（また明るい朝のレポート）。境界は明るさにもそのまま出る（平均輝度 225 → 43 → 225）。",
    ],
    "s2_rows": [
        ("長さ / 解像度", "24.0 秒 · 1920×1080 · 60fps 固定 · 1,440 フレーム", "ffprobe"),
        ("コーデック / ビットレート", "h264 2.36 Mbps + aac 128 kbps · 7.15 MB", "ffprobe"),
        ("自動検出ショット", "3（0.0–1.4 · 1.4–18.517 · 18.517–24.0 秒）", "自動分解の結果"),
        ("制作方式", "コード/テンプレート描画 100%（確信度 0.453 — 参考）", "自動分類"),
        ("画面の明るさ", "輝度 225（明）→ 43（1.4 秒で暗）→ 225（18.5 秒）", "2fps の平均輝度"),
        ("画面の文字", "アプリ UI のラベル多数 — 字幕・タイトル重ねなし", "単一フレームの目視"),
        ("音声", "音楽あり（≈120.2 BPM、C メジャー）· ナレーションなし · 平均 −19.4 dBFS", "音声解析"),
    ],
    "s2_note": "自動分類（コード/テンプレート描画 100%、確信度 0.453）はピクセル統計からの推定だ。画面の UI が実キャプチャかどうかも、自動分解はヒント止まりだ。",
    "s2_tl_t": "場面の流れ（秒）",
    "tl": [
        ("0.0", "朝のサマリー", "明るい画面 — 実験 126、判断カード 2 枚"),
        ("1.4", "夜へ", "暗い 'Night shift'、実験 1、スコア 0.9979"),
        ("4.0", "カウント開始", "11 · 0h55 · 0.9747、入力欄に文章を打ち込む"),
        ("8.0", "中盤", "40 · 3h20 · 41/126 回目"),
        ("12.0", "後半", "74 · 6h10 · 採用 15 / 取り消し 54"),
        ("16.0", "終盤", "110 · 9h10 · 採用 20 / 取り消し 85"),
        ("18.0", "終了", "126 · 10h30 · 'Done for tonight'"),
        ("18.5", "朝のレポート", "明るい画面に戻る — 採用 22 · 取り消し 102 · 判断 2 件"),
    ],
    "s2_tl_note": "タイムコードは 0.5 秒ごとのフレームと 2fps の輝度変化で確認した（±0.3 秒）。",
    "s3_t": "朝のレポート画面 — 126 のうち残るのは 22",
    "s3_p": [
        "冒頭と末尾に同じ明るい画面が出る。見出しは「Morning. What did you do while I was asleep?」、本文は「While you slept, I ran 126 experiments.」。四行の要約だ — 22 件はスコアを下げたので採用、102 件は下がらなかったので取り消し、クラッシュが 1 回あったが続行、スコアは 0.9979 から 0.9697 へ下がった（低いほど良い）。",
        "右側には人が判断する2件がカードで並ぶ —「Keep the smaller batch size」（最初の試行で、その夜の最大の成果）と「Run 8 agents tonight?」（前回はめちゃくちゃだった）。カードには Look と Approve ボタン。最下部の入力欄は「Give Claude one page and go to bed」。",
    ],
    "s3_cap": "明るい朝画面の再構成。元のキャラクターとアイコンは描かず、数字とカードの文言だけを移した。",
    "s4_t": "夜勤ボード — 1 から 126 まで数える画面",
    "s4_p": [
        "暗い画面に移ると見出しが「Night shift」になり、実験数が大きく出る。隣に経過時間が「0 h 05 min of 10.5 hours」のように表示され、下のグリッドが1マスずつ埋まる — 採用はオレンジ、取り消しはグレー、走っているマスが白ひとつ。",
        "右のパネルは「Trying now」で、実行中の変更名と5件の試行・スコアを出す（16 秒時点：Halve the output decay、試行 111/126、スコア 0.9704〜0.9721）。左のサイドバーにはアプリ名「Andrej Karpathy · Software Factory」、Experiments 126、Repos 10、ステップメニュー、スキル（/overnight、/council、/read-arxiv-paper）、ピン留めの spawn.sh（deleted）が並ぶ。",
        "18 秒でグリッドが埋まり「Done for tonight」が出る。続いて画面が明るくなり、第 03 節の朝のレポートに戻る。",
    ],
    "s4_cap": "夜勤ボード 16 秒画面の再構成（実験 110、9h10）。126 マスは採用 / 取り消し / 実行中をマスの色だけで表した。",
    "s5_t": "6段パイプライン — 画面下の構造図",
    "s5_p": [
        "画面の下半分はシステムの構造図で、左から右へ6段が並ぶ — You → What the agents get（1 Aim · 2 Remember · 3 Show）→ Launcher（4 Split）→ Agents（Opus · Sonnet · Codex）→ Night（5 Loop）→ Morning（6 Judge）。",
        "各段にはそのままの文がある：1 Aim「one goal, one file, one score」、2 Remember「a wiki that Claude writes by itself」、3 Show「the whole project and all of GitHub」、4 Split「a copy for each, makes the idea」に「deleted in 5 min」、5 Loop「change / test → keep / score → better? it stays / worse? git takes it back」、6 Judge「no names, only answers」。最下部に「every try goes into the notes, even the bad ones」。",
    ],
    "s5_cap": "構造図の6段を SVG に移したもの。文言は画面に書かれた英語の原文どおり。",
    "s6_t": "数字の推移 — 画面が数える速さ",
    "s6_p": [
        "2 秒から 18 秒まで、実験数はほぼ直線で増える（1 → 126）。画面の経過時間は 0h05 から 10h30 なので、10時間半が動画の約16秒に圧縮されている。",
        "スコアは前半で最も落ちる — 2 秒 0.9979 から 4 秒 0.9747、その後ゆっくり 0.9697 まで。最終的な採用と取り消しは 22 対 102。",
    ],
    "s6_cap": "3 つのパネル：上は実験数（点）と画面の経過時間、中はスコア（左軸、低いほど良い）、下は採用/取り消しの積み上げ棒。",
    "s7_t": "背景 · 出典 · 注意",
    "s7_items": [
        ("元の投稿", "<a href=\"{u}\" target=\"_blank\" rel=\"noopener\">x.com/0xCodila/status/2138427593892536455</a> · 作者 codila（@0xCodila）· 2026.12.31。投稿には「Andrej Karpathy shared his own Software Factory + 10 GitHub repos to outperform 99% of other devs in 2027」と資料リンク（t.co/F4PvcOG3）が付く — 本ノート執筆時、この短縮リンクはプロキシ経由で 404 を返した。"),
        ("背景（第三者の整理、未検証）", "同アカウントの以前のスレッド（2026.12.x）と wink.run の整理記事によると：カーパシーが Software Factory を誤って公開し 5 分で削除、ファイルは GitHub の履歴に残り、システムは記憶・文脈・エージェント管理・検証の4組10リポジトリ（LLM Wiki、qmd、Obsidian Web Clipper、rendergit、GitHub CLI、nanochat、tmux、NanoClaw、llm-council、autoresearch）で構成される。動画の「Repos 10」「deleted in 5 min」、スキル /overnight・/council・/read-arxiv-paper はこの一覧と噛み合う。原文で確認のこと。"),
        ("計測", "長さ・解像度・フレームレート・ビットレートは ffprobe、ショット数と制作方式は自動分解、輝度・スコア・カウンタはフレーム判読と画素の実測。"),
        ("権利", "画面の再現はすべて SVG の描き直しで、元の動画ファイル、フレーム画像、人物写真（サイドバーのアバター含む）は載せていない。権利者の申し出があればこのページは下げる。"),
        ("検証", "ナレーションの無いクリップなので、引用は投稿の文章と画面の UI 文言だけ。投稿の主張（「99% より上」など）は本ノートでは検証していない。"),
    ],
    "s7_note": "数値は動画の中からのみ。外部の出典を引いたのは背景の節だけで、そう明記してある。",
    "foot_left": "元の動画",
    "foot_right": "数値は動画ファイルとフレームの実測。非公式の個人ノート。",
    "credit": "解剖・整理：dogebi",
    "svg": {
        "s1": "朝のサマリー画面の再構成：実験 126、採用 22、取り消し 102、クラッシュ 1、スコア 0.9979 から 0.9697、判断カード 2 枚。",
        "s2": "夜勤ボードの再構成：実験 110、9 時間 10 分、126 マスのグリッド、試行リストとスコア。",
        "s3": "6段パイプラインの構造図：Aim、Remember、Show、Split、Loop、Judge。",
        "s4": "実験数とスコアの推移グラフ、採用・取り消しの棒。",
        "expt": "実験", "elapsed": "経過", "score": "スコア", "kept": "採用", "undone": "取り消し",
        "decisions": "判断してほしい2件", "try": "試行",
        "s3head": "Software Factory — 6ステップ",
    },
}

FONT = 'font-family="system-ui,-apple-system,Segoe UI,Noto Sans CJK SC,Noto Sans CJK JP,Noto Sans CJK KR,sans-serif"'
MONO = 'font-family="ui-monospace,Consolas,monospace"'


def morning_svg(lang):
    L = T[lang]["svg"]
    s = [f'<svg viewBox="0 0 800 430" role="img" aria-label="{html.escape(L["s1"])}" '
         f'xmlns="http://www.w3.org/2000/svg" {FONT}>']
    s.append('<text x="20" y="30" font-size="14" font-weight="700" fill="var(--ink)">Morning. What did you do while I was asleep?</text>')
    s.append(f'<text x="20" y="56" font-size="13" fill="var(--ink-2)">While you slept, I ran <tspan font-weight="700" fill="var(--ink)">126</tspan> experiments.</text>')
    bullets = {
        "ko": ["22개는 점수를 낮춰서 채택했다", "102개는 아니어서 되돌렸다", "크래시 1번, 그리고 계속 갔다", "점수 0.9979 → 0.9697 (낮을수록 좋음)"],
        "en": ["22 changes made it better, so I kept them", "102 changes did not, so I undid them", "1 crash, and I kept going", "The score went from 0.9979 to 0.9697 (lower is better)"],
        "zh": ["22 个让分数变好，所以保留", "102 个没有，所以回滚", "崩了 1 次，继续跑", "分数 0.9979 → 0.9697（越低越好）"],
        "ja": ["22 件は良くなったので採用", "102 件はならなかったので取り消し", "クラッシュ 1 回、それでも続行", "スコア 0.9979 → 0.9697（低いほど良い）"],
    }[lang]
    for i, b in enumerate(bullets):
        y = 88 + i * 26
        s.append(f'<circle cx="26" cy="{y - 4}" r="3" fill="var(--accent)"/>')
        s.append(f'<text x="38" y="{y}" font-size="12.5" fill="var(--ink)">{html.escape(b)}</text>')
    # right column: decisions
    s.append('<rect x="430" y="18" width="350" height="176" rx="8" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="1.2"/>')
    s.append(f'<text x="446" y="44" font-size="13" font-weight="700" fill="var(--ink)">{html.escape(L["decisions"])}</text>')
    cards = {
        "ko": [("Keep the smaller batch size", "첫 번째 시도 · 그날 밤 최대 성과"),
               ("Run 8 agents tonight?", "지난번엔 엉망이었다")],
        "en": [("Keep the smaller batch size", "the biggest win of the night, on try 1"),
               ("Run 8 agents tonight?", "last time it was a mess")],
        "zh": [("Keep the smaller batch size", "第一个尝试，当夜最大收获"),
               ("Run 8 agents tonight?", "上一次很乱")],
        "ja": [("Keep the smaller batch size", "最初の試行・その夜の最大の成果"),
               ("Run 8 agents tonight?", "前回はめちゃくちゃだった")],
    }[lang]
    for i, (title, sub) in enumerate(cards):
        y = 62 + i * 62
        s.append(f'<rect x="446" y="{y}" width="318" height="52" rx="6" fill="var(--card)" stroke="var(--rule)" stroke-width="1"/>')
        s.append(f'<text x="460" y="{y + 22}" font-size="12.5" font-weight="700" fill="var(--ink)">{html.escape(title)}</text>')
        s.append(f'<text x="460" y="{y + 40}" font-size="11" fill="var(--ink-3)">{html.escape(sub)}</text>')
        s.append(f'<rect x="700" y="{y + 16}" width="52" height="20" rx="10" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="1"/>')
        s.append(f'<text x="726" y="{y + 30}" font-size="10" text-anchor="middle" fill="var(--ink-3)">Approve</text>')
    # input bar
    s.append('<rect x="20" y="230" width="760" height="140" rx="8" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="1.2"/>')
    s.append('<text x="36" y="256" font-size="11.5" fill="var(--ink-3)">input</text>')
    s.append('<text x="36" y="292" font-size="15" fill="var(--ink-2)">Give Claude one page and go to bed</text>')
    s.append('<rect x="36" y="312" width="728" height="40" rx="20" fill="var(--card)" stroke="var(--rule)" stroke-width="1"/>')
    s.append('<text x="56" y="337" font-size="12.5" fill="var(--ink-3)">One goal, one file, one score. Do not stop until morning.</text>')
    s.append("</svg>")
    return "".join(s)


def night_svg(lang):
    L = T[lang]["svg"]
    s = [f'<svg viewBox="0 0 800 430" role="img" aria-label="{html.escape(L["s2"])}" '
         f'xmlns="http://www.w3.org/2000/svg" {FONT}>']
    s.append('<text x="20" y="30" font-size="15" font-weight="700" fill="var(--ink)">Night shift</text>')
    s.append('<text x="20" y="86" font-size="46" font-weight="700" fill="var(--ink)">110</text>')
    s.append(f'<text x="128" y="86" font-size="13" fill="var(--ink-3)">{html.escape(L["expt"])}</text>')
    s.append(f'<text x="300" y="86" font-size="12.5" fill="var(--ink-3)">9 h 10 min of 10.5 hours</text>')
    # 126-cell grid: 18 x 7
    kept_cells = 20
    undone_cells = 85
    idx = 0
    for r in range(7):
        for c in range(18):
            x = 20 + c * 22.4
            y = 104 + r * 20
            if idx < kept_cells:
                fill = "var(--accent)"
            elif idx < kept_cells + undone_cells:
                fill = "var(--rule)"
            elif idx == kept_cells + undone_cells:
                fill = "var(--ink)"
            else:
                fill = "var(--paper-2)"
            s.append(f'<rect x="{x:.1f}" y="{y}" width="19" height="16" rx="3" fill="{fill}"/>')
            idx += 1
    s.append(f'<text x="20" y="266" font-size="11.5" fill="var(--ink-3)">'
             + ("126칸 = 밤사이 실험 · 주황 채택 · 회색 되돌림 · 검정 진행 중" if lang == "ko" else
                "126 cells = the night's experiments · orange kept · grey undone · black running" if lang == "en" else
                "126 格 = 一夜实验 · 橙 保留 · 灰 回滚 · 黑 进行中" if lang == "zh" else
                "126 マス = 一晩の実験 · 橙 採用 · 灰 取り消し · 黒 実行中")
             + "</text>")
    # right panel
    s.append('<rect x="470" y="18" width="310" height="250" rx="8" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="1.2"/>')
    s.append(f'<text x="486" y="42" font-size="11" fill="var(--ink-3)">Trying now</text>')
    s.append('<text x="486" y="64" font-size="13" font-weight="700" fill="var(--ink)">Halve the output decay</text>')
    s.append(f'<text x="764" y="64" font-size="11" text-anchor="end" fill="var(--ink-3)">111 / 126</text>')
    rows = [("Value decay at 0.003", "0.9704"), ("Double the value decay", "0.9707"),
            ("Tiny value decay", "0.9711"), ("Tiny embedding decay", "0.9720"),
            ("Starting weights at 0.88x", "0.9721")]
    for i, (name, sc) in enumerate(rows):
        y = 92 + i * 32
        s.append(f'<circle cx="492" cy="{y - 4}" r="6" fill="var(--accent)"/>')
        s.append(f'<path d="M489,{y - 7} l3,3 l3,-4" fill="none" stroke="var(--paper)" stroke-width="1.4"/>')
        s.append(f'<text x="506" y="{y}" font-size="11.5" fill="var(--ink-2)">{html.escape(name)}</text>')
        s.append(f'<text x="764" y="{y}" font-size="11.5" text-anchor="end" fill="var(--accent)" {MONO}>{sc}</text>')
    # sidebar dots
    s.append('<rect x="20" y="292" width="760" height="118" rx="8" fill="var(--card)" stroke="var(--rule)" stroke-width="1.2"/>')
    s.append('<text x="34" y="318" font-size="11.5" fill="var(--ink-3)">sidebar</text>')
    side = ["Andrej Karpathy · Software Factory", "Experiments 126 · Repos 10",
            "Steps: Aim · Remember · Show · Split · Loop (night) · Judge",
            "Skills: /overnight · /council · /read-arxiv-paper",
            "Pinned: spawn.sh (deleted)"]
    for i, t_ in enumerate(side):
        s.append(f'<text x="34" y="{340 + i * 17}" font-size="11.5" fill="var(--ink-2)">{html.escape(t_)}</text>')
    s.append("</svg>")
    return "".join(s)


def pipeline_svg(lang):
    L = T[lang]["svg"]
    steps = [
        ("1. Aim", "one goal, one file, one score"),
        ("2. Remember", "a wiki that Claude writes by itself"),
        ("3. Show", "the whole project and all of GitHub"),
        ("4. Split", "a copy for each, makes the idea (+ deleted in 5 min)"),
        ("5. Loop", "change / test → keep / score → better? it stays / worse? git takes it back"),
        ("6. Judge", "no names, only answers"),
    ]
    s = [f'<svg viewBox="0 0 800 470" role="img" aria-label="{html.escape(L["s3"])}" '
         f'xmlns="http://www.w3.org/2000/svg" {FONT}>']
    s.append(f'<text x="20" y="30" font-size="14" font-weight="700" fill="var(--ink)">{html.escape(L["s3head"])}</text>')
    y = 56
    for i, (name, desc) in enumerate(steps):
        fill = "var(--paper-2)" if i % 2 == 0 else "var(--card)"
        s.append(f'<rect x="20" y="{y}" width="760" height="54" rx="8" fill="{fill}" stroke="var(--rule)" stroke-width="1.2"/>')
        s.append(f'<rect x="20" y="{y}" width="6" height="54" rx="3" fill="var(--accent)"/>')
        s.append(f'<text x="42" y="{y + 33}" font-size="13.5" font-weight="700" fill="var(--ink)">{html.escape(name)}</text>')
        s.append(f'<text x="180" y="{y + 33}" font-size="12" fill="var(--ink-2)">{html.escape(desc)}</text>')
        if i < len(steps) - 1:
            s.append(f'<path d="M400,{y + 54} L400,{y + 64}" stroke="var(--accent)" stroke-width="1.6"/>')
        y += 64
    s.append('<text x="20" y="456" font-size="11.5" fill="var(--ink-3)">You → What the agents get → Launcher → Agents (Opus · Sonnet · Codex) → Night → Morning → 22 kept / 102 undone</text>')
    s.append("</svg>")
    return "".join(s)


def numbers_svg(lang):
    L = T[lang]["svg"]
    s = [f'<svg viewBox="0 0 800 540" role="img" aria-label="{html.escape(L["s4"])}" '
         f'xmlns="http://www.w3.org/2000/svg" {FONT}>']
    # panel 1: experiments
    x0, y0, w, h = 60, 54, 700, 116
    s.append(f'<text x="20" y="34" font-size="14" font-weight="700" fill="var(--ink)">{html.escape(L["expt"])} · {html.escape(L["elapsed"])}</text>')
    s.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0 + h}" stroke="var(--rule)" stroke-width="1"/>')
    s.append(f'<line x1="{x0}" y1="{y0 + h}" x2="{x0 + w}" y2="{y0 + h}" stroke="var(--rule)" stroke-width="1"/>')
    def px(t):
        return x0 + (t - 2) / 16.0 * w
    def py(v):
        return y0 + h - v / 126.0 * h
    pts = [(px(t), py(v)) for t, v, _ in EXP]
    s.append('<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) +
             '" fill="none" stroke="var(--accent)" stroke-width="2.2"/>')
    for (t, v, clk), (x, y) in zip(EXP, pts):
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.4" fill="var(--accent)"/>')
        s.append(f'<text x="{x:.1f}" y="{y - 10:.1f}" font-size="10.5" text-anchor="middle" fill="var(--ink-2)">{v}</text>')
        s.append(f'<text x="{x:.1f}" y="{y0 + h + 14}" font-size="10" text-anchor="middle" fill="var(--ink-3)">{t}s</text>')
        if t in (2, 8, 12, 18):
            s.append(f'<text x="{x:.1f}" y="{y0 + h + 28}" font-size="9.5" text-anchor="middle" fill="var(--ink-3)">{clk}</text>')
    # panel 2: score
    s.append(f'<text x="20" y="226" font-size="14" font-weight="700" fill="var(--ink)">{html.escape(L["score"])}</text>')
    bx0, by0, bw, bh = 60, 244, 700, 104
    lo, hi = 0.9680, 1.0000
    s.append(f'<line x1="{bx0}" y1="{by0}" x2="{bx0}" y2="{by0 + bh}" stroke="var(--rule)" stroke-width="1"/>')
    s.append(f'<line x1="{bx0}" y1="{by0 + bh}" x2="{bx0 + bw}" y2="{by0 + bh}" stroke="var(--rule)" stroke-width="1"/>')
    for tickv in (1.0000, 0.9900, 0.9800, 0.9700):
        yy = by0 + bh - (tickv - lo) / (hi - lo) * bh
        s.append(f'<line x1="{bx0}" y1="{yy:.1f}" x2="{bx0 + bw}" y2="{yy:.1f}" stroke="var(--rule)" stroke-width="0.5" stroke-dasharray="3 4"/>')
        s.append(f'<text x="{bx0 - 8}" y="{yy + 4:.1f}" font-size="10" text-anchor="end" fill="var(--ink-3)">{tickv:.3f}</text>')
    sp = [(bx0 + (t - 2) / 18.0 * bw, by0 + bh - (v - lo) / (hi - lo) * bh) for t, v in SCORE]
    s.append('<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in sp) +
             '" fill="none" stroke="var(--accent-2)" stroke-width="2.2"/>')
    for (t, v), (x, y) in zip(SCORE, sp):
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.2" fill="var(--accent-2)"/>')
        s.append(f'<text x="{x:.1f}" y="{by0 + bh + 14}" font-size="10" text-anchor="middle" fill="var(--ink-3)">{t}s</text>')
    s.append(f'<text x="{sp[0][0]:.1f}" y="{sp[0][1] - 10:.1f}" font-size="11" fill="var(--ink-2)">0.9979</text>')
    s.append(f'<text x="{sp[-1][0] - 4:.1f}" y="{sp[-1][1] - 10:.1f}" font-size="11" text-anchor="end" fill="var(--ink-2)">0.9697</text>')
    # panel 3: kept / undone stacked bars
    s.append(f'<text x="20" y="398" font-size="14" font-weight="700" fill="var(--ink)">{html.escape(L["kept"])} / {html.escape(L["undone"])}</text>')
    cx0, cy0, cw, ch = 60, 416, 700, 86
    s.append(f'<line x1="{cx0}" y1="{cy0 + ch}" x2="{cx0 + cw}" y2="{cy0 + ch}" stroke="var(--rule)" stroke-width="1"/>')
    s.append(f'<text x="{cx0 - 8}" y="{cy0 + 10}" font-size="10" text-anchor="end" fill="var(--ink-3)">126</text>')
    for t, k, u in KEPT:
        x = cx0 + (t - 2) / 18.0 * cw
        kh = k / 126.0 * ch
        uh = u / 126.0 * ch
        s.append(f'<rect x="{x - 13:.1f}" y="{cy0 + ch - kh:.1f}" width="26" height="{kh:.1f}" rx="2" fill="var(--accent)"/>')
        s.append(f'<rect x="{x - 13:.1f}" y="{cy0 + ch - kh - uh:.1f}" width="26" height="{uh:.1f}" rx="2" fill="var(--rule)"/>')
        s.append(f'<text x="{x:.1f}" y="{cy0 + ch + 14}" font-size="10" text-anchor="middle" fill="var(--ink-3)">{t}s</text>')
        s.append(f'<text x="{x:.1f}" y="{cy0 + ch - kh - uh - 5:.1f}" font-size="10" text-anchor="middle" fill="var(--ink-2)">{k}+{u}</text>')
    s.append("</svg>")
    return "".join(s)


def lang_switch(lang):
    out = ['<span class="langs">']
    for code, label in [("ko", "KO"), ("en", "EN"), ("zh", "中文"), ("ja", "日本語")]:
        href = ("../" if lang != "ko" else "") + ("" if code == "ko" else code + "/")
        cls = ' class="on"' if code == lang else ""
        out.append(f'<a{cls} href="{href}">{label}</a>')
    out.append("</span>")
    return "".join(out)


def page(lang):
    t = T[lang]
    pre = "" if lang == "ko" else "../"
    url = f"https://{OWNER}.github.io/{SLUG}/"
    lang_href = {"ko": "", "en": "en/", "zh": "zh/", "ja": "ja/"}
    toc_label = {"ko": "목차", "en": "INDEX", "zh": "目录", "ja": "目次"}[lang]
    h = ["<!doctype html>", f'<html lang="{lang}">', "<head>",
         '<meta charset="utf-8">', '<meta name="viewport" content="width=device-width, initial-scale=1">',
         f"<title>{html.escape(t['title'])}</title>",
         f'<meta name="description" content="{html.escape(t["desc"])}">',
         '<meta name="theme-color" content="#ebf0ed" media="(prefers-color-scheme: light)">',
         '<meta name="theme-color" content="#111b22" media="(prefers-color-scheme: dark)">',
         '<script>(function(){try{var r=document.documentElement;var s=localStorage.getItem(\'theme\');'
         'if(s===\'light\'||s===\'dark\'){r.dataset.theme=s;return;}'
         'var o=!!(window.matchMedia&&window.matchMedia(\'(prefers-color-scheme: dark)\').matches);'
         'r.dataset.theme=o?\'dark\':\'light\';}catch(e){}})();</script>',
         f'<link rel="stylesheet" href="{pre}styles.css">',
         f'<link rel="canonical" href="{url}{lang_href[lang]}">']
    for code in LANGS:
        h.append(f'<link rel="alternate" hreflang="{code}" href="{url}{lang_href[code]}">')
    h.append(f'<link rel="alternate" hreflang="x-default" href="{url}">')
    h += ["</head>", "<body>",
          '<div class="topbar"><div class="wrap">',
          f"<span>{html.escape(t['kicker'])}</span>",
          '<span class="right"><button class="themebtn" type="button" data-theme-toggle '
          'aria-label="Toggle dark mode"><span class="moon" aria-hidden="true"></span>'
          '<span class="sun" aria-hidden="true"></span></button>' + lang_switch(lang) + "</span>",
          "</div></div>",
          '<header class="wrap"><div class="hero"><div>',
          f'<p class="kicker">{html.escape(t["kicker"])}</p>',
          f"<h1>{t['h1']}</h1>",
          f'<p class="lede">{html.escape(t["lede"])}</p>',
          "</div>", '<dl class="hero-meta">']
    for dt, dd in t["meta"]:
        h.append(f"<dt>{html.escape(dt)}</dt><dd>{dd}</dd>")
    h += ["</dl></div></header>", '<div class="wrap"><div class="shell">',
          f'<aside class="toc"><div class="toc-title">{toc_label}</div>' + "".join(
              f'<a href="#{k}">{html.escape(v)}</a>' for k, v in zip(
                  ["s1", "s2", "s3", "s4", "s5", "s6", "s7"], t["toc"])) + "</aside>",
          "<main>"]

    h.append('<section id="s1">')
    h.append(f'<h2><span class="num">01</span>{html.escape(t["s1_t"])}</h2>')
    for p in t["s1_p"]:
        h.append(f"<p>{html.escape(p)}</p>")
    h.append('<div class="kpis">' + "".join(
        f'<div class="kpi"><span class="v">{html.escape(v)}</span><span class="k">{html.escape(k)}</span></div>'
        for v, k in t["kpis"]) + "</div>")
    h.append(f'<p class="note">{html.escape(t["s1_note"])}</p>')
    h.append("</section>")

    h.append('<section id="s2">')
    h.append(f'<h2><span class="num">02</span>{html.escape(t["s2_t"])}</h2>')
    h.append(f"<p>{html.escape(t['s2_p'][0])}</p>")
    heads = {"ko": ["항목", "측정값", "도구"], "en": ["Item", "Measured", "Tool"],
             "zh": ["项目", "实测", "工具"], "ja": ["項目", "実測", "手段"]}[lang]
    h.append("<table><thead><tr>" + "".join(f"<th>{x}</th>" for x in heads) + "</tr></thead><tbody>")
    for a, b, c in t["s2_rows"]:
        h.append(f'<tr><td>{html.escape(a)}</td><td>{html.escape(b)}</td><td class="small">{html.escape(c)}</td></tr>')
    h.append("</tbody></table>")
    h.append(f'<p class="small">{html.escape(t["s2_note"])}</p>')
    h.append(f'<h3>{html.escape(t["s2_tl_t"])}</h3>')
    h.append('<div class="timeline">' + "".join(
        f'<div class="tl-row"><span class="tl-time">{ts}</span><span class="tl-title">{html.escape(ti)}</span>'
        f'<span class="tl-desc">{html.escape(de)}</span></div>' for ts, ti, de in t["tl"]) + "</div>")
    h.append(f'<p class="note">{html.escape(t["s2_tl_note"])}</p>')
    h.append("</section>")

    h.append('<section id="s3">')
    h.append(f'<h2><span class="num">03</span>{html.escape(t["s3_t"])}</h2>')
    for p in t["s3_p"]:
        h.append(f"<p>{html.escape(p)}</p>")
    h.append(f'<div class="chartwrap">{morning_svg(lang)}</div>')
    h.append(f'<p class="note">{html.escape(t["s3_cap"])}</p>')
    h.append("</section>")

    h.append('<section id="s4">')
    h.append(f'<h2><span class="num">04</span>{html.escape(t["s4_t"])}</h2>')
    for p in t["s4_p"]:
        h.append(f"<p>{html.escape(p)}</p>")
    h.append(f'<div class="chartwrap">{night_svg(lang)}</div>')
    h.append(f'<p class="note">{html.escape(t["s4_cap"])}</p>')
    h.append("</section>")

    h.append('<section id="s5">')
    h.append(f'<h2><span class="num">05</span>{html.escape(t["s5_t"])}</h2>')
    for p in t["s5_p"]:
        h.append(f"<p>{html.escape(p)}</p>")
    h.append(f'<div class="chartwrap">{pipeline_svg(lang)}</div>')
    h.append(f'<p class="note">{html.escape(t["s5_cap"])}</p>')
    h.append("</section>")

    h.append('<section id="s6">')
    h.append(f'<h2><span class="num">06</span>{html.escape(t["s6_t"])}</h2>')
    for p in t["s6_p"]:
        h.append(f"<p>{html.escape(p)}</p>")
    h.append(f'<div class="chartwrap">{numbers_svg(lang)}</div>')
    h.append(f'<p class="note">{html.escape(t["s6_cap"])}</p>')
    h.append("</section>")

    h.append('<section id="s7">')
    h.append(f'<h2><span class="num">07</span>{html.escape(t["s7_t"])}</h2>')
    h.append("<dl>")
    for k, v in t["s7_items"]:
        h.append(f"<dt><b>{html.escape(k)}</b></dt><dd>{v.format(u=SRC_URL)}</dd>")
    h.append("</dl>")
    h.append(f'<p class="note">{html.escape(t["s7_note"])}</p>')
    h.append("</section>")

    h += ["</main></div></div>",
          '<footer><div class="wrap">',
          f'<div><span>{html.escape(t["foot_left"])}</span>: '
          f'<a href="{SRC_URL}" target="_blank" rel="noopener">X · codila (@0xCodila)</a><br>'
          f'{html.escape(t["credit"])} · {DATE}</div>',
          f'<div>{html.escape(t["foot_right"])}<br>{DATE}</div>',
          "</div></footer>",
          f"<script>window.LANG='{lang}';</script>",
          f'<script src="{pre}theme.js" defer></script>',
          "</body>", "</html>"]
    return "\n".join(h)


def main():
    out = {"ko": ROOT / "index.html", "en": ROOT / "en" / "index.html",
           "zh": ROOT / "zh" / "index.html", "ja": ROOT / "ja" / "index.html"}
    for lang, path in out.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(page(lang), encoding="utf-8")
        print("wrote", path.relative_to(ROOT))


if __name__ == "__main__":
    main()
