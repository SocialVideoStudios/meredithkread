(function () {
  // Mobile menu
  var btn = document.querySelector('.menu-btn'), nav = document.getElementById('nav');
  if (btn && nav) {
    btn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      btn.textContent = open ? 'Close' : 'Menu';
    });
  }

  // Testimonials: one at a time, moved by the visitor
  var t = document.querySelector('.testimonials');
  if (t) {
    var slides = t.querySelectorAll('.t-slide'), count = t.querySelector('.t-count'), i = 0;
    function show(n) {
      i = (n + slides.length) % slides.length;
      slides.forEach(function (s, k) { s.hidden = k !== i; });
      count.textContent = (i + 1) + ' of ' + slides.length;
    }
    t.querySelector('.t-prev').addEventListener('click', function () { show(i - 1); });
    t.querySelector('.t-next').addEventListener('click', function () { show(i + 1); });
  }

  // The Website Company identity: greet returning visitors
  function onTWC(fn) {
    if (window.TWC && TWC.onReady) TWC.onReady(fn);
    else window.addEventListener('twc:ready', function () { fn(); });
  }
  onTWC(function () {
    var w = document.querySelector('.welcome');
    if (!w || !window.TWC || !TWC.isReturning) return;
    var first = TWC.identity && TWC.identity.name ? String(TWC.identity.name).split(' ')[0] : '';
    var seenDwell = TWC.hasVisited && TWC.hasVisited('/dwell-gathering.html');
    w.textContent = 'Welcome back' + (first ? ', ' + first : '') + '. ' +
      (seenDwell ? 'Dwell Gathering is Saturday, March 6.' : 'Have you seen Dwell Gathering 2027?');
    w.classList.add('show');
  });

  // Contact form: remember who wrote, then open their email app
  document.querySelectorAll('form[data-mkr-form]').forEach(function (f) {
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var trap = f.querySelector('.hp input');
      if (trap && trap.value) return;
      var d = new FormData(f), email = (d.get('email') || '').trim(), name = (d.get('name') || '').trim();
      try { if (window.TWC && TWC.identify && email) TWC.identify(email, name); } catch (err) {}
      var labels = { name: 'Name', email: 'Email', organization: 'Church or organization', event: 'Event and date', message: 'Message' };
      var lines = [];
      d.forEach(function (v, k) { if (labels[k] && v) lines.push(labels[k] + ': ' + v); });
      var subj = (f.getAttribute('data-subject') || 'Website message') + (name ? ' from ' + name : '');
      window.location.href = 'mailto:meredith.k.read@gmail.com?subject=' + encodeURIComponent(subj) + '&body=' + encodeURIComponent(lines.join('\n'));
      var ok = f.querySelector('.sent'); if (ok) ok.hidden = false;
    });
  });
})();
