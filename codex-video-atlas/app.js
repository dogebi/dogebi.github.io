// 다국어 장면 해설·검색·발표·실행 루프와 로컬 영상 프레임 탐색을 관리한다.
(() => {
  'use strict';
  const UI = {
    skip:['본문으로 건너뛰기','跳到正文','本文へスキップ','Skip to content'],
    nav:['주요 메뉴','主要菜单','メインメニュー','Main navigation'],
    explore:['장면 탐색','场景浏览','場面を探す','Explore scenes'],loop:['실행 루프','执行循环','実行ループ','Execution loop'],frames:['프레임 실험실','帧实验室','フレーム実験室','Frame lab'],method:['분석 방법','分析方法','分析方法','Method'],language:['언어','语言','言語','Language'],
    dark:['다크 모드','深色模式','ダークモード','Dark mode'],light:['라이트 모드','浅色模式','ライトモード','Light mode'],present:['발표 모드','演示模式','プレゼンモード','Present'],
    headlineA:['코드가 바뀌기','代码改变之前，','コードが変わる','Before the code'],headlineB:['전까지의','那些来回','その間の','changes, a series'],headlineC:['작은 왕복들.','传递的小事。','小さな往復。','of small exchanges.'],
    lead:['모델의 답장이 실행이 되기까지. 하나의 영상을 11개 관찰 지점으로 나누고, 도구·기록·권한이 연결되는 방식을 직접 따라갑니다.','从模型回复到实际执行，把一条视频拆成 11 个观察点，追踪工具、记录与权限如何连接。','モデルの返答が実行になるまで。1本の動画を11の観察点に分け、ツール・記録・権限のつながりを追います。','Follow a model response into real execution. Explore 11 observation points connecting tools, history and permissions.'],
    start:['첫 장면부터 읽기 ↘','从第一幕开始 ↘','最初の場面から読む ↘','Start with the first scene ↘'],runtime:['원본 영상 길이','原视频时长','原動画の長さ','Original runtime'],chapters:['챕터별 대표 프레임','章节代表帧','章ごとの代表フレーム','Chapter reference frames'],analysisFile:['로컬 분석 파일','本地分析文件','ローカル分析ファイル','Local analysis file'],
    mapTitle:['서로 다른 책임, 하나의 루프','不同的责任，同一个循环','異なる責任、ひとつのループ','DISTINCT ROLES, ONE LOOP'],diagram:['모델과 실행기가 요청과 결과를 주고받는 개념도','模型与执行器交换请求和结果的概念图','モデルと実行器が要求と結果を交換する概念図','Concept diagram: model and runner exchange requests and results'],
    model:['모델','模型','モデル','Model'],propose:['다음 행동 제안','提出下一步行动','次の行動を提案','Propose an action'],runner:['실행기','执行器','実行器','Runner'],execute:['도구를 실제 실행','实际执行工具','ツールを実行','Execute a tool'],request:['구조화된 요청','结构化请求','構造化された要求','Structured request'],evidence:['실행 결과와 근거','执行结果与证据','実行結果と根拠','Results and evidence'],boundary:['권한과 기록','权限与记录','権限と記録','Permissions & history'],
    mapNote:['사이트에서 새로 그린 개념도. 원본 화면과 자체 해석을 구분해 표시합니다.','本站重新绘制的概念图。原视频画面与独立分析分开标示。','このサイトで新しく描いた概念図。原画面と独自の解釈を分けています。','An original diagram for this site. Source frames and independent interpretation are labeled separately.'],
    exploreTitle:['장면을 고르면, 구조가 보입니다.','选择场景，看清结构。','場面を選び、構造を見る。','Choose a scene. See the structure.'],
    exploreNote:['11개 챕터를 언어별 실제 SVG로 다시 그렸습니다. 원본 캡처가 아닌 독립 재구성 도식이며, 원본 관찰 시점은 링크로 확인할 수 있습니다.','11 个章节均重绘为各语言的真 SVG。这是独立重构图，并非原片截图；原始观察时间可通过链接查看。','11章を各言語の実ベクターSVGで描き直しました。原動画のキャプチャではなく独立した再構成図です。観察時点はリンクで確認できます。','All 11 chapters are redrawn as real SVGs in each language. These are independent reconstructions, not source captures. Timestamp links lead to the original observations.'],
    sourceStill:['재구성 SVG · 원본 관찰 시점','重构 SVG · 原片观察时间','再構成SVG・原動画の観察時点','Reconstructed SVG · source reference time'],previous:['이전 챕터','上一章','前の章','Previous chapter'],next:['다음 챕터','下一章','次の章','Next chapter'],watch:['원본에서 보기 ↗','查看原片 ↗','原動画で見る ↗','Watch at source ↗'],observation:['원본 화면 관찰','原片画面观察','原画面の観察','Observed in the source'],myApplication:['내 설계에 적용','应用到我的设计','自分の設計に活用','Apply to your design'],chapterNav:['챕터 탐색','章节导航','章のナビゲーション','Chapter navigation'],
    search:['내용으로 챕터 찾기','按内容查找章节','内容から章を探す','Find a chapter by content'],searchHint:['도구, 권한, 요약…','工具、权限、摘要…','ツール、権限、要約…','Tools, permissions, summaries…'],filter:['주제 필터','主题筛选','テーマで絞る','Filter by theme'],all:['전체 주제','全部主题','全テーマ','All themes'],tools:['도구','工具','ツール','Tools'],context:['맥락','上下文','文脈','Context'],guard:['권한','权限','権限','Permissions'],overview:['개요','概览','概要','Overview'],architecture:['구조','架构','構造','Architecture'],empty:['일치하는 챕터가 없습니다. 검색어나 필터를 바꿔보세요.','没有匹配章节，请更换关键词或筛选。','一致する章がありません。検索語やフィルターを変更してください。','No matching chapters. Try another query or filter.'],results:['개 챕터','个章节','章','chapters'],
    auto:['자동 재생','自动播放','自動再生','Auto-play'],pause:['일시 정지','暂停','一時停止','Pause'],fullscreen:['전체 화면','全屏','全画面','Full screen'],exitFull:['전체 화면 종료','退出全屏','全画面を終了','Exit full screen'],exit:['문서로 돌아가기','返回文档','文書に戻る','Back to document'],keyboard:['← → 장면 · P 재생 · F 전체 화면 · Esc 종료','← → 场景 · P 播放 · F 全屏 · Esc 退出','← → 場面・P 再生・F 全画面・Esc 終了','← → scenes · P play · F full screen · Esc exit'],fullscreenDenied:['브라우저가 전체 화면을 허용하지 않았습니다.','浏览器未允许全屏。','ブラウザーが全画面を許可しませんでした。','The browser did not allow full screen.'],
    loopTitle:['한 번의 답장보다 긴, 실행의 한 바퀴.','比一次回复更长的执行循环。','一度の返答より長い実行の一周。','One execution loop, beyond a single reply.'],simNote:['아래는 이 사이트가 만든 개념 시뮬레이터입니다. 실제 Codex 실행이나 파일 변경을 하지 않습니다.','以下为本站制作的概念模拟器，不会运行 Codex 或修改文件。','このサイト独自の概念シミュレーターです。実際のCodex実行やファイル変更は行いません。','An illustrative simulator created for this site. It does not run Codex or change files.'],step:['다음 단계 →','下一步 →','次の段階 →','Next step →'],reset:['처음으로','重置','最初に戻る','Reset'],
    framesTitle:['프레임 사이를 직접 살펴보세요.','亲自查看帧与帧之间。','フレームの間を自分で見る。','Look between the frames yourself.'],localNote:['로컬 영상 파일을 선택하면 브라우저 안에서만 처리합니다. 서버에 업로드하지 않습니다.','所选本地视频仅在浏览器内处理，不上传到服务器。','ローカル動画はブラウザー内だけで処理し、サーバーへアップロードしません。','Selected video files stay in your browser. They are not uploaded to a server.'],
    frameScope:['공개 사이트는 11개 챕터의 재구성 SVG를 제공합니다. 실제 영상 프레임은 로컬 파일에서 확인하세요. FPS가 다른 파일은 값을 수정해야 하며, 브라우저 seek는 코덱에 따라 프레임 정밀도가 달라질 수 있습니다.','公开网站提供 11 个章节的重构 SVG，实际视频帧请通过本地文件查看。不同文件需调整 FPS；浏览器跳转精度取决于编解码器。','公開サイトは11章の再構成SVGを提供します。実際の動画フレームはローカルファイルで確認してください。FPSとシーク精度はファイルとコーデックに依存します。','The public site provides reconstructed SVGs for 11 chapters. Inspect actual video frames through a local file. Set its real FPS; seek precision depends on the codec.'],
    chooseFile:['영상 파일 선택','选择视频文件','動画ファイルを選択','Choose a video file'],fps:['파일의 FPS','文件 FPS','ファイルのFPS','File FPS'],localVideo:['선택한 로컬 영상','所选本地视频','選択したローカル動画','Selected local video'],canvas:['캡처한 로컬 프레임','已截取的本地帧','キャプチャしたローカルフレーム','Captured local frame'],noFile:['아직 선택한 파일이 없습니다.','尚未选择文件。','ファイルは未選択です。','No file selected yet.'],captureHint:['원하는 시점에서 프레임 캡처를 누르세요.','在所需时间点点击截取帧。','目的の時点でフレームをキャプチャしてください。','Choose a position and capture a frame.'],position:['영상 위치','视频位置','動画の位置','Video position'],framePrev:['−1 프레임','−1 帧','−1フレーム','−1 frame'],frameNext:['+1 프레임','+1 帧','+1フレーム','+1 frame'],capture:['프레임 캡처','截取帧','フレームをキャプチャ','Capture frame'],download:['PNG 저장','保存 PNG','PNGを保存','Save PNG'],loaded:['로컬 파일 준비됨','本地文件已就绪','ローカルファイルの準備完了','Local file ready'],invalidFps:['FPS는 1~240 범위의 숫자로 입력하세요.','FPS 请输入 1 至 240 之间的数字。','FPSは1〜240の数値を入力してください。','Enter an FPS value between 1 and 240.'],fileError:['이 파일을 브라우저에서 재생할 수 없습니다. 다른 MP4/WebM 파일을 선택하세요.','浏览器无法播放此文件，请选择其他 MP4/WebM 文件。','再生できない形式です。別のMP4/WebMを選んでください。','This file cannot be played here. Choose another MP4 or WebM.'],captured:['캡처 시점 / 프레임 추정값','截取时间 / 估算帧号','キャプチャ時点 / 推定フレーム番号','Captured time / estimated frame index'],aligned:['같은 편집본을 선택한 경우 이 시점의 원본 챕터','若选择相同剪辑版，此时间对应的原片章节','同じ編集版を選んだ場合の原動画の章','Source chapter at this time, if the selected file is the same edit'],
    methodTitle:['확인한 것과, 아직 모르는 것.','已确认的，与尚不确定的。','確かめたことと、まだ不明なこと。','What we observed. What remains unknown.'],basis:['내용의 근거','内容依据','内容の根拠','Content evidence'],basisText:['영상의 공개 챕터, 한국어 자동 자막, 대표 프레임을 대조했습니다. 자동 자막은 고유명사 오인식이 있어 그대로 전사하지 않고 해설을 새로 작성했습니다.','对照了公开章节、韩文自动字幕和代表帧。自动字幕可能误识别专有名词，因此采用独立分析而非完整转录。','公開章・韓国語自動字幕・代表フレームを照合しました。固有名詞の誤認識があるため、そのまま転記せず独自に解説しました。','Public chapters, Korean automatic captions and reference frames were cross-checked. Captions contain proper-name errors, so the commentary is independently written rather than a transcript.'],
    visual:['화면 제작 분석','画面制作分析','画面制作の分析','Visual production'],visualText:['등각 투영 그래픽과 코드 발췌, 확대·강조·자막을 조합한 설명형 모션 그래픽이 관찰됩니다. 원본 프로젝트 파일이 없어 실제 3D 렌더러·슬라이드·합성 프로그램의 이름과 AI 사용 여부는 확정할 수 없습니다.','可观察到等距图形、代码摘录、放大、高亮与字幕组成的解说型动态图形。没有项目源文件，无法确认具体 3D、幻灯片、合成工具或是否使用 AI。','等角図形、コード抜粋、拡大・強調・字幕を組み合わせた説明型モーショングラフィックスが見られます。元プロジェクトがないため使用ソフトやAI利用は断定できません。','The observed design combines isometric graphics, code excerpts, zooms, highlights and captions. Without source project files, the exact renderer, slide or compositing software and any AI involvement remain unknown.'],
    audio:['음성·음악','语音与音乐','音声・音楽','Voice and music'],audioText:['한국어 설명은 자막으로 확인했습니다. 음성을 직접 청취해 검증하지 않았으므로 성우/TTS, 음악 출처, BPM과 효과음 시점은 확정하지 않습니다.','韩语解说通过字幕确认。未直接听审音频，因此不确定真人/TTS、音乐来源、BPM 或音效时间点。','韓国語の解説は字幕で確認しました。音声を直接聴いていないため、人声/TTS、音楽の出典、BPM、効果音の時点は断定しません。','Korean narration is evidenced by captions. Audio was not directly audited, so human/TTS origin, music provenance, BPM and sound-effect timing are not asserted.'],
    toolReview:['도구와 수동 검토','工具与人工复核','ツールと目視確認','Tools and manual review'],toolReviewText:['rea-video로 장면을 분석하고 agent가 대표 이미지와 장면 접촉 시트를 시각 검토했습니다. 외부 VLM은 사용하지 않았습니다. 통계적 분류는 원본 제작 도구의 증명이 아닙니다.','使用 rea-video 分析镜头，并由 agent 目视复核代表图与镜头接触表。未使用外部 VLM。统计分类不能证明原始制作工具。','rea-videoで場面を解析し、agentが代表画像とコンタクトシートを目視確認しました。外部VLMは未使用です。統計分類は制作ツールの証明ではありません。','rea-video analyzed shot boundaries, and the agent visually reviewed representative frames and shot contact sheets. No external VLM was used. Statistical classification does not prove which production tools were used.'],
    version:['버전의 경계','版本边界','バージョンの境界','Version boundaries'],versionText:['원본 게시일은 2026-12-03입니다. 영상의 모델명·기본 권한·토큰 한도·압축 임계값은 설명 당시의 주장으로 취급합니다. 이 사이트는 해당 수치를 현재 모든 환경의 기본값으로 검증하지 않았습니다.','原片发布于 2026-12-03。模型名、默认权限、token 上限与压缩阈值视为视频当时的说法，本站未验证其适用于当前所有环境。','公開日は2026-12-03です。モデル名・既定権限・トークン上限・圧縮閾値は当時の説明として扱い、全環境の現在値とは検証していません。','The original was published on 2026-12-03. Model names, default permissions, token limits and compaction thresholds are treated as claims made in that video, not verified defaults for every current environment.'],
    replicate:['내 방식으로 재현','以自己的方式重做','自分の方法で再現','Rebuild in your own way'],replicateText:['먼저 대본을 질문→근거→실험 순으로 구성하고, SVG로 역할과 데이터 흐름을 그립니다. 코드 인용은 실제 확인한 버전을 표시하고, CSS로 강조·순차 등장을 구현합니다. 복잡한 입체 움직임이 필요할 때만 3D 도구를 추가합니다.','先按问题→证据→实验组织脚本，再用 SVG 绘制角色和数据流。代码引用注明已核实的版本，用 CSS 制作高亮和顺序入场；复杂立体运动才引入 3D 工具。','台本を問い→根拠→実験の順で構成し、SVGで役割とデータの流れを描きます。確認した版のコードを引用し、CSSで強調や順次表示を実装します。複雑な立体運動にだけ3Dを追加します。','Structure your script as question → evidence → experiment. Draw roles and data flow with SVG, identify the verified code version, and use CSS for highlights and staged entrances. Add 3D only when spatial motion requires it.'],
    sourceTitle:['분석의 출발점.','分析的起点。','分析の出発点。','Where this analysis begins.'],originalTitle:['원본 제목. 코딩 에이전트 작동 원리 완전 해부, Codex AI는 어떻게 코딩을 잘 할 수 있었을까?','原片标题（韩文保留）。코딩 에이전트 작동 원리 완전 해부, Codex AI는 어떻게 코딩을 잘 할 수 있었을까?','原題（韓国語のまま）。코딩 에이전트 작동 원리 완전 해부, Codex AI는 어떻게 코딩을 잘 할 수 있었을까?','Original title (retained in Korean): 코딩 에이전트 작동 원리 완전 해부, Codex AI는 어떻게 코딩을 잘 할 수 있었을까?'],
    credit:['이 사이트의 SVG는 원본 관찰에 기반해 dogebi가 새로 구성한 도식입니다. 원본 영상은 원저작자의 자료이며, 이 사이트는 원저작자·OpenAI의 공식 문서나 제휴 서비스가 아닙니다. 실제 원본 화면은 타임코드 링크에서 확인하세요.','本站 SVG 是 dogebi 基于原片观察独立重构的图解。原视频属于原作者，本站并非原作者或 OpenAI 的官方文档或合作服务。实际原画面请通过时间码链接查看。','SVGはdogebiが原動画の観察を基に新たに構成した図です。原動画は原著作者の資料であり、当サイトは原著作者やOpenAIの公式資料・提携サービスではありません。実際の画面は原動画で確認してください。','The SVGs are original dogebi diagrams reconstructed from observations of the source. The video belongs to its creator; this is not official documentation or an affiliated service of the creator or OpenAI. Follow timestamp links for actual source footage.'],
    vectorOpen:['SVG 원본 확대 ↗','放大 SVG 原图 ↗','SVG原図を拡大 ↗','Open full SVG ↗'],
    designRef:['스타일 참고 · 로컬 AI 하드웨어 가이드 ↗','样式参考 · 本地 AI 硬件指南 ↗','スタイル参考・ローカルAIハードウェアガイド ↗','Style reference · Local AI Hardware Guide ↗'],top:['맨 위로 ↑','返回顶部 ↑','先頭へ ↑','Back to top ↑']
  };
  const STEPS = [
    {name:['목표를 기록','记录目标','目標を記録','Record the goal'],detail:['요청·작업 범위·성공 조건을 기록한다. 이 단계의 문장은 아직 실행 결과가 아니다.','记录请求、范围和成功条件，此时文本尚不是执行结果。','要求・範囲・成功条件を記録する。この段階の文章はまだ実行結果ではない。','Record the request, scope and success criteria. Text at this stage is not evidence of execution.']},
    {name:['도구 호출 제안','提出工具调用','ツール呼び出しを提案','Propose a tool call'],detail:['모델은 도구 이름과 인자를 구조화해 제안한다. 실행기는 그 형식과 허용 범위를 확인한다.','模型提出结构化的工具名和参数，执行器检查格式和授权范围。','モデルはツール名と引数を構造化して提案し、実行器が形式と許可範囲を確認する。','The model proposes a tool name and arguments. The runner validates the structure and permissions.']},
    {name:['정책 아래 실행','在策略内执行','ポリシー内で実行','Execute under policy'],detail:['실제 도구 실행은 런타임의 책임이다. 정책이 차단한 경우 거절 결과도 기록으로 돌려보낸다.','实际工具执行由运行时负责。若策略阻止，也应返回拒绝结果。','実際のツール実行はランタイムが担う。拒否された場合も結果として記録する。','The runtime performs the action. A policy rejection is also a result to return and record.']},
    {name:['결과를 근거로 회수','回收结果作为证据','結果を根拠として回収','Collect evidence'],detail:['종료 코드·출력·변경 내용을 회수한다. 성공 문구 대신 확인 가능한 결과로 다음 단계를 판단한다.','回收退出码、输出和修改，用可核实的结果而非成功宣言决定下一步。','終了コード・出力・変更内容を回収し、成功宣言ではなく確認可能な結果で次を判断する。','Collect exit status, output and changes. Decide what follows using observable results instead of success claims.']},
    {name:['검증 후 재판단','验证后重新判断','検証して再判断','Verify and decide'],detail:['테스트가 실패하면 수정으로 돌아간다. 조건이 충족됐는지 확인한 뒤 종료하거나 후속 입력을 처리한다.','测试失败则返回修改。确认条件满足后结束或处理后续输入。','テストが失敗したら修正へ戻る。条件達成を確認して終了または追加入力を処理する。','Return to revision after a failed test. Stop or handle follow-up input only after checking the completion criteria.']}
  ];
  const $ = id => document.getElementById(id);
  const codes={ko:0,cn:1,jp:2,en:3}, tags=['ko','zh-CN','ja','en'];
  let lang=0,selected=0,loopStep=0,presenting=false,timer=null,ownedFullscreen=false;
  let fileUrl=null,ready=false,capturedTime=null;
  const reduced=matchMedia('(prefers-reduced-motion:reduce)');
  const video=$('local-video'), canvas=$('frame-canvas'), ctx=canvas.getContext('2d');
  const t=key=>UI[key][lang];
  const time=seconds=>{const s=Math.max(0,Math.floor(seconds));return `${String(Math.floor(s/60)).padStart(2,'0')}:${String(s%60).padStart(2,'0')}`;};
  const read=key=>{try{return localStorage.getItem(key)}catch{return null}};
  const save=(key,value)=>{try{localStorage.setItem(key,value)}catch{}};
  function address(key,value){const url=new URL(location.href);url.searchParams.set(key,value);try{history.replaceState(null,'',url)}catch{}}
  function refreshControls(){
    const dark=document.documentElement.dataset.theme==='dark';
    $('theme').textContent=t(dark?'light':'dark');
    $('theme').setAttribute('aria-label',t('dark'));
    $('theme').setAttribute('aria-pressed',String(dark));
    $('present').textContent=t(presenting?'exit':'present');
    $('present').setAttribute('aria-pressed',String(presenting));
    $('auto').textContent=t(timer?'pause':'auto');$('auto').setAttribute('aria-pressed',String(Boolean(timer)));
    $('full').hidden=!document.fullscreenEnabled;$('full').textContent=t(document.fullscreenElement?'exitFull':'fullscreen');
    $('prev').disabled=selected===0;$('next').disabled=selected===ATLAS.chapters.length-1;
    $('scene-count').textContent=`${String(selected+1).padStart(2,'0')} / ${ATLAS.chapters.length}`;
  }
  function renderList(){
    const query=$('search').value.trim().toLocaleLowerCase(), filter=$('filter').value;
    const fragment=document.createDocumentFragment();let count=0;
    ATLAS.chapters.forEach((c,i)=>{
      const haystack=[...c.title,...c.point,...c.observed,...c.practice].join(' ').toLocaleLowerCase();
      if((filter!=='all'&&c.kind!==filter)||(query&&!haystack.includes(query)))return;
      const li=document.createElement('li'),button=document.createElement('button');button.type='button';button.className='chapter-button';button.dataset.chapter=i;
      if(i===selected)button.setAttribute('aria-current','step');
      const num=document.createElement('span');num.className='chapter-number';num.textContent=String(i+1).padStart(2,'0');
      const text=document.createElement('span'),name=document.createElement('b'),meta=document.createElement('small');name.textContent=c.title[lang];meta.textContent=`${time(c.start)} — ${time(c.end)} / ${t(c.kind)}`;
      text.append(name,meta);button.append(num,text);button.addEventListener('click',()=>{stop();show(i,true);if(innerWidth<801)$('scene-copy').scrollIntoView({behavior:reduced.matches?'instant':'smooth',block:'start'})});li.append(button);fragment.append(li);count++;
    });
    $('chapter-list').replaceChildren(fragment);$('result-count').textContent=`${count} / ${ATLAS.chapters.length} ${t('results')}`;$('empty').hidden=count!==0;
  }
  function show(index,updateUrl=false){
    selected=Math.max(0,Math.min(ATLAS.chapters.length-1,index));const c=ATLAS.chapters[selected];
    const vector=`./assets/chapter-${String(selected+1).padStart(2,'0')}-${Object.keys(codes)[lang]}.svg`;
    $('scene-image').src=vector;$('vector-open').href=vector;
    $('scene-image').alt=`${t('sourceStill')} · ${time(c.frame)} · ${c.title[lang]}`;
    $('frame-label').textContent=`SVG ${String(selected+1).padStart(2,'0')}`;$('frame-time').textContent=time(c.frame);$('source-time').textContent=time(c.frame);
    $('scene-range').textContent=`${time(c.start)} — ${time(c.end)} / ${t(c.kind)}`;
    for(const key of ['title','point','observed','practice'])$('scene-'+key).textContent=c[key][lang];
    $('watch').href=`https://www.youtube.com/watch?v=${ATLAS.video}&t=${Math.floor(c.frame)}s`;
    const panel=$('scene-copy');panel.classList.remove('changed');if(!reduced.matches)requestAnimationFrame(()=>panel.classList.add('changed'));
    if(updateUrl)address('chapter',selected+1);
    refreshControls();renderList();progress();
  }
  function renderLoop(){
    const fragment=document.createDocumentFragment();STEPS.forEach((item,i)=>{const li=document.createElement('li'),num=document.createElement('span');num.textContent=String(i+1).padStart(2,'0');li.append(num,document.createTextNode(item.name[lang]));if(i<=loopStep)li.className='on';fragment.append(li)});$('loop-steps').replaceChildren(fragment);
    $('loop-step').textContent=`${String(loopStep+1).padStart(2,'0')} / 05`;$('loop-name').textContent=STEPS[loopStep].name[lang];$('loop-detail').textContent=STEPS[loopStep].detail[lang];$('step').disabled=loopStep===STEPS.length-1;
  }
  function setLanguage(code,persist=true){
    if(!(code in codes))return;lang=codes[code];document.documentElement.lang=tags[lang];
    document.querySelectorAll('[data-i18n]').forEach(el=>el.textContent=t(el.dataset.i18n));
    document.querySelectorAll('[data-label]').forEach(el=>el.setAttribute('aria-label',t(el.dataset.label)));
    document.querySelectorAll('[data-placeholder]').forEach(el=>el.placeholder=t(el.dataset.placeholder));
    document.querySelectorAll('[data-lang]').forEach(el=>el.setAttribute('aria-pressed',String(el.dataset.lang===code)));
    document.title=['Codex, 프레임 사이의 설계','Codex，帧之间的设计','Codex、フレームの間の設計','Codex, the design between frames'][lang]+' · dogebi';
    document.querySelector('meta[name=description]').content=t('lead');
    if(persist){save('codex-atlas-language',code);address('lang',code)}
    show(selected);renderLoop();updateLocal();
    if(capturedTime!==null)showCaptureInfo();
  }
  function stop(){clearInterval(timer);timer=null;refreshControls()}
  function setPresentation(value){
    stop();presenting=value;document.body.classList.toggle('presenting',value);$('deck-controls').hidden=!value;
    if(value){$('search').value='';$('filter').value='all';window.scrollTo({top:0,behavior:'instant'})}
    else{$('explore').scrollIntoView({behavior:'instant'});if(ownedFullscreen&&document.fullscreenElement)document.exitFullscreen().catch(()=>{});ownedFullscreen=false}
    refreshControls();renderList();progress();$('scene-title').focus({preventScroll:true});
  }
  $('prev').addEventListener('click',()=>{stop();show(selected-1,true)});$('next').addEventListener('click',()=>{stop();show(selected+1,true)});
  $('search').addEventListener('input',renderList);$('filter').addEventListener('change',renderList);
  $('theme').addEventListener('click',()=>{const next=document.documentElement.dataset.theme==='dark'?'light':'dark';document.documentElement.dataset.theme=next;save('codex-atlas-theme',next);refreshControls()});
  matchMedia('(prefers-color-scheme:dark)').addEventListener('change',event=>{if(!read('codex-atlas-theme')){document.documentElement.dataset.theme=event.matches?'dark':'light';refreshControls()}});
  document.querySelectorAll('[data-lang]').forEach(el=>el.addEventListener('click',()=>{stop();setLanguage(el.dataset.lang)}));
  $('present').addEventListener('click',()=>setPresentation(!presenting));$('exit').addEventListener('click',()=>setPresentation(false));
  $('auto').addEventListener('click',()=>{if(timer){stop();return}if(selected===ATLAS.chapters.length-1)show(0);timer=setInterval(()=>{show(selected+1);if(selected===ATLAS.chapters.length-1)stop()},8000);refreshControls()});
  $('full').addEventListener('click',async()=>{try{if(document.fullscreenElement)await document.exitFullscreen();else{await document.documentElement.requestFullscreen();ownedFullscreen=true}}catch{$('result-count').textContent=t('fullscreenDenied')}});
  document.addEventListener('fullscreenchange',refreshControls);document.addEventListener('visibilitychange',()=>{if(document.hidden)stop()});
  document.addEventListener('keydown',event=>{
    if(!presenting||event.altKey||event.ctrlKey||event.metaKey||event.target.closest('input,select,textarea,video,[contenteditable=true]'))return;
    if(['ArrowLeft','ArrowRight'].includes(event.key)){event.preventDefault();stop();show(selected+(event.key==='ArrowLeft'?-1:1),true)}
    else if(event.key.toLowerCase()==='p'){event.preventDefault();$('auto').click()}
    else if(event.key.toLowerCase()==='f'&&!$('full').hidden){event.preventDefault();$('full').click()}
    else if(event.key==='Escape'){event.preventDefault();setPresentation(false)}
  });
  document.querySelectorAll('nav a[href^="#"]').forEach(a=>a.addEventListener('click',()=>{if(presenting)setPresentation(false)}));
  $('step').addEventListener('click',()=>{loopStep=Math.min(STEPS.length-1,loopStep+1);renderLoop()});$('reset').addEventListener('click',()=>{loopStep=0;renderLoop()});

  function fileFps(){const fps=Number($('fps').value);return Number.isFinite(fps)&&fps>=1&&fps<=240?fps:null}
  function updateLocal(){
    const valid=ready&&fileFps()!==null;
    for(const id of ['frame-prev','frame-next','capture','scrub'])$(id).disabled=!valid;
    $('download').disabled=!valid||capturedTime===null;
    if(!ready){$('file-status').textContent=t('noFile');return}
    $('file-status').textContent=fileFps()===null?t('invalidFps'):`${t('loaded')} · ${time(video.duration)} · ${video.videoWidth} × ${video.videoHeight}`;
    $('scrub').max=video.duration;$('scrub').value=video.currentTime;
    const c=ATLAS.chapters.find(item=>video.currentTime>=item.start&&video.currentTime<item.end);
    $('nearby').textContent=c?`${t('aligned')} · ${time(video.currentTime)} · ${c.title[lang]}`:'';
  }
  function estimatedFrame(){return Math.min(Math.round(capturedTime*fileFps()),Math.max(0,Math.ceil(video.duration*fileFps())-1))}
  function showCaptureInfo(){if(capturedTime!==null&&fileFps())$('capture-info').textContent=`${t('captured')} · ${time(capturedTime)}.${String(Math.floor(capturedTime%1*1000)).padStart(3,'0')} · #${estimatedFrame()} (0-based)`}
  function captureFrame(){
    if(!ready||!fileFps()||video.readyState<2)return;
    canvas.width=video.videoWidth;canvas.height=video.videoHeight;ctx.drawImage(video,0,0,canvas.width,canvas.height);capturedTime=video.currentTime;showCaptureInfo();$('download').disabled=false;
  }
  function seek(seconds){if(!ready||!fileFps())return;video.pause();video.currentTime=Math.max(0,Math.min(Math.max(0,video.duration-1/fileFps()),seconds))}
  $('file').addEventListener('change',()=>{
    const file=$('file').files[0];if(!file)return;stop();ready=false;capturedTime=null;ctx.clearRect(0,0,canvas.width,canvas.height);$('capture-info').textContent=t('captureHint');$('nearby').textContent='';updateLocal();
    if(fileUrl)URL.revokeObjectURL(fileUrl);fileUrl=URL.createObjectURL(file);video.src=fileUrl;video.load();
  });
  video.addEventListener('loadedmetadata',()=>{ready=Number.isFinite(video.duration)&&video.duration>0;updateLocal()});
  video.addEventListener('loadeddata',captureFrame);video.addEventListener('seeked',()=>{updateLocal();captureFrame()});video.addEventListener('timeupdate',updateLocal);
  video.addEventListener('error',()=>{ready=false;capturedTime=null;updateLocal();$('file-status').textContent=t('fileError')});
  $('fps').addEventListener('input',()=>{updateLocal();if(fileFps())showCaptureInfo()});
  $('scrub').addEventListener('input',()=>seek(Number($('scrub').value)));
  $('frame-prev').addEventListener('click',()=>seek(video.currentTime-1/fileFps()));$('frame-next').addEventListener('click',()=>seek(video.currentTime+1/fileFps()));
  $('capture').addEventListener('click',()=>{video.pause();captureFrame()});
  $('download').addEventListener('click',()=>{if(capturedTime===null)return;canvas.toBlob(blob=>{if(!blob)return;const url=URL.createObjectURL(blob),a=document.createElement('a');a.href=url;a.download=`local-frame-${estimatedFrame()}.png`;a.click();setTimeout(()=>URL.revokeObjectURL(url),1000)},'image/png')});
  window.addEventListener('beforeunload',()=>{if(fileUrl)URL.revokeObjectURL(fileUrl)});
  function progress(){const max=document.documentElement.scrollHeight-innerHeight;document.querySelector('.progress i').style.transform=`scaleX(${presenting?(selected+1)/ATLAS.chapters.length:max>0?scrollY/max:0})`}
  window.addEventListener('scroll',progress,{passive:true});window.addEventListener('resize',progress);
  const observer=new IntersectionObserver(entries=>entries.forEach(e=>{if(e.isIntersecting){if(!reduced.matches)e.target.classList.add('appear');observer.unobserve(e.target)}}),{threshold:.05});
  document.querySelectorAll('main>section').forEach(el=>observer.observe(el));
  const params=new URLSearchParams(location.search),requested=({'zh-CN':'cn',zh:'cn',ja:'jp'})[params.get('lang')]||params.get('lang');
  const saved=read('codex-atlas-language');const initial=requested in codes?requested:saved in codes?saved:'ko';
  const target=Number(params.get('chapter'));if(Number.isInteger(target)&&target>=1&&target<=ATLAS.chapters.length)selected=target-1;
  setLanguage(initial,false);progress();
})();
