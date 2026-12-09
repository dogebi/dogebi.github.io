/* Qwen4 대역폭 노트 — 차트, 계산기, 목차 스크롤 */

const BW = [
  { name: 'DDR5-5600 · 2ch', sub: '256GB', v: 89.6, group: 'pc' },
  { name: 'DDR5-6400 · 2ch', sub: '256GB', v: 102.4, group: 'pc' },
  { name: 'LPDDR5X-8533', sub: '32GB', v: 136.5, group: 'pc' },
  { name: 'Snapdragon X2 Elite', sub: '—', v: 152, group: 'pc' },
  { name: 'DGX Spark', sub: '128GB', v: 273, group: 'unified' },
  { name: 'RTX Spark 데스크톱', sub: '128GB', v: 300, group: 'unified' },
  { name: 'M5 Pro 맥북 프로', sub: '64GB 시연', v: 307, group: 'unified' },
  { name: 'M5 Max', sub: '—', v: 614, group: 'unified' },
  { name: '노트북 RTX 5060', sub: '8GB', v: 384, group: 'gpu' },
  { name: 'RTX 5070', sub: '12GB', v: 672, group: 'gpu' },
  { name: 'RTX 5090', sub: '32GB', v: 1792, group: 'gpu' },
  { name: 'H100 HBM (서버)', sub: '80GB', v: 3300, group: 'server' }
];

const MAX = 3300;
const chart = document.getElementById('bwChart');

function renderBars(group) {
  const rows = BW.filter(d => group === 'all' ? d.group !== 'server' : d.group === group);
  const maxV = Math.max(...rows.map(r => r.v));
  chart.innerHTML = rows.map(d => {
    const w = (d.v / maxV) * 100;
    const cls = d.group === 'gpu' ? 'accent' : d.group === 'unified' ? 'unified' : '';
    const tok = Math.round(d.v / 2.2);
    return `<div class="bar-row ${cls}">
      <span class="label"><b>${d.name}</b><br><span class="small">${d.sub} · ≈${tok} tok/s</span></span>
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
  const f = Number(slider.value) / 100;         // VRAM 상주 비율
  const time = f / vr + (1 - f) / ram;          // 1GB 읽는 평균 시간
  const eff = 1 / time;
  elEff.textContent = Math.round(eff);
  elTok.textContent = Math.round(eff / perTok);
  elPen.textContent = (vr / eff).toFixed(2) + '×';
}
slider.addEventListener('input', updateCalc);
updateCalc();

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
const CHAPTERS = [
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
];

const chEl = document.getElementById('chapterList');
if (chEl) {
  chEl.innerHTML = CHAPTERS.map(([t, label]) => {
    const [m, s] = t.split(':').map(Number);
    const sec = m * 60 + s;
    return `<a href="https://youtu.be/bcksryORmow?t=${sec}" target="_blank" rel="noopener"><span class="ts">${t}</span><span>${label}</span></a>`;
  }).join('');
}

/* ---------- 전체 스크립트 ---------- */
const scriptBody = document.getElementById('scriptBody');
if (scriptBody && window.TRANSCRIPT) {
  scriptBody.innerHTML = window.TRANSCRIPT.map(p => `<p>${p}</p>`).join('');
}

/* ---------- 영상 프레임 갤러리 ---------- */
const FRAMES = [
  { src: 'assets/frames/f01.jpg', t: '00:08', title: '실사 B-roll — 제품 박스', body: 'ASUS ProArt GRIX(RTX Spark) 박스 클로즈업. 무광 블랙 박스에 ASUS·RTX SPARK 로고, 하단 고정 자막.' },
  { src: 'assets/frames/f02.jpg', t: '00:45', title: '코드 템플릿 차트 — 35B 중 3B 활성', body: '다크 배경에 격자 애니메이션. 35B 셀 중 3개만 하이라이트되는 MoE 시각화. 화면의 글자는 전부 렌더링된 그래픽.' },
  { src: 'assets/frames/f03.jpg', t: '05:00', title: 'AI 생성 개념 일러스트 — MoE 라우팅', body: '회로 기판 위로 발광하는 전문가 노드와 케이블. 정지 일러스트에 슬로우 팬·줌을 얹은 컷. 실사 아님.' },
  { src: 'assets/frames/f04.jpg', t: '07:10', title: '차트 빌드업 — 외장 GPU 대역폭', body: '막대가 좌→우로 자라나는 애니메이션. 수치가 카운트업되고 하단에 강조 캡션이 컷 단위로 붙는다.' },
  { src: 'assets/frames/f05.jpg', t: '12:50', title: '도표 — MTP 끔/켬 비교 (DGX Spark)', body: 'GPUWerk 측정. MTP 끔 54.6 → 켬 64.4 토큰/s. 같은 기기·같은 모델에서 실행 옵션만 바꾼 대조.' },
  { src: 'assets/frames/f06.jpg', t: '13:50', title: '실행 화면 — 스트리밍 응답', body: 'Qwen4-35B-A3B를 올린 CLI에서 답이 흘러나오는 화면. 첫 글자까지의 대기(프리필)와 이후 속도(디코드)를 나눠 보는 구간.' }
];

const fg = document.getElementById('framegallery');
if (fg) {
  fg.innerHTML = FRAMES.map(f => `
    <figure>
      <img src="${f.src}" alt="${f.title}">
      <figcaption><span class="t">${f.t} · ${f.title}</span>${f.body}</figcaption>
    </figure>`).join('');
}
