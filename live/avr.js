// Live illustration "avr", generated from live.js by tools/split_live.py. Edit live.js, not this file.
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
  // 8. Seeing past the truck: share another car's sensor view
  demos.avr = fig => {
    const D = setup(fig), { ctx, W, H } = D;
    // A "cut-out": you follow a truck; the truck swerves around a stopped car at the last moment.
    // Your own sensors see the car only once the truck is out of the way. With sharing, the truck's
    // sensors report it earlier, after a network delay. Distances in meters, 4 px per meter.
    const PX = 4, EX = 40, LY = [98, 144], TL = 16, CLEN = 4.6, CUT = 20, TRANGE = 60, REACT = .5, DEC = 7, X0 = 230;
    let kmh = 90, gap = 20, share = false, delay = .2, sim = null, k = 0, hold = 0;
    const smooth = u => u <= 0 ? 0 : u >= 1 ? 1 : u * u * (3 - 2 * u);
    const run = () => {                                   // simulate the whole scene once, then play it back
      const v0 = kmh / 3.6, dt = 1 / 60, S = []; let xe = 0, ve = v0, xt = gap, tCut = null, tOwn = null, tSh = null, tBrake = null, hit = null;
      for (let t = 0; t < 30; t += dt) {
        const tf = xt + TL;                                // truck front
        if (tCut === null && X0 - tf <= CUT) tCut = t;
        const lat = tCut === null ? 0 : smooth((t - tCut) / 1.8);
        if (tOwn === null && lat > .75 && X0 - xe < 150) tOwn = t;
        if (tSh === null && X0 - tf <= TRANGE) tSh = t;
        const known = Math.min(tOwn ?? 1e9, share ? (tSh ?? 1e9) + delay : 1e9);
        if (tBrake === null && known < 1e9 && t >= known + REACT) tBrake = t;
        if (tBrake !== null) ve = Math.max(0, ve - DEC * dt);
        xe += ve * dt; xt += v0 * dt;
        if (xe + CLEN >= X0 && hit === null) { hit = ve; xe = X0 - CLEN; ve = 0; }
        S.push({ t, xe, ve, xt, lat, own: tOwn !== null && t >= tOwn, sh: share && tSh !== null && t >= tSh, shIn: share && tSh !== null && t >= tSh + delay });
        if (ve === 0 && t > (tBrake ?? 0) + 1.5) break;
      }
      const know = Math.min(tOwn ?? 1e9, share ? (tSh ?? 1e9) + delay : 1e9), at = S[Math.min(S.length - 1, Math.round(know * 60))];
      const need = v0 * REACT + v0 * v0 / (2 * DEC);
      sim = { S, v0, need, knewAt: X0 - (at.xe + CLEN), byShare: share && (tSh ?? 1e9) + delay < (tOwn ?? 1e9), hit, stopGap: X0 - (S[S.length - 1].xe + CLEN) };
      k = reduce ? S.length - 1 : 0; hold = 0;
    };
    const demo = {
      cv: D.cv,
      step() { if (!sim) return; if (k < sim.S.length - 1) k++; else if (++hold > 150) { k = 0; hold = 0; } },
      draw() {
        const s = sim.S[k], cam = s.xe - EX / PX, X = m => (m - cam) * PX, done = k === sim.S.length - 1;
        ctx.clearRect(0, 0, W, H);
        ctx.fillStyle = C.line; ctx.fillRect(0, 74, W, 94);
        ctx.save(); ctx.beginPath(); ctx.rect(0, 74, W, 94); ctx.clip();
        ctx.strokeStyle = C.bg; ctx.lineWidth = 2; ctx.setLineDash([16, 12]); ctx.lineDashOffset = (cam * PX) % 28;
        ctx.beginPath(); ctx.moveTo(0, 121); ctx.lineTo(W, 121); ctx.stroke(); ctx.setLineDash([]); ctx.lineDashOffset = 0;
        const ex = X(s.xe), tx = X(s.xt), ty = LY[1] + (LY[0] - LY[1]) * s.lat, ox = X(X0);
        // what the truck hides from you
        if (s.lat < .75) {
          const k1 = (ty - 11 - LY[1]) / (tx - ex), k2 = (ty + 11 - LY[1]) / (tx - ex), far = W + 40;
          ctx.fillStyle = C.fg; ctx.globalAlpha = .13; ctx.beginPath(); ctx.moveTo(tx, ty - 11); ctx.lineTo(far, LY[1] + k1 * (far - ex)); ctx.lineTo(far, LY[1] + k2 * (far - ex)); ctx.lineTo(tx, ty + 11); ctx.closePath(); ctx.fill(); ctx.globalAlpha = 1;
        }
        if (share) { ctx.fillStyle = C.c; ctx.globalAlpha = .13; ctx.beginPath(); ctx.moveTo(tx + TL * PX, ty); ctx.arc(tx + TL * PX, ty, TRANGE * PX, -.32, .32); ctx.closePath(); ctx.fill(); ctx.globalAlpha = 1; }
        ctx.restore();
        // distance marks every 20 m, so the scale is readable
        for (let m = Math.ceil(cam / 20) * 20; X(m) < W; m += 20) { ctx.fillStyle = C.mu; ctx.fillRect(X(m), 168, 1, 6); }
        // the stopped car
        const seen = s.own || s.shIn;
        rr(ctx, ox, LY[1] - 8, CLEN * PX, 16, 4); ctx.fillStyle = seen ? C.b : C.bg; ctx.fill(); ctx.strokeStyle = C.b; ctx.lineWidth = 2; ctx.setLineDash(seen ? [] : [3, 3]); ctx.stroke(); ctx.setLineDash([]);
        if (ox < W - 10) txt(ctx, seen ? 'stopped car' : 'stopped car (hidden)', Math.min(ox + 9, W - 70), 188, { size: 11, w: 600, color: C.b, align: 'center' });
        // truck and you
        rr(ctx, tx, ty - 11, TL * PX, 22, 4); ctx.fillStyle = C.bg; ctx.fill(); ctx.strokeStyle = C.mu; ctx.lineWidth = 2; ctx.stroke();
        txt(ctx, 'truck', tx + TL * PX / 2, ty + 4, { align: 'center', size: 11, w: 700 });
        if (s.sh && s.lat < 1) { ctx.strokeStyle = C.c; ctx.lineWidth = 1.5; ctx.setLineDash([4, 4]); ctx.beginPath(); ctx.moveTo(tx + 10, ty - 12); ctx.quadraticCurveTo((ex + tx) / 2, 60, ex + 8, LY[1] - 10); ctx.stroke(); ctx.setLineDash([]);
          txt(ctx, s.shIn ? 'shared: car stopped ahead' : 'sending…', Math.max(110, (ex + tx) / 2 + 8), 68, { align: 'center', size: 11, w: 600, color: C.c }); }
        rr(ctx, ex, LY[1] - 8, CLEN * PX, 16, 4); ctx.fillStyle = C.a; ctx.fill();
        if (s.ve < sim.v0 - .1 && s.ve > 0) { ctx.fillStyle = C.b; ctx.fillRect(ex - 3, LY[1] - 7, 3, 4); ctx.fillRect(ex - 3, LY[1] + 3, 3, 4); }
        txt(ctx, 'you', ex + 9, 188, { align: 'center', size: 11, w: 700, color: C.a });
        // headline
        const sp = Math.round(s.ve * 3.6);
        let head = s.ve === 0 ? (sim.hit === null ? `Stopped ${sim.stopGap.toFixed(0)} m short of the car.` : '') : s.ve < sim.v0 - .1 ? `Braking: ${sp} km/h` : `Driving at ${sp} km/h, ${gap} m behind the truck`;
        if (sim.hit !== null && done) head = `Too late: you reach the stopped car at ${Math.round(sim.hit * 3.6)} km/h.`;
        txt(ctx, head, 20, 22, { w: 700, size: 15, color: done ? (sim.hit === null ? C.c : C.b) : C.fg });
        txt(ctx, `You see what your own sensors see. ${share ? `Sharing is on: the truck's sensors reach ${TRANGE} m, delay ${Math.round(delay * 1000)} ms.` : 'Sharing is off.'}`, 20, 42, { size: 12, color: C.mu });
        // the budget: how far away the car was when you knew, against what stopping needs
        const bx = 20, bw = W - 40, by = 246, sc = bw / 160;
        txt(ctx, `When you knew: ${sim.knewAt.toFixed(0)} m to go${sim.byShare ? ' (thanks to the truck)' : ''}`, bx, by - 8, { size: 12, w: 600, color: sim.knewAt >= sim.need ? C.c : C.b });
        txt(ctx, `stopping from ${kmh} km/h needs ${sim.need.toFixed(0)} m`, bx + bw, by - 8, { size: 12, color: C.mu, align: 'right' });
        rr(ctx, bx, by, bw, 10, 5); ctx.fillStyle = C.line; ctx.fill();
        rr(ctx, bx, by, Math.min(bw, sim.knewAt * sc), 10, 5); ctx.fillStyle = sim.knewAt >= sim.need ? C.c : C.b; ctx.fill();
        ctx.fillStyle = C.fg; ctx.fillRect(bx + Math.min(bw, sim.need * sc) - 1, by - 4, 2, 18);
        out.textContent = (sim.hit === null ? `You stop ${sim.stopGap.toFixed(0)} m short.` : `You reach the stopped car at ${Math.round(sim.hit * 3.6)} km/h.`) +
          ` You knew about it ${sim.knewAt.toFixed(0)} m before it${sim.byShare ? ', from the truck' : ', once the truck moved'}; stopping from ${kmh} km/h needs ${sim.need.toFixed(0)} m.`;
      }
    };
    const L = loop(demo, D.ctrl);
    const again = () => { run(); demo.draw(); L.kick(); };
    button(D.ctrl, 'Replay', () => { k = 0; hold = 0; demo.draw(); L.kick(); });
    toggle(D.ctrl, 'Share the truck\'s view', share, v => { share = v; again(); });
    slider(D.ctrl, 'Speed (km/h)', 50, 130, 5, kmh, v => { kmh = v; again(); });
    slider(D.ctrl, 'Gap to the truck (m)', 10, 60, 2, gap, v => { gap = v; again(); });
    slider(D.ctrl, 'Sharing delay (ms)', 0, 1500, 50, delay * 1000, v => { delay = v / 1000; again(); });
    const out = readout(D.ctrl);
    run(); demo.draw();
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
