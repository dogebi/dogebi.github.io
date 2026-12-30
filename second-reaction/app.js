/* TOC highlight + transcript renderer for the Agent memory teardown. */
(function () {
  var links = Array.prototype.slice.call(document.querySelectorAll('aside.toc a'));
  var secs = links.map(function (a) { return document.querySelector(a.getAttribute('href')); }).filter(Boolean);
  if ('IntersectionObserver' in window && secs.length) {
    var obs = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) {
          links.forEach(function (a) { a.classList.toggle('on', a.getAttribute('href') === '#' + e.target.id); });
        }
      });
    }, { rootMargin: '-15% 0px -70% 0px' });
    secs.forEach(function (s) { obs.observe(s); });
  }
  var body = document.getElementById('scriptBody');
  if (body && window.TRANSCRIPT) {
    body.innerHTML = window.TRANSCRIPT.map(function (p) { return '<p>' + p + '</p>'; }).join('');
  }
})();
