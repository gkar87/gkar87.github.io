// Live illustration "dashcam", generated from live.js by tools/split_live.py. Edit live.js, not this file.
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
  // Dash-cam traffic: boxes to road positions to speeds; error grows with distance
  demos.dashcam = fig => {
    const D = setup(fig), { ctx, W, H } = D;
    // A dash cam sees each car's box; the bottom edge's height above the hood gives the distance:
    // distance = focal length x camera height / (pixels below the horizon). Far cars sit only a few
    // pixels below the horizon, so a pixel of box jitter is a large distance error, and speed (the
    // change in distance over time) inherits it. Our own speed comes from the car.
    const FW = 440, HZ0 = 112, CX = FW / 2, F = 380, CAMH = 1.3, LW = 3.6, EGO = 25, DT = 1 / 20, KEEP = 24;
    let jit = 1, cut = 60, bumps = false, pitch = 0, cars = [], pts = [], tick = 0, nid = 1;
    const spawn = (c, far) => {
      c.id = nid++; const lanes = [-1, 0, 1, 2].filter(l => !cars.some(o => o !== c && o.lane === l && Math.abs(o.Y - (far ? 100 : 50)) < 25)); c.lane = (lanes.length ? lanes : [2])[Math.floor(Math.random() * (lanes.length || 1))];
      c.vr = c.lane === 0 ? rnd(-.5, 2) : c.lane < 0 ? rnd(-2, 4) : rnd(-7, 5);                  // relative speed, m/s (negative: we close in)
      c.Y = far ? (c.vr < 0 || c.lane === 0 ? rnd(85, 110) : rnd(7, 10)) : rnd(9, 100); c.hist = []; c.hid = false;
      if (!far) { let k = 0; while (k++ < 30 && cars.some(o => o !== c && o.lane === c.lane && Math.abs(o.Y - c.Y) < 12)) c.Y = rnd(9, 100); }
      c.light = Math.random() < .5;
    };
    for (let i = 0; i < 10; i++) { const c = {}; spawn(c, false); cars.push(c); }
    const box = c => { const hz = HZ0 + pitch, x = CX + F * (c.lane * LW - .3) / c.Y, w = F * 1.8 / c.Y, h = F * 1.5 / c.Y, y = hz + F * CAMH / c.Y; return { x, w, h, y }; };
    const est = c => {
      if (c.hist.length < 8) return null;
      const n = c.hist.length; let st = 0, sy = 0, stt = 0, sty = 0;
      c.hist.forEach((y, i) => { const t = i * DT; st += t; sy += y; stt += t * t; sty += t * y; });
      return EGO + (n * sty - st * sy) / (n * stt - st * st);
    };
    const demo = {
      cv: D.cv,
      step() {
        tick++;
        pitch = bumps ? clamp(pitch * .85 + gauss() * .7, -2.5, 2.5) : 0;
        // cars keep their distance from the car ahead in their lane
        for (const c of cars) { const lead = cars.filter(o => o !== c && o.lane === c.lane && o.Y > c.Y).sort((a, b) => a.Y - b.Y)[0];
          if (lead && lead.Y - c.Y < 10 && c.vr > lead.vr) c.vr = lead.vr; }
        cars.forEach(c => { c.Y += c.vr * DT; if (c.Y < 6 || c.Y > 112) spawn(c, true); });
        // a car whose box is mostly covered by a nearer car's box gets no detection: its track is lost
        cars.forEach(c => { const b = box(c); c.hid = cars.some(o => { if (o === c || o.Y >= c.Y) return false; const q = box(o);
          const ox = Math.max(0, Math.min(b.x + b.w / 2, q.x + q.w / 2) - Math.max(b.x - b.w / 2, q.x - q.w / 2)), oy = Math.max(0, Math.min(b.y, q.y) - Math.max(b.y - b.h, q.y - q.h));
          return ox * oy > .6 * b.w * b.h; }); });
        cars.forEach(c => {
          if (c.hid) { c.hist = []; return; }
          const b = box(c), seenY = b.y + gauss() * jit;                 // the detector's box bottom, with jitter
          c.hist.push(F * CAMH / Math.max(.4, seenY - HZ0)); if (c.hist.length > KEEP) c.hist.shift();   // the tracker assumes a level camera
          const s = est(c);
          if (s !== null && tick % 6 === 0) { pts.push({ Y: c.Y, e: Math.abs(s - (EGO + c.vr)) / (EGO + c.vr) }); if (pts.length > 260) pts.shift(); }
        });
      },
      draw() {
        ctx.clearRect(0, 0, W, H);
        const hz = HZ0 + pitch;
        // the camera frame
        ctx.save(); rr(ctx, 0, 0, FW, 300, 8); ctx.clip();
        ctx.fillStyle = C.soft; ctx.fillRect(0, 0, FW, hz);
        ctx.fillStyle = C.line;
        const edge = (X, Y) => ({ x: CX + F * X / Y, y: hz + F * CAMH / Y });
        const l0 = edge(-1.5 * LW, 2), r0 = edge(2.5 * LW, 2);
        ctx.beginPath(); ctx.moveTo(CX, hz); ctx.lineTo(r0.x, r0.y); ctx.lineTo(l0.x, l0.y); ctx.closePath(); ctx.fill();
        ctx.strokeStyle = C.bg; ctx.lineWidth = 1.5; ctx.setLineDash([10, 12]);
        for (const k of [-.5, .5, 1.5]) { const p = edge(k * LW, 2); ctx.beginPath(); ctx.moveTo(CX, hz); ctx.lineTo(p.x, p.y); ctx.stroke(); }
        ctx.setLineDash([]);
        ctx.strokeStyle = C.mu; ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(0, hz); ctx.lineTo(FW, hz); ctx.stroke();
        txt(ctx, 'horizon', 8, hz - 5, { size: 10, color: C.mu });
        [10, 20, 40].forEach(Y => { const y = hz + F * CAMH / Y; ctx.fillStyle = C.mu; ctx.fillRect(0, y, 8, 1); txt(ctx, Y + ' m', 11, y + 4, { size: 10, color: C.mu }); });
        const near = [], far = [], labels = [];
        [...cars].sort((a, b) => b.Y - a.Y).forEach(c => {
          const b = box(c); if (b.x + b.w / 2 < 0 || b.x - b.w / 2 > FW) return;
          // the car, seen from behind
          rr(ctx, b.x - b.w / 2, b.y - b.h, b.w, b.h, Math.min(5, b.w / 6)); ctx.fillStyle = c.light ? C.mu : C.fg; ctx.globalAlpha = .85; ctx.fill(); ctx.globalAlpha = 1;
          ctx.fillStyle = C.soft; ctx.fillRect(b.x - b.w * .36, b.y - b.h * .86, b.w * .72, b.h * .32);
          ctx.fillStyle = C.b; ctx.fillRect(b.x - b.w * .46, b.y - b.h * .42, b.w * .16, b.h * .1); ctx.fillRect(b.x + b.w * .3, b.y - b.h * .42, b.w * .16, b.h * .1);
          if (c.hid) return;
          // the detector's box (jittered) and the tracker's speed
          const s = est(c), truth = EGO + c.vr, e = s === null ? 0 : Math.abs(s - truth) / truth, used = c.Y <= cut;
          if (s !== null) (c.Y < 30 ? near : c.Y > 50 ? far : []).push(e);
          ctx.strokeStyle = s !== null && used && e > .1 ? C.b : C.c; ctx.lineWidth = 1.5;
          ctx.strokeRect(b.x - b.w / 2 - 2, b.y - b.h - 2 + gauss() * jit * .5, b.w + 4, b.h + 3 + gauss() * jit);
          if (s !== null && used && b.w > 12) labels.push({ Y: c.Y, x: b.x, y: b.y - b.h - 6, s: Math.round(s * 3.6) + ' km/h', size: clamp(b.w / 5, 9, 12), col: e > .1 ? C.b : C.c });
        });
        // speed labels, nearest first; a label that would overlap one already drawn is left out
        const placed = [];
        labels.sort((p, q) => p.Y - q.Y).forEach(l => { const w = l.s.length * l.size * .6, r = { x0: l.x - w / 2, x1: l.x + w / 2, y0: l.y - l.size, y1: l.y + 2 };
          if (placed.some(q => r.x0 < q.x1 && r.x1 > q.x0 && r.y0 < q.y1 && r.y1 > q.y0)) return;
          placed.push(r); txt(ctx, l.s, l.x, l.y, { size: l.size, align: 'center', w: 700, color: l.col }); });
        // our hood
        ctx.fillStyle = C.mu; ctx.globalAlpha = .5; ctx.beginPath(); ctx.ellipse(CX, 318, 230, 40, 0, Math.PI, 0); ctx.fill(); ctx.globalAlpha = 1;
        txt(ctx, `our speed: ${Math.round(EGO * 3.6)} km/h, from the car`, CX, 292, { size: 11, color: C.bg, align: 'center', w: 600 });
        ctx.restore();
        ctx.strokeStyle = C.line; ctx.lineWidth = 1; rr(ctx, 0, 0, FW, 300, 8); ctx.stroke();
        // error against distance, from every estimate so far
        const PX0 = 490, PW = 214, PY0 = 30, PH = 200, ex = Y => PX0 + Y / 110 * PW, ey = e => PY0 + PH - Math.min(e, .5) / .5 * PH;
        txt(ctx, 'speed error vs distance', PX0 - 30, 16, { size: 12, w: 600 });
        axes(ctx, PX0, PY0, PW, PH);
        ctx.fillStyle = C.c; ctx.globalAlpha = .08; ctx.fillRect(PX0, ey(.1), PW, PY0 + PH - ey(.1)); ctx.globalAlpha = 1;
        ctx.strokeStyle = C.mu; ctx.setLineDash([3, 4]);
        ctx.beginPath(); ctx.moveTo(PX0, ey(.1)); ctx.lineTo(PX0 + PW, ey(.1)); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(ex(cut), PY0); ctx.lineTo(ex(cut), PY0 + PH); ctx.stroke(); ctx.setLineDash([]);
        for (const [v, l] of [[0, '0'], [.1, '10%'], [.5, '50%+']]) txt(ctx, l, PX0 - 5, ey(v) + 4, { size: 10, color: C.mu, align: 'right' });
        for (const v of [0, 50, 100]) txt(ctx, v + ' m', ex(v), PY0 + PH + 14, { size: 10, color: C.mu, align: 'center' });
        txt(ctx, 'shown up to here', ex(cut) + 4, PY0 + 10, { size: 10, color: C.mu });
        pts.forEach(p => { ctx.fillStyle = p.e > .1 ? C.b : C.c; ctx.globalAlpha = .6; ctx.beginPath(); ctx.arc(ex(p.Y), ey(p.e), 2.3, 0, 7); ctx.fill(); }); ctx.globalAlpha = 1;
        const dpx = Y => (Y * Y / (F * CAMH)).toFixed(Y < 30 ? 1 : 0);
        txt(ctx, `1 px of jitter = ${dpx(20)} m at 20 m,`, PX0 - 30, 268, { size: 11, color: C.mu });
        txt(ctx, `but ${dpx(80)} m at 80 m.`, PX0 - 30, 284, { size: 11, color: C.mu });
        const med = a => a.length ? a.sort((x, y) => x - y)[Math.floor(a.length / 2)] : null;
        const pc = v => v === null ? '…' : v > 1 ? 'over 100%' : Math.round(v * 100) + '%';
        const mn = med(near), mf = med(far), lost = cars.filter(c => c.hid).length;
        out.textContent = `Cars under 30 m: speed off by ${pc(mn)}. Over 50 m: off by ${pc(mf)}. ` +
          `${lost} car${lost === 1 ? '' : 's'} hidden behind another, so not tracked.` + (bumps ? ' Bumps tilt the camera, and every distance shifts with it.' : '');
      }
    };
    demo.speed = .5;      // 20 frames a second of video, played 1.5 times faster than real time
    loop(demo, D.ctrl);
    slider(D.ctrl, 'Box jitter (pixels)', 0, 4, .2, jit, v => { jit = v; pts = []; });
    slider(D.ctrl, 'Show speeds within (m)', 15, 100, 5, cut, v => { cut = v; demo.draw(); });
    toggle(D.ctrl, 'Bumpy road', bumps, v => { bumps = v; pts = []; });
    const out = readout(D.ctrl);
    for (let i = 0; i < 60; i++) demo.step();
    demo.draw();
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
