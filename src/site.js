(function () {
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!reduce) document.documentElement.classList.add('js');

  // Immersive scroll: portrait drift, photo parallax, word-by-word statement
  if (!reduce) {
    var drifts = [].slice.call(document.querySelectorAll('[data-drift]'));
    var pars = [].slice.call(document.querySelectorAll('[data-parallax]'));
    var reveals = [].slice.call(document.querySelectorAll('[data-reveal]'));
    reveals.forEach(function (el) {
      el.innerHTML = el.textContent.split(/(\s+)/).map(function (w) {
        return /^\s+$/.test(w) ? w : '<span class="w">' + w + '</span>';
      }).join('');
    });
    // portrait settles into the arch on load
    drifts.forEach(function (el) {
      el.style.setProperty('--settle', '1.08');
      requestAnimationFrame(function () { requestAnimationFrame(function () { el.style.setProperty('--settle', '1'); }); });
      setTimeout(function () { el.classList.add('ready'); }, 1700);
    });
    var ticking = false;
    function frame() {
      ticking = false;
      var vh = window.innerHeight;
      drifts.forEach(function (el) {
        var r = el.getBoundingClientRect();
        if (r.bottom < 0 || r.top > vh) return;
        el.style.setProperty('--drift', (-Math.min(window.scrollY, vh) * 0.08) + 'px');
      });
      pars.forEach(function (el) {
        var r = el.getBoundingClientRect();
        if (r.bottom < 0 || r.top > vh) return;
        var p = (r.top + r.height / 2 - vh / 2) / (vh / 2 + r.height / 2); // -1..1
        el.style.setProperty('--par', (-10 - p * 8) + '%');
      });
      reveals.forEach(function (el) {
        var r = el.getBoundingClientRect(), words = el.querySelectorAll('.w');
        var prog = Math.max(0, Math.min(1, (vh * 0.85 - r.top) / (r.height + vh * 0.35)));
        var lit = prog * words.length * 1.15;
        words.forEach(function (w, k) { w.style.setProperty('--o', Math.max(0.22, Math.min(1, lit - k + 1)).toFixed(2)); });
      });
    }
    function onScroll() { if (!ticking) { ticking = true; requestAnimationFrame(frame); } }
    window.addEventListener('scroll', onScroll, { passive: true });
    window.addEventListener('resize', onScroll);
    frame();
  }

  // Mobile menu
  var btn = document.querySelector('.menu-btn'), nav = document.getElementById('nav');
  if (btn && nav) {
    btn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      btn.textContent = open ? 'Close' : 'Menu';
    });
  }

  // Booking pop-up: every "Book Meredith" link opens the form in place
  var book = document.getElementById('book');
  if (book && typeof book.showModal === 'function') {
    var opener = null;
    document.querySelectorAll('[data-book]').forEach(function (a) {
      a.addEventListener('click', function (e) {
        e.preventDefault();
        opener = a;
        if (nav && nav.classList.contains('open')) btn.click();
        book.showModal();
        document.body.classList.add('book-open');
        var first = book.querySelector('input[name=name]');
        if (first) first.focus();
      });
    });
    book.querySelector('.book-close').addEventListener('click', function () { book.close(); });
    book.addEventListener('click', function (e) { if (e.target === book) book.close(); }); // backdrop
    book.addEventListener('close', function () {
      document.body.classList.remove('book-open');
      if (opener) opener.focus();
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
