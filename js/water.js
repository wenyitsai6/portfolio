/* ── Play page pond: the desk becomes water.
      A small wave-equation height field drawn on a low-res canvas (smoothly scaled up),
      refracting a generated pond floor. Moving over the water leaves a wake, clicking splashes,
      dragging a piece through it leaves a trail and dropping it makes a splash.
      Lily pads drift and get pushed by the ripples. Night pond in dark mode. ── */
(function () {
  var desk = document.getElementById('desk');
  if (!desk || !window.requestAnimationFrame) return;
  var area = document.getElementById('pondArea') || desk;   /* the water spans the intro and the desk */
  var root = document.documentElement,
      reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches,
      S = 4,                                   /* css px per water cell */
      cv = document.createElement('canvas'), cx = cv.getContext('2d'),
      cols = 0, rows = 0, cur, prev, floor, img, night = false,
      pads = [], running = false, inView = true, nextDrop = 0,
      ptr = { x: -1, y: -1, px: -1, py: -1, down: false, carry: null };

  cv.className = 'pond'; cv.setAttribute('aria-hidden', 'true');
  area.insertBefore(cv, area.firstChild);
  desk.classList.add('water'); area.classList.add('pond-on');

  /* ── pond floor: gradient + soft noise stones + light patches, per theme ── */
  function noise(seed) {
    var g = 16, v = new Float32Array(g * g), s = seed;
    for (var i = 0; i < v.length; i++) { s = (s * 16807) % 2147483647; v[i] = s / 2147483647; }
    return function (x, y) {                       /* tiled smooth value noise, x/y in 0..g */
      var xi = Math.floor(x), yi = Math.floor(y), fx = x - xi, fy = y - yi,
          a = v[((yi % g + g) % g) * g + ((xi % g + g) % g)], b = v[((yi % g + g) % g) * g + (((xi + 1) % g + g) % g)],
          c = v[(((yi + 1) % g + g) % g) * g + ((xi % g + g) % g)], d = v[(((yi + 1) % g + g) % g) * g + (((xi + 1) % g + g) % g)];
      fx = fx * fx * (3 - 2 * fx); fy = fy * fy * (3 - 2 * fy);
      return a + (b - a) * fx + (c - a) * fy + (a - b - c + d) * fx * fy;
    };
  }
  var nA = noise(91), nB = noise(4057), nC = noise(777);
  function mix(a, b, t) { return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t]; }
  function fbm(x, y) {                               /* layered noise on rotated grids: no blocky edges */
    var a = nA(x, y) * .5, b = nB(x * .8 - y * .6 + 3.1, x * .6 + y * .8 + 1.7) * .3,
        c = nC(x * 2.1 + y * .9, -x * .9 + y * 2.1) * .2;
    return a + b + c;
  }
  function buildFloor() {
    night = root.dataset.theme === 'dark';
    var P = night
      ? { top: [24, 48, 42], bot: [13, 29, 27], stone: [44, 66, 58], stoneHi: [70, 96, 84], moss: [30, 60, 40], lit: [56, 86, 66] }
      : { top: [208, 234, 214], bot: [158, 207, 190], stone: [186, 204, 186], stoneHi: [232, 240, 222], moss: [184, 218, 160], lit: [242, 250, 230] };
    floor = new Float32Array(cols * rows * 3);
    /* pebbles: soft round stones stamped into a mask, lit from the top left */
    var peb = new Float32Array(cols * rows), hi = new Float32Array(cols * rows), seed = 12345,
        rnd = function () { seed = (seed * 16807) % 2147483647; return seed / 2147483647; },
        count = Math.round(cols * rows / 520);
    for (var k = 0; k < count; k++) {
      var px = rnd() * cols, py = rnd() * rows, rx = 1.6 + rnd() * 3.4, ry = rx * (.6 + rnd() * .35), an = rnd() * 3.14,
          ca = Math.cos(an), sa = Math.sin(an), R = Math.ceil(rx) + 1;
      if (rnd() < .55) continue;                         /* clusters, not an even sprinkle */
      for (var yy = -R; yy <= R; yy++) for (var xx = -R; xx <= R; xx++) {
        var X = Math.round(px) + xx, Y = Math.round(py) + yy;
        if (X < 0 || Y < 0 || X >= cols || Y >= rows) continue;
        var lx = (xx * ca + yy * sa) / rx, ly = (-xx * sa + yy * ca) / ry, d = lx * lx + ly * ly;
        if (d > 1) continue;
        var m = 1 - d * d; peb[Y * cols + X] = Math.max(peb[Y * cols + X], m);
        hi[Y * cols + X] = Math.max(hi[Y * cols + X], Math.max(0, -(xx + yy) / (2 * R)) * m);
      }
    }
    for (var y = 0; y < rows; y++) for (var x = 0; x < cols; x++) {
      var u = x / 34, v = y / 34, i0 = y * cols + x,
          g = Math.min(1, y / Math.max(rows, 1) * .85 + (fbm(u * .45, v * .45) - .5) * .5),
          c = mix(P.top, P.bot, Math.max(0, g)),
          ms = fbm(u * .8 + 9, v * .8 + 4), lt = fbm(u * 1.7 + 2, v * 1.7 + 6);
      c = mix(c, P.moss, Math.max(0, Math.min(1, (ms - .52) * 3.2)) * .5);                     /* soft moss beds */
      c = mix(c, P.lit, Math.max(0, Math.min(1, (lt - .58) * 3)) * (night ? .3 : .4));          /* sun / moon patches */
      if (peb[i0]) { c = mix(c, P.stone, peb[i0] * .7); c = mix(c, P.stoneHi, hi[i0] * .8); }
      var ex = Math.min(x, cols - 1 - x) / 30, ey = Math.min(y, rows - 1 - y) / 30,          /* shade toward the banks */
          bank = 1 - (1 - Math.min(1, Math.min(ex, ey))) * (night ? .45 : .2);
      var i = i0 * 3; floor[i] = c[0] * bank; floor[i + 1] = c[1] * bank; floor[i + 2] = c[2] * bank;
    }
  }

  function size() {
    var w = area.clientWidth, h = area.clientHeight,
        nc = Math.max(8, Math.ceil(w / S)), nr = Math.max(8, Math.ceil(h / S));
    if (nc === cols && nr === rows) return;
    cols = nc; rows = nr; cv.width = cols; cv.height = rows;
    cur = new Float32Array(cols * rows); prev = new Float32Array(cols * rows);
    img = cx.createImageData(cols, rows);
    buildFloor(); draw();
  }

  function disturb(px, py, r, amt) {                 /* px/py in desk css px */
    var gx = px / S, gy = py / S, R = Math.ceil(r);
    for (var y = -R; y <= R; y++) for (var x = -R; x <= R; x++) {
      var X = Math.round(gx) + x, Y = Math.round(gy) + y, d = Math.sqrt(x * x + y * y);
      if (X < 1 || Y < 1 || X >= cols - 1 || Y >= rows - 1 || d > r) continue;
      cur[Y * cols + X] += amt * (Math.cos(d / r * Math.PI) + 1) / 2;
    }
  }

  function step() {
    var c = cols, n = prev;                           /* next state is written over prev */
    for (var y = 1; y < rows - 1; y++) for (var x = 1, i = y * c + 1; x < c - 1; x++, i++) {
      var v = (cur[i - 1] + cur[i + 1] + cur[i - c] + cur[i + c]) * .5 - n[i];
      n[i] = v * .978;                               /* ripples fade a little sooner */
    }
    prev = cur; cur = n;
  }

  function draw() {
    var d = img.data, c = cols, R = 5, spec = night ? .7 : 1;   /* softer light, less bending */
    for (var y = 0; y < rows; y++) for (var x = 0; x < c; x++) {
      var i = y * c + x,
          dx = (x > 0 && x < c - 1) ? cur[i - 1] - cur[i + 1] : 0,
          dy = (y > 0 && y < rows - 1) ? cur[i - c] - cur[i + c] : 0,
          sx = Math.min(c - 1, Math.max(0, Math.round(x + dx * R))),   /* refraction: look at the floor */
          sy = Math.min(rows - 1, Math.max(0, Math.round(y + dy * R))),  /* through the tilted surface   */
          f = (sy * c + sx) * 3, l = (dx + dy) * 42 * spec,              /* light from the top left      */
          o = i * 4;
      d[o] = floor[f] + l; d[o + 1] = floor[f + 1] + l; d[o + 2] = floor[f + 2] + l * (night ? .7 : 1); d[o + 3] = 255;
    }
    cx.putImageData(img, 0, 0);
  }

  /* ── lily pads (decor): drift, get pushed down the water's slope and by the cursor ── */
  var PAD = [
    '<svg viewBox="-50 -50 100 100"><path d="M0 0 4-46A46 46 0 1 1-10-45Z" fill="#7FB069"/>' +
      '<path d="M0 0 4-46A46 46 0 1 1-10-45Z" fill="none" stroke="#5E8F4C" stroke-width="2"/>' +
      '<g stroke="#9CCB7F" stroke-width="1.6" fill="none" stroke-linecap="round"><path d="M0 0 30-30M0 0 42 8M0 0 22 38M0 0-20 40M0 0-42 12M0 0-38-24"/></g>' +
      '<ellipse cx="-18" cy="-14" rx="12" ry="6" fill="#fff" opacity=".14" transform="rotate(-30 -18 -14)"/></svg>',
    '<svg viewBox="-50 -50 100 100"><path d="M0 0-6-46A46 46 0 1 0 10-45Z" fill="#94C278"/>' +
      '<path d="M0 0-6-46A46 46 0 1 0 10-45Z" fill="none" stroke="#6B9C55" stroke-width="2"/>' +
      '<g stroke="#B5DB98" stroke-width="1.6" fill="none" stroke-linecap="round"><path d="M0 0-30-30M0 0-42 8M0 0-22 38M0 0 20 40M0 0 42 12M0 0 38-24"/></g></svg>',
    '<svg viewBox="-50 -50 100 100"><path d="M0 0 4-46A46 46 0 1 1-10-45Z" fill="#7FB069"/>' +
      '<g stroke="#9CCB7F" stroke-width="1.6" fill="none" stroke-linecap="round"><path d="M0 0 30-30M0 0 42 8M0 0-20 40M0 0-38-24"/></g>' +
      '<g transform="translate(8 6)"><g fill="#FFFDF5" stroke="#E2EBC8" stroke-width="1">' +
      '<ellipse cx="0" cy="-11" rx="6" ry="11"/><ellipse cx="0" cy="-11" rx="6" ry="11" transform="rotate(72)"/>' +
      '<ellipse cx="0" cy="-11" rx="6" ry="11" transform="rotate(144)"/><ellipse cx="0" cy="-11" rx="6" ry="11" transform="rotate(216)"/>' +
      '<ellipse cx="0" cy="-11" rx="6" ry="11" transform="rotate(288)"/></g><circle r="5" fill="#EAD86A"/></g></svg>',
    /* 3: a pink lotus resting on its pad */
    '<svg viewBox="-50 -50 100 100"><path d="M0 0-6-46A46 46 0 1 0 10-45Z" fill="#88BB6C"/>' +
      '<path d="M0 0-6-46A46 46 0 1 0 10-45Z" fill="none" stroke="#629552" stroke-width="2"/>' +
      '<g stroke="#A9D38C" stroke-width="1.6" fill="none" stroke-linecap="round"><path d="M0 0-30-30M0 0-42 8M0 0 20 40M0 0 42 12"/></g>' +
      '<g transform="translate(-6 8)"><g fill="#F7B9CB" stroke="#E68FAB" stroke-width="1">' +
      [0, 45, 90, 135, 180, 225, 270, 315].map(function (a) { return '<path d="M0 0C-7-8-6-19 0-25 6-19 7-8 0 0Z" transform="rotate(' + a + ')"/>'; }).join('') +
      '</g><g fill="#FCD9E3" stroke="#F0A5BC" stroke-width=".8">' +
      [22, 82, 142, 202, 262, 322].map(function (a) { return '<path d="M0 0C-5-6-4-13 0-17 4-13 5-6 0 0Z" transform="rotate(' + a + ')"/>'; }).join('') +
      '</g><circle r="4.5" fill="#F2D35B"/><circle r="4.5" fill="none" stroke="#E0B93E" stroke-dasharray="1.4 1.4"/></g></svg>',
    /* 4: a little frog sunning itself (seen from above) */
    '<svg viewBox="-50 -50 100 100"><path d="M0 0 4-46A46 46 0 1 1-10-45Z" fill="#7FB069"/>' +
      '<path d="M0 0 4-46A46 46 0 1 1-10-45Z" fill="none" stroke="#5E8F4C" stroke-width="2"/>' +
      '<g stroke="#9CCB7F" stroke-width="1.6" fill="none" stroke-linecap="round"><path d="M0 0 42 8M0 0 22 38M0 0-20 40M0 0-42 12"/></g>' +
      '<g class="frog" transform="translate(2 4)">' +
      '<path d="M-12 8C-27 4-30 22-17 24-12 25-8 20-9 14Z" fill="#4F8A3A"/><path d="M12 8C27 4 30 22 17 24 12 25 8 20 9 14Z" fill="#4F8A3A"/>' +
      '<ellipse cx="-14" cy="-6" rx="5" ry="3" fill="#4F8A3A" transform="rotate(-30 -14 -6)"/><ellipse cx="14" cy="-6" rx="5" ry="3" fill="#4F8A3A" transform="rotate(30 14 -6)"/>' +
      '<ellipse cy="4" rx="14" ry="16" fill="#6DAE4E"/><ellipse cy="-11" rx="12.5" ry="9.5" fill="#6DAE4E"/>' +
      '<circle cx="-4" cy="4" r="2.4" fill="#548F3C"/><circle cx="5" cy="9" r="1.8" fill="#548F3C"/><circle cx="2" cy="-1" r="1.5" fill="#548F3C"/>' +
      '<circle cx="-7.5" cy="-17" r="5.2" fill="#6DAE4E"/><circle cx="7.5" cy="-17" r="5.2" fill="#6DAE4E"/>' +
      '<circle cx="-7.5" cy="-18" r="2.7" fill="#22331A"/><circle cx="7.5" cy="-18" r="2.7" fill="#22331A"/>' +
      '<circle cx="-6.6" cy="-19" r=".9" fill="#fff"/><circle cx="8.4" cy="-19" r=".9" fill="#fff"/>' +
      '<ellipse cx="-3" cy="-6" rx="6" ry="3" fill="#fff" opacity=".18"/></g></svg>'
  ];
  var PAD_AT = [[.07, .12, 96, 0], [.9, .1, 70, 1], [.46, .55, 84, 2], [.08, .7, 138, 4], [.93, .58, 104, 0], [.6, .92, 108, 3], [.24, .93, 58, 0],
    /* around the title and description (kept clear of the words) */
    [.8, .32, 100, 3, 1], [.95, .78, 66, 0, 1], [.68, .86, 54, 1, 1]];
  function makePads() {
    PAD_AT.forEach(function (a) {
      var el = document.createElement('span');
      el.className = 'pad'; el.setAttribute('aria-hidden', 'true'); el.innerHTML = PAD[a[3]];
      el.style.width = el.style.height = a[2] + 'px';
      area.insertBefore(el, cv.nextSibling);
      pads.push({ el: el, fx: a[0], fy: a[1], x: 0, y: 0, vx: 0, vy: 0, r: Math.random() * 360, vr: 0, s: a[2], top: !!a[4] });
    });
  }
  function deskTop() { return area === desk ? 0 : desk.getBoundingClientRect().top - area.getBoundingClientRect().top; }
  /* the title + description, so the things floating up there never cover the words */
  var words = [].slice.call(document.querySelectorAll('.pg-hero h1, .pg-hero .lede'));
  function textBox() {
    if (!words.length) return null;
    var a = area.getBoundingClientRect(), b = { l: 1e9, t: 1e9, r: -1e9, b: -1e9 };
    words.forEach(function (el) { var r = el.getBoundingClientRect();
      b.l = Math.min(b.l, r.left - a.left); b.t = Math.min(b.t, r.top - a.top);
      b.r = Math.max(b.r, r.left - a.left + Math.min(r.width, el.scrollWidth)); b.b = Math.max(b.b, r.bottom - a.top); });
    b.t -= 50; b.l -= 20; b.r += 24; b.b += 20;
    return b;
  }
  function roomUp() { var b = textBox(); return b && area.clientWidth - b.r > 150 ? b : null; }  /* space beside the words? */
  function clearOfWords(o, rad, b) {               /* nudge something out of the text block, toward the open side */
    if (!b || o.x + rad < b.l || o.x - rad > b.r || o.y + rad < b.t || o.y - rad > b.b) return;
    o.x += (b.r + rad - o.x) * .08; if (o.vx !== undefined) o.vx = Math.abs(o.vx) * .5;
  }
  function placePads() {
    var w = area.clientWidth, h = area.clientHeight, t0 = deskTop();
    var b = roomUp();
    pads.forEach(function (p) {
      if (p.top) { p.el.style.display = b ? '' : 'none';
        p.x = p.fx * w; p.y = p.fy * t0; if (b) { p.x = Math.max(p.x, b.r + p.s * .5); } renderPad(p); return; }
      p.x = p.fx * w; p.y = t0 + p.fy * (h - t0); renderPad(p); });
  }
  function renderPad(p) {
    p.el.style.transform = 'translate3d(' + (p.x - p.s / 2).toFixed(1) + 'px,' + (p.y - p.s / 2).toFixed(1) + 'px,0) rotate(' + p.r.toFixed(1) + 'deg)';
  }
  function movePads(t) {
    var w = area.clientWidth, h = area.clientHeight, t0 = deskTop(), tb = roomUp();
    pads.forEach(function (p, k) {
      if (p.top && !tb) return;
      var gx = Math.round(p.x / S), gy = Math.round(p.y / S);
      if (gx > 1 && gy > 1 && gx < cols - 2 && gy < rows - 2) {          /* slide down the wave's slope */
        var i = gy * cols + gx;
        p.vx += (cur[i - 1] - cur[i + 1]) * 3.2; p.vy += (cur[i - cols] - cur[i + cols]) * 3.2;
      }
      if (ptr.x >= 0) {                                                  /* the cursor nudges them */
        var dx = p.x - ptr.x, dy = p.y - ptr.y, dd = Math.sqrt(dx * dx + dy * dy), reach = p.s * .6 + 40;
        if (dd < reach && dd > .1) {
          var sp = Math.min(30, Math.hypot(ptr.x - ptr.px, ptr.y - ptr.py)) * .05 + .05;
          p.vx += dx / dd * sp; p.vy += dy / dd * sp; p.vr += (dx * (ptr.y - ptr.py) - dy * (ptr.x - ptr.px)) * .0006;
        }
      }
      p.vx += Math.sin(t * .00021 + k * 1.7) * .004;                    /* a slow breeze */
      p.vy += Math.cos(t * .00017 + k * 2.3) * .003;
      p.vx *= .965; p.vy *= .965; p.vr *= .95;
      p.x += p.vx; p.y += p.vy; p.r += p.vr + Math.sin(t * .0004 + k) * .02;
      var m = p.s * .35;
      if (p.x < m) { p.x = m; p.vx = Math.abs(p.vx) * .5; } if (p.x > w - m) { p.x = w - m; p.vx = -Math.abs(p.vx) * .5; }
      if (p.top) {                                                     /* intro pads: stay up top, beside the words */
        if (p.y < m) { p.y = m; p.vy = Math.abs(p.vy) * .5; } if (p.y > t0 + 20) { p.y = t0 + 20; p.vy = -Math.abs(p.vy) * .5; }
        clearOfWords(p, p.s * .45, tb);
      } else {
        if (p.y < t0 + m) { p.y = t0 + m; p.vy = Math.abs(p.vy) * .5; }   /* pads stay below the intro */ if (p.y > h - m) { p.y = h - m; p.vy = -Math.abs(p.vy) * .5; }
      }
      renderPad(p);
    });
  }

  /* ── koi gliding slowly under the surface; they dart off if the cursor comes close ── */
  var KOI = [['#F28A3C', '#FFFDF5', 112], ['#FFFDF5', '#EE6B37', 98], ['#F6B54A', '#FBE3A8', 80], ['#EE6B37', '#FFFDF5', 88]], fish = [];
  function koiSvg(c) {
    return '<svg viewBox="-42 -18 84 36" aria-hidden="true">' +
      '<path class="koi-tail" d="M-22 0C-30-4-35-12-41-13-37-5-37 5-41 13-35 12-30 4-22 0Z" fill="' + c[0] + '" opacity=".8"/>' +
      '<ellipse cx="6" cy="-10" rx="7" ry="2.6" transform="rotate(-35 6 -10)" fill="' + c[0] + '" opacity=".7"/>' +
      '<ellipse cx="6" cy="10" rx="7" ry="2.6" transform="rotate(35 6 10)" fill="' + c[0] + '" opacity=".7"/>' +
      '<path d="M31 0C28-8 14-10-2-8-13-6-20-3-24 0-20 3-13 6-2 8 14 10 28 8 31 0Z" fill="' + c[0] + '"/>' +
      '<ellipse cx="10" cy="-2" rx="7" ry="4" fill="' + c[1] + '"/><ellipse cx="-8" cy="2" rx="5" ry="3" fill="' + c[1] + '"/>' +
      '<ellipse cx="22" cy="0" rx="5" ry="4" fill="' + c[1] + '" opacity=".8"/>' +
      '<circle cx="25" cy="-3.6" r="1.2" fill="#2B2A26"/><circle cx="25" cy="3.6" r="1.2" fill="#2B2A26"/></svg>';
  }
  function makeFish() {
    KOI.forEach(function (c, k) {
      var el = document.createElement('span');
      el.className = 'koi'; el.innerHTML = koiSvg(c);
      el.style.width = c[2] + 'px'; el.style.height = (c[2] * 36 / 84) + 'px';
      el.style.setProperty('--tail', (.7 + k * .18) + 's');
      area.insertBefore(el, cv.nextSibling);                   /* under the lily pads and the pieces */
      fish.push({ el: el, w: c[2], h: c[2] * 36 / 84, fx: [.3, .75, .55, .82][k], fy: [.35, .75, .5, .55][k], x: 0, y: 0,
        a: [0, 3, 1.6, 2.4][k], sp: .42, boost: 0, k: k, top: k === 3 });
    });
  }
  function placeFish() {
    var w = area.clientWidth, h = area.clientHeight, t0 = deskTop();
    var b = roomUp();
    fish.forEach(function (f) {
      if (f.top) { f.el.style.display = b ? '' : 'none'; f.x = b ? Math.max(f.fx * w, b.r + 60) : 0; f.y = f.fy * t0; renderFish(f); return; }
      f.x = f.fx * w; f.y = t0 + f.fy * (h - t0); renderFish(f); });
  }
  function renderFish(f) {
    f.el.style.transform = 'translate3d(' + (f.x - f.w / 2).toFixed(1) + 'px,' + (f.y - f.h / 2).toFixed(1) + 'px,0) rotate(' + f.a.toFixed(3) + 'rad)';
  }
  function turnTo(f, want, rate) {
    var d = Math.atan2(Math.sin(want - f.a), Math.cos(want - f.a));
    f.a += Math.max(-rate, Math.min(rate, d));
  }
  function swimUp(f, t, w, top, b) {               /* the koi by the title: loops the open water beside the words */
    var l = b.r + 40, r = w - 50, y0 = 40, y1 = top - 10;
    f.a += Math.sin(t * .00027 + 1.3) * .006;
    if (f.x < l + 40 || f.x > r - 40 || f.y < y0 + 40 || f.y > y1 - 40) turnTo(f, Math.atan2((y0 + y1) / 2 - f.y, (l + r) / 2 - f.x), .025);
    if (ptr.x >= 0) { var dx = f.x - ptr.x, dy = f.y - ptr.y, dd = Math.hypot(dx, dy);
      if (dd < 110) { turnTo(f, Math.atan2(dy, dx), .12); f.boost = Math.min(2.2, f.boost + .35); } }
    f.boost *= .97;
    var v = f.sp * .85 + f.boost;
    f.x = Math.max(l, Math.min(r, f.x + Math.cos(f.a) * v)); f.y = Math.max(y0, Math.min(y1, f.y + Math.sin(f.a) * v));
    renderFish(f);
  }
  function moveFish(t) {
    var w = area.clientWidth, h = area.clientHeight, t0 = deskTop() + 30, m = 90, tb = roomUp();
    fish.forEach(function (f) {
      if (f.top) { if (!tb) return; swimUp(f, t, w, t0 - 30, tb); return; }
      f.a += Math.sin(t * .00023 + f.k * 2.1) * .006;                 /* lazy wandering */
      if (f.x < m || f.x > w - m || f.y < t0 + m || f.y > h - m)          /* edges: swing back toward the middle */
        turnTo(f, Math.atan2((t0 + h) / 2 - f.y, w / 2 - f.x), .02);
      if (ptr.x >= 0) {
        var dx = f.x - ptr.x, dy = f.y - ptr.y, dd = Math.hypot(dx, dy);
        if (dd < 110) { turnTo(f, Math.atan2(dy, dx), .12); f.boost = Math.min(2.6, f.boost + .4); }
      }
      f.boost *= .97;
      var v = f.sp + f.boost;
      f.x += Math.cos(f.a) * v; f.y += Math.sin(f.a) * v;
      f.x = Math.max(10, Math.min(w - 10, f.x)); f.y = Math.max(t0, Math.min(h - 10, f.y));
      if (f.boost > .3 && Math.random() < .05) disturb(f.x, f.y, 3, .25);  /* a little swirl as it darts */
      renderFish(f);
    });
  }

  /* ── lily pad gallery: every piece rests on its own big lily pad, its name on a little wooden sign ── */
  var BIG = [
    ['#7FB069', '#5E8F4C', '#9CCB7F'], ['#8DBE72', '#668F50', '#AED48F'], ['#76A862', '#557F43', '#98C47E']
  ];
  function bigPad(k) {
    var c = BIG[k % BIG.length], flower = k % 3 === 1,
        notch = 'M0 0 6-48A48 48 0 1 1-8-47.3Z';
    return '<svg viewBox="-50 -50 100 100" preserveAspectRatio="none" aria-hidden="true">' +
      '<path d="' + notch + '" fill="' + c[0] + '"/>' +
      '<path d="' + notch + '" fill="none" stroke="' + c[1] + '" stroke-width="1.6"/>' +
      '<path d="M0 0 6-48A48 48 0 1 1-8-47.3Z" fill="none" stroke="#fff" stroke-opacity=".12" stroke-width="5" transform="scale(.9)"/>' +
      '<g stroke="' + c[2] + '" stroke-width="1.1" fill="none" stroke-linecap="round" opacity=".9">' +
      '<path d="M0 0 32-35M0 0 46-8M0 0 40 24M0 0 18 44M0 0-12 46M0 0-36 30M0 0-47 2M0 0-38-28M0 0-22-42"/></g>' +
      '<ellipse cx="-20" cy="-20" rx="16" ry="7" fill="#fff" opacity=".1" transform="rotate(-40 -20 -20)"/>' +
      (flower ? '<g transform="translate(34 30) scale(.62)"><g fill="#FFFDF5" stroke="#E2EBC8" stroke-width="1">' +
        '<ellipse cy="-11" rx="6" ry="11"/><ellipse cy="-11" rx="6" ry="11" transform="rotate(72)"/>' +
        '<ellipse cy="-11" rx="6" ry="11" transform="rotate(144)"/><ellipse cy="-11" rx="6" ry="11" transform="rotate(216)"/>' +
        '<ellipse cy="-11" rx="6" ry="11" transform="rotate(288)"/></g><circle r="5" fill="#EAD86A"/></g>' : '') +
      '</svg>';
  }
  [].slice.call(desk.querySelectorAll('.print')).forEach(function (el, k) {
    var pad = document.createElement('span'), cap = el.querySelector('.print-cap b'), sign = document.createElement('span');
    pad.className = 'lp-pad'; pad.setAttribute('aria-hidden', 'true'); pad.innerHTML = bigPad(k);
    pad.style.setProperty('--fx', k % 2 ? -1 : 1);        /* oval pads: mirror every other one so the notches vary */ pad.style.animationDelay = (-k * 1.7) + 's';
    el.insertBefore(pad, el.firstChild);
    sign.className = 'lp-sign'; sign.setAttribute('aria-hidden', 'true');
    sign.innerHTML = '<b>' + (cap ? cap.textContent : '') + '</b>';
    sign.style.setProperty('--sr', (k % 2 ? 5 : -6) + 'deg');
    el.appendChild(sign);
    el.addEventListener('pointerdown', function () { var c = el.getBoundingClientRect(), d = area.getBoundingClientRect();
      disturb(c.left + c.width / 2 - d.left, c.top + c.height / 2 - d.top, Math.min(26, c.width / S / 2.2), 1.2); });
  });
  desk.classList.add('lily');

  /* ── pointer: wake, splash, carried pieces ── */
  function local(e) { var r = area.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; }
  area.addEventListener('pointermove', function (e) {
    var p = local(e); ptr.px = ptr.x < 0 ? p[0] : ptr.x; ptr.py = ptr.y < 0 ? p[1] : ptr.y; ptr.x = p[0]; ptr.y = p[1];
    var sp = Math.hypot(ptr.x - ptr.px, ptr.y - ptr.py);
    if (sp < 1.5) return;
    if (ptr.carry) disturb(ptr.x, ptr.y, 9, Math.min(1.1, .25 + sp * .025));   /* a piece dragged through the water */
    else disturb(ptr.x, ptr.y, 5, Math.min(.6, .1 + sp * .018));        /* fingertip wake */
    if (!running) kick();
  });
  area.addEventListener('pointerleave', function () { ptr.x = ptr.y = -1; });
  area.addEventListener('pointerdown', function (e) {
    var p = local(e), it = e.target.closest('.print,.desk-item,.desk-tidy,a,button,input');
    ptr.down = true; ptr.carry = it && !it.classList.contains('desk-tidy') ? it : null;
    if (!it) { disturb(p[0], p[1], 9, 3); disturb(p[0], p[1], 4, -1.2); }    /* tap the water: splash */
    if (!running) kick();
  });
  window.addEventListener('pointerup', function () {
    if (ptr.carry) {                                                         /* drop the piece back in */
      var r = ptr.carry.getBoundingClientRect(), d = area.getBoundingClientRect(),
          x = r.left + r.width / 2 - d.left, y = r.top + r.height / 2 - d.top;
      disturb(x, y, Math.min(30, r.width / S / 2.5), 1.6);
    }
    ptr.down = false; ptr.carry = null;
  });

  /* ── loop ── */
  var calm = 0;
  function frame(t) {
    if (!running) return;
    if (!reduce && t > nextDrop) {                                           /* a drop now and then */
      disturb(Math.random() * area.clientWidth, Math.random() * area.clientHeight, 4, 1);
      nextDrop = t + 2200 + Math.random() * 3200;
    }
    step();                                          /* one step a frame: slow, calm ripples */
    draw(); movePads(t); moveFish(t);
    requestAnimationFrame(frame);
  }
  function kick() { if (running || !inView || document.hidden) return; running = true; requestAnimationFrame(frame); }
  function stop() { running = false; }

  makePads(); makeFish(); size(); placePads(); placeFish();
  if (reduce) { draw(); }
  new MutationObserver(function () { buildFloor(); draw(); }).observe(root, { attributes: true, attributeFilter: ['data-theme'] });
  var rt; window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(function () { size(); placePads(); placeFish(); }, 150); });
  if ('ResizeObserver' in window) new ResizeObserver(function () { size(); }).observe(area);
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (es) { inView = es[0].isIntersecting; inView ? (!reduce && kick()) : stop(); }).observe(area);
  } else if (!reduce) kick();
  document.addEventListener('visibilitychange', function () { document.hidden ? stop() : (!reduce && kick()); });
})();
