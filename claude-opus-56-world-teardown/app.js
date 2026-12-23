/* Qwen4 bandwidth note — charts, calculator, TOC scroll, i18n (ko/en/zh/ja) */

const LANG = window.LANG || 'ko';
const A = window.CONTENT && window.CONTENT[LANG];
if (!A) console.warn('[app.js] window.CONTENT[' + LANG + '] missing — check content.js');
const S = A || { tabs: {}, models: {}, chapters: [], frames: [] };
const ASSET = window.ASSET_BASE || '';

/* ---------- bandwidth bars (data lives in content.js) ---------- */
const BW = (window.BARS || []).map(d => ({ ...d, name: S.models[d.id] || d.id }));
const chart = document.getElementById('bwChart');

function renderBars(group) {
  if (!chart) return;
  const rows = BW.filter(d => group === 'all' ? d.group !== 'server' : d.group === group);
  const maxV = Math.max(...rows.map(r => r.v));
  chart.innerHTML = rows.map(d => {
    const w = (d.v / maxV) * 100;
    const cls = d.group === 'gpu' ? 'accent' : d.group === 'unified' ? 'unified' : '';
    const tok = new Intl.NumberFormat('en-US').format(Math.round(d.v / (window.BYTES_PER_TOKEN || 2.2)));
    return `<div class="bar-row ${cls}">
      <span class="label"><b>${d.name}</b><br><span class="small">${d.sub} · ≈${tok} tok/s</span></span>
      <span class="bar-track"><span class="bar-fill" style="width:${Math.max(w, 1.2)}%"></span></span>
      <span class="val">${new Intl.NumberFormat('en-US').format(d.v)}<br><span class="small">GB/s</span></span>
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

/* ---------- offload calculator ---------- */
const CFG = window.CALC || { vram: 672, ram: 102.4, perToken: 2.2 };
const slider = document.getElementById('offload');
const elEff = document.getElementById('cEff');
const elTok = document.getElementById('cTok');
const elPen = document.getElementById('cPen');

function updateCalc() {
  if (!slider || !elEff) return;
  const f = Number(slider.value) / 100;
  const eff = 1 / (f / CFG.vram + (1 - f) / CFG.ram);
  elEff.textContent = Math.round(eff);
  elTok.textContent = Math.round(eff / CFG.perToken);
  elPen.textContent = (CFG.vram / eff).toFixed(2) + '×';
}
if (slider) { slider.addEventListener('input', updateCalc); updateCalc(); }

/* ---------- TOC highlight ---------- */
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

/* ---------- chapter timeline ---------- */
const chEl = document.getElementById('chapterList');
if (chEl) {
  chEl.innerHTML = S.chapters.map(([t, label]) => {
    const [m, s] = t.split(':').map(Number);
    return `<a href="https://youtu.be/${window.VIDEO_ID}?t=${m * 60 + s}" target="_blank" rel="noopener">` +
           `<span class="ts">${t}</span><span>${label}</span></a>`;
  }).join('');
}

/* ---------- transcript (original language) ---------- */
const scriptBody = document.getElementById('scriptBody');
if (scriptBody && window.TRANSCRIPT) {
  scriptBody.innerHTML = window.TRANSCRIPT.map(p => `<p>${p}</p>`).join('');
}

/* ---------- frame gallery ---------- */
const fg = document.getElementById('framegallery');
if (fg) {
  fg.innerHTML = S.frames.map(f => `
    <figure>
      <img src="${ASSET}assets/frames/${f.src}" alt="${f.title}">
      <figcaption><span class="t">${f.t} · ${f.title}</span>${f.body}</figcaption>
    </figure>`).join('');
}
