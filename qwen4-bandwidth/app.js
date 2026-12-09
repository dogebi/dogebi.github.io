/* Qwen4 bandwidth note — charts, calculator, TOC scroll, i18n (ko/en/zh/ja) */

const LANG = window.LANG || 'ko';

const I18N = {
  ko: {
    tabs: { all: '전체', pc: '데스크톱·노트북', unified: '통합 메모리', gpu: '외장 GPU', server: '서버 참고' },
    models: {
      ddr5_5600: 'DDR5-5600 · 2ch', ddr5_6400: 'DDR5-6400 · 2ch', lpddr: 'LPDDR5X-8533',
      x2: 'Snapdragon X2 Elite', dgx: 'DGX Spark', rtxspark: 'RTX Spark 데스크톱',
      m5pro: 'M5 Pro 맥북 프로', m5max: 'M5 Max', rtx5060: '노트북 RTX 5060',
      rtx5070: 'RTX 5070', rtx5090: 'RTX 5090', h100: 'H100 HBM (서버)'
    },
    chapters: [
      ['00:03', '인트로 · RTX 스파크 개봉'],
      ['00:17', 'Qwen4 실기기 시연'],
      ['00:31', 'MoE 구조 35B → 3B'],
      ['00:49', 'Artificial Analysis 지능'],
      ['01:25', 'DeepSWE 코딩 점수'],
      ['02:09', '메모리 대역폭으로 화제 전환'],
      ['02:25', '디코드 원리'],
      ['03:00', '33GB의 정체 (N-gram 참조표)'],
      ['03:50', '토큰당 읽는 양 2.2GB'],
      ['03:55', 'Dense 27B 비교'],
      ['04:43', '실측 13 tok/s'],
      ['05:11', '커뮤니티 실측 (스튜디오 · 스파크)'],
      ['05:59', 'MTP'],
      ['06:31', '대역폭 지도'],
      ['07:56', 'VRAM 함정 · PCIe'],
      ['08:21', '80/20 오프로드 계산'],
      ['09:09', 'DIMM 4개 · 9900X'],
      ['09:44', '통합 메모리 구조'],
      ['10:43', '스마트폰 · 퀄컴 HBC'],
      ['11:04', 'HBC 0.33 pJ/bit'],
      ['11:25', '스로틀링 경고'],
      ['12:00', 'MLX vs GGUF'],
      ['13:22', '프리필 vs 디코드'],
      ['14:23', '구매 체크리스트']
    ],
    frames: [
      { t: '00:08', title: '실사 B-roll — 제품 박스', body: 'ASUS ProArt GRIX(RTX Spark) 박스 클로즈업. 무광 블랙 박스에 ASUS·RTX SPARK 로고, 하단 고정 자막.' },
      { t: '00:45', title: '코드 템플릿 차트 — 35B 중 3B 활성', body: '다크 배경에 격자 애니메이션. 35B 셀 중 3개만 하이라이트되는 MoE 시각화. 화면의 글자는 전부 렌더링된 그래픽.' },
      { t: '05:00', title: 'AI 생성 개념 일러스트 — MoE 라우팅', body: '회로 기판 위로 발광하는 전문가 노드와 케이블. 정지 일러스트에 슬로우 팬·줌을 얹은 컷. 실사 아님.' },
      { t: '07:10', title: '차트 빌드업 — 외장 GPU 대역폭', body: '막대가 좌→우로 자라나는 애니메이션. 수치가 카운트업되고 하단에 강조 캡션이 컷 단위로 붙는다.' },
      { t: '12:50', title: '도표 — MTP 끔/켬 비교 (DGX Spark)', body: 'GPUWerk 측정. MTP 끔 54.6 → 켬 64.4 토큰/s. 같은 기기·같은 모델에서 실행 옵션만 바꾼 대조.' },
      { t: '13:50', title: '실행 화면 — 스트리밍 응답', body: 'Qwen4-35B-A3B를 올린 CLI에서 답이 흘러나오는 화면. 첫 글자까지의 대기(프리필)와 이후 속도(디코드)를 나눠 보는 구간.' }
    ]
  },
  en: {
    tabs: { all: 'All', pc: 'Desktop / laptop', unified: 'Unified memory', gpu: 'Discrete GPU', server: 'Server (ref.)' },
    models: {
      ddr5_5600: 'DDR5-5600 · 2ch', ddr5_6400: 'DDR5-6400 · 2ch', lpddr: 'LPDDR5X-8533',
      x2: 'Snapdragon X2 Elite', dgx: 'DGX Spark', rtxspark: 'RTX Spark desktop',
      m5pro: 'M5 Pro MacBook Pro', m5max: 'M5 Max', rtx5060: 'RTX 5060 laptop',
      rtx5070: 'RTX 5070', rtx5090: 'RTX 5090', h100: 'H100 HBM (server)'
    },
    chapters: [
      ['00:03', 'Intro · RTX Spark unboxing'],
      ['00:17', 'Live demo on both machines'],
      ['00:31', 'MoE: 35B → 3B active'],
      ['00:49', 'Artificial Analysis score'],
      ['01:25', 'DeepSWE coding score'],
      ['02:09', 'Pivot to memory bandwidth'],
      ['02:25', 'How decode works'],
      ['03:00', 'What the 33GB consists of (N-gram table)'],
      ['03:50', 'Per-token read: 2.2GB'],
      ['03:55', 'Dense 27B comparison'],
      ['04:43', 'Measured: 13 tok/s'],
      ['05:11', 'Community runs (Studio · Spark)'],
      ['05:59', 'MTP'],
      ['06:31', 'Bandwidth map'],
      ['07:56', 'The VRAM trap · PCIe'],
      ['08:21', '80/20 offload math'],
      ['09:09', 'Four DIMMs · 9900X'],
      ['09:44', 'Unified memory designs'],
      ['10:43', 'Phones · Qualcomm HBC'],
      ['11:04', 'HBC at 0.33 pJ/bit'],
      ['11:25', 'Throttling warning'],
      ['12:00', 'MLX vs GGUF'],
      ['13:22', 'Prefill vs decode'],
      ['14:23', 'Buying checklist']
    ],
    frames: [
      { t: '00:08', title: 'Live-action B-roll — product box', body: 'Close-up of the ASUS ProArt GRIX (RTX Spark) box: matte black, ASUS and RTX SPARK logos, burned-in caption at the bottom.' },
      { t: '00:45', title: 'Code-rendered chart — 3B of 35B active', body: 'Grid animation on black; three of 35 cells light up as the MoE path. Every glyph on screen is rendered, not filmed.' },
      { t: '05:00', title: 'AI-generated concept art — MoE routing', body: 'Glowing expert nodes and cables over a circuit board. A still image with a slow pan and zoom. Not live action.' },
      { t: '07:10', title: 'Chart build — discrete GPU bandwidth', body: 'Bars grow left to right while numbers count up; the emphasis caption snaps in per cut.' },
      { t: '12:50', title: 'Slide — MTP off vs on (DGX Spark)', body: 'GPUWerk measurement: 54.6 tok/s with MTP off, 64.4 with it on. Same machine, same model, one runtime flag changed.' },
      { t: '13:50', title: 'Screen capture — streaming answer', body: 'Qwen4-35B-A3B answering in a CLI. The segment separates time-to-first-token (prefill) from sustained speed (decode).' }
    ]
  },
  zh: {
    tabs: { all: '全部', pc: '台式机 / 笔记本', unified: '统一内存', gpu: '独立显卡', server: '服务器（参考）' },
    models: {
      ddr5_5600: 'DDR5-5600 · 双通道', ddr5_6400: 'DDR5-6400 · 双通道', lpddr: 'LPDDR5X-8533',
      x2: '骁龙 X2 Elite', dgx: 'DGX Spark', rtxspark: 'RTX Spark 台式机',
      m5pro: 'M5 Pro MacBook Pro', m5max: 'M5 Max', rtx5060: 'RTX 5060 笔记本',
      rtx5070: 'RTX 5070', rtx5090: 'RTX 5090', h100: 'H100 HBM（服务器）'
    },
    chapters: [
      ['00:03', '开场 · RTX Spark 开箱'],
      ['00:17', '实机演示'],
      ['00:31', 'MoE：35B → 3B 激活'],
      ['00:49', 'Artificial Analysis 智能分'],
      ['01:25', 'DeepSWE 编程分数'],
      ['02:09', '转向内存带宽'],
      ['02:25', '解码原理'],
      ['03:00', '33GB 的构成（N-gram 表）'],
      ['03:50', '每个 token 只读 2.2GB'],
      ['03:55', 'Dense 27B 对比'],
      ['04:43', '实测 13 tok/s'],
      ['05:11', '社区实测（Studio · Spark）'],
      ['05:59', 'MTP'],
      ['06:31', '带宽地图'],
      ['07:56', 'VRAM 陷阱 · PCIe'],
      ['08:21', '80/20 卸载计算'],
      ['09:09', '四条 DIMM · 9900X'],
      ['09:44', '统一内存架构'],
      ['10:43', '手机 · 高通 HBC'],
      ['11:04', 'HBC 0.33 pJ/bit'],
      ['11:25', '降频警告'],
      ['12:00', 'MLX vs GGUF'],
      ['13:22', '预填充 vs 解码'],
      ['14:23', '购买清单']
    ],
    frames: [
      { t: '00:08', title: '实拍 B-roll — 产品包装', body: 'ASUS ProArt GRIX（RTX Spark）包装盒特写：哑光黑，印有 ASUS 与 RTX SPARK 标志，底部有固定字幕。' },
      { t: '00:45', title: '代码渲染图表 — 35B 中激活 3B', body: '深色背景上的网格动画，35 个格子中只有 3 个高亮，示意 MoE 路由。画面文字全部由程序渲染。' },
      { t: '05:00', title: 'AI 生成概念图 — MoE 路由', body: '电路板上发光专家节点与线缆。静态图配缓慢推拉，不是实拍。' },
      { t: '07:10', title: '图表生长 — 独立显卡带宽', body: '条形自左向右增长，数字计数上升，强调字幕按镜头贴入。' },
      { t: '12:50', title: '图表 — MTP 关/开对比（DGX Spark）', body: 'GPUWerk 实测：关闭 MTP 为 54.6 tok/s，开启为 64.4 tok/s。同机同模型，只改运行参数。' },
      { t: '13:50', title: '运行画面 — 流式输出', body: '在 CLI 中运行 Qwen4-35B-A3B 的应答画面，用来区分首字延迟（预填充）与持续速度（解码）。' }
    ]
  },
  ja: {
    tabs: { all: 'すべて', pc: 'デスクトップ / ノート', unified: '統合メモリ', gpu: '外付け GPU', server: 'サーバー（参考）' },
    models: {
      ddr5_5600: 'DDR5-5600 · 2ch', ddr5_6400: 'DDR5-6400 · 2ch', lpddr: 'LPDDR5X-8533',
      x2: 'Snapdragon X2 Elite', dgx: 'DGX Spark', rtxspark: 'RTX Spark デスクトップ',
      m5pro: 'M5 Pro MacBook Pro', m5max: 'M5 Max', rtx5060: 'RTX 5060 ノート',
      rtx5070: 'RTX 5070', rtx5090: 'RTX 5090', h100: 'H100 HBM（サーバー）'
    },
    chapters: [
      ['00:03', 'イントロ · RTX Spark 開封'],
      ['00:17', '実機デモ'],
      ['00:31', 'MoE：35B → 3B 稼働'],
      ['00:49', 'Artificial Analysis スコア'],
      ['01:25', 'DeepSWE コーディング'],
      ['02:09', 'メモリ帯域へ転換'],
      ['02:25', 'デコードの仕組み'],
      ['03:00', '33GB の中身（N-gram 表）'],
      ['03:50', 'トークンあたり 2.2GB'],
      ['03:55', 'Dense 27B との比較'],
      ['04:43', '実測 13 tok/s'],
      ['05:11', 'コミュニティ実測（Studio · Spark）'],
      ['05:59', 'MTP'],
      ['06:31', '帯域マップ'],
      ['07:56', 'VRAM の罠 · PCIe'],
      ['08:21', '80/20 オフロード計算'],
      ['09:09', 'DIMM 4 枚 · 9900X'],
      ['09:44', '統合メモリ構造'],
      ['10:43', 'スマホ · Qualcomm HBC'],
      ['11:04', 'HBC 0.33 pJ/bit'],
      ['11:25', 'サーマルスロットリング警告'],
      ['12:00', 'MLX vs GGUF'],
      ['13:22', 'プリフィル vs デコード'],
      ['14:23', '購入チェックリスト']
    ],
    frames: [
      { t: '00:08', title: '実写 B-roll — 製品パッケージ', body: 'ASUS ProArt GRIX（RTX Spark）の箱のクローズアップ。マットブラックに ASUS・RTX SPARK のロゴ、下部に固定字幕。' },
      { t: '00:45', title: 'コード描画チャート — 35B 中 3B 稼働', body: '暗い背景のグリッドアニメーション。35 セルのうち 3 つだけが点灯し MoE を示す。画面の文字はすべて描画されたもの。' },
      { t: '05:00', title: 'AI 生成の概念画 — MoE ルーティング', body: '基板の上で発光するエキスパートノードとケーブル。静止画にスローパンとズームを載せたカット。実写ではない。' },
      { t: '07:10', title: 'チャートのビルドアップ — 外付け GPU 帯域', body: '棒が左から右へ伸び、数値がカウントアップ。強調キャプションがカット単位で入る。' },
      { t: '12:50', title: 'スライド — MTP オフ/オン比較（DGX Spark）', body: 'GPUWerk の測定。オフ 54.6 → オン 64.4 トークン/秒。同一機材・同一モデルで実行オプションだけ変えた対照。' },
      { t: '13:50', title: '実行画面 — ストリーミング応答', body: 'CLI で Qwen4-35B-A3B が答えを流す画面。最初の 1 文字までの待ち（プリフィル）と以降の速度（デコード）を分けて見る区間。' }
    ]
  }
};

const S = I18N[LANG] || I18N.ko;
const ASSET = window.ASSET_BASE || '';

/* ---------- 메모리 대역폭 차트 ---------- */
const BW = [
  { id: 'ddr5_5600', sub: '256GB', v: 89.6, group: 'pc' },
  { id: 'ddr5_6400', sub: '256GB', v: 102.4, group: 'pc' },
  { id: 'lpddr', sub: '32GB', v: 136.5, group: 'pc' },
  { id: 'x2', sub: '—', v: 152, group: 'pc' },
  { id: 'dgx', sub: '128GB', v: 273, group: 'unified' },
  { id: 'rtxspark', sub: '128GB', v: 300, group: 'unified' },
  { id: 'm5pro', sub: '64GB', v: 307, group: 'unified' },
  { id: 'm5max', sub: '—', v: 614, group: 'unified' },
  { id: 'rtx5060', sub: '8GB', v: 384, group: 'gpu' },
  { id: 'rtx5070', sub: '12GB', v: 672, group: 'gpu' },
  { id: 'rtx5090', sub: '32GB', v: 1792, group: 'gpu' },
  { id: 'h100', sub: '80GB', v: 3300, group: 'server' }
];

const chart = document.getElementById('bwChart');

function renderBars(group) {
  if (!chart) return;
  const rows = BW.filter(d => group === 'all' ? d.group !== 'server' : d.group === group);
  const maxV = Math.max(...rows.map(r => r.v));
  chart.innerHTML = rows.map(d => {
    const w = (d.v / maxV) * 100;
    const cls = d.group === 'gpu' ? 'accent' : d.group === 'unified' ? 'unified' : '';
    const tok = Math.round(d.v / 2.2);
    return `<div class="bar-row ${cls}">
      <span class="label"><b>${S.models[d.id]}</b><br><span class="small">${d.sub} · ≈${tok} tok/s</span></span>
      <span class="bar-track"><span class="bar-fill" style="width:${Math.max(w, 1.2)}%"></span></span>
      <span class="val">${d.v.toLocaleString()}<br><span class="small">GB/s</span></span>
    </div>`;
  }).join('');
}

document.querySelectorAll('#bwTabs button').forEach(btn => {
  btn.addEventListener('click', () => {
    document.querySelectorAll('#bwTabs button').forEach(b => b.classList.remove('on'));
    btn.classList.add('on');
    renderBars(btn.dataset.group);
  });
});
renderBars('all');

/* ---------- 오프로드 계산기 ---------- */
const vr = 672;      // VRAM 대역폭 GB/s (RTX 5070)
const ram = 102.4;   // DDR5-6400 시스템 메모리
const perTok = 2.2;  // 토큰당 읽는 GB
const slider = document.getElementById('offload');
const elEff = document.getElementById('cEff');
const elTok = document.getElementById('cTok');
const elPen = document.getElementById('cPen');

function updateCalc() {
  if (!slider || !elEff) return;
  const f = Number(slider.value) / 100;
  const time = f / vr + (1 - f) / ram;
  const eff = 1 / time;
  elEff.textContent = Math.round(eff);
  elTok.textContent = Math.round(eff / perTok);
  elPen.textContent = (vr / eff).toFixed(2) + '×';
}
if (slider) {
  slider.addEventListener('input', updateCalc);
  updateCalc();
}

/* ---------- 목차 하이라이트 ---------- */
const links = [...document.querySelectorAll('aside.toc a')];
const secs = links.map(a => document.querySelector(a.getAttribute('href'))).filter(Boolean);
const obs = new IntersectionObserver(entries => {
  entries.forEach(e => {
    if (e.isIntersecting) {
      links.forEach(a => a.classList.toggle('on', a.getAttribute('href') === '#' + e.target.id));
    }
  });
}, { rootMargin: '-15% 0px -70% 0px' });
secs.forEach(s => obs.observe(s));

/* ---------- 구간 타임라인 ---------- */
const chEl = document.getElementById('chapterList');
if (chEl) {
  chEl.innerHTML = S.chapters.map(([t, label]) => {
    const [m, s] = t.split(':').map(Number);
    return `<a href="https://youtu.be/bcksryORmow?t=${m * 60 + s}" target="_blank" rel="noopener"><span class="ts">${t}</span><span>${label}</span></a>`;
  }).join('');
}

/* ---------- 전체 스크립트 (원문 한국어) ---------- */
const scriptBody = document.getElementById('scriptBody');
if (scriptBody && window.TRANSCRIPT) {
  scriptBody.innerHTML = window.TRANSCRIPT.map(p => `<p>${p}</p>`).join('');
}

/* ---------- 영상 프레임 갤러리 ---------- */
const FRAME_SRC = ['f01.jpg', 'f02.jpg', 'f03.jpg', 'f04.jpg', 'f05.jpg', 'f06.jpg'];

const fg = document.getElementById('framegallery');
if (fg) {
  fg.innerHTML = S.frames.map((f, i) => `
    <figure>
      <img src="${ASSET}assets/frames/${FRAME_SRC[i]}" alt="${f.title}">
      <figcaption><span class="t">${f.t} · ${f.title}</span>${f.body}</figcaption>
    </figure>`).join('');
}
