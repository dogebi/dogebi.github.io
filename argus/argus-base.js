(function () {
  var B = "/argus";
  function fu(v) {
    if (typeof v !== "string" || v.charAt(0) !== "/" || v.charAt(1) === "/" || v === B || v.indexOf(B + "/") === 0 || v.indexOf(B + "#") === 0 || v.indexOf(B + "?") === 0) return v;
    return B + v;
  }
  function fs(v) {
    return v.split(",").map(function (p) {
      var t = p.trim().split(/\s+/);
      if (t[0]) t[0] = fu(t[0]);
      return t.join(" ");
    }).join(", ");
  }
  var A = ["href", "src", "poster", "action"];
  function fe(el) {
    if (!el || el.nodeType !== 1 || !el.getAttribute) return;
    for (var i = 0; i < A.length; i++) {
      var n = A[i];
      if (el.hasAttribute(n)) {
        var v = el.getAttribute(n), nv = fu(v);
        if (nv !== v) el.setAttribute(n, nv);
      }
    }
    var s = el.getAttribute("srcset");
    if (s) {
      var ns = fs(s);
      if (ns !== s) el.setAttribute("srcset", ns);
    }
    var m = el.getAttribute("imagesrcset");
    if (m) {
      var nm = fs(m);
      if (nm !== m) el.setAttribute("imagesrcset", nm);
    }
  }
  function sc(node) {
    if (!node) return;
    var root = node.nodeType === 9 ? node.documentElement : node;
    if (!root) return;
    if (root.nodeType === 1) {
      fe(root);
      var list = root.querySelectorAll ? root.querySelectorAll("[href],[src],[srcset],[imagesrcset],[poster]") : [];
      for (var i = 0; i < list.length; i++) fe(list[i]);
    } else if (root.nodeType === 11 || root.nodeType === 9) {
      for (var j = 0; j < root.childNodes.length; j++) sc(root.childNodes[j]);
    }
  }
  sc(document);
  var mo = new MutationObserver(function (ms) {
    for (var i = 0; i < ms.length; i++) {
      var m = ms[i];
      if (m.type === "attributes") fe(m.target);
      else {
        for (var j = 0; j < m.addedNodes.length; j++) sc(m.addedNodes[j]);
      }
    }
  });
  mo.observe(document.documentElement, { subtree: true, childList: true, attributes: true, attributeFilter: A.concat(["srcset", "imagesrcset"]) });
  document.addEventListener("DOMContentLoaded", function () { sc(document); });
  window.addEventListener("load", function () { sc(document); });
  var n = 0, t = setInterval(function () { sc(document); if (++n > 24) clearInterval(t); }, 400);
  document.addEventListener("click", function (ev) {
    if (ev.defaultPrevented || ev.button !== 0 || ev.metaKey || ev.ctrlKey || ev.shiftKey || ev.altKey) return;
    var t0 = ev.target;
    var a0 = t0 && t0.closest ? t0.closest("a[hreflang]") : null;
    if (!a0) return;
    // The language switch rewrites href to an unprefixed localized path on click; keep the page
    // handlers running but navigate to the mirrored path ourselves.
    ev.preventDefault();
    var target = a0;
    setTimeout(function () {
      var h = target.getAttribute("href");
      if (!h) return;
      var nh = fu(h);
      if (nh !== h) target.setAttribute("href", nh);
      location.assign(nh);
    }, 0);
  }, true);
  document.addEventListener("click", function (ev) {
    var t = ev.target;
    var a = t && t.closest ? t.closest("a[href]") : null;
    if (!a) return;
    var v = a.getAttribute("href");
    if (!v) return;
    var nv = fu(v);
    if (nv !== v) a.setAttribute("href", nv);
  }, false);
  var of = window.fetch;
  if (of) {
    window.fetch = function (u, o) {
      try {
        if (typeof u === "string") {
          var q = u;
          if (q.charAt(0) === "/" && q.charAt(1) !== "/" && ["/assets/", "/docs-search/", "/benchmarks/"].some(function (p) { return q.indexOf(p) === 0; })) u = B + q;
        } else if (u && u.url) {
          var url = new URL(u.url, location.href);
          var h = url.pathname;
          if (h.indexOf("/assets/") === 0 || h.indexOf("/docs-search/") === 0 || h.indexOf("/benchmarks/") === 0) {
            url.pathname = B + h;
            u = new Request(url, u);
          }
        }
      } catch (e) {}
      return of.apply(this, arguments);
    };
  }
})();
