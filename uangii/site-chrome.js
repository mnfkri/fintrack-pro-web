(function () {
  var en = document.documentElement.lang === 'en';
  // Pindah bahasa tetap di bagian halaman yang sama.
  document.querySelectorAll('.sc-lang a').forEach(function (a) {
    a.addEventListener('click', function () { a.hash = location.hash; });
  });
  var btn = document.getElementById('scMenu'), nav = document.getElementById('scNav');
  if (!btn || !nav) return;
  function set(open) {
    nav.hidden = !open;
    btn.setAttribute('aria-expanded', String(open));
    btn.setAttribute('aria-label', open ? (en ? 'Close menu' : 'Tutup menu') : (en ? 'Open menu' : 'Buka menu'));
  }
  btn.addEventListener('click', function () { set(nav.hidden); });
  nav.addEventListener('click', function (e) { if (e.target.tagName === 'A') set(false); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !nav.hidden) { set(false); btn.focus(); } });
})();
