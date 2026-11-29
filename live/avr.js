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
  function setup(fig) {
    const cv = fig.querySelector('canvas');
    const W = +cv.getAttribute('width'), H = +cv.getAttribute('height');
    const d = Math.min(window.devicePixelRatio || 1, 2);
    cv.width = W * d; cv.height = H * d;
    const ctx = cv.getContext('2d'); ctx.setTransform(d, 0, 0, d, 0, 0);
    const ctrl = fig.querySelector('.ctrl');
    const pos = e => { const r = cv.getBoundingClientRect(); return { x: (e.clientX - r.left) * W / r.width, y: (e.clientY - r.top) * H / r.height }; };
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
    ctx.font = `${o.w || 500} ${o.size || 13}px ${o.mono ? 'ui-monospace,SFMono-Regular,Menlo,monospace' : 'system-ui,-apple-system,Segoe UI,sans-serif'}`;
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
    const per = Math.max(8, Math.floor(maxW / ((o.size || 13) * .56))); let line = '', yy = y;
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
    try { all.push(make(fig)); } catch (e) { fig.querySelector('.ctrl').textContent = 'This illustration could not start in your browser.'; }
  });
})();
