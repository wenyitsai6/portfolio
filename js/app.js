/* Wenyi Tsai — shared behaviour */
(function () {
  'use strict';
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ── theme (persisted) ─────────────────────────────────── */
  var root = document.documentElement;
  try {
    var saved = localStorage.getItem('wt-theme');
    if (saved) root.dataset.theme = saved;
  } catch (e) {}
  function setTheme(t) {
    root.dataset.theme = t;
    try { localStorage.setItem('wt-theme', t); } catch (err) {}
    syncTog();
  }
  function syncTog() {
    var d = root.dataset.theme === 'dark';
    document.querySelectorAll('.tog').forEach(function (b) { b.setAttribute('aria-checked', d); });
  }
  syncTog();

  /* switch: tap toggles; drag/swipe the knob and it snaps to the nearer side */
  document.querySelectorAll('.tog').forEach(function (t) {
    var sx = null, base = 0, x = 0, moved = false, travel = 30;
    t.addEventListener('pointerdown', function (e) {
      sx = e.clientX; moved = false;
      base = root.dataset.theme === 'dark' ? travel : 0; x = base;
      t.setPointerCapture(e.pointerId);
    });
    t.addEventListener('pointermove', function (e) {
      if (sx === null) return;
      var dx = e.clientX - sx;
      if (!moved && Math.abs(dx) < 4) return;
      moved = true; t.classList.add('dragging');
      x = Math.max(0, Math.min(travel, base + dx));
      t.style.setProperty('--drag', x + 'px');
    });
    function end() {
      if (sx === null) return;
      sx = null; t.classList.remove('dragging');
      if (moved) setTheme(x > travel / 2 ? 'dark' : 'light');
    }
    t.addEventListener('pointerup', end);
    t.addEventListener('pointercancel', end);
    t.addEventListener('click', function () {
      if (moved) { moved = false; return; }   /* the drag already decided */
      setTheme(root.dataset.theme === 'dark' ? 'light' : 'dark');
    });
    t.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight') { e.preventDefault(); setTheme('dark'); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); setTheme('light'); }
    });
  });

  /* ── mobile nav ────────────────────────────────────────── */
  document.addEventListener('click', function (e) {
    var b = e.target.closest('.burger');
    if (b) {
      var links = document.querySelector('.nlinks');
      if (links) links.classList.toggle('open');
      return;
    }
    if (!e.target.closest('.nlinks')) {
      var l = document.querySelector('.nlinks.open');
      if (l) l.classList.remove('open');
    }
  });

  /* ── custom WT cursor ──────────────────────────────────── */
  var cur = document.getElementById('cur');
  if (cur && matchMedia('(pointer:fine)').matches) {
    var tx = -99, ty = -99, cx = -99, cy = -99;
    addEventListener('pointermove', function (e) { tx = e.clientX; ty = e.clientY; });
    (function loop() {
      var k = reduce ? 1 : 0.18;
      cx += (tx - cx) * k; cy += (ty - cy) * k;
      cur.style.left = cx + 'px'; cur.style.top = cy + 'px';
      requestAnimationFrame(loop);
    })();
    document.addEventListener('pointerover', function (e) {
      if (e.target.closest('a,button,.shelf')) cur.classList.add('big');
    });
    document.addEventListener('pointerout', function (e) {
      if (e.target.closest('a,button,.shelf')) cur.classList.remove('big');
    });
  }

  /* ── role rotator — cycles once, then settles on the title ─ */
  var roles = document.querySelectorAll('#roles i');
  if (roles.length) {
    var last = roles.length - 1;
    if (reduce) {
      roles.forEach(function (r, k) { r.classList.toggle('on', k === last); });
    } else {
      var i = 0;
      var tick = setInterval(function () {
        roles[i].classList.remove('on');
        i += 1;
        roles[i].classList.add('on');
        if (i === last) clearInterval(tick);   // land on the title and stay
      }, 1500);
    }
  }

  /* ── seamless ticker ───────────────────────────────────── */
  var tk = document.querySelector('.tk-track');
  if (tk) tk.innerHTML += tk.innerHTML;

  /* ── folder reveal ────────────────────────────────────── */
  var folder = document.querySelector('.folder');
  if (folder) {
    var busy = false;
    var toggle = function () {
      if (busy) return;
      busy = true;
      var opening = !folder.classList.contains('open');
      if (opening) {
        folder.classList.remove('closing');
        folder.classList.add('open');
      } else {
        folder.classList.remove('open');
        folder.classList.add('closing');
      }
      folder.setAttribute('aria-expanded', opening ? 'true' : 'false');
      var doc = folder.querySelector('.folder-doc');
      var done = function () {
        folder.classList.remove('closing');
        busy = false;
        doc.removeEventListener('animationend', done);
      };
      doc.addEventListener('animationend', done);
      setTimeout(done, 1200); // safety net if the animation never fires
    };
    folder.addEventListener('click', toggle);
    folder.addEventListener('keydown', function (e) {
      if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); toggle(); }
    });
  }

  /* ── pause the hero video when off-screen / reduced motion ─ */
  var hv = document.querySelector('.hero-bg video');
  if (hv) {
    if (reduce) { hv.pause(); hv.removeAttribute('autoplay'); }
    else if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (es) {
        es.forEach(function (e) { e.isIntersecting ? hv.play().catch(function(){}) : hv.pause(); });
      }, { threshold: .01 }).observe(hv);
    }
  }

  /* ── lazy project previews (rachelchen.tech pattern) ───── */
  document.querySelectorAll('video.preview').forEach(function (v) {
    var card = v.closest('.proj');
    if (!card) return;
    var load = function () {
      if (v.dataset.loaded) return;
      v.dataset.loaded = '1';
      v.src = v.dataset.src;
      v.addEventListener('loadeddata', function () { v.dataset.ready = '1'; }, { once: true });
    };
    // warm it as soon as the card is near the viewport, play only on hover
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (es, obs) {
        es.forEach(function (e) { if (e.isIntersecting) { load(); obs.disconnect(); } });
      }, { rootMargin: '300px' }).observe(card);
    } else { load(); }
    if (v.classList.contains('film')) {      /* a cover film: plays while the card is in view */
      if (reduce || !('IntersectionObserver' in window)) return;
      /* data-cut: play the film up to here, then hand off to the animated reel of the
         actual work (.reel), then start over */
      var cut = parseFloat(v.dataset.cut || '0'), cover = v.closest('.pcover'), inView = false, rt = null;
      function restart() { cover.classList.remove('reel-on'); v.currentTime = 0; if (inView) v.play().catch(function () {}); }
      if (cut) v.addEventListener('timeupdate', function () {
        if (v.currentTime < cut || cover.classList.contains('reel-on')) return;
        cover.classList.add('reel-on');
        setTimeout(function () { v.pause(); }, 700);          /* after the fade */
        clearTimeout(rt); rt = setTimeout(restart, 7600);
      });
      new IntersectionObserver(function (es) {
        es.forEach(function (e) {
          inView = e.isIntersecting;
          if (inView) { load(); if (!cover.classList.contains('reel-on')) v.play().catch(function () {}); }
          else v.pause();
        });
      }, { threshold: 0.25 }).observe(card);
      return;
    }
    var zone = v.closest('.pcover') || card;   /* the film plays while hovering the cover itself */
    zone.addEventListener('pointerenter', function () {
      load();
      if (!reduce) v.play().catch(function () {});
    });
    zone.addEventListener('pointerleave', function () { v.pause(); });   /* resume from here next hover */
  });

  /* ── scroll reveal ─────────────────────────────────────── */
  var rv = document.querySelectorAll('.rv');
  if (rv.length) {
    if (reduce || !('IntersectionObserver' in window)) {
      rv.forEach(function (el) { el.classList.add('in'); });
    } else {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) {
          if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
        });
      }, { rootMargin: '0px 0px -8% 0px', threshold: .08 });
      rv.forEach(function (el) { io.observe(el); });
    }
  }

  /* ── mark current nav item ─────────────────────────────── */
  var here = location.pathname.split('/').pop() || 'index.html';
  document.querySelectorAll('.nlinks a').forEach(function (a) {
    var href = a.getAttribute('href') || '';
    if (href === here || (here.indexOf('work') === 0 && href === 'work.html')) {
      a.setAttribute('aria-current', 'page');
    }
  });
})();

/* ── case study contents: built from the page's own section headings ─────
   Sidebar on wide screens, a sticky strip of chips on narrow ones. The key-number
   row (.figs) becomes "Highlights"; a long heading can carry a shorter data-toc label.
   Call-to-action blocks (.contact) are left out. */
(function () {
  var body = document.querySelector('.cs-body');
  if (!body) return;
  var marks = [], figs = body.querySelector('.figs');
  var introduced = figs && figs.previousElementSibling && figs.previousElementSibling.tagName === 'H2';
  if (figs && !introduced) marks.push({ el: figs, label: 'Highlights', id: 'highlights' });
  body.querySelectorAll('h2').forEach(function (h) {
    if (h.closest('.contact') || h.hasAttribute('data-toc-skip')) return;
    var label = h.getAttribute('data-toc') || h.textContent.trim();
    var id = label.toLowerCase().replace(/['’]/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
    marks.push({ el: h, label: label, id: id });
  });
  if (marks.length < 3) return;
  marks.forEach(function (m) { if (!m.el.id) m.el.id = m.id; });

  var nav = document.createElement('nav');
  nav.className = 'toc'; nav.setAttribute('aria-label', 'Case study contents');
  nav.innerHTML = '<div class="toc-in"><ol>' +
    marks.map(function (m) {
      return '<li><a href="#' + m.el.id + '">' + m.label.replace(/</g, '&lt;') + '</a></li>';
    }).join('') + '</ol><a class="toc-top" href="#top">Back to top &uarr;</a></div>';
  body.insertBefore(nav, body.firstChild);
  if (!document.getElementById('top')) document.body.id = document.body.id || 'top';

  var links = nav.querySelectorAll('ol a'), strip = nav.querySelector('ol');
  function setActive(i) {
    links.forEach(function (a, k) {
      var on = k === i;
      a.classList.toggle('on', on);
      if (on) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current');
    });
    var a = links[i];   /* keep the active chip in view on the narrow strip */
    if (a && strip.scrollWidth > strip.clientWidth)
      strip.scrollTo({ left: a.offsetLeft - 16, behavior: 'smooth' });
  }
  function onScroll() {
    var y = 140, cur = 0;
    marks.forEach(function (m, i) { if (m.el.getBoundingClientRect().top - y <= 0) cur = i; });
    setActive(cur);
  }
  var tick = false;
  window.addEventListener('scroll', function () {
    if (!tick) { tick = true; requestAnimationFrame(function () { tick = false; onScroll(); }); }
  }, { passive: true });
  onScroll();
})();


/* ── project cover demos (home): a prototype running in a phone, see js/demo.js ── */
(function () {
  if (!window.wtDemo || !('IntersectionObserver' in window)) return;
  document.querySelectorAll('.pdemo[data-demo]').forEach(function (host) {
    var d;
    try { d = JSON.parse(host.getAttribute('data-demo')); } catch (e) { return; }
    var p = window.wtDemo(host, d, { bare: true });
    new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) p.start(); else p.stop(); });
    }, { threshold: 0.3 }).observe(host);
    document.addEventListener('visibilitychange', function () {
      if (document.hidden) p.stop();
    });
  });
})();

/* ── hero: "I turn products into something people ___" — types, holds, erases, next ── */
(function () {
  var el = document.querySelector('#typer b');
  if (!el) return;
  if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var words = ['understand', 'want', 'need', 'relate to', 'use', 'trust'], w = 0, n = el.textContent.length,
      deleting = true;
  function tick() {
    var word = words[w];
    if (deleting) {
      n--; el.textContent = word.slice(0, n);
      if (n === 0) { deleting = false; w = (w + 1) % words.length; return setTimeout(tick, 280); }
      return setTimeout(tick, 45);
    }
    word = words[w]; n++; el.textContent = word.slice(0, n);
    if (n === word.length) { deleting = true; return setTimeout(tick, 1700); }
    setTimeout(tick, 85 + Math.random() * 55);
  }
  setTimeout(tick, 2200);   /* let the first word sit while the hero settles */
})();

/* ── hero play: drag the stickers, a leaf/sparkle trail, the grass leans with the mouse ── */
(function () {
  var hero = document.querySelector('.hero'), art = document.getElementById('heroArt'),
      sparks = document.getElementById('sparks'), bg = hero && hero.querySelector('.hero-bg');
  if (!hero || !art) return;
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches,
      cur = document.getElementById('cur');

  /* stickers: picked up with the pointer, dropped where let go (uses `translate`, so the
     float animation on `transform` keeps running underneath) */
  art.querySelectorAll('.chip, .hero-logo').forEach(function (chip) {
    var sx, sy, ox = 0, oy = 0, down = false;
    chip.addEventListener('pointerdown', function (e) {
      if (e.button > 0) return;
      down = true; sx = e.clientX - ox; sy = e.clientY - oy;
      chip.setPointerCapture(e.pointerId); chip.classList.add('held'); art.classList.add('played');
      if (cur) cur.classList.add('grabbing');
    });
    chip.addEventListener('pointermove', function (e) {
      if (!down) return;
      ox = e.clientX - sx; oy = e.clientY - sy;
      chip.style.translate = ox + 'px ' + oy + 'px';
    });
    function drop() { if (!down) return; down = false; chip.classList.remove('held'); if (cur) cur.classList.remove('grabbing'); }
    chip.addEventListener('pointerup', drop);
    chip.addEventListener('pointercancel', drop);
  });

  if (reduce) return;

  /* sprinkle: on a 24px grid, each move pops two marks into random cells around the pointer
     (one cell each way), one mark per cell at a time, so it reads as a scattered cloud rather
     than a line. All marks are line-drawn in one ink: olive over the cream wash, cream over
     the grass. */
  var MARKS = [
        ['<path d="M12 2c.6 5.2 3.6 8.4 10 10-6.4 1.6-9.4 4.8-10 10-.6-5.2-3.6-8.4-10-10 6.4-1.6 9.4-4.8 10-10Z" fill="currentColor"/>', 3],
        ['<circle cx="12" cy="12" r="7" fill="none" stroke="currentColor" stroke-width="2.2"/>', 2],
        ['<circle cx="12" cy="12" r="3.6" fill="currentColor"/>', 2],
        ['<path d="M12 4v16M4 12h16" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/>', 1],
        ['<path d="M12 3C7.5 6.2 5.6 10.6 6.9 19c6.7-1.3 10.4-6 10.2-13-1.9.1-3.6-.5-5.1-3Z" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round"/>' +
         '<path d="M7.8 17.8c2.2-3.9 4.4-7.2 7.6-10.4" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>', 2]],
      BAG = [], G = 24, taken = new Set(), lx = -99, ly = -99;
  MARKS.forEach(function (m) { for (var i = 0; i < m[1]; i++) BAG.push(m[0]); });   /* weighted pick */
  function rnd(a, b) { return a + Math.random() * (b - a); }
  hero.addEventListener('pointermove', function (e) {
    var r = hero.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top;
    if (bg) bg.style.transform = 'translate(' + ((x / r.width - .5) * -16) + 'px,' + ((y / r.height - .5) * -10) + 'px)';
    if (e.pointerType !== 'mouse') return;
    var dx = x - lx, dy = y - ly;
    if (dx * dx + dy * dy < 100) return;          /* every ~10px of travel */
    lx = x; ly = y;
    var grass = window.innerWidth > 860 ? x / r.width > .58 : y / r.height > .7;
    for (var n = 0; n < 2; n++) {
      var cx = Math.round(x / G) + ((Math.random() * 3 | 0) - 1),
          cy = Math.round(y / G) + ((Math.random() * 3 | 0) - 1), key = cx + ',' + cy;
      if (taken.has(key)) continue;
      taken.add(key);
      var s = document.createElement('span');
      s.className = 'spark' + (grass ? ' on-grass' : '');
      s.innerHTML = '<svg viewBox="0 0 24 24">' + BAG[Math.random() * BAG.length | 0] + '</svg>';
      s.style.left = cx * G + 'px'; s.style.top = cy * G + 'px';
      s.style.setProperty('--s', rnd(10, 18) + 'px');
      s.style.setProperty('--r', rnd(-30, 30) + 'deg');
      sparks.appendChild(s);
      (function (s, key) {
        var done = false;
        function clear() { if (done) return; done = true; s.remove(); taken.delete(key); }
        s.addEventListener('animationend', clear); setTimeout(clear, 1400);
      })(s, key);
    }
  });
  hero.addEventListener('pointerleave', function () { if (bg) bg.style.transform = ''; });
})();

/* ── RVFB cover stack: still at rest; the layers lean with the mouse while hovering ── */
(function () {
  if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  document.querySelectorAll('.stack').forEach(function (st) {
    var cover = st.closest('.pcover');
    cover.addEventListener('pointermove', function (e) {
      var r = cover.getBoundingClientRect();
      st.style.setProperty('--mx', ((e.clientX - r.left) / r.width - .5).toFixed(3));
      st.style.setProperty('--my', ((e.clientY - r.top) / r.height - .5).toFixed(3));
    });
    cover.addEventListener('pointerleave', function () { st.style.setProperty('--mx', 0); st.style.setProperty('--my', 0); });
  });
})();

/* ── click-to-zoom for case study visuals (a[data-zoom]) ── */
(function () {
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a[data-zoom]');
    if (!a) return;
    e.preventDefault();
    var o = document.createElement('div'); o.className = 'zoom';
    o.innerHTML = '<img alt="">'; o.firstChild.src = a.getAttribute('href');
    o.firstChild.alt = (a.querySelector('img') || {}).alt || '';
    o.firstChild.onload = function () { if (this.naturalHeight / this.naturalWidth > 2.6) o.classList.add('long'); };
    document.body.appendChild(o); requestAnimationFrame(function () { o.classList.add('show'); });
    function close() { o.classList.remove('show'); setTimeout(function () { o.remove(); }, 250);
      document.removeEventListener('keydown', esc); }
    function esc(k) { if (k.key === 'Escape') close(); }
    o.addEventListener('click', close); document.addEventListener('keydown', esc);
  });
})();


/* ── hero bugs: critters on the grass carrying labels; catch one, carry it, let it go.
      In dark mode every bug becomes a firefly. Labels live in the markup (.bug-seed). ── */
(function () {
  var art = document.getElementById('heroArt'), host = document.getElementById('bugs'),
      hero = document.querySelector('.hero'), root = document.documentElement;
  if (!art || !host || !hero) return;
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches,
      INK = '#2B2015', LEGS = '<g class="legs" stroke="' + INK + '" stroke-width="2.2" stroke-linecap="round" fill="none">' +
        '<path class="l1" d="M-11-6-21-12M11-6 21-12"/><path class="l2" d="M-13 2H-24M13 2H24"/>' +
        '<path class="l1" d="M-11 10-21 16M11 10 21 16"/></g>',
      ANT = '<path d="M-3-20q-3-7-7-8M3-20q3-7 7-8" stroke="' + INK + '" stroke-width="1.6" fill="none" stroke-linecap="round"/>',
      ART = {
        ladybug: LEGS + ANT + '<circle cy="-15" r="7" fill="' + INK + '"/><ellipse cy="2" rx="14" ry="16" fill="#E8674F"/>' +
          '<path d="M0-13V18" stroke="' + INK + '" stroke-width="1.6"/><g fill="' + INK + '"><circle cx="-7" cy="-3" r="3"/><circle cx="7" cy="-1" r="3"/>' +
          '<circle cx="-6" cy="9" r="2.6"/><circle cx="6" cy="10" r="2.6"/></g><ellipse cx="-6" cy="-8" rx="3" ry="1.8" fill="#fff" opacity=".55"/>',
        beetle: LEGS + ANT + '<circle cy="-19" r="5" fill="' + INK + '"/><ellipse cy="-11" rx="9" ry="6" fill="#3F7A3C"/>' +
          '<ellipse cy="5" rx="12" ry="15" fill="#71B970"/><path d="M0-6V19" stroke="#3F7A3C" stroke-width="1.6"/>' +
          '<ellipse cx="-5" cy="0" rx="2.4" ry="6" fill="#fff" opacity=".4"/>',
        snail: '<g class="stalks" stroke="#9C7A45" stroke-width="2" stroke-linecap="round"><path d="M-3-17-6-27M3-17 6-27"/></g>' +
          '<circle cx="-6" cy="-27" r="2" fill="' + INK + '"/><circle cx="6" cy="-27" r="2" fill="' + INK + '"/>' +
          '<ellipse cy="0" rx="7" ry="20" fill="#E2C48E"/><circle cy="5" r="12.5" fill="#C27C3E"/>' +
          '<path d="M0 5m-7 0a7 7 0 1 1 7 7a3.6 3.6 0 1 1-3.6-3.6" fill="none" stroke="#7A4A1E" stroke-width="2" stroke-linecap="round"/>',
        bee: '<g class="wings"><ellipse class="wl" cx="-10" cy="-4" rx="9" ry="5.5" transform="rotate(-25 -10 -4)"/>' +
          '<ellipse class="wr" cx="10" cy="-4" rx="9" ry="5.5" transform="rotate(25 10 -4)"/></g>' +
          '<ellipse cy="3" rx="8" ry="13" fill="#F5C84B"/><path d="M-7.6 1h15.2M-7 7.5h14M-5 13h10" stroke="' + INK + '" stroke-width="3"/>' +
          '<circle cy="-11" r="5.5" fill="' + INK + '"/>' + ANT,
        butterfly: '<g class="wings"><g class="wl"><path d="M-1-4c-13-16-27-8-19 6 6 6 14 2 19-2Z" fill="#C8E878" stroke="#485922" stroke-width="1.4"/>' +
          '<path d="M-1 2c-13 4-17 18-5 16 4-2 5-8 5-14Z" fill="#EAF3B0" stroke="#485922" stroke-width="1.4"/><circle cx="-12" cy="-6" r="2.4" fill="#485922"/></g>' +
          '<g class="wr"><path d="M1-4c13-16 27-8 19 6-6 6-14 2-19-2Z" fill="#C8E878" stroke="#485922" stroke-width="1.4"/>' +
          '<path d="M1 2c13 4 17 18 5 16-4-2-5-8-5-14Z" fill="#EAF3B0" stroke="#485922" stroke-width="1.4"/><circle cx="12" cy="-6" r="2.4" fill="#485922"/></g></g>' +
          '<ellipse cy="2" rx="2.3" ry="12" fill="' + INK + '"/>' + ANT.replace(/-20/g, '-9').replace(/-28/g, '-18'),
        dragonfly: '<g class="wings"><g class="wl"><ellipse cx="-13" cy="-8" rx="13" ry="3.6" transform="rotate(-12 -13 -8)"/>' +
          '<ellipse cx="-12" cy="-1" rx="11" ry="3.2" transform="rotate(10 -12 -1)"/></g>' +
          '<g class="wr"><ellipse cx="13" cy="-8" rx="13" ry="3.6" transform="rotate(12 13 -8)"/>' +
          '<ellipse cx="12" cy="-1" rx="11" ry="3.2" transform="rotate(-10 12 -1)"/></g></g>' +
          '<rect x="-2.4" y="-6" width="4.8" height="30" rx="2.4" fill="#2E8C8A"/><ellipse cy="-9" rx="4" ry="4.5" fill="#2E8C8A"/>' +
          '<circle cx="-3" cy="-15" r="3.4" fill="#1F5F5E"/><circle cx="3" cy="-15" r="3.4" fill="#1F5F5E"/>',
        firefly: '<g class="wings"><ellipse class="wl" cx="-9" cy="0" rx="8" ry="4.5" transform="rotate(-30 -9 0)"/>' +
          '<ellipse class="wr" cx="9" cy="0" rx="8" ry="4.5" transform="rotate(30 9 0)"/></g>' +
          '<ellipse class="lamp" cy="12" rx="5.5" ry="5.5"/><ellipse cy="2" rx="5.5" ry="9" fill="#3A2A18"/>' +
          '<ellipse cy="-7" rx="5" ry="3.8" fill="#D9822B"/><circle cy="-12" r="3.4" fill="#2B2015"/>' + ANT.replace(/-20/g, '-14').replace(/-28/g, '-21')
      },
      FLY = { bee: 1, butterfly: 1, dragonfly: 1, firefly: 1 },
      SPEED = { ladybug: 26, beetle: 30, snail: 9, bee: 46, butterfly: 34, dragonfly: 58, firefly: 24 },
      START = [[.18, .16], [.72, .12], [.14, .52], [.58, .46], [.86, .7], [.34, .82], [.84, .32]],
      START_C = [[.1, .2], [.88, .22], [.07, .58], [.92, .55], [.16, .86], [.84, .86], [.3, .1]],
      copy = hero.querySelector('.hero-copy'), wide = false, keep = null, band = false,
      bugs = [], W = 0, H = 0, night = false, running = false, last = 0;

  function rnd(a, b) { return a + Math.random() * (b - a); }
  function wrapA(a) { while (a > Math.PI) a -= 2 * Math.PI; while (a < -Math.PI) a += 2 * Math.PI; return a; }
  function size() {
    var r = art.getBoundingClientRect(); W = r.width; H = r.height;
    wide = getComputedStyle(art).position === 'absolute';
    if (wide && copy) {                                       /* the text block, padded, that bugs walk around */
      var c = copy.getBoundingClientRect();
      keep = { l: c.left - r.left - 46, r: c.right - r.left + 46, t: c.top - r.top - 70, b: c.bottom - r.top + 40 };
      band = keep.r - keep.l > W * .55;               /* text spans the width: bugs live above and below it */
    } else { keep = null; band = false; }
  }
  function seedPos(i) {                                       /* where bug i starts, for the current layout */
    var n = bugs.length || 6;
    if (wide && band && keep) {
      var half = Math.ceil(n / 2), top = i < half, k = top ? i : i - half, m = top ? half : n - half,
          y0 = top ? Math.max(H * .08, 30) : keep.b + 30, y1 = top ? keep.t : H * .86;
      var pad = Math.max(W * .06, 58);
      return [pad + (W - 2 * pad) * (k + .5) / m + rnd(-10, 10), y0 + (y1 - y0) * (k % 2 ? .62 : .32)];
    }
    var L = wide ? START_C : START, s = L[i % L.length];
    return [s[0] * W, s[1] * H];
  }

  wide = getComputedStyle(art).position === 'absolute';      /* centered hero: the bugs roam the whole grass */
  [].slice.call(host.querySelectorAll('.bug-seed')).forEach(function (seed, i) {
    var el = document.createElement('div'), L = wide ? START_C : START, s = L[i % L.length];
    el.innerHTML = '<span class="bug-glow"></span><svg class="bug-sp" viewBox="-30 -30 60 60"><g></g></svg>' +
                   '<span class="bug-tag">' + seed.textContent + '</span>';
    host.replaceChild(el, seed);
    var b = { el: el, sp: el.querySelector('.bug-sp'), g: el.querySelector('.bug-sp g'), day: seed.dataset.kind,
              x: 0, y: 0, nx: s[0], ny: s[1], h: rnd(-Math.PI, Math.PI), turn: 0, nextTurn: 0, pause: 0,
              burst: 0, held: false, hover: false, ph: rnd(0, 6.28) };
    el.style.setProperty('--blink', rnd(2.2, 4.2).toFixed(2) + 's');
    el.style.setProperty('--delay', (-rnd(0, 4)).toFixed(2) + 's');
    bugs.push(b); grab(b);
  });

  function dress() {
    night = root.dataset.theme === 'dark';
    bugs.forEach(function (b) {
      b.kind = night ? 'firefly' : b.day;
      b.fly = !!FLY[b.kind]; b.v0 = SPEED[b.kind] * rnd(.85, 1.15);
      b.el.className = 'bug ' + b.kind + (b.fly ? ' flyer' : ' crawler') + (b.held ? ' held' : '');
      b.g.innerHTML = ART[b.kind];
    });
  }

  function place() {
    size();
    bugs.forEach(function (b, i) { if (!b.x && !b.y) { var s = seedPos(i); b.x = s[0]; b.y = s[1]; } });
    render(0);
  }

  function render(t) {
    bugs.forEach(function (b) {
      var bob = b.fly && !b.held ? Math.sin(t * (night ? 1.4 : 2.4) + b.ph) * (night ? 7 : 4) : 0;
      b.el.style.transform = 'translate3d(' + b.x.toFixed(1) + 'px,' + (b.y + bob).toFixed(1) + 'px,0)';
      b.sp.style.rotate = ((b.h * 180 / Math.PI) + 90).toFixed(1) + 'deg';
    });
  }

  function step(dt, t) {
    var minX = Math.max(W * .06, 58), maxX = W - Math.max(W * .06, 58), minY = Math.max(H * (wide ? .06 : .05), 34), maxY = H * (wide ? .85 : .78);
    bugs.forEach(function (b, i) {
      if (b.held) return;
      if (t > b.nextTurn) { b.turn = rnd(-1, 1) * (b.fly ? 1.3 : 1.7); b.nextTurn = t + rnd(.5, 1.6); }
      if (!b.fly && b.pause <= 0 && Math.random() < dt * .12) b.pause = rnd(.7, 2.2);   /* crawlers stop and look around */
      b.pause -= dt;
      var still = !b.fly && b.pause > 0;
      b.el.classList.toggle('still', still);
      b.h = wrapA(b.h + b.turn * dt * (still ? .3 : 1));
      if (b.x < minX || b.x > maxX || b.y < minY || b.y > maxY) {               /* steer back onto the grass */
        var to = Math.atan2(H * .45 - b.y, W * .5 - b.x), d = wrapA(to - b.h);
        b.h = wrapA(b.h + Math.max(-1, Math.min(1, d)) * dt * 3.2);
      }
      if (keep && b.x > keep.l && b.x < keep.r && b.y > keep.t && b.y < keep.b) {   /* walk around the text */
        var el_ = b.x - keep.l, er = keep.r - b.x, et = b.y - keep.t, eb = keep.b - b.y, m_ = Math.min(el_, er, et, eb),
            out = m_ === el_ ? Math.PI : m_ === er ? 0 : m_ === et ? -Math.PI / 2 : Math.PI / 2, dk = wrapA(out - b.h);
        b.h = wrapA(b.h + Math.max(-1, Math.min(1, dk)) * dt * 5);
        b.x += Math.cos(out) * dt * 40; b.y += Math.sin(out) * dt * 40;
      }
      for (var j = 0; j < bugs.length; j++) {                                     /* give each other room */
        if (j === i) continue;
        var o = bugs[j], dx = b.x - o.x, dy = b.y - o.y, dd = dx * dx * .55 + dy * dy;
        if (dd < 6400 && dd > .01) {
          var away = Math.atan2(dy, dx), k = wrapA(away - b.h);
          b.h = wrapA(b.h + k * dt * 1.6); b.x += dx / Math.sqrt(dd) * dt * 14; b.y += dy / Math.sqrt(dd) * dt * 14;
        }
      }
      b.burst *= Math.exp(-dt * 1.6);
      var v = still ? 0 : b.v0 * (1 + b.burst) * (b.hover && b.burst < .3 ? (b.fly ? .5 : .15) : 1);
      b.x += Math.cos(b.h) * v * dt; b.y += Math.sin(b.h) * v * dt;
    });
  }

  function loop(now) {
    if (!running) return;
    var dt = Math.min(.05, (now - (last || now)) / 1000); last = now;
    step(dt, now / 1000); render(now / 1000);
    requestAnimationFrame(loop);
  }
  function start() { if (running || reduce) return; running = true; last = 0; requestAnimationFrame(loop); }
  function stop() { running = false; }

  function grab(b) {
    var el = b.el, ox = 0, oy = 0, px = 0, py = 0, down = false;
    el.addEventListener('pointerenter', function () { b.hover = true; });
    el.addEventListener('pointerleave', function () { b.hover = false; });
    el.addEventListener('pointerdown', function (e) {
      if (e.button > 0) return;
      e.preventDefault();
      var r = art.getBoundingClientRect();
      down = b.held = true; ox = e.clientX - r.left - b.x; oy = e.clientY - r.top - b.y; px = b.x; py = b.y;
      el.setPointerCapture(e.pointerId); el.classList.add('held'); art.classList.add('played');
    });
    el.addEventListener('pointermove', function (e) {
      if (!down) return;
      var r = art.getBoundingClientRect(), hr = hero.getBoundingClientRect();
      b.x = Math.max(hr.left - r.left, Math.min(hr.right - r.left, e.clientX - r.left - ox));
      b.y = Math.max(hr.top - r.top, Math.min(hr.bottom - r.top, e.clientY - r.top - oy));
      var dx = b.x - px, dy = b.y - py;
      if (dx * dx + dy * dy > 9) { b.h = wrapA(b.h + wrapA(Math.atan2(dy, dx) - b.h) * .35); px = b.x; py = b.y; }
      if (!running) render(0);
    });
    function letGo() {
      if (!down) return;
      down = b.held = false; b.hover = false; el.classList.remove('held');
      if (b.fly) { b.h = -Math.PI / 2 + rnd(-1.1, 1.1); b.burst = 2.4; }   /* flyers take off */
      else { b.burst = 1.6; b.pause = 0; }                                 /* crawlers scurry */
    }
    el.addEventListener('pointerup', letGo);
    el.addEventListener('pointercancel', letGo);
  }

  dress(); place();
  new MutationObserver(dress).observe(root, { attributes: true, attributeFilter: ['data-theme'] });
  window.addEventListener('resize', function () {
    var w = W, h = H, was = wide, wasBand = band; size();
    bugs.forEach(function (b, i) {
      if (was !== wide || wasBand !== band) { var s = seedPos(i); b.x = s[0]; b.y = s[1]; }   /* layout changed */
      else if (w) { b.x *= W / w; b.y *= H / h; }
    });
    render(0);
  });
  var inView = true;
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (es) { inView = es[0].isIntersecting; inView && !document.hidden ? start() : stop(); }).observe(hero);
  } else start();
  document.addEventListener('visibilitychange', function () { !document.hidden && inView ? start() : stop(); });
})();


/* ── Resume: preview the page in a window, with download / open buttons ── */
(function () {
  var links = document.querySelectorAll('[data-resume]');
  if (!links.length || !window.HTMLDialogElement) return;   /* old browsers just open the PDF */
  var pdf = links[0].getAttribute('href'), dlg = document.createElement('dialog');
  dlg.className = 'resume-dlg'; dlg.setAttribute('aria-label', 'Wenyi Tsai resume');
  dlg.innerHTML =
    '<div class="resume-bar"><b>Resume</b><span class="resume-acts">' +
      '<a class="resume-btn main" href="' + pdf + '" target="_blank" rel="noopener">Open in new tab</a>' +
      '<button class="resume-x" type="button" aria-label="Close">&times;</button></span></div>' +
    '<div class="resume-page"><img alt="Wenyi Tsai resume: education at the University of Washington (HCDE, 2022 to 2026), research experience, selected research and design projects, leadership and skills" decoding="async"></div>';
  document.body.appendChild(dlg);
  var img = dlg.querySelector('img');
  function open(e) {
    e.preventDefault();
    if (!img.src) img.src = 'img/resume.webp';
    dlg.showModal(); document.documentElement.classList.add('dlg-open');
    dlg.querySelector('.resume-page').scrollTop = 0;
  }
  links.forEach(function (a) { a.addEventListener('click', open); });
  dlg.querySelector('.resume-x').addEventListener('click', function () { dlg.close(); });
  dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });   /* click outside the sheet */
  dlg.addEventListener('close', function () { document.documentElement.classList.remove('dlg-open'); });
})();
