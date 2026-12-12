/* Shura: content eases in as it scrolls into view, in both directions.
 * Uses the Web Animations API (not classes) because the page renderer rewrites attributes. */
(function () {
  if (!('IntersectionObserver' in window) || !Element.prototype.animate) return;
  if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var SKIP = 'header,footer .ft-bottom,.ubar,.demo-bar,.nhero,.pbanner,.jflow,.ftiles,.bq,dialog,[role=dialog],[aria-modal]';
  var seen = new WeakSet(), hold = new WeakMap(), state = new WeakMap();
  var DIST = 34, EASE = 'cubic-bezier(.2,0,0,1)';
  function fixed(el) { for (var n = el; n && n !== document.body; n = n.parentElement) { var p = getComputedStyle(n).position; if (p === 'fixed' || p === 'sticky') return true; } return false; }
  function targets() {
    var root = document.getElementById('dc-root') || document.body, out = [];
    var secs = root.querySelectorAll('main section, main > div, section, footer');
    secs.forEach(function (sec) {
      if (sec.closest(SKIP) && !sec.matches('footer')) return;
      var box = sec.querySelector(':scope > .wrap, :scope > div') || sec;
      Array.prototype.forEach.call(box.children, function (ch) {
        if (ch.closest(SKIP) || ch.matches('sc-for,sc-if,script,style')) return;
        var kids = Array.prototype.filter.call(ch.children, function (k) { return k.offsetHeight > 40; });
        var cs = getComputedStyle(ch);
        if (kids.length >= 3 && (cs.display.indexOf('grid') > -1 || cs.display.indexOf('flex') > -1) && !ch.matches('p,h1,h2,h3,ul.checks')) kids.forEach(function (k, i) { out.push([k, i]); });
        else if (ch.offsetHeight > 0) out.push([ch, 0]);
      });
    });
    return out;
  }
  function hide(el, fromTop) {
    var a = hold.get(el); if (a) a.cancel();
    var y = (fromTop ? -1 : 1) * DIST;
    a = el.animate([{ opacity: 0, transform: 'translateY(' + y + 'px)' }, { opacity: 0, transform: 'translateY(' + y + 'px)' }], { duration: 1, fill: 'forwards' });
    hold.set(el, a); state.set(el, 0);
  }
  function show(el, fromTop, i) {
    var a = hold.get(el); if (a) { a.cancel(); hold.delete(el); }
    if (state.get(el) === 1) return;
    state.set(el, 1);
    var y = (fromTop ? -1 : 1) * DIST;
    el.animate([{ opacity: 0, transform: 'translateY(' + y + 'px)' }, { opacity: 1, transform: 'none' }], { duration: 700, delay: Math.min(i, 6) * 90, easing: EASE, fill: 'backwards' });
  }
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      var el = e.target, i = el.__rvI || 0, above = e.boundingClientRect.top < (e.rootBounds ? e.rootBounds.top : 0);
      if (e.isIntersecting) show(el, above, i);
      else if (state.get(el) === 1) hide(el, above);
    });
  }, { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
  function scan() {
    targets().forEach(function (p) {
      var el = p[0]; if (seen.has(el) || fixed(el)) return;
      seen.add(el); el.__rvI = p[1];
      var r = el.getBoundingClientRect();
      if (r.top < innerHeight && r.bottom > 0) state.set(el, 1); else hide(el, r.bottom <= 0);
      io.observe(el);
    });
  }
  var t; function later() { clearTimeout(t); t = setTimeout(scan, 120); }
  function start() {
    scan();
    var root = document.getElementById('dc-root');
    if (root && window.MutationObserver) new MutationObserver(later).observe(root, { childList: true, subtree: true });
  }
  if (document.readyState === 'complete') setTimeout(start, 60); else addEventListener('load', function () { setTimeout(start, 60); });
})();
