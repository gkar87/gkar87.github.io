// Live illustration "score", generated from live.js by tools/split_live.py. Edit live.js, not this file.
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

  // ======================================================================
  // 9. Score a trip: harsh events from in-vehicle acceleration
  demos.score = fig => {
    const D = setup(fig), { ctx, W, H } = D;
    // A two-minute city trip from the car's own speed signal: pull away, cruise, stop at lights.
    // Acceleration is the slope of the speed trace; past the line, a brake or start counts as harsh.
    const DT = .25, N = 480, PX = 44, PW = 476;
    let style = .35, thr = 3, sp = [], ac = [], cutAt = [], cur = 0, hold = 0;
    const trip = () => {
      sp = []; ac = []; cutAt = [];
      const s = style, aUp = 1.3 + 2.6 * s, aDn = 1.4 + 3.4 * s, gain = .35 + 1.1 * s;
      const legs = []; let tt = 0;
      while (tt < N * DT) {
        const lim = (Math.random() < .5 ? 50 : 60) / 3.6 * (1 + .12 * s + .04 * gauss());
        const cruise = rnd(16, 30), wait = rnd(3, 9);
        legs.push({ t0: tt, t1: tt + cruise, v: lim, cut: Math.random() < .2 ? tt + rnd(9, cruise - 3) : null });
        legs.push({ t0: tt + cruise, t1: tt + cruise + 9 + wait, v: 0 }); tt += cruise + 9 + wait;
      }
      let v = 0, a = 0, nz = 0;
      for (let i = 0; i < N; i++) {
        const t = i * DT, L = legs.find(l => t >= l.t0 && t < l.t1) || legs[legs.length - 1];
        let want = clamp((L.v - v) * gain, -aDn, aUp);
        if (L.v === 0 && v < 2) want = Math.min(want, -v / .8);                 // creep to a stop
        if (L.cut !== null && L.cut !== undefined && t >= L.cut && t < L.cut + 1.75) {  // a car cuts in: anyone brakes hard here
          want = -4.2; if (!cutAt.length || cutAt[cutAt.length - 1] < i - 12) cutAt.push(i);
        }
        a += clamp(want - a, -2.5 * DT * 4, 2.5 * DT * 4);                      // pedals do not jump: limited jerk
        nz = .7 * nz + gauss() * (.12 + .3 * s);                                  // road bumps and pedal wobble
        v = Math.max(0, v + a * DT);
        const meas = i ? (v - sp[i - 1]) / DT + nz * .6 : 0;                      // acceleration from the speed signal
        sp.push(v); ac.push(v === 0 && a < 0 ? nz * .2 : meas);
      }
      cur = 0; hold = 0;
    };
    // one event per episode: it starts past the line and ends only once the car has clearly eased off
    const events = upto => { const ev = []; let on = false; for (let i = 1; i < upto; i++) { const m = Math.abs(ac[i]); if (!on && m > thr) { on = true; ev.push(i); } else if (on && m < thr * .5) on = false; } return ev; };
    const demo = {
      cv: D.cv,
      step() { if (cur < N) cur++; else if (++hold > 240) trip(); },
      draw() {
        ctx.clearRect(0, 0, W, H);
        const ev = events(cur), score = Math.max(0, 100 - 8 * ev.length), xs = i => PX + i * PW / (N - 1);
        const fromCut = ev.filter(i => cutAt.some(c => i >= c - 2 && i <= c + 10));
        // speed panel, km/h
        txt(ctx, 'speed from the car (km/h)', PX, 16, { size: 12, color: C.mu });
        const sy = v => 118 - v * 3.6 / 80 * 92;
        ctx.strokeStyle = C.line; ctx.lineWidth = 1;
        for (const k of [0, 40, 80]) { ctx.beginPath(); ctx.moveTo(PX, sy(k / 3.6)); ctx.lineTo(PX + PW, sy(k / 3.6)); ctx.stroke(); txt(ctx, String(k), PX - 6, sy(k / 3.6) + 4, { size: 10, color: C.mu, align: 'right' }); }
        for (const i of ev) { ctx.fillStyle = C.b; ctx.globalAlpha = .18; ctx.fillRect(xs(i) - 1, 24, 3, 238); ctx.globalAlpha = 1; }
        for (const c of cutAt) if (c < cur) txt(ctx, 'car cuts in', xs(c), 34, { size: 10, color: C.mu, align: 'center' });
        ctx.strokeStyle = C.a; ctx.lineWidth = 2; ctx.beginPath();
        for (let i = 0; i < cur; i++) { const y = sy(sp[i]); i ? ctx.lineTo(xs(i), y) : ctx.moveTo(xs(i), y); } ctx.stroke();
        // acceleration panel
        const ay = 205, sc = 11;
        txt(ctx, 'acceleration = slope of speed (m/s²)', PX, 140, { size: 12, color: C.mu });
        ctx.fillStyle = C.b; ctx.globalAlpha = .1; ctx.fillRect(PX, 148, PW, Math.max(0, ay - thr * sc - 148)); ctx.fillRect(PX, ay + thr * sc, PW, Math.max(0, 262 - ay - thr * sc)); ctx.globalAlpha = 1;
        ctx.strokeStyle = C.mu; ctx.lineWidth = 1; ctx.setLineDash([5, 5]); for (const s of [-1, 1]) { ctx.beginPath(); ctx.moveTo(PX, ay - s * thr * sc); ctx.lineTo(PX + PW, ay - s * thr * sc); ctx.stroke(); } ctx.setLineDash([]);
        ctx.strokeStyle = C.line; ctx.beginPath(); ctx.moveTo(PX, ay); ctx.lineTo(PX + PW, ay); ctx.stroke();
        txt(ctx, '0', PX - 6, ay + 4, { size: 10, color: C.mu, align: 'right' });
        ctx.strokeStyle = C.fg; ctx.lineWidth = 1.2; ctx.beginPath();
        for (let i = 0; i < cur; i++) { const y = clamp(ay - ac[i] * sc, 150, 260); i ? ctx.lineTo(xs(i), y) : ctx.moveTo(xs(i), y); } ctx.stroke();
        for (const i of ev) { ctx.fillStyle = C.b; ctx.beginPath(); ctx.arc(xs(i), clamp(ay - ac[i] * sc, 150, 260), 5, 0, 7); ctx.fill(); }
        txt(ctx, `harsh-event line: ±${thr.toFixed(1)} m/s²`, PX + PW, 140, { size: 12, color: C.mu, align: 'right' });
        txt(ctx, `time (${Math.round(cur * DT)} of ${N * DT} s) →`, PX + PW, H - 10, { size: 12, color: C.mu, align: 'right' });
        // score ring
        const cx = 628, cy = 92, r = 54;
        ctx.lineWidth = 12; ctx.strokeStyle = C.line; ctx.beginPath(); ctx.arc(cx, cy, r, 0, 7); ctx.stroke();
        ctx.strokeStyle = score > 70 ? C.c : score > 40 ? C.a : C.b; ctx.beginPath(); ctx.arc(cx, cy, r, -Math.PI / 2, -Math.PI / 2 + score / 100 * 2 * Math.PI); ctx.stroke();
        txt(ctx, String(score), cx, cy + 10, { align: 'center', size: 30, w: 700 });
        txt(ctx, 'trip score', cx, cy + 28, { align: 'center', size: 12, color: C.mu });
        const brakes = ev.filter(i => ac[i] < 0).length;
        txt(ctx, `${brakes} harsh brake${brakes === 1 ? '' : 's'}`, cx, 180, { align: 'center', size: 13 });
        txt(ctx, `${ev.length - brakes} harsh start${ev.length - brakes === 1 ? '' : 's'}`, cx, 199, { align: 'center', size: 13 });
        if (fromCut.length) txt(ctx, `${fromCut.length} caused by a cut-in`, cx, 218, { align: 'center', size: 12, color: C.b });
        if (cur >= N) {
          const badge = ev.length === 0 ? 'Badge: smooth trip' : ev.length <= 2 ? 'Badge: nearly smooth' : 'Tip: ease off the pedals';
          rr(ctx, cx - 78, 236, 156, 28, 14); ctx.fillStyle = ev.length <= 2 ? C.c : C.soft; ctx.fill();
          txt(ctx, badge, cx, 255, { align: 'center', size: 12, w: 700, color: ev.length <= 2 ? C.bg : C.fg });
        }
        out.textContent = `${cur >= N ? 'Trip over' : 'Driving'}: ${ev.length} harsh event${ev.length === 1 ? '' : 's'}, score ${score}` +
          (fromCut.length ? `. ${fromCut.length} came from braking for a car that cut in, which the driver could not avoid: the speed signal alone cannot tell.` : '.');
      }
    };
    demo.speed = .25;   // 15 samples a second: the 2-minute trip plays in about 30 seconds
    const L = loop(demo, D.ctrl);
    button(D.ctrl, 'New trip', () => { trip(); demo.draw(); L.kick(); });
    slider(D.ctrl, 'Driving style: calm to aggressive', 0, 1, .05, style, v => { style = v; trip(); demo.draw(); L.kick(); });
    slider(D.ctrl, 'Harsh-event line (m/s²)', 1.5, 5, .1, thr, v => { thr = v; demo.draw(); });
    const out = readout(D.ctrl);
    trip(); cur = reduce ? N : 0; demo.draw();
    return demo;
  };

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
