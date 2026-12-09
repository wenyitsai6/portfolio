/* Prototype demo player: a phone that runs a prototype (or a study walkthrough) on its own.
   Loaded in <head> so the Play page's inline script and app.js can both use it.

   wtDemo(host, d, opts) builds the phone inside `host` and returns {start, stop}.
   d.vw / d.vh  the screen size in frame px (e.g. 402 x 874)
   d.fit        'contain' — screens fit by height (taller ones shrink a little)
                'top'     — screens fill the width; taller ones are pages that scroll
   d.screens    [{src, h}]   h = the screen's height in frame px
   d.taps       [screen, x, y, w, h, next, what, extra]
                x/y/w/h: the element's box in frame px
                extra.scroll: scroll the page to this offset first (fit 'top' only)
                extra.drag:   [dx, dy] — the finger drags instead of tapping (a swipe)
                extra.fail:   the tap lands but nothing happens (red ripple) — a dead end
                extra.look:   no tap: the element is only pointed out
                extra.glide:  slowly scroll to this offset over extra.ms, no tap
                extra.path:   [[x, y], ...] — the finger wanders here first (searching)
                extra.note:   {n, t, s} — a callout beside the phone: number, title, evidence
                extra.zoom:   s — the camera moves in s times on the element (close-up), and
                              back out on the next step that has no zoom
   d.speed      optional pace multiplier (default 1; higher is faster)
   d.bg         optional CSS background for the stage (e.g. the product's brand colors)
   opts.bare    no backdrop behind the phone (the host supplies one) */
window.wtDemo = function (host, d, opts) {
  opts = opts || {};
  var still = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var top = d.fit === 'top';
  var hasNotes = d.taps.some(function (t) { return t[7] && t[7].note; }),
      hasCam = d.taps.some(function (t) { return t[7] && t[7].zoom; });
  var stage = document.createElement('span');
  stage.className = 'demo' + (opts.bare ? ' bare' : '') + (hasNotes ? ' noted' : '') + (hasCam ? ' cam' : '');
  /* bezel B frame-px wide on every side; the screen inset is set in % of the phone so the
     screen area is exactly vw x vh in proportion — no gaps, no cropping */
  var B = 9, PW = d.vw + 2 * B, PH = d.vh + 2 * B;
  var geo = 'aspect-ratio:' + PW + '/' + PH + ';--bx:' + (B / PW * 100) + '%;--by:' + (B / PH * 100) + '%;' +
    '--rx:' + (58 / PW * 100) + '%;--ry:' + (58 / PH * 100) + '%;--sx:' + (49 / d.vw * 100) + '%;--sy:' + (49 / d.vh * 100) + '%';
  stage.innerHTML = '<span class="demo-phone" style="' + geo + '">' +
    '<i class="pb pb-act"></i><i class="pb pb-up"></i><i class="pb pb-down"></i><i class="pb pb-pow"></i>' +
    '<span class="demo-screen' + (top ? ' top' : '') + '">' +
    '<img class="on" alt="" decoding="async" draggable="false"><img alt="" decoding="async" draggable="false">' +
    '<span class="demo-hl"></span><span class="demo-tap"></span></span></span>' +
    (hasNotes ? '<span class="demo-note"><b></b><strong></strong><em></em></span><span class="demo-wire"></span>' : '');
  if (d.bg) stage.style.background = d.bg;            /* a demo can bring its own backdrop */
  host.insertBefore(stage, host.firstChild);

  var imgs = stage.querySelectorAll('img'), hl = stage.querySelector('.demo-hl'),
      dot = stage.querySelector('.demo-tap'), scr = stage.querySelector('.demo-screen'),
      note = stage.querySelector('.demo-note'), wire = stage.querySelector('.demo-wire'),
      phone = stage.querySelector('.demo-phone'),
      p = { timers: [], k: 0, cur: 0, on: false, scroll: 0, zoom: 1, side: 0 };
  d.screens.forEach(function (s) { var i = new Image(); i.src = s.src; });   /* warm the cache */
  imgs[0].src = d.screens[0].src;

  function scrollTo(img, sc, px, animate) {
    if (!top) return;
    if (!animate) { img.style.transition = 'none'; }
    img.style.transform = px ? 'translateY(' + (-px / d.screens[sc].h * 100) + '%)' : '';
    if (!animate) { void img.offsetWidth; img.style.transition = ''; }
  }
  function pct(sc, x, y) {      /* frame px -> % of the phone screen */
    if (top) return [x / d.vw * 100, (y - p.scroll) / d.vh * 100];
    var h = d.screens[sc].h, k = Math.min(1, d.vh / h), ox = (d.vw - d.vw * k) / 2;
    return [(ox + x * k) / d.vw * 100, y * k / d.vh * 100];
  }
  function box(t) {
    var a = pct(t[0], t[1], t[2]), b = pct(t[0], t[1] + t[3], t[2] + t[4]);
    return { x: a[0], y: a[1], w: b[0] - a[0], h: b[1] - a[1] };
  }
  var pace = d.speed || 1;                                   /* d.speed: 1.4 = 40% faster */
  function at(fn, ms) { p.timers.push(setTimeout(fn, ms / pace)); }
  function dotAt(x, y) { dot.style.left = x + '%'; dot.style.top = y + '%'; }
  function lift() { dot.classList.remove('show', 'press', 'moving', 'fail'); }
  function clearMarks() {
    lift(); hl.classList.remove('show', 'press', 'flaw');
    if (note) { note.classList.remove('show'); wire.classList.remove('show'); }
  }

  /* camera: scale the phone around the element and park it off-centre, leaving the other
     side of the cover for the callout. Measured from layout (offset*), so it ignores the
     transform already applied. */
  function camera(t, z, noted) {
    if (!z || z === 1) {
      if (p.zoom === 1) return 0;
      phone.style.transform = ''; p.zoom = 1; stage.classList.remove('zoomed'); return 750;
    }
    var b = box(t), fx = b.x + b.w / 2, fy = b.y + b.h / 2;
    var px = phone.offsetLeft + scr.offsetLeft + fx / 100 * scr.offsetWidth,
        py = phone.offsetTop + scr.offsetTop + fy / 100 * scr.offsetHeight;
    var W = stage.offsetWidth, H = stage.offsetHeight;
    p.side = fx < 50 ? 1 : -1;                  /* 1: callout goes on the right */
    var dx = noted ? W * (p.side === 1 ? 0.33 : 0.67) : W * 0.5, dy = H * 0.5;
    var tx = dx - phone.offsetLeft - z * (px - phone.offsetLeft),
        ty = dy - phone.offsetTop - z * (py - phone.offsetTop);
    phone.style.transform = 'translate(' + tx + 'px,' + ty + 'px) scale(' + z + ')';
    p.zoom = z; stage.classList.add('zoomed');
    return 850;
  }

  /* callout beside the phone, wired to the element it talks about */
  function showNote(n, b) {
    if (!note) return;
    note.querySelector('b').textContent = n.n;
    note.querySelector('strong').textContent = n.t;
    note.querySelector('em').textContent = n.s;
    var st = stage.getBoundingClientRect(), sr = scr.getBoundingClientRect();
    var tx = sr.left - st.left + (b.x + b.w / 2) / 100 * sr.width,
        ty = sr.top - st.top + (b.y + b.h / 2) / 100 * sr.height,
        left = (b.x + b.w / 2) < 50, gap = 26;
    if (p.zoom !== 1 && st.width > 420) {         /* close-up: callout in the free side */
      stage.classList.remove('narrow'); wire.classList.remove('show');
      var zw = Math.min(260, st.width * 0.36);
      note.style.width = zw + 'px';
      note.style.left = (p.side === 1 ? st.width * 0.6 : st.width * 0.4 - zw) + 'px';
      note.style.top = Math.max(12, Math.min(st.height - (note.offsetHeight || 90) - 12,
        st.height / 2 - (note.offsetHeight || 90) / 2)) + 'px';
      note.classList.add('show'); return;
    }
    var wide = st.width - sr.width > 420;          /* room beside the phone? */
    stage.classList.toggle('narrow', !wide);
    if (wide) {
      var nw = Math.min(230, (st.width - sr.width) / 2 - gap - 18);
      note.style.width = nw + 'px';
      var nh = note.offsetHeight || 80;
      var ny = Math.max(12, Math.min(st.height - nh - 12, ty - nh / 2));
      note.style.top = ny + 'px';
      note.style.left = left ? (sr.left - st.left - gap - nw) + 'px' : (sr.right - st.left + gap) + 'px';
      var ex = left ? sr.left - st.left - gap : sr.right - st.left + gap,       /* callout edge */
          bx = sr.left - st.left + (left ? b.x : b.x + b.w) / 100 * sr.width;  /* element edge */
      var x1 = Math.min(ex, bx), x2 = Math.max(ex, bx), y1 = ny + nh / 2;
      wire.style.left = x1 + 'px'; wire.style.width = (x2 - x1) + 'px';
      wire.style.top = Math.min(y1, ty) + 'px'; wire.style.height = Math.max(1, Math.abs(ty - y1)) + 'px';
      wire.classList.toggle('up', ty < y1); wire.classList.toggle('lft', left);
      wire.classList.add('show');
    } else {
      note.style.width = ''; note.style.left = ''; note.style.top = '';
    }
    note.classList.add('show');
  }

  function step() {
    if (!p.on) return;
    var t = d.taps[p.k], ex = t[7] || {}, ms = camera(t, ex.zoom, !!ex.note);
    if (ex.glide != null) {                                     /* slow read-through scroll, no tap */
      var dur = (ex.ms || 4000) / pace;
      at(function () {
        var im = imgs[p.cur];
        im.style.transition = 'opacity .3s ease,transform ' + dur + 'ms ease-in-out';
        p.scroll = ex.glide; scrollTo(im, t[0], p.scroll, true);
      }, ms + 600);
      at(function () {
        imgs[p.cur].style.transition = '';
        p.k = (p.k + 1) % d.taps.length; at(step, 250);
      }, ms + 600 + (ex.ms || 4000) + 500);
      return;
    }
    if (ex.scroll != null && ex.scroll !== p.scroll) {          /* drag the page up */
      dotAt(50, 74);
      at(function () { dot.classList.add('show'); }, ms + 120);
      at(function () { dot.classList.add('press'); }, ms + 380);
      at(function () {
        dot.classList.add('moving'); dotAt(50, 30);
        p.scroll = ex.scroll; scrollTo(imgs[p.cur], t[0], p.scroll, true);
      }, ms + 450);
      at(lift, ms + 1300);
      ms += 1450;
    }
    at(function () {
      var b = box(t), cx = b.x + b.w / 2, cy = b.y + b.h / 2, tt = 0;
      hl.style.left = b.x + '%'; hl.style.top = b.y + '%'; hl.style.width = b.w + '%'; hl.style.height = b.h + '%';
      hl.classList.toggle('flaw', !!ex.note);
      if (ex.path) {                                              /* searching before finding */
        var first = pct(t[0], ex.path[0][0], ex.path[0][1]);
        dotAt(first[0], first[1]);
        at(function () { dot.classList.add('show'); }, 150);
        ex.path.slice(1).concat([null]).forEach(function (pt, i) {
          at(function () {
            dot.classList.add('moving');
            if (pt) { var q = pct(t[0], pt[0], pt[1]); dotAt(q[0], q[1]); } else dotAt(cx, cy);
          }, 600 + i * 750);
        });
        tt = 600 + ex.path.length * 750;
      } else if (!ex.look) {
        dotAt(cx, cy);
      }
      at(function () { hl.classList.add('show'); if (ex.note) showNote(ex.note, b); }, tt + 150);
      var read = ex.note ? 1500 : 0;                              /* time to read the callout */
      if (ex.look) {
        at(function () { clearMarks(); p.k = (p.k + 1) % d.taps.length; at(step, 350); }, tt + 150 + read + 900);
        return;
      }
      if (!ex.path) at(function () { dot.classList.add('show'); }, tt + 500);
      at(function () { dot.classList.remove('moving'); dot.classList.add('press'); if (ex.fail) dot.classList.add('fail');
        else hl.classList.add('press'); }, tt + 750 + read);
      var go = tt + 1000 + read;
      if (ex.drag) {                                              /* a swipe, not a tap */
        at(function () {
          dot.classList.add('moving');
          dotAt(cx + ex.drag[0] / d.vw * 100, cy + ex.drag[1] / d.vh * 100);
        }, tt + 820 + read);
        go += 500;
      }
      if (ex.fail) go += 600;                                     /* let the miss register */
      at(function () {
        if (t[5] !== t[0]) {
          var next = imgs[1 - p.cur];
          next.src = d.screens[t[5]].src; scrollTo(next, t[5], 0, false);
          next.classList.add('on'); imgs[p.cur].classList.remove('on'); p.cur = 1 - p.cur;
          p.scroll = 0;
        }
        clearMarks();
        p.k = (p.k + 1) % d.taps.length; at(step, 250);
      }, go);
    }, ms);
  }
  p.start = function () { if (still || p.on) return; p.on = true; step(); };
  p.stop = function () { p.on = false; p.timers.forEach(clearTimeout); p.timers = []; clearMarks(); };
  p.reset = function () { phone.style.transform = ''; p.zoom = 1; stage.classList.remove('zoomed'); };
  return p;
};
