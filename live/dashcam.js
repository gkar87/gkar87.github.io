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
    const HZ = 66, CX = W / 2, F = 470, CAMH = 1.3, LW = 3.6, EGO = 25, DT = 1 / 20, KEEP = 24;
    let jit = 1.2, cut = 60, cars = [];
    const proj = (X, Y) => ({ x: CX + F * X / Y, y: HZ + F * CAMH / Y });
    const spawn = (c, far) => {
      c.lane = [-1, 0, 1, 2][Math.floor(Math.random() * 4)];
      c.vr = c.lane === 0 ? rnd(-2, 1.5) : rnd(-6, 6) + (c.lane - 0.5);
      c.Y = far ? rnd(70, 100) : rnd(8, 100); c.hist = [];
      if (c.vr < 0 && far) c.Y = rnd(80, 100); if (c.vr > 0 && far) c.Y = rnd(7, 12);
    };
    for (let i = 0; i < 9; i++) { const c = {}; spawn(c, false); cars.push(c); }
    const est = c => {
      if (c.hist.length < 8) return null;
      const n = c.hist.length; let st = 0, sy = 0, stt = 0, sty = 0;
      c.hist.forEach((y, i) => { const t = i * DT; st += t; sy += y; stt += t * t; sty += t * y; });
      const slope = (n * sty - st * sy) / (n * stt - st * st);
      return EGO + slope;
    };
    const demo = {
      cv: D.cv,
      step() {
        cars.forEach(c => {
          c.Y += c.vr * DT;
          if (c.Y < 6 || c.Y > 105) spawn(c, true);
          const v = HZ + F * CAMH / c.Y + gauss() * jit;           // the detector's box bottom, with jitter
          c.hist.push(F * CAMH / Math.max(.5, v - HZ)); if (c.hist.length > KEEP) c.hist.shift();
        });
      },
      draw() {
        ctx.clearRect(0, 0, W, H);
        const VH = 250;
        // road
        const L = proj(-1.5 * LW, 4), R = proj(2.5 * LW, 4);
        ctx.fillStyle = C.soft; ctx.beginPath(); ctx.moveTo(CX, HZ); ctx.lineTo(R.x, VH); ctx.lineTo(L.x, VH); ctx.closePath(); ctx.fill();
        ctx.strokeStyle = C.line; ctx.setLineDash([8, 10]); ctx.lineWidth = 1.5;
        for (const k of [-0.5, 0.5, 1.5]) { const p = proj(k * LW, 4); ctx.beginPath(); ctx.moveTo(CX, HZ); ctx.lineTo(CX + (p.x - CX) * (VH - HZ) / (p.y - HZ), VH); ctx.stroke(); }
        ctx.setLineDash([]); ctx.strokeStyle = C.mu; ctx.beginPath(); ctx.moveTo(20, HZ); ctx.lineTo(W - 20, HZ); ctx.stroke();
        txt(ctx, 'horizon', 24, HZ - 6, { size: 11, color: C.mu });
        // distance marks
        [10, 20, 40, 80].forEach(Y => { const p = proj(2.5 * LW, Y); txt(ctx, Y + ' m', Math.min(W - 10, p.x + 8), p.y + 4, { size: 10, color: C.mu }); });
        const near = [], far = [];
        [...cars].sort((a, b) => b.Y - a.Y).forEach(c => {
          const p = proj(c.lane * LW, c.Y), w = F * 1.8 / c.Y, h = F * 1.4 / c.Y;
          if (p.y > VH + 4 || p.x + w / 2 < 0 || p.x - w / 2 > W) return;
          const used = c.Y <= cut, s = est(c), truth = EGO + c.vr;
          ctx.globalAlpha = used ? 1 : .35;
          rr(ctx, p.x - w / 2, p.y - h, w, h, Math.min(4, w / 6)); ctx.fillStyle = C.bg; ctx.fill(); ctx.strokeStyle = C.a; ctx.lineWidth = 2; ctx.stroke();
          if (s !== null) {
            const e = Math.abs(s - truth) / truth;
            (c.Y < 30 ? near : c.Y > 50 ? far : []).push(e);
            if (used && w > 14) txt(ctx, Math.round(s * 3.6) + ' km/h', p.x, p.y - h - 4, { size: Math.max(9, Math.min(13, w / 4)), align: 'center', w: 700, color: e > .1 ? C.b : C.fg });
          }
          ctx.globalAlpha = 1;
        });
        // our car's hood
        rr(ctx, CX - 120, VH - 4, 240, 30, 14); ctx.fillStyle = C.line; ctx.fill();
        txt(ctx, `our speed ${Math.round(EGO * 3.6)} km/h, from the car`, CX, H - 30, { size: 11, color: C.mu, align: 'center' });
        const med = a => a.length ? a.sort((x, y) => x - y)[Math.floor(a.length / 2)] : null;
        const mn = med(near), mf = med(far);
        txt(ctx, 'Red labels: off by more than 10%.', W - 20, 24, { size: 11, color: C.mu, align: 'right' });
        out.textContent = `Cars under 30 m: speed off by ${mn === null ? '...' : Math.round(mn * 100) + '%'}. Cars over 50 m: off by ${mf === null ? '...' : Math.round(mf * 100) + '%'}. Speeds shown only within ${cut} m.`;
      }
    };
    demo.speed = 1;
    loop(demo, D.ctrl);
    slider(D.ctrl, 'Box jitter (pixels)', 0, 4, .2, jit, v => { jit = v; });
    slider(D.ctrl, 'Show speeds within (m)', 15, 100, 5, cut, v => { cut = v; demo.draw(); });
    const out = readout(D.ctrl);
    for (let i = 0; i < 30; i++) demo.step();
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
