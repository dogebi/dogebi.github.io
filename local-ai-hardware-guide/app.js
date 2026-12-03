// 하드웨어 가이드의 다국어·테마·발표 조작과 단계별 시각 효과를 관리한다.
(() => {
  'use strict';
  // 한국어 원문에 대응하는 중국어·일본어·영어 번역이다.
  const copy = {
    '본문으로 건너뛰기': ['跳到正文', '本文へスキップ', 'Skip to content'],
    '로컬 AI 하드웨어 가이드': ['本地 AI 硬件指南', 'ローカルAIハードウェアガイド', 'Local AI Hardware Guide'],
    '장비 비교': ['硬件对比', 'ハードウェア比較', 'Compare hardware'],
    '메모리 계산': ['内存计算', 'メモリ計算', 'Memory calculator'],
    '실측 방법': ['实测方法', '測定方法', 'How to benchmark'],
    '출처': ['来源', '出典', 'Sources'],
    '로컬 LLM · 이미지와 영상 생성': ['本地 LLM · 图像与视频生成', 'ローカルLLM・画像と動画の生成', 'LOCAL LLMs · IMAGE & VIDEO GENERATION'],
    '내 작업에 맞는': ['适合你的工作', '用途に合った', 'Built for your work'],
    '로컬': ['本地', 'ローカル', 'Local'],
    '장비': ['硬件', 'ハードウェア', 'hardware'],
    '모델이 메모리에 들어가는지, 응답이 얼마나 빨리 시작되는지, 목표 해상도로 영상이 완성되는지를 따로 확인합니다.': ['分别确认模型能否放入内存、响应启动需要多久，以及能否以目标分辨率完成视频。', 'モデルがメモリに収まるか、応答開始までの時間、目標解像度で動画を完成できるかを個別に確認します。', 'Check whether the model fits in memory, how quickly responses begin, and whether video generation finishes at your target resolution.'],
    '장비 비교 보기 ↓': ['查看硬件对比 ↓', 'ハードウェア比較へ ↓', 'Compare hardware ↓'],
    '모델이 머무는 공간': ['容纳模型的空间', 'モデルを載せる空間', 'Room for your model'],
    '장비별 메모리 용량 · 막대 길이는 256GB 기준': ['各配置的内存容量 · 条形长度以 256GB 为基准', '構成別メモリ容量・バーは256GBを基準に表示', 'Memory capacity by configuration · bars relative to 256 GB'],
    'Mac 통합 메모리': ['Mac 统一内存', 'Macユニファイドメモリ', 'Mac unified memory'],
    'Mac은 통합 메모리, Spark는 두 노드의 합계, RTX는 GPU 메모리입니다. 시스템 예약량과 노드 간 통신 때문에 실제 사용 조건은 다릅니다.': ['Mac 为统一内存，Spark 为两个节点的总和，RTX 为 GPU 显存。系统预留和节点间通信使实际使用条件有所不同。', 'Macはユニファイドメモリ、Sparkは2ノードの合計、RTXはGPUメモリです。システム予約領域やノード間通信により実際の利用条件は異なります。', 'Mac uses unified memory; Spark shows the sum of two nodes; RTX shows GPU memory. System reservations and inter-node communication affect usable capacity.'],
    '선택 기준': ['选择标准', '選定基準', 'SELECTION CRITERIA'],
    '대용량 메모리와 빠른 생성은 다른 조건입니다': ['大容量内存与快速生成是不同的条件', '大容量メモリと生成速度は別の条件です', 'Memory capacity and generation speed are separate requirements'],
    '원문은 대용량 Mac Studio, 연결한 DGX Spark 계열 장비, 96GB RTX 워크스테이션을 기존 RTX 5090 환경과 비교합니다. 아래 표는 구매 순위가 아닌 작업별 검증 기준입니다.': ['原文将大内存 Mac Studio、互联的 DGX Spark 系列设备和 96GB RTX 工作站与现有 RTX 5090 环境进行比较。下表列出各类任务的验证标准，不是购买排名。', '原文では大容量Mac Studio、接続したDGX Spark系の機器、96GB RTXワークステーションを既存のRTX 5090環境と比較しています。以下は購入順位ではなく、用途別の検証基準です。', 'The source compares a high-memory Mac Studio, connected DGX Spark-class systems, and a 96 GB RTX workstation with an existing RTX 5090 setup. The table lists checks for each workload, rather than a purchasing rank.'],
    '구성': ['配置', '構成', 'Configuration'],
    '확인할 작업': ['待验证的任务', '確認する用途', 'Workload to check'],
    '사전에 측정할 항목': ['需提前测量的指标', '事前に測定する項目', 'What to measure first'],
    'Mac Studio 256GB 구성': ['Mac Studio 256GB 配置', 'Mac Studio 256GB構成', 'Mac Studio 256 GB setup'],
    '대형 LLM을 단일 장비 메모리에 올려 개인용으로 실행': ['将大型 LLM 载入单台设备内存，供个人使用', '大規模LLMを1台のメモリに載せて個人利用', 'Load a large LLM on one machine for personal use'],
    'OS와 앱 사용량을 뺀 가용 메모리, 목표 컨텍스트의 첫 토큰 지연과 생성 속도': ['扣除操作系统和应用占用后的可用内存，以及目标上下文下的首 token 延迟和生成速度', 'OSとアプリの使用量を除いた空きメモリ、目標コンテキストでの初回トークン遅延と生成速度', 'Memory available after OS and apps, time to first token, and generation speed at the target context length'],
    'DGX Spark 계열 2대': ['两台 DGX Spark 系列设备', 'DGX Spark系2台', 'Two DGX Spark-class systems'],
    '분산 추론 또는 요청을 여러 장비로 나누는 실험': ['实验分布式推理或将请求分配到多台设备', '分散推論や複数機器へのリクエスト分配を実験', 'Test distributed inference or spread requests across machines'],
    '런타임의 분산 방식, 노드 간 통신, 단일 요청 지연과 동시 요청 처리량': ['运行时的分布方式、节点间通信、单请求延迟与并发请求吞吐量', 'ランタイムの分散方式、ノード間通信、単一リクエスト遅延と同時リクエスト処理量', 'Runtime distribution strategy, inter-node communication, single-request latency, and concurrent throughput'],
    'RTX PRO 6000 96GB 구성': ['RTX PRO 6000 96GB 配置', 'RTX PRO 6000 96GB構成', 'RTX PRO 6000 96 GB setup'],
    '현재 GPU 메모리에서 실행하기 어려운 고해상도 영상 워크플로': ['当前显存难以运行的高分辨率视频工作流', '現在のGPUメモリでは実行が難しい高解像度動画ワークフロー', 'High-resolution video workflows that do not fit your current GPU memory'],
    '목표 해상도·길이에서의 최대 VRAM과 완성 시간, CPU 오프로딩 여부': ['目标分辨率和时长下的峰值显存、完成时间，以及是否使用 CPU 卸载', '目標解像度・長さでの最大VRAMと完了時間、CPUオフロードの有無', 'Peak VRAM and completion time at target resolution and duration, plus any CPU offloading'],
    '기존 RTX 5090 구성': ['现有 RTX 5090 配置', '既存のRTX 5090構成', 'Existing RTX 5090 setup'],
    '현재 프로젝트의 기준선 측정': ['测量当前项目的基准表现', '現在のプロジェクトの基準値を測定', 'Measure the baseline for your current project'],
    '이미 실행 가능한 영상 파이프라인의 화질과 처리 시간. 해상도나 길이를 높이면 어떤 단계에서 실패하는지 확인': ['记录现有可运行视频流程的画质和耗时。提高分辨率或时长时，确认在哪一步失败', '実行できる動画パイプラインの画質と処理時間を記録し、解像度や長さを増やした際の失敗箇所を確認', 'Record quality and runtime for a working video pipeline. Identify where it fails as resolution or duration increases'],
    '원문의 사례에서 LLM 순위는 요청 수에 따라 달라졌고, 영상에서 더 큰 VRAM은 실행할 수 있는 설정 범위를 넓혔습니다. 속도와 가격은 원문의 측정 조건 및 구매 시점과 함께 확인하세요.': ['原文案例中的 LLM 排名随请求数而变化；更大显存扩大了视频任务可运行的设置范围。请结合原文测试条件和购买时间查看速度及价格。', '原文の事例ではLLMの順位はリクエスト数で変わり、動画では大きなVRAMが実行可能な設定の幅を広げました。速度と価格は測定条件や購入時点と併せて確認してください。', 'In the source tests, LLM rankings changed with request count, while more VRAM allowed a wider range of video settings. Read speed and price figures alongside the test conditions and purchase date.'],
    '원문 실측과 구매 정보': ['原文实测与购买信息', '原文の測定・購入情報', 'Source measurements and purchasing details'],
    '메모리': ['内存', 'メモリ', 'MEMORY'],
    '가중치부터 계산하고 실제 여유를 더합니다': ['先计算权重，再为实际运行预留空间', '重みを計算して実行時の余裕を加えます', 'Start with weights, then allow room to run'],
    '가중치 메모리는 파라미터 수 × 저장 비트 수 ÷ 8로 근사합니다. 실제 양자화 파일에는 부가 데이터가 들어가므로 파일 크기를 확인하세요. KV 캐시, 활성화, 런타임과 다른 앱의 메모리는 별도로 고려합니다.': ['权重内存约为参数量 × 存储位数 ÷ 8。实际量化文件含额外数据，请核对文件大小。KV 缓存、激活、运行时和其他应用的内存需另行考虑。', '重みのメモリはパラメータ数×保存ビット数÷8で概算します。量子化ファイルには追加データがあるため実際のサイズを確認してください。KVキャッシュ、活性化、ランタイム、他のアプリのメモリは別途考慮します。', 'Approximate weight memory as parameter count × storage bits ÷ 8. Check actual quantized file sizes for overhead. Account separately for KV cache, activations, runtime, and other apps.'],
    '파라미터 수 (B)': ['参数量（B，十亿）', 'パラメータ数（B、10億）', 'Parameters (billions)'],
    '가중치 정밀도': ['权重精度', '重みの精度', 'Weight precision'],
    '추가 메모리 (GiB)': ['额外内存（GiB）', '追加メモリ（GiB）', 'Extra memory (GiB)'],
    '가용 메모리 (GiB)': ['可用内存（GiB）', '利用可能メモリ（GiB）', 'Available memory (GiB)'],
    '추가 메모리 기본값 8 GiB는 예시입니다. 동시 요청과 컨텍스트를 바꾸면 실제 피크를 다시 측정하세요.': ['额外内存默认值 8 GiB 仅为示例。更改并发请求数和上下文后，请重新测量实际峰值。', '追加メモリの初期値8 GiBは例です。同時リクエスト数やコンテキストを変更したら実際のピークを再測定してください。', 'The default 8 GiB of extra memory is an example. Remeasure actual peaks when concurrency or context length changes.'],
    'llama.cpp 메모리와 분산 실행 문서': ['llama.cpp 内存与分布式运行文档', 'llama.cpp メモリ・分散実行の文書', 'llama.cpp memory and distributed execution docs'],
    '검증 절차': ['验证流程', '検証手順', 'VALIDATION'],
    '내 프롬프트와 출력 조건으로 비교': ['用自己的提示词和输出条件比较', '自分のプロンプトと出力条件で比較', 'Compare using your prompts and output settings'],
    'LLM 응답': ['LLM 响应', 'LLMの応答', 'LLM responses'],
    '같은 모델 파일과 입력을 사용해 첫 토큰까지 걸리는 시간, 생성 속도, 여러 요청을 넣었을 때의 전체 처리량을 각각 기록합니다.': ['使用相同模型文件和输入，分别记录首 token 时间、生成速度，以及多请求时的总吞吐量。', '同じモデルファイルと入力で、初回トークンまでの時間、生成速度、複数リクエスト時の総処理量を記録します。', 'Use the same model file and input. Record time to first token, generation speed, and total throughput with multiple requests.'],
    '영상 생성': ['视频生成', '動画生成', 'Video generation'],
    '프롬프트, 시드, 해상도, 길이를 고정합니다. 양자화와 샘플링 설정을 한 번에 하나씩 바꾸며 작업 시간, 메모리 피크, 결과 화질을 같이 비교합니다.': ['固定提示词、种子、分辨率和时长。每次只改变一个量化或采样设置，同时比较耗时、内存峰值和画质。', 'プロンプト、シード、解像度、長さを固定します。量子化やサンプリング設定を1つずつ変え、処理時間、ピークメモリ、画質を比較します。', 'Fix the prompt, seed, resolution, and duration. Change one quantization or sampling setting at a time and compare runtime, peak memory, and quality.'],
    '구성 결정': ['确定配置', '構成の決定', 'Choose a configuration'],
    '현재 장비에서 실패하는 작업을 먼저 기록합니다. 새 장비가 그 작업을 완료하는지와 반복 운영 비용을 확인한 다음 구성을 정합니다.': ['先记录当前硬件无法完成的任务。确认新设备能完成这些任务，并核实持续运行成本，再决定配置。', '現在の機器で失敗する作業を先に記録します。新しい機器で完了できるか、継続的な運用コストも確認して構成を決めます。', 'First record the tasks that fail on your current hardware. Check whether the new setup completes them and assess recurring operating costs before deciding.'],
    '참고 자료': ['参考资料', '参考資料', 'References'],
    'sudoremove · 로컬 AI 하드웨어 분석 원문': ['sudoremove · 本地 AI 硬件分析原文', 'sudoremove・ローカルAIハードウェア分析の原文', 'sudoremove · original local AI hardware analysis'],
    'llama.cpp · 다중 GPU 실행': ['llama.cpp · 多 GPU 运行', 'llama.cpp・マルチGPU実行', 'llama.cpp · multi-GPU execution'],
    'llama.cpp · 서버 설정 및 오프로딩 옵션': ['llama.cpp · 服务器设置与卸载选项', 'llama.cpp・サーバー設定とオフロード', 'llama.cpp · server configuration and offloading'],
    '맨 위로 ↑': ['返回顶部 ↑', '先頭へ ↑', 'Back to top ↑'],
    '목차': ['目录', '目次', 'Contents'],
    '언어': ['语言', '言語', 'Language'],
    '장비별 메모리 용량': ['各配置的内存容量', '構成別メモリ容量', 'Memory capacity by configuration'],
    '장비 비교표': ['硬件对比表', 'ハードウェア比較表', 'Hardware comparison table'],
    '발표 제어': ['演示控制', 'プレゼン操作', 'Presentation controls'],
    '이전 장면': ['上一幕', '前の場面', 'Previous scene'],
    '다음 장면': ['下一幕', '次の場面', 'Next scene'],
    '다크 모드': ['深色模式', 'ダークモード', 'Dark mode'],
    '라이트 모드': ['浅色模式', 'ライトモード', 'Light mode'],
    '발표 모드': ['演示模式', 'プレゼンモード', 'Present'],
    '문서로 돌아가기': ['返回文档', '文書に戻る', 'Back to document'],
    '자동 재생': ['自动播放', '自動再生', 'Auto-play'],
    '일시 정지': ['暂停', '一時停止', 'Pause'],
    '전체 화면': ['全屏', '全画面', 'Full screen'],
    '전체 화면 종료': ['退出全屏', '全画面を終了', 'Exit full screen'],
    '← → 장면 이동 · P 자동 재생 · F 전체 화면 · Esc 나가기': ['← → 切换场景 · P 自动播放 · F 全屏 · Esc 退出', '← → 場面移動・P 自動再生・F 全画面・Esc 終了', '← → scenes · P auto-play · F full screen · Esc exit'],
    '입력 범위를 확인하세요.': ['请检查输入范围。', '入力範囲を確認してください。', 'Check the input ranges.'],
    '가중치': ['权重', '重み', 'Weights'],
    '예상 합계': ['预计合计', '推定合計', 'Estimated total'],
    '입력 기준 여유': ['按输入计算的剩余空间', '入力値に基づく余裕', 'Headroom for these inputs'],
    '입력 기준 부족': ['按输入计算的缺口', '入力値に基づく不足', 'Shortfall for these inputs']
  };
  Object.assign(copy, {
    '속도 비교': ['速度对比', '速度比較', 'Speed comparison'],
    '활성 파라미터별 프리필·디코드 비교': ['按激活参数比较预填充与解码', '有効パラメータ別のプリフィル・デコード比較', 'Prefill and decode by active parameter count'],
    '프리필은 입력 토큰 처리, 디코드는 출력 토큰 생성입니다. 아래는 실측이 아닌 단순 roofline 상한입니다. 활성 파라미터 순으로 정렬했으며 실제 속도 순위를 보장하지 않습니다.': ['预填充处理输入 token，解码生成输出 token。以下是简化 roofline 上限，不是实测。按激活参数从小到大排列，不保证实际速度排名。', 'プリフィルは入力トークン処理、デコードは出力トークン生成です。以下は実測ではなく単純なroofline上限です。有効パラメータ順であり実際の速度順位を保証しません。', 'Prefill processes input tokens; decode generates output tokens. These are simplified roofline ceilings, not measurements. Rows follow active parameter count, not a guaranteed speed ranking.'],
    'Flash-Next는 125B 본체·6B 활성에 51B n-gram 임베딩과 4B MTP가 추가됩니다. 27B는 Dense입니다. 35B-A3B는 버전 미지정 비교 프로필입니다.': ['Flash-Next 为 125B 主体、6B 激活，另有 51B n-gram 嵌入和 4B MTP。27B 为 Dense。35B-A3B 是版本未指定的比较配置。', 'Flash-Nextは本体125B・有効6Bに51Bのn-gram埋め込みと4BのMTPを追加した構成です。27BはDenseです。35B-A3Bはバージョン未指定の比較用構成です。', 'Flash-Next has a 125B core with 6B active, plus 51B n-gram embeddings and 4B MTP. The 27B model is dense. The 35B-A3B row is a version-unspecified comparison profile.'],
    '유효 연산량 (TFLOP/s)': ['有效算力（TFLOP/s）', '実効演算性能（TFLOP/s）', 'Effective compute (TFLOP/s)'],
    '유효 대역폭 (GB/s)': ['有效带宽（GB/s）', '実効帯域幅（GB/s）', 'Effective bandwidth (GB/s)'],
    '가중치 비트': ['权重位数', '重みのビット数', 'Weight bits'],
    '메모리 예산 (GiB)': ['内存预算（GiB）', 'メモリ予算（GiB）', 'Memory budget (GiB)'],
    '추가 예약 (GiB)': ['额外预留（GiB）', '追加予約（GiB）', 'Extra reservation (GiB)'],
    '입력 토큰': ['输入 token', '入力トークン', 'Input tokens'],
    '출력 토큰': ['输出 token', '出力トークン', 'Output tokens'],
    '기본값은 가상 시나리오이며 특정 GPU의 성능이 아닙니다. 유효 연산량은 선택한 정밀도에서 실제로 활용하는 연산량으로 입력하세요. 제조사의 최대 TOPS를 그대로 대입하지 마세요.': ['默认值是假设场景，不代表特定 GPU。有效算力应填写所选精度下实际可用的算力，不要直接代入厂商峰值 TOPS。', '初期値は仮想シナリオであり特定GPUの性能ではありません。実効演算性能には選択した精度で実際に利用できる値を入力し、メーカーの最大TOPSをそのまま使わないでください。', 'Defaults are a hypothetical scenario, not a GPU specification. Enter compute actually usable at the selected precision; do not substitute advertised peak TOPS.'],
    '활성 파라미터 속도 비교표': ['激活参数速度对比表', '有効パラメータ速度比較表', 'Active parameter speed comparison table'],
    '모델 / 활성 / 전체': ['模型 / 激活 / 总量', 'モデル / 有効 / 全体', 'Model / active / total'],
    '프리필 상한 (tok/s)': ['预填充上限（tok/s）', 'プリフィル上限（tok/s）', 'Prefill ceiling (tok/s)'],
    '디코드 상한 (tok/s)': ['解码上限（tok/s）', 'デコード上限（tok/s）', 'Decode ceiling (tok/s)'],
    '입력 처리 하한 (s)': ['输入处理下限（s）', '入力処理下限（s）', 'Input time floor (s)'],
    '출력 생성 하한 (s)': ['输出生成下限（s）', '出力生成下限（s）', 'Output time floor (s)'],
    '가중치 + 예약 (GiB)': ['权重 + 预留（GiB）', '重み + 予約（GiB）', 'Weights + reserve (GiB)'],
    '적재 판단': ['加载判断', '搭載判定', 'Loading check'],
    '프리필 상한 = 연산량 ÷ (2 × 활성 파라미터). 디코드 상한 = min(연산 상한, 대역폭 ÷ 활성 가중치 바이트). 배치 1·전체 적재·일반 단일 토큰 디코드를 가정합니다. Attention, KV 캐시 읽기, 라우팅, 임베딩 조회, 양자화 부가 비용과 통신은 생략합니다. 시간 하한은 토큰 수 ÷ 속도 상한이며 실제 첫 응답 시간이 아닙니다.': ['预填充上限 = 算力 ÷ (2 × 激活参数)。解码上限 = min(计算上限, 带宽 ÷ 激活权重字节数)。假设批量为 1、模型完全加载、普通单 token 解码。忽略 Attention、KV 缓存读取、路由、嵌入查询、量化开销和通信。时间下限 = token 数 ÷ 速度上限，不是实际首响应时间。', 'プリフィル上限 = 演算性能 ÷ (2 × 有効パラメータ)。デコード上限 = min(演算上限, 帯域幅 ÷ 有効重みバイト数)。バッチ1・全体搭載・通常の1トークンデコードを仮定します。Attention、KV読み出し、ルーティング、埋め込み検索、量子化コスト、通信を省略しています。時間下限はトークン数÷速度上限であり実際の初回応答時間ではありません。', 'Prefill ceiling = compute / (2 × active parameters). Decode ceiling = min(compute ceiling, bandwidth / active weight bytes). Assumes batch 1, full residency and ordinary one-token decode. Attention, KV reads, routing, embedding lookups, quantization overhead and communication are omitted. Time floors are tokens / speed ceilings, not actual time to first response.'],
    '적재 판단은 전체 언어 가중치의 원시 크기와 입력한 예약량만 비교합니다. 비전 인코더와 파일 부가 데이터는 별도이며, MTP 가중치는 크기에 포함하지만 추측 디코딩 가속은 계산하지 않습니다. 메모리가 부족하면 tok/s를 표시하지 않습니다. 동일 GPU·런타임·정밀도·컨텍스트로 측정한 프리필과 디코드를 각각 대조하세요.': ['加载判断仅比较原始语言权重大小与输入的预留量。视觉编码器和文件额外数据另计；MTP 权重计入大小，但不计算推测解码加速。内存不足时不显示 tok/s。请分别对照同一 GPU、运行时、精度和上下文下的预填充与解码实测。', '搭載判定は言語重みの生サイズと入力した予約量のみを比較します。視覚エンコーダとファイルの追加データは別途必要です。MTP重みはサイズに含みますが投機的デコードの高速化は計算しません。メモリ不足時はtok/sを表示しません。同じGPU・ランタイム・精度・コンテキストでの実測と各段階を比較してください。', 'Loading checks compare raw language weights plus your reservation only. Vision encoders and file overhead require extra space. MTP weights count toward size, but speculative decoding acceleration is not modeled. No tok/s is shown when memory is insufficient. Compare both phases against measurements on the same GPU, runtime, precision and context.'],
    'Qwen3.8-Flash-Next · 공식 모델 카드': ['Qwen3.8-Flash-Next · 官方模型卡', 'Qwen3.8-Flash-Next・公式モデルカード', 'Qwen3.8-Flash-Next · official model card'],
    'Qwen3.8-27B · 공식 모델 카드': ['Qwen3.8-27B · 官方模型卡', 'Qwen3.8-27B・公式モデルカード', 'Qwen3.8-27B · official model card'],
    '가상 조건 · 이론 상한 / 시간 하한 · 실측 아님': ['假设条件 · 理论速度上限 / 时间下限 · 非实测', '仮想条件・理論速度上限 / 時間下限・実測ではありません', 'Hypothetical conditions · speed ceilings / time floors · not measured'],
    '원시 용량 기준 적재 가능': ['按原始容量可加载', '生サイズ基準で搭載可能', 'Fits raw-size budget'],
    '메모리 부족 · 오프로딩 미계산': ['内存不足 · 未计算卸载', 'メモリ不足・オフロード未計算', 'Insufficient memory · offload not modeled'],
    '버전 미지정': ['版本未指定', 'バージョン未指定', 'Version unspecified']
  });
  const codes = { ko: 'ko', cn: 'zh-CN', jp: 'ja', en: 'en' };
  let language = 'ko';
  let presenting = false, current = 0, timer = null, ownedFullscreen = false;
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const finePointer = matchMedia('(hover: hover) and (pointer: fine)');
  const $ = id => document.getElementById(id);
  const form = $('estimator');
  const pages = [...document.querySelectorAll('main > .hero, main > section')];
  const heading = document.querySelector('h1');
  const panel = document.querySelector('.memory-panel');
  const t = source => language === 'ko' ? source : (copy[source]?.[['cn', 'jp', 'en'].indexOf(language)] ?? source);
  function save(key, value) { try { localStorage.setItem(key, value); } catch {} }
  function saved(key) { try { return localStorage.getItem(key); } catch { return null; } }

  // 번역할 텍스트만 감싸서 링크, 입력값과 폼 요소를 그대로 보존한다.
  const textRecords = [];
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const nodes = [];
  while (walker.nextNode()) nodes.push(walker.currentNode);
  for (const node of nodes) {
    const source = node.textContent.trim();
    if (!copy[source] || node.parentElement.closest('script, style, #theme-toggle, #deck-toggle, #deck-play, #deck-full')) continue;
    const span = document.createElement('span');
    span.dataset.copy = source;
    span.textContent = node.textContent;
    node.replaceWith(span);
    textRecords.push({ span, source, before: node.textContent.match(/^\s*/)[0], after: node.textContent.match(/\s*$/)[0] });
  }
  const attributeRecords = [...document.querySelectorAll('[aria-label]')]
    .filter(el => copy[el.getAttribute('aria-label')])
    .map(el => ({ el, source: el.getAttribute('aria-label') }));

  function animateHeading() {
    heading.classList.remove('headline-enter');
    heading.setAttribute('aria-label', heading.innerText);
    for (const part of heading.querySelectorAll('[data-copy]')) {
      const text = part.textContent;
      part.replaceChildren();
      let index = 0;
      const segments = language === 'en' || language === 'ko' ? text.split(/(\s+)/) : [...text];
      segments.forEach(segment => {
        if (!segment) return;
        if (/^\s+$/.test(segment)) { part.append(document.createTextNode(segment)); return; }
        const word = document.createElement('span');
        word.className = 'headline-word';
        [...segment].forEach(char => {
          const span = document.createElement('span');
          span.className = 'headline-char';
          span.textContent = char;
          span.setAttribute('aria-hidden', 'true');
          span.style.setProperty('--i', index++);
          word.append(span);
        });
        part.append(word);
      });
    }
    if (!reduced.matches) requestAnimationFrame(() => heading.classList.add('headline-enter'));
  }
  function update() {
    const estimate = $('estimate');
    if (!form.checkValidity()) { estimate.textContent = t('입력 범위를 확인하세요.'); return; }
    const fields = form.elements;
    const weights = fields.params.valueAsNumber * 1e9 * Number(fields.bits.value) / 8 / (1024 ** 3);
    const total = weights + fields.extra.valueAsNumber;
    const margin = fields.available.valueAsNumber - total;
    const units = new Intl.NumberFormat(codes[language], { maximumFractionDigits: 2 });
    estimate.textContent = `${t('가중치')} ${units.format(weights)} GiB · ${t('예상 합계')} ${units.format(total)} GiB · ${t(margin >= 0 ? '입력 기준 여유' : '입력 기준 부족')} ${units.format(Math.abs(margin))} GiB`;
  }
  function updateSpeed() {
    const speedForm = $('speed-form'), rows = $('speed-rows');
    if (!speedForm || !rows) return;
    rows.replaceChildren();
    if (!speedForm.checkValidity()) { $('speed-status').textContent = t('입력 범위를 확인하세요.'); return; }
    const values = Object.fromEntries([...speedForm.querySelectorAll('input,select')].map(el => [el.name, Number(el.value)]));
    const format = value => new Intl.NumberFormat(codes[language], { maximumFractionDigits: 2 }).format(value);
    const profiles = [
      { name: `35B-A3B · ${t('버전 미지정')}`, active: 3, total: 35 },
      { name: 'Qwen3.8-Flash-Next', active: 6, total: 180 },
      { name: 'Qwen3.8-27B', active: 27, total: 27 }
    ];
    for (const profile of profiles) {
      const prefill = values.compute * 1e12 / (2 * profile.active * 1e9);
      const decode = Math.min(prefill, values.bandwidth * 1e9 / (profile.active * 1e9 * values.precision / 8));
      const required = profile.total * 1e9 * values.precision / 8 / 1024 ** 3 + values.reserve;
      const fits = required <= values.capacity;
      const row = document.createElement('tr');
      row.dataset.active = profile.active;
      const cells = [`${profile.name} / A${profile.active}B / ${profile.total}B`,
        fits ? format(prefill) : '—', fits ? format(decode) : '—',
        fits ? format(values.prompt / prefill) : '—', fits ? format(values.generation / decode) : '—',
        format(required), t(fits ? '원시 용량 기준 적재 가능' : '메모리 부족 · 오프로딩 미계산')];
      cells.forEach((text, i) => {
        const cell = document.createElement(i === 0 ? 'th' : 'td');
        if (i === 0) cell.scope = 'row';
        cell.textContent = text;
        row.append(cell);
      });
      rows.append(row);
    }
    $('speed-status').textContent = t('가상 조건 · 이론 상한 / 시간 하한 · 실측 아님');
  }
  function renderControls() {
    const dark = document.documentElement.dataset.theme === 'dark';
    $('theme-toggle').textContent = t(dark ? '라이트 모드' : '다크 모드');
    $('theme-toggle').setAttribute('aria-pressed', String(dark));
    $('deck-toggle').textContent = t(presenting ? '문서로 돌아가기' : '발표 모드');
    $('deck-toggle').setAttribute('aria-pressed', String(presenting));
    $('deck-play').textContent = t(timer ? '일시 정지' : '자동 재생');
    $('deck-play').setAttribute('aria-pressed', String(Boolean(timer)));
    $('deck-full').textContent = t(document.fullscreenElement ? '전체 화면 종료' : '전체 화면');
    $('deck-full').hidden = !document.fullscreenEnabled;
    document.querySelector('.deck-count').textContent = `${current + 1} / ${pages.length}`;
    $('deck-prev').disabled = current === 0;
    $('deck-next').disabled = current === pages.length - 1;
  }
  function setLanguage(next, persist = true) {
    if (!codes[next]) return;
    language = next;
    document.documentElement.lang = codes[next];
    for (const { span, source, before, after } of textRecords) span.textContent = before + t(source) + after;
    for (const { el, source } of attributeRecords) el.setAttribute('aria-label', t(source));
    document.title = t('로컬 AI 하드웨어 가이드');
    document.querySelector('meta[name="description"]').content = t('모델이 메모리에 들어가는지, 응답이 얼마나 빨리 시작되는지, 목표 해상도로 영상이 완성되는지를 따로 확인합니다.');
    document.querySelectorAll('[data-lang]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.lang === next)));
    if (persist) {
      save('hardware-language', next);
      const url = new URL(location.href);
      if (url.searchParams.has('lang')) {
        url.searchParams.set('lang', next);
        history.replaceState(null, '', url);
      }
    }
    renderControls(); update(); updateSpeed(); animateHeading();
  }
  document.querySelectorAll('[data-lang]').forEach(b => b.addEventListener('click', () => { stop(); setLanguage(b.dataset.lang); }));
  $('theme-toggle').addEventListener('click', () => {
    const next = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
    document.documentElement.dataset.theme = next;
    save('hardware-theme', next); renderControls();
  });
  matchMedia('(prefers-color-scheme: dark)').addEventListener('change', e => {
    if (!saved('hardware-theme')) { document.documentElement.dataset.theme = e.matches ? 'dark' : 'light'; renderControls(); }
  });
  form.addEventListener('input', update);
  form.addEventListener('submit', e => e.preventDefault());
  form.addEventListener('focusin', () => stop());
  $('speed-form')?.addEventListener('input', updateSpeed);
  $('speed-form')?.addEventListener('submit', e => e.preventDefault());
  $('speed-form')?.addEventListener('focusin', () => stop());

  function stop() { clearInterval(timer); timer = null; renderControls(); }
  function show(index, focus = false) {
    current = Math.max(0, Math.min(pages.length - 1, index));
    pages.forEach((page, i) => {
      page.hidden = presenting && i !== current;
      page.classList.remove('deck-enter');
    });
    if (presenting) {
      const page = pages[current];
      requestAnimationFrame(() => page.classList.add('deck-enter'));
      window.scrollTo({ top: 0, behavior: 'instant' });
      if (current === 0) { animateHeading(); animateNumbers(); }
      if (focus) (page.querySelector('h1,h2')).focus({ preventScroll: true });
    }
    renderControls(); progress();
  }
  function setPresentation(next) {
    stop(); presenting = next;
    document.body.classList.toggle('deck-mode', next);
    $('deck-toolbar').hidden = !next;
    show(next ? 0 : current, next);
    if (!next) {
      const target = pages[current].querySelector('h1,h2');
      target.focus({ preventScroll: true });
      pages[current].scrollIntoView({ behavior: 'instant' });
      if (ownedFullscreen && document.fullscreenElement) document.exitFullscreen().catch(() => {});
      ownedFullscreen = false;
    }
  }
  pages.forEach(page => { page.classList.add('deck-page'); page.querySelector('h1,h2').tabIndex = -1; });
  $('deck-toggle').addEventListener('click', () => setPresentation(!presenting));
  $('deck-exit').addEventListener('click', () => setPresentation(false));
  $('deck-prev').addEventListener('click', () => { stop(); show(current - 1, true); });
  $('deck-next').addEventListener('click', () => { stop(); show(current + 1, true); });
  $('deck-play').addEventListener('click', () => {
    if (timer) { stop(); return; }
    if (current === pages.length - 1) show(0);
    timer = setInterval(() => {
      show(current + 1);
      if (current === pages.length - 1) stop();
    }, 8000);
    renderControls();
  });
  $('deck-full').addEventListener('click', async () => {
    try {
      if (document.fullscreenElement) await document.exitFullscreen();
      else { await document.documentElement.requestFullscreen(); ownedFullscreen = true; }
    } catch { /* 브라우저가 허용하지 않으면 문서 내 발표를 계속한다. */ }
  });
  document.addEventListener('fullscreenchange', renderControls);
  document.addEventListener('visibilitychange', () => { if (document.hidden) stop(); });
  document.addEventListener('keydown', e => {
    if (!presenting || e.altKey || e.ctrlKey || e.metaKey || e.target.closest('input,select,textarea,[contenteditable="true"]')) return;
    if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') {
      e.preventDefault(); stop(); show(current + (e.key === 'ArrowLeft' ? -1 : 1), true);
    } else if (e.key.toLowerCase() === 'p') { e.preventDefault(); $('deck-play').click(); }
    else if (e.key.toLowerCase() === 'f' && !$('deck-full').hidden) { e.preventDefault(); $('deck-full').click(); }
    else if (e.key === 'Escape') { e.preventDefault(); setPresentation(false); }
  });
  document.querySelectorAll('a[href^="#"]').forEach(a => a.addEventListener('click', e => {
    if (!presenting) return;
    const target = document.querySelector(a.getAttribute('href'));
    const index = pages.findIndex(page => page === target || page.contains(target));
    e.preventDefault(); stop(); show(index >= 0 ? index : 0, true);
  }));

  // niuPPT2의 카운트업·바 전개·원근 효과를 문서의 메모리 패널에 적용한다.
  const numberNodes = [...panel.querySelectorAll('.capacity b')].map(el => ({ el, value: parseInt(el.textContent, 10) }));
  let numberFrame;
  function animateNumbers() {
    cancelAnimationFrame(numberFrame);
    const start = performance.now();
    function draw(now) {
      const fraction = reduced.matches ? 1 : Math.min(1, (now - start) / 900);
      numberNodes.forEach(({ el, value }) => { el.textContent = `${Math.round(value * (1 - (1 - fraction) ** 3))} GB`; });
      if (fraction < 1) numberFrame = requestAnimationFrame(draw);
    }
    numberFrame = requestAnimationFrame(draw);
    panel.querySelectorAll('.track span').forEach(el => {
      el.classList.remove('bar-enter');
      requestAnimationFrame(() => el.classList.add('bar-enter'));
    });
  }
  const observer = new IntersectionObserver(entries => entries.forEach(entry => {
    if (!entry.isIntersecting) return;
    if (!reduced.matches) entry.target.classList.add('reveal-enter');
    if (entry.target === panel) animateNumbers();
    observer.unobserve(entry.target);
  }), { threshold: .08 });
  [...document.querySelectorAll('main > section'), panel].forEach(el => observer.observe(el));
  panel.addEventListener('pointermove', e => {
    if (reduced.matches || !finePointer.matches) return;
    const r = panel.getBoundingClientRect();
    panel.style.transform = `rotateX(${-(e.clientY - r.top - r.height / 2) / r.height * 4}deg) rotateY(${(e.clientX - r.left - r.width / 2) / r.width * 5}deg)`;
  });
  panel.addEventListener('pointerleave', () => { panel.style.transform = ''; });
  reduced.addEventListener('change', () => { panel.style.transform = ''; animateNumbers(); });
  function progress() {
    const range = document.documentElement.scrollHeight - innerHeight;
    const ratio = presenting ? (current + 1) / pages.length : range > 0 ? scrollY / range : 0;
    document.querySelector('.read-progress').style.transform = `scaleX(${ratio})`;
  }
  window.addEventListener('scroll', progress, { passive: true });
  window.addEventListener('resize', progress);
  let requested = new URLSearchParams(location.search).get('lang');
  requested = ({ 'zh': 'cn', 'zh-CN': 'cn', 'ja': 'jp' })[requested] || requested;
  const previousLanguage = saved('hardware-language');
  setLanguage(codes[requested] ? requested : codes[previousLanguage] ? previousLanguage : 'ko', false);
  progress();
})();
