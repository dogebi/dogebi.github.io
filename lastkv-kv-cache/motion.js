/* Motion layer for the teardown note: scroll reveal, chart bars, LastKV arcs, progress line.
   Everything is opt-in behind html.motion (added only when the visitor allows motion),
   so a no-JS or prefers-reduced-motion visit renders the plain static page. */
(function () {
  var root = document.documentElement;
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (reduce) {
    // SMIL dots can't be stopped from CSS — remove them for reduced-motion visitors.
    Array.prototype.forEach.call(document.querySelectorAll('animateMotion'), function (n) {
      var host = n.closest ? n.closest('circle') : n.parentNode;
      if (host && host.parentNode) host.parentNode.removeChild(host);
    });
    return;
  }
  root.classList.add('motion');

  /* ---- scroll progress line ---- */
  var bar = document.createElement('div');
  bar.className = 'mprogress';
  document.body.appendChild(bar);
  var ticking = false;
  function upd() {
    ticking = false;
    var h = document.documentElement.scrollHeight - window.innerHeight;
    var p = h > 0 ? window.scrollY / h : 0;
    p = Math.min(1, Math.max(0, p));
    bar.style.transform = 'scaleX(' + p.toFixed(4) + ')';
  }
  window.addEventListener('scroll', function () {
    if (!ticking) { ticking = true; window.requestAnimationFrame(upd); }
  }, { passive: true });
  upd();

  /* ---- reveal targets ---- */
  var els = Array.prototype.slice.call(document.querySelectorAll(
    'main section > *, .hero h1, .hero .lede, .hero-meta, .toc, footer .wrap'
  ));
  var kpis = Array.prototype.slice.call(document.querySelectorAll('.kpis .kpi'));
  els = els.concat(kpis);

  var counts = new Map();
  els.forEach(function (el) {
    el.classList.add('rv');
    var parent = el.parentNode;
    var i = counts.get(parent) || 0;
    counts.set(parent, i + 1);
    var delay = el.classList.contains('kpi') ? i * 90 : Math.min(i * 55, 165);
    el.style.setProperty('--dl', delay + 'ms');
  });

  /* ---- per-bar / per-arc delays inside charts ---- */
  Array.prototype.forEach.call(document.querySelectorAll('.chartwrap svg'), function (svg) {
    Array.prototype.forEach.call(svg.querySelectorAll('.mbar'), function (r, i) {
      r.style.setProperty('--d', (i % 12) * 65 + 'ms');
    });
    Array.prototype.forEach.call(svg.querySelectorAll('.marc'), function (p, i) {
      p.style.setProperty('--d', 260 + i * 85 + 'ms');
    });
    Array.prototype.forEach.call(svg.querySelectorAll('.mcell'), function (c, i) {
      c.style.setProperty('--d', Math.min(i, 28) * 22 + 'ms');
    });
  });

  if (!('IntersectionObserver' in window)) {
    els.forEach(function (el) { el.classList.add('in'); });
    Array.prototype.forEach.call(document.querySelectorAll('.chartwrap'), function (c) { c.classList.add('in'); });
    return;
  }
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (e.isIntersecting) {
        e.target.classList.add('in');
        io.unobserve(e.target);
      }
    });
  }, { threshold: 0.1, rootMargin: '0px 0px -6% 0px' });
  els.forEach(function (el) { io.observe(el); });
})();
