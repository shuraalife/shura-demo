/* Shura: anyone arriving from outside the site starts on the Home page, at the top.
 * Staff, sign-in and account pages are left alone so their direct links keep working. */
(function () {
  try {
    var page = (location.pathname.split('/').pop() || 'index.html').toLowerCase();
    var keep = ['index.html', 'sign-in.html', 'staff-sign-in.html', 'admin.html', 'admin-team.html', 'therapist-portal.html', 'my-space.html'];
    var ref = document.referrer || '';
    var internal = ref && ref.indexOf(location.origin + location.pathname.replace(/[^/]*$/, '')) === 0;
    var seen = sessionStorage.getItem('shura.entered') === '1';
    sessionStorage.setItem('shura.entered', '1');
    if (!internal && !seen && keep.indexOf(page) === -1) { location.replace('index.html'); return; }
    if (page === 'index.html' && !internal && !location.hash) {
      if ('scrollRestoration' in history) history.scrollRestoration = 'manual';
      window.scrollTo(0, 0);
    }
  } catch (e) {}
})();
