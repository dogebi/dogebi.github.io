#!/usr/bin/env python3
"""paddleocr-vl — 115초 숏츠를 4개 언어 페이지로.

    python3 scripts/build.py
"""
import pathlib, json, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
VIDEO = "D-gDBSD62GM"
DATE = "2026.12.11"
COMMONS = ("https://commons.wikimedia.org/wiki/File:SK_Korea_tour_%E9%A6%96%E7%88%BE_supermarket_"
           "official_receipt_computer_print_out_in_Korean_language_only_July-2013.JPG")

GAL = [
    ("testset", {"ko": "시험 사진 10장", "en": "The ten test photos", "zh": "10 张试验照片", "ja": "試験写真 10 枚"},
     {"ko": "일부러 망가뜨린 8장 + 실제 사진 2장. 10장 모두 금액·전화번호 정확.", "en": "Eight damaged on purpose, two real. Amounts and phone numbers right on all ten.", "zh": "8 张刻意弄差＋2 张真实照片。10 张金额与电话全部正确。", "ja": "わざと崩した 8 枚＋実写真 2 枚。10 枚とも金額と電話番号は正解。"}),
    ("speed", {"ko": "장당 걸린 시간", "en": "Seconds per photo", "zh": "每张耗时", "ja": "1 枚あたりの時間"},
     {"ko": "CPU 23~60초, MLX 2.4~3.3초. 처음 본 영수증은 4초.", "en": "CPU 23–60 s, MLX 2.4–3.3 s; a first-time receipt took 4 s.", "zh": "CPU 23~60 秒，MLX 2.4~3.3 秒；首次见到的收据 4 秒。", "ja": "CPU 23〜60 秒、MLX 2.4〜3.3 秒。初見のレシートは 4 秒。"}),
]

PHOTO = {
    "ko": {"alt": "마트 영수증 원본 사진", "cap": "0:52 · 실제 사진 ①",
           "t": "마트 영수증 원본. 시험에 쓴 실제 사진 두 장 가운데 하나다.",
           "src": "사진: Wikimedia Commons · Woodarelaisku (CC BY-SA 3.0). 대표·계산원 이름은 가렸습니다."},
    "en": {"alt": "Photograph of the supermarket receipt used in the test", "cap": "0:52 · real photo 1",
           "t": "The supermarket receipt itself — one of the two real photos in the test.",
           "src": "Photo: Wikimedia Commons · Woodarelaisku (CC BY-SA 3.0). Representative and cashier names redacted."},
    "zh": {"alt": "超市收据原图", "cap": "0:52 · 真实照片 ①",
           "t": "超市收据原图 —— 测试所用两张真实照片之一。",
           "src": "照片：维基共享资源 · Woodarelaisku（CC BY-SA 3.0）。代表与收银员姓名已遮盖。"},
    "ja": {"alt": "スーパーのレシートの実写真", "cap": "0:52 · 実写真 ①",
           "t": "スーパーのレシート原図。試験に使った実写真 2 枚のうちの 1 枚。",
           "src": "写真: Wikimedia Commons · Woodarelaisku（CC BY-SA 3.0）。代表者・レジ担当の氏名は伏せています。"},
}

OUT = {
    "ko": {"src_cap": "원본", "src_t": "시험용 영수증. 영상 1:20 화면에서 잘랐습니다.",
           "out_h": "출력 — 같은 사진을 두 모델에 넣은 결과",
           "p1": "낱말 하나를 틀렸다 — 원문 '무농약'을 '무능력'으로 읽었다. 금액은 맞혔다.",
           "p2": "낱말은 맞혔고 금액을 틀렸다 — 9,191을 9,991로 적었다.",
           "log_h": "실행 로그",
           "log_n": "MLX 백엔드로 돌린 장당 시간(영상 1:10). 마지막 줄 web_mart.jpg 가 위 02절에 실은 실제 사진이다."},
    "en": {"src_cap": "Original", "src_t": "The test receipt, cropped from the frame at 1:20.",
           "out_h": "Output — the same photo through both models",
           "p1": "One word wrong: the original 무농약 became 무능력. The amount is right.",
           "p2": "Words right, amount wrong: 9,191 written as 9,991.",
           "log_h": "Run log",
           "log_n": "Seconds per photo on the MLX backend (frame at 1:10). The last line, web_mart.jpg, is the real photo shown in section 02."},
    "zh": {"src_cap": "原图", "src_t": "试验用收据，取自视频 1:20 画面。",
           "out_h": "输出 — 同一张照片交给两个模型",
           "p1": "读错一个词：原文「무농약」变成「무능력」。金额正确。",
           "p2": "词读对了，金额读错：9,191 写成 9,991。",
           "log_h": "运行日志",
           "log_n": "MLX 后端下每张耗时（视频 1:10）。最后一行的 web_mart.jpg 就是 02 节所放的真实照片。"},
    "ja": {"src_cap": "原図", "src_t": "試験用レシート。動画 1:20 の画面から切り出し。",
           "out_h": "出力 — 同じ写真を 2 つのモデルに通した結果",
           "p1": "語を 1 つ誤読。原文「무농약」が「무능력」になった。金額は正解。",
           "p2": "語は正解、金額を誤り。9,191 を 9,991 と書いた。",
           "log_h": "実行ログ",
           "log_n": "MLX バックエンドでの 1 枚あたりの時間（動画 1:10）。最後の web_mart.jpg が 02 節に載せた実写真。"},
}

T = {
"ko": {
 "title": "PaddleOCR-VL 1.8 · 구겨진 영수증을 맥 안에서",
 "desc": "0.9B 문서 읽기 모델 PaddleOCR-VL 1.8 을 Mac mini M5 Pro 24GB 에서 돌린 115초 시험 정리.",
 "kicker": "영상 해부 노트 · 문서 읽기 모델",
 "h1a": "구겨진 영수증을", "h1b": "맥 안에서만", "h1e": "표로 바꿨다",
 "lede": "바이두 패들 팀이 12월 3일 공개한 PaddleOCR-VL 1.8(글자 읽는 모델 0.9B)을 Mac mini M5 Pro 24GB에 설치해 돌렸다. 사진 10장 모두 금액과 전화번호를 맞혔고 표는 줄과 칸까지 복원됐다. 장당 2.4~3.3초, CPU만 쓰면 23~60초. Claude Haiku 5.5와 비교에서는 어둡고 흔들린 사진에서 서로 다른 곳을 틀렸다.",
 "meta": {"src": "원본", "pub": "공개", "sub": "실행 환경"},
 "subjects": "Mac mini M5 Pro 24GB · 사진이 밖으로 나가지 않음",
 "toc": [["s1","한 줄 결론"],["s2","무엇을 시험했나"],["s3","읽는 순서"],["s4","속도"],["s5","정확도"],["s6","Haiku 와 비교"],["s7","두 모델의 함정"],["s8","설치와 출처"],["refs","참조 그래픽"],["anatom","영상 해부"],["script","대본"]],
 "s1": {"h":"한 줄 결론",
   "p":"표로 옮기는 일은 맥 미니 한 대로 쓸 만했다. 사진 10장의 금액과 전화번호를 모두 맞혔고, 표는 줄과 칸까지 살아났다. 다만 흐린 곳에서는 두 모델 모두 그럴듯한 오답을 냈다 — 엑셀에 넣기 전에 원본과 대조해야 한다는 단서가 붙는다.",
   "k":[["0.9B","글자 읽는 모델 크기"],["10 / 10","금액·전화번호 정확"],["2.4–3.3s","장당 · MLX"],["23–60s","장당 · CPU 만"]],
   "note":"수치는 영상 발화와 화면 그래픽에서 가져왔습니다. 시험 사진은 일부러 망가뜨린 8장과 인터넷 실제 사진 2장입니다."},
 "s2": {"h":"무엇을 시험했나",
   "p":"시험용 안내문과 영수증을 구기고, 그림자를 넣고, 모니터째 찍고, 어둡게 흔든 사진 여덟 장. 여기에 인터넷에 올라온 실제 사진 두 장(마트 영수증, 공영주차장 안내판)을 더해 열 장이다.",
   "p2":"조건을 일부러 나쁘게 만든 이유는 실제 업무 사진이 대개 그렇기 때문이다. 스캔본을 깨끗하게 넣는 시험은 이 모델의 용도를 보여주지 못한다.",
   "fig":"testset","cap":"0:22 · 시험 사진 10장"},
 "s3": {"h":"읽는 순서 — 찾고, 자르고, 읽는다",
   "p":"먼저 사진에서 제목·본문·표가 있는 영역을 찾는다. 1.8 버전은 휘거나 기울어진 영역도 네 꼭짓점으로 잡는다. 이렇게 잘라낸 영역을 0.9B 모델이 읽고, 표는 줄과 칸 구조까지 살려서 내놓는다.",
   "p2":"글자를 읽는 모델이 0.9B로 작은 이유가 여기 있다. 사진 전체를 한 번에 이해하는 대신, 영역을 잘라 좁은 일만 시키는 구조다. 그래서 맥 미니 24GB에서 돌아간다."},
 "s4": {"h":"속도 — GPU를 붙이면 20분의 1",
   "p":"시험용 사진 여덟 장을 CPU로만 돌리면 장당 23~60초가 걸린다. 글자 읽기 단계에 맥 GPU(MLX)를 붙이면 2.4~3.3초로 줄어든다. 처음 보는 영수증 한 장은 4초였다.",
   "p2":"표 한 장을 사람이 옮겨 적는 시간과 비교하면 이 차이가 실사용을 가른다. 다만 이 수치는 같은 사진 묶음에서 잰 것이고, 사진마다 글자량이 다르면 시간도 달라진다.",
   "fig":"speed","cap":"1:05 · 속도"},
 "s5": {"h":"정확도 — 열 장 모두 숫자는 맞았다",
   "p":"열 장 전부에서 금액과 전화번호가 맞았다. 화자가 특히 짚은 건 표 복원이다. 사진 속 표가 줄과 칸을 유지한 표로 나오기 때문에, 사람이 다시 그리지 않고 그대로 옮겨 쓸 수 있다.",
   "p2":"이건 글자만 읽는 OCR과 다른 지점이다. 글자만 뽑으면 표는 한 줄로 뭉개지고, 사람이 다시 칸을 나눠야 한다."},
 "s6": {"h":"Haiku 5.5 와 비교 — 네 장",
   "p":"열 장 가운데 네 장을 Claude Haiku 5.5에게도 한 장씩 보여 줬다. 실제 사진 두 장은 둘 다 거의 다 맞혔다. 갈린 건 어둡고 흔들린 두 장이었다.",
   "p2":"패들 OCR은 숫자는 맞히고 낱말을 틀렸다 — '무농약'을 '무능력'으로 읽었다. 하이쿠는 반대로 낱말은 대부분 맞히고 금액을 틀렸다 — 9,191를 9,991로 적었다. 주차장 안내판의 깨알 같은 글씨에서는 패들이 원문에 없는 문장을 만들어냈고, 하이쿠는 '판독 불가'로 표시했다.",
   "th":["사진","PaddleOCR-VL 1.8","Claude Haiku 5.5"],
   "tr":[["실제 사진 2장","거의 다 맞힘","거의 다 맞힘"],["어둡고 흔들린 사진","숫자 맞음 · 낱말 틀림(무농약→무능력)","낱말 맞음 · 금액 틀림(9,191→9,991)"],["주차장 안내판 작은 글씨","없는 문장을 만들어냄","판독 불가로 표시"]]},
 "s7": {"h":"두 모델의 함정",
   "p":"방향은 다르지만 결론은 같다. 두 모델 모두 흐린 곳을 비워 두지 않고 그럴듯한 값으로 채운다. 패들은 읽지 못한 자리에 문장을 지어냈고, 하이쿠는 숫자를 그럴듯하게 바꿔 적었다.",
   "p2":"그래서 화자의 권고는 원본 대조다. 엑셀이나 장부에 넣기 전에 금액과 흐린 글씨를 원본과 맞춰 보라는 것. 자동화의 이득은 '입력 시간'에서 오고, 검증 책임은 사람에게 남는다."},
 "s8": {"h":"설치와 출처",
   "p":"설치는 패들 OCR 공식 문서의 'PaddleOCR-VL Apple Silicon Usage Tutorial'을 따랐다. 모델은 Hugging Face의 PaddlePaddle/PaddleOCR-VL-1.8, 코드는 GitHub PaddlePaddle/PaddleOCR에서 받는다.",
   "p2":"영상 속 사진 출처는 위키미디어 커먼즈다. 마트 영수증은 Woodarelaisku(CC BY-SA 3.0, 대표·계산원 이름은 가림), 공영주차장 안내문은 Bykim2012(CC0). 실사 영상은 Karola G(Pexels), 배경 3D 공장과 화면 그래픽은 화자가 직접 만들었다고 밝힌다.",
   "links":[["모델","https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8"],["공식 문서","https://github.com/PaddlePaddle/PaddleOCR"],["사진 원본",COMMONS]]},
 "refs": {"h":"참조 그래픽","p":"영상의 수치를 SVG로 다시 그렸습니다. 라벨은 페이지 언어를 따릅니다."},
 "anatom": {"h":"영상 해부","p":"1분 55초, 챕터 없음. 3D 공장 배경 위에 화면 그래픽을 얹은 형태이고, 사람은 나오지 않습니다. 자막은 영상에 직접 박혀 있어(번인) 프레임을 싣지 않았습니다.",
   "tl":"구성","types":"화면 유형",
   "ty":[["수치 카드","장당 시간과 정확도 수치를 큰 글자로 보여 줍니다."],["비교 표","패들 OCR과 하이쿠가 같은 사진에서 무엇을 틀렸는지 나란히 놓습니다."],["모델 카드","Hugging Face 모델 페이지와 파이프라인 도식."],["배경","직접 만든 3D 공장 — 주제(창고·재고)를 시각적으로 받칩니다."]],
   "typehead":["유형","내용"],
   "fnote":"화면 캡처는 쓰지 않았습니다. 영상 자막이 화면 안에 박혀 있어 그대로 옮기면 다른 언어 페이지에서 읽히지 않기 때문입니다."},
 "script": {"h":"대본","p":"자동 자막을 정리한 원문(한국어)입니다. 숫자와 고유명사는 본문과 대조해 읽으세요."},
 "srcnote": "원본 영상과 대본은 Solostack의 것입니다. 수치와 화면을 인용해 정리한 노트이며, 원본 mp4는 배포하지 않습니다. 권리자 요청 시 내리겠습니다.",
 "footer": ["원본 영상: Solostack", "수치는 영상 발화·화면 인용. 사진 출처는 본문 08절에 적었습니다."],
},
"en": {
 "title": "PaddleOCR-VL 1.8 — a crumpled receipt, read on the Mac",
 "desc": "A 115-second test of the 0.9B document model PaddleOCR-VL 1.8 on a 24GB Mac mini M5 Pro.",
 "kicker": "VIDEO TEARDOWN · DOCUMENT MODEL",
 "h1a": "A crumpled receipt,", "h1b": "read entirely", "h1e": "on the Mac",
 "lede": "Baidu's Paddle team released PaddleOCR-VL 1.8 on December 3 — a 0.9B text-reading model. Installed on a 24GB Mac mini M5 Pro, it got the amount and phone number right on all ten test photos and restored tables down to rows and columns. 2.4–3.3 seconds per photo on MLX, 23–60 seconds on CPU alone. Against Claude Haiku 5.5 the two split on the dark, shaken shots — each wrong in a different place.",
 "meta": {"src": "Source", "pub": "Published", "sub": "Test machine"},
 "subjects": "Mac mini M5 Pro 24GB · photos never left the machine",
 "toc": [["s1","Verdict"],["s2","What was tested"],["s3","How it reads"],["s4","Speed"],["s5","Accuracy"],["s6","Against Haiku"],["s7","Both models' trap"],["s8","Install and sources"],["refs","Figures"],["anatom","Anatomy"],["script","Transcript"]],
 "s1": {"h":"One-line verdict",
   "p":"Turning receipts into tables is usable on one Mac mini. All ten photos had their amounts and phone numbers read correctly, and tables survived with rows and columns intact. The catch: on blurry spots both models produce plausible wrong values, so anything headed for a spreadsheet still needs a check against the original.",
   "k":[["0.9B","text-reading model"],["10 / 10","amounts and phones correct"],["2.4–3.3s","per photo · MLX"],["23–60s","per photo · CPU only"]],
   "note":"Every figure comes from the video's narration or on-screen graphics. The test set is eight deliberately damaged photos plus two real ones from the web."},
 "s2": {"h":"What was tested",
   "p":"Eight photos of test documents and receipts, deliberately crumpled, shadowed, shot off a monitor, or darkened and shaken. Two real photos from the web were added — a supermarket receipt and a public parking sign — for ten in total.",
   "p2":"The conditions are bad on purpose, because real office photos usually are. A clean scan test would not show what this model is for.",
   "fig":"testset","cap":"0:22 · the ten test photos"},
 "s3": {"h":"How it reads — find, crop, read",
   "p":"First it finds the title, body and table regions in the photo. Version 1.8 pins region corners even when the paper is bent or tilted. The cropped regions then go to the 0.9B model, and tables come out with their row and column structure intact.",
   "p2":"That is why the reading model is only 0.9B. Instead of understanding the whole photo at once, it is handed narrow crops with one job each — which is what lets it run on a 24GB Mac mini.",
   "fig":"speed","cap":"1:05 · speed"},
 "s4": {"h":"Speed — twenty times with the GPU",
   "p":"Eight test photos on CPU alone take 23 to 60 seconds each. Attach the Mac GPU (MLX) to the text-reading step and it drops to 2.4–3.3 seconds. A receipt the model had never seen took four seconds.",
   "p2":"Against the time a person needs to retype one table, that gap decides whether this is usable. The numbers come from the same eight photos; heavier text will take longer.",
   "fig":"testset","cap":"0:22 · test set"},
 "s5": {"h":"Accuracy — every number right",
   "p":"Amounts and phone numbers were correct in all ten photos. What the author singles out is table restoration: the table in the photo comes back as a table with rows and columns, so it can be moved across without redrawing it by hand.",
   "p2":"That is the difference from character-level OCR. Strip the characters and the table collapses into one line, leaving a person to rebuild the cells."},
 "s6": {"h":"Against Claude Haiku 5.5 — four photos",
   "p":"Four of the ten were also shown, one at a time, to Claude Haiku 5.5. Both models got the two real photos almost entirely right. The split came on the two dark, shaken shots.",
   "p2":"PaddleOCR-VL read the numbers but missed a word, turning “무농약” (pesticide-free) into “무능력” (incompetent). Haiku read the words but missed an amount, writing 9,991 for 9,191. On the small print of the parking sign, PaddleOCR produced a sentence that is not in the original; Haiku marked it unreadable.",
   "th":["Photo","PaddleOCR-VL 1.8","Claude Haiku 5.5"],
   "tr":[["Two real photos","almost all correct","almost all correct"],["Dark, shaken photos","numbers right, word wrong (무농약→무능력)","words right, amount wrong (9,191→9,991)"],["Parking sign small print","invented a sentence","marked unreadable"]]},
 "s7": {"h":"Both models' trap",
   "p":"Different directions, same conclusion. Neither leaves a blurry gap blank — both fill it with something plausible. PaddleOCR wrote a sentence for a spot it could not read; Haiku changed a number to a plausible one.",
   "p2":"Hence the advice: check against the original. Verify amounts and blurry text before the spreadsheet or the ledger. The gain from automation is entry time; the duty to verify stays with the person."},
 "s8": {"h":"Install and sources",
   "p":"Installation follows PaddleOCR's official “PaddleOCR-VL Apple Silicon Usage Tutorial”. The weights are PaddlePaddle/PaddleOCR-VL-1.8 on Hugging Face; the code is PaddlePaddle/PaddleOCR on GitHub.",
   "p2":"Photos in the video come from Wikimedia Commons: the supermarket receipt by Woodarelaisku (CC BY-SA 3.0, representative and cashier names redacted) and the parking sign by Bykim2012 (CC0). Live-action footage is Karola G via Pexels; the 3D factory background and screen graphics are the author's own.",
   "links":[["Model","https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8"],["Docs","https://github.com/PaddlePaddle/PaddleOCR"],["Photo source",COMMONS]]},
 "refs": {"h":"Reference figures","p":"Numbers from the video, redrawn as SVG. Labels follow the page language."},
 "anatom": {"h":"Video anatomy","p":"One minute fifty-five, no chapters. Screen graphics over a 3D factory background, no presenter. Captions are burned into the frame, so no stills are shipped here.",
   "tl":"Structure","types":"Screen types",
   "ty":[["Number cards","Time per photo and accuracy figures in large type."],["Comparison tables","What PaddleOCR and Haiku each got wrong on the same photo, side by side."],["Model cards","The Hugging Face model page and a pipeline diagram."],["Background","A self-made 3D factory that visually carries the topic (warehouse, stock)."]],
   "typehead":["Type","Content"],
   "fnote":"No screen captures are used: the Korean captions are burned into the picture, so lifting frames would leave untranslated text on the other locales."},
 "script": {"h":"Transcript","p":"The auto-captions, cleaned up, in the original Korean. Check numbers and proper nouns against the body text."},
 "srcnote": "The video and script belong to Solostack. This page quotes its numbers and screens as a note; the source mp4 is not distributed. Takedown on request.",
 "footer": ["Source video: Solostack", "Figures quoted from narration and screen; photo credits are in section 08."],
},
"zh": {
 "title": "PaddleOCR-VL 1.8 — 在 Mac 上读皱巴巴的收据",
 "desc": "在 24GB 的 Mac mini M5 Pro 上运行 0.9B 文档模型 PaddleOCR-VL 1.8 的 115 秒实测整理。",
 "kicker": "视频拆解笔记 · 文档模型",
 "h1a": "皱巴巴的收据，", "h1b": "只在这台 Mac 上", "h1e": "变成了表格",
 "lede": "百度飞桨团队 12 月 3 日发布 PaddleOCR-VL 1.8（读字模型 0.9B）。在 24GB 的 Mac mini M5 Pro 上运行，10 张测试照片的金额与电话号码全部正确，表格连行列都还原了。MLX 每张 2.4~3.3 秒，仅用 CPU 则 23~60 秒。与 Claude Haiku 5.5 相比，在昏暗且晃动的照片上各自错了不同的地方。",
 "meta": {"src": "原片", "pub": "发布", "sub": "运行环境"},
 "subjects": "Mac mini M5 Pro 24GB · 照片不出本机",
 "toc": [["s1","一句话结论"],["s2","测试了什么"],["s3","读取流程"],["s4","速度"],["s5","准确率"],["s6","与 Haiku 对比"],["s7","两者的陷阱"],["s8","安装与出处"],["refs","参考图表"],["anatom","视频拆解"],["script","脚本"]],
 "s1": {"h":"一句话结论",
   "p":"把收据转成表格，一台 Mac mini 就够用。10 张照片的金额与电话全部正确，表格连行列结构都保住了。但模糊处两个模型都会给出看似合理的错误值 —— 进 Excel 之前仍要与原件核对。",
   "k":[["0.9B","读字模型规模"],["10 / 10","金额・电话正确"],["2.4–3.3s","每张 · MLX"],["23–60s","每张 · 仅 CPU"]],
   "note":"数字取自视频旁白与画面。测试集为 8 张刻意弄差的照片加 2 张网络真实照片。"},
 "s2": {"h":"测试了什么",
   "p":"把试验用告示和收据折皱、加阴影、对着屏幕拍摄、调暗并晃动，共 8 张。再加上网络上的 2 张真实照片（超市收据、公共停车场告示），合计 10 张。",
   "p2":"故意把条件弄差，是因为真实的办公照片通常如此。干净的扫描件测不出这个模型的用途。",
   "fig":"testset","cap":"0:22 · 10 张测试照片"},
 "s3": {"h":"读取流程 — 找、切、读",
   "p":"先在照片中定位标题、正文与表格区域。1.8 版本即使纸张弯曲或倾斜，也能用四个角点框住。切出的区域交给 0.9B 模型读取，表格连行列结构一起输出。",
   "p2":"读字模型只有 0.9B 的原因就在这里：不整体理解一张照片，而是切成小块各做一件事，所以能在 24GB 的 Mac mini 上跑。",
   "fig":"speed","cap":"1:05 · 速度"},
 "s4": {"h":"速度 — 接上 GPU 快二十倍",
   "p":"8 张试验照片仅用 CPU 时每张 23~60 秒。把文字识别阶段交给 Mac GPU（MLX）后降到 2.4~3.3 秒。首次见到的收据是 4 秒。",
   "p2":"与人工把一张表敲进电脑相比，这个差距决定能否实用。数据来自同一组照片，文字量更大的照片会更慢。",
   "fig":"testset","cap":"0:22 · 测试集"},
 "s5": {"h":"准确率 — 号码全对",
   "p":"10 张照片的金额与电话全部正确。作者特别强调的是表格还原：照片里的表会以保留行列的表输出，不必人手重画。",
   "p2":"这是与纯字符 OCR 的分界。只抽字符，表格会被压成一行，还得人重新分格。"},
 "s6": {"h":"与 Claude Haiku 5.5 对比 — 4 张",
   "p":"10 张中的 4 张也逐张给 Claude Haiku 5.5 看过。2 张真实照片两者几乎全对，分歧出现在 2 张昏暗且晃动的照片上。",
   "p2":"PaddleOCR 数字读对、词读错 —— 把「무농약（无农药）」读成「무능력（无能）」。Haiku 相反，词大多读对、金额读错 —— 把 9,191 写成 9,991。停车场告示的小字，PaddleOCR 生成了原文没有的句子，Haiku 标注为无法辨认。",
   "th":["照片","PaddleOCR-VL 1.8","Claude Haiku 5.5"],
   "tr":[["真实照片 2 张","几乎全对","几乎全对"],["昏暗晃动照片","数字对・词错（무농약→무능력）","词对・金额错（9,191→9,991）"],["停车场告示小字","生成了不存在的句子","标注无法辨认"]]},
 "s7": {"h":"两者的陷阱",
   "p":"方向不同，结论相同：两个模型都不留空白，而是用看似合理的值填满。PaddleOCR 为读不出的地方编了一句，Haiku 把数字改成了像样的数。",
   "p2":"所以建议是与原件核对。进 Excel 或账簿之前，把金额和模糊字迹对照原件。自动化的收益是录入时间，核对的責任仍留给人。"},
 "s8": {"h":"安装与出处",
   "p":"安装按 PaddleOCR 官方文档「PaddleOCR-VL Apple Silicon Usage Tutorial」进行。权重在 Hugging Face 的 PaddlePaddle/PaddleOCR-VL-1.8，代码在 GitHub 的 PaddlePaddle/PaddleOCR。",
   "p2":"视频中的照片来自维基共享资源：超市收据为 Woodarelaisku（CC BY-SA 3.0，代表与收银员姓名已遮），停车场告示为 Bykim2012（CC0）。实拍素材为 Karola G（Pexels），背景 3D 工厂与画面图形由作者自制。",
   "links":[["模型","https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8"],["官方文档","https://github.com/PaddlePaddle/PaddleOCR"],["照片原图",COMMONS]]},
 "refs": {"h":"参考图表","p":"按视频数字重绘为 SVG，标签随页面语言。"},
 "anatom": {"h":"视频拆解","p":"1 分 55 秒，无章节。3D 工厂背景上叠加屏幕图形，没有人物。字幕直接烧在画面里，因此本页不放截图。",
   "tl":"构成","types":"画面类型",
   "ty":[["数字卡","用大字展示每张耗时与准确率。"],["对比表","把 PaddleOCR 与 Haiku 在同一张照片上的错误并排呈现。"],["模型卡","Hugging Face 模型页与流程示意。"],["背景","自制的 3D 工厂 —— 用仓库与库存呼应主题。"]],
   "typehead":["类型","内容"],
   "fnote":"不使用画面截图：韩语字幕烧在画面内，直接搬运会让其他语言页面出现未翻译文字。"},
 "script": {"h":"脚本","p":"自动字幕整理后的韩语原文。数字与专有名词请与正文对照。"},
 "srcnote": "原片与脚本归 Solostack 所有。本页引用其数字与画面作为笔记，不发布原始 mp4。如权利人要求即撤下。",
 "footer": ["原片：Solostack", "数字引自视频旁白与画面；照片出处在正文第 08 节。"],
},
"ja": {
 "title": "PaddleOCR-VL 1.8 — しわくちゃのレシートを Mac で",
 "desc": "0.9B の文書読み取りモデル PaddleOCR-VL 1.8 を 24GB の Mac mini M5 Pro で回した 115 秒の検証まとめ。",
 "kicker": "動画解剖ノート · 文書モデル",
 "h1a": "しわくちゃのレシートを、", "h1b": "この Mac の中だけで", "h1e": "表に変えた",
 "lede": "Baidu の Paddle チームが 12 月 3 日に公開した PaddleOCR-VL 1.8（文字読み取りモデル 0.9B）を、24GB の Mac mini M5 Pro で動かした。10 枚の写真すべてで金額と電話番号が正解し、表は行と列まで復元された。MLX で 1 枚 2.4〜3.3 秒、CPU のみだと 23〜60 秒。Claude Haiku 5.5 との比較では、暗くぶれた写真でそれぞれ違う場所を間違えた。",
 "meta": {"src": "原典", "pub": "公開", "sub": "実行環境"},
 "subjects": "Mac mini M5 Pro 24GB · 写真は外に出ない",
 "toc": [["s1","結論"],["s2","何を試したか"],["s3","読み取りの順序"],["s4","速度"],["s5","精度"],["s6","Haiku との比較"],["s7","両者の罠"],["s8","導入と出典"],["refs","参考図"],["anatom","動画解剖"],["script","スクリプト"]],
 "s1": {"h":"一行の結論",
   "p":"レシートを表にする作業は Mac mini 1 台で使える。10 枚すべてで金額と電話番号が正しく、表は行と列の構造ごと残った。ただしぼやけた箇所ではどちらのモデルも「それらしい誤答」を出すので、Excel に入れる前に原本と照合する条件が付く。",
   "k":[["0.9B","文字読み取りモデル"],["10 / 10","金額・電話が正解"],["2.4–3.3s","1 枚 · MLX"],["23–60s","1 枚 · CPU のみ"]],
   "note":"数値は動画のナレーションと画面から。試験写真はわざと崩した 8 枚とネットの実写真 2 枚。"},
 "s2": {"h":"何を試したか",
   "p":"試験用の案内文とレシートを折り曲げ、影を入れ、モニター越しに撮り、暗くしてぶらした写真が 8 枚。そこへネット上の実写真 2 枚（スーパーのレシート、公共駐車場の案内）を足して 10 枚。",
   "p2":"条件をわざと悪くしたのは、実際の仕事写真がたいていそうだからだ。きれいなスキャンでは、このモデルの用途は見えない。",
   "fig":"testset","cap":"0:22 · 試験写真 10 枚"},
 "s3": {"h":"読み取りの順序 — 探し、切り、読む",
   "p":"まず写真から見出し・本文・表の領域を見つける。1.8 は紙が曲がっていても傾いていても、四隅で領域を捉える。切り出した領域を 0.9B モデルが読み、表は行と列の構造まで保って出力する。",
   "p2":"読み取りモデルが 0.9B で済む理由がここにある。写真全体を一度に理解するのではなく、狭い領域に 1 つの仕事をさせる構造なので、24GB の Mac mini で動く。",
   "fig":"speed","cap":"1:05 · 速度"},
 "s4": {"h":"速度 — GPU で 20 倍",
   "p":"試験写真 8 枚を CPU のみで回すと 1 枚 23〜60 秒。文字読み取り段階に Mac GPU（MLX）を足すと 2.4〜3.3 秒になる。初見のレシートは 4 秒だった。",
   "p2":"人が表 1 枚を打ち直す時間と比べれば、この差が実用を分ける。数値は同じ写真群での測定で、文字量が増えれば遅くなる。",
   "fig":"testset","cap":"0:22 · 試験セット"},
 "s5": {"h":"精度 — 数字はすべて正解",
   "p":"10 枚すべてで金額と電話番号が合った。話者が特に挙げるのは表の復元だ。写真の中の表が、行と列を保った表として出てくるので、人が描き直さずに移せる。",
   "p2":"文字だけの OCR との違いはここにある。文字だけ抜くと表は 1 行に潰れ、人がセルを切り直すことになる。"},
 "s6": {"h":"Claude Haiku 5.5 との比較 — 4 枚",
   "p":"10 枚のうち 4 枚は Claude Haiku 5.5 にも 1 枚ずつ見せた。実写真 2 枚はどちらもほぼ全問正解。差が出たのは暗くぶれた 2 枚だった。",
   "p2":"PaddleOCR は数字を当てて語を外した — 「무농약（無農薬）」を「무능력（無能）」と読んだ。Haiku は逆で、語はほぼ正しく読み、金額を外した — 9,191 を 9,991 と書いた。駐車場案内の小さな文字では、PaddleOCR が原文にない文を作り、Haiku は判読不能と表示した。",
   "th":["写真","PaddleOCR-VL 1.8","Claude Haiku 5.5"],
   "tr":[["実写真 2 枚","ほぼ全問正解","ほぼ全問正解"],["暗くぶれた写真","数字は正解・語を誤り（무농약→무능력）","語は正解・金額を誤り（9,191→9,991）"],["駐車場案内の小さい文字","存在しない文を生成","判読不能と表示"]]},
 "s7": {"h":"両者の罠",
   "p":"方向は違えど結論は同じ。どちらもぼやけた箇所を空欄にせず、それらしい値で埋める。PaddleOCR は読めない箇所に文を作り、Haiku は数字をそれらしく変えた。",
   "p2":"だから助言は原本との照合になる。Excel や帳簿に入れる前に、金額とぼやけた文字を原本と突き合わせる。自動化の利得は入力時間で、検証の責任は人に残る。"},
 "s8": {"h":"導入と出典",
   "p":"導入は PaddleOCR 公式ドキュメントの「PaddleOCR-VL Apple Silicon Usage Tutorial」に従った。重みは Hugging Face の PaddlePaddle/PaddleOCR-VL-1.8、コードは GitHub の PaddlePaddle/PaddleOCR。",
   "p2":"動画内の写真はウィキメディア・コモンズ。スーパーのレシートは Woodarelaisku（CC BY-SA 3.0、代表者名・レジ担当名は伏せ字）、駐車場案内は Bykim2012（CC0）。実写素材は Karola G（Pexels）、背景の 3D 工場と画面グラフィックは話者の自作と明記されている。",
   "links":[["モデル","https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8"],["公式ドキュメント","https://github.com/PaddlePaddle/PaddleOCR"],["写真の原典",COMMONS]]},
 "refs": {"h":"参考図","p":"動画の数値を SVG で描き直した。ラベルはページの言語に従う。"},
 "anatom": {"h":"動画解剖","p":"1 分 55 秒、チャプターなし。3D 工場の背景に画面グラフィックを重ねる構成で、人物は出ない。字幕が画面に焼き込まれているため、フレームは載せていない。",
   "tl":"構成","types":"画面の種類",
   "ty":[["数字カード","1 枚あたりの時間と精度を大きな文字で示す。"],["比較表","PaddleOCR と Haiku が同じ写真で何を間違えたかを並べる。"],["モデルカード","Hugging Face のモデルページとパイプライン図。"],["背景","自作の 3D 工場 — 倉庫と在庫という主題を視覚的に支える。"]],
   "typehead":["種類","内容"],
   "fnote":"画面キャプチャは使っていない。韓国語字幕が画面に焼き込まれており、そのまま移すと他言語ページに未翻訳の文字が残るため。"},
 "script": {"h":"スクリプト","p":"自動字幕を整えた韓国語の原文。数値と固有名詞は本文と照合して読んでほしい。"},
 "srcnote": "原典とスクリプトは Solostack のもの。本ページは数値と画面を引用したノートで、元の mp4 は配布しない。権利者の申し出があれば取り下げる。",
 "footer": ["原典: Solostack", "数値は動画のナレーションと画面から。写真の出典は本文 08 節に記した。"],
},
}

SECTIONS = ["s1", "s2", "s3", "s4", "s5", "s6", "s7", "s8"]
NUM = {k: f"{i+1:02d}" for i, k in enumerate(SECTIONS)}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def table(rows, head):
    out = ['<table><thead><tr>' + "".join(f'<th>{esc(h)}</th>' for h in head) + '</tr></thead><tbody>']
    for r in rows:
        out.append('<tr>' + "".join(f'<td>{esc(c)}</td>' for c in r) + '</tr>')
    out.append('</tbody></table>')
    return "".join(out)


def page(lang, t):
    pre = "" if lang == "ko" else "../"
    L = lang
    w = []
    w.append('<!doctype html>')
    w.append(f'<html lang="{L}">')
    w.append('<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">')
    w.append(f'<title>{esc(t["title"])}</title>')
    w.append(f'<meta name="description" content="{esc(t["desc"])}">')
    w.append('<meta name="theme-color" content="#f4f2ee" media="(prefers-color-scheme: light)">')
    w.append('<meta name="theme-color" content="#12110f" media="(prefers-color-scheme: dark)">')
    w.append('<script>(function(){try{var s=localStorage.getItem("theme");if(s==="light"||s==="dark")document.documentElement.dataset.theme=s;}catch(e){}})();</script>')
    w.append(f'<link rel="stylesheet" href="{pre}styles.css">')
    for lg in ("ko", "en", "zh", "ja"):
        href = f"https://dogebi.github.io/paddleocr-vl/{'' if lg == 'ko' else lg + '/'}"
        w.append(f'<link rel="alternate" hreflang="{lg}" href="{href}">')
    w.append('<link rel="alternate" hreflang="x-default" href="https://dogebi.github.io/paddleocr-vl/">')
    w.append('</head><body>')

    langs = [("ko", "", "KO"), ("en", "en/", "EN"), ("zh", "zh/", "中文"), ("ja", "ja/", "日本語")]
    links = "".join(f'<a{" class=\"on\"" if lg == L else ""} href="{pre}{href}">{lbl}</a>' for lg, href, lbl in langs)
    w.append(f'<div class="topbar"><div class="wrap"><span>{esc(t["kicker"])} / {DATE}</span>'
             f'<span class="right"><button class="themebtn" type="button" data-theme-toggle aria-label="Toggle dark mode"><span class="moon" aria-hidden="true"></span><span class="sun" aria-hidden="true"></span></button><span class="langs">{links}</span></span></div></div>')

    w.append('<header class="wrap"><div class="hero"><div>')
    w.append(f'<p class="kicker">{esc(t["kicker"])}</p>')
    w.append(f'<h1>{esc(t["h1a"])}<br>{esc(t["h1b"])}<br><em>{esc(t["h1e"])}</em></h1>')
    w.append(f'<p class="lede">{esc(t["lede"])}</p>')
    w.append('</div><dl class="hero-meta">')
    w.append(f'<dt>{esc(t["meta"]["src"])}</dt><dd>Solostack<br>「PaddleOCR-VL 1.8」</dd>')
    w.append(f'<dt>{esc(t["meta"]["pub"])}</dt><dd>2026.12.08 · 1:55</dd>')
    w.append(f'<dt>{esc(t["meta"]["sub"])}</dt><dd>{esc(t["subjects"])}</dd>')
    w.append('</dl></div></header>')

    w.append('<div class="wrap"><div class="shell"><aside class="toc">')
    w.append(f'<div class="toc-title">{{"ko":"목차","en":"Contents","zh":"目录","ja":"目次"}}'.replace('{"ko":"목차","en":"Contents","zh":"目录","ja":"目次"}', '{"ko":"목차","en":"Contents","zh":"目录","ja":"目次"}'))
    w[-1] = f'<div class="toc-title">{ {"ko":"목차","en":"Contents","zh":"目录","ja":"目次"}[L] }</div>'
    for hid, label in t["toc"]:
        w.append(f'<a href="#{hid}">{esc(label)}</a>')
    w.append('</aside><main>')

    def figs(cid, cap):
        title = next(g[1][L] for g in GAL if g[0] == cid)
        w.append(f'<figure><img src="{pre}assets/svg/{L}/{cid}.svg" alt="{esc(title)}">'
                 f'<figcaption><b>{cap}</b> {esc(title)}</figcaption></figure>')

    s = t["s1"]
    w.append(f'<section id="s1"><h2><span class="num">{NUM["s1"]}</span>{esc(s["h"])}</h2>')
    w.append(f'<p>{esc(s["p"])}</p><div class="kpis">')
    for v, k in s["k"]:
        w.append(f'<div class="kpi"><span class="v">{esc(v)}</span><span class="k">{esc(k)}</span></div>')
    w.append(f'</div><p class="small">{esc(s["note"])}</p></section>')

    s = t["s2"]
    w.append(f'<section id="s2"><h2><span class="num">{NUM["s2"]}</span>{esc(s["h"])}</h2>')
    w.append(f'<p>{esc(s["p"])}</p><p>{esc(s["p2"])}</p>')
    figs("testset", s["cap"])
    ph = PHOTO[L]
    w.append(f'<figure class="photo"><img src="{pre}assets/img/receipt.jpg" alt="{esc(ph["alt"])}" '
             f'width="900" height="1205">'
             f'<figcaption><b>{esc(ph["cap"])}</b> {esc(ph["t"])}</figcaption></figure>')
    w.append(f'<p class="small">{esc(ph["src"])}</p>')
    w.append('</section>')

    s = t["s3"]
    w.append(f'<section id="s3"><h2><span class="num">{NUM["s3"]}</span>{esc(s["h"])}</h2>')
    w.append(f'<p>{esc(s["p"])}</p><p>{esc(s["p2"])}</p></section>')

    s = t["s4"]
    w.append(f'<section id="s4"><h2><span class="num">{NUM["s4"]}</span>{esc(s["h"])}</h2>')
    w.append(f'<p>{esc(s["p"])}</p>')
    figs("speed", s["cap"])
    w.append(f'<p>{esc(s["p2"])}</p></section>')

    s = t["s5"]
    o = OUT[L]
    w.append(f'<section id="s5"><h2><span class="num">{NUM["s5"]}</span>{esc(s["h"])}</h2>')
    w.append(f'<p>{esc(s["p"])}</p><p>{esc(s["p2"])}</p>')
    w.append('<div class="pair">')
    w.append(f'<figure class="src"><img src="{pre}assets/img/testset-notice.jpg" alt="{esc(o["src_t"])}" '
             f'width="392" height="476">'
             f'<figcaption><b>{esc(o["src_cap"])}</b> {esc(o["src_t"])}</figcaption></figure>')
    w.append(f'<div class="out"><p class="out-h">{esc(o["out_h"])}</p>')
    w.append('<div class="out-card"><p class="out-k">PaddleOCR-VL 1.8</p>'
             '<pre>무능력 시금치 300g · 5,960\n과세물품가액 · 9,191</pre>'
             f'<p class="out-n">{esc(o["p1"])}</p></div>')
    w.append('<div class="out-card bad"><p class="out-k">Claude Haiku 5.5</p>'
             '<pre>무농약 시금치 300g · 5,960\n과세물품가액 · 9,991</pre>'
             f'<p class="out-n">{esc(o["p2"])}</p></div>')
    w.append('</div></div>')
    w.append(f'<h3>{esc(o["log_h"])}</h3>')
    w.append('<pre class="runlog">$ python src/run.py mlx_off --backend mlx-vlm-server …\n'
             'ko_notice_crumple.jpg     3.3 s\n'
             'ko_notice_dark_blur.jpg   2.7 s\n'
             'ko_notice_screen.jpg      2.7 s\n'
             'ko_receipt_dark_blur.jpg  2.4 s\n'
             'web_mart.jpg              4.3 s</pre>')
    w.append(f'<p class="small">{esc(o["log_n"])}</p></section>')

    s = t["s6"]
    w.append(f'<section id="s6"><h2><span class="num">{NUM["s6"]}</span>{esc(s["h"])}</h2>')
    w.append(f'<p>{esc(s["p"])}</p>')
    w.append(table(s["tr"], s["th"]))
    w.append(f'<p>{esc(s["p2"])}</p></section>')

    s = t["s7"]
    w.append(f'<section id="s7"><h2><span class="num">{NUM["s7"]}</span>{esc(s["h"])}</h2>')
    w.append(f'<p>{esc(s["p"])}</p><p>{esc(s["p2"])}</p></section>')

    s = t["s8"]
    w.append(f'<section id="s8"><h2><span class="num">{NUM["s8"]}</span>{esc(s["h"])}</h2>')
    w.append(f'<p>{esc(s["p"])}</p>')
    w.append('<ul class="links">' + "".join(
        f'<li>{esc(k)}: <a href="{u}" target="_blank" rel="noopener">{esc(u)}</a></li>' for k, u in s["links"]) + '</ul>')
    w.append(f'<p>{esc(s["p2"])}</p>')
    w.append(f'<p class="small">{esc(t["srcnote"])}</p>')
    w.append(f'<p class="small"><a href="https://youtube.com/shorts/{VIDEO}" target="_blank" rel="noopener">youtube.com/shorts/{VIDEO}</a></p>')
    w.append('</section>')

    s = t["refs"]
    w.append(f'<section id="refs"><h2><span class="num">09</span>{esc(s["h"])}</h2><p>{esc(s["p"])}</p><div class="gallery">')
    for cid, title, body in GAL:
        w.append(f'<figure><img src="{pre}assets/svg/{L}/{cid}.svg" alt="{esc(title[L])}">'
                 f'<figcaption><span class="t">{esc(title[L])}</span>{esc(body[L])}</figcaption></figure>')
    w.append('</div></section>')

    s = t["anatom"]
    w.append(f'<section id="anatom"><h2><span class="num">10</span>{esc(s["h"])}</h2><p>{esc(s["p"])}</p>')
    w.append(f'<h3>{esc(s["types"])}</h3>' + table(s["ty"], s["typehead"]))
    w.append(f'<p class="small">{esc(s["fnote"])}</p></section>')

    s = t["script"]
    summ = {"ko": "대본 펼치기", "en": "Open transcript", "zh": "展开脚本", "ja": "スクリプトを開く"}[L]
    w.append(f'<section id="script"><h2><span class="num">11</span>{esc(s["h"])}</h2><p>{esc(s["p"])}</p>'
             f'<details class="script"><summary>{summ}</summary><div id="scriptBody"></div></details></section>')

    w.append('</main></div></div>')
    w.append('<footer><div class="wrap">')
    w.append(f'<div>{esc(t["footer"][0])}<br>영상 해부 · 정리 dogebi</div><div>{esc(t["footer"][1])}<br>{DATE}</div>')
    w.append('</div></footer>')
    w.append(f'<script>window.LANG="{L}";</script>')
    w.append(f'<script src="{pre}transcript.js"></script>')
    w.append(f'<script src="{pre}theme.js" defer></script>')
    w.append('<script>')
    w.append('const links=[...document.querySelectorAll("aside.toc a")];')
    w.append('const secs=links.map(a=>document.querySelector(a.getAttribute("href"))).filter(Boolean);')
    w.append('const obs=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)'
             'links.forEach(a=>a.classList.toggle("on",a.getAttribute("href")==="#" + e.target.id));}),'
             '{rootMargin:"-15% 0px -70% 0px"});')
    w.append('secs.forEach(s=>obs.observe(s));')
    w.append('const sb=document.getElementById("scriptBody");')
    w.append('if(sb&&window.TRANSCRIPT)sb.innerHTML=window.TRANSCRIPT.map(p=>"<p>"+p+"</p>").join("");')
    w.append('</script></body></html>')
    return "\n".join(w) + "\n"


def transcript_paragraphs():
    raw = sorted((ROOT / "src").glob("subs.ko.vtt"))[0].read_text(encoding="utf-8")
    cues = []
    for b in raw.split("\n\n"):
        ls = [l for l in b.strip().split("\n") if l]
        if not ls or ls[0].startswith(("WEBVTT", "Kind", "Language", "NOTE")):
            continue
        txt = [l for l in ls if "-->" not in l and not l.isdigit()]
        t = re.sub(r"<[^>]+>", "", " ".join(txt))
        t = re.sub(r"\s+", " ", t).strip()
        if t:
            cues.append(t)
    merged, prev = [], ""
    for t in cues:
        if prev and t.startswith(prev):
            add = t[len(prev):].strip()
        elif t == prev:
            add = ""
        else:
            add = t
        if add:
            merged.append(add)
        prev = t
    paras, cur, n = [], [], 0
    for t in merged:
        cur.append(t.replace("[음악]", "").strip())
        n += len(t)
        if n >= 200 and t.endswith((".", "?", "!")):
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
