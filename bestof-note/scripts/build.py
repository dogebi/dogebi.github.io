#!/usr/bin/env python3
"""bestof-note — 14살이 AI로 만든 사이트 6분 영상을 4개 언어 페이지로.

    python3 scripts/build.py
"""
import pathlib, json, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
VIDEO = "BeP5pANapiE"
DATE = "2026.12.11"
CHANNEL = "티이유"

# 시작비 / 월 운영비 / 첫 달 수익 — 영상 화면·발화 기준 (파운드)
COST = [("start", 120, True), ("month", 100, True), ("revenue", 2953, False)]

T = {
"ko": {
 "title": "14살이 AI로 만든 사이트, 첫 달 2,953파운드",
 "desc": "14살 에이미 피어슨이 여름방학 두 달 만에 ChatGPT와 클로드 코드로 만든 BEST OF가 첫 달 2,953파운드를 번 과정과, 그 숫자를 볼 때 조심할 점까지 정리한 노트.",
 "kicker": "영상 해부 노트 · AI 창업 사례",
 "h1a": "14살이 만든 사이트가", "h1b": "첫 달에 2,953파운드", "h1e": "아빠 방법을 빌려서",
 "lede": "2026년 11월 2일 영국에서 문을 연 BEST OF는 한 달 뒤 2,953파운드(약 530만 원)를 벌었다. 만든 사람은 14살 에이미 피어슨이고, 개발자도 투자금도 없었다. 여름방학 두 달 동안 ChatGPT와 클로드 코드로 만들었고, 시작 비용은 120파운드, 운영비는 한 달 100파운드가 안 됐다. 돈이 나온 곳은 할인코드 수수료 — 아빠가 20년 전에 이미 검증한 방법이었다.",
 "meta": {"src": "원본", "pub": "공개", "sub": "무대"},
 "subjects": "BEST OF · 영국 · 2026.11.02 오픈",
 "toc": [["s1","한 줄 결론"],["s2","답부터: 세 가지 잇기"],["s3","① 불편에서 시작"],["s4","② 두 달, 아빠 몰래"],["s5","③ 빌려온 돈 버는 법"],["s6","매출 100만 달러 조건"],["s7","숫자를 볼 때"],["s8","오늘 해볼 세 가지"],["script","대본"]],
 "s1": {"h":"한 줄 결론",
   "p":"에이미는 새로운 것을 발명하지 않았다. 자기가 겪은 불편으로 사이트를 만들고, 모르는 부분은 AI에게 맡기고, 돈 버는 방법은 아빠가 20년 전에 이미 검증한 것을 그대로 빌렸다. 세 가지를 잇자 첫 달에 월급만 한 돈이 들어왔다.",
   "k":[["£2,953","첫 달 수익 (약 530만 원)"],["14세","만든 사람의 나이"],["£120","시작 비용 (약 22만 원)"],["0.4%","아빠와 건 목표 대비"]],
   "note":"수치는 영상 발화와 화면에서 가져왔습니다. 매출·비용 모두 가족 쪽 보도 자료 기준입니다."},
 "s2": {"h":"답부터: 새 발명이 아니라 잇기",
   "p":"영상은 세 가지를 하나씩 짚는다. 자기가 겪은 불편이 아이디어가 됐고, 모르는 부분은 AI에게 넘겼고, 돈 버는 방법은 아빠가 20년 전에 이미 검증한 것을 빌려왔다.",
   "p2":"세 번째가 이 이야기의 핵심이다. 수익 모델을 새로 고민하는 대신, 이미 통한 방법을 자기 사이트에 가장 맞는 자리에 붙였다.",
   "th":["순서","한 일","어디서 왔나"],
   "tr":[["① 불편","친구 추천이 흩어지는 문제를 사이트로","자기가 겪은 일"],["② AI","디자인은 직접, 코드는 AI와","ChatGPT · 클로드 코드"],["③ 돈","할인코드 수수료","아빠가 20년 전 검증"]]},
 "s3": {"h":"① 불편에서 시작 — 친구 추천은 대화가 끝나면 사라진다",
   "p":"주말에 어디 갈지 찾는데 검색 사이트마다, SNS마다 추천이 달랐고 봇이 쓴 것 같은 리뷰도 섞여 있었다. 그래서 에이미는 모르는 사람의 별점보다 친구가 늘 추천하는 것이 더 믿을 만하다고 봤다. 그렇게 나온 것이 BEST OF — 내가 좋아하는 맛집·영화·앱·물건을 네 페이지 한 곳에 모으는 사이트다.",
   "p2":"에이미의 설명은 '핀터레스트 같은데 사진만이 아니라 모든 것을 모으는 곳'이다. 선물·패션·여행·음식처럼 카테고리가 20개 있고, 그 위에 '숨은 명소', '아늑한', '평생 쓰는 물건' 같은 기분 태그가 붙는다. 매일 아침 추천 다섯 개를 메일로 보내고, 남의 페이지에서 끌리는 것을 자기 페이지에 저장할 수 있다.",
   "p3":"노린 것은 하나다. 누구나 친구에게 늘 추천하는 것이 있지만 그 추천은 대화가 끝나면 사라진다. 페이지에 올려두면 모르는 누군가도 찾아볼 수 있다 — 내 취향을 모아둔 페이지가 다른 사람에게는 따라갈 추천이 된다.",
   "fig": "BEST OF 첫 화면. 오늘의 추천 다섯 개와 카테고리, 기분 태그가 한 화면에 있다.",
   "cap": "1:00 · 실제 사이트"},
 "s4": {"h":"② 두 달, 아빠 몰래 — 디자인은 내가, 코드는 AI",
   "p":"에이미는 2026년 7월에 14살이 됐고, 7월부터 8월까지 여름방학 두 달 동안 자기 노트북으로 사이트를 만들었다. 쓴 도구는 ChatGPT와 클로드 코드다. 원래 할 줄 알던 디자인은 직접 했고 코드는 AI와 함께 짰다.",
   "p2":"돈도 적게 들었다. 회사 등록과 도메인에 약 120파운드(22만 원)가 들었고, AI 도구·서버·메일을 다 합친 운영비는 한 달 100파운드가 안 됐다. 몇 년 전이라면 개발자를 구하거나 코딩을 몇 년 배워야 했던 일이다 — 회원 가입, 내 페이지, 저장 버튼, 매일 보내는 메일까지 하나하나가 개발자 몇 달치 일이었다.",
   "p3":"아빠에게는 만들고 나서 보여줬다. 허락을 받고 시작한 것이 아니라 만들어서 보여준 것이다. 이유는 아빠에게 보여주기 전에 자기가 진짜 뭘 만들 수 있는지 먼저 보고 싶었다는 것.",
   "th":["항목","금액"],
   "tr":[["회사 등록 · 도메인","약 £120 (약 22만 원)"],["월 운영비 (AI 도구·서버·메일)","£100 미만"],["개발자 · 투자금","0"]]},
 "s5": {"h":"③ 빌려온 돈 버는 법 — 20년 전 아빠의 사이트",
   "p":"아빠 마크 피어슨은 2006년 26살에 300파운드로 할인코드 사이트 마이바우처코드를 시작했다. 쇼핑몰 할인 코드를 모아두고 그 링크로 누가 물건을 사면 가게에서 수수료를 받는 구조다. 8년 뒤인 2014년에 그 회사를 최대 5,500만 파운드(약 1,000억 원)에 팔았고, 지금은 투자사 퓨어 벤처스를 세워 230곳이 넘는 회사에 투자한다. 에이미의 사이트에도 투자한다.",
   "p2":"에이미의 사이트에도 할인 코드 코너가 있다. 8만 3,000건이 넘는 할인을 모아뒀고, 사용자가 코드를 올리면 다른 사람들의 투표로 쓸 만한 것이 위로 올라온다. 그 링크로 물건을 사면 사는 사람은 돈을 더 내지 않고, 가게가 BEST OF에 수수료를 준다. 첫 달 2,953파운드가 바로 이 수수료다.",
   "p3":"영상이 짚는 포인트는 위치다. 추천 사이트는 사람은 모아도 돈 벌기가 어렵다 — 추천만 보고 떠나면 남는 게 없다. 그런데 사람들이 추천을 보는 순간은 대개 무언가를 사기 직전이다. 그 자리에 할인 코드를 놓으면 추천이 곧 구매가 된다. 아빠의 말은 '돈을 벌어오는 게 할인 코너라서 웃음이 난다'였다."},
 "s6": {"h":"매출 100만 달러면 학교 대신 집에서",
   "p":"사이트를 보여주면서 에이미가 먼저 물었다. 얼마 벌면 학교를 그만둬도 되느냐고. 아빠는 진짜 숫자를 줬다 — 매출 100만 달러(약 14억 원)를 넘기면 학교 대신 집에서 공부해도 된다. 기한은 없고, 공부는 어느 쪽이든 계속한다.",
   "p2":"아빠는 이렇게 덧붙였다. 매출 100만 달러짜리 사업을 만들면 선생님들 월급을 다 합친 것보다 많이 벌게 될 것이라고. 그리고 '아빠가 다 해준 것 아니냐'는 질문에는, 자기가 투자하는 창업자들보다 딸에게 더 깐깐했다고 답했다. 지금은 둘이 같이 사이트를 키운다.",
   "p3":"첫 달 수익은 약 3,800달러. 목표의 0.4%다. 갈 길이 아주 멀다는 것이 화자의 정리다.",
   "prog": ["0.4%", "$3,800 / $1,000,000"]},
 "s7": {"h":"숫자를 볼 때 조심할 점",
   "p":"영국 매체 하나는 이 이야기를 '한 달에 8만 파운드를 벌었다'는 제목으로 썼다. 하지만 공식 자료의 숫자는 2,953파운드다. 연봉이 아니라 한 달 월급과 비교한 것이고, 이 숫자들은 모두 가족 쪽 보도 자료에서 나왔다.",
   "p2":"첫 달 방문이 5만 번쯤이라는 것 말고 가입자 수는 아직 공개되지 않았다. 남이 확인할 수 있는 숫자가 없으면 화제는 돼도 믿음은 얻기 어렵다 — 이 페이지도 그 기준으로 읽어야 한다.",
   "th":["확인된 것","확인되지 않은 것"],
   "tr":[["공식 발표 첫 달 수익 £2,953","가입자 수 (비공개)"],["첫 달 방문 약 5만","매체 헤드라인의 £80,000 (공식 수치 아님)"],["시작 비용 £120 · 월 운영비 £100 미만","제3자 검증 (모두 가족 보도자료)"]]},
 "s8": {"h":"오늘 해볼 세 가지",
   "p":"영상의 마무리는 실행이다. 첫째, 내가 친구에게 늘 추천하는 것 하나, 또는 이번 주에 나를 답답하게 한 일 하나를 적는다. 에이미의 출발점도 친구들과 갈 곳 찾기였다.",
   "p2":"둘째, 내가 이미 할 줄 아는 것 하나에 AI를 붙여 이번 주말에 첫 버전 한 페이지를 만든다. 완벽할 필요 없고, 누군가에게 보여줄 수만 있으면 된다. 셋째, 돈 버는 방법은 새로 발명하지 않는다. 수수료·광고·구독처럼 이미 통한 방법 중에서 내 사이트에 맞는 것을 하나 고른다.",
   "p3":"에이미는 허락을 기다리지 않았다. 먼저 만들어서 보여줬다. 시작에 필요한 건 나이도 자격도 아니라, 남에게 보여줄 수 있는 첫 버전 하나였다.",
   "th":["순서","오늘 할 일"],
   "tr":[["①","늘 추천하는 것 하나 / 이번 주 답답했던 일 하나 적기"],["②","할 줄 아는 것 + AI로 이번 주말 한 페이지"],["③","수수료 · 광고 · 구독 중 하나 고르기"]]},
 "script": {"h":"대본","p":"자동 자막을 정리한 원문(한국어)입니다. 숫자와 고유명사는 본문과 대조해 읽으세요."},
 "srcnote": "원본 영상과 대본은 티이유의 것입니다. 수치와 화면을 인용해 정리한 노트이며, 원본 mp4는 배포하지 않습니다. 권리자 요청 시 내리겠습니다.",
 "footer": ["원본 영상: 티이유", "수치는 영상 발화·화면 인용. 매출·비용은 가족 쪽 보도 자료 기준입니다."],
 "toc_title": "목차",
 "open": "대본 펼치기",
 "photo_src": "BEST OF 사이트 화면 (영상 1:00)",
 "bars_h": "첫 달 수익 vs 비용 (파운드)",
 "cost_labels": {"start": "시작 비용", "month": "월 운영비", "revenue": "첫 달 수익"},
},
"en": {
 "title": "A 14-year-old's AI-built site: £2,953 in month one",
 "desc": "How Amy Pearson, 14, built BEST OF with ChatGPT and Claude Code over one summer holiday and made £2,953 in its first month — plus what to check before believing the number.",
 "kicker": "VIDEO TEARDOWN · AI BUSINESS",
 "h1a": "A 14-year-old's site", "h1b": "made £2,953 in month one", "h1e": "using her dad's method",
 "lede": "BEST OF opened in the UK on 2 November 2026; a month later it had made £2,953 (about ₩5.3M). The maker is 14-year-old Amy Pearson, with no developer and no funding. She built it over two summer months with ChatGPT and Claude Code; it cost £120 to start and under £100 a month to run. The money came from discount-code commission — a method her father had proven 20 years earlier.",
 "meta": {"src": "Source", "pub": "Published", "sub": "Subject"},
 "subjects": "BEST OF · UK · opened 2026.11.02",
 "toc": [["s1","Verdict"],["s2","Three parts joined"],["s3","① The irritation"],["s4","② Two months, in secret"],["s5","③ Borrowed way to earn"],["s6","The $1M deal"],["s7","Reading the number"],["s8","Three things today"],["script","Transcript"]],
 "s1": {"h":"One-line verdict",
   "p":"Amy invented nothing. She turned an irritation she had lived with into a site, handed the parts she did not know to AI, and borrowed the way to earn from what her father had already proven twenty years earlier. Joined together, the three produced about a month's salary in the first month.",
   "k":[["£2,953","first-month revenue (≈₩5.3M)"],["14","maker's age"],["£120","start-up cost (≈₩220k)"],["0.4%","progress to the deal"]],
   "note":"Figures come from the video's narration and slides. Revenue and costs are as stated in the family's press material."},
 "s2": {"h":"The answer first: not invention, joining",
   "p":"The video makes three points. Her own irritation became the idea, the unfamiliar parts went to AI, and the business model was borrowed from her father's earlier company.",
   "p2":"The third is the heart of it. Instead of inventing a revenue model she took one that already worked and attached it to the spot on her own site where it fits.",
   "th":["Step","What she did","Where it came from"],
   "tr":[["① Irritation","turned scattered friend recommendations into a site","her own experience"],["② AI","design by hand, code with AI","ChatGPT · Claude Code"],["③ Money","discount-code commission","proven by her father 20 years ago"]]},
 "s3": {"h":"① It began with an irritation — friend recommendations vanish",
   "p":"Looking for somewhere to go at the weekend, every search site and every feed recommended something different, mixed with reviews that read like a bot wrote them. Amy's judgement: a friend's standing recommendation is more trustworthy than a stranger's star rating. That became BEST OF — one page per person collecting the restaurants, films, apps and things they love.",
   "p2":"Her own description is \"Pinterest, but for everything, not just photos\". There are 20 categories — gifts, fashion, travel, food — and mood tags on top: hidden gems, cosy, buy-it-for-life. Five recommendations arrive by email every morning, and you can save anything you find on someone else's page onto your own.",
   "p3":"The insight is simple: everyone has something they always recommend, but that recommendation disappears when the conversation ends. On a page it stays findable — and a page of your taste becomes a recommendation someone else can follow.",
   "fig": "The BEST OF home screen: five daily picks, categories and mood tags in one view.",
   "cap": "1:00 · the live site"},
 "s4": {"h":"② Two months, in secret — design by hand, code with AI",
   "p":"Amy turned 14 in July 2026 and spent July and August of the summer holiday building the site on her own laptop. The tools were ChatGPT and Claude Code: the design, which she already knew how to do, she did herself; the code she wrote with AI.",
   "p2":"It was cheap. Company registration and the domain came to about £120 (₩220k), and AI tools, server and mail together stayed under £100 a month. A few years ago the same build meant hiring a developer or learning to code for years — sign-up, profile page, save button, the daily email, each one months of work.",
   "p3":"She showed her father the finished thing rather than asking permission first. She wanted to see what she could actually build before showing him.",
   "th":["Item","Amount"],
   "tr":[["Company registration · domain","about £120 (≈₩220k)"],["Monthly running cost (AI, server, mail)","under £100"],["Developer · funding","0"]]},
 "s5": {"h":"③ The borrowed method — her father's site, 20 years earlier",
   "p":"Mark Pearson started the discount-code site MyVoucherCodes in 2006 at 26 with £300: collect shop discount codes, and when someone buys through your link the shop pays you a commission. Eight years later, in 2014, he sold it for up to £55M (about ₩100bn). He now runs the investment firm Pure Ventures, backing more than 230 companies — including his daughter's.",
   "p2":"BEST OF has the same corner. More than 83,000 discounts are listed, users post codes and votes lift the useful ones. Buying through a link costs the buyer nothing; the shop pays BEST OF. The £2,953 was that commission.",
   "p3":"The video's point is placement. Recommendation sites gather an audience but struggle to earn, because reading a recommendation and leaving leaves nothing behind. But people usually read a recommendation just before buying something — put the discount code at that moment and the recommendation turns into a purchase. Her father's line: \"the money comes from the discount corner, which makes me laugh.\""},
 "s6": {"h":"$1M in revenue and school moves home",
   "p":"Showing him the site, Amy asked first: how much do I have to earn to stop going to school? He gave her a real number — pass $1M in revenue (about ₩1.4bn) and she can study at home instead. No deadline, and the studying continues either way.",
   "p2":"He added that a $1M business would earn her more than all her teachers' salaries combined, and to the obvious question — didn't dad do it all? — he answered that he had been tougher on his daughter than on the founders he invests in. The two now run it together.",
   "p3":"First-month revenue was about $3,800, which is 0.4% of the target. The video's summary: a long way to go.",
   "prog": ["0.4%", "$3,800 / $1,000,000"]},
 "s7": {"h":"Reading the number carefully",
   "p":"One UK outlet headlined the story as £80,000 a month. The official figure is £2,953. It is compared with a monthly wage, not an annual salary, and every number comes from the family's own press material.",
   "p2":"Apart from roughly 50,000 first-month visits, subscriber numbers have not been published. Without a figure an outsider can check, a story can travel without becoming credible — and this page should be read on that basis.",
   "th":["Checked","Not checked"],
   "tr":[["Official first-month revenue £2,953","subscriber count (unpublished)"],["about 50,000 first-month visits","the £80,000 headline (not official)"],["£120 start · under £100/month","third-party verification (family PR)"]]},
 "s8": {"h":"Three things to do today",
   "p":"The video ends on execution. First: write down one thing you always recommend to friends, or one thing that frustrated you this week. Amy's starting point was finding somewhere to go with friends.",
   "p2":"Second: attach AI to one thing you already know how to do and build a first version this weekend — one page. It does not need to be perfect, only showable. Third: do not invent a revenue model. Pick one that already works — commission, ads, subscription — and fit it to your site.",
   "p3":"Amy did not wait for permission. She built it and showed it. What starting took was not age or credentials, but a first version someone could look at.",
   "th":["Step","Do this today"],
   "tr":[["①","name one thing you recommend, or one thing that annoyed you this week"],["②","one skill you have + AI, one page this weekend"],["③","choose commission, ads or subscription"]]},
 "script": {"h":"Transcript","p":"The auto-captions, cleaned up, in the original Korean. Check numbers and proper nouns against the body text."},
 "srcnote": "The video and script belong to 티이유 (TEU). This page quotes its numbers and screens as a note; the source mp4 is not distributed. Takedown on request.",
 "footer": ["Source video: 티이유", "Figures quoted from narration and screen; revenue and costs as stated in the family's press material."],
 "toc_title": "Contents",
 "open": "Open transcript",
 "photo_src": "The BEST OF site, as shown at 1:00",
 "bars_h": "First month's revenue vs costs (GBP)",
 "cost_labels": {"start": "start-up", "month": "monthly run", "revenue": "month one"},
},
"zh": {
 "title": "14 岁用 AI 做的网站，第一个月赚了 2,953 英镑",
 "desc": "14 岁的 Amy Pearson 用一个暑假、ChatGPT 与 Claude Code 做出 BEST OF，第一个月收入 2,953 英镑 —— 以及看这个数字时该注意什么。",
 "kicker": "视频拆解笔记 · AI 创业案例",
 "h1a": "14 岁做的网站", "h1b": "首月 2,953 英镑", "h1e": "借的是爸爸的方法",
 "lede": "BEST OF 于 2026 年 11 月 2 日在英国上线，一个月后收入 2,953 英镑（约 530 万韩元）。做网站的是 14 岁的 Amy Pearson，没有开发者也没有投资。她用暑假两个月、以 ChatGPT 和 Claude Code 建成，启动成本 120 英镑，每月运营不到 100 英镑。钱来自优惠码佣金 —— 这条路她父亲 20 年前就已经验证过。",
 "meta": {"src": "原片", "pub": "发布", "sub": "对象"},
 "subjects": "BEST OF · 英国 · 2026.11.02 上线",
 "toc": [["s1","一句话结论"],["s2","答案：把三件事连起来"],["s3","① 从一个不便开始"],["s4","② 两个月，瞒着爸爸"],["s5","③ 借来的赚钱法"],["s6","百万美元的条件"],["s7","看数字要注意"],["s8","今天可以做的三件事"],["script","脚本"]],
 "s1": {"h":"一句话结论",
   "p":"Amy 没有发明新东西。她把自己经历过的不便做成网站，把不懂的部分交给 AI，赚钱的方法则沿用父亲二十年前验证过的那一套。三件事连起来，第一个月就进来了一个月的工资。",
   "k":[["£2,953","首月收入（约 530 万韩元）"],["14 岁","作者年龄"],["£120","启动成本（约 22 万韩元）"],["0.4%","相对目标的进度"]],
   "note":"数字取自视频旁白与画面。收入与成本均按家属方面提供的材料。"},
 "s2": {"h":"答案先讲：不是发明，是连接",
   "p":"影片逐条讲三件事：自己经历的不便成了点子，不懂的部分交给 AI，赚钱的方法则来自父亲当年那家公司。",
   "p2":"第三点是这条故事的核心。她没有去发明收费方式，而是把已经有效的模式放到自己网站最合适的位置上。",
   "th":["顺序","做了什么","从哪来"],
   "tr":[["① 不便","把朋友推荐四散的问题做成网站","自己的经历"],["② AI","设计自己做，代码和 AI 一起写","ChatGPT · Claude Code"],["③ 赚钱","优惠码佣金","父亲 20 年前验证过"]]},
 "s3": {"h":"① 从一个不便开始 —— 朋友的推荐会消失",
   "p":"周末找地方去，每个搜索站、每个社交平台的推荐都不一样，还混着像机器人写的评价。Amy 的判断是：朋友的长期推荐比陌生人的星级更可信。于是有了 BEST OF —— 把自己喜欢的餐厅、电影、应用和物件收进一个页面。",
   "p2":"她的说法是「像 Pinterest，但不只是照片，而是把所有东西收在一起」。礼品、时尚、旅行、美食等 20 个分类之上，还贴着「隐藏名所」「舒服的」「用一辈子的东西」这类心情标签。每天早上用邮件推五个推荐，看到别人页面里喜欢的东西也能存到自己页面。",
   "p3":"她看准的只有一点：每个人都有总向朋友推荐的东西，但对话一结束，推荐就消失了。放到页面上就留得下来 —— 收藏自己口味的页面，对别人就是可以跟随的推荐。",
   "fig": "BEST OF 首页：每日五个推荐、分类和心情标签在同一屏里。",
   "cap": "1:00 · 真实网站"},
 "s4": {"h":"② 两个月，瞒着爸爸 —— 设计自己做，代码靠 AI",
   "p":"Amy 在 2026 年 7 月满 14 岁，7 月到 8 月整个暑假用自己的笔记本做完了这个网站。工具是 ChatGPT 与 Claude Code：原本就会的设计自己做，代码和 AI 一起写。",
   "p2":"钱也花得少。公司注册与域名约 120 英镑（22 万韩元），AI 工具、服务器、邮件加在一起每月不到 100 英镑。几年前要做同样的事，得雇开发者或学几年编程 —— 注册、个人页面、收藏按钮、每日邮件，每一项都是开发者几个月的工作。",
   "p3":"她是做完之后才给父亲看的。不是得到许可才开始，而是做出来再看。理由是想在给爸爸看之前，先看看自己到底能做出什么。",
   "th":["项目","金额"],
   "tr":[["公司注册 · 域名","约 £120（约 22 万韩元）"],["每月运营（AI·服务器·邮件）","不到 £100"],["开发者 · 投资","0"]]},
 "s5": {"h":"③ 借来的赚钱法 —— 父亲二十年前的网站",
   "p":"父亲 Mark Pearson 2006 年 26 岁时以 300 英镑做起优惠码网站 MyVoucherCodes：把商场的优惠码收集起来，有人通过链接购买，商家就付佣金。八年后，2014 年他以最高 5,500 万英镑（约 1,000 亿韩元）卖出，如今创办投资公司 Pure Ventures，投资 230 多家公司 —— 也包括女儿的网站。",
   "p2":"BEST OF 也有同样的角落。8 万 3 千多条优惠，用户上传优惠码，投票把有用的顶上来。通过链接购买的人不会多花钱，商家付给 BEST OF 佣金。第一个月的 2,953 英镑就是这笔佣金。",
   "p3":"影片强调位置。推荐类网站能聚人却难赚钱 —— 看完推荐就走，什么都不剩。但人们看推荐的时刻，往往正是买之前。把优惠码放在那一刻，推荐就变成购买。父亲的话是「钱是从优惠角落里赚来的，所以觉得好笑」。"},
 "s6": {"h":"营收一百万美元，学校换成家里",
   "p":"给父亲看网站时，Amy 先问了一句：赚多少才可以不去学校？父亲给了一个具体数字 —— 营收过 100 万美元（约 14 亿韩元），就可以在家学习。没有期限，学还是要继续。",
   "p2":"他还说，做到 100 万美元的生意，赚的会比所有老师工资加起来还多。对「是不是爸爸全帮着做」的疑问，他回答：对女儿比对所投资的创业者更严格。现在两人一起把网站做大。",
   "p3":"首月收入约 3,800 美元，是目标的 0.4%。影片的总结是：路还很长。",
   "prog": ["0.4%", "$3,800 / $1,000,000"]},
 "s7": {"h":"看数字时要注意",
   "p":"一家英国媒体用「一个月赚了 8 万英镑」做标题。但官方数字是 2,953 英镑。比较对象是一个月的工资而不是年薪，而且这些数字全部来自家属方面的新闻材料。",
   "p2":"除了首月约 5 万次访问之外，注册人数尚未公开。没有旁人能核对的数字，故事可以传播，却难以取得信任 —— 这一页也应当按这个标准来读。",
   "th":["已确认","未确认"],
   "tr":[["官方首月收入 £2,953","注册人数（未公开）"],["首月访问约 5 万","媒体标题的 £80,000（非官方）"],["启动 £120 · 月运营不到 £100","第三方验证（均为家属材料）"]]},
 "s8": {"h":"今天可以做的三件事",
   "p":"结尾落在执行上。第一，写下一件你总向朋友推荐的东西，或这一周让你不痛快的一件事。Amy 的起点也只是和朋友找地方去。",
   "p2":"第二，把 AI 接到你已经会的一件事上，这个周末做出一个页面的第一版。不需要完美，只要能让别人看。第三，不要发明赚钱方式 —— 佣金、广告、订阅里挑一个已经有效的，装到自己的网站上。",
   "p3":"Amy 没有等许可。她先做出来再展示。开始需要的不是年龄或资格，而是能让别人看一眼的第一版。",
   "th":["顺序","今天做什么"],
   "tr":[["①","写下一件总推荐的事，或这周让你烦躁的一件事"],["②","会的一件事 + AI，这个周末一页"],["③","在佣金·广告·订阅里选一个"]]},
 "script": {"h":"脚本","p":"自动字幕整理后的韩语原文。数字与专有名词请与正文对照。"},
 "srcnote": "原片与脚本归 티이유（TEU）所有。本页引用其数字与画面作为笔记，不发布原始 mp4。如权利人要求即撤下。",
 "footer": ["原片：티이유", "数字引自视频旁白与画面；收入与成本按家属方面材料。"],
 "toc_title": "目录",
 "open": "展开脚本",
 "photo_src": "BEST OF 网站画面（视频 1:00）",
 "bars_h": "首月收入与成本（英镑）",
 "cost_labels": {"start": "启动成本", "month": "月运营", "revenue": "首月收入"},
},
"ja": {
 "title": "14 歳が AI で作ったサイト、初月 2,953 ポンド",
 "desc": "14 歳の Amy Pearson が夏休み 2 か月、ChatGPT と Claude Code で作った BEST OF が初月 2,953 ポンドを稼ぐまでと、その数字を読むときの注意点。",
 "kicker": "動画解剖ノート · AI 事業の事例",
 "h1a": "14 歳が作ったサイトが", "h1b": "初月に 2,953 ポンド", "h1e": "父の方法を借りて",
 "lede": "BEST OF は 2026 年 11 月 2 日にイギリスで公開され、1 か月後に 2,953 ポンド（約 530 万ウォン）を稼いだ。作ったのは 14 歳の Amy Pearson で、開発者も資金もない。夏休みの 2 か月、ChatGPT と Claude Code で作り、開始費用は 120 ポンド、運用費は月 100 ポンド未満だった。お金は割引コードの手数料から — 父が 20 年前にすでに証明していた方法だ。",
 "meta": {"src": "原典", "pub": "公開", "sub": "対象"},
 "subjects": "BEST OF · イギリス · 2026.11.02 公開",
 "toc": [["s1","結論"],["s2","答え：3 つを繋ぐ"],["s3","① 不便から始まる"],["s4","② 2 か月、父に隠れて"],["s5","③ 借りた稼ぎ方"],["s6","100 万ドルの条件"],["s7","数字の読み方"],["s8","今日やる 3 つ"],["script","スクリプト"]],
 "s1": {"h":"一行の結論",
   "p":"Amy は何も発明していない。自分が感じた不便をサイトにし、分からない部分は AI に渡し、稼ぎ方は父が 20 年前に証明したものをそのまま借りた。3 つを繋いだら、初月に月給並みのお金が入った。",
   "k":[["£2,953","初月の売上（約 530 万ウォン）"],["14 歳","作った人の年齢"],["£120","開始費用（約 22 万ウォン）"],["0.4%","目標に対する進捗"]],
   "note":"数値は動画のナレーションと画面から。売上と費用は家族側の資料に基づく。"},
 "s2": {"h":"答えから：発明ではなく接続",
   "p":"動画は 3 点を順に示す。自分の不便がアイデアになり、分からない部分は AI に任せ、稼ぎ方は父の会社から借りた。",
   "p2":"3 点目が核心だ。収益モデルを新しく考える代わりに、すでに効いた方法を自分のサイトの一番合う場所に付けた。",
   "th":["順序","やったこと","どこから"],
   "tr":[["① 不便","友人の推薦が散らばる問題をサイトに","自分の体験"],["② AI","デザインは自分、コードは AI と","ChatGPT · Claude Code"],["③ お金","割引コードの手数料","父が 20 年前に証明"]]},
 "s3": {"h":"① 不便から始まる — 友人の推薦は会話が終わると消える",
   "p":"週末の行き先を探すと、検索サイトごと、SNS ごとに推薦が違い、bot が書いたようなレビューも混ざっていた。Amy の判断は「知らない人の星より、友人がいつも勧めるものの方が信じられる」。そこから BEST OF が生まれた — 好きな店・映画・アプリ・物を 1 ページに集めるサイトだ。",
   "p2":"本人の説明は「Pinterest のようなものだが、写真だけでなく全部を集める場所」。ギフト・ファッション・旅行・食事など 20 のカテゴリの上に、「隠れた名所」「心地よい」「一生使う物」といった気分タグが付く。毎朝おすすめ 5 件がメールで届き、他人のページで気になったものも自分のページに保存できる。",
   "p3":"狙いは 1 つ。誰にでも友人にいつも勧めるものがあるが、その推薦は会話が終われば消える。ページに置けば誰かが見つけられる — 自分の好みを集めたページが、他人には追いかけられる推薦になる。",
   "fig": "BEST OF のトップ画面。毎日のおすすめ 5 件、カテゴリ、気分タグが 1 画面に。",
   "cap": "1:00 · 実際のサイト"},
 "s4": {"h":"② 2 か月、父に隠れて — デザインは自分、コードは AI",
   "p":"Amy は 2026 年 7 月に 14 歳になり、7 月から 8 月の夏休み 2 か月、自分のノート PC でサイトを作った。使った道具は ChatGPT と Claude Code。もともと出来たデザインは自分で、コードは AI と組んだ。",
   "p2":"お金も少ない。会社登記とドメインで約 120 ポンド（22 万ウォン）、AI ツール・サーバー・メールを合わせた運用費は月 100 ポンド未満。数年前なら開発者を雇うか何年もプログラミングを学ぶ必要があった — 会員登録、マイページ、保存ボタン、毎日のメールまで、どれも開発者数か月分の仕事だった。",
   "p3":"父には作り終えてから見せた。許可を得て始めたのではなく、作って見せた。父に見せる前に、自分が本当に何を作れるか先に見たかったからだ。",
   "th":["項目","金額"],
   "tr":[["会社登記 · ドメイン","約 £120（約 22 万ウォン）"],["月の運用費（AI·サーバー·メール）","£100 未満"],["開発者 · 資金","0"]]},
 "s5": {"h":"③ 借りた稼ぎ方 — 20 年前の父のサイト",
   "p":"父 Mark Pearson は 2006 年、26 歳で 300 ポンドから割引コードサイト MyVoucherCodes を始めた。ショップの割引コードを集め、そのリンクから購入されると店が手数料を払う仕組みだ。8 年後の 2014 年に最大 5,500 万ポンド（約 1,000 億ウォン）で売却し、いまは投資会社 Pure Ventures を率いて 230 社以上に投資している。娘のサイトにも出資している。",
   "p2":"BEST OF にも同じコーナーがある。8 万 3,000 件を超える割引があり、利用者がコードを投稿し、投票で使えるものが上に来る。リンクから買っても買い手は余計に払わず、店が BEST OF に手数料を払う。初月の 2,953 ポンドがその手数料だ。",
   "p3":"動画が指摘するのは位置だ。推薦サイトは人を集めても稼ぎにくい — 推薦を見て去れば何も残らない。しかし推薦を読む瞬間は、たいてい何かを買う直前だ。そこに割引コードを置けば推薦が購買になる。父の言葉は「儲けが割引コーナーから来るので笑ってしまう」。"},
 "s6": {"h":"売上 100 万ドルで学校の代わりに家で",
   "p":"サイトを見せながら、Amy が先に聞いた。いくら稼げば学校をやめていいのか。父は実際の数字を出した — 売上 100 万ドル（約 14 億ウォン）を超えたら、学校の代わりに家で学んでよい。期限はなく、勉強はどちらでも続ける。",
   "p2":"100 万ドルの事業なら先生の給料を全部合わせたより稼げる、とも言った。「父が全部やったのでは」という問いには、自分が出資する創業者より娘に厳しくしたと答えた。いまは二人でサイトを育てている。",
   "p3":"初月の売上は約 3,800 ドルで、目標の 0.4%。先はとても長い、というのが動画の整理だ。",
   "prog": ["0.4%", "$3,800 / $1,000,000"]},
 "s7": {"h":"数字の読み方",
   "p":"ある英メディアは「1 か月に 8 万ポンド稼いだ」という見出しで報じた。しかし公式の数字は 2,953 ポンド。年収ではなく 1 か月の給料と比べたもので、数字はすべて家族側の発表資料から出ている。",
   "p2":"初月の訪問が約 5 万回という以外、登録者数は公開されていない。第三者が確かめられる数字がなければ、話題にはなっても信頼は得にくい — このページもその基準で読むべきだ。",
   "th":["確認できたこと","確認できていないこと"],
   "tr":[["公式の初月売上 £2,953","登録者数（非公開）"],["初月の訪問 約 5 万","見出しの £80,000（非公式）"],["開始 £120 · 月の運用 £100 未満","第三者の検証（家族の発表資料）"]]},
 "s8": {"h":"今日やる 3 つ",
   "p":"結びは実行だ。1 つ目、友人にいつも勧めているもの 1 つ、または今週自分を苛立たせたこと 1 つを書く。Amy の出発点も友人との行き先探しだった。",
   "p2":"2 つ目、すでに出来ること 1 つに AI を足して、この週末に 1 ページの初版を作る。完璧である必要はなく、誰かに見せられればいい。3 つ目、稼ぎ方を新しく発明しない。手数料・広告・購読のうち、すでに効いているものを 1 つ選ぶ。",
   "p3":"Amy は許可を待たなかった。先に作って見せた。開始に必要だったのは年齢でも資格でもなく、人に見せられる初版 1 つだった。",
   "th":["順序","今日やること"],
   "tr":[["①","いつも勧めるもの 1 つ／今週苛立ったこと 1 つを書く"],["②","出来ること + AI で週末に 1 ページ"],["③","手数料・広告・購読から 1 つ選ぶ"]]},
 "script": {"h":"スクリプト","p":"自動字幕を整えた韓国語の原文。数値と固有名詞は本文と照合して読んでほしい。"},
 "srcnote": "原典とスクリプトは 티이유（TEU）のもの。本ページは数値と画面を引用したノートで、元の mp4 は配布しない。権利者の申し出があれば取り下げる。",
 "footer": ["原典: 티이유", "数値は動画のナレーションと画面から。売上と費用は家族側の資料に基づく。"],
 "toc_title": "目次",
 "open": "スクリプトを開く",
 "photo_src": "BEST OF のサイト画面（動画 1:00）",
 "bars_h": "初月の売上と費用（ポンド）",
 "cost_labels": {"start": "開始費用", "month": "月の運用", "revenue": "初月の売上"},
},
}

SECTIONS = ["s1", "s2", "s3", "s4", "s5", "s6", "s7", "s8"]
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
    w.append(f'<html lang="{lang}">')
    w.append('<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">')
    w.append(f'<title>{esc(t["title"])}</title>')
    w.append(f'<meta name="description" content="{esc(t["desc"])}">')
    w.append('<meta name="theme-color" content="#f4f2ee" media="(prefers-color-scheme: light)">')
    w.append('<meta name="theme-color" content="#12110f" media="(prefers-color-scheme: dark)">')
    w.append("<script>(function(){try{var s=localStorage.getItem('theme');"
             "if(s==='light'||s==='dark')document.documentElement.dataset.theme=s;}catch(e){}})();</script>")
    w.append(f'<link rel="stylesheet" href="{pre}styles.css">')
    for lg in ("ko", "en", "zh", "ja"):
        href = f"https://dogebi.github.io/bestof-note/{'' if lg == 'ko' else lg + '/'}"
        w.append(f'<link rel="alternate" hreflang="{lg}" href="{href}">')
    w.append('<link rel="alternate" hreflang="x-default" href="https://dogebi.github.io/bestof-note/">')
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
    w.append(f'<dt>{esc(t["meta"]["src"])}</dt><dd>{CHANNEL}<br>「BEST OF」</dd>')
    w.append(f'<dt>{esc(t["meta"]["pub"])}</dt><dd>2026.12.11 · 06:12</dd>')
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
        if key == "s3":
            w.append('<figure class="photo"><img src="' + pre + 'assets/img/bestof-site.jpg"'
                     f' alt="{esc(s["fig"])}" width="1470" height="930">'
                     f'<figcaption><b>{esc(s["cap"])}</b> {esc(t["photo_src"])}</figcaption></figure>')
        if key == "s4":
            w.append('<div class="costs"><h3>' + esc(t["bars_h"]) + '</h3><div class="bars">')
            for name, val, mine in COST:
                pct = val / 2953 * 100
                cls = "bar-row accent" if name == "revenue" else "bar-row"
                w.append(f'<div class="{cls}"><span class="label">{esc(t["cost_labels"][name])}</span>'
                         f'<span class="bar-track"><span class="bar-fill" style="width:{pct:.1f}%"></span></span>'
                         f'<span class="val">£{val:,}</span></div>')
            w.append('</div></div>')
        if "tr" in s:
            w.append(table(s["tr"], s["th"]))
        if "fig" in s and key != "s3":
            w.append(f'<figure><img src="{pre}assets/img/bestof-site.jpg" alt="{esc(s["fig"])}">'
                     f'<figcaption><b>{esc(s["cap"])}</b> {esc(s["fig"])}</figcaption></figure>')
        if "p2" in s:
            w.append(f'<p>{esc(s["p2"])}</p>')
        if "p3" in s:
            w.append(f'<p>{esc(s["p3"])}</p>')
        if "prog" in s:
            w.append('<div class="prog"><div class="prog-bar"><span style="width:0.4%"></span></div>'
                     f'<p class="prog-cap">{esc(s["prog"][0])} · {esc(s["prog"][1])}</p></div>')
        w.append('</section>')

    s = t["script"]
    w.append(f'<section id="script"><h2><span class="num">09</span>{esc(s["h"])}</h2><p>{esc(s["p"])}</p>'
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
        if n >= 280 and t.endswith((".", "?", "!")):
            paras.append(" ".join(x for x in cur if x))
            cur, n = [], 0
    if cur:
        paras.append(" ".join(x for x in cur if x))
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
