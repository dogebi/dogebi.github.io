#!/usr/bin/env python3
"""minical-build-log — ZeroCho '바이브코딩 2탄' 쇼츠 해부 사이트 (ko/en/zh/ja).

실행:
  python3 scripts/build.py
  python3 scripts/make_svgs.py --spec charts.json --out assets/svg
"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
VID = "iGWJj0UfTv4"
DATE = "2026.12.10"

T = {
"ko": dict(
 lang="ko", toc_label="목차", title="2분 33초, 프롬프트 하나로 예약 서비스",
 kicker="Shorts 해부 · ZeroCho TV",
 h1=["2분 33초,", "예약 서비스를", "프롬프트 하나로."],
 lede="캘린들리 같은 예약 서비스를 Codex에게 시켜 만드는 과정을 2분 33초에 압축한 영상입니다. 직접 쓴 문장은 &lsquo;VPS에 배포할 수 있게&rsquo; 한 줄뿐이고, 나머지 스펙은 AI가 되물어 가며 채웁니다.",
 meta=[("원본","ZeroCho TV (YouTube Shorts)<br>2026-06-27 · 2:33 · 10,709회"),
       ("시리즈","바이브코딩 2탄 — 1탄은 MiniUptime(사이트 다운 감지)"),
       ("도구","Codex + Superpowers 플러그인")],
 kpis=[("2:33","길이"),("2개","화면(예약·관리자)"),("1줄","직접 쓴 프롬프트"),("30분","예약 슬롯")],
 s1="한눈에", s1p="1탄에서 &lsquo;나만 쓰는 도구&rsquo;를 만들었다면, 2탄은 남이 쓰는 서비스입니다. 사용자 예약 화면과 관리자 화면, 도메인과 배포까지 한 번에 지나갑니다.",
 s2="무엇을 만드나", s2p="캘린들리·캘닷컴처럼 다른 사람이 내 일정을 예약하는 서비스입니다. 화면이 두 개 필요합니다.",
 s2r=[("사용자 화면","예약 페이지 — 빈 시간을 골라 신청"),
      ("관리자 화면","/admin — 비밀번호를 넣어야 열리고, 가능한 시간대를 관리")],
 s2n="AI가 만든 첫 화면은 &lsquo;AI 느낌&rsquo;이 났고, 폰트·비밀번호·달력 형태를 세 번 고쳐 잡습니다.",
 s3="도구", s3p="새 프로젝트를 <code>minical</code>로 만들고 Codex에서 작업합니다. 프롬프트는 Superpowers 플러그인으로 구성해 스펙을 구체화합니다.",
 s3t=[("Codex","프로젝트 단위로 코드 생성·실행"),
      ("Superpowers","brainstorming · test-driven-development 워크플로"),
      ("스택","NestJS + SQLite(better-sqlite3) + HTML/CSS 목업")],
 s4="첫 프롬프트가 절반", s4p="영상에서 직접 타이핑한 문장은 하나입니다. 나머지는 AI가 쓴 스펙입니다.",
 s4q="로컬뿐만 아니라 VPS에 배포할 수 있게 구성해 주세요.",
 s4a="스펙이 비어 있으면 Superpowers가 다시 물어봅니다. &lsquo;이대로 생성하면 되겠냐&rsquo;고 물을 때 개발이 아니면 읽어도 모르니, 그냥 &lsquo;진행&rsquo;이라고 답하면 됩니다.",
 s5="실행", s5p="코드가 나온 뒤 바로 확인하지 않으면 의미가 없습니다. 실행도 AI에게 시킵니다.",
 s5q="내가 확인할 수 있게 로컬 호스트에서 실행해 줘.",
 s5a="그러면 브라우저로 접속해 예약 페이지와 관리자 페이지를 바로 볼 수 있습니다. 화면을 보고 고칠 점을 말하면 그 자리에서 반영됩니다.",
 s6="세 번 다듬기", s6p="첫 결과물은 기능은 되지만 인상이 AI 같습니다. 세 가지를 순서대로 고칩니다.",
 s6r=[("01","달력 기반으로","월 단위 달력에서 날짜를 고르는 형태로 바꿉니다."),
      ("02","Pretendard 폰트","폰트만 바꿔도 화면이 정돈됩니다."),
      ("03","관리자 비밀번호","/admin에 암호를 걸어 아무나 못 들어오게 합니다.")],
 s7="배포", s7p="도메인 관리 서비스에서 A 레코드를 VPS IP로 연결하면 끝입니다. 클론해서 도메인에서 열리게 세팅해 달라고 하면 AI가 나눠서 처리합니다.",
 s7a="영상에서는 DNS 관리 화면에서 A 레코드 값만 바꾸는 장면이 그대로 나옵니다.",
 s8="결과", s8p="오전 9시부터 오후 9시까지 30분 간격 슬롯. 예약이 잡힌 시간은 막히고, 남은 시간만 신청할 수 있습니다.",
 s8r=[("09:00–21:00","30분 간격으로 슬롯 생성"),
      ("예약됨","이미 잡힌 시간은 비활성 표시"),
      ("/admin","비밀번호를 넣어야 열림"),
      ("GitHub","zerocho/minical 로 커밋")],
 s9="배운 것 세 가지", s9p="도구 사용법보다 순서가 중요합니다.",
 s9r=[("01","첫 프롬프트에 스펙을 몰아넣기","배포 방식 한 줄이 결과를 바꿉니다."),
      ("02","실행은 AI에게 로컬에서 시키기","내 눈으로 확인한 화면만 고칠 수 있습니다."),
      ("03","수정은 목록으로 한 번에","한 번에 하나씩 말하면 왕복이 줄어듭니다.")],
 s10="영상 해부", s10p="세로 608×1080, 위쪽은 화면 녹화·아래쪽은 진행자. 컷 31개, 자막 93줄.",
 s10n="rea-video 판정: 코드·템플릿 렌더 위주, 컷 31개. 인물은 하단 고정 프레임에 계속 등장합니다.",
 s11="프레임", s11p="화면 영역만 잘라 뽑았습니다(인물 제외).",
 s12="스크립트", s12p="자동 자막을 그대로 정리했습니다. 숫자·화면 문구는 위 표와 대조해 읽으세요.",
 foot=["원본: ZeroCho TV · YouTube Shorts (2:33)", "정리: "+DATE],
 toc=["한눈에","무엇을 만드나","도구","첫 프롬프트","실행","다듬기","배포","결과","배운 것","영상 해부","프레임","스크립트"],
 note="화면 문구와 수치는 영상에 실제로 나온 것만 적었습니다. 영상에 없는 성능·비용 수치는 넣지 않았습니다.",
),
"en": dict(
 lang="en", toc_label="Contents", title="2:33 — a booking service from one prompt",
 kicker="Shorts teardown · ZeroCho TV",
 h1=["Two minutes,", "a booking service,", "one prompt."],
 lede="A 2:33 build log: a Calendly-style booking app made by instructing Codex. The only line the author typed himself was &lsquo;make it deployable to a VPS&rsquo; — the rest of the spec was filled in by the model asking questions.",
 meta=[("Source","ZeroCho TV (YouTube Shorts)<br>2026-06-27 · 2:33 · 10,709 views"),
       ("Series","Vibe-coding part 2 — part 1 built MiniUptime (uptime monitor)"),
       ("Tools","Codex + Superpowers plugin")],
 kpis=[("2:33","length"),("2","screens"),("1 line","hand-written prompt"),("30 min","slot size")],
 s1="At a glance", s1p="Part 1 built a tool for one person; part 2 builds one other people use — a guest booking screen, an admin screen, a domain, and a deploy, all inside two and a half minutes.",
 s2="What gets built", s2p="A Calendly/Cal.com-style service: someone else books a slot in your calendar. That requires two screens.",
 s2r=[("Guest screen","booking page — pick a free slot and submit"),
      ("Admin screen","/admin — password-gated, manages the available hours")],
 s2n="The first render looked AI-made; font, password and calendar shape get fixed in three passes.",
 s3="Tools", s3p="A new project called <code>minical</code>, driven from Codex. Prompts run through the Superpowers plugin, which sharpens the spec before any code exists.",
 s3t=[("Codex","generates and runs code per project"),
      ("Superpowers","brainstorming · test-driven-development workflow"),
      ("Stack","NestJS + SQLite (better-sqlite3) + HTML/CSS mock")],
 s4="The first prompt is half the work", s4p="Only one sentence in the video is typed by hand. The rest of the spec is model-written.",
 s4q="Build it so it can be deployed not just locally but to a VPS.",
 s4a="When the spec is thin, Superpowers asks again. Asked &lsquo;shall I generate this?&rsquo; a non-developer can't evaluate the plan, so the answer is simply &lsquo;go&rsquo;.",
 s5="Running it", s5p="Generated code is worthless unseen, so the run is delegated too.",
 s5q="Run it on the local host so I can check it.",
 s5a="The booking and admin pages open in the browser, and any fix you describe lands immediately.",
 s6="Three passes", s6p="The first build works but feels AI-made. Three changes, in order.",
 s6r=[("01","Switch to a calendar","Pick a date in a month view instead of a flat list."),
      ("02","Pretendard type","Changing the font alone makes it look composed."),
      ("03","Admin password","Put a password in front of /admin.")],
 s7="Deploy", s7p="Point an A record at the VPS IP and the domain resolves. Ask for a clone that opens on that domain and the agent splits the work itself.",
 s7a="The DNS screen with the A record being changed is shown on camera.",
 s8="Result", s8p="Slots every 30 minutes from 9am to 9pm. Booked hours are blocked; only free ones can be taken.",
 s8r=[("09:00–21:00","slots generated at 30-minute steps"),
      ("Booked","already-taken hours shown disabled"),
      ("/admin","password required"),
      ("GitHub","committed to zerocho/minical")],
 s9="Three lessons", s9p="Order matters more than tool choice.",
 s9r=[("01","Push the spec into the first prompt","One line about deployment changed the outcome."),
      ("02","Make the agent run it locally","You can only fix a screen you have seen."),
      ("03","Batch the fixes into a list","One change per message doubles the round trips.")],
 s10="Teardown", s10p="608×1080 vertical: screen capture on top, presenter below. 31 cuts, 93 caption lines.",
 s10n="rea-video verdict: mostly code/template rendering, 31 cuts. The presenter stays in a fixed lower frame throughout.",
 s11="Frames", s11p="Screen area only — the presenter is cropped out.",
 s12="Transcript", s12p="Auto-captions as spoken. Check numbers against the tables above.",
 foot=["Source: ZeroCho TV · YouTube Shorts (2:33)", "Compiled "+DATE],
 toc=["Overview","What gets built","Tools","First prompt","Running it","Three passes","Deploy","Result","Lessons","Teardown","Frames","Transcript"],
 note="Only on-screen wording and figures are quoted. No performance or cost numbers that the video does not state.",
),
"zh": dict(
 lang="zh", toc_label="目录", title="2 分 33 秒，一句提示词做出预约服务",
 kicker="Shorts 拆解 · ZeroCho TV",
 h1=["两分半，", "一个预约服务，", "只写一句提示词。"],
 lede="用 2 分 33 秒演示让 Codex 做出 Calendly 式预约服务。作者亲手写下的只有一句「要能部署到 VPS」，其余规格都由模型追问后补全。",
 meta=[("原片","ZeroCho TV（YouTube Shorts）<br>2026-06-27 · 2:33 · 10,709 次"),
       ("系列","Vibe coding 第二弹 — 第一弹做了 MiniUptime（网站宕机监测）"),
       ("工具","Codex + Superpowers 插件")],
 kpis=[("2:33","时长"),("2 个","界面（预约·管理）"),("1 句","手写提示词"),("30 分","时段粒度")],
 s1="一眼看", s1p="第一弹做的是自己用的工具，这一弹做别人会用的服务：预约页、管理页、域名、上线，两分半走完。",
 s2="要做什么", s2p="像 Calendly、Cal.com 那样，让别人在自己日历上预约。需要两个界面。",
 s2r=[("用户界面","预约页 —— 选空档提交"),
      ("管理界面","/admin —— 需要密码，管理可预约时段")],
 s2n="第一次生成的界面一眼像 AI 做的，字体、密码、日历形态分三次修正。",
 s3="工具", s3p="新建项目 <code>minical</code>，在 Codex 里推进。提示词用 Superpowers 插件组织，先把规格问清楚。",
 s3t=[("Codex","按项目生成并运行代码"),
      ("Superpowers","brainstorming · test-driven-development 流程"),
      ("技术栈","NestJS + SQLite（better-sqlite3）+ HTML/CSS 原型")],
 s4="第一句提示词占一半", s4p="片中亲手敲下的只有一句，其余规格都是模型写的。",
 s4q="请做成不仅能本地运行，也能部署到 VPS。",
 s4a="规格不足时 Superpowers 会继续追问。问「这样生成可以吗」时，非开发者读不懂计划，直接回答「继续」即可。",
 s5="运行", s5p="代码生成后不看等于没做，运行也交给 AI。",
 s5q="在本地主机上运行，让我能检查。",
 s5a="浏览器里就能打开预约页和管理页，看到问题直接说，当场改。",
 s6="三次打磨", s6p="第一版功能可用，但观感像 AI。按顺序改三处。",
 s6r=[("01","改成日历","从平铺列表改成月历里选日期。"),
      ("02","Pretendard 字体","只换字体，版面就整齐了。"),
      ("03","管理密码","给 /admin 加密码。")],
 s7="上线", s7p="在域名服务商把 A 记录指向 VPS IP 就好。要求「克隆后能在该域名访问」，AI 会自己拆步骤。",
 s7a="DNS 管理界面里改 A 记录的画面被完整拍到。",
 s8="结果", s8p="早 9 点到晚 9 点、每 30 分钟一个时段。已预约的时段被挡掉，只能选空档。",
 s8r=[("09:00–21:00","每 30 分钟生成时段"),
      ("已预约","显示为不可选"),
      ("/admin","需要密码"),
      ("GitHub","提交到 zerocho/minical")],
 s9="三点收获", s9p="顺序比工具更重要。",
 s9r=[("01","把规格塞进第一句","关于部署的那一句改变了结果。"),
      ("02","让 AI 在本地跑起来","看过界面才改得动。"),
      ("03","把修改列成清单","一次说一条，来回次数翻倍。")],
 s10="拆解", s10p="608×1080 竖屏，上方录屏、下方出镜。31 个镜头，93 行字幕。",
 s10n="rea-video 判定：以代码/模板渲染为主，31 个镜头。人物固定在下方画面中持续出现。",
 s11="画面", s11p="只裁出录屏区域（不含人物）。",
 s12="脚本", s12p="自动字幕原样整理。数字与画面文字请对照上面的表。",
 foot=["来源：ZeroCho TV · YouTube Shorts（2:33）", "整理 "+DATE],
 toc=["一眼看","要做什么","工具","第一句提示词","运行","三次打磨","上线","结果","收获","拆解","画面","脚本"],
 note="只记录片中真实出现的文字与数字，未加入视频没有提到的性能或成本数据。",
),
"ja": dict(
 lang="ja", toc_label="目次", title="2 分 33 秒、プロンプト 1 つで予約サービス",
 kicker="Shorts 解剖 · ZeroCho TV",
 h1=["2 分 33 秒、", "予約サービスを", "プロンプト 1 つで。"],
 lede="Calendly 風の予約サービスを Codex に作らせる工程を 2 分 33 秒に圧縮した動画。本人が打ったのは「VPS にデプロイできるように」の一行だけで、残りの仕様はモデルが質問しながら埋めます。",
 meta=[("原典","ZeroCho TV（YouTube Shorts）<br>2026-06-27 · 2:33 · 10,709 回"),
       ("シリーズ","バイブコーディング第 2 弾 — 第 1 弾は MiniUptime（サイト監視）"),
       ("ツール","Codex + Superpowers プラグイン")],
 kpis=[("2:33","長さ"),("2 画面","予約・管理"),("1 行","手書きのプロンプト"),("30 分","予約枠")],
 s1="ひと目で", s1p="第 1 弾は自分用の道具、第 2 弾は他人が使うサービス。予約画面・管理画面・ドメイン・公開までを一気に通します。",
 s2="何を作るか", s2p="Calendly や Cal.com のように、他人が自分の予定を予約するサービス。画面は 2 つ要ります。",
 s2r=[("利用者画面","予約ページ — 空き枠を選んで申請"),
      ("管理画面","/admin — パスワード必須、空き時間を管理")],
 s2n="最初の画面は「AI っぽい」仕上がりで、フォント・パスワード・カレンダー形式を 3 回直します。",
 s3="ツール", s3p="新規プロジェクト <code>minical</code> を Codex で進めます。プロンプトは Superpowers プラグインで構成し、仕様を具体化します。",
 s3t=[("Codex","プロジェクト単位で生成・実行"),
      ("Superpowers","brainstorming · test-driven-development の流れ"),
      ("スタック","NestJS + SQLite（better-sqlite3）+ HTML/CSS モック")],
 s4="最初のプロンプトが半分", s4p="動画で手打ちした文は 1 つだけ。残りの仕様はモデルが書きます。",
 s4q="ローカルだけでなく VPS にもデプロイできる構成にしてください。",
 s4a="仕様が薄いと Superpowers が再度質問します。「このまま生成していいか」と聞かれたら、非開発者は計画を読んでも分からないので「進行」と答えるだけです。",
 s5="実行", s5p="生成したコードは見なければ意味がないので、実行も AI に任せます。",
 s5q="自分で確認できるよう、ローカルホストで実行して。",
 s5a="ブラウザで予約ページと管理ページが開き、直したい点を伝えるとその場で反映されます。",
 s6="3 回の調整", s6p="最初の版は動くが AI っぽい。順番に 3 点を直します。",
 s6r=[("01","カレンダー形式に","平坦なリストから月表示で日付を選ぶ形へ。"),
      ("02","Pretendard フォント","フォントだけで見た目が整います。"),
      ("03","管理パスワード","/admin にパスワードをかけます。")],
 s7="デプロイ", s7p="A レコードを VPS の IP に向ければ終わり。クローンしてそのドメインで開けるよう設定させれば、AI が手順を分けて処理します。",
 s7a="DNS 管理画面で A レコードを変える場面がそのまま映ります。",
 s8="結果", s8p="9 時から 21 時まで 30 分刻みの枠。予約済みは塞がれ、空きだけ申請できます。",
 s8r=[("09:00–21:00","30 分刻みで枠を生成"),
      ("予約済み","選択不可で表示"),
      ("/admin","パスワード必須"),
      ("GitHub","zerocho/minical にコミット")],
 s9="学び 3 つ", s9p="ツールより順序が効きます。",
 s9r=[("01","仕様を最初のプロンプトに寄せる","デプロイの一行が結果を変えました。"),
      ("02","AI にローカルで走らせる","見た画面しか直せません。"),
      ("03","修正はリストでまとめて","1 件ずつ言うと往復が倍になります。")],
 s10="解剖", s10p="608×1080 縦。上は画面収録、下は出演者。31 カット、字幕 93 行。",
 s10n="rea-video 判定：コード/テンプレート描画が主体、31 カット。人物は下部の固定枠に出続けます。",
 s11="フレーム", s11p="画面領域だけを切り出しました（人物は除外）。",
 s12="スクリプト", s12p="自動字幕をそのまま整理。数字と画面の文言は上の表と照合してください。",
 foot=["原典：ZeroCho TV · YouTube Shorts（2:33）", "整理 "+DATE],
 toc=["ひと目で","何を作るか","ツール","最初のプロンプト","実行","3 回の調整","デプロイ","結果","学び","解剖","フレーム","スクリプト"],
 note="画面に出た文言と数値だけを記載しました。動画にない性能・コストの数値は入れていません。",
),
}

# 0:00–2:33 구간 (초). 자막 타임스탬프 기준.
SEG = [("00:00",24),("00:24",20),("00:44",29),("01:13",17),("01:30",22),("01:52",18),("02:10",23)]
SEGN = {
 "ko": ["소개·목표","대상 서비스 설명","첫 프롬프트","도메인·DNS","실행·화면 확인","수정 3회","결과·커밋"],
 "en": ["intro","the service","first prompt","DNS","run & check","three passes","result"],
 "zh": ["开场","目标服务","第一句提示词","域名·DNS","运行·检查","三次打磨","结果"],
 "ja": ["導入","対象サービス","最初のプロンプト","DNS","実行·確認","3 回の調整","結果"],
}

SCRIPT = [
 "여러분들도 여기에 접속을 똑같이 하실 수 있어요. 예약 페이지에서도 이런 식으로. 지금은 열린 시간이 없네요. 저희가 지난 시간에 이렇게 미니 업타임이라는 거 만들어 봤죠? 저도 지금 이렇게 홈페이지 언제 다운됐는지 확인하고 있어요. 이거 원래 유료 서비스인데, 여러분들 필요한 거 직접 바이브 코딩으로 만들면 좋다고 말씀드렸잖아요.",
 "오늘 이번 시간에는 이거보다 좀 더 복잡한 거 해보면서, 나만 쓰는 게 아니라 남들도 쓸 수 있게 진짜 사스 서비스처럼 만드는 발전 과정을 보여 드리겠습니다. 주제는 캘린들리나 캘닷컴 같은 거를 만들어서 다른 사람들이 제 일정을 예약할 수 있도록 하는 거예요. 사용자 화면과 어드민 화면, 두 개가 필요한 조금 더 복잡한 서비스입니다.",
 "오늘도 코덱스를 사용해 볼게요. 새 프로젝트 추가해서 미니 캘린더, 이런 식으로 저장을 해 줄 거고요. 역시나 첫 번째 프롬프트가 제일 중요한데, 제가 지금 쓰고 있는 플러그인은 슈퍼파워스입니다. 프롬프트 구성에서 제가 적은 거는 '로컬뿐만 아니라 VPS에 배포할 수 있게 구성해 주세요' 이 부분만 적용했고, 나머지 애들은 전부 다 AI가 짜 준 거예요.",
 "실행하면 슈퍼파워스가 스펙을 좀 더 구체화하고, 부족한 부분은 다시 물어봐요. '이런 식으로 생성하면 되겠냐'고 물어보는데, 개발자 아니신 분들은 읽어 봐도 뭔 소린지 모르기 때문에 그냥 '진행'이라고 하시면 됩니다.",
 "도메인 관리 서비스에서 DNS A 레코드에 IP를 연결해 주면 됩니다. 단계별로 알아서 쪼개서 하고 있네요. 만들어진 걸 보면 뭔가 AI 느낌 나죠? 폰트가 좀 문제인 것 같아요. 폰트는 프리텐다드 쓰죠. 관리자 페이지는 비밀번호 입력해야 들어갈 수 있게 해죠. 이 정도 수정 사항을 조금 더 추가하겠습니다.",
 "코딩이 끝났으면 프로덕트를 실행해 봐야 되잖아요. '내가 확인할 수 있게 로컬 호스트에서 실행해 줘' 이렇게 명령해 주시면, AI가 실행해서 브라우저로 접근할 수 있게 됩니다. 예약 관리 페이지랑 관리자 페이지가 뜨죠. 근데 제가 원한 건 이게 아니라 달력 기반이었거든요. 이런 수정 사항은 다시 말씀해 주시면 됩니다.",
 "폰트만 바꿔도 일단 깔끔하게는 되는 것 같아요. 오전 9시부터 오후 9시까지 30분 간격으로 추가한다고 하면 편해요. 그다음에 깃헙 제로초 미니컬에 푸시하죠. 캘린더 만족스럽게 된 것 같아요. 일정 안 비워 놓은 것들은 이렇게 막혀 있고요. 도메인은 여러분들 도메인으로 바꾸시면 됩니다. 클론 받아서 여기에서 접속 가능하게 세팅해 달라, 지난번 영상 꼭 참고하세요.",
]

FRAMES = ["f30.jpg","f45.jpg","f60.jpg","f75.jpg","f105.jpg","f135.jpg"]
FRAME_TS = ["00:30","00:45","01:00","01:15","01:45","02:15"]
FRAME_CAP = {
 "ko": ["참고 대상 — 캘린들리","Codex 프롬프트","스펙·계획 확인","DNS A 레코드","VERIFY.md 작업 기록","GitHub 커밋"],
 "en": ["Reference — Calendly","Codex prompt","Spec and plan","DNS A record","VERIFY.md work log","GitHub commit"],
 "zh": ["参考对象 — Calendly","Codex 提示框","规格与计划","DNS A 记录","VERIFY.md 记录","GitHub 提交"],
 "ja": ["参考 — Calendly","Codex プロンプト","仕様と計画","DNS A レコード","VERIFY.md 記録","GitHub コミット"],
}


def rows_block(items, cls="rows"):
    out = []
    for i, item in enumerate(items):
        a, b, c = item if len(item) == 3 else (f"{i+1:02d}", item[0], item[1])
        out.append(f'<div class="row"><span class="n">{a}</span><div><b>{b}</b><p>{c}</p></div></div>')
    return "".join(out)


def page(t):
    lang = t["lang"]; pre = "" if lang == "ko" else "../"

    def href_to(l):
        if l == "ko":
            return "./" if lang == "ko" else "../"
        return f"{l}/" if lang == "ko" else f"../{l}/"

    nav = "".join(f'<a href="#s{i+1}">{n}</a>' for i, n in enumerate(t["toc"]))
    kpi = "".join(f'<div class="kpi"><span class="v">{v}</span><span class="k">{k}</span></div>' for v, k in t["kpis"])
    meta = "".join(f'<dt>{k}</dt><dd>{v}</dd>' for k, v in t["meta"])
    langlinks = "".join(f'<a href="{href_to(l)}"{" class=" + chr(34) + "on" + chr(34) if l == lang else ""}>{n}</a>'
                        for l, n in (("ko", "KO"), ("en", "EN"), ("zh", "中文"), ("ja", "日本語")))
    s2rows = rows_block(t["s2r"])
    s3rows = "".join(f'<tr><td><b>{a}</b></td><td>{b}</td></tr>' for a, b in t["s3t"])
    s6rows = rows_block(t["s6r"])
    s8rows = "".join(f'<tr><td class="mono">{a}</td><td>{b}</td></tr>' for a, b in t["s8r"])
    s9rows = rows_block(t["s9r"])
    frames = "".join(f'<figure><img src="{pre}assets/frames/{f}" alt="{ts}" loading="lazy">'
                     f'<figcaption><span class="t">{ts}</span>{cap}</figcaption></figure>'
                     for f, ts, cap in zip(FRAMES, FRAME_TS, FRAME_CAP[lang]))
    seg = "".join(f'<div class="seg" style="flex:{d}"><span class="st">{ts}</span>'
                  f'<span class="sl">{name}</span><span class="sd">{d}s</span></div>'
                  for (ts, d), name in zip(SEG, SEGN[lang]))
    script = "".join(f"<p>{p}</p>" for p in SCRIPT)

    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t["title"]}</title>
<meta name="description" content="{t["lede"][:130]}">
<meta property="og:title" content="{t["title"]}">
<meta property="og:image" content="{pre}assets/frames/f45.jpg">
<link rel="stylesheet" href="{pre}styles.css">
<link rel="alternate" hreflang="ko" href="https://dogebi.github.io/minical-build-log/">
<link rel="alternate" hreflang="en" href="https://dogebi.github.io/minical-build-log/en/">
<link rel="alternate" hreflang="zh" href="https://dogebi.github.io/minical-build-log/zh/">
<link rel="alternate" hreflang="ja" href="https://dogebi.github.io/minical-build-log/ja/">
</head>
<body>
<div class="topbar"><div class="wrap">
  <span>{t["kicker"]}</span>
  <span class="right"><span class="langs">{langlinks}</span></span>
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
  <div class="kpis">{kpi}</div><p>{t["s1p"]}</p>
  <div class="timeline">{seg}</div></section>

<section id="s2"><h2><span class="num">02</span>{t["s2"]}</h2>
  <p>{t["s2p"]}</p><div class="rows">{s2rows}</div><p class="small">{t["s2n"]}</p></section>

<section id="s3"><h2><span class="num">03</span>{t["s3"]}</h2>
  <p>{t["s3p"]}</p>
  <table class="plain"><tbody>{s3rows}</tbody></table></section>

<section id="s4"><h2><span class="num">04</span>{t["s4"]}</h2>
  <p>{t["s4p"]}</p>
  <blockquote class="quote">{t["s4q"]}</blockquote>
  <p>{t["s4a"]}</p></section>

<section id="s5"><h2><span class="num">05</span>{t["s5"]}</h2>
  <p>{t["s5p"]}</p>
  <blockquote class="quote">{t["s5q"]}</blockquote>
  <p>{t["s5a"]}</p></section>

<section id="s6"><h2><span class="num">06</span>{t["s6"]}</h2>
  <p>{t["s6p"]}</p><div class="rows">{s6rows}</div></section>

<section id="s7"><h2><span class="num">07</span>{t["s7"]}</h2>
  <p>{t["s7p"]}</p><p class="small">{t["s7a"]}</p></section>

<section id="s8"><h2><span class="num">08</span>{t["s8"]}</h2>
  <p>{t["s8p"]}</p>
  <table class="plain"><tbody>{s8rows}</tbody></table></section>

<section id="s9"><h2><span class="num">09</span>{t["s9"]}</h2>
  <p>{t["s9p"]}</p><div class="rows">{s9rows}</div></section>

<section id="s10"><h2><span class="num">10</span>{t["s10"]}</h2>
  <p>{t["s10p"]}</p>
  <figure class="chart"><img src="{pre}assets/svg/{lang}/seg-{lang}.svg" alt="segment lengths"></figure>
  <p class="small">{t["s10n"]}</p></section>

<section id="s11"><h2><span class="num">11</span>{t["s11"]}</h2>
  <p>{t["s11p"]}</p><div class="shot-gallery">{frames}</div></section>

<section id="s12"><h2><span class="num">12</span>{t["s12"]}</h2>
  <p>{t["s12p"]}</p><div class="script">{script}</div></section>

<p class="small note">{t["note"]}</p>
</main></div>

<footer><div class="wrap"><div>{t["foot"][0]}</div><div>{t["foot"][1]}</div></div></footer>
</body></html>
'''


def charts_spec():
    names = SEGN
    cols = {k: [{"label": n, "value": SEG[i][1], "cap": SEG[i][0], "color": c}
                for i, (n, c) in enumerate(zip(v, ["blue","blue","teal","blue","amber","violet","blue"]))]
            for k, v in names.items()}
    # rows 차트는 언어별로 하나씩: 같은 데이터, 라벨만 번역
    charts = []
    for lang in ("ko", "en", "zh", "ja"):
        charts.append({
            "id": f"seg-{lang}", "type": "rows",
            "title": {"ko":"2분 33초는 어디에 쓰였나","en":"Where the 2:33 goes","zh":"2 分 33 秒花在哪","ja":"2 分 33 秒の内訳"}[lang],
            "sub": {"ko":"구간 길이(초) · 자막 타임스탬프 기준","en":"segment length in seconds · from caption timestamps",
                    "zh":"各段秒数 · 依据字幕时间轴","ja":"区間の長さ（秒）· 字幕タイムスタンプ基準"}[lang],
            "columns": {"value": {"ko":"초","en":"sec","zh":"秒","ja":"秒"}[lang],
                        "cap": {"ko":"시작","en":"starts","zh":"起点","ja":"開始"}[lang]},
            "rows": cols[lang], "scale": 32, "track": 820, "y0": 300, "step": 78,
            "foot": {"ko":"합계 153초","en":"total 153s","zh":"合计 153 秒","ja":"合計 153 秒"}[lang]})
    return {"tag": "SHORTS / MINICAL", "charts": charts}


def main():
    spec = charts_spec()
    (ROOT / "charts.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
    for lang, t in T.items():
        d = ROOT if lang == "ko" else ROOT / lang
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(page(t), encoding="utf-8")
        print("wrote", d / "index.html")


if __name__ == "__main__":
    main()
