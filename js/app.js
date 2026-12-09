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

