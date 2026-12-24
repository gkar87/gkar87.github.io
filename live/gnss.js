// Live illustration "gnss", generated from live.js by tools/split_live.py. Edit live.js, not this file.
// Each <figure class="live" data-demo="..."> gets a canvas demo. These are simplified
// teaching models of each idea; none of them reproduces data or results from a paper.
(() => {
  const reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const css = () => {
    const s = getComputedStyle(document.documentElement), g = k => s.getPropertyValue(k).trim();
    return { fg: g('--fg'), mu: g('--muted'), line: g('--line'), soft: g('--soft'), bg: g('--surface') || g('--bg'),
             a: g('--accent'), b: g('--accent-2'), c: g('--accent-3') };
  };
  let C = css();
  document.addEventListener('themechange', () => { C = css(); all.forEach(d => d.draw && d.draw()); });

  // ---------- small helpers
  // Phone layouts: on narrow screens a demo is drawn as usual on a hidden 720-wide canvas, then its
  // panels are cut out and stacked, each scaled to the phone's width, so labels stay readable.
  // Each entry lists the panels to show, top to bottom, as [x0, y0, x1, y1] in the demo's own units,
  // with an optional fifth number for the largest scale (1.2 if left out); fs enlarges the demo's
  // text in phone layout. A demo with no entry is shown whole.
  const PHONE = {
    jam: { parts: [[0, 0, 720, 210], [0, 210, 360, 282], [360, 210, 720, 282], [40, 280, 680, 300]] },
    tdoa: { parts: [[0, 0, 462, 340], [466, 0, 720, 340]] },
    packet: { parts: [[400, 8, 720, 44], [0, 0, 520, 300]] },
    qubit: { parts: [[30, 0, 300, 300, 1], [320, 20, 720, 240]] },
    shap: { parts: [[8, 15, 712, 300]], fs: 1.3 },
    gnss: { parts: [[0, 0, 720, 160], [0, 160, 720, 300]], fs: 1.15 },
    can: { parts: [[0, 0, 720, 230]], fs: 1.4 },
    avr: { parts: [[0, 0, 720, 280]], fs: 1.35 },
    score: { parts: [[20, 0, 530, 290], [540, 40, 710, 280, 1]] },
    quanv: { parts: [[20, 0, 700, 160], [20, 165, 350, 300], [380, 165, 700, 300]] },
    ffr: { parts: [[10, 0, 350, 370, 1], [370, 30, 705, 310]] },
    flows: { parts: [[0, 0, 720, 290]], fs: 1.35 },
    v2x: { parts: [[0, 0, 720, 240], [40, 240, 680, 290]] },
    leak: { parts: [[20, 0, 450, 290], [470, 20, 720, 290]] },
    ci: { parts: [[0, 0, 720, 285]], fs: 1.1 },
    deletion: { parts: [[10, 0, 300, 240], [340, 10, 710, 250], [60, 262, 660, 300]] },
    rate: { parts: [[10, 0, 375, 170], [375, 0, 710, 170], [10, 175, 400, 290], [410, 180, 710, 340]] },
    rag: { parts: [[10, 0, 470, 270], [480, 40, 712, 240]] },
    tiny: { parts: [[20, 0, 360, 250], [370, 10, 710, 280], [20, 268, 400, 300]] },
    pqc: { parts: [[10, 0, 710, 310]], fs: 1.1 },
    chain: { parts: [[10, 0, 424, 160], [426, 30, 700, 160, 1.06], [20, 195, 640, 230], [10, 255, 420, 280]] },
    fed: { parts: [[15, 0, 340, 250], [338, 0, 710, 300]] },
    adv: { parts: [[0, 0, 410, 300], [410, 20, 710, 170]] },
    rfp: { parts: [[0, 10, 310, 300], [320, 10, 705, 280]] },
    vpriv: { parts: [[15, 0, 430, 300], [435, 5, 710, 290]] },
    evc: { parts: [[30, 0, 720, 245], [40, 245, 680, 290]] },
    soc: { parts: [[10, 0, 470, 300], [10, 300, 710, 330]] },
    dashcam: { parts: [[0, 0, 440, 320], [450, 0, 712, 300]] },
    shots: { parts: [[15, 0, 445, 285], [470, 20, 720, 200], [15, 282, 560, 300]] },
    patch: { parts: [[130, 10, 285, 300, 1], [440, 50, 700, 230]] },
  };
  const narrow = window.matchMedia ? window.matchMedia('(max-width: 560px)') : { matches: false };
  function setup(fig) {
    const cv = fig.querySelector('canvas');
    const W = +cv.getAttribute('width'), H = +cv.getAttribute('height');
    const d = Math.min(window.devicePixelRatio || 1, 2);
    const ctrl = fig.querySelector('.ctrl');
    const spec = PHONE[fig.dataset.demo];
    if (!spec) {
      cv.width = W * d; cv.height = H * d;
      const ctx = cv.getContext('2d'); ctx.setTransform(d, 0, 0, d, 0, 0);
      const pos = e => { const r = cv.getBoundingClientRect(); return { x: (e.clientX - r.left) * W / r.width, y: (e.clientY - r.top) * H / r.height }; };
      return { cv, ctx, W, H, ctrl, pos };
    }
    const off = document.createElement('canvas'); off.width = W * d; off.height = H * d;
    const ctx = off.getContext('2d'); ctx.setTransform(d, 0, 0, d, 0, 0);
    const vis = cv.getContext('2d');
    let parts = [], CW = W, CH = H;
    const plan = () => {
      const phone = narrow.matches;
      ctx.fs = phone ? spec.fs || 1 : 1;
      fig.classList.toggle('phone', phone);
      fig.classList.toggle('phone-wide', phone && spec.parts.length === 1);   // still one wide drawing
      if (phone) {
        const PW = 440, GAP = 12; let y = 0;
        parts = spec.parts.map(([x0, y0, x1, y1, most = 1.2]) => {
          const sw = x1 - x0, sh = y1 - y0, k = Math.min(PW / sw, most), r = { sx: x0, sy: y0, sw, sh, dx: (PW - sw * k) / 2, dy: y, dw: sw * k, dh: sh * k };
          y += r.dh + GAP; return r;
        });
        CW = PW; CH = y - GAP;
      } else { parts = [{ sx: 0, sy: 0, sw: W, sh: H, dx: 0, dy: 0, dw: W, dh: H }]; CW = W; CH = H; }
      cv.width = Math.round(CW * d); cv.height = Math.round(CH * d);
    };
    const blit = () => {
      vis.setTransform(1, 0, 0, 1, 0, 0); vis.clearRect(0, 0, cv.width, cv.height);
      for (const r of parts) vis.drawImage(off, r.sx * d, r.sy * d, r.sw * d, r.sh * d, r.dx * d, r.dy * d, r.dw * d, r.dh * d);
    };
    const pos = e => {
      const b = cv.getBoundingClientRect(), x = (e.clientX - b.left) * CW / b.width, y = (e.clientY - b.top) * CH / b.height;
      for (const r of parts) if (x >= r.dx && x <= r.dx + r.dw && y >= r.dy && y <= r.dy + r.dh) return { x: r.sx + (x - r.dx) * r.sw / r.dw, y: r.sy + (y - r.dy) * r.sh / r.dh };
      return { x: -1e4, y: -1e4 };
    };
    plan();
    fig._phone = { blit, plan };
    return { cv, ctx, W, H, ctrl, pos };
  }
  function button(ctrl, text, fn) { const b = document.createElement('button'); b.type = 'button'; b.textContent = text; b.addEventListener('click', fn); ctrl.appendChild(b); return b; }
  function slider(ctrl, text, min, max, step, val, fn) {
    const l = document.createElement('label'); l.textContent = text + ' ';
    const i = document.createElement('input'); i.type = 'range'; i.min = min; i.max = max; i.step = step; i.value = val;
    i.addEventListener('input', () => fn(+i.value)); l.appendChild(i); ctrl.appendChild(l); return i;
  }
  function readout(ctrl) { const p = document.createElement('span'); p.className = 'read'; p.setAttribute('aria-live', 'polite'); ctrl.appendChild(p); return p; }
  function txt(ctx, s, x, y, o = {}) {
    ctx.font = `${o.w || 500} ${(o.size || 13) * (ctx.fs || 1)}px ${o.mono ? 'ui-monospace,SFMono-Regular,Menlo,monospace' : 'system-ui,-apple-system,Segoe UI,sans-serif'}`;
    ctx.fillStyle = o.color || C.fg; ctx.textAlign = o.align || 'left'; ctx.textBaseline = o.base || 'alphabetic'; ctx.fillText(s, x, y);
  }
  function rr(ctx, x, y, w, h, r) { ctx.beginPath(); ctx.roundRect ? ctx.roundRect(x, y, w, h, r) : ctx.rect(x, y, w, h); }
  // a play/pause pair for demos that move on their own (moving content must be pausable)
  function loop(demo, ctrl) {
    let on = !reduce, raf = 0, vis = true, inView = true;
    const b = button(ctrl, on ? 'Pause' : 'Play', () => { on = !on; b.textContent = on ? 'Pause' : 'Play'; kick(); });
    // steps run on a clock, not per screen frame, so a 120 Hz screen does not play twice as fast;
    // demo.speed (default 1) sets steps per second as a share of 60
    let last = 0, acc = 0;
    const tick = ts => {
      raf = 0; if (!on || !vis) { last = 0; return; }
      const hz = 60 * (demo.speed || 1);
      if (last) acc += Math.min(.1, (ts - last) / 1000); last = ts;
      let n = 0; while (acc >= 1 / hz && n < 4) { demo.step(); acc -= 1 / hz; n++; }
      if (n) demo.draw();
      raf = requestAnimationFrame(tick);
    };
    const kick = () => { if (!raf && on && vis) { last = 0; raf = requestAnimationFrame(tick); } };
    const sync = () => { vis = inView && !document.hidden; kick(); };
    if ('IntersectionObserver' in window) new IntersectionObserver(es => { inView = es[0].isIntersecting; sync(); }).observe(demo.cv);
    document.addEventListener('visibilitychange', sync);
    kick();
    return { kick, playing: () => on };
  }
  const rnd = (a, b) => a + Math.random() * (b - a);
  const gauss = () => { let u = 0, v = 0; while (!u) u = Math.random(); while (!v) v = Math.random(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v); };

  const demos = {};

  // ======================================================================
  // 6. GNSS spoofing: compare GPS with dead reckoning from wheel speed and steering
  demos.gnss = fig => {
    const D = setup(fig), { ctx, W, H } = D;
    // Once a second, compare how far GPS says the car moved over the last few seconds with how far
    // the wheels and steering say it moved. A spoofer drags the GPS fix off slowly. The wheels have
    // their own small error (tire wear and pressure change their size), which sets how small a drag
    // can ever be caught.
    const L = 1500, V = 20, DT = .2, SCALE = .015, SIG = 2.5;             // road length m, speed m/s, step s, wheel-size error, GPS noise m
    const P = s => { s = ((s % L) + L) % L; return { x: s, y: 55 * Math.sin(s / 110) + 25 * Math.sin(s / 41) }; };
    const mx = x => 24 + x / L * (W - 48), my = y => 92 - y * .55;
    let s, t, off, spoof = false, drag = 2, thr = 12, win = 10, gps, odo, res, over, alarm, falseA, caughtAt, startAt;
    const reset = () => { s = 0; t = 0; off = 0; gps = []; odo = [{ x: 0, y: 0 }]; res = []; over = 0; alarm = false; falseA = 0; caughtAt = null; startAt = spoof ? 0 : null; };
    const demo = {
      cv: D.cv,
      step() {
        const p0 = P(s); s += V * DT; t = Math.round((t + DT) * 10) / 10;
        const p1 = P(s), o = odo[odo.length - 1], dx = ((p1.x - p0.x) + L * 1.5) % L - L / 2, k = 1 + SCALE;   // the wheels over-read by 1.5%
        odoPush({ x: o.x + dx * k, y: o.y + (p1.y - p0.y) * k });
        if (spoof) off += drag * DT;
        if (Math.round(t / DT) % 5 === 0) {                              // a GPS fix every second
          const p = P(s); gps.push({ x: p.x + gauss() * SIG, y: p.y + gauss() * SIG + off, tr: p, tt: t, o: odo[odo.length - 1] });
          if (gps.length > 120) gps.shift();
          const k = gps.length - 1 - win;
          if (k >= 0) {
            const a = gps[k], b = gps[gps.length - 1];
            // unwrap the loop of the road so distances are straight-line
            const gx = (b.x - a.x + L * 1.5) % L - L / 2, ox = b.o.x - a.o.x;
            const r = Math.hypot(gx - ox, (b.y - a.y) - (b.o.y - a.o.y));
            res.push({ r, sp: spoof }); if (res.length > 90) res.shift();
            over = r > thr ? over + 1 : 0;
            const now = over >= 3;
            if (now && !alarm) { if (spoof) { if (caughtAt === null) caughtAt = t; } else falseA++; }
            alarm = now;
          }
        }
      },
      draw() {
        ctx.clearRect(0, 0, W, H);
        // map: the road, where the car really is, and the GPS fixes
        ctx.strokeStyle = C.line; ctx.lineWidth = 10; ctx.lineCap = 'round'; ctx.beginPath();
        for (let x = 0; x < L; x += 10) { const p = P(x); x ? ctx.lineTo(mx(p.x), my(p.y)) : ctx.moveTo(mx(p.x), my(p.y)); } ctx.stroke(); ctx.lineCap = 'butt';
        const recent = gps.slice(-25);
        recent.forEach((g, i) => { if (g.x < 0 || g.x > L) return; ctx.fillStyle = C.b; ctx.globalAlpha = .25 + .75 * i / recent.length; ctx.beginPath(); ctx.arc(mx(g.x % L), my(g.y), 2.6, 0, 7); ctx.fill(); });
        ctx.globalAlpha = 1;
        const tr = P(s), last = gps[gps.length - 1];
        if (last && off > 8) { ctx.strokeStyle = C.b; ctx.lineWidth = 1; ctx.setLineDash([3, 3]); ctx.beginPath(); ctx.moveTo(mx(tr.x), my(tr.y)); ctx.lineTo(mx(tr.x), my(tr.y + off)); ctx.stroke(); ctx.setLineDash([]);
          const lx = mx(tr.x), lr = lx > W - 150; txt(ctx, `GPS says ${Math.round(off)} m off`, lx + (lr ? -8 : 8), my(tr.y + off / 2) + 4, { size: 11, color: C.b, w: 600, align: lr ? 'right' : 'left' }); }
        rr(ctx, mx(tr.x) - 7, my(tr.y) - 5, 14, 10, 3); ctx.fillStyle = C.a; ctx.fill();
        txt(ctx, '■ the car', 24, 20, { size: 12, color: C.a, w: 600 }); txt(ctx, '● GPS fixes, one a second', 104, 20, { size: 12, color: C.b, w: 600 });
        txt(ctx, alarm ? 'SPOOFING ALARM' : 'GPS agrees with the wheels', W - 24, 20, { align: 'right', w: 700, color: alarm ? C.b : C.c });
        // the check: GPS distance vs wheel distance over the window
        const y0 = 168, h = 92, x0 = 24, w = W - 48, ymax = Math.max(40, thr * 2), Y = r => y0 + h - Math.min(r, ymax) / ymax * h;
        ctx.strokeStyle = C.line; ctx.lineWidth = 1; ctx.strokeRect(x0, y0, w, h);
        res.forEach((q, i) => { if (q.sp) { ctx.fillStyle = C.b; ctx.globalAlpha = .07; ctx.fillRect(x0 + i / 89 * w - 4, y0, 8, h); ctx.globalAlpha = 1; } });
        ctx.strokeStyle = C.mu; ctx.setLineDash([4, 4]); ctx.beginPath(); ctx.moveTo(x0, Y(thr)); ctx.lineTo(x0 + w, Y(thr)); ctx.stroke(); ctx.setLineDash([]);
        ctx.strokeStyle = C.c; ctx.lineWidth = 1.8; ctx.beginPath(); res.forEach((q, i) => { const x = x0 + i / 89 * w; i ? ctx.lineTo(x, Y(q.r)) : ctx.moveTo(x, Y(q.r)); }); ctx.stroke();
        txt(ctx, `mismatch over the last ${win} s (m), checked once a second`, x0 + 6, y0 + 14, { size: 11, color: C.mu });
        txt(ctx, `alarm at ${thr} m`, x0 + w - 6, Y(thr) - 4, { size: 11, color: C.mu, align: 'right' });
        const floor = V * SCALE * win;
        txt(ctx, `wheel error alone: about ${floor.toFixed(0)} m per ${win} s window`, x0 + w - 6, y0 + 14, { size: 11, color: C.mu, align: 'right' });
        const minDrag = Math.max(0, (thr - floor * .7) / win);
        out.textContent = (spoof ? `Spoofer dragging the fix ${drag} m/s; it is ${Math.round(off)} m off. ` : 'No spoofer. ') +
          (spoof ? (caughtAt !== null ? `Caught after ${Math.round(caughtAt - startAt)} s. ` : alarm ? '' : 'Not caught yet. ') : '') +
          (falseA ? `False alarms: ${falseA}. ` : '') + `With these settings, a drag slower than about ${minDrag.toFixed(1)} m/s hides under the alarm.`;
      }
    };
    const odoPush = p => { odo.push(p); if (odo.length > 2000) odo.splice(0, 1000); };
    demo.speed = .25;   // 5 steps of 0.2 s per real second: real time
    loop(demo, D.ctrl);
    const sb = button(D.ctrl, 'Start spoofing', () => { spoof = !spoof; if (spoof) { startAt = t; caughtAt = null; } else off = 0; sb.textContent = spoof ? 'Stop spoofing' : 'Start spoofing'; setOn(sb, spoof); demo.draw(); });
    slider(D.ctrl, 'Spoofer drag (m/s)', .2, 5, .1, drag, v => { drag = v; });
    slider(D.ctrl, 'Alarm at (m)', 4, 40, 1, thr, v => { thr = v; demo.draw(); });
    slider(D.ctrl, 'Check window (s)', 2, 30, 1, win, v => { win = v; res = []; over = 0; demo.draw(); });
    const out = readout(D.ctrl);
    reset(); for (let i = 0; i < 100; i++) demo.step();
    demo.draw();
    return demo;
  };

  // ---------- more helpers for the second set of demos
  function setOn(b, on) { b.classList.toggle('on', on); b.setAttribute('aria-pressed', on ? 'true' : 'false'); }
  function toggle(ctrl, text, on, fn) { const b = button(ctrl, text, () => { on = !on; setOn(b, on); fn(on); }); setOn(b, on); return b; }
  function choice(ctrl, label, opts, idx, fn) {
    const g = document.createElement('span'); g.className = 'seg'; g.setAttribute('role', 'group'); g.setAttribute('aria-label', label);
    const t = document.createElement('span'); t.className = 'segl'; t.textContent = label; g.appendChild(t); ctrl.appendChild(g);
    const bs = opts.map((o, i) => button(g, o, () => { bs.forEach((b, j) => setOn(b, j === i)); fn(i); }));
    bs.forEach((b, j) => setOn(b, j === idx)); return bs;
  }
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const pal = () => [C.a, C.b, C.c, C.mu];
  // wrap text by an estimated character width (canvas measureText is avoided so the demos stay cheap)
  function para(ctx, s, x, y, maxW, lh, o = {}) {
    const per = Math.max(8, Math.floor(maxW / ((o.size || 13) * (ctx.fs || 1) * .56))); let line = '', yy = y;
    for (const w of s.split(' ')) { if (line && (line + w).length > per) { txt(ctx, line.trim(), x, yy, o); line = ''; yy += lh; } line += w + ' '; }
    if (line) txt(ctx, line.trim(), x, yy, o); return yy;
  }
  function axes(ctx, x, y, w, h) { ctx.strokeStyle = C.mu; ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y + h); ctx.lineTo(x + w, y + h); ctx.stroke(); }

  // ---------- start every demo on the page
  const all = [];
  document.querySelectorAll('figure.live[data-demo]').forEach(fig => {
    const make = demos[fig.dataset.demo];
    if (!make || !fig.querySelector('canvas').getContext) return;
    try {
      const demo = make(fig), ph = fig._phone;
      if (ph) {   // show each new frame through the phone layout, and redo the layout when the screen turns
        const draw = demo.draw;
        demo.draw = function () { const r = draw.apply(this, arguments); ph.blit(); return r; };
        const re = () => { ph.plan(); demo.draw(); };
        narrow.addEventListener ? narrow.addEventListener('change', re) : narrow.addListener && narrow.addListener(re);
        ph.blit();
      }
      all.push(demo);
    } catch (e) { fig.querySelector('.ctrl').textContent = 'This illustration could not start in your browser.'; }
  });
})();
