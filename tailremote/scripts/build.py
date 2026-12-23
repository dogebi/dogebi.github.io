# -*- coding: utf-8 -*-
"""Build the 4-locale tailremote teardown site. All visuals are inline SVG."""
import html, json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
SITE = HERE.parent
sys.path.insert(0, str(HERE))
from texts import T, CHAPTERS, CHAPTER_TIMES  # noqa: E402

ESC = html.escape
OWNER = "dogebi"
SLUG = "tailremote"

# Inline SVG labels per language
S = {
"ko": dict(
    home_studio="집 · 맥 스튜디오", outside_air="외부 · 맥북 에어", studio_screen="집에 있는 맥스튜디오 화면",
    agent="AI 에이전트", c1="코드 작성", c2="테스트 실행", c3="웹사이트 빌드",
    connecting="접속하는 데 사용하는 컴퓨터", target="접속당하는 컴퓨터",
    url="https://mac-studio.example.ts.net", in_browser="브라우저에 들어 있는 기능",
    w1="웹페이지", w2="영상 재생", w3="WebRTC",
    engine1="화면 보내기", engine2="소리 보내기", engine3="암호화",
    engine4="혼잡 조절", engine5="잃은 조각 다시 보내기", engine6="마우스·키보드",
    engine_foot="TailRemote 전용 엔진",
    plain="보통 영상", tail="TailRemote", buffer="모아 두는 곳", late="늦게 나옴", fast="바로 나옴",
    overflow="전송이 밀리면", drop="0.2초 늦은 화면은 버림", newest="최신부터 다시",
    cursor_only="영상에는 화면만", cursor_local="커서는 접속하는 쪽이 직접 그림",
    router="공유기", site_owner="웹사이트를 연 컴퓨터", same_net="같은 네트워크의 컴퓨터",
    admin="Tailscale 관리 화면", tabs=["Machines", "Users", "DNS", "Settings"],
    th=["MACHINE", "IP", "DOMAIN"],
    magicdns="MagicDNS", magicdns_sub="기기 이름으로 접속", on="✓ 켜져 있음",
    https="HTTPS Certificates", https_sub="https 주소로 안전하게 접속", enable="Enable HTTPS",
    share="Share This Mac", connected="1 connected", copy="Copy Link", mydev="My Devices",
    mydev_n="kst's MacBook Pro", mydev_s="Controlling this Mac", connect="Connect",
    opt1="Remote unlock", opt2="Launch at login",
    no_pw="패스워드 확인 없음", me="나", ai="AI 에이전트",
    speed="빠른 속도", shortcuts="단축키",
    fork_tail="TailRemote", fork_nopr="PR 받지 않음", fork_cokac="CokacRemote", fork_pw="+ 패스워드",
    fork_viewer="CokacRemote Viewer", fork_app="전용 앱", fork_both="둘 다 접속 가능",
    chrome="크롬 원격 데스크톱", coka="CokacRemote / TailRemote",
    cmp1="스크롤", cmp2="영상 재생", cmp3="복잡한 화면 전환", cmp_note="영상 시연 기준 · 수치 측정 없음",
    lang_cap="CokacRemote 저장소 언어 비중 (GitHub)",
),
"en": dict(
    home_studio="Home · Mac Studio", outside_air="Outside · MacBook Air", studio_screen="Screen on the Mac Studio at home",
    agent="AI agent", c1="Write code", c2="Run tests", c3="Build site",
    connecting="Connecting computer", target="Target computer",
    url="https://mac-studio.example.ts.net", in_browser="Built into the browser",
    w1="web page", w2="video playback", w3="WebRTC",
    engine1="send screen", engine2="send audio", engine3="encryption",
    engine4="congestion control", engine5="resend lost fragments", engine6="mouse · keyboard",
    engine_foot="TailRemote's own sender engine",
    plain="Ordinary video", tail="TailRemote", buffer="buffered here", late="arrives late", fast="arrives now",
    overflow="When the link backs up", drop="frames 0.2 s late dropped", newest="restart from newest",
    cursor_only="video carries screen only", cursor_local="cursor drawn by the connecting machine",
    router="router", site_owner="computer hosting the site", same_net="another computer on the network",
    admin="Tailscale admin console", tabs=["Machines", "Users", "DNS", "Settings"],
    th=["MACHINE", "IP", "DOMAIN"],
    magicdns="MagicDNS", magicdns_sub="reach devices by name", on="✓ on",
    https="HTTPS Certificates", https_sub="secure https address", enable="Enable HTTPS",
    share="Share This Mac", connected="1 connected", copy="Copy Link", mydev="My Devices",
    mydev_n="kst's MacBook Pro", mydev_s="Controlling this Mac", connect="Connect",
    opt1="Remote unlock", opt2="Launch at login",
    no_pw="no password check", me="Me", ai="AI agent",
    speed="fast speed", shortcuts="shortcuts",
    fork_tail="TailRemote", fork_nopr="does not accept PRs", fork_cokac="CokacRemote", fork_pw="+ password",
    fork_viewer="CokacRemote Viewer", fork_app="dedicated app", fork_both="connects to both",
    chrome="Chrome Remote Desktop", coka="CokacRemote / TailRemote",
    cmp1="scrolling", cmp2="video playback", cmp3="complex full-screen change", cmp_note="from the video demo · no measurement",
    lang_cap="CokacRemote repository languages (GitHub)",
),
"zh": dict(
    home_studio="家里 · Mac Studio", outside_air="外面 · MacBook Air", studio_screen="家里 Mac Studio 的画面",
    agent="AI 智能体", c1="编写代码", c2="运行测试", c3="构建网站",
    connecting="发起连接的电脑", target="被连接的电脑",
    url="https://mac-studio.example.ts.net", in_browser="浏览器里本来就有的",
    w1="网页", w2="视频播放", w3="WebRTC",
    engine1="发送画面", engine2="发送声音", engine3="加密",
    engine4="拥塞控制", engine5="重发丢失片段", engine6="鼠标·键盘",
    engine_foot="TailRemote 专属发送端引擎",
    plain="普通视频", tail="TailRemote", buffer="攒帧处", late="出图很晚", fast="立刻出图",
    overflow="传输拥堵时", drop="丢弃延迟 0.2 秒的画面", newest="从最新画面重发",
    cursor_only="视频里只有画面", cursor_local="光标由连接端自己绘制",
    router="路由器", site_owner="开网站的电脑", same_net="同一网络里的另一台电脑",
    admin="Tailscale 管理界面", tabs=["Machines", "Users", "DNS", "Settings"],
    th=["MACHINE", "IP", "DOMAIN"],
    magicdns="MagicDNS", magicdns_sub="用设备名访问", on="✓ 已开启",
    https="HTTPS Certificates", https_sub="用 https 地址安全访问", enable="Enable HTTPS",
    share="Share This Mac", connected="1 connected", copy="Copy Link", mydev="My Devices",
    mydev_n="kst's MacBook Pro", mydev_s="Controlling this Mac", connect="Connect",
    opt1="Remote unlock", opt2="Launch at login",
    no_pw="不验证密码", me="我", ai="AI 智能体",
    speed="速度快", shortcuts="快捷键",
    fork_tail="TailRemote", fork_nopr="不接受 PR", fork_cokac="CokacRemote", fork_pw="+ 密码",
    fork_viewer="CokacRemote Viewer", fork_app="专用应用", fork_both="两者都能连",
    chrome="Chrome 远程桌面", coka="CokacRemote / TailRemote",
    cmp1="滚动", cmp2="视频播放", cmp3="整屏复杂切换", cmp_note="视频演示观感 · 未做数值测量",
    lang_cap="CokacRemote 仓库语言占比（GitHub）",
),
"ja": dict(
    home_studio="家 · Mac Studio", outside_air="外 · MacBook Air", studio_screen="家のMac Studioの画面",
    agent="AIエージェント", c1="コード作成", c2="テスト実行", c3="サイト構築",
    connecting="接続する側のマシン", target="接続される側のマシン",
    url="https://mac-studio.example.ts.net", in_browser="ブラウザにすでに入っている機能",
    w1="ウェブページ", w2="動画再生", w3="WebRTC",
    engine1="画面送信", engine2="音声送信", engine3="暗号化",
    engine4="輻輳制御", engine5="失った断片の再送", engine6="マウス・キーボード",
    engine_foot="TailRemote専用エンジン",
    plain="普通の動画", tail="TailRemote", buffer="貯める場所", late="遅れて出る", fast="すぐ出る",
    overflow="伝送が詰まったとき", drop="0.2秒遅れた画面は捨てる", newest="最新から送り直す",
    cursor_only="動画にあるのは画面だけ", cursor_local="カーソルは接続側が描く",
    router="ルーター", site_owner="サイトを開いたマシン", same_net="同じネットワークの別のマシン",
    admin="Tailscale 管理画面", tabs=["Machines", "Users", "DNS", "Settings"],
    th=["MACHINE", "IP", "DOMAIN"],
    magicdns="MagicDNS", magicdns_sub="機器名で接続", on="✓ オン",
    https="HTTPS Certificates", https_sub="https アドレスで安全に接続", enable="Enable HTTPS",
    share="Share This Mac", connected="1 connected", copy="Copy Link", mydev="My Devices",
    mydev_n="kst's MacBook Pro", mydev_s="Controlling this Mac", connect="Connect",
    opt1="Remote unlock", opt2="Launch at login",
    no_pw="パスワード確認なし", me="自分", ai="AIエージェント",
    speed="速い速度", shortcuts="ショートカット",
    fork_tail="TailRemote", fork_nopr="PRは受け付けない", fork_cokac="CokacRemote", fork_pw="+ パスワード",
    fork_viewer="CokacRemote Viewer", fork_app="専用アプリ", fork_both="両方に接続可能",
    chrome="Chromeリモートデスクトップ", coka="CokacRemote / TailRemote",
    cmp1="スクロール", cmp2="動画再生", cmp3="複雑な全画面切替", cmp_note="動画デモの体感 · 数値測定なし",
    lang_cap="CokacRemoteリポジトリの言語比率（GitHub）",
),
}

FONT = 'font-family="system-ui, \'Noto Sans KR\', \'Noto Sans CJK JP\', \'Noto Sans CJK SC\', sans-serif"'


def T_(x):
    return ESC(str(x))


def svg_open(w, h, aria):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{T_(aria)}" '
            f'xmlns="http://www.w3.org/2000/svg" {FONT}>')


def circle_num(cx, cy, w, h, n, fill="var(--thehead)"):
    return (f'<rect x="{cx}" y="{cy}" width="{w}" height="{h}" rx="10" fill="var(--thead)" stroke="var(--rule)"/>'
            f'<text x="{cx + w/2}" y="{cy + h/2 + 7}" text-anchor="middle" font-size="20" font-weight="700" fill="var(--ink)">{T_(n)}</text>')


def laptop(x, y, w, h, screen, label=None, lx=None, ly=None, win_h=None, top_label=None):
    """Simple laptop drawing. screen is inner svg string clipped roughly by caller."""
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="2"/>'
         f'<rect x="{x+8}" y="{y+8}" width="{w-16}" height="{h-16}" rx="6" fill="var(--card)" stroke="var(--rule)"/>')
    if top_label:
        s += f'<text x="{x + w/2}" y="{y + 26}" text-anchor="middle" font-size="13" fill="var(--ink-3)">{T_(top_label)}</text>'
    s += screen
    if label:
        s += f'<text x="{lx if lx is not None else x + w/2}" y="{ly if ly is not None else y + h + 26}" text-anchor="middle" font-size="16" fill="var(--ink-2)">{T_(label)}</text>'
    return s


def cover_svg(lg):
    L = S[lg]
    g = [svg_open(960, 420, L["home_studio"] + " / " + L["outside_air"])]
    # studio box
    g.append('<rect x="60" y="190" width="230" height="110" rx="14" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="2"/>')
    g.append('<rect x="90" y="264" width="26" height="8" rx="3" fill="var(--ink-3)"/>')
    g.append('<rect x="160" y="264" width="40" height="8" rx="3" fill="var(--ink-3)"/>')
    g.append(f'<text x="175" y="335" text-anchor="middle" font-size="17" fill="var(--ink-2)">{T_(L["home_studio"])}</text>')
    # link
    g.append('<line x1="300" y1="245" x2="520" y2="245" stroke="var(--accent)" stroke-width="3" opacity=".7"/>')
    g.append('<circle cx="420" cy="245" r="7" fill="var(--accent)"/>')
    # laptop
    g.append(laptop(520, 70, 380, 250, "", None, None, None, top_label=L["studio_screen"]))
    g.append('<rect x="545" y="100" width="160" height="150" rx="8" fill="var(--card)" stroke="var(--rule)"/>')
    g.append(f'<text x="625" y="128" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">{T_(L["agent"])}</text>')
    for i, t in enumerate([L["c1"], L["c2"], L["c3"]]):
        g.append(f'<text x="558" y="{158 + i*28}" font-size="12" fill="var(--accent)">✓</text>')
        g.append(f'<text x="576" y="{158 + i*28}" font-size="12" fill="var(--ink-2)">{T_(t)}</text>')
    g.append('<rect x="722" y="112" width="150" height="120" rx="8" fill="var(--paper-2)" stroke="var(--rule)"/>')
    g.append('<rect x="738" y="128" width="118" height="34" rx="4" fill="var(--accent)" opacity=".35"/>')
    g.append('<rect x="738" y="174" width="118" height="10" rx="3" fill="var(--rule)"/>')
    g.append('<rect x="738" y="194" width="86" height="10" rx="3" fill="var(--rule)"/>')
    g.append('<rect x="560" y="320" width="300" height="14" rx="5" fill="var(--paper-2)" stroke="var(--rule)"/>')
    g.append(f'<text x="710" y="370" text-anchor="middle" font-size="17" fill="var(--ink-2)">{T_(L["outside_air"])}</text>')
    g.append("</svg>")
    return "".join(g)


def two_dev_svg(lg, pill, aria, left_screen=None, line_color="var(--accent)"):
    L = S[lg]
    g = [svg_open(960, 330, aria)]
    g.append('<rect x="40" y="24" width="880" height="240" rx="26" fill="none" stroke="var(--rule)" stroke-width="2" stroke-dasharray="7 7"/>')
    # laptop left
    g.append(laptop(110, 70, 260, 150, left_screen or ""))
    g.append(f'<text x="240" y="286" text-anchor="middle" font-size="16" fill="var(--ink-2)">{T_(L["connecting"])}</text>')
    # target right
    g.append('<rect x="610" y="96" width="250" height="100" rx="14" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="2"/>')
    g.append('<rect x="640" y="150" width="24" height="8" rx="3" fill="var(--ink-3)"/>')
    g.append('<rect x="706" y="150" width="36" height="8" rx="3" fill="var(--ink-3)"/>')
    g.append(f'<text x="735" y="240" text-anchor="middle" font-size="16" fill="var(--ink-2)">{T_(L["target"])}</text>')
    # line + pill
    g.append(f'<line x1="370" y1="146" x2="610" y2="146" stroke="{line_color}" stroke-width="3"/>')
    g.append(f'<rect x="392" y="118" width="186" height="42" rx="21" fill="var(--card)" stroke="var(--rule)"/>')
    g.append(f'<text x="485" y="145" text-anchor="middle" font-size="16" font-weight="700" fill="var(--accent)">{T_(pill)}</text>')
    g.append("</svg>")
    return "".join(g)


def browser_svg(lg):
    L = S[lg]
    g = [svg_open(960, 380, L["in_browser"])]
    g.append('<rect x="40" y="20" width="880" height="330" rx="12" fill="var(--card)" stroke="var(--rule)" stroke-width="2"/>')
    g.append('<rect x="40" y="20" width="880" height="40" rx="12" fill="var(--paper-2)"/>')
    for i, c in enumerate(["var(--accent-2)", "var(--rule)", "var(--accent)"]):
        g.append(f'<circle cx="{64 + i*18}" cy="40" r="5" fill="{c}"/>')
    g.append(f'<rect x="130" y="28" width="600" height="24" rx="6" fill="var(--card)" stroke="var(--rule)"/>')
    g.append(f'<text x="144" y="45" font-size="13" fill="var(--ink-3)">{T_(L["url"])}</text>')
    g.append('<rect x="60" y="76" width="840" height="140" rx="6" fill="var(--paper-2)" stroke="var(--rule)"/>')
    g.append('<rect x="84" y="100" width="240" height="26" rx="4" fill="var(--accent)" opacity=".28"/>')
    g.append('<rect x="84" y="140" width="500" height="12" rx="3" fill="var(--rule)"/>')
    g.append('<rect x="84" y="164" width="380" height="12" rx="3" fill="var(--rule)"/>')
    g.append(f'<text x="70" y="258" font-size="14" fill="var(--ink-3)">{T_(L["in_browser"])}</text>')
    for i, (t, hi) in enumerate([(L["w1"], 0), (L["w2"], 0), (L["w3"], 1)]):
        x = 70 + i * 220
        fill = "var(--accent)" if hi else "var(--thead)"
        col = "var(--paper)" if hi else "var(--ink-2)"
        g.append(f'<rect x="{x}" y="274" width="200" height="48" rx="24" fill="{fill}" stroke="var(--rule)"/>')
        g.append(f'<text x="{x+100}" y="304" text-anchor="middle" font-size="16" font-weight="700" fill="{col}">{T_(t)}</text>')
    g.append("</svg>")
    return "".join(g)


def chips_svg(lg):
    L = S[lg]
    g = [svg_open(960, 330, L["engine_foot"])]
    g.append('<rect x="40" y="20" width="880" height="230" rx="24" fill="none" stroke="var(--rule)" stroke-width="2" stroke-dasharray="7 7"/>')
    chips = [L["engine1"], L["engine2"], L["engine3"], L["engine4"], L["engine5"], L["engine6"]]
    for i, t in enumerate(chips):
        c, r = i % 3, i // 3
        x, y = 80 + c * 275, 60 + r * 92
        g.append(f'<rect x="{x}" y="{y}" width="250" height="64" rx="32" fill="var(--card)" stroke="var(--rule)"/>')
        g.append(f'<text x="{x+125}" y="{y+39}" text-anchor="middle" font-size="15.5" font-weight="650" fill="var(--ink)">{T_(t)}</text>')
    g.append(f'<text x="480" y="300" text-anchor="middle" font-size="16" font-weight="700" fill="var(--accent)">{T_(L["engine_foot"])}</text>')
    g.append("</svg>")
    return "".join(g)


def screen_node(x, y, w, h, n, label=None, dim=False):
    op = ' opacity=".28"' if dim else ""
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="2"/>'
         f'<text x="{x+w/2}" y="{y+h/2+18}" text-anchor="middle" font-size="44" font-weight="700" fill="var(--ink)"{op}>{T_(n)}</text>')
    if label:
        s += f'<text x="{x+w/2}" y="{y+h+26}" text-anchor="middle" font-size="14" fill="var(--ink-3)">{T_(label)}</text>'
    return s


def timing_svg(lg):
    L = S[lg]
    g = [svg_open(960, 460, L["plain"] + " vs " + L["tail"])]
    # row 1 ordinary
    g.append(f'<text x="30" y="62" font-size="18" font-weight="700" fill="var(--accent-2)">{T_(L["plain"])}</text>')
    g.append(circle_num(180, 36, 56, 44, "18"))
    g.append('<rect x="300" y="26" width="290" height="64" rx="14" fill="none" stroke="var(--accent-2)" stroke-width="2" stroke-dasharray="5 5"/>')
    for i, n in enumerate(["17", "16", "15", "14"]):
        g.append(circle_num(310 + i * 66, 36, 56, 44, n))
    g.append(f'<text x="445" y="116" text-anchor="middle" font-size="13" fill="var(--accent-2)">{T_(L["buffer"])}</text>')
    g.append(circle_num(626, 36, 56, 44, "13"))
    g.append('<line x1="180" y1="140" x2="740" y2="140" stroke="var(--rule)" stroke-width="2"/>')
    g.append(screen_node(770, 20, 150, 110, "12"))
    g.append(f'<text x="845" y="164" text-anchor="middle" font-size="15" font-weight="700" fill="var(--accent-2)">{T_(L["late"])}</text>')
    # row 2 tailremote
    g.append(f'<text x="30" y="256" font-size="18" font-weight="700" fill="var(--accent)">{T_(L["tail"])}</text>')
    g.append(circle_num(180, 228, 56, 44, "18"))
    g.append(circle_num(620, 228, 56, 44, "17"))
    g.append('<line x1="180" y1="332" x2="740" y2="332" stroke="var(--rule)" stroke-width="2"/>')
    g.append(screen_node(770, 212, 150, 110, "16"))
    g.append(f'<text x="845" y="356" text-anchor="middle" font-size="15" font-weight="700" fill="var(--accent)">{T_(L["fast"])}</text>')
    # legend notes
    g.append(f'<text x="30" y="420" font-size="13" fill="var(--ink-3)">{T_(L["cursor_only"])} · {T_(L["cursor_local"])}</text>')
    g.append("</svg>")
    return "".join(g)


def overflow_svg(lg):
    L = S[lg]
    g = [svg_open(960, 330, L["overflow"])]
    g.append(f'<text x="30" y="48" font-size="17" font-weight="700" fill="var(--ink-2)">{T_(L["overflow"])}</text>')
    for i, n in enumerate(["7", "6", "5", "4", "3", "2"]):
        g.append(circle_num(30 + i * 84, 66, 60, 44, n))
    g.append('<line x1="30" y1="150" x2="820" y2="150" stroke="var(--rule)" stroke-width="2"/>')
    g.append(f'<text x="330" y="190" text-anchor="middle" font-size="14" fill="var(--ink-3)">→ {T_(L["target"])} = 1</text>')
    # dropped
    g.append(f'<text x="30" y="250" font-size="15" font-weight="700" fill="var(--accent-2)">{T_(L["drop"])}</text>')
    for i, n in enumerate(["7", "6", "5"]):
        g.append(circle_num(30 + i * 84, 264, 60, 44, n).replace('fill="var(--ink)"', 'fill="var(--ink)" opacity=".3"'))
    g.append(f'<text x="420" y="294" font-size="14" fill="var(--accent)">{T_(L["newest"])}</text>')
    g.append("</svg>")
    return "".join(g)


def router_svg(lg):
    L = S[lg]
    g = [svg_open(960, 360, L["router"])]
    g.append(laptop(50, 80, 280, 160, "", top_label="localhost:8000"))
    g.append('<rect x="70" y="122" width="150" height="28" rx="4" fill="var(--accent)" opacity=".3"/>')
    g.append('<rect x="70" y="164" width="220" height="10" rx="3" fill="var(--rule)"/>')
    g.append('<rect x="70" y="186" width="170" height="10" rx="3" fill="var(--rule)"/>')
    g.append(f'<text x="190" y="300" text-anchor="middle" font-size="16" fill="var(--ink-2)">{T_(L["site_owner"])}</text>')
    g.append(laptop(630, 80, 280, 160, "", top_label="192.168.0.10:8000"))
    g.append('<rect x="650" y="122" width="150" height="28" rx="4" fill="var(--accent-2)" opacity=".3"/>')
    g.append('<rect x="650" y="164" width="220" height="10" rx="3" fill="var(--rule)"/>')
    g.append('<rect x="650" y="186" width="170" height="10" rx="3" fill="var(--rule)"/>')
    g.append(f'<text x="770" y="300" text-anchor="middle" font-size="16" fill="var(--ink-2)">{T_(L["same_net"])}</text>')
    # router center
    g.append('<line x1="330" y1="160" x2="630" y2="160" stroke="var(--accent)" stroke-width="3" opacity=".7"/>')
    g.append('<rect x="420" y="128" width="120" height="44" rx="10" fill="var(--card)" stroke="var(--rule)" stroke-width="2"/>')
    g.append('<path d="M440 168 Q480 120 520 168" fill="none" stroke="var(--accent)" stroke-width="3"/>')
    g.append('<rect x="460" y="168" width="40" height="8" rx="3" fill="var(--ink-3)"/>')
    g.append(f'<text x="480" y="212" text-anchor="middle" font-size="16" fill="var(--ink-2)">{T_(L["router"])}</text>')
    g.append("</svg>")
    return "".join(g)


def machines_svg(lg):
    L = S[lg]
    g = [svg_open(960, 340, L["admin"])]
    g.append('<rect x="60" y="20" width="840" height="290" rx="12" fill="var(--card)" stroke="var(--rule)" stroke-width="2"/>')
    g.append('<rect x="60" y="20" width="840" height="38" rx="12" fill="var(--paper-2)"/>')
    g.append(f'<text x="480" y="45" text-anchor="middle" font-size="14" fill="var(--ink-3)">{T_(L["admin"])}</text>')
    for i, t in enumerate(L["tabs"]):
        x = 84 + i * 136
        fill = "var(--accent)" if i == 0 else "transparent"
        col = "var(--paper)" if i == 0 else "var(--ink-2)"
        g.append(f'<text x="{x}" y="88" font-size="15" font-weight="650" fill="{col}"'
                 + (f' stroke="{fill}"' if i == 0 else '') + f'>{T_(t)}</text>')
    for i, t in enumerate(L["th"]):
        g.append(f'<text x="{96 + i*270}" y="138" font-size="12" fill="var(--ink-3)" letter-spacing="1">{T_(t)}</text>')
    g.append('<line x1="84" y1="150" x2="876" y2="150" stroke="var(--rule)"/>')
    rows = [("mac-studio", "100.80.xx.xx", "mac-studio.xxxxx.ts.net"),
            ("macbook-air", "100.80.xx.xx", "macbook-air.xxxxx.ts.net")]
    for r, (a, b, c) in enumerate(rows):
        y = 186 + r * 62
        g.append(f'<circle cx="98" cy="{y-5}" r="5" fill="var(--accent)"/>')
        g.append(f'<text x="112" y="{y}" font-size="15" font-weight="650" fill="var(--ink)">{a}</text>')
        g.append(f'<text x="366" y="{y}" font-size="15" fill="var(--ink-2)">{b}</text>')
        g.append(f'<text x="636" y="{y}" font-size="15" fill="var(--ink-2)">{c}</text>')
        g.append(f'<line x1="84" y1="{y+24}" x2="876" y2="{y+24}" stroke="var(--rule)"/>')
    g.append("</svg>")
    return "".join(g)


def dns_svg(lg):
    L = S[lg]
    g = [svg_open(960, 330, L["admin"])]
    g.append('<rect x="60" y="20" width="840" height="290" rx="12" fill="var(--card)" stroke="var(--rule)" stroke-width="2"/>')
    g.append('<rect x="60" y="20" width="840" height="38" rx="12" fill="var(--paper-2)"/>')
    g.append(f'<text x="480" y="45" text-anchor="middle" font-size="14" fill="var(--ink-3)">{T_(L["admin"])}</text>')
    for i, t in enumerate(L["tabs"]):
        x = 84 + i * 136
        fill = "var(--accent)" if i == 2 else "transparent"
        col = "var(--paper)" if i == 2 else "var(--ink-2)"
        g.append(f'<text x="{x}" y="88" font-size="15" font-weight="650" fill="{col}">{T_(t)}</text>')
    g.append('<rect x="84" y="110" width="792" height="84" rx="8" fill="var(--paper-2)" stroke="var(--rule)"/>')
    g.append(f'<text x="104" y="144" font-size="18" font-weight="700" fill="var(--ink-2)">{T_(L["magicdns"])}</text>')
    g.append(f'<text x="104" y="172" font-size="13" fill="var(--ink-3)">{T_(L["magicdns_sub"])}</text>')
    g.append(f'<text x="640" y="146" font-size="14" font-weight="650" fill="var(--accent)">{T_(L["on"])}</text>')
    g.append('<rect x="770" y="128" width="66" height="34" rx="17" fill="var(--accent)"/>')
    g.append('<circle cx="819" cy="145" r="12" fill="var(--paper)"/>')
    g.append('<rect x="84" y="210" width="792" height="84" rx="8" fill="var(--card)" stroke="var(--accent)" stroke-width="2"/>')
    g.append(f'<text x="104" y="244" font-size="18" font-weight="700" fill="var(--ink)">{T_(L["https"])}</text>')
    g.append(f'<text x="104" y="272" font-size="13" fill="var(--ink-3)">{T_(L["https_sub"])}</text>')
    g.append('<rect x="650" y="230" width="200" height="46" rx="8" fill="var(--accent)"/>')
    g.append(f'<text x="750" y="259" text-anchor="middle" font-size="15" font-weight="700" fill="var(--paper)">{T_(L["enable"])}</text>')
    g.append("</svg>")
    return "".join(g)


def app_svg(lg):
    L = S[lg]
    g = [svg_open(960, 400, L["share"])]
    g.append('<rect x="90" y="20" width="780" height="350" rx="16" fill="var(--card)" stroke="var(--rule)" stroke-width="2"/>')
    g.append('<rect x="90" y="20" width="780" height="46" rx="16" fill="var(--paper-2)"/>')
    for i, c in enumerate(["var(--accent-2)", "var(--rule)", "var(--accent)"]):
        g.append(f'<circle cx="{116 + i*18}" cy="43" r="5" fill="{c}"/>')
    g.append(f'<circle cx="782" cy="43" r="6" fill="var(--accent)"/>')
    g.append(f'<text x="756" y="49" text-anchor="end" font-size="13" font-weight="650" fill="var(--accent)">{T_(L["connected"])}</text>')
    # share card
    g.append(f'<text x="118" y="100" font-size="13" fill="var(--ink-2)">{T_(L["share"])}</text>')
    g.append('<rect x="118" y="112" width="724" height="92" rx="10" fill="var(--paper-2)" stroke="var(--rule)"/>')
    g.append('<rect x="132" y="126" width="30" height="30" rx="6" fill="var(--accent)" opacity=".35"/>')
    g.append(f'<text x="176" y="140" font-size="14" font-weight="650" fill="var(--ink)">{T_(L["mydev_n"])}</text>')
    g.append(f'<text x="176" y="162" font-size="12" fill="var(--ink-3)">{T_(L["url"])}</text>')
    g.append('<rect x="132" y="176" width="150" height="34" rx="17" fill="var(--accent)"/>')
    g.append(f'<text x="207" y="198" text-anchor="middle" font-size="13" font-weight="700" fill="var(--paper)">{T_(L["copy"])}</text>')
    # devices
    g.append(f'<text x="118" y="248" font-size="13" fill="var(--ink-2)">{T_(L["mydev"])}</text>')
    g.append('<rect x="118" y="258" width="724" height="60" rx="10" fill="var(--paper-2)" stroke="var(--rule)"/>')
    g.append('<rect x="132" y="272" width="30" height="30" rx="6" fill="var(--accent)" opacity=".35"/>')
    g.append(f'<text x="176" y="284" font-size="14" font-weight="650" fill="var(--ink)">{T_(L["mydev_n"])}</text>')
    g.append(f'<text x="176" y="304" font-size="12" fill="var(--ink-3)">• {T_(L["mydev_s"])}</text>')
    g.append('<rect x="718" y="273" width="108" height="32" rx="16" fill="var(--accent)"/>')
    g.append(f'<text x="772" y="294" text-anchor="middle" font-size="13" font-weight="700" fill="var(--paper)">{T_(L["connect"])}</text>')
    # footer checkboxes
    for i, t in enumerate([L["opt1"], L["opt2"]]):
        x = 520 + i * 172
        g.append(f'<rect x="{x}" y="333" width="14" height="14" rx="3" fill="var(--accent)"/>')
        g.append(f'<text x="{x+8}" y="345" text-anchor="middle" font-size="10" fill="var(--paper)">✓</text>')
        g.append(f'<text x="{x+22}" y="345" font-size="12" fill="var(--ink-2)">{T_(t)}</text>')
    g.append("</svg>")
    return "".join(g)


def password_svg(lg):
    L = S[lg]
    left = ('<rect x="130" y="100" width="110" height="80" rx="8" fill="var(--card)" stroke="var(--rule)"/>'
            f'<text x="185" y="146" text-anchor="middle" font-size="14" fill="var(--ink-2)">{T_(L["me"])}</text>'
            '<rect x="256" y="100" width="110" height="80" rx="8" fill="var(--card)" stroke="var(--accent)" stroke-width="2"/>'
            f'<text x="311" y="146" text-anchor="middle" font-size="13" font-weight="650" fill="var(--accent)">{T_(L["ai"])}</text>')
    g = [svg_open(960, 360, L["no_pw"])]
    g.append('<rect x="40" y="20" width="880" height="260" rx="26" fill="none" stroke="var(--rule)" stroke-width="2" stroke-dasharray="7 7"/>')
    g.append(laptop(90, 60, 320, 180, left))
    g.append(f'<text x="250" y="290" text-anchor="middle" font-size="16" fill="var(--ink-2)">{T_(L["connecting"])}</text>')
    g.append('<rect x="650" y="100" width="240" height="100" rx="14" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="2"/>')
    g.append('<rect x="678" y="150" width="24" height="8" rx="3" fill="var(--ink-3)"/>')
    g.append('<rect x="742" y="150" width="34" height="8" rx="3" fill="var(--ink-3)"/>')
    g.append(f'<text x="770" y="240" text-anchor="middle" font-size="16" fill="var(--ink-2)">{T_(L["target"])}</text>')
    g.append('<line x1="410" y1="150" x2="650" y2="150" stroke="var(--accent-2)" stroke-width="3"/>')
    g.append('<rect x="438" y="126" width="186" height="46" rx="23" fill="var(--card)" stroke="var(--accent-2)"/>')
    g.append(f'<text x="531" y="155" text-anchor="middle" font-size="15" font-weight="700" fill="var(--accent-2)">{T_(L["no_pw"])}</text>')
    g.append("</svg>")
    return "".join(g)


def shortcut_svg(lg):
    L = S[lg]
    g = [svg_open(960, 340, L["speed"] + " / " + L["shortcuts"])]
    # left card gauge
    g.append('<rect x="60" y="20" width="390" height="290" rx="16" fill="var(--card)" stroke="var(--rule)" stroke-width="2"/>')
    g.append('<path d="M130 170 A110 110 0 0 1 380 170" fill="none" stroke="var(--track)" stroke-width="16" stroke-linecap="round"/>')
    g.append('<path d="M130 170 A110 110 0 0 1 180 78" fill="none" stroke="var(--accent)" stroke-width="16" stroke-linecap="round"/>')
    g.append('<line x1="255" y1="170" x2="190" y2="96" stroke="var(--ink)" stroke-width="5" stroke-linecap="round"/>')
    g.append('<circle cx="255" cy="170" r="11" fill="var(--ink)"/>')
    g.append(f'<text x="255" y="256" text-anchor="middle" font-size="17" font-weight="700" fill="var(--ink)">{T_(L["speed"])}</text>')
    # right card keys
    g.append('<rect x="500" y="20" width="400" height="290" rx="16" fill="var(--card)" stroke="var(--rule)" stroke-width="2"/>')
    keys = ["⌘ T", "⌘ Tab", "⌘ W", "⌘ Space"]
    for i, k in enumerate(keys):
        c, r = i % 2, i // 2
        x, y = 540 + c * 176, 56 + r * 84
        g.append(f'<rect x="{x}" y="{y}" width="160" height="64" rx="12" fill="var(--paper-2)" stroke="var(--rule)"/>')
        g.append(f'<text x="{x+80}" y="{y+40}" text-anchor="middle" font-size="19" font-weight="650" fill="var(--ink-2)">{T_(k)}</text>')
    g.append(f'<text x="700" y="256" text-anchor="middle" font-size="17" font-weight="700" fill="var(--accent-2)">{T_(L["shortcuts"])}</text>')
    g.append("</svg>")
    return "".join(g)


def fork_svg(lg):
    L = S[lg]
    g = [svg_open(960, 300, L["fork_tail"] + " → " + L["fork_cokac"])]
    g.append('<rect x="40" y="70" width="210" height="90" rx="14" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="2"/>')
    g.append(f'<text x="145" y="110" text-anchor="middle" font-size="16" font-weight="700" fill="var(--ink)">{T_(L["fork_tail"])}</text>')
    g.append(f'<text x="145" y="136" text-anchor="middle" font-size="12.5" fill="var(--accent-2)">{T_(L["fork_nopr"])}</text>')
    g.append('<line x1="250" y1="115" x2="350" y2="115" stroke="var(--accent)" stroke-width="3"/>')
    g.append('<polygon points="350,107 366,115 350,123" fill="var(--accent)"/>')
    g.append('<rect x="370" y="70" width="230" height="90" rx="14" fill="var(--card)" stroke="var(--accent)" stroke-width="2"/>')
    g.append(f'<text x="485" y="110" text-anchor="middle" font-size="16" font-weight="700" fill="var(--ink)">{T_(L["fork_cokac"])}</text>')
    g.append(f'<text x="485" y="136" text-anchor="middle" font-size="12.5" font-weight="650" fill="var(--accent)">{T_(L["fork_pw"])}</text>')
    g.append('<line x1="600" y1="115" x2="700" y2="115" stroke="var(--accent)" stroke-width="3"/>')
    g.append('<polygon points="700,107 716,115 700,123" fill="var(--accent)"/>')
    g.append('<rect x="720" y="70" width="210" height="90" rx="14" fill="var(--card)" stroke="var(--accent-2)" stroke-width="2"/>')
    g.append(f'<text x="825" y="104" text-anchor="middle" font-size="15" font-weight="700" fill="var(--ink)">{T_(L["fork_viewer"])}</text>')
    g.append(f'<text x="825" y="130" text-anchor="middle" font-size="12.5" fill="var(--accent-2)">{T_(L["fork_app"])}</text>')
    g.append(f'<text x="480" y="222" text-anchor="middle" font-size="14" fill="var(--ink-3)">{T_(L["fork_both"])}</text>')
    g.append("</svg>")
    return "".join(g)


def compare_svg(lg):
    L = S[lg]
    g = [svg_open(960, 340, L["chrome"] + " vs " + L["coka"])]
    g.append('<rect x="40" y="20" width="420" height="260" rx="14" fill="var(--paper-2)" stroke="var(--rule)" stroke-width="2"/>')
    g.append(f'<text x="250" y="62" text-anchor="middle" font-size="18" font-weight="700" fill="var(--ink-2)">{T_(L["chrome"])}</text>')
    g.append('<rect x="500" y="20" width="420" height="260" rx="14" fill="var(--card)" stroke="var(--accent)" stroke-width="2"/>')
    g.append(f'<text x="710" y="62" text-anchor="middle" font-size="18" font-weight="700" fill="var(--accent)">{T_(L["coka"])}</text>')
    for i, t in enumerate([L["cmp1"], L["cmp2"], L["cmp3"]]):
        y = 110 + i * 54
        g.append(f'<text x="70" y="{y}" font-size="15" fill="var(--ink-3)">{T_(t)}</text>')
        g.append(f'<text x="420" y="{y}" text-anchor="end" font-size="15" fill="var(--ink-3)">—</text>')
        g.append(f'<text x="530" y="{y}" font-size="15" fill="var(--ink-2)">{T_(t)}</text>')
        g.append(f'<text x="890" y="{y}" text-anchor="end" font-size="15" font-weight="700" fill="var(--accent)">✓</text>')
    g.append(f'<text x="480" y="316" text-anchor="middle" font-size="13" fill="var(--ink-3)">{T_(L["cmp_note"])}</text>')
    g.append("</svg>")
    return "".join(g)


def langbars_svg(lg):
    L = S[lg]
    data = [("Swift", 43.3), ("C", 30.0), ("JavaScript", 16.9), ("Python", 5.4), ("Shell", 1.6), ("CSS", 1.5), ("Other", 1.3)]
    g = [svg_open(960, 320, L["lang_cap"])]
    for i, (name, v) in enumerate(data):
        y = 34 + i * 36
        g.append(f'<text x="30" y="{y+14}" font-size="14" fill="var(--ink-2)">{T_(name)}</text>')
        w = 700 * v / 50.0
        g.append(f'<rect x="150" y="{y}" width="700" height="18" rx="4" fill="var(--track)"/>')
        g.append(f'<rect x="150" y="{y}" width="{w:.1f}" height="18" rx="4" fill="var(--accent)" opacity="{0.95 if i == 0 else 0.7}"/>')
        g.append(f'<text x="866" y="{y+14}" font-size="13" font-family="ui-monospace, monospace" fill="var(--ink)">{v}%</text>')
    g.append(f'<text x="480" y="306" text-anchor="middle" font-size="12.5" fill="var(--ink-3)">{T_(L["lang_cap"])}</text>')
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
    toc = []
    secs = []
    n = 0

    def add(sid, key_t, body, label=None):
        nonlocal n
        n += 1
        toc_label = label or L[key_t]
        secs.append(section(sid, f"{n:02d}", L[key_t], body, toc, toc_label))

    # 01
    body = f'<p>{L["s1_p"]}</p><div class="kpis">' + "".join(
        f'<div class="kpi"><span class="v">{v}</span><span class="k">{k}</span></div>' for v, k in L["s1_k"]) + "</div>"
    body += f'<p class="small">{L["s1_note"]}</p>'
    add("s1", "s1_t", body)

    # 02
    add("s2", "s2_t", f'<p>{L["s2_p1"]}</p><p>{L["s2_p2"]}</p>' + fig(cover_svg(lang), L["s2_cap"]))

    # 03
    add("s3", "s3_t", f'<p>{L["s3_p"]}</p>' + fig(two_dev_svg(lang, "TailRemote", L["s3_t"]), L["s3_cap"]))

    # 04
    body = (f'<p><b>{L["s4_l1"]}</b> — {L["s4_p1"]}</p>'
            f'<p><b>{L["s4_l2"]}</b> — {L["s4_p2"]}</p>'
            f'<p><b>{L["s4_l3"]}</b> — {L["s4_p3"]}</p>'
            + fig(chips_svg(lang), L["s4_cap1"])
            + fig(browser_svg(lang), L["s4_cap2"]))
    add("s4", "s4_t", body)

    # 05
    body = (f'<p>{L["s5_p1"]}</p><p>{L["s5_p2"]}</p>' + fig(timing_svg(lang), L["s5_cap1"])
            + f'<p>{L["s5_p3"]}</p>' + fig(overflow_svg(lang), L["s5_cap2"])
            + fig(two_dev_svg(lang, S[lang]["cursor_only"], L["s5_cap3"]), L["s5_cap3"]))
    add("s5", "s5_t", body)

    # 06
    body = f'<p>{L["s6_p1"]}</p><p>{L["s6_p2"]}</p>' + fig(router_svg(lang), L["s6_cap"]) + f'<p>{L["s6_p3"]}</p>'
    add("s6", "s6_t", body)

    # 07
    body = f'<p>{L["s7_p1"]}</p>{ol(L["s7_steps"])}' + fig(machines_svg(lang), L["s7_cap1"]) + fig(dns_svg(lang), L["s7_cap2"]) + f'<p>{L["s7_p2"]}</p>'
    add("s7", "s7_t", body)

    # 08
    body = f'<p>{L["s8_p1"]}</p>{ol(L["s8_steps"])}' + fig(app_svg(lang), L["s8_cap1"]) + fig(browser_svg(lang), L["s8_cap2"])
    add("s8", "s8_t", body)

    # 09
    add("s9", "s9_t", f'<p>{L["s9_p1"]}</p><p>{L["s9_p2"]}</p>' + fig(password_svg(lang), L["s9_cap"]))

    # 10
    add("s10", "s10_t", f'<p>{L["s10_p1"]}</p><p>{L["s10_p2"]}</p>' + fig(shortcut_svg(lang), L["s10_cap"]))

    # 11
    body = (f'<p>{L["s11_p1"]}</p><p>{L["s11_p2"]}</p>' + fig(fork_svg(lang), L["s11_cap"])
            + f'<p>{L["s11_p3"]}</p>{ol(L["s11_steps"])}' + fig(langbars_svg(lang), L["s11_langcap"]))
    add("s11", "s11_t", body)

    # 12
    claims = (f'<div class="claims"><div class="claim"><b>{L["s12_claim1_t"]}</b><span class="small">{L["s12_claim1_d"]}</span></div>'
              f'<div class="claim"><b>{L["s12_claim2_t"]}</b><span class="small">{L["s12_claim2_d"]}</span></div></div>')
    add("s12", "s12_t", f'<p>{L["s12_p"]}</p>' + fig(compare_svg(lang), S[lang]["cmp_note"]) + claims)

    # 13
    src = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{ESC(name)}</a> — <code>{ESC(u)}</code></li>' for name, u in L["s13_src"])
    body = '<ul class="caveats">' + "".join(f"<li>{x}</li>" for x in L["s13_list"]) + \
           f'</ul><h3>{L["s13_src_title"]}</h3><ul class="sourcelist">{src}</ul>'
    add("s13", "s13_t", body)

    # 14 anatomy + chapters
    rows = "".join(f'<tr><td>{ESC(a)}</td><td>{ESC(b)}</td><td class="num">{ESC(c)}</td></tr>' for a, b, c in L["s14_rows"])
    table = (f'<div class="tablewrap"><table><thead><tr>' + "".join(f"<th>{ESC(h)}</th>" for h in L["s14_th"]) + f'</tr></thead><tbody>{rows}</tbody></table></div>')
    tl = '<div class="timeline">' + "".join(
        f'<div class="tl-row"><span class="tl-time">{CHAPTER_TIMES[i]}</span><span class="tl-title">{ESC(t)}</span><span class="tl-desc"></span></div>'
        for i, t in enumerate(CHAPTERS[lang])) + "</div>"
    body = f'<p>{L["s14_p"]}</p>{table}<p class="note"><b>{L["s14_verdict_l"]}</b> — {ESC(verdict)}</p><h3>{L["s14_chap_title"]}</h3>{tl}<p class="small">{L["s14_cap"]}</p>'
    add("s14", "s14_t", body)

    # 15 transcript
    tp = "".join(f"<p>{ESC(p)}</p>" for p in json.loads((SITE / "scripts" / "transcript_para.json").read_text(encoding="utf-8"))[lang] if True) if (SITE / "scripts" / "transcript_para.json").exists() else ""
    body = f'<p class="small">{L["s15_p"]}</p><details class="script"><summary>{L["s15_sum"]}</summary><div id="scriptBody">{tp}</div></details>'
    add("s15", "s15_t", body, label=L["s15_t"])

    tochtml = f'<div class="toc-title">{ESC(L["toc_title"])}</div>' + "".join(f'<a href="#{sid}">{ESC(lbl)}</a>' for sid, lbl in toc)

    page = f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{ESC(L['h1a'])} {ESC(L['h1em'])} — TailRemote teardown</title>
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
    items = [("ko", "../" if cur != "ko" else ""), ("en", "../" if cur == "en" else ("en/" if cur == "ko" else "../en/")),
             ("zh", "../" if cur == "zh" else ("zh/" if cur == "ko" else "../zh/")),
             ("ja", "../" if cur == "ja" else ("ja/" if cur == "ko" else "../ja/"))]
    # normalize: from a locale page, ko is ../ ; own locale is ../<cur>/ ; others ../<l>/
    if cur == "ko":
        mapping = [("ko", ""), ("en", "en/"), ("zh", "zh/"), ("ja", "ja/")]
    else:
        mapping = [(l, "../" if l == "ko" else f"../{l}/") for l in ["ko", "en", "zh", "ja"]]
    labels = {"ko": "KO", "en": "EN", "zh": "中文", "ja": "日本語"}
    out = []
    for l, href in mapping:
        cls = ' class="on"' if l == cur else ""
        out.append(f'<a{cls} href="{href}">{labels[l]}</a>')
    return "".join(out)


VERDICT = {
    "ko": "코드/템플릿 렌더 99% · 3D 렌더 1% · AI 생성 0% — 신뢰도 0.63 (자동 분류, 참고용)",
    "en": "code/template render 99% · 3D render 1% · AI-generated 0% — confidence 0.63 (automatic, hint only)",
    "zh": "代码/模板渲染 99% · 3D 渲染 1% · AI 生成 0% —— 置信度 0.63（自动分类，仅供参考）",
    "ja": "コード/テンプレート描画 99% · 3D レンダー 1% · AI生成 0% — 信頼度 0.63（自動分類・参考値）",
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
