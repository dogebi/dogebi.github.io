/* Animated scene players for the teardown note.
   Two scenes: "kv" (KV cache post-its piling up per token) and "lastkv" (old chunks keep only L32).
   Pure SVG + rAF timeline, no libraries. Labels come from a JSON block inside each .scene host.
   prefers-reduced-motion: builds the finished frame and hides the controls. */
(function () {
  var NS = 'http://www.w3.org/2000/svg';
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function el(tag, attrs, parent) {
    var n = document.createElementNS(NS, tag);
    for (var k in attrs) if (attrs[k] !== null && attrs[k] !== undefined) n.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(n);
    return n;
  }
  function label(parent, x, y, s, size, fill, weight, anchor) {
    var t = el('text', { x: x, y: y, 'font-size': size, fill: fill || 'var(--ink)' }, parent);
    if (weight) t.setAttribute('font-weight', weight);
    if (anchor) t.setAttribute('text-anchor', anchor);
    t.textContent = s;
    return t;
  }

  function Timeline(dur, onFrame, onEnd) {
    this.dur = dur; this.t = 0; this.playing = false;
    this.raf = 0; this.last = 0;
    var self = this;
    this.frame = function (now) {
      if (!self.playing) return;
      var dt = (now - self.last) / 1000; self.last = now;
      self.t += Math.min(dt, 0.08);
      if (self.t >= self.dur) {
        self.t = self.dur; onFrame(self.t); self.playing = false;
        if (onEnd) onEnd();
        self.emit();
        return;
      }
      onFrame(self.t);
      self.raf = requestAnimationFrame(self.frame);
    };
    this.start = function () {
      if (self.playing || self.t >= self.dur) return;
      self.playing = true; self.last = performance.now();
      self.emit();
      self.raf = requestAnimationFrame(self.frame);
    };
    this.pause = function () {
      self.playing = false; cancelAnimationFrame(self.raf); self.emit();
    };
    this.toggle = function () { if (self.playing) self.pause(); else self.start(); };
    this.reset = function () {
      self.playing = false; cancelAnimationFrame(self.raf); self.t = 0;
      onFrame(0); self.emit();
    };
    this.emit = function () { if (self.onState) self.onState(self); };
  }

  function controls(host, data, state) {
    var bar = document.createElement('div');
    bar.className = 'scene-ctl';
    var play = document.createElement('button');
    play.type = 'button'; play.className = 'sbtn primary';
    var reset = document.createElement('button');
    reset.type = 'button'; reset.className = 'sbtn';
    reset.textContent = data.reset;
    bar.appendChild(play); bar.appendChild(reset);
    host.appendChild(bar);
    function paint() {
      play.textContent = state.timeline.playing ? data.pause : data.play;
    }
    play.addEventListener('click', function () { state.timeline.toggle(); paint(); });
    reset.addEventListener('click', function () { state.timeline.reset(); paint(); });
    state.timeline.onState = paint;
    paint();
    return bar;
  }

  /* ===================== Scene A — KV cache post-its ===================== */
  function buildKV(host, data) {
    var svg = el('svg', {
      viewBox: '0 0 800 340', role: 'img', 'aria-label': data.title,
      xmlns: NS, 'font-family': 'system-ui,-apple-system,Segoe UI,Noto Sans CJK SC,Noto Sans CJK JP,Noto Sans CJK KR,sans-serif'
    });
    var wrap = document.createElement('div');
    wrap.className = 'scene-scroll';
    host.insertBefore(wrap, host.firstChild);
    wrap.appendChild(svg);

    var COLS = 8, ROWS = 32, cw = 42, ch = 7.4, gx = 92, gy = 74;
    label(svg, gx, 44, data.tokens || '', 10.5, 'var(--ink-3)');
    for (var k = 0; k < COLS; k++) {
      label(svg, gx + k * cw + 16, 62, 't' + (k + 1), 10, 'var(--ink-3)', null, 'middle');
    }
    label(svg, gx - 10, gy + 10, 'L32', 9, 'var(--ink-3)', null, 'end');
    label(svg, gx - 10, gy + (ROWS - 1) * ch + 8, 'L1', 9, 'var(--ink-3)', null, 'end');

    var cells = [];
    for (var c = 0; c < COLS; c++) {
      cells.push([]);
      for (var r = 0; r < ROWS; r++) {
        var rect = el('rect', {
          x: gx + c * cw, y: gy + r * ch, width: cw - 8, height: 5.4, rx: 1.4,
          fill: 'var(--accent)', opacity: 0
        }, svg);
        cells[c].push(rect);
      }
    }
    var scan = el('rect', { x: gx - 3, y: gy - 3, width: cw - 2, height: ROWS * ch + 3, rx: 2, fill: 'var(--accent)', 'fill-opacity': 0.13, stroke: 'var(--accent)', 'stroke-width': 1.3, opacity: 0, 'stroke-dasharray': '3 3' }, svg);

    // right panel
    var px = 470;
    el('rect', { x: px, y: 60, width: 312, height: 96, rx: 8, fill: 'var(--paper-2)', stroke: 'var(--rule)', 'stroke-width': 1 }, svg);
    label(svg, px + 16, 84, data.sheets || '', 11, 'var(--ink-3)');
    var bigN = label(svg, px + 16, 128, '0', 34, 'var(--accent)', '700');
    var bigU = label(svg, px + 16, 148, '', 12, 'var(--ink-3)');

    el('rect', { x: px, y: 172, width: 312, height: 74, rx: 8, fill: 'var(--card)', stroke: 'var(--rule)', 'stroke-width': 1 }, svg);
    var status = label(svg, px + 16, 198, '', 11.5, 'var(--ink)', '700');
    var sub = el('foreignObject', { x: px + 16, y: 206, width: 286, height: 36 }, svg);
    var subDiv = document.createElement('div');
    subDiv.style.cssText = 'font-size:10.5px;line-height:1.4;color:var(--ink-3);font-family:system-ui,sans-serif';
    sub.appendChild(subDiv);

    var modeBox = { cache: true };
    var modeBtn = document.createElement('button');
    modeBtn.type = 'button'; modeBtn.className = 'sbtn';
    var bar0 = document.createElement('div');
    bar0.className = 'scene-ctl';
    bar0.appendChild(modeBtn);
    host.appendChild(bar0);

    var DUR = COLS * 1.0 + 1.4;
    function render(t) {
      var done = 0, scanning = -1, reread = 0;
      for (var c = 0; c < COLS; c++) {
        var t0 = c * 1.0;
        var filled = false;
        if (modeBox.cache) {
          for (var r = 0; r < ROWS; r++) {
            var on = t >= t0 + r * 0.018;
            cells[c][r].setAttribute('opacity', on ? 1 : 0);
            if (on) filled = true;
          }
          if (t >= t0 + (ROWS - 1) * 0.018) done++;
        } else {
          // re-read every earlier column first
          var scanStart = t0;
          var per = 0.13;
          for (var j = 0; j < c; j++) {
            if (t >= scanStart + j * per && t < scanStart + (j + 1) * per) { scanning = j; reread += j; }
            if (t >= scanStart + (j + 1) * per) reread += 1;
          }
          var fillAt = scanStart + c * per;
          for (var r2 = 0; r2 < ROWS; r2++) {
            var on2 = t >= fillAt + r2 * 0.015;
            cells[c][r2].setAttribute('opacity', on2 ? 1 : 0);
            if (on2) filled = true;
          }
          if (filled) done++;
        }
      }
      if (scanning >= 0) {
        scan.setAttribute('x', gx + scanning * cw - 3);
        scan.setAttribute('opacity', 1);
      } else {
        scan.setAttribute('opacity', 0);
      }
      bigN.textContent = String(done * 32);
      bigU.textContent = data.unit ? (' ' + data.unit + ' · ' + data.tokDone.replace('{n}', done)) : '';
      status.textContent = modeBox.cache ? data.cacheTitle : data.nocacheTitle;
      subDiv.textContent = modeBox.cache ? data.cacheHint : data.nocacheHint.replace('{n}', String(reread));
    }

    var tl = new Timeline(DUR, render);

    function paintMode() {
      modeBtn.textContent = modeBox.cache ? ('모드: ' + data.mode_cache) : ('모드: ' + data.mode_nocache);
      modeBtn.setAttribute('aria-pressed', modeBox.cache ? 'false' : 'true');
    }
    modeBtn.addEventListener('click', function () {
      modeBox.cache = !modeBox.cache;
      paintMode();
      tl.reset();
      if (!reduce) tl.start();
    });

    var ctl = controls(host, data, { timeline: tl });
    paintMode();
    var state = { timeline: tl };
    // keep buttons in sync with mode toggles
    tl.onState = function (self) {
      var p = ctl.querySelector('button.primary');
      if (p) p.textContent = self.playing ? data.pause : data.play;
    };
    if (reduce) {
      modeBox.cache = true; render(DUR);
      ctl.style.display = 'none'; bar0.style.display = 'none';
    } else {
      render(0);
      autoplayOnView(host, tl);
    }
  }

  /* ===================== Scene B — LastKV chunks ===================== */
  function buildLastKV(host, data) {
    var svg = el('svg', {
      viewBox: '0 0 800 420', role: 'img', 'aria-label': data.title,
      xmlns: NS, 'font-family': 'system-ui,-apple-system,Segoe UI,Noto Sans CJK SC,Noto Sans CJK JP,Noto Sans CJK KR,sans-serif'
    });
    var wrap = document.createElement('div');
    wrap.className = 'scene-scroll';
    host.insertBefore(wrap, host.firstChild);
    wrap.appendChild(svg);

    // chunk headers: old, recent, new
    var xs = [60, 250, 440], cwid = 160;
    for (var i = 0; i < 3; i++) {
      el('rect', { x: xs[i], y: 34, width: cwid, height: 40, rx: 7, fill: i === 0 ? 'var(--paper-2)' : 'var(--card)', stroke: 'var(--rule)', 'stroke-width': 1 }, svg);
      label(svg, xs[i] + 10, 52, data.chunks[i], 11, 'var(--ink)', '700');
      label(svg, xs[i] + 10, 67, i === 0 ? data.chunkOld : data.chunkRecent, 9.6, i === 0 ? 'var(--accent)' : 'var(--ink-3)');
    }

    // layer rows
    var ROWS = 32, rowH = 7.6, top = 96;
    label(svg, 20, top + 7, 'L32', 9, 'var(--ink-3)');
    label(svg, 20, top + (ROWS - 1) * rowH + 7, 'L1', 9, 'var(--ink-3)');

    var oldCells = [], recCells = [], newCells = [];
    for (var r = 0; r < ROWS; r++) {
      var y = top + r * rowH;
      oldCells.push(el('rect', { x: xs[0], y: y, width: cwid, height: 5.2, rx: 1.4, fill: 'var(--accent-2)', opacity: 1 }, svg));
      recCells.push(el('rect', { x: xs[1], y: y, width: cwid, height: 5.2, rx: 1.4, fill: 'var(--accent)', opacity: 0 }, svg));
      newCells.push(el('rect', { x: xs[2], y: y, width: cwid, height: 5.2, rx: 1.4, fill: 'var(--ink-3)', opacity: 0 }, svg));
    }
    // fan arcs: L32 of old chunk -> every row of the new column
    var arcs = [];
    for (var a = 0; a < ROWS; a++) {
      var ya = top + a * rowH + 2.6;
      var p = el('path', {
        d: 'M' + (xs[0] + cwid) + ',' + (top + 2.6) + ' C ' + (xs[2] - 15) + ',' + (top + 2.6) + ' ' + (xs[2] - 15) + ',' + ya + ' ' + xs[2] + ',' + ya,
        fill: 'none', stroke: 'var(--accent)', 'stroke-width': 0.8, opacity: 0.4, pathLength: 1,
        'stroke-dasharray': 1, 'stroke-dashoffset': 1
      }, svg);
      arcs.push(p);
    }

    // memory gauge panel
    var px = 630;
    el('rect', { x: px, y: 34, width: 152, height: 96, rx: 8, fill: 'var(--paper-2)', stroke: 'var(--rule)', 'stroke-width': 1 }, svg);
    label(svg, px + 12, 54, data.memory, 9.8, 'var(--ink-3)');
    var memN = label(svg, px + 12, 84, '36.00', 24, 'var(--accent)', '700');
    label(svg, px + 116, 84, 'GiB', 11, 'var(--ink-3)');
    var pctL = label(svg, px + 12, 104, '', 10.5, 'var(--ink-3)');

    // status line
    var st1 = label(svg, 20, 386, data.stateRecent, 11.5, 'var(--ink)', '700');
    var st2 = label(svg, 20, 404, data.sub, 10.5, 'var(--ink-3)');

    var DUR = 8.4;
    function render(t) {
      // recent chunk fills 0..1.6
      for (var r = 0; r < ROWS; r++) {
        recCells[r].setAttribute('opacity', t >= 0.15 + r * 0.045 ? 1 : 0);
        // old chunk rows 1..31 fade out at 2.4..3.6 (index 0 is L32 kept)
        var keep = (r === 0);
        var fade = keep ? 1 : Math.max(0.1, 1 - Math.max(0, Math.min(1, (t - 2.4) / 1.0)));
        oldCells[r].setAttribute('opacity', fade);
        oldCells[r].setAttribute('fill', keep && t >= 2.4 ? 'var(--accent)' : 'var(--accent-2)');
      }
      // new column fills at 5.0..6.6
      for (var n = 0; n < ROWS; n++) {
        newCells[n].setAttribute('opacity', t >= 4.9 + n * 0.05 ? 1 : 0);
      }
      // arcs draw 3.4..5.6
      var ap = Math.max(0, Math.min(1, (t - 3.4) / 2.0));
      for (var k = 0; k < ROWS; k++) arcs[k].setAttribute('stroke-dashoffset', (1 - ap).toFixed(3));
      // memory counter 36 -> 3.75 over 4.4..6.2
      var mp = Math.max(0, Math.min(1, (t - 4.4) / 1.8));
      var val = 36 - (36 - 3.75) * mp;
      memN.textContent = val.toFixed(2);
      pctL.textContent = mp >= 1 ? data.savedLabel : (mp > 0 ? ('−' + (mp * 89.6).toFixed(1) + '%') : '');
      if (t >= 2.4) {
        st1.textContent = data.stateOld;
        st1.setAttribute('fill', 'var(--accent)');
      } else {
        st1.textContent = data.stateRecent;
        st1.setAttribute('fill', 'var(--ink)');
      }
    }

    var tl = new Timeline(DUR, render);
    var ctl = controls(host, data, { timeline: tl });
    if (reduce) {
      render(DUR); ctl.style.display = 'none';
    } else {
      render(0);
      autoplayOnView(host, tl);
    }
  }

  /* ===================== Scene C — 100-cell error grid ===================== */
  function buildCells(host, data) {
    var svg = el('svg', {
      viewBox: '0 0 800 300', role: 'img', 'aria-label': data.title,
      xmlns: NS, 'font-family': 'system-ui,-apple-system,Segoe UI,Noto Sans CJK SC,Noto Sans CJK JP,Noto Sans CJK KR,sans-serif'
    });
    var wrap = document.createElement('div');
    wrap.className = 'scene-scroll';
    host.insertBefore(wrap, host.firstChild);
    wrap.appendChild(svg);

    var CELL = 20, GAP = 6, x0 = 30, y0 = 24;
    var cells = [];
    for (var i = 0; i < 100; i++) {
      var r = Math.floor(i / 10), c = i % 10;
      cells.push(el('rect', {
        x: x0 + c * (CELL + GAP), y: y0 + r * (CELL + GAP), width: CELL, height: CELL,
        rx: 3, fill: 'var(--paper-2)', stroke: 'var(--rule)', 'stroke-width': 1
      }, svg));
    }
    var px = 320;
    var cnt = label(svg, px, 120, '', 30, 'var(--accent)', '700');
    var sub = label(svg, px, 152, '', 12, 'var(--ink-3)');

    var model = 0;
    var btnRow = document.createElement('div');
    btnRow.className = 'scene-ctl';
    var mbtns = data.models.map(function (m, i) {
      var b = document.createElement('button');
      b.type = 'button'; b.className = 'sbtn' + (i === 0 ? ' primary' : '');
      b.textContent = m.name;
      b.addEventListener('click', function () {
        model = i;
        mbtns.forEach(function (x, j) { x.className = 'sbtn' + (j === i ? ' primary' : ''); });
        tl.reset(); tl.start();
      });
      btnRow.appendChild(b);
      return b;
    });
    host.appendChild(btnRow);

    var DUR = 2.0;
    function render(t) {
      var m = data.models[model];
      var n = 0;
      for (var i = 0; i < 100; i++) {
        var wrong = i < m.err && t >= 0.15 + i * 0.055;
        if (wrong) n++;
        cells[i].setAttribute('fill', wrong ? 'var(--accent-2)' : 'var(--paper-2)');
        cells[i].setAttribute('opacity', i < m.err ? 1 : 0.55);
      }
      cnt.textContent = data.counter.replace('{n}', String(n));
      sub.textContent = m.pct + ' · ' + m.name;
    }
    var tl = new Timeline(DUR, render);
    tl.start = tl.start; // keep binding order explicit
    controls(host, data, { timeline: tl });
    if (reduce) {
      render(DUR);
      Array.prototype.forEach.call(host.querySelectorAll('.scene-ctl'), function (c) { c.style.display = 'none'; });
    } else {
      var orig = tl.start;
      tl.start = function () { orig.call(tl); };
      render(0);
      autoplayOnView(host, tl);
    }
  }

  function autoplayOnView(host, tl) {
    if (!('IntersectionObserver' in window)) { tl.start(); return; }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { tl.start(); io.unobserve(e.target); }
      });
    }, { threshold: 0.35 });
    io.observe(host);
  }

  /* ===================== boot ===================== */
  var hosts = document.querySelectorAll('.scene');
  Array.prototype.forEach.call(hosts, function (host) {
    var raw = host.querySelector('script[type="application/json"]');
    if (!raw) return;
    var data;
    try { data = JSON.parse(raw.textContent); } catch (e) { return; }
    // build first, then put the head on top
    var kind = host.getAttribute('data-scene');
    if (kind === 'kv') buildKV(host, data);
    else if (kind === 'lastkv') buildLastKV(host, data);
    else if (kind === 'cells') buildCells(host, data);
    var head = document.createElement('div');
    head.className = 'scene-head';
    var kick = document.createElement('span');
    kick.className = 'scene-kicker'; kick.textContent = data.kicker;
    var h3 = document.createElement('h3');
    h3.textContent = data.title;
    var p = document.createElement('p');
    p.className = 'scene-sub'; p.textContent = data.sub;
    head.appendChild(kick); head.appendChild(h3); head.appendChild(p);
    host.insertBefore(head, host.firstChild);
  });
})();
