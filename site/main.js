(function () {
  var root = document.documentElement;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ----- theme toggle (dark by default, choice remembered) -----
  var toggle = document.querySelector('.theme-toggle');
  function syncToggleLabel() {
    if (toggle) toggle.setAttribute('aria-label', root.classList.contains('light') ? 'Switch to dark mode' : 'Switch to light mode');
  }
  syncToggleLabel();
  if (toggle) toggle.addEventListener('click', function () {
    var light = root.classList.toggle('light');
    try { localStorage.setItem('theme', light ? 'light' : 'dark'); } catch (e) {}
    syncToggleLabel();
  });

  // ----- mobile menu -----
  var menuBtn = document.querySelector('.menu-btn');
  var menu = document.querySelector('.mobile-menu');
  if (menuBtn && menu) menuBtn.addEventListener('click', function () {
    var open = menu.classList.toggle('open');
    menuBtn.setAttribute('aria-expanded', String(open));
  });

  // ----- typing name on the home page (85ms per character, like the original) -----
  document.querySelectorAll('[data-type]').forEach(function (el) {
    var text = el.getAttribute('data-type');
    var out = el.querySelector('.typed');
    if (reduce) { out.textContent = text; return; }
    var start = performance.now();
    (function step(t) {
      var n = Math.min(text.length, Math.floor((t - start) / 85));
      out.textContent = text.slice(0, n);
      if (n < text.length) requestAnimationFrame(step);
    })(start);
  });

  // ----- filter buttons (projects by category, blog by tag) -----
  document.querySelectorAll('[data-filter-group]').forEach(function (group) {
    var items = document.querySelectorAll(group.getAttribute('data-filter-group'));
    group.addEventListener('click', function (e) {
      var btn = e.target.closest('button[data-filter]');
      if (!btn) return;
      var value = btn.getAttribute('data-filter');
      group.querySelectorAll('button').forEach(function (b) { b.setAttribute('aria-pressed', String(b === btn)); });
      items.forEach(function (item) {
        var keys = (item.getAttribute('data-keys') || '').split('|');
        item.hidden = !(value === 'all' || keys.indexOf(value) !== -1);
      });
    });
  });

  // ----- blog post: typed command, frontmatter reveal, line numbers, reading progress -----
  var post = document.querySelector('.post');
  if (post) {
    var cmdEl = post.querySelector('.post-cmd span');
    var cmd = post.querySelector('.post-cmd').getAttribute('aria-label');
    var lines = post.querySelectorAll('.fm-line');
    var body = post.querySelector('.post-body-wrap');
    var prose = post.querySelector('.prose-post');
    var gutter = post.querySelector('.gutter');

    var revealRest = function () {
      var i = 0;
      (function next() {
        if (i < lines.length) { lines[i++].classList.remove('pending'); setTimeout(next, reduce ? 0 : 140); }
        else { body.classList.remove('pending'); body.classList.add('visible'); }
      })();
    };
    if (reduce) { cmdEl.textContent = cmd; revealRest(); }
    else {
      var c = 0;
      (function typeCmd() {
        cmdEl.textContent = cmd.slice(0, ++c);
        if (c < cmd.length) setTimeout(typeCmd, 22); else setTimeout(revealRest, 150);
      })();
    }

    var lineHeight = 30.6;
    var drawGutter = function () {
      var count = Math.max(1, Math.ceil(prose.offsetHeight / lineHeight));
      var html = '';
      for (var n = 1; n <= count; n++) html += '<div>' + n + '</div>';
      gutter.innerHTML = html;
    };
    drawGutter();
    window.addEventListener('resize', drawGutter);

    var pct = post.querySelector('.read-pct');
    var updatePct = function () {
      var rect = prose.getBoundingClientRect();
      var total = prose.offsetHeight - window.innerHeight * 0.5;
      var seen = -rect.top + window.innerHeight * 0.5;
      var empty = !prose.textContent.trim();
      var p = empty ? 0 : total <= 0 ? (rect.top < window.innerHeight ? 100 : 0) :Math.round(Math.min(1, Math.max(0, seen / total)) * 100);
      pct.textContent = p + '% read';
    };
    updatePct();
    window.addEventListener('scroll', updatePct, { passive: true });
    window.addEventListener('resize', updatePct);
  }
})();
