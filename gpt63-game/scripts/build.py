#!/usr/bin/env python3
"""gpt63-game — GPT-6.3 아스트라 일본 골목 데모 해부 노트, 4개 언어.

    python3 scripts/build.py
"""
import pathlib, json, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
VIDEO = "F-zxapuRPiE"
DATE = "2026.12.15"
CHANNEL = "코드깎는노인"

# --- numbers read off the video (narration + on-screen slides) -------------
CMP = {
 "ko": [
  ["도구", "Codex", "Claude Code", "Antigravity"],
  ["이미지 생성", "OpenAI 이미지젠을 직접 호출", "Codex 이미지젠에 위탁하도록 지시", "Antigravity 자체 도구"],
  ["빛", "간접광 3번 바운스 + 반사 + 공기 중 산란", "광선 추적, 왼쪽 햇빛·긴 그림자 잘 살림", "지금 화면 안에서만 반사·간접광 계산"],
  ["형상", "돌 하나까지 코드로 직접", "단순 도형 약 5,000개", "—"],
  ["재질", "실사 사진 텍스처 중심 (+ 포스터·간판은 이미지젠)", "이미지 생성 그림", "이미지 생성 그림"],
  ["지적된 약점", "—", "간판 글자가 거꾸로, 가로줄 렌즈 플레어 잦음", "가게 안쪽이 너무 밝은 주황, 비슷한 가게 반복, 해 방향 불명확, 요청에 없던 젖은 바닥"],
  ["소리", "발소리·물소리까지 따로 제작 (셋 중 유일)", "없음", "없음"],
  ["해상도", "4K 3840px (셋 중 최대)", "—", "—"],
 ],
 "en": [
  ["Tool", "Codex", "Claude Code", "Antigravity"],
  ["Image gen", "calls OpenAI image gen itself", "told to delegate to Codex image gen", "Antigravity's own tool"],
  ["Light", "3-bounce indirect + reflections + air scattering", "ray traced; low left sun and long shadows well done", "reflections and bounce only inside the current frame"],
  ["Geometry", "every stone written in code", "about 5,000 simple primitives", "—"],
  ["Materials", "mostly real photo textures (+ image gen for posters/signs)", "generated images", "generated images"],
  ["Criticism", "—", "sign lettering mirrored, horizontal lens flares too often", "shop interiors too bright orange, similar shops repeat, sunset direction unclear, wet ground not requested"],
  ["Audio", "footsteps and water recorded as separate audio (only one)", "none", "none"],
  ["Resolution", "4K 3840 px (largest of the three)", "—", "—"],
 ],
 "zh": [
  ["工具", "Codex", "Claude Code", "Antigravity"],
  ["图像生成", "自己调用 OpenAI 图像生成", "被要求委托 Codex 图像生成", "Antigravity 自带工具"],
  ["光", "间接光 3 次弹射 + 反射 + 空气散射", "光线追踪，左侧低角度阳光与长影处理得好", "只在当前画面内计算反射与间接光"],
  ["几何", "连一块铺路石都用代码写", "约 5,000 个简单几何体", "—"],
  ["材质", "以实拍照片贴图为主（海报·招牌用图像生成）", "生成图", "生成图"],
  ["被指出的问题", "—", "招牌文字镜像，横向镜头光斑出现频繁", "店内过亮的橙色，相似店铺重复，落日方向不明，湿润地面是提示词没有的"],
  ["声音", "另做了脚步声与水声（三者中唯一）", "无", "无"],
  ["分辨率", "4K 3840px（三者中最大）", "—", "—"],
 ],
 "ja": [
  ["ツール", "Codex", "Claude Code", "Antigravity"],
  ["画像生成", "OpenAI 画像生成を自分で呼ぶ", "Codex の画像生成に委ねるよう指示", "Antigravity 自前のツール"],
  ["光", "間接光 3 バウンス + 反射 + 大気散乱", "レイトレース、左の低い太陽と長い影は良く表現", "今の画面内だけで反射・間接光を計算"],
  ["形状", "石ころまでコードで記述", "単純な図形 約 5,000 個", "—"],
  ["質感", "実写写真テクスチャ中心（ポスター・看板は画像生成）", "生成画像", "生成画像"],
  ["指摘された弱点", "—", "看板の文字が鏡文字、横方向のレンズフレアが多い", "店内が明るすぎるオレンジ、似た店の繰り返し、夕日の方向が不明、濡れた床は指示になかった"],
  ["音", "足音と水音を別に制作（3 モデルで唯一）", "なし", "なし"],
  ["解像度", "4K 3840px（3 つの中で最大）", "—", "—"],
 ],
}

GAME = {
 "ko": [
  ["무엇을", "영상 렌더링", "브라우저 게임"],
  ["한 장 그리는 시간", "오래 걸려도 됨 (4K 1장에 13번 샘플)", "1초에 수십 장, 즉시"],
  ["간접광·그림자", "렌더링 전에 한 번 계산해 저장", "미리 계산한 파일을 불러옴"],
  ["반사", "광선을 따라가 계산", "골목 구간마다 미리 그려둔 그림"],
  ["실시간 계산", "전부", "시점·바람에 흔들리는 잎·노인의 움직임"],
 ],
 "en": [
  ["What", "video render", "browser game"],
  ["Time per frame", "can take long (13 samples per 4K frame)", "dozens per second, immediate"],
  ["Bounce light and shadows", "computed once before rendering, saved", "loaded from baked files"],
  ["Reflections", "traced along the ray", "pre-drawn images per alley segment"],
  ["Real-time work", "everything", "viewpoint, wind-blown leaves, the old man's movement"],
 ],
 "zh": [
  ["对象", "视频渲染", "浏览器游戏"],
  ["每帧耗时", "可以很慢（4K 一帧采样 13 次）", "每秒数十帧，即时"],
  ["间接光与阴影", "渲染前算一次并存盘", "读取预计算文件"],
  ["反射", "沿光线追踪计算", "每个巷段预先画好的图"],
  ["实时计算", "全部", "视角、随风摆动的树叶、老人的动作"],
 ],
 "ja": [
  ["対象", "映像レンダリング", "ブラウザゲーム"],
  ["1 フレームの時間", "長くてよい（4K 1 枚に 13 サンプル）", "毎秒数十枚、即時"],
  ["間接光と影", "レンダリング前に一度計算して保存", "事前計算ファイルを読み込む"],
  ["反射", "光線をたどって計算", "路地の区間ごとに事前に描いた絵"],
  ["リアルタイム計算", "すべて", "視点、風に揺れる葉、老人の動き"],
 ],
}

WHY = {
 "ko": [
  ["모델", "무엇을 했나", "결과에 준 영향"],
  ["Claude Opus 5.5", "광선 추적은 했지만 골목을 단순 도형 약 5,000개로 지음", "건물이 각져 보임"],
  ["Gemini Neon", "반사·간접광을 현재 카메라에 보이는 한 장 안에서만 계산", "화면 밖 벽·하늘의 빛이 빠짐"],
  ["셋 모두", "GPT는 실사 사진 텍스처, 나머지 둘은 이미지 생성 그림", "화면 대부분을 덮는 벽·바닥 질감 차이"],
  ["저자 해석", "클로드·제미나이에게만 이미지 생성 도구를 쓰라는 한 줄을 더 넣음", "비교 조건이 100% 같지는 않음"],
 ],
 "en": [
  ["Model", "What it did", "Effect on the result"],
  ["Claude Opus 5.5", "ray traced, but built the alley from about 5,000 simple primitives", "buildings look angular"],
  ["Gemini Neon", "reflections and bounce computed only inside the current camera frame", "light from walls and sky outside the frame is lost"],
  ["All three", "GPT used real photo textures, the other two generated images", "materials covering most of the screen differ"],
  ["Author's own note", "an extra line told Claude and Gemini to use image generation", "the comparison was not 100% identical"],
 ],
 "zh": [
  ["模型", "做了什么", "对结果的影响"],
  ["Claude Opus 5.5", "做了光线追踪，但用约 5,000 个简单几何体搭巷子", "建筑显得棱角分明"],
  ["Gemini Neon", "反射与间接光只在当前镜头这一帧内计算", "画面外的墙和天空的光算不进去"],
  ["三者", "GPT 用实拍照片贴图，另两个用生成图", "覆盖画面大部分的墙地材质不同"],
  ["作者说明", "只给 Claude、Gemini 多加了一句「用图像生成工具」", "比较条件并非完全相同"],
 ],
 "ja": [
  ["モデル", "やったこと", "結果への影響"],
  ["Claude Opus 5.5", "レイトレースはしたが、路地を約 5,000 個の単純図形で構築", "建物が角ばって見える"],
  ["Gemini Neon", "反射と間接光を今のカメラに映る 1 枚の中だけで計算", "画面外の壁や空からの光が入らない"],
  ["3 つとも", "GPT は実写写真テクスチャ、他 2 つは生成画像", "画面の大半を覆う壁・床の質感が違う"],
  ["作者の補足", "Claude と Gemini にだけ画像生成ツールを使えという一行を足した", "比較条件は完全に同一ではない"],
 ],
}

T = {
"ko": {
 "title": "GPT-6.3, 일본 골목을 3,400줄로 그리다 — 영상 해부 노트",
 "desc": "GPT-6.3 Astra가 렌더러를 직접 짜서 4K 960장으로 만든 일본 골목, 같은 프롬프트로 비교한 클로드 오퍼스 5.5·제미나이 네온, 그리고 그 골목을 WebGL2 게임으로 걸어 다니게 만든 과정.",
 "kicker": "영상 해부 노트 · 데모 분석",
 "h1a": "일본 골목 하나를", "h1b": "3,400줄로 그렸다", "h1e": "아스트라의 렌더러",
 "lede": "유튜버 '코드깎는노인'이 X에 돌던 프롬프트 하나를 GPT-6.3 아스트라에 넣고, 작업 시간 2시간을 주고 잤다. 일어나니 노을 지는 일본 골목이 40초 영상으로 나와 있었고, 같은 골목을 웹 브라우저에서 WASD로 걸어 다닐 수도 있었습니다. 프롬프트의 핵심은 \"기존 영상 프로그램을 쓰지 말고, C++나 러스트로 GPU를 쓰는 프로그램을 처음부터 직접 짜라\"였습니다. 영상은 렌더러 약 3,400줄 — 셰이더 포함 — 위에서 돌았습니다.",
 "meta": {"src": "원본", "pub": "공개", "sub": "대상"},
 "subjects": "GPT-6.3 Astra · Codex · Claude Opus 5.5 · Gemini Neon",
 "toc": [["s1","한 줄 결론"],["s2","무엇을 시켰나"],["s3","세 모델 비교"],["s4","렌더러를 직접 짰다"],["s5","빛: 세 번 튕기는 간접광"],["s6","카메라와 960장"],["s7","영상이 게임이 되기까지"],["s8","차이는 어디서 났나"],["s9","정리와 한계"],["script","대본"]],
 "s1": {"h":"한 줄 결론",
   "p":"이 영상의 핵심은 \"AI가 그림을 잘 그린다\"가 아니라 \"AI가 렌더러를 직접 짜고, 그 렌더러 안에서 장면을 코드로 지었다\"입니다. 비교 대상인 클로드 오퍼스 5.5와 제미나이 네온도 같은 프롬프트로 상당한 결과를 냈지만, 세 모델 중 유일하게 소리까지 따로 만들고 가장 큰 4K 해상도로 뽑은 쪽이 GPT-6.3 아스트라였습니다. 저자는 이 판단이 \"제가 보기에는\"이라는 주관임을 분명히 밝힙니다.",
   "k":[["3,400줄","C++ + 셰이더로 직접 짠 렌더러"],["960장","40초 영상용 4K 프레임"],["13번","한 프레임을 나눠 그리는 횟수 (모션 블러)"],["18코어","GPU 없이 CPU로 그래픽카드를 흉내"]],
   "note":"수치는 영상 내레이션과 화면 자막에서 읽었습니다."},
 "s2": {"h":"무엇을 시켰나 — 프롬프트 한 장, 작업 시간 2시간",
   "p":"프롬프트는 X의 도미닉 쿤델이 올린 것을 그대로 썼습니다. 내용은 기존 영상 제작 프로그램 대신 C++이나 러스트로 GPU를 활용해 영상을 만드는 프로그램 자체를 처음부터 개발하라, 빛의 반사와 카메라 렌즈 효과까지 사실적으로 구현하라, 그리고 얼마 동안 작업할지까지 적으라는 요청이었습니다. 원래 요청은 노을 지는 숲길을 운전석에서 바라보며 달리는 40초짜리 영상이었습니다.",
   "p2":"저자는 같은 프롬프트에서 장면만 바꿔 일본 골목을 걷는 모습으로, 작업 시간은 2시간으로 주고 잤습니다. 결과물과 함께 남은 중간 산출물은 코드와 이미지 파일이었습니다. 바닥·벽·기와·자갈의 반복되는 재질은 코드로 만들고, 포스터처럼 그림이 들어가는 부분은 코덱스의 이미지 생성 기능으로 만들었습니다. 그런데 프롬프트에는 이미지 생성 이야기가 없었습니다 — 모델이 스스로 필요하다고 판단해 쓴 것입니다."},
 "s3": {"h":"세 모델 비교 — 같은 프롬프트, 다른 도구",
   "p":"같은 프롬프트를 클로드 오퍼스 5.5(Claude Code)와 제미나이 네온(Antigravity)에게도 줬습니다. 이미지 생성이 필요한 부분은 클로드에게는 \"코덱스 이미지젠을 쓰라\"고 한 줄을 더했고, 제미나이는 자체 도구를 썼습니다. 결과는 세 모델 모두 골목을 만들어 냈지만 질감과 빛에서 차이가 났습니다.",
   "th": CMP["ko"][0],
   "tr": CMP["ko"][1:],
   "figs": [["gpt.jpg","GPT-6.3 아스트라가 만든 골목 (20초 지점)","0:00:20","영상 캡처"],["gemini.jpg","제미나이 네온의 골목 — 젖은 듯한 바닥과 등불 반사","0:04:10","영상 캡처"]],
   "p2":"클로드 오퍼스 5.5는 왼쪽에서 낮게 드는 햇빛과 길게 늘어진 그림자를 잘 살렸지만 간판 글자가 거꾸로 걸렸고 화면을 가로지르는 렌즈 플레어 가로줄이 잦았습니다. 제미나이는 첫인상이 좋았습니다 — 젖은 바닥에 등불이 비치고 노렌에 글자가 제대로 적혔고 골목 끝에 도리이와 돌계단이 보였습니다. 다만 가게 안쪽이 하얗게 뜬 주황색이라 진열된 물건이 안 보이고 비슷한 가게가 반복됐으며, 해가 어느 쪽에서 지는지도 느껴지지 않았습니다."},
 "s4": {"h":"렌더러를 직접 짰다 — 3,400줄",
   "p":"렌더러는 3D 장면 정보를 받아 카메라에 보이는 그림을 한 장씩 계산하는 프로그램입니다. 보통은 언리얼 엔진이나 블렌더처럼 이미 있는 도구를 씁니다. 이번 프롬프트는 그 렌더러부터 직접 만들라고 했고, GPT-6.3 아스트라는 C++ 프로그램과 셰이더를 합쳐 약 3,400줄을 짰습니다.",
   "p2":"골목을 이루는 모든 모양을 코드로 만들었습니다. 집의 지붕과 창살, 등불과 자전거, 바닥에 깔린 돌 한 장 한 장까지 크기와 자리를 숫자로 정해 하나씩 세웠습니다. 3D 모델 파일을 가져온 게 아닙니다. 반면 표면에 입히는 사진 무늬, 즉 텍스처는 나무·회벽·기와·돌바닥에 실제 재질을 찍어 무료로 공개한 사진을 가져다 썼습니다.",
   "figs": [["code.jpg","\"직접 짠 약 3,400줄\" — 화면에 띄운 렌더러 코드","0:05:40","영상 캡처"]],
   "p3":"정리하면 영상은 라이브러리를 부르는 코드가 아니라, 빛을 계산하는 프로그램을 새로 쓴 결과물입니다. 이 점이 뒤에 나오는 게임 버전과 빛 계산 방식의 토대가 됩니다."},
 "s5": {"h":"빛 — 세 번 튕기는 간접광을 미리 계산",
   "p":"모양과 재질이 갖춰져도 사진처럼 보이게 하는 건 빛입니다. 노을 빛은 왼쪽 낮은 곳에서 들어와 벽과 바닥에 긴 그림자를 만듭니다. 실제 골목의 그림자 속은 완전히 까맣지 않습니다 — 햇빛이 벽에 부딪혀 튕겨 나와 그늘을 은은하게 밝히기 때문입니다. GPT-6.3 아스트라는 이 간접광이 세 번 튕기는 것까지 계산했습니다.",
   "p2":"계산 방법은 광선 추적입니다. 빛이 지나가는 길을 선 하나하나 따라가 보는 방식입니다. 간접광은 시간이 오래 걸려 영상을 그리기 전에 한 번 계산해 저장해 두고, 유리창에 비치는 반사도 광선이 어디에 닿는지 따라가 그렸습니다. 멀리 있는 탑이 뿌옇게 보이는 것도 햇빛이 비치는 공기 속을 계산한 결과입니다.",
   "figs": [["light.jpg","\"미리 계산해서 저장\" — 간접광을 선으로 따라가는 장면","0:07:00","영상 캡처"]]},
 "s6": {"h":"카메라 — 40초에 34m, 한 장을 13번 나눠 그린다",
   "p":"사람이 걷는 것처럼 보이려면 카메라도 사람처럼 움직여야 합니다. 카메라는 40초 동안 골목을 약 34m 걸어갔고 눈높이는 1.6m 안팎에서 걸음에 맞춰 살짝씩 오르내렸습니다.",
   "p2":"한 장을 만들 때는 아주 짧은 순간을 13번 나눠 그리고 하나로 겹칩니다. 실제 카메라처럼 움직이는 것이 살짝 번져 보이는 모션 블러를 이렇게 만들었습니다. 해를 바라볼 때 생기는 빛 번짐과 렌즈 안에서 빛이 반사돼 생기는 작은 빛 무늬도 계산으로 덧입혔습니다. 이렇게 4K 그림 960장으로 40초 영상 한 편을 완성했습니다.",
   "figs": [["frames.jpg","\"한 장에 열세 번 나눠 그려 겹치기\" — 13장의 부분 프레임","0:07:35","영상 캡처"]],
   "p3":"여기서 눈에 띄는 대목이 하나 있습니다. 이 960장을 그린 컴퓨터에 그래픽 카드가 없었습니다. 렌더러는 CPU 18개 코어로 그래픽 카드를 흉내 내는 소프트웨어 위에서 돌았습니다."},
 "s7": {"h":"영상이 게임이 되기까지 — 계산은 미리, 조작은 실시간",
   "p":"걸어 다니던 게임은 같은 방법으로 만들 수 없습니다. 영상은 한 장을 오래 걸려 그려도 되지만 게임은 1초에 수십 장을 바로바로 그려야 합니다. 그래서 게임은 오래 걸리는 계산을 미리 다 해 둡니다. 간접광과 그림자는 미리 계산해 파일로 저장하고, 반사는 골목 구간마다 미리 그려둔 그림을 씁니다.",
   "th": GAME["ko"][0],
   "tr": GAME["ko"][1:],
   "figs": [["game.jpg","브라우저에서 WebGL2로 도는 골목 — WASD 이동, 마우스 시선, Esc로 커서 풀기","0:10:32","영상 캡처"]],
   "p2":"브라우저가 그때그때 계산하는 건 내가 어디서 어디를 보고 있는지, 바람에 흔들리는 나뭇잎, 노인의 움직임 정도입니다. 골목의 모양 정보도 영상을 만든 프로그램에서 그대로 뽑아왔기 때문에, 영상과 똑같은 골목이 브라우저의 3D 그래픽 기능인 WebGL2 위에서 바로 돌아갑니다. 영상에서는 정해진 길로 곧게 걸었지만 게임에서는 고개를 돌려 지붕 위로 뻗은 나무를 올려다보거나 자판기 앞에 바짝 다가갈 수 있습니다."},
 "s8": {"h":"차이는 어디서 났나",
   "p":"세 골목의 차이를 만든 건 결국 빛 계산 범위와 형상, 재질이었습니다. 클로드 오퍼스 5.5도 광선 추적으로 그림을 그렸지만 골목 전체를 상자·타원·원기둥 같은 단순 도형 약 5,000개로 지어 건물이 각져 보였습니다. 제미나이 네온은 반사와 간접광을 지금 카메라에 찍히는 화면 한 장 안에서만 계산해서, 그 화면 밖 벽이나 하늘에서 들어오는 빛은 계산에 넣지 못했습니다.",
   "th": WHY["ko"][0],
   "tr": WHY["ko"][1:],
   "figs": [["textures.jpg","\"벽과 바닥의 재질\" — GPT-6.3 Astra · Claude Opus 5.5 · Gemini Neon","0:09:40","영상 캡처"]],
   "p2":"재질도 갈렸습니다. 화면 대부분을 덮는 벽과 바닥에 GPT-6.3 아스트라는 실사 사진으로 만든 텍스처를 썼고, 나머지 두 모델은 이미지 생성 도구로 그린 그림을 썼습니다. 다만 저자도 인정하듯 클로드와 제미나이에게만 \"이미지 생성 도구를 쓰라\"는 한 줄을 더 넣은 만큼 세 실험의 조건이 완전히 같지는 않습니다.",
   "p3":"영상은 마지막에 \"그냥 프롬프트 주면서 만들어 달라고 딸깍했더니 나온 결과\"라고 정리하지만, 실제로는 렌더러를 짜고, 골목을 코드로 짓고, 빛을 미리 계산해 두는 일까지 한 번의 요청에서 시작됐다는 점이 더 놀라운 부분입니다."},
 "s9": {"h":"정리와 한계 — 무엇이 확실하고 무엇이 아닌가",
   "p":"확실한 것은 이 영상이 세 모델에 같은 프롬프트를 주고 결과물을 나란히 놓았다는 점, 그리고 GPT-6.3 아스트라가 가장 사실에 가까운 골목과 유일한 소리를 냈다는 저자의 평가입니다. 정량 지표는 측정하지 않았습니다 — 어느 쪽이 더 사실적인지는 저자의 눈으로 판단한 것이고, 20초 지점을 번갈아 보여 주는 방식도 시청자의 주관을 전제로 합니다.",
   "p2":"또 하나의 한계는 작업 시간입니다. GPT에게는 2시간을 줬지만 클로드와 제미나이에게 정확히 같은 시간이 주어졌는지는 영상에서 확인되지 않습니다. 프롬프트도 세 모델에 동일하지 않았습니다. 그러니 \"GPT가 이 방면으로 더 낫다\"는 결론은 한 번의 비교로 본 인상 정도로 읽는 것이 맞습니다.",
   "p3":"그래도 이 데모가 새로 보여 준 것은 분명합니다. 영상 한 편을 만들기 위해 렌더러부터 새로 써야 한다는 요청을 받아, 코드로 장면을 짓고 빛을 미리 계산한 뒤, 같은 장면을 WebGL2 게임으로 다시 내놓는 일까지 한 번의 프롬프트에서 시작했다는 점입니다."},
 "script": {"h":"대본","p":"자동 자막을 정리한 원문(한국어)입니다. 숫자와 고유명사는 본문과 대조해 읽으세요."},
 "srcnote": "원본 영상과 대본은 코드깎는노인의 것입니다. 수치와 화면을 인용해 정리한 노트이며, 원본 mp4는 배포하지 않습니다. 권리자 요청 시 내리겠습니다.",
 "footer": ["원본 영상: 코드깎는노인", "수치는 영상 내레이션과 화면에서 직접 읽었습니다."],
 "toc_title": "목차", "open": "대본 펼치기",
},
"en": {
 "title": "GPT-6.3 drew a Japanese alley in 3,400 lines — teardown notes",
 "desc": "GPT-6.3 Astra wrote its own renderer to produce 960 4K frames of a Japanese alley, compared against Claude Opus 5.5 and Gemini Neon on the same prompt — and then turned the alley into a WebGL2 game you can walk through.",
 "kicker": "VIDEO TEARDOWN · DEMO ANALYSIS",
 "h1a": "One Japanese alley,", "h1b": "drawn in 3,400 lines", "h1e": "Astra's own renderer",
 "lede": "The YouTuber '코드깎는노인' fed GPT-6.3 Astra a prompt that was circulating on X, gave it two hours of working time and went to sleep. He woke to a 40-second video of a Japanese alley at sunset — and the same alley walkable with WASD in a web browser. The prompt's core: don't use an existing video tool, write the C++ or Rust GPU program yourself. The video ran on a renderer of about 3,400 lines, shaders included.",
 "meta": {"src": "Source", "pub": "Published", "sub": "Subject"},
 "subjects": "GPT-6.3 Astra · Codex · Claude Opus 5.5 · Gemini Neon",
 "toc": [["s1","Verdict"],["s2","The brief"],["s3","Three models compared"],["s4","Writing the renderer"],["s5","Light: three bounces"],["s6","Camera and 960 frames"],["s7","Video becomes a game"],["s8","Where the gap came from"],["s9","Summary and limits"],["script","Transcript"]],
 "s1": {"h":"One-line verdict",
   "p":"The point of this video is not that an AI draws well; it is that the AI wrote the renderer and then built the scene inside that renderer in code. Claude Opus 5.5 and Gemini Neon, on the same prompt, produced strong results too — but GPT-6.3 Astra was the only one to also produce audio and the largest, 4K, resolution. The author is explicit that the ranking is his own subjective reading.",
   "k":[["3,400 lines","the renderer, C++ plus shaders"],["960 frames","4K stills for 40 seconds"],["13 samples","sub-frames composited per frame (motion blur)"],["18 cores","CPU standing in for a graphics card"]],
   "note":"Figures read from the narration and on-screen captions."},
 "s2": {"h":"The brief — one prompt, two hours",
   "p":"The prompt was posted on X by Dominic Kundel and used as is: instead of an existing video tool, build from scratch a program in C++ or Rust that uses the GPU to make video; implement light reflection and camera lens effects realistically; and state how long the job should take. The original request was a 40-second driving shot through a sunset forest road seen from the driver's seat.",
   "p2":"The author kept the prompt and changed the scene to a walk through a Japanese alley, set two hours of working time and went to sleep. Next to the result, the intermediate artefacts were code and image files. Repeating surface patterns for paving, walls, tiles and gravel were generated in code; poster-like images were made with Codex's image generation. Image generation was not in the prompt — the model decided it needed it."},
 "s3": {"h":"Three models compared — same prompt, different tools",
   "p":"The same prompt went to Claude Opus 5.5 (Claude Code) and Gemini Neon (Antigravity). Since Claude Code cannot generate images, it was told in one extra line to rely on Codex image gen; Gemini's Antigravity had its own tool. All three produced an alley; the differences were in surface and light.",
   "th": CMP["en"][0],
   "tr": CMP["en"][1:],
   "figs": [["gpt.jpg","The alley made by GPT-6.3 Astra (at 20 s)","0:00:20","video frame"],["gemini.jpg","Gemini Neon's alley — wet-looking ground and lantern reflections","0:04:10","video frame"]],
   "p2":"Claude Opus 5.5 handled the low left sun and long shadows well, but sign lettering came out mirrored and horizontal lens flare streaks crossed the frame often. Gemini made a strong first impression — wet ground reflecting lanterns, correctly lettered noren curtains, a red torii and stone steps at the end of the alley — but shop interiors were over-bright orange so the goods were hard to see, similar shops repeated, and the direction of the sunset was unclear."},
 "s4": {"h":"Writing the renderer — 3,400 lines",
   "p":"A renderer takes 3D scene data and computes the picture the camera sees, frame by frame. Usually you use an existing one — Unreal Engine, Blender. This prompt asked for the renderer itself to be written, and GPT-6.3 Astra wrote about 3,400 lines of C++ and shaders.",
   "p2":"Every shape in the alley was built in code: house roofs and lattice windows, lanterns and bicycles, each paving stone placed with numbers for its size and position. No 3D model files were imported. Photographic surface textures — wood, plaster, tile, stone paving — did come from free photo texture libraries.",
   "figs": [["code.jpg","'About 3,400 lines written by hand' — the renderer code on screen","0:05:40","video frame"]],
   "p3":"In other words the video is not code calling a library; it is a newly written light-computing program. That is the foundation for both the game version and the way light is calculated."},
 "s5": {"h":"Light — three bounces of indirect light, precomputed",
   "p":"Shape and material do not make something photographic; light does. Sunset light enters low from the left and casts long shadows. In a real alley the shade is not pure black: sunlight bounces off a wall and gently fills it. GPT-6.3 Astra computed indirect light out to three bounces.",
   "p2":"The method is ray tracing — following the path of light along individual lines. Bounce light is slow, so it was computed once before rendering and saved. Reflections in glass were traced to where the ray lands, and the hazy tower in the distance came from computing light through air.",
   "figs": [["light.jpg","'Computed in advance and saved' — ray tracing the bounce light","0:07:00","video frame"]]},
 "s6": {"h":"Camera — 34 m in 40 s, each frame drawn 13 times",
   "p":"To look like a person walking, the camera has to move like one: about 34 m along the alley in 40 seconds, eye height around 1.6 m rising and falling slightly with the steps.",
   "p2":"Each frame samples a very short instant 13 times and composites them into one, which is how motion blur like a real camera was produced. Glare when looking toward the sun, and small flare patterns from light bouncing inside the lens, were added computationally. 960 4K frames make the 40-second film.",
   "figs": [["frames.jpg","'Split into thirteen per frame and composited' — the 13 sub-frames","0:07:35","video frame"]],
   "p3":"One detail stands out: the machine that rendered those 960 frames had no graphics card. The renderer ran on software emulating a GPU across 18 CPU cores."},
 "s7": {"h":"Video becomes a game — precompute the slow part, compute the rest live",
   "p":"The walkable game cannot use the same method. A film can take a long time per frame; a game must draw dozens per second immediately. So the game precomputes everything slow: indirect light and shadows are saved to files, and reflections use images drawn in advance for each alley segment.",
   "th": GAME["en"][0],
   "tr": GAME["en"][1:],
   "figs": [["game.jpg","The alley running on WebGL2 in a browser — WASD to move, mouse to look, Esc to free the cursor","0:10:32","video frame"]],
   "p2":"What the browser computes live is where you are and what you are looking at, leaves moving in the wind, and the old man's motion. The alley geometry was exported from the video program, so the same alley runs on WebGL2. In the film the walk follows a fixed line; in the game you can turn your head to a tree reaching over a roof or step right up to a vending machine."},
 "s8": {"h":"Where the gap came from",
   "p":"The differences came down to how much of the light was computed, the geometry, and the materials. Claude Opus 5.5 ray traced too, but built the alley from about 5,000 simple primitives — boxes, ellipses, cylinders — so the buildings looked angular. Gemini Neon computed reflections and bounce only inside the current camera frame, so light from walls and sky outside that frame never entered the calculation.",
   "th": WHY["en"][0],
   "tr": WHY["en"][1:],
   "figs": [["textures.jpg","'Wall and floor materials' — GPT-6.3 Astra · Claude Opus 5.5 · Gemini Neon","0:09:40","video frame"]],
   "p2":"Materials split too: for the walls and floor covering most of the screen, GPT-6.3 Astra used textures made from real photographs, while the other two used generated images. As the author concedes, adding the one-line 'use an image generation tool' only for Claude and Gemini means the three experiments were not perfectly controlled.",
   "p3":"The video closes by calling it a one-click prompt-to-result story, but the surprising part is that writing the renderer, building the alley in code and precomputing the light all started from one request."},
 "s9": {"h":"Summary and limits — what is solid and what is not",
   "p":"What is solid: three models got the same prompt and their outputs were put side by side, and the author's judgement is that GPT-6.3 Astra made the most photographic alley and was the only one to produce audio. No quantitative metric was measured — which is more realistic is his eye, and the alternating 20-second comparison assumes the viewer's own judgement.",
   "p2":"Another limit is time: GPT got two hours, but the video does not show that Claude and Gemini received the same allowance, and the prompts were not identical across the three. The conclusion 'GPT is better at this' is therefore an impression from a single comparison.",
   "p3":"What the demo does show clearly: a request to write a renderer from scratch for one film, carried through building the scene in code, precomputing the light, and handing back the same scene as a playable WebGL2 game — all starting from one prompt."},
 "script": {"h":"Transcript","p":"Auto-captions, cleaned up, in the original Korean. Check numbers and proper nouns against the body."},
 "srcnote": "The video and script belong to 코드깎는노인. This page quotes its numbers and screens as notes; the source mp4 is not distributed. Takedown on request.",
 "footer": ["Source video: 코드깎는노인", "Figures read directly from the narration and on-screen captions."],
 "toc_title": "Contents", "open": "Open transcript",
},
"zh": {
 "title": "GPT-6.3 用 3,400 行代码画出一条日本小巷 — 视频拆解笔记",
 "desc": "GPT-6.3 Astra 自己写渲染器，渲染出 960 张 4K 画面做成日本小巷视频，并与同样提示词下的 Claude Opus 5.5、Gemini Neon 对比，最后把同一条小巷变成可在浏览器里行走的 WebGL2 游戏。",
 "kicker": "视频拆解笔记 · 演示分析",
 "h1a": "一条日本小巷", "h1b": "用 3,400 行画出来", "h1e": "Astra 的渲染器",
 "lede": "YouTube 频道「코드깎는노인」把 X 上流传的一段提示词交给 GPT-6.3 Astra，给出 2 小时工作时长就去睡了。醒来时，40 秒的黄昏日本小巷视频已经完成，而且同一条小巷还能在浏览器里用 WASD 走起来。提示词的核心是：不要用现成的视频工具，用 C++ 或 Rust 自己写一个利用 GPU 的程序。视频跑在约 3,400 行（含着色器）的渲染器上。",
 "meta": {"src": "原片", "pub": "发布", "sub": "对象"},
 "subjects": "GPT-6.3 Astra · Codex · Claude Opus 5.5 · Gemini Neon",
 "toc": [["s1","一句话结论"],["s2","任务是什么"],["s3","三个模型对比"],["s4","自己写渲染器"],["s5","光：三次弹射的间接光"],["s6","相机与 960 帧"],["s7","视频如何变成游戏"],["s8","差异从哪来"],["s9","总结与局限"],["script","脚本"]],
 "s1": {"h":"一句话结论",
   "p":"这条视频的重点不是「AI 画得好」，而是「AI 自己写了一个渲染器，并在渲染器里用代码搭出场景」。同样提示词下 Claude Opus 5.5 与 Gemini Neon 也做出了不错的结果，但三者中唯一另外制作了声音、且输出分辨率最大的（4K）是 GPT-6.3 Astra。作者也明确说这是「在我看来」的主观判断。",
   "k":[["3,400 行","C++ + 着色器手写的渲染器"],["960 张","40 秒视频的 4K 帧数"],["13 次","每帧分 13 次采样（运动模糊）"],["18 核","没有显卡，用 CPU 模拟 GPU"]],
   "note":"数字读自旁白与画面字幕。"},
 "s2": {"h":"任务是什么 —— 一段提示词，两小时",
   "p":"提示词取自 X 上 Dominic Kundel 的帖子，原样使用：不用现成的视频制作软件，用 C++ 或 Rust 从零写一个利用 GPU 生成视频的程序；写实实现光反射与相机镜头效果；并写明要做多久。原始请求是从驾驶座视角看黄昏森林公路行驶的 40 秒画面。",
   "p2":"作者保留提示词只换了场景，改成走过日本小巷，工作时长给 2 小时，然后去睡觉。与成品一起留下的中间产物是代码和图片文件：铺地、墙面、瓦片、碎石这类重复纹理用代码生成；海报这类带图案的部分用 Codex 的图像生成功能制作。不过提示词里并没有提到图像生成 —— 是模型自己觉得需要才用的。"},
 "s3": {"h":"三个模型对比 —— 同一提示词，不同工具",
   "p":"同一提示词也交给 Claude Opus 5.5（Claude Code）与 Gemini Neon（Antigravity）。需要生成图像的部分，给 Claude 多加了一句「用 Codex 图像生成」，Gemini 则用自己的工具。三个模型都做出了小巷，差别在质感和光上。",
   "th": CMP["zh"][0],
   "tr": CMP["zh"][1:],
   "figs": [["gpt.jpg","GPT-6.3 Astra 做的小巷（第 20 秒）","0:00:20","视频截帧"],["gemini.jpg","Gemini Neon 的小巷 —— 仿佛湿漉漉的地面与灯笼倒影","0:04:10","视频截帧"]],
   "p2":"Claude Opus 5.5 把左侧低角度阳光和拉长的影子处理得很好，但招牌文字出现了镜像，横向镜头光斑在画面里出现得比较频繁。Gemini 第一眼不错 —— 湿地面映着灯笼，暖帘上的字写对了，巷尾有鸟居和石阶 —— 但店铺内部是过亮的橙色，看不清陈列的东西，相似的店铺反复出现，也感受不到落日方向。"},
 "s4": {"h":"自己写渲染器 —— 3,400 行",
   "p":"渲染器是接收 3D 场景信息、逐帧计算相机所见画面的程序。通常用 Unreal Engine、Blender 这类现成工具；这次提示词要求连渲染器一起写，GPT-6.3 Astra 写了约 3,400 行 C++ 和着色器。",
   "p2":"小巷里的所有形状都用代码搭建：屋顶与格栅窗、灯笼与自行车，连地上每块铺路石的大小和位置都用数字逐一摆好。没有导入 3D 模型文件。表面的照片纹理（木、灰泥、瓦、石铺地）则取自免费公开的实拍材质贴图。",
   "figs": [["code.jpg","「自己写了约 3,400 行」—— 屏幕上的渲染器代码","0:05:40","视频截帧"]],
   "p3":"也就是说这不是调用现成库的代码，而是一个新写的计算光的程序。这也是后面游戏版和光照计算方式的根基。"},
 "s5": {"h":"光 —— 三次弹射的间接光，预先算好",
   "p":"形状和材质齐了也不会自己变成照片，关键在光。夕阳从左侧低处射入，在墙上和地面拉出长影。真实小巷的阴影里并不会全黑 —— 阳光打在墙上反弹，把阴影微微照亮。GPT-6.3 Astra 连间接光弹射三次都算了进去。",
   "p2":"计算方法是光线追踪：沿着光走过的路径逐条追踪。间接光很耗时，所以在渲染前先算一次存起来；玻璃上的反射也是沿光线追踪落点画出来的。远处发雾的塔，则是计算了阳光穿过空气的结果。",
   "figs": [["light.jpg","「预先算好存下来」—— 用线条追踪间接光","0:07:00","视频截帧"]]},
 "s6": {"h":"相机 —— 40 秒走 34 米，每帧分 13 次画",
   "p":"想要看起来像人走路，相机也得像人一样移动：40 秒走过约 34 米，视高在 1.6 米上下随步伐轻微起伏。",
   "p2":"每帧把极短的一瞬分 13 次采样再叠成一张，这样得到真实相机那种运动模糊。朝向太阳时的光晕，以及光在镜头内反射形成的小光斑，也用计算叠加了上去。960 张 4K 画面组成了 40 秒成片。",
   "figs": [["frames.jpg","「一帧分成十三次画再叠起来」—— 13 张子帧","0:07:35","视频截帧"]],
   "p3":"有个细节很醒目：渲染这 960 张的电脑没有显卡。渲染器跑在用 18 个 CPU 核心模拟显卡的软件上。"},
 "s7": {"h":"视频如何变成游戏 —— 慢的预先算，剩下的实时算",
   "p":"能走动的游戏不能用同一套做法。视频一帧可以画很久，游戏必须每秒立刻画出几十帧。所以游戏把耗时计算全部提前：间接光和阴影预先算好存成文件，反射则用每个巷段预先画好的图。",
   "th": GAME["zh"][0],
   "tr": GAME["zh"][1:],
   "figs": [["game.jpg","在浏览器里用 WebGL2 运行的小巷 —— WASD 移动，鼠标看，Esc 释放光标","0:10:32","视频截帧"]],
   "p2":"浏览器实时计算的只是：我在哪、看向哪，随风摆动的树叶，以及老人的动作。小巷的形状信息直接从做视频的程序里导出，所以同一条小巷在 WebGL2 上原样运行。视频里只能沿固定路线直走，游戏里可以转头看伸出屋顶的树，也可以凑到自动售货机前。"},
 "s8": {"h":"差异从哪来",
   "p":"三条小巷的差别归根到底在光的计算范围、几何和材质。Claude Opus 5.5 也做了光线追踪，但把整条巷子用约 5,000 个方盒、椭圆、圆柱等简单几何体搭成，建筑就显得有棱角。Gemini Neon 只在当前镜头能看到的一帧内计算反射与间接光，画面外的墙和天空的光就进不了计算。",
   "th": WHY["zh"][0],
   "tr": WHY["zh"][1:],
   "figs": [["textures.jpg","「墙和地面材质」—— GPT-6.3 Astra · Claude Opus 5.5 · Gemini Neon","0:09:40","视频截帧"]],
   "p2":"材质也分了岔：覆盖画面大部分的墙和地面，GPT-6.3 Astra 用了实拍照片贴图，另两个用的是生成图。不过作者也承认，只给 Claude 和 Gemini 多加了一句「用图像生成工具」，所以三次实验的条件并不完全相同。",
   "p3":"视频最后把这一切总结成「给个提示词一点就出来」，但更让人惊讶的是：写渲染器、用代码搭巷子、预先算光，全都从一次请求开始。"},
 "s9": {"h":"总结与局限 —— 什么是确定的，什么不是",
   "p":"确定的是：三个模型拿到同一提示词并排放结果，作者的评价是 GPT-6.3 Astra 的小巷最接近实拍、也是唯一带声音的。没有测任何量化指标 —— 谁更逼真靠的是作者的眼睛，交替播放第 20 秒也是默认观众自行判断。",
   "p2":"另一个局限是时间：GPT 给了 2 小时，但视频没说 Claude 和 Gemini 是否给了同样的时间，三者的提示词也不完全一致。所以「GPT 在这方面更强」只能当作一次对比留下的印象。",
   "p3":"不过这个演示展示的东西是明确的：为了做一条视频而从零写渲染器，用代码搭出场景、预先算好光，再把同一条小巷作为可玩的 WebGL2 游戏交出来 —— 全部始于一段提示词。"},
 "script": {"h":"脚本","p":"自动字幕整理后的韩语原文。数字与专有名词请与正文对照。"},
 "srcnote": "原片与脚本归 코드깎는노인 所有。本页引用其数字与画面作为笔记，不发布原始 mp4。如权利人要求即撤下。",
 "footer": ["原片：코드깎는노인", "数字直接读自旁白与画面字幕。"],
 "toc_title": "目录", "open": "展开脚本",
},
"ja": {
 "title": "GPT-6.3、3,400 行で日本の路地を描く — 動画解剖ノート",
 "desc": "GPT-6.3 Astra がレンダラーを自分で書き、4K 960 枚で日本の路地を映像化。同じプロンプトで比較した Claude Opus 5.5・Gemini Neon、そしてその路地を WebGL2 ゲームとして歩けるようにした過程まで。",
 "kicker": "動画解剖ノート · デモ分析",
 "h1a": "日本の路地ひとつを", "h1b": "3,400 行で描いた", "h1e": "Astra のレンダラー",
 "lede": "YouTuber「코드깎는노인」が X に流れていたプロンプトを GPT-6.3 Astra に渡し、作業時間 2 時間を与えて眠りました。起きると夕暮れの日本の路地が 40 秒の映像になっていて、同じ路地をブラウザで WASD で歩くこともできました。プロンプトの核心は「既存の映像ツールを使わず、C++ か Rust で GPU を使うプログラムを最初から自分で書け」。映像はシェーダー込みで約 3,400 行のレンダラーの上で動きました。",
 "meta": {"src": "原典", "pub": "公開", "sub": "対象"},
 "subjects": "GPT-6.3 Astra · Codex · Claude Opus 5.5 · Gemini Neon",
 "toc": [["s1","結論"],["s2","何を頼んだか"],["s3","3 モデル比較"],["s4","レンダラーを自作"],["s5","光：3 バウンスの間接光"],["s6","カメラと 960 枚"],["s7","映像がゲームになるまで"],["s8","差はどこから"],["s9","まとめと限界"],["script","スクリプト"]],
 "s1": {"h":"一行の結論",
   "p":"この動画の要点は「AI が絵を描くのが上手い」ではなく、「AI がレンダラーを自分で書き、その中でシーンをコードで建てた」ことです。同じプロンプトで Claude Opus 5.5 と Gemini Neon も良い結果を出しましたが、3 つの中で唯一音まで別に作り、最も大きい 4K で出力したのが GPT-6.3 Astra でした。作者はこの順位が「私の見る限りでは」という主観であると明言しています。",
   "k":[["3,400 行","C++ + シェーダーで自作したレンダラー"],["960 枚","40 秒のための 4K フレーム"],["13 回","1 フレームを分割サンプルする回数（モーションブラー）"],["18 コア","GPU なしで CPU が GPU を模擬"]],
   "note":"数値はナレーションと画面字幕から読み取りました。"},
 "s2": {"h":"何を頼んだか —— プロンプト 1 枚、作業時間 2 時間",
   "p":"プロンプトは X で Dominic Kundel が投稿したものをそのまま使いました。既存の映像制作ソフトの代わりに、C++ か Rust で GPU を使う映像生成プログラム自体を最初から開発せよ、光の反射とカメラのレンズ効果まで写実的に実装せよ、そして作業にどれだけかけるかも書け、という内容です。元の依頼は夕暮れの森の道を運転席から見て走る 40 秒の映像でした。",
   "p2":"作者は同じプロンプトでシーンだけを日本の路地を歩く姿に変え、作業時間を 2 時間にして寝ました。成果物と一緒に残った中間成果はコードと画像ファイルです。床・壁・瓦・砂利の繰り返し出る質感はコードで生成し、ポスターのように絵が入る部分は Codex の画像生成機能で作りました。ただしプロンプトには画像生成の話はなく、モデルが自分で必要と判断して使っています。"},
 "s3": {"h":"3 モデル比較 —— 同じプロンプト、違う道具",
   "p":"同じプロンプトを Claude Opus 5.5（Claude Code）と Gemini Neon（Antigravity）にも渡しました。画像生成が必要な部分は Claude にだけ「Codex の画像生成を使え」と一行足し、Gemini は自前のツールを使いました。3 モデルとも路地は作りましたが、質感と光に差が出ました。",
   "th": CMP["ja"][0],
   "tr": CMP["ja"][1:],
   "figs": [["gpt.jpg","GPT-6.3 Astra が作った路地（20 秒地点）","0:00:20","動画フレーム"],["gemini.jpg","Gemini Neon の路地 —— 濡れたような床と提灯の反射","0:04:10","動画フレーム"]],
   "p2":"Claude Opus 5.5 は左から低く差す陽光と長く伸びる影をよく表現しましたが、看板の文字が鏡文字になり、画面を横切るレンズフレアの筋が頻繁に出ました。Gemini は第一印象が良く、濡れた床に提灯が映り、暖簾の文字も正しく書かれ、路地の奥に鳥居と石段も見えました。ただ店の内側が明るすぎるオレンジで商品が見えず、似た店が繰り返され、夕日の方向も感じられませんでした。"},
 "s4": {"h":"レンダラーを自作した —— 3,400 行",
   "p":"レンダラーは 3D シーンの情報を受け取り、カメラに映る絵を 1 枚ずつ計算するプログラムです。普通は Unreal Engine や Blender のような既存ツールを使いますが、今回はレンダラーから作れという指示で、GPT-6.3 Astra は C++ とシェーダーを合わせて約 3,400 行を書きました。",
   "p2":"路地を構成する形はすべてコードで作りました。家の屋根と格子窓、提灯と自転車、床に敷かれた石 1 個ずつまで、大きさと位置を数字で決めて並べています。3D モデルファイルを読み込んだわけではありません。一方で表面に貼る写真の模様、つまりテクスチャは、木・漆喰・瓦・石畳の実写素材を無料公開のものから使いました。",
   "figs": [["code.jpg","「自分で書いた約 3,400 行」—— 画面に映るレンダラーのコード","0:05:40","動画フレーム"]],
   "p3":"つまりこの映像はライブラリを呼ぶコードではなく、光を計算するプログラムそのものを新しく書いた成果です。これが後のゲーム版と光の計算方法の土台になります。"},
 "s5": {"h":"光 —— 3 バウンスの間接光を事前に計算",
   "p":"形と質感が揃っても写真のようにはなりません。決め手は光です。夕日の光は左の低いところから入り、壁と床に長い影を作ります。実在の路地では影の中も真っ黒ではなく、日差しが壁に当たって跳ね返り、影をやわらかく照らしています。GPT-6.3 Astra はこの間接光が 3 回バウンスするまで計算しました。",
   "p2":"計算方法はレイトレーシングで、光が通る道を 1 本ずつたどります。間接光は時間がかかるのでレンダリング前に一度計算して保存し、ガラスに映る反射も光線の当たる先をたどって描きました。遠くの塔が霞んで見えるのは、日差しが通る空気の中を計算した結果です。",
   "figs": [["light.jpg","「事前に計算して保存」—— 間接光を線でたどる場面","0:07:00","動画フレーム"]]},
 "s6": {"h":"カメラ —— 40 秒で 34m、1 枚を 13 回に分けて描く",
   "p":"人が歩いているように見せるには、カメラも人のように動く必要があります。カメラは 40 秒で路地を約 34m 歩き、目の高さは 1.6m 前後で歩調に合わせてわずかに上下しました。",
   "p2":"1 枚を作るときは、ごく短い瞬間を 13 回に分けて描き、1 枚に重ねます。実在のカメラのように動くものがわずかににじむモーションブラーはこうして作りました。太陽を向いたときの光のにじみや、レンズ内で光が反射してできる小さな光の模様も計算で重ねています。こうして 4K の絵 960 枚で 40 秒の映像 1 本が完成しました。",
   "figs": [["frames.jpg","「1 枚を十三回に分けて描いて重ねる」—— 13 枚の部分フレーム","0:07:35","動画フレーム"]],
   "p3":"目を引く点が一つあります。この 960 枚を描いたコンピュータにグラフィックカードがありませんでした。レンダラーは CPU 18 コアで GPU を模擬するソフトウェアの上で動きました。"},
 "s7": {"h":"映像がゲームになるまで —— 重い計算は事前、操作はリアルタイム",
   "p":"歩き回れるゲームは同じ方法では作れません。映像は 1 枚に時間をかけてもよいですが、ゲームは 1 秒に数十枚をすぐ描く必要があります。そこでゲームは時間のかかる計算をすべて先に済ませます。間接光と影は事前に計算してファイルに保存し、反射は路地区間ごとに事前に描いた絵を使います。",
   "th": GAME["ja"][0],
   "tr": GAME["ja"][1:],
   "figs": [["game.jpg","ブラウザの WebGL2 で動く路地 —— WASD で移動、マウスで視線、Esc でカーソル解放","0:10:32","動画フレーム"]],
   "p2":"ブラウザがその場で計算するのは、自分がどこにいてどこを見ているか、風に揺れる葉、老人の動き程度です。路地の形状情報も映像を作ったプログラムからそのまま抜き出したので、映像とまったく同じ路地が WebGL2 の上ですぐに動きます。映像では決まった道をまっすぐ歩くだけでしたが、ゲームでは首を回して屋根の上に伸びる木を見上げたり、自動販売機に近づいたりできます。"},
 "s8": {"h":"差はどこから来たか",
   "p":"3 つの路地の違いを生んだのは、結局は光の計算範囲と形状、質感でした。Claude Opus 5.5 もレイトレーシングで描きましたが、路地全体を箱・楕円・円柱のような単純な図形 約 5,000 個で建てたため建物が角ばって見えました。Gemini Neon は反射と間接光を、今カメラに映る 1 枚の中だけで計算したため、その画面の外にある壁や空からの光は計算に入りませんでした。",
   "th": WHY["ja"][0],
   "tr": WHY["ja"][1:],
   "figs": [["textures.jpg","「壁と床の質感」—— GPT-6.3 Astra · Claude Opus 5.5 · Gemini Neon","0:09:40","動画フレーム"]],
   "p2":"質感も分かれました。画面の大半を覆う壁と床に GPT-6.3 Astra は実写写真のテクスチャを使い、残る 2 モデルは画像生成ツールで描いた絵を使いました。ただし作者も認めるとおり、Claude と Gemini にだけ「画像生成ツールを使え」と一行足しているので、3 つの実験条件は完全には同じではありません。",
   "p3":"動画は最後に「プロンプトを渡して頼んだら一発で出た」とまとめていますが、レンダラーを書き、路地をコードで建て、光を事前に計算するまでが 1 回の依頼から始まった点のほうが驚きです。"},
 "s9": {"h":"まとめと限界 —— 何が確かで何がそうでないか",
   "p":"確かなのは、3 モデルに同じプロンプトを与えて結果を並べたこと、そして作者の評価では GPT-6.3 Astra の路地が最も実写に近く、唯一音も作ったという点です。定量指標は測っていません —— どちらがより写実的かは作者の目による判断で、20 秒地点を交互に見せる方法も視聴者の主観を前提にしています。",
   "p2":"もう一つの限界は時間です。GPT には 2 時間が与えられましたが、Claude と Gemini に同じだけ時間が与えられたかは動画では確認できず、プロンプトも 3 モデルで同一ではありません。したがって「GPT がこの分野で優れている」という結論は、1 回の比較で得た印象として読むのが妥当です。",
   "p3":"それでもこのデモが示したのは明確です。映像 1 本のためにレンダラーから書き、コードで場面を建て、光を事前に計算し、同じ場面を WebGL2 のゲームとして出し直すまでを、1 回のプロンプトから始めたという点です。"},
 "script": {"h":"スクリプト","p":"自動字幕を整えた韓国語の原文。数値と固有名詞は本文と照合して読んでほしい。"},
 "srcnote": "原典とスクリプトは 코드깎는노인 のもの。本ページは数値と画面を引用したノートで、元の mp4 は配布しない。権利者の申し出があれば取り下げる。",
 "footer": ["原典: 코드깎는노인", "数値はナレーションと画面字幕から直接読み取りました。"],
 "toc_title": "目次", "open": "スクリプトを開く",
},}

SECTIONS = ["s1", "s2", "s3", "s4", "s5", "s6", "s7", "s8", "s9"]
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


def figure(pre, fn, cap, ts, credit, w=1280, h=613):
    return (f'<figure><img src="{pre}assets/img/{fn}" alt="{esc(cap)}" width="{w}" height="{h}">'
            f'<figcaption><b>{ts}</b> {esc(cap)} · {esc(credit)}</figcaption></figure>')


def page(lang, t):
    pre = "" if lang == "ko" else "../"
    w = []
    w.append('<!doctype html>')
    w.append(f'<html lang="{lang}" data-theme-default="dark">')
    w.append('<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">')
    w.append(f'<title>{esc(t["title"])}</title>')
    w.append(f'<meta name="description" content="{esc(t["desc"])}">')
    w.append('<meta name="theme-color" content="#f4f2ee" media="(prefers-color-scheme: light)">')
    w.append('<meta name="theme-color" content="#12110f" media="(prefers-color-scheme: dark)">')
    w.append('<script>(function(){try{var s=localStorage.getItem("theme");if(s==="light"||s==="dark")document.documentElement.dataset.theme=s;}catch(e){}})();</script>')
    w.append(f'<link rel="stylesheet" href="{pre}styles.css">')
    for lg in ("ko", "en", "zh", "ja"):
        href = f"https://dogebi.github.io/gpt63-game/{'' if lg == 'ko' else lg + '/'}"
        w.append(f'<link rel="alternate" hreflang="{lg}" href="{href}">')
    w.append('<link rel="alternate" hreflang="x-default" href="https://dogebi.github.io/gpt63-game/">')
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
    w.append(f'<dt>{esc(t["meta"]["src"])}</dt><dd>{CHANNEL}<br>「GPT-6.3 아스트라 × 일본 골목」</dd>')
    w.append(f'<dt>{esc(t["meta"]["pub"])}</dt><dd>2026.12.15</dd>')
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
        if "p2" in s:
            w.append(f'<p>{esc(s["p2"])}</p>')
        if "figs" in s:
            for fn, cap, ts, credit in s["figs"]:
                hh = 525 if fn == "gemini.jpg" else 613
                w.append(figure(pre, fn, cap, ts, credit, 1280, hh))
        if "p3" in s:
            w.append(f'<p>{esc(s["p3"])}</p>')
        w.append('</section>')

    s = t["script"]
    w.append(f'<section id="script"><h2><span class="num">10</span>{esc(s["h"])}</h2><p>{esc(s["p"])}</p>'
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
        if len(acc) >= 420 and re.search(r"[.?!]\s*$|다\s*$|요\s*$", acc):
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
