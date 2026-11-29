// Live illustration "shots", generated from live.js by tools/split_live.py. Edit live.js, not this file.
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
  // Few-shot detection: a prompt, a few examples, and how much the pick matters
  demos.shots = fig => {
    const D = setup(fig), { ctx, W, H } = D;
    const PX = 20, PY = 20, PW = 420, PH = H - 40;
    const NEW = { x: .66, y: .38 }, OLD = [{ x: .25, y: .3 }, { x: .5, y: .75 }, { x: .82, y: .72 }], PROMPT = { x: .53, y: .45 };
    let K = 3, mode = 1, shots = [], hist = {};
    const pts = [];
    const blob = (c, n, s, cls) => { for (let i = 0; i < n; i++) pts.push({ x: c.x + gauss() * s, y: c.y + gauss() * s, cls }); };
    blob(NEW, 22, .07, 1); OLD.forEach(o => blob(o, 26, .07, 0)); for (let i = 0; i < 40; i++) pts.push({ x: rnd(.03, .97), y: rnd(.03, .97), cls: 0 });
    const pick = () => { shots = Array.from({ length: K }, () => ({ x: NEW.x + gauss() * .07, y: NEW.y + gauss() * .07 })); };
    const centre = () => {
      if (!K) return mode ? PROMPT : null;
      const m = { x: shots.reduce((s, p) => s + p.x, 0) / K, y: shots.reduce((s, p) => s + p.y, 0) / K };
      if (!mode) return m;
      const a = K / (K + 3); return { x: (1 - a) * PROMPT.x + a * m.x, y: (1 - a) * PROMPT.y + a * m.y };
    };
    const ap = c => {
      if (!c) return 0;
      const r = pts.map(p => ({ d: Math.hypot(p.x - c.x, p.y - c.y), pos: p.cls })).sort((a, b) => a.d - b.d);
      const npos = r.filter(p => p.pos).length; let tp = 0, s = 0;
      r.forEach((p, i) => { if (p.pos) { tp++; s += tp / (i + 1); } });
      return s / npos;
    };
    const X = x => PX + x * PW, Y = y => PY + y * PH;
    const demo = {
      draw() {
        ctx.clearRect(0, 0, W, H);
        rr(ctx, PX, PY, PW, PH, 6); ctx.strokeStyle = C.line; ctx.lineWidth = 1; ctx.stroke();
        pts.forEach(p => { ctx.fillStyle = p.cls ? C.b : C.mu; ctx.globalAlpha = p.cls ? .55 : .35; ctx.beginPath(); ctx.arc(X(p.x), Y(p.y), 3.2, 0, 7); ctx.fill(); });
        ctx.globalAlpha = 1;
        shots.forEach(p => { ctx.strokeStyle = C.b; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(X(p.x), Y(p.y), 6, 0, 7); ctx.stroke(); });
        if (mode) { txt(ctx, '★', X(PROMPT.x), Y(PROMPT.y) + 6, { size: 18, align: 'center', color: C.c }); txt(ctx, 'text prompt', X(PROMPT.x) + 12, Y(PROMPT.y) - 8, { size: 11, color: C.c }); }
        const c = centre();
        if (c) { ctx.strokeStyle = C.a; ctx.lineWidth = 2; ctx.setLineDash([5, 4]); ctx.beginPath(); ctx.arc(X(c.x), Y(c.y), .13 * PW, 0, 7); ctx.stroke(); ctx.setLineDash([]);
          ctx.fillStyle = C.a; ctx.beginPath(); ctx.arc(X(c.x), Y(c.y), 4, 0, 7); ctx.fill(); }
        txt(ctx, 'Red: the new object. Gray: other classes and background. Circles: the labeled examples.', PX + 6, PY + PH + 14, { size: 11, color: C.mu });
        // right: AP for this pick and earlier picks at the same K
        const a = ap(c), key = mode + ':' + K, h = hist[key] || [];
        const RX = 480, RW = W - RX - 30;
        txt(ctx, 'Average precision for the new object', RX, 40, { size: 12, w: 600 });
        rr(ctx, RX, 52, RW, 16, 5); ctx.fillStyle = C.line; ctx.fill(); rr(ctx, RX, 52, Math.max(3, RW * a), 16, 5); ctx.fillStyle = C.a; ctx.fill();
        txt(ctx, a.toFixed(2), RX + RW, 88, { size: 13, w: 700, align: 'right' });
        txt(ctx, `Other picks of ${K} example${K === 1 ? '' : 's'}`, RX, 130, { size: 12, w: 600 });
        ctx.strokeStyle = C.line; ctx.beginPath(); ctx.moveTo(RX, 160); ctx.lineTo(RX + RW, 160); ctx.stroke();
        h.forEach(v => { ctx.fillStyle = C.b; ctx.globalAlpha = .6; ctx.beginPath(); ctx.arc(RX + RW * v, 160, 5, 0, 7); ctx.fill(); });
        ctx.globalAlpha = 1;
        [0, .5, 1].forEach(v => txt(ctx, String(v), RX + RW * v, 182, { size: 10, color: C.mu, align: 'center' }));
        if (h.length > 1) { const lo = Math.min(...h), hi = Math.max(...h); txt(ctx, `spread ${lo.toFixed(2)} to ${hi.toFixed(2)}`, RX, 210, { size: 12, color: C.mu }); }
        out.textContent = `${K ? K + ' labeled example' + (K === 1 ? '' : 's') : 'No labeled examples'}${mode ? ' plus the text prompt' : ''}: AP ${a.toFixed(2)}.` + (h.length > 1 ? ` Across ${h.length} picks it ranged from ${Math.min(...h).toFixed(2)} to ${Math.max(...h).toFixed(2)}.` : ' Press Pick again to see how much the choice of examples matters.');
      }
    };
    const record = () => { const k = mode + ':' + K; (hist[k] = hist[k] || []).push(ap(centre())); if (hist[k].length > 12) hist[k].shift(); };
    choice(D.ctrl, 'Use', ['Examples only', 'Prompt + examples'], mode, i => { mode = i; if (!mode && !K) { K = 1; ks.value = 1; pick(); } record(); demo.draw(); });
    const ks = slider(D.ctrl, 'Labeled examples', 0, 20, 1, K, v => { K = v; if (!mode && !K) { K = 1; ks.value = 1; } pick(); record(); demo.draw(); });
    button(D.ctrl, 'Pick again', () => { pick(); record(); demo.draw(); });
    const out = readout(D.ctrl);
    pick(); record(); demo.draw();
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
