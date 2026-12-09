#!/usr/bin/env python3
"""creature-town 사이트 생성기 — 4개 로케일 + 2장의 SVG.

실행: python3 scripts/build.py
"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
TAG = "X / @windwavegreen2 → @rainxlh"
DATE = "2026.12.09"

# ---------------------------------------------------------------- 데이터
CURVE = [[0,1.0],[1,1.9],[2,2.6],[3,3.6],[4,4.8],[5,5.9],[6,6.5],[7,4.6],
         [8,2.3],[9,3.0],[10,3.6],[11,4.1],[12,3.3],[13,2.5],[14,1.8],[15,2.0]]
PALETTE = [("#faf9f8",28.2),("#343e55",23.2),("#75aed3",15.4),("#acd2e3",14.8),
           ("#6a8697",8.1),("#e0c298",7.1),("#96774c",3.2)]
FRAMES = [("f_0.2.jpg","00:00.2"),("f_2.5.jpg","00:02.5"),("f_5.0.jpg","00:05.0"),
          ("f_7.5.jpg","00:07.5"),("f_10.0.jpg","00:10.0"),("f_14.5.jpg","00:14.5")]

# ---------------------------------------------------------------- 번역
T = {
"ko": dict(
 lang="ko", toc_label="목차", title="15초 동안 얼굴이 계속 바뀌는 마을",
 kicker="X 클립 해부 · @windwavegreen2",
 h1=["15초,", "같은 마을.", "계속 바뀌는 얼굴."],
 lede="구도는 처음부터 끝까지 그대로인데, 등장인물의 눈·입·손이 1초 단위로 다른 모습으로 바뀝니다. 컷도 카메라 이동도 없는 15초 한 장면 — 무엇이 고정되고 무엇이 흔들리는지 프레임 단위로 쟀습니다.",
 meta=[("원본","@windwavegreen2 (green_2)<br>2026-12-06 · 좋아요 238"),
       ("공유","@rainxlh (허용환)<br>2026-12-07"),
       ("포맷","1280×720 · 24fps<br>15.04초 · 3.93Mbps")],
 s1="한눈에", s1l="이 클립의 숫자",
 kpis=[("15.04초","길이"),("361","프레임"),("1컷","편집"),("0.1px","카메라 이동")],
 s1p="편집 지점이 한 번도 없습니다. 영상 내내 같은 그림이 유지되고, 움직임은 전부 그림 안에서 일어납니다.",
 s2="장면 구성", s2p="화면은 세 층으로 겹쳐 있습니다. 뒤로 갈수록 어둡고, 앞으로 올수록 밝고 작습니다.",
 layers=[("배경","짙은 남색 언덕과 새벽빛 하늘. 흰 여백이 화면의 28%를 차지합니다."),
         ("중경","얼굴이 달린 파란 건물들. 창문이 눈처럼 빛나고, 간판에 &ldquo;8K&rdquo; 같은 글자가 붙어 있습니다."),
         ("전경","토끼형 아이들·검은 고양이 그림자·솜털 머리 생물이 빽빽하게 늘어섭니다. 키 차이가 곧 원근입니다.")],
 s2l="무엇이 보이나",
 inv=["토끼 귀를 한 작은 생물 12~14마리 — 각각 다른 옷과 눈",
      "귀가 뾰족한 검은 실루엣 2마리 (노란 눈만 빛남)",
      "얼굴 달린 건물 5~6채 — 창문이 격자로 늘어서 있음",
      "공중을 헤엄치는 물고기 다수 — 하늘에 떠 있음",
      "가로등·안테나·우편함 같은 생활 소품",
      "건물 간판의 글자 (8K 등) — 장식으로 쓰인 텍스트"],
 s2n="개체 수는 프레임마다 조금씩 다릅니다. 세는 순간에도 옆에서 하나가 새로 생깁니다.",
 s3="움직임", s3p="카메라가 움직이지 않는데 화면은 계속 변합니다. 프레임 사이 차이를 초 단위로 평균 내면 곡선이 하나 나옵니다.",
 s3c="프레임 간 변화량 (0~255 회색조 평균 절대차)",
 s3a="6초 부근에서 정점(6.5)을 찍고 다시 잦아듭니다. 시작(1.0)과 끝(1.8)은 조용하고, 중반에 표정과 팔이 가장 많이 흔들립니다.",
 s3b="카메라 이동은 사실상 0입니다(좌우 0.1px). 즉 변화는 전부 대상 자체의 변형입니다.",
 s4="AI 흔적", s4p="아래는 관찰이고, 생성 도구의 종류는 확정이 아닙니다.",
 s4l=["구도 고정 · 디테일 변형 — 같은 프레임을 유지한 채 얼굴만 다시 그려지는 패턴은 이미지→비디오 계열에서 자주 나옵니다.",
      "눈과 입의 불일치 — 같은 인물의 눈 색이 프레임마다 달라집니다.",
      "군중 밀도의 미세 변동 — 개체가 나타났다 사라집니다.",
      "텍스트가 그림처럼 녹아 있음 — 간판 글자가 판독 가능한 글자가 아니라 형태만 닮았습니다."],
 s4n="rea-video의 자동 판정은 &lsquo;AI 생성 100%&rsquo;·신뢰도 42%였습니다. 픽셀 통계만 쓰는 판정이라 확정 근거로 쓰지 않고, 위 관찰과 함께 읽어야 합니다.",
 s5="색", s5l="팔레트 7색 (중간 프레임 기준)",
 s5p="흰 여백 28% 위에 남색 23%가 얹히고, 나머지를 하늘색 두 단계가 나눠 가집니다. 따뜻한 색은 10% 남짓 — 그래서 전체가 차갑고 조용해 보입니다.",
 s5b="평균 밝기 168 / 대비(표준편차) 71 — 밝은 배경에 어두운 실루엣이 얹힌 고대비 구성입니다.",
 s6="기술 스펙", s6l="파일과 스트림",
 spec=[("컨테이너","MP4"),("영상","H.264 · 1280×720 · 24fps"),
       ("비트레이트","3.93 Mbps"),("길이","15.042초 · 361프레임"),
       ("오디오","AAC · 48kHz · 스테레오"),("음량","평균 −39.3 dB · 최대 −26.3 dB"),
       ("크기","7.05 MB")],
 s6p="오디오는 거의 들리지 않을 만큼 작습니다. 음악이 깔려 있지만 평균 음량이 −39dB라 사실상 앰비언트에 가깝습니다.",
 s7="원본과 출처", s7p="영상 파일은 이 사이트에 올리지 않았습니다. 원본 게시물에서 직접 보실 수 있습니다.",
 s7l=["원본 게시물 — @windwavegreen2","공유 게시물 — @rainxlh"],
 s7n="프레임 이미지는 분석 목적으로 인용했습니다. 수치·색·변화량은 모두 이 파일을 직접 측정한 값입니다.",
 foot=["원본: @windwavegreen2 → @rainxlh", "측정: ffmpeg · OpenCV · rea-video · "+DATE],
 toc=["한눈에","장면 구성","움직임","AI 흔적","색","기술 스펙","원본과 출처"],
),
"en": dict(
 lang="en", toc_label="Contents", title="A town whose faces change every second",
 kicker="X clip teardown · @windwavegreen2",
 h1=["15 seconds,","one town,","faces that never settle."],
 lede="The composition never moves, yet the eyes, mouths and hands of the characters are redrawn every second. One unbroken shot with no camera move — so we measured, frame by frame, what stays fixed and what drifts.",
 meta=[("Source","@windwavegreen2 (green_2)<br>2026-12-06 · 238 likes"),
       ("Shared by","@rainxlh<br>2026-12-07"),
       ("Format","1280×720 · 24fps<br>15.04s · 3.93Mbps")],
 s1="At a glance", s1l="The numbers",
 kpis=[("15.04s","length"),("361","frames"),("1 shot","cuts"),("0.1px","camera move")],
 s1p="There is not a single edit. The same picture holds for the whole clip and all motion happens inside it.",
 s2="Scene construction", s2p="The frame stacks three layers: darker behind, brighter and smaller in front.",
 layers=[("Backdrop","Deep navy hills under a pale dawn sky. White negative space is 28% of the frame."),
         ("Midground","Blue buildings with faces. Windows glow like eyes and the signs carry lettering such as &ldquo;8K&rdquo;."),
         ("Foreground","A dense row of rabbit-like children, black cat-eared silhouettes and fluffy-haired creatures. Their size is the perspective.")],
 s2l="What is on screen",
 inv=["12–14 small rabbit-eared creatures — each with its own clothes and eyes",
      "2 black silhouettes with pointed ears (only the yellow eyes glow)",
      "5–6 buildings with faces — windows laid out in grids",
      "Many fish swimming through the air — floating above the town",
      "Street furniture: lamps, antennas, post boxes",
      "Lettering on the signs (8K and others) — text used as decoration"],
 s2n="The count changes from frame to frame. Even while you count, another one appears beside it.",
 s3="Motion", s3p="The camera does not move, yet the picture never stops changing. Averaging the frame-to-frame difference per second gives one curve.",
 s3c="Frame-to-frame change (mean absolute difference, 0–255 grey)",
 s3a="It peaks around six seconds (6.5) and settles again. Start (1.0) and end (1.8) are calm; in the middle the faces and arms shake the most.",
 s3b="Camera movement is effectively zero (0.1px horizontally). Every change belongs to the subjects themselves.",
 s4="Signs of generation", s4p="These are observations; the model that produced it is not confirmed.",
 s4l=["Fixed composition, mutating detail — keeping the frame while redrawing only the faces is a familiar image-to-video pattern.",
      "Eyes and mouths disagree — the same character's eye colour changes between frames.",
      "Crowd density drifts — individuals appear and disappear.",
      "Text dissolves into shapes — the sign lettering resembles letters without being readable ones."],
 s4n="rea-video's automatic verdict was &lsquo;AI-generated 100%&rsquo; at 42% confidence. It reads pixel statistics only, so treat it as a hint to be read alongside the observations above, not as proof.",
 s5="Colour", s5l="Seven-colour palette (mid frame)",
 s5p="23% navy sits on 28% white, and two steps of blue split most of the rest. Warm tones take barely 10% — which is why the whole frame reads cold and quiet.",
 s5b="Mean luma 168, contrast (standard deviation) 71 — dark silhouettes over a bright backdrop.",
 s6="Specs", s6l="File and streams",
 spec=[("Container","MP4"),("Video","H.264 · 1280×720 · 24fps"),
       ("Bitrate","3.93 Mbps"),("Length","15.042s · 361 frames"),
       ("Audio","AAC · 48kHz · stereo"),("Level","−39.3 dB mean · −26.3 dB peak"),
       ("Size","7.05 MB")],
 s6p="The audio is almost inaudible. A music bed is there, but at −39 dB average it works as ambience.",
 s7="Source and credit", s7p="The video file is not hosted here. Watch it at the original post.",
 s7l=["Original post — @windwavegreen2","Shared post — @rainxlh"],
 s7n="Frames are quoted for analysis. Every number, colour and delta was measured on this file.",
 foot=["Source: @windwavegreen2 → @rainxlh", "Measured with ffmpeg · OpenCV · rea-video · "+DATE],
 toc=["Overview","Scene","Motion","Generation","Colour","Specs","Source"],
),
"zh": dict(
 lang="zh", toc_label="目录", title="15 秒里脸一直在变的村庄",
 kicker="X 片段拆解 · @windwavegreen2",
 h1=["15 秒，","同一座村庄，","不断变换的脸。"],
 lede="构图从第一帧到最后一帧没动，但角色的眼睛、嘴和手每秒都换成另一种样子。没有剪辑、没有运镜的 15 秒一个镜头——我们逐帧量了什么是固定的、什么在漂移。",
 meta=[("原帖","@windwavegreen2 (green_2)<br>2026-12-06 · 238 赞"),
       ("转发","@rainxlh<br>2026-12-07"),
       ("格式","1280×720 · 24fps<br>15.04 秒 · 3.93Mbps")],
 s1="一眼看", s1l="这个片段的数字",
 kpis=[("15.04 秒","时长"),("361","帧"),("1 个镜头","剪辑"),("0.1px","运镜")],
 s1p="全片没有一次剪辑。画面始终是同一张，所有运动都发生在画里。",
 s2="画面构成", s2p="画面叠了三层：越往后越暗，越往前越亮、越小。",
 layers=[("背景","深藏青色的山丘和清晨的天光。白色留白占画面 28%。"),
         ("中景","长着脸的蓝色建筑。窗户像眼睛一样发光，招牌上写着 &ldquo;8K&rdquo; 之类的字。"),
         ("前景","兔耳小孩、黑色尖耳剪影、绒毛头生物排成一片。大小差别就是景深。")],
 s2l="画面里有什么",
 inv=["12~14 只兔耳小生物——每只衣服和眼睛都不同",
      "2 只黑色尖耳剪影（只有黄色眼睛发亮）",
      "5~6 栋长着脸的建筑——窗户排成网格",
      "大量在空中游动的鱼——浮在村庄上方",
      "路灯、天线、邮筒之类的生活道具",
      "招牌上的文字（8K 等）——作为装饰的字形"],
 s2n="每一帧的数量都略有不同。你数的同时，旁边又冒出一只。",
 s3="运动", s3p="镜头不动，画面却一直在变。把帧间差异按秒平均，会得到一条曲线。",
 s3c="帧间变化量（0~255 灰度平均绝对差）",
 s3a="在第 6 秒附近达到峰值（6.5）后回落。开头（1.0）和结尾（1.8）安静，中段表情和手臂抖得最多。",
 s3b="运镜基本为零（水平 0.1px）。也就是说变化全部来自对象本身。",
 s4="生成痕迹", s4p="以下是观察，具体用的生成工具无法确认。",
 s4l=["构图固定、细节变形——保留同一帧只重画脸，是图生视频常见的模式。",
      "眼睛和嘴对不上——同一角色的眼睛颜色每帧都在变。",
      "人群密度漂移——个体出现又消失。",
      "文字融成图形——招牌上像字，但读不出具体的字。"],
 s4n="rea-video 的自动判定是&ldquo;AI 生成 100%&rdquo;、置信度 42%。它只看像素统计，不能当作结论，要和上面的观察一起读。",
 s5="色彩", s5l="七色调色板（中间帧）",
 s5p="28% 的白上压着 23% 的藏青，其余大多由两种蓝分担。暖色只占一成多一点——所以整幅画看起来冷而安静。",
 s5b="平均亮度 168 / 对比度（标准差）71——亮背景上压着深色剪影。",
 s6="技术规格", s6l="文件与码流",
 spec=[("容器","MP4"),("视频","H.264 · 1280×720 · 24fps"),
       ("码率","3.93 Mbps"),("时长","15.042 秒 · 361 帧"),
       ("音频","AAC · 48kHz · 立体声"),("音量","平均 −39.3 dB · 峰值 −26.3 dB"),
       ("大小","7.05 MB")],
 s6p="音频小到几乎听不见。铺了音乐，但平均 −39dB，实际接近环境音。",
 s7="原帖与来源", s7p="本页不托管视频文件，请到原帖观看。",
 s7l=["原帖 — @windwavegreen2","转发 — @rainxlh"],
 s7n="帧图用于分析引用。所有数字、颜色和变化量都是对这个文件实测的结果。",
 foot=["来源：@windwavegreen2 → @rainxlh", "测量：ffmpeg · OpenCV · rea-video · "+DATE],
 toc=["一眼看","画面构成","运动","生成痕迹","色彩","技术规格","原帖与来源"],
),
"ja": dict(
 lang="ja", toc_label="目次", title="15 秒のあいだ顔が変わり続ける村",
 kicker="X クリップ解剖 · @windwavegreen2",
 h1=["15 秒、","同じ村、","変わり続ける顔。"],
 lede="構図は最初から最後まで同じなのに、登場人物の目・口・手は 1 秒ごとに別の姿に描き直されます。カットもカメラ移動もない 15 秒の 1 ショット — 何が固定され、何が揺れているのかをフレーム単位で測りました。",
 meta=[("原典","@windwavegreen2 (green_2)<br>2026-12-06 · 238 いいね"),
       ("共有","@rainxlh<br>2026-12-07"),
       ("形式","1280×720 · 24fps<br>15.04 秒 · 3.93Mbps")],
 s1="ひと目で", s1l="このクリップの数字",
 kpis=[("15.04 秒","長さ"),("361","フレーム"),("1 カット","編集"),("0.1px","カメラ移動")],
 s1p="編集点は一度もありません。同じ絵が最後まで保たれ、動きはすべて絵の中で起きます。",
 s2="画面の構成", s2p="画面は三層に重なっています。奥ほど暗く、手前ほど明るく小さい。",
 layers=[("背景","濃い紺の丘と明け方の空。白い余白が画面の 28% を占めます。"),
         ("中景","顔のついた青い建物。窓が目のように光り、看板に「8K」などの文字が入ります。"),
         ("前景","ウサギ耳の子どもたち、黒い猫耳のシルエット、綿毛頭の生き物が隙間なく並びます。大きさの差がそのまま奥行きです。")],
 s2l="画面にあるもの",
 inv=["ウサギ耳の小さな生き物 12〜14 体 — 服も目もそれぞれ違う",
      "尖った耳の黒いシルエット 2 体（黄色い目だけが光る）",
      "顔のついた建物 5〜6 棟 — 窓が格子状に並ぶ",
      "宙を泳ぐ魚が多数 — 村の上に浮かぶ",
      "街灯・アンテナ・ポストなどの生活道具",
      "看板の文字（8K など）— 装飾としてのテキスト"],
 s2n="数はフレームごとに少しずつ違います。数えている最中にも、隣に一匹増えます。",
 s3="動き", s3p="カメラは動かないのに画面は変わり続けます。フレーム間の差を秒ごとに平均すると、一本の曲線になります。",
 s3c="フレーム間の変化量（0〜255 グレースケール平均絶対差）",
 s3a="6 秒あたりでピーク（6.5）をつけ、また落ち着きます。始まり（1.0）と終わり（1.8）は静かで、中盤に表情と腕がいちばん揺れます。",
 s3b="カメラ移動は実質ゼロ（左右 0.1px）。変化はすべて対象そのものの変形です。",
 s4="生成の痕跡", s4p="以下は観察で、生成ツールの特定ではありません。",
 s4l=["構図固定・ディテール変形 — 同じフレームを保ったまま顔だけ描き直すのは、画像→動画でよく見るパターンです。",
      "目と口の不一致 — 同じ人物の目の色がフレームごとに変わります。",
      "群衆密度の揺れ — 個体が現れては消えます。",
      "文字が図形に溶ける — 看板は字の形をしているが、読める字ではありません。"],
 s4n="rea-video の自動判定は「AI 生成 100%」・信頼度 42% でした。ピクセル統計だけの判定なので結論にはせず、上の観察と併せて読むべきものです。",
 s5="色", s5l="7 色のパレット（中間フレーム）",
 s5p="28% の白の上に 23% の紺が乗り、残りの大半を 2 段階の青が分け合います。暖色は 1 割ほど — だから全体が冷たく静かに見えます。",
 s5b="平均輝度 168 / コントラスト（標準偏差）71 — 明るい背景に濃いシルエットが乗る高コントラスト。",
 s6="技術仕様", s6l="ファイルとストリーム",
 spec=[("コンテナ","MP4"),("映像","H.264 · 1280×720 · 24fps"),
       ("ビットレート","3.93 Mbps"),("長さ","15.042 秒 · 361 フレーム"),
       ("音声","AAC · 48kHz · ステレオ"),("音量","平均 −39.3 dB · 最大 −26.3 dB"),
       ("サイズ","7.05 MB")],
 s6p="音はほとんど聞こえません。音楽は敷かれていますが、平均 −39dB で実質アンビエンスです。",
 s7="原典と出典", s7p="動画ファイルはこのサイトに置いていません。原典の投稿でご覧ください。",
 s7l=["原典の投稿 — @windwavegreen2","共有の投稿 — @rainxlh"],
 s7n="フレーム画像は分析目的で引用しました。数値・色・変化量はすべてこのファイルを実測した値です。",
 foot=["原典：@windwavegreen2 → @rainxlh", "計測：ffmpeg · OpenCV · rea-video · "+DATE],
 toc=["ひと目で","画面の構成","動き","生成の痕跡","色","技術仕様","原典と出典"],
),
}


def esc(s):
    return s


def svg_curve(lang):
    """프레임 간 변화량 꺾은선."""
    W, H, L, B = 1160, 360, 64, 56
    maxv = 7.0
    px = lambda i: L + (W - L - 24) * i / (len(CURVE) - 1)
    py = lambda v: H - B - (H - B - 28) * v / maxv
    pts = " ".join(f"{px(i):.1f},{py(v):.1f}" for i, (_, v) in enumerate(CURVE))
    area = f"{px(0):.1f},{H-B} " + pts + f" {px(len(CURVE)-1):.1f},{H-B}"
    grid = "".join(f'<line x1="{L}" y1="{py(g):.1f}" x2="{W-24}" y2="{py(g):.1f}" stroke="#e6e1d8"/>'
                   for g in (0, 2, 4, 6))
    ylab = "".join(f'<text x="{L-14}" y="{py(g)+4:.1f}" text-anchor="end" font-size="13" fill="#8a8378">{g}</text>'
                   for g in (0, 2, 4, 6))
    labs = "".join(f'<text x="{px(i):.1f}" y="{H-B+24}" text-anchor="middle" font-size="13" fill="#8a8378">{t}</text>'
                   for i, (t, _) in enumerate(CURVE) if t % 2 == 0)
    dots = "".join(f'<circle cx="{px(i):.1f}" cy="{py(v):.1f}" r="3.2" fill="#1c1a17"/>'
                   for i, (_, v) in enumerate(CURVE))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img">
<rect width="{W}" height="{H}" fill="#faf8f4"/>
{grid}
<polygon points="{area}" fill="#1c1a17" fill-opacity=".07"/>
<polyline points="{pts}" fill="none" stroke="#1c1a17" stroke-width="2.4" stroke-linejoin="round"/>
{dots}
{ylab}
{labs}
<circle cx="{px(6):.1f}" cy="{py(6.5):.1f}" r="6" fill="none" stroke="#c2410c" stroke-width="1.6"/>
<text x="{px(6):.1f}" y="{py(6.5)-16:.1f}" text-anchor="middle" font-size="13" font-weight="600" fill="#c2410c">6.5</text>
<text x="{W-24}" y="{H-B+24}" text-anchor="end" font-size="13" fill="#8a8378">sec</text>
</svg>'''


def svg_palette(lang):
    """팔레트 가로 막대."""
    W, H = 1160, 150
    x = 0
    bars, labels = [], []
    for hexv, pct in PALETTE:
        w = (W - 0) * pct / 100.0
        bars.append(f'<rect x="{x:.1f}" y="0" width="{w:.1f}" height="86" fill="{hexv}"/>')
        if pct >= 14:
            ink = "#1c1a17" if hexv in ("#faf9f8", "#acd2e3", "#e0c298") else "#f7f4ee"
            labels.append(f'<text x="{x+w/2:.1f}" y="52" text-anchor="middle" font-size="15" '
                          f'font-weight="600" fill="{ink}">{hexv} · {pct:g}%</text>')
        x += w
    rest = [p for p in PALETTE if p[1] < 14]
    small = "".join(f'<rect x="{i*220}" y="104" width="14" height="14" fill="{h}"/>'
                    f'<text x="{i*220+22}" y="116" font-size="14" fill="#6f6a61">{h} · {p:g}%</text>'
                    for i, (h, p) in enumerate(rest))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img">'
            f'<rect width="{W}" height="{H}" fill="#faf8f4"/>' + "".join(bars) + "".join(labels) + small + '</svg>')


def page(L, lang):
    t = T[lang]
    pre = "" if lang == "ko" else "../"
    nav = "".join(f'<a href="#s{i+1}">{n}</a>' for i, n in enumerate(t["toc"]))
    kpi = "".join(f'<div class="kpi"><span class="v">{v}</span><span class="k">{k}</span></div>' for v, k in t["kpis"])
    meta = "".join(f'<dt>{k}</dt><dd>{v}</dd>' for k, v in t["meta"])
    layers = "".join(f'<div class="layer"><h3>{a}</h3><p>{b}</p></div>' for a, b in t["layers"])
    inv = "".join(f"<li>{i}</li>" for i in t["inv"])
    signs = "".join(f"<li>{i}</li>" for i in t["s4l"])
    spec = "".join(f"<tr><th>{a}</th><td>{b}</td></tr>" for a, b in t["spec"])
    frames = "".join(
        f'<figure><img src="{pre}assets/frames/{f}" alt="{ts}"><figcaption><span class="t">{ts}</span></figcaption></figure>'
        for f, ts in FRAMES)
    links = f'''<p><a class="btn" href="https://x.com/windwavegreen2/status/2129492649715568978" target="_blank" rel="noopener">{t["s7l"][0]}</a>
  <a class="btn ghost" href="https://x.com/rainxlh/status/2129946778946711661" target="_blank" rel="noopener">{t["s7l"][1]}</a></p>'''

    return f'''<!doctype html>
<html lang="{t["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t["title"]}</title>
<meta name="description" content="{t["lede"][:120]}">
<meta property="og:title" content="{t["title"]}">
<meta property="og:image" content="{pre}assets/frames/f_5.0.jpg">
<link rel="stylesheet" href="{pre}styles.css">
<link rel="alternate" hreflang="ko" href="https://dogebi.github.io/creature-town/">
<link rel="alternate" hreflang="en" href="https://dogebi.github.io/creature-town/en/">
<link rel="alternate" hreflang="zh" href="https://dogebi.github.io/creature-town/zh/">
<link rel="alternate" hreflang="ja" href="https://dogebi.github.io/creature-town/ja/">
</head>
<body>
<div class="topbar"><div class="wrap">
  <span>{t["kicker"]}</span>
  <span class="right"><span class="langs">
    <a href="{pre}"{ ' class="on"' if lang=="ko" else ''}>KO</a>
    <a href="{pre}en/"{ ' class="on"' if lang=="en" else ''}>EN</a>
    <a href="{pre}zh/"{ ' class="on"' if lang=="zh" else ''}>中文</a>
    <a href="{pre}ja/"{ ' class="on"' if lang=="ja" else ''}>日本語</a>
  </span></span>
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
  <div class="kpis">{kpi}</div><p>{t["s1p"]}</p></section>

<section id="s2"><h2><span class="num">02</span>{t["s2"]}</h2>
  <p>{t["s2p"]}</p>
  <div class="layers">{layers}</div>
  <h3>{t["s2l"]}</h3><ul class="inv">{inv}</ul>
  <p class="small">{t["s2n"]}</p>
  <div class="gallery">{frames}</div></section>

<section id="s3"><h2><span class="num">03</span>{t["s3"]}</h2>
  <p>{t["s3p"]}</p>
  <figure class="chart"><img src="{pre}assets/svg/curve-{lang}.svg" alt="{t["s3c"]}">
    <figcaption>{t["s3c"]}</figcaption></figure>
  <p>{t["s3a"]}</p><p class="small">{t["s3b"]}</p></section>

<section id="s4"><h2><span class="num">04</span>{t["s4"]}</h2>
  <p>{t["s4p"]}</p><ul class="obs">{signs}</ul>
  <p class="note">{t["s4n"]}</p></section>

<section id="s5"><h2><span class="num">05</span>{t["s5"]}</h2>
  <h3>{t["s5l"]}</h3>
  <figure class="chart"><img src="{pre}assets/svg/palette-{lang}.svg" alt="{t["s5l"]}"></figure>
  <p>{t["s5p"]}</p><p class="small">{t["s5b"]}</p></section>

<section id="s6"><h2><span class="num">06</span>{t["s6"]}</h2>
  <table class="spec"><tbody>{spec}</tbody></table><p class="small">{t["s6p"]}</p></section>

<section id="s7"><h2><span class="num">07</span>{t["s7"]}</h2>
  <p>{t["s7p"]}</p>{links}<p class="small">{t["s7n"]}</p></section>

</main></div>

<footer><div class="wrap"><div>{t["foot"][0]}</div><div>{t["foot"][1]}</div></div></footer>
</body></html>
'''


def main():
    for lang in T:
        d = ROOT if lang == "ko" else ROOT / lang
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(page(None, lang), encoding="utf-8")
        print("wrote", d / "index.html")
    sd = ROOT / "assets" / "svg"
    sd.mkdir(parents=True, exist_ok=True)
    for lang in T:
        (sd / f"curve-{lang}.svg").write_text(svg_curve(lang), encoding="utf-8")
        (sd / f"palette-{lang}.svg").write_text(svg_palette(lang), encoding="utf-8")
    print("svg:", len(list(sd.glob("*.svg"))))


if __name__ == "__main__":
    main()
