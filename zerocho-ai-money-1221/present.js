/* presentation mode (발표 모드) — builds 12 slides from the page DOM, localized by construction */
(function () {
  "use strict";
  var deck = document.getElementById('deck');
  if (!deck) return;
  var L = window.DECK || {};
  var stage = document.getElementById('dstage');
  var hud = document.getElementById('dhud');
  var counter = document.getElementById('dcounter');
  var prog = document.getElementById('dprog');
  var btnAuto = deck.querySelector('[data-d="auto"]');
  var slides = [], idx = 0, built = false, playing = false, timer = null;

  function one(sel, i) {
    var n = document.querySelectorAll(sel);
    if (!n.length) return null;
    return n[Math.min(i || 0, n.length - 1)];
  }
  function clone(sel, i) {
    var n = one(sel, i);
    if (!n) return null;
    var c = n.cloneNode(true);
    c.removeAttribute('id');
    var ids = c.querySelectorAll('[id]');
    for (var k = 0; k < ids.length; k++) ids[k].removeAttribute('id');
    return c;
  }
  function text(sel, i) {
    var n = one(sel, i);
    return n ? n.textContent.replace(/\s+/g, ' ').trim() : '';
  }

  function mkSlide(eyebrow, titleNode, blocks, cls) {
    var s = document.createElement('section');
    s.className = 'dslide' + (cls ? ' ' + cls : '');
    if (eyebrow) {
      var e = document.createElement('p');
      e.className = 'debrow';
      e.textContent = eyebrow;
      s.appendChild(e);
    }
    if (titleNode) {
      var t = document.createElement('div');
      t.className = 'dtitle';
      t.appendChild(titleNode);
      s.appendChild(t);
    }
    var live = blocks.filter(function (b) { return !!b; });
    if (live.length) {
      var body = document.createElement('div');
      body.className = 'dbody';
      live.forEach(function (n) {
        var w = document.createElement('div');
        w.className = 'dblock';
        w.appendChild(n);
        body.appendChild(w);
      });
      s.appendChild(body);
    }
    var pn = document.createElement('span');
    pn.className = 'dpageno';
    s.appendChild(pn);
    return s;
  }

  function fig(sec, i) { return clone(sec + ' .chartwrap', i || 0); }

  function build() {
    if (built) return;
    built = true;

    // cover
    slides.push(mkSlide(text('.kicker'), clone('.hero h1'), [clone('.hero .lede')], 'dcover'));

    // 01 bottom line — statement + KPI row
    slides.push(mkSlide('', clone('#s1 h2'), [clone('#s1 p', 0), clone('#s1 .kpis')]));

    // 02..07 — one reconstructed chart per section
    slides.push(mkSlide('', clone('#s2 h2'), [clone('#s2 p', 0), fig('#s2')]));
    slides.push(mkSlide('', clone('#s3 h2'), [clone('#s3 p', 0), fig('#s3')]));
    slides.push(mkSlide('', clone('#s4 h2'), [clone('#s4 p', 0), fig('#s4')]));
    slides.push(mkSlide('', clone('#s5 h2'), [clone('#s5 p', 0), fig('#s5')]));
    slides.push(mkSlide('', clone('#s6 h2'), [clone('#s6 p', 0), fig('#s6')]));
    slides.push(mkSlide('', clone('#s7 h2'), [clone('#s7 p', 0), fig('#s7')]));

    // 08 roles + the practice problem
    slides.push(mkSlide('', clone('#s8 h2'), [clone('#s8 p', 0), clone('#s8 p', 2)]));

    // 09 ad disclosure
    slides.push(mkSlide('', clone('#s9 h2'), [clone('#s9 p', 0), clone('#s9 p', 1)]));

    // 10 anatomy — chapter strip
    slides.push(mkSlide('', clone('#anatom h2'), [clone('#chapterList')]));

    // closing
    var big = document.createElement('p');
    big.className = 'bignum';
    big.textContent = L.closer || '';
    slides.push(mkSlide('', big, [clone('#s1 .kpis')], 'dcloser'));

    slides.forEach(function (s, n) {
      var pn = s.querySelector('.dpageno');
      if (pn) pn.textContent = (n + 1 < 10 ? '0' : '') + (n + 1);
      stage.appendChild(s);
    });
  }

  function fit() {
    var vw = document.documentElement.clientWidth || window.innerWidth;
    var vh = (window.innerHeight || document.documentElement.clientHeight) - hud.offsetHeight;
    var s = Math.min(vw / 1600, vh / 900);
    if (!isFinite(s) || s <= 0) s = 1;
    stage.style.transform = 'scale(' + s.toFixed(4) + ')';
  }

  function show(n) {
    if (!slides.length) return;
    idx = Math.max(0, Math.min(slides.length - 1, n));
    for (var i = 0; i < slides.length; i++) slides[i].classList.toggle('on', i === idx);
    counter.textContent = (idx + 1) + ' / ' + slides.length;
    prog.style.width = ((idx + 1) / slides.length * 100).toFixed(1) + '%';
  }

  function stopAuto() {
    playing = false;
    if (timer) clearInterval(timer);
    timer = null;
    if (btnAuto) {
      btnAuto.classList.remove('on');
      btnAuto.textContent = L.auto || btnAuto.textContent;
    }
  }
  function startAuto() {
    if (playing) return;
    playing = true;
    if (btnAuto) {
      btnAuto.classList.add('on');
      btnAuto.textContent = L.pause || btnAuto.textContent;
    }
    timer = setInterval(function () {
      if (idx >= slides.length - 1) { stopAuto(); return; }
      show(idx + 1);
    }, 13000);
  }

  function toggleFull() {
    var el = document.documentElement;
    if (document.fullscreenElement) {
      if (document.exitFullscreen) document.exitFullscreen();
    } else if (el.requestFullscreen) {
      el.requestFullscreen().catch(function () {});
    }
  }

  function open() {
    build();
    counter.textContent = '1 / ' + slides.length;
    deck.hidden = false;
    document.body.classList.add('presenting');
    fit();
    show(0);
    setTimeout(fit, 60);
  }
  function close() {
    stopAuto();
    if (document.fullscreenElement && document.exitFullscreen) document.exitFullscreen();
    deck.hidden = true;
    document.body.classList.remove('presenting');
  }

  var btn = document.querySelector('[data-present]');
  if (btn) btn.addEventListener('click', open);

  deck.addEventListener('click', function (ev) {
    var b = ev.target.closest ? ev.target.closest('button') : null;
    if (b) {
      var act = b.getAttribute('data-d');
      if (act === 'prev') { stopAuto(); show(idx - 1); }
      else if (act === 'next') { stopAuto(); show(idx + 1); }
      else if (act === 'auto') { playing ? stopAuto() : startAuto(); }
      else if (act === 'full') { toggleFull(); }
      else if (act === 'exit') { close(); }
      return;
    }
    if (!slides.length) return;
    var vp = document.getElementById('dviewport').getBoundingClientRect();
    var right = (ev.clientX - vp.left) > vp.width * 0.4;
    stopAuto();
    show(right ? idx + 1 : idx - 1);
  });

  document.addEventListener('keydown', function (ev) {
    if (deck.hidden) return;
    var k = ev.key;
    if (k === 'Escape') { close(); return; }
    if (k === 'ArrowRight' || k === ' ' || k === 'PageDown' || k === 'Enter') {
      ev.preventDefault(); stopAuto(); show(idx + 1);
    } else if (k === 'ArrowLeft' || k === 'PageUp') {
      ev.preventDefault(); stopAuto(); show(idx - 1);
    } else if (k === 'Home') { ev.preventDefault(); stopAuto(); show(0); }
    else if (k === 'End') { ev.preventDefault(); stopAuto(); show(slides.length - 1); }
    else if (k === 'f' || k === 'F') { toggleFull(); }
    else if (k === 'p' || k === 'P') { playing ? stopAuto() : startAuto(); }
  }, true);

  window.addEventListener('resize', function () { if (!deck.hidden) fit(); });
  window.addEventListener('orientationchange', function () { setTimeout(function () { if (!deck.hidden) fit(); }, 120); });
  document.addEventListener('fullscreenchange', function () { setTimeout(function () { if (!deck.hidden) fit(); }, 80); });
})();
