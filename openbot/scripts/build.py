# -*- coding: utf-8 -*-
"""Build the 4-locale openbot teardown site. All visuals are inline SVG."""
import html, json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
SITE = HERE.parent
sys.path.insert(0, str(HERE))
from texts import T, CHAPTERS, CHAPTER_TIMES, CMP  # noqa: E402

ESC = html.escape
OWNER = "dogebi"
SLUG = "openbot"

S = {
"ko": dict(
    months=["1","2","3","4","5","6","7","8","9","10","11","12"],
    year="$360/yr", permonth="$30", xp="X Premium",
    card_grok="Grok Bot", card_grok_t="Introducing Team Bots, shared AI teammates that learn as your team works with them.",
    card_grok_l="Sep 28, 2026 · 42.5M views", card_ob="OpenBot", card_ob_t="The whole crew, under one roof.",
    card_ob_l="Nov 7, 2026 · 18.2K views",
    laptop="내 컴퓨터", laptop_note="끄면 팀도 멈춤 · 개인 파일", vps="VPS", vps_note="24시간 · 독립 환경",
    warn_h="경고 (OpenBot GitHub)", warn_b1="에이전트는 danger-full-access와 approvalPolicy: never로 동작합니다.",
    warn_b2="파일을 읽고 수정하고, 명령을 실행하고, 네트워크를 쓰고,",
    warn_b3="내장 브라우저를 승인 없이 제어할 수 있습니다.",
    warn_b4="신뢰하는 에이전트와 작업만 돌리세요.",
    cart_h="장바구니 · KVM 2 상품", cart_term="12개월", cart_list="합계 ₩167,173", cart_coupon="쿠폰 JAYCHOI 10%",
    cart_price="$8.99 / month",
    term_h="Web Terminal — Ubuntu 24.04.4 LTS",
    term_lines=["mkdir -p ~/openbot && cd ~/openbot",
                "curl -fsSLO .../openbot-hub/openbot/main/docker/compose.yaml",
                "curl -fsSLO .../openbot-hub/openbot/main/docker/seccomp.json",
                "docker compose up -d",
                "docker compose exec openbot openbot login"],
    term_out1="✔ Network openbot_default", term_out2="✔ Volume openbot_openbot-data", term_out3="✔ Container openbot-1",
    term_state="Started", term_up="[+] up 3/3",
    flow_laptop="노트북은 꺼져 있어도", flow_vps="서버에서 팀이 작업", flow_phone="결과는 폰으로",
    models_h="모델 · 에이전트 만들기", models_free="무료",
    models=["Big Pickle","DeepSeek V4.1 Flash 1214","Hy4 Flash Free","Nemotron 3.5 Lightning Free","Nemotron 3.5 Super VL Free","MMo-V2.6-Flash Free","SubQ Svant 1.4 Free","Muse Ember 1.1 Free"],
    team_head="Head", team_head_sub="Gemini Neon · 팀장", team_runner="Runner", team_runner_sub="DeepSeek V4.1 Flash Free",
    team_req="오사카 2박 3일 일정 짜줘", team_deleg="Runner에게 여행 계획을 물어봐", team_out="완성된 일정표",
    mob_h="모바일 연결", mob_sub="아직 휴대폰이 없어요", mob_btn="+ 휴대폰 추가",
    phone_slogan="어디서나 내 에이전트와 함께.", phone_qr="QR 코드 스캔", phone_ios="iPhone에 설치",
    phone_msg="둘째 날 일정을 좀 더 여유 있게 바꿔줘", phone_head="Head",
    cost_r="Runner", cost_r_sub="DeepSeek V4.1 Flash Free", cost_h="Head", cost_h_sub="Gemini Neon",
    cost_question="+$?", zero="$0",
    cost_q_note="FREE MODEL + EXISTING SUBSCRIPTION",
),
"en": dict(
    months=["J","F","M","A","M","J","J","A","S","O","N","D"],
    year="$360/yr", permonth="$30", xp="X Premium",
    card_grok="Grok Bot", card_grok_t="Introducing Team Bots, shared AI teammates that learn as your team works with them.",
    card_grok_l="Sep 28, 2026 · 42.5M views", card_ob="OpenBot", card_ob_t="The whole crew, under one roof.",
    card_ob_l="Nov 7, 2026 · 18.2K views",
    laptop="My computer", laptop_note="team stops when it sleeps · personal files", vps="VPS", vps_note="24/7 · isolated",
    warn_h="Warning (OpenBot GitHub)", warn_b1="Agents run with danger-full-access and approvalPolicy: never.",
    warn_b2="They can read and modify files, run commands, use the network,",
    warn_b3="and control the embedded browser without per-action confirmations.",
    warn_b4="Run only agents and tasks you trust.",
    cart_h="Cart · KVM 2", cart_term="12 months", cart_list="Total ₩167,173", cart_coupon="coupon JAYCHOI 10%",
    cart_price="$8.99 / month",
    term_h="Web Terminal — Ubuntu 24.04.4 LTS",
    term_lines=["mkdir -p ~/openbot && cd ~/openbot",
                "curl -fsSLO .../openbot-hub/openbot/main/docker/compose.yaml",
                "curl -fsSLO .../openbot-hub/openbot/main/docker/seccomp.json",
                "docker compose up -d",
                "docker compose exec openbot openbot login"],
    term_out1="✔ Network openbot_default", term_out2="✔ Volume openbot_openbot-data", term_out3="✔ Container openbot-1",
    term_state="Started", term_up="[+] up 3/3",
    flow_laptop="even with the laptop shut", flow_vps="the team works on the server", flow_phone="read it on the phone",
    models_h="Create agent", models_free="Free",
    models=["Big Pickle","DeepSeek V4.1 Flash 1214","Hy4 Flash Free","Nemotron 3.5 Lightning Free","Nemotron 3.5 Super VL Free","MMo-V2.6-Flash Free","SubQ Svant 1.4 Free","Muse Ember 1.1 Free"],
    team_head="Head", team_head_sub="Gemini Neon · lead", team_runner="Runner", team_runner_sub="DeepSeek V4.1 Flash Free",
    team_req="Plan an Osaka 2-night, 3-day trip", team_deleg="Ask Runner for the travel plan", team_out="finished itinerary",
    mob_h="Mobile Connection", mob_sub="No phone yet", mob_btn="+ Add a phone",
    phone_slogan="Your agents, wherever you are.", phone_qr="Scan QR code", phone_ios="Install on iPhone",
    phone_msg="Make day two a bit more relaxed", phone_head="Head",
    cost_r="Runner", cost_r_sub="DeepSeek V4.1 Flash Free", cost_h="Head", cost_h_sub="Gemini Neon",
    cost_question="+$?", zero="$0",
    cost_q_note="FREE MODEL + EXISTING SUBSCRIPTION",
),
"zh": dict(
    months=["1","2","3","4","5","6","7","8","9","10","11","12"],
    year="$360/yr", permonth="$30", xp="X Premium",
    card_grok="Grok Bot", card_grok_t="Introducing Team Bots, shared AI teammates that learn as your team works with them.",
    card_grok_l="2026-09-28 · 4250万次观看", card_ob="OpenBot", card_ob_t="The whole crew, under one roof.",
    card_ob_l="2026-11-07 · 1.82万次观看",
    laptop="我的电脑", laptop_note="关机团队就停 · 个人文件", vps="VPS", vps_note="24 小时 · 独立环境",
    warn_h="警告（OpenBot GitHub）", warn_b1="智能体以 danger-full-access 和 approvalPolicy: never 运行。",
    warn_b2="可读写文件、执行命令、使用网络，",
    warn_b3="并可在无需逐项确认的情况下控制内嵌浏览器。",
    warn_b4="只运行你信任的智能体和任务。",
    cart_h="购物车 · KVM 2", cart_term="12 个月", cart_list="合计 ₩167,173", cart_coupon="优惠码 JAYCHOI 10%",
    cart_price="$8.99 / month",
    term_h="Web Terminal — Ubuntu 24.04.4 LTS",
    term_lines=["mkdir -p ~/openbot && cd ~/openbot",
                "curl -fsSLO .../openbot-hub/openbot/main/docker/compose.yaml",
                "curl -fsSLO .../openbot-hub/openbot/main/docker/seccomp.json",
                "docker compose up -d",
                "docker compose exec openbot openbot login"],
    term_out1="✔ Network openbot_default", term_out2="✔ Volume openbot_openbot-data", term_out3="✔ Container openbot-1",
    term_state="Started", term_up="[+] up 3/3",
    flow_laptop="笔记本关着", flow_vps="服务器上的团队在干活", flow_phone="结果在手机上看",
    models_h="创建智能体", models_free="免费",
    models=["Big Pickle","DeepSeek V4.1 Flash 1214","Hy4 Flash Free","Nemotron 3.5 Lightning Free","Nemotron 3.5 Super VL Free","MMo-V2.6-Flash Free","SubQ Svant 1.4 Free","Muse Ember 1.1 Free"],
    team_head="Head", team_head_sub="Gemini Neon · 组长", team_runner="Runner", team_runner_sub="DeepSeek V4.1 Flash Free",
    team_req="规划大阪两天三夜行程", team_deleg="向 Runner 询问旅行计划", team_out="完整行程表",
    mob_h="移动连接", mob_sub="还没有手机", mob_btn="+ 添加手机",
    phone_slogan="随时随地，和我的智能体在一起。", phone_qr="扫描二维码", phone_ios="安装到 iPhone",
    phone_msg="把第二天的行程改宽松些", phone_head="Head",
    cost_r="Runner", cost_r_sub="DeepSeek V4.1 Flash Free", cost_h="Head", cost_h_sub="Gemini Neon",
    cost_question="+$?", zero="$0",
    cost_q_note="FREE MODEL + EXISTING SUBSCRIPTION",
),
"ja": dict(
    months=["1","2","3","4","5","6","7","8","9","10","11","12"],
    year="$360/yr", permonth="$30", xp="X Premium",
    card_grok="Grok Bot", card_grok_t="Introducing Team Bots, shared AI teammates that learn as your team works with them.",
    card_grok_l="2026-09-28 · 4250万回視聴", card_ob="OpenBot", card_ob_t="The whole crew, under one roof.",
    card_ob_l="2026-11-07 · 1.82万回視聴",
    laptop="自分のPC", laptop_note="電源を切るとチームも止まる · 個人ファイル", vps="VPS", vps_note="24時間 · 独立した環境",
    warn_h="警告（OpenBot GitHub）", warn_b1="エージェントは danger-full-access と approvalPolicy: never で動きます。",
    warn_b2="ファイルの読み書き、コマンド実行、ネットワーク利用、",
    warn_b3="内蔵ブラウザの操作を承認なしで行えます。",
    warn_b4="信頼するエージェントと作業だけを動かしてください。",
    cart_h="カート · KVM 2", cart_term="12か月", cart_list="合計 ₩167,173", cart_coupon="クーポン JAYCHOI 10%",
    cart_price="$8.99 / month",
    term_h="Web Terminal — Ubuntu 24.04.4 LTS",
    term_lines=["mkdir -p ~/openbot && cd ~/openbot",
                "curl -fsSLO .../openbot-hub/openbot/main/docker/compose.yaml",
                "curl -fsSLO .../openbot-hub/openbot/main/docker/seccomp.json",
                "docker compose up -d",
                "docker compose exec openbot openbot login"],
    term_out1="✔ Network openbot_default", term_out2="✔ Volume openbot_openbot-data", term_out3="✔ Container openbot-1",
    term_state="Started", term_up="[+] up 3/3",
    flow_laptop="ノートPCの電源が切れていても", flow_vps="サーバーでチームが作業", flow_phone="結果はスマホで",
    models_h="エージェントを作成", models_free="無料",
    models=["Big Pickle","DeepSeek V4.1 Flash 1214","Hy4 Flash Free","Nemotron 3.5 Lightning Free","Nemotron 3.5 Super VL Free","MMo-V2.6-Flash Free","SubQ Svant 1.4 Free","Muse Ember 1.1 Free"],
    team_head="Head", team_head_sub="Gemini Neon · リーダー", team_runner="Runner", team_runner_sub="DeepSeek V4.1 Flash Free",
    team_req="大阪2泊3日の日程を組んで", team_deleg="Runnerに旅行計画を聞いて", team_out="完成した日程表",
    mob_h="モバイル接続", mob_sub="まだスマホがありません", mob_btn="+ スマホを追加",
    phone_slogan="どこにいても、自分のエージェントと。", phone_qr="QRコードをスキャン", phone_ios="iPhoneにインストール",
    phone_msg="2日目はもう少しゆっくりに変えて", phone_head="Head",
    cost_r="Runner", cost_r_sub="DeepSeek V4.1 Flash Free", cost_h="Head", cost_h_sub="Gemini Neon",
    cost_question="+$?", zero="$0",
    cost_q_note="FREE MODEL + EXISTING SUBSCRIPTION",
),
}

FONT = 'font-family="system-ui, \'Noto Sans KR\', \'Noto Sans CJK JP\', \'Noto Sans CJK SC\', sans-serif"'
MONO = 'font-family="ui-monospace, Consolas, Menlo, monospace"'


def T_(x):
    return ESC(str(x))


def svg_open(w, h, aria):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{T_(aria)}" '
            f'xmlns="http://www.w3.org/2000/svg" {FONT}>')


def months_svg(lg):
    L = S[lg]
    g = [svg_open(960, 300, L["year"])]
    g.append(f'<text x="480" y="64" text-anchor="middle" font-size="44" font-weight="700" fill="var(--ink)">{L["year"]}</text>')
    g.append(f'<text x="480" y="94" text-anchor="middle" font-size="14" fill="var(--ink-3)">12 × $30 · X Premium</text>')
    for i in range(12):
        x = 30 + i * 76
        hi = i == 11
        g.append(f'<rect x="{x}" y="132" width="68" height="112" rx="8" fill="var(--card)" stroke="{"var(--accent)" if hi else "var(--rule)"}" stroke-width="2"/>')
        g.append(f'<text x="{x+34}" y="160" text-anchor="middle" font-size="12" fill="var(--ink-3)">{T_(L["months"][i])}</text>')
        g.append(f'<text x="{x+34}" y="192" text-anchor="middle" font-size="19" font-weight="700" fill="var(--ink)">{T_(L["permonth"])}</text>')
        g.append(f'<text x="{x+34}" y="219" text-anchor="middle" font-size="10" fill="var(--ink-3)">X Premium</text>')
    g.append("</svg>")
    return "".join(g)


def posts_svg(lg):
    L = S[lg]
    g = [svg_open(960, 330, L["card_grok"] + " / " + L["card_ob"])]
    for i, (name, txt, meta) in enumerate([(L["card_grok"], L["card_grok_t"], L["card_grok_l"]), (L["card_ob"], L["card_ob_t"], L["card_ob_l"])]):
        x = 30 + i * 460
        g.append(f'<rect x="{x}" y="20" width="440" height="290" rx="14" fill="var(--card)" stroke="var(--rule)" stroke-width="2"/>')
        g.append(f'<circle cx="{x+34}" cy="56" r="14" fill="var(--paper-2)" stroke="var(--rule)"/>')
        g.append(f'<text x="{x+60}" y="62" font-size="17" font-weight="700" fill="var(--ink)">{T_(name)}</text>')
        words = txt.split(" ")
        lines = [""]
        for w in words:
            if len(lines[-1]) + len(w) + 1 > 44:
                lines.append(w)
            else:
                lines[-1] = (lines[-1] + " " + w).strip()
        for j, ln in enumerate(lines[:4]):
            g.append(f'<text x="{x+26}" y="{112 + j*30}" font-size="15" fill="var(--ink-2)">{T_(ln)}</text>')
        g.append(f'<text x="{x+26}" y="{290}" font-size="12" fill="var(--ink-3)">{T_(meta)}</text>')
    g.append("</svg>")
    return "".join(g)


def localvps_svg(lg):
    L = S[lg]
    g = [svg_open(960, 330, "local vs VPS")]
    # laptop
    g.append('<rect x="60" y="70" width="330" height="180" rx="12" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="2"/>')
    g.append('<rect x="80" y="90" width="290" height="140" rx="6" fill="var(--card)" stroke="var(--rule)"/>')
    g.append('<line x1="120" y1="120" x2="330" y2="200" stroke="var(--accent-2)" stroke-width="4" opacity=".6"/>')
    g.append(f'<text x="225" y="130" text-anchor="middle" font-size="16" font-weight="700" fill="var(--ink)">{T_(L["laptop"])}</text>')
    for l in L["laptop_note"].split(" · "):
        pass
    g.append(f'<text x="225" y="296" text-anchor="middle" font-size="13" fill="var(--ink-3)">{T_(L["laptop_note"])}</text>')
    # VPS rack
    g.append('<rect x="580" y="40" width="230" height="230" rx="14" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="2"/>')
    for i in range(4):
        y = 70 + i * 48
        g.append(f'<rect x="602" y="{y}" width="186" height="34" rx="6" fill="var(--card)" stroke="var(--rule)"/>')
        g.append(f'<circle cx="624" cy="{y+17}" r="4" fill="var(--accent)"/>')
        g.append(f'<rect x="646" y="{y+13}" width="70" height="6" rx="3" fill="var(--rule)"/>')
    g.append(f'<text x="695" y="296" text-anchor="middle" font-size="16" font-weight="700" fill="var(--accent)">{T_(L["vps"])}</text>')
    g.append(f'<text x="695" y="318" text-anchor="middle" font-size="13" fill="var(--ink-3)">{T_(L["vps_note"])}</text>')
    g.append("</svg>")
    return "".join(g)


def warn_svg(lg):
    L = S[lg]
    g = [svg_open(960, 240, L["warn_h"])]
    g.append('<rect x="30" y="20" width="900" height="200" rx="14" fill="var(--card)" stroke="var(--accent-2)" stroke-width="2"/>')
    g.append(f'<path d="M70 92 L92 54 L114 92 Z" fill="none" stroke="var(--accent-2)" stroke-width="3"/>')
    g.append(f'<text x="92" y="86" text-anchor="middle" font-size="18" font-weight="700" fill="var(--accent-2)">!</text>')
    g.append(f'<text x="134" y="70" font-size="16" font-weight="700" fill="var(--ink)">{T_(L["warn_h"])}</text>')
    for i, k in enumerate(["warn_b1", "warn_b2", "warn_b3", "warn_b4"]):
        g.append(f'<text x="70" y="{112 + i*28}" font-size="14" fill="var(--ink-2)">{T_(L[k])}</text>')
    g.append("</svg>")
    return "".join(g)


def cart_svg(lg):
    L = S[lg]
    g = [svg_open(960, 360, L["cart_h"])]
    g.append('<rect x="60" y="20" width="840" height="320" rx="14" fill="var(--card)" stroke="var(--rule)" stroke-width="2"/>')
    g.append(f'<text x="90" y="62" font-size="17" font-weight="700" fill="var(--ink)">{T_(L["cart_h"])}</text>')
    g.append('<line x1="90" y1="78" x2="870" y2="78" stroke="var(--rule)"/>')
    g.append('<rect x="90" y="98" width="360" height="86" rx="10" fill="var(--paper-2)" stroke="var(--rule)"/>')
    g.append(f'<text x="112" y="132" font-size="16" font-weight="700" fill="var(--ink)">KVM 2</text>')
    g.append(f'<text x="112" y="158" font-size="13" fill="var(--ink-3)">{T_(L["cart_term"])} · Docker · Ubuntu 24.04</text>')
    g.append('<rect x="520" y="98" width="250" height="86" rx="10" fill="var(--card)" stroke="var(--accent)" stroke-width="2"/>')
    g.append(f'<text x="645" y="136" text-anchor="middle" font-size="26" font-weight="700" fill="var(--accent)">{T_(L["cart_price"])}</text>')
    g.append(f'<text x="645" y="162" text-anchor="middle" font-size="12" fill="var(--ink-3)">KVM 2</text>')
    # coupon row
    g.append('<rect x="90" y="206" width="780" height="60" rx="10" fill="var(--paper-2)" stroke="var(--rule)"/>')
    g.append(f'<text x="112" y="242" font-size="14" fill="var(--ink-2)">{T_(L["cart_coupon"])}</text>')
    g.append(f'<rect x="560" y="220" width="130" height="32" rx="6" fill="var(--card)" stroke="var(--accent)" stroke-width="2"/>')
    g.append(f'<text x="625" y="242" text-anchor="middle" font-size="14" font-weight="700" fill="var(--accent)">JAYCHOI</text>')
    g.append(f'<text x="850" y="243" text-anchor="end" font-size="15" font-weight="700" fill="var(--ink)">−10%</text>')
    g.append(f'<text x="112" y="304" font-size="14" fill="var(--ink-3)">{T_(L["cart_list"])}</text>')
    g.append("</svg>")
    return "".join(g)


def terminal_svg(lg):
    L = S[lg]
    g = [svg_open(960, 380, L["term_h"])]
    g.append('<rect x="30" y="20" width="900" height="340" rx="12" fill="var(--card)" stroke="var(--rule)" stroke-width="2"/>')
    g.append('<rect x="30" y="20" width="900" height="38" rx="12" fill="var(--paper-2)"/>')
    for i, c in enumerate(["var(--accent-2)", "var(--rule)", "var(--accent)"]):
        g.append(f'<circle cx="{56 + i*18}" cy="40" r="5" fill="{c}"/>')
    g.append(f'<text x="480" y="45" text-anchor="middle" font-size="13" fill="var(--ink-3)">{T_(L["term_h"])}</text>')
    y = 92
    g.append(f'<text x="56" y="{y}" font-size="13" {MONO} fill="var(--ink-3)">root@vps:~#</text>')
    for i, ln in enumerate(L["term_lines"]):
        g.append(f'<text x="56" y="{y + i*30}" font-size="12.5" {MONO} fill="var(--ink-2)">{T_(ln)}</text>')
    y2 = y + 5 * 30 + 14
    g.append(f'<text x="56" y="{y2}" font-size="12.5" {MONO} fill="var(--accent)">{T_(L["term_up"])}</text>')
    for i, k in enumerate(["term_out1", "term_out2", "term_out3"]):
        g.append(f'<text x="56" y="{y2 + 26 + i*24}" font-size="12.5" {MONO} fill="var(--ink-2)">{T_(L[k])}</text>')
        g.append(f'<text x="470" y="{y2 + 26 + i*24}" font-size="12.5" {MONO} fill="var(--accent)">{T_(L["term_state"])}</text>')
    g.append("</svg>")
    return "".join(g)


def flow_svg(lg):
    L = S[lg]
    g = [svg_open(960, 320, L["flow_vps"])]
    # laptop (closed look)
    g.append('<rect x="40" y="190" width="250" height="22" rx="6" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="2"/>')
    g.append('<rect x="70" y="186" width="190" height="8" rx="3" fill="var(--rule)"/>')
    g.append(f'<text x="165" y="252" text-anchor="middle" font-size="14" fill="var(--ink-3)">{T_(L["flow_laptop"])}</text>')
    # vps center
    g.append('<rect x="350" y="90" width="260" height="180" rx="14" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="2"/>')
    for i in range(3):
        y = 124 + i * 46
        g.append(f'<rect x="372" y="{y}" width="216" height="32" rx="6" fill="var(--card)" stroke="var(--rule)"/>')
        g.append(f'<circle cx="394" cy="{y+16}" r="4" fill="var(--accent)"/>')
    g.append('<rect x="394" y="60" width="52" height="44" rx="12" fill="var(--accent)" opacity=".8"/>')
    g.append('<rect x="472" y="60" width="52" height="44" rx="12" fill="var(--accent-2)" opacity=".7"/>')
    g.append(f'<text x="480" y="308" text-anchor="middle" font-size="15" font-weight="700" fill="var(--accent)">{T_(L["flow_vps"])}</text>')
    # phone right
    g.append('<rect x="720" y="60" width="170" height="230" rx="24" fill="var(--card)" stroke="var(--rule)" stroke-width="2"/>')
    g.append('<rect x="736" y="80" width="138" height="190" rx="14" fill="var(--paper-2)"/>')
    g.append('<rect x="752" y="102" width="106" height="44" rx="8" fill="var(--card)" stroke="var(--rule)"/>')
    g.append(f'<text x="805" y="129" text-anchor="middle" font-size="10" fill="var(--ink-2)">{T_(L["phone_head"])}</text>')
    g.append(f'<text x="805" y="266" text-anchor="middle" font-size="13" fill="var(--ink-3)">{T_(L["flow_phone"])}</text>')
    # connectors
    g.append('<line x1="290" y1="190" x2="350" y2="180" stroke="var(--rule)" stroke-width="2" stroke-dasharray="5 5"/>')
    g.append('<line x1="610" y1="180" x2="720" y2="180" stroke="var(--rule)" stroke-width="2" stroke-dasharray="5 5"/>')
    g.append("</svg>")
    return "".join(g)


def models_svg(lg):
    L = S[lg]
    g = [svg_open(960, 420, L["models_h"])]
    g.append('<rect x="60" y="20" width="840" height="380" rx="14" fill="var(--card)" stroke="var(--rule)" stroke-width="2"/>')
    g.append(f'<text x="92" y="62" font-size="17" font-weight="700" fill="var(--ink)">{T_(L["models_h"])}</text>')
    g.append('<rect x="92" y="78" width="360" height="30" rx="15" fill="var(--paper-2)" stroke="var(--rule)"/>')
    g.append(f'<text x="120" y="98" font-size="12" fill="var(--ink-3)">DeepSeek V4.1 Flash 1214</text>')
    for i, m in enumerate(L["models"]):
        y = 140 + i * 32
        sel = i == 1
        if sel:
            g.append(f'<rect x="92" y="{y-20}" width="776" height="28" rx="6" fill="var(--paper-2)" stroke="var(--accent)"/>')
        g.append(f'<circle cx="110" cy="{y-6}" r="6" fill="{"var(--accent)" if sel else "var(--rule)"}"/>')
        if sel:
            g.append(f'<path d="M106 {y-6} l3 3 l6 -6" fill="none" stroke="var(--paper)" stroke-width="2"/>')
        g.append(f'<text x="130" y="{y}" font-size="13.5" fill="var(--ink-2)">{T_(m)}</text>')
        g.append(f'<text x="860" y="{y}" text-anchor="end" font-size="11" fill="var(--ink-3)">{T_(L["models_free"])}</text>')
    g.append("</svg>")
    return "".join(g)


def team_svg(lg):
    L = S[lg]
    g = [svg_open(960, 340, L["team_head"] + " → " + L["team_runner"])]
    # head card
    g.append('<rect x="40" y="50" width="380" height="120" rx="14" fill="var(--card)" stroke="var(--rule)" stroke-width="2"/>')
    g.append('<circle cx="94" cy="110" r="28" fill="var(--accent)" opacity=".85"/>')
    g.append(f'<text x="142" y="100" font-size="20" font-weight="700" fill="var(--ink)">{T_(L["team_head"])}</text>')
    g.append(f'<text x="142" y="128" font-size="13" fill="var(--ink-3)">{T_(L["team_head_sub"])}</text>')
    ### runner card
    g.append('<rect x="540" y="50" width="380" height="120" rx="14" fill="var(--card)" stroke="var(--rule)" stroke-width="2"/>')
    g.append('<circle cx="594" cy="110" r="28" fill="var(--accent-2)" opacity=".75"/>')
    g.append(f'<text x="642" y="100" font-size="20" font-weight="700" fill="var(--ink)">{T_(L["team_runner"])}</text>')
    g.append(f'<text x="642" y="128" font-size="13" fill="var(--ink-3)">{T_(L["team_runner_sub"])}</text>')
    # arrows
    g.append('<line x1="420" y1="110" x2="540" y2="110" stroke="var(--accent)" stroke-width="3"/>')
    g.append('<polygon points="540,102 556,110 540,118" fill="var(--accent)"/>')
    g.append(f'<text x="480" y="92" text-anchor="middle" font-size="11.5" fill="var(--accent)">{T_(L["team_deleg"])}</text>')
    g.append('<line x1="540" y1="140" x2="420" y2="140" stroke="var(--accent-2)" stroke-width="3"/>')
    g.append('<polygon points="420,132 404,140 420,148" fill="var(--accent-2)"/>')
    g.append(f'<text x="480" y="170" text-anchor="middle" font-size="11.5" fill="var(--accent-2)">{T_(L["team_out"])}</text>')
    # message
    g.append('<rect x="40" y="212" width="440" height="56" rx="28" fill="var(--paper-2)" stroke="var(--rule)"/>')
    g.append(f'<text x="260" y="246" text-anchor="middle" font-size="15" fill="var(--ink-2)">{T_(L["team_req"])}</text>')
    g.append('<rect x="500" y="212" width="420" height="56" rx="28" fill="var(--card)" stroke="var(--accent)"/>')
    g.append(f'<text x="710" y="246" text-anchor="middle" font-size="15" font-weight="650" fill="var(--accent)">{T_(L["team_out"])}</text>')
    g.append("</svg>")
    return "".join(g)


def mobile_svg(lg):
    L = S[lg]
    g = [svg_open(960, 400, L["mob_h"])]
    # desktop dialog
    g.append('<rect x="40" y="20" width="560" height="360" rx="14" fill="var(--card)" stroke="var(--rule)" stroke-width="2"/>')
    g.append(f'<text x="70" y="62" font-size="17" font-weight="700" fill="var(--ink)">{T_(L["mob_h"])}</text>')
    g.append('<rect x="70" y="86" width="500" height="120" rx="10" fill="var(--paper-2)" stroke="var(--rule)"/>')
    QS = 7
    for r in range(QS):
        for c in range(QS):
            on = ((r * 13 + c * 7) % 3 != 0) or (r < 2 and c < 2) or (r > 4 and c > 4)
            if on:
                g.append(f'<rect x="{104 + c*9}" y="{104 + r*9}" width="8" height="8" fill="var(--card)" stroke="var(--rule)"/>')
    g.append('<rect x="104" y="104" width="30" height="30" fill="none" stroke="var(--accent)" stroke-width="3"/>')
    g.append('<rect x="104" y="182" width="30" height="30" fill="none" stroke="var(--accent)" stroke-width="3"/>')
    g.append('<rect x="172" y="182" width="30" height="30" fill="none" stroke="var(--accent)" stroke-width="3"/>')
    g.append(f'<text x="250" y="140" font-size="14" fill="var(--ink-2)">{T_(L["mob_sub"])}</text>')
    g.append('<rect x="250" y="160" width="180" height="38" rx="19" fill="var(--accent)"/>')
    g.append(f'<text x="340" y="185" text-anchor="middle" font-size="13" font-weight="700" fill="var(--paper)">{T_(L["mob_btn"])}</text>')
    # phone
    g.append('<rect x="660" y="40" width="230" height="330" rx="32" fill="var(--card)" stroke="var(--rule)" stroke-width="2"/>')
    g.append('<rect x="676" y="66" width="198" height="278" rx="20" fill="var(--paper-2)"/>')
    g.append('<rect x="820" y="150" width="40" height="64" rx="6" fill="var(--card)" stroke="var(--accent)" stroke-width="2"/>')
    g.append(f'<text x="775" y="118" text-anchor="middle" font-size="14" font-weight="700" fill="var(--ink)">{T_(L["phone_slogan"])}</text>')
    g.append('<rect x="706" y="150" width="98" height="34" rx="17" fill="var(--accent)"/>')
    g.append(f'<text x="755" y="172" text-anchor="middle" font-size="11" font-weight="700" fill="var(--paper)">{T_(L["phone_qr"])}</text>')
    g.append('<rect x="706" y="196" width="98" height="34" rx="17" fill="var(--card)" stroke="var(--rule)"/>')
    g.append(f'<text x="755" y="218" text-anchor="middle" font-size="11" fill="var(--ink-2)">{T_(L["phone_ios"])}</text>')
    g.append(f'<text x="775" y="300" text-anchor="middle" font-size="11" fill="var(--ink-3)">{T_(L["phone_msg"])}</text>')
    g.append("</svg>")
    return "".join(g)


def cost_svg(lg):
    L = S[lg]
    g = [svg_open(960, 280, L["cost_q_note"])]
    g.append('<rect x="120" y="20" width="720" height="240" rx="18" fill="var(--card)" stroke="var(--rule)" stroke-width="2"/>')
    for i, (name, sub, key) in enumerate([(L["cost_r"], L["cost_r_sub"], "r"), (L["cost_h"], L["cost_h_sub"], "h")]):
        y = 70 + i * 66
        g.append(f'<circle cx="176" cy="{y-6}" r="20" fill="{"var(--accent)" if i == 0 else "var(--accent-2)"}" opacity="{0.85 if i == 0 else 0.75}"/>')
        g.append(f'<text x="212" y="{y}" font-size="18" font-weight="700" fill="var(--ink)">{T_(name)}</text>')
        g.append(f'<text x="212" y="{y+22}" font-size="12" fill="var(--ink-3)">{T_(sub)}</text>')
        g.append(f'<text x="800" y="{y+6}" text-anchor="end" font-size="26" font-weight="700" fill="var(--ink)">{T_(L["zero"])}</text>')
        if i == 0:
            g.append('<line x1="152" y1="104" x2="808" y2="104" stroke="var(--rule)"/>')
    g.append(f'<text x="790" y="236" text-anchor="end" font-size="46" font-weight="700" fill="var(--ink-3)" opacity=".45">{T_(L["cost_question"])}</text>')
    g.append("</svg>")
    return "".join(g)


def compare_svg(lg):
    C = CMP[lg]
    g = [svg_open(960, 300, C["g"] + " vs " + C["o"])]
    g.append('<rect x="40" y="20" width="410" height="250" rx="16" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="2"/>')
    g.append(f'<text x="245" y="76" text-anchor="middle" font-size="20" font-weight="700" fill="var(--ink-2)">{T_(C["g"])}</text>')
    g.append(f'<text x="245" y="150" text-anchor="middle" font-size="44" font-weight="700" fill="var(--ink-2)">{T_(C["gv"])}</text>')
    g.append(f'<text x="245" y="196" text-anchor="middle" font-size="13" fill="var(--ink-3)">{T_(C["gn"])}</text>')
    g.append('<rect x="510" y="20" width="410" height="250" rx="16" fill="var(--card)" stroke="var(--accent)" stroke-width="2"/>')
    g.append(f'<text x="715" y="76" text-anchor="middle" font-size="20" font-weight="700" fill="var(--accent)">{T_(C["o"])}</text>')
    g.append(f'<text x="715" y="150" text-anchor="middle" font-size="44" font-weight="700" fill="var(--accent)">{T_(C["ov"])}</text>')
    g.append(f'<text x="715" y="196" text-anchor="middle" font-size="13" fill="var(--ink-3)">{T_(C["on"])}</text>')
    g.append("</svg>")
    return "".join(g)


def fig(svg, cap):
    return f'<div class="chartwrap">{svg}<p class="chartcap">{cap}</p></div>'


def ol(items):
    return '<ol class="steps">' + "".join(f"<li>{x}</li>" for x in items) + "</ol>"


def section(sid, num, title, body, toc, toc_label):
    toc.append((sid, toc_label))
    return (f'<section id="{sid}"><h2><span class="num">{num}</span>{title}</h2>\n{body}\n</section>\n')


def build(lang, verdict):
    L = T[lang]
    toc, secs, n = [], [], 0

    def add(sid, key_t, body):
        nonlocal n
        n += 1
        toc.append((sid, L[key_t]))
        secs.append(section(sid, f"{n:02d}", L[key_t], body, toc, L[key_t]))
    body = f'<p>{L["s1_p"]}</p><div class="kpis">' + "".join(
        f'<div class="kpi"><span class="v">{v}</span><span class="k">{k}</span></div>' for v, k in L["s1_k"]) + "</div>"
    body += f'<p class="small">{L["s1_note"]}</p>'
    add("s1", "s1_t", body)

    add("s2", "s2_t", f'<p>{L["s2_p1"]}</p><p>{L["s2_p2"]}</p>' + fig(months_svg(lang), L["s2_cap"]))

    body = f'<p>{L["s3_p1"]}</p><p>{L["s3_p2"]}</p>' + fig(posts_svg(lang), L["s3_cap"])
    add("s3", "s3_t", body)

    body = (f'<p>{L["s4_p1"]}</p>' + f'<p>{L["s4_p2"]}</p>' + fig(localvps_svg(lang), L["s4_cap"])
            + fig(warn_svg(lang), L["s4_warn"]) + f'<p>{L["s4_p3"]}</p>')
    add("s4", "s4_t", body)

    body = f'<p>{L["s5_p1"]}</p>' + ol(L["s5_steps"]) + fig(cart_svg(lang), L["s5_cap"]) + f'<p class="note">{L["s5_note"]}</p>'
    add("s5", "s5_t", body)

    add("s6", "s6_t", f'<p>{L["s6_p1"]}</p>' + fig(terminal_svg(lang), L["s6_cap"]))

    body = (f'<p>{L["s7_p1"]}</p><p>{L["s7_p2"]}</p>' + ol(L["s7_steps"]) + fig(flow_svg(lang), L["s7_cap"]))
    add("s7", "s7_t", body)

    body = (f'<p>{L["s8_p1"]}</p><p>{L["s8_p2"]}</p><p>{L["s8_p3"]}</p>'
            + fig(models_svg(lang), L["s8_cap"]) + fig(team_svg(lang), L["s8_cap2"]))
    add("s8", "s8_t", body)

    add("s9", "s9_t", f'<p>{L["s9_p1"]}</p><p>{L["s9_p2"]}</p>' + fig(mobile_svg(lang), L["s9_cap"]))

    add("s10", "s10_t", f'<p>{L["s10_p1"]}</p><p>{L["s10_p2"]}</p>' + fig(cost_svg(lang), L["s10_cap"]))

    rows = "".join("<tr>" + "".join(f"<td>{ESC(c)}</td>" for c in r) + "</tr>" for r in L["s11_rows"])
    table = ('<div class="tablewrap"><table><thead><tr>' + "".join(f"<th>{ESC(x)}</th>" for x in CMP[lang]["th"]) + "</tr></thead><tbody>"
             + rows + "</tbody></table></div>")
    add("s11", "s11_t", f'<p>{L["s11_p1"]}</p>' + fig(compare_svg(lang), L["s11_cap"]) + table)

    src = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{ESC(name)}</a> — <code>{ESC(u)}</code></li>' for name, u in L["s12_src"])
    body = '<ul class="caveats">' + "".join(f"<li>{x}</li>" for x in L["s12_list"]) + \
           f'</ul><h3>{L["s12_src_title"]}</h3><ul class="sourcelist">{src}</ul>'
    add("s12", "s12_t", body)

    rows = "".join(f'<tr><td>{ESC(a)}</td><td>{ESC(b)}</td><td class="num">{ESC(c)}</td></tr>' for a, b, c in L["s13_rows"])
    table = ('<div class="tablewrap"><table><thead><tr>' + "".join(f"<th>{ESC(h)}</th>" for h in L["s13_th"]) + f"</tr></thead><tbody>{rows}</tbody></table></div>")
    tl = '<div class="timeline">' + "".join(
        f'<div class="tl-row"><span class="tl-time">{CHAPTER_TIMES[i]}</span><span class="tl-title">{ESC(t)}</span><span class="tl-desc"></span></div>'
        for i, t in enumerate(CHAPTERS[lang])) + "</div>"
    body = f'<p>{L["s13_p"]}</p>{table}<p class="note"><b>{L["s13_verdict_l"]}</b> — {ESC(verdict)}</p><h3>{L["s13_chap_title"]}</h3>{tl}<p class="small">{L["s13_cap"]}</p>'
    add("s13", "s13_t", body)

    tp = ""
    tpj = SITE / "scripts" / "transcript_para.json"
    if tpj.exists():
        paras = json.loads(tpj.read_text(encoding="utf-8")).get(lang, [])
        tp = "".join(f"<p>{ESC(p)}</p>" for p in paras)
    body = f'<p class="small">{L["s14_p"]}</p><details class="script"><summary>{L["s14_sum"]}</summary><div id="scriptBody">{tp}</div></details>'
    add("s14", "s14_t", body)

    tochtml = f'<div class="toc-title">{ESC(L["toc_title"])}</div>' + "".join(f'<a href="#{sid}">{ESC(lbl)}</a>' for sid, lbl in toc)

    page = f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{ESC(L['h1a'])} {ESC(L['h1em'])} — OpenBot teardown</title>
<meta name="description" content="{ESC(L['lede'][:150])}">
<meta name="theme-color" content="#ebf0ed" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#111b22" media="(prefers-color-scheme: dark)">
<script>(function(){{try{{var r=document.documentElement;var s=localStorage.getItem('theme');if(s==='light'||s==='dark'){{r.dataset.theme=s;return;}}var o=!!(window.matchMedia&&window.matchMedia('(prefers-color-scheme: dark)').matches);r.dataset.theme=o?'dark':'light';}}catch(e){{}}}})();</script>
<link rel="stylesheet" href="{{PRE}}styles.css">
<link rel="alternate" hreflang="ko" href="https://{OWNER}.github.io/{SLUG}/">
<link rel="alternate" hreflang="en" href="https://{OWNER}.github.io/{SLUG}/en/">
<link rel="alternate" hreflang="zh" href="https://{OWNER}.github.io/{SLUG}/zh/">
<link rel="alternate" hreflang="ja" href="https://{OWNER}.github.io/{SLUG}/ja/">
<link rel="alternate" hreflang="x-default" href="https://{OWNER}.github.io/{SLUG}/">
</head>
<body>
<div class="topbar">
  <div class="wrap">
    <span>{ESC(L['kicker'])} / {ESC(L['top_date'])}</span>
    <span class="right">
      <button class="themebtn" type="button" data-theme-toggle aria-label="Toggle dark mode"><span class="moon" aria-hidden="true"></span><span class="sun" aria-hidden="true"></span></button>
      <span class="langs">{langs(lang)}</span>
    </span>
  </div>
</div>
<header class="wrap">
  <div class="hero">
    <div>
      <p class="kicker">{ESC(L['kicker'])}</p>
      <h1>{ESC(L['h1a'])}<br>{ESC(L['h1b'])} <em>{ESC(L['h1em'])}</em></h1>
      <p class="lede">{ESC(L['lede'])}</p>
    </div>
    <dl class="hero-meta">
      <dt>{ESC(L['meta_l1'])}</dt><dd>{L['meta_v1']}</dd>
      <dt>{ESC(L['meta_l2'])}</dt><dd>{ESC(L['meta_v2'])}</dd>
      <dt>{ESC(L['meta_l3'])}</dt><dd>{ESC(L['meta_v3'])}</dd>
    </dl>
  </div>
</header>
<div class="wrap">
<div class="shell">
<aside class="toc">
{tochtml}
</aside>
<main>
{''.join(secs)}
</main>
</div>
</div>
<footer>
  <div class="wrap">
    <span>{ESC(L['footer_l'])}</span>
    <span>{ESC(L['footer_r'])}</span>
  </div>
</footer>
<script src="{{PRE}}theme.js" defer></script>
</body>
</html>
"""
    return page


def langs(cur):
    if cur == "ko":
        mapping = [("ko", ""), ("en", "en/"), ("zh", "zh/"), ("ja", "ja/")]
    else:
        mapping = [(l, "../" if l == "ko" else f"../{l}/") for l in ["ko", "en", "zh", "ja"]]
    labels = {"ko": "KO", "en": "EN", "zh": "中文", "ja": "日本語"}
    return "".join(f'<a{" class=\"on\"" if l == cur else ""} href="{href}">{labels[l]}</a>' for l, href in mapping)


VERDICT = {
    "ko": "코드/템플릿 렌더 96% · 3D 3% · AI 1% — 신뢰도 0.71 (자동 분류, 참고용)",
    "en": "code/template render 96% · 3D 3% · AI 1% — confidence 0.71 (automatic, hint only)",
    "zh": "代码/模板渲染 96% · 3D 3% · AI 1% —— 置信度 0.71（自动分类，仅供参考）",
    "ja": "コード/テンプレート描画 96% · 3D 3% · AI生成 1% — 信頼度 0.71（自動分類・参考値）",
}


def main():
    for lang, pre, sub in [("ko", "", ""), ("en", "../", "en/"), ("zh", "../", "zh/"), ("ja", "../", "ja/")]:
        htmltxt = build(lang, VERDICT[lang]).replace("{PRE}", pre)
        target = SITE / sub / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(htmltxt, encoding="utf-8")
        print("wrote", target, len(htmltxt))


if __name__ == "__main__":
    main()
