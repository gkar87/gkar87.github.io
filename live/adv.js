// Live illustration "adv", generated from live.js by tools/split_live.py. Edit live.js, not this file.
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
  // 23. Evasion: move one attack flow across a linear detector, with or without realistic constraints
  demos.adv = fig => {
    const D = setup(fig), { ctx, W, H } = D;
    const PX = [56, 396], PY = [24, 252];
    let seed = 7; const sr = () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647; };
    const sg = () => { let u = sr() || .5, v = sr(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v); };
    const benign = Array.from({ length: 40 }, () => [clamp(.56 + .13 * sg(), .02, .98), clamp(.3 + .11 * sg(), .02, .98)]);
    const flood = Array.from({ length: 22 }, () => [clamp(.24 + .07 * sg(), .02, .98), clamp(.76 + .07 * sg(), .02, .98)]);
    const DET = [{ w: [-1, 1.4], b: -.15, name: 'standard detector' }, { w: [-.6, 1.6], b: -.3, name: 'adversarially trained detector' }];
    const MINRATE = .6, X0P = [.25, .72];
    let real = true, hard = false, p = X0P.slice(), path = [p.slice()], state = 'idle', raf = 0;
    const det = () => DET[hard ? 1 : 0];
    const score = q => { const d = det(); return d.w[0] * q[0] + d.w[1] * q[1] + d.b; };
    const P = q => [PX[0] + q[0] * (PX[1] - PX[0]), PY[1] - q[1] * (PY[1] - PY[0])];
    const stepOnce = () => {
      const d = det(), n = Math.hypot(d.w[0], d.w[1]);
      let q = [p[0] - .012 * d.w[0] / n, p[1] - .012 * d.w[1] / n];
      if (real) q = [clamp(Math.max(q[0], p[0]), 0, 1), clamp(Math.max(q[1], MINRATE), 0, 1)];
      else q = [clamp(q[0], 0, 1), clamp(q[1], 0, 1)];
      const moved = Math.hypot(q[0] - p[0], q[1] - p[1]);
      p = q; path.push(p.slice());
      if (score(p) < -.02) state = 'evaded'; else if (moved < 1e-4 || path.length > 150) state = 'held';
    };
    const run = () => {
      p = X0P.slice(); path = [p.slice()]; state = 'running';
      if (reduce) { while (state === 'running') stepOnce(); demo.draw(); return; }
      let lt = 0; const t = ts => { raf = 0; if (ts - lt >= 40) { lt = ts; stepOnce(); demo.draw(); } if (state === 'running') raf = requestAnimationFrame(t); };
      if (!raf) raf = requestAnimationFrame(t);
    };
    const demo = {
      cv: D.cv,
      draw() {
        ctx.clearRect(0, 0, W, H);
        rr(ctx, PX[0], PY[0], PX[1] - PX[0], PY[1] - PY[0], 6); ctx.fillStyle = C.soft; ctx.fill();
        if (real) { const a = P([X0P[0], 1]), b = P([1, MINRATE]); ctx.fillStyle = C.c; ctx.globalAlpha = .12; ctx.fillRect(a[0], a[1], b[0] - a[0], b[1] - a[1]); ctx.globalAlpha = 1;
          txt(ctx, 'still a working flood', b[0] - 6, b[1] - 6, { size: 11, color: C.c, align: 'right', w: 600 }); }
        // boundary: w0 x + w1 y + b = 0
        const d = det(), yAt = x => -(d.w[0] * x + d.b) / d.w[1];
        const a = P([0, yAt(0)]), b = P([1, yAt(1)]);
        ctx.save(); ctx.beginPath(); ctx.rect(PX[0], PY[0], PX[1] - PX[0], PY[1] - PY[0]); ctx.clip();
        ctx.strokeStyle = C.fg; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke(); ctx.restore();
        txt(ctx, 'flagged as attack', PX[0] + 8, PY[0] + 16, { size: 11, color: C.b, w: 600 });
        txt(ctx, 'passed as normal', PX[1] - 8, PY[1] - 8, { size: 11, color: C.a, w: 600, align: 'right' });
        let fa = 0;
        for (const q of benign) { const s = P(q), f = score(q) > 0; if (f) fa++; ctx.fillStyle = C.a; ctx.globalAlpha = .75; ctx.beginPath(); ctx.arc(s[0], s[1], 4, 0, 7); ctx.fill(); ctx.globalAlpha = 1; if (f) { ctx.strokeStyle = C.b; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.arc(s[0], s[1], 7, 0, 7); ctx.stroke(); } }
        for (const q of flood) { const s = P(q); ctx.fillStyle = C.b; ctx.globalAlpha = .55; ctx.fillRect(s[0] - 3.5, s[1] - 3.5, 7, 7); ctx.globalAlpha = 1; }
        ctx.strokeStyle = C.b; ctx.lineWidth = 2; ctx.beginPath(); path.forEach((q, i) => { const s = P(q); i ? ctx.lineTo(s[0], s[1]) : ctx.moveTo(s[0], s[1]); }); ctx.stroke();
        const s = P(p); ctx.fillStyle = C.b; ctx.beginPath(); ctx.arc(s[0], s[1], 8, 0, 7); ctx.fill(); ctx.strokeStyle = C.bg; ctx.lineWidth = 2; ctx.stroke();
        txt(ctx, 'packet size →', PX[1], PY[1] + 20, { size: 11, color: C.mu, align: 'right' });
        ctx.save(); ctx.translate(PX[0] - 12, PY[0]); ctx.rotate(-Math.PI / 2); txt(ctx, 'packets per second →', 0, 0, { size: 11, color: C.mu, align: 'right' }); ctx.restore();
        // panel
        const bx = 420; let y = 40;
        txt(ctx, det().name[0].toUpperCase() + det().name.slice(1), bx, y, { w: 700 }); y += 22;
        txt(ctx, `Normal flows flagged: ${fa} of ${benign.length}`, bx, y, { size: 12, color: fa > 2 ? C.b : C.mu }); y += 20;
        y = para(ctx, real ? 'Attacker may only pad packets and must keep the rate high.' : 'Attacker may change any feature.', bx, y, W - bx - 16, 17, { size: 12, color: C.mu }) + 32;
        let msg;
        if (state === 'idle') msg = 'Press "Attacker tries to evade" to move the red flow toward the normal side.';
        else if (state === 'running') msg = 'Searching for a way across…';
        else if (state === 'evaded') msg = p[1] < MINRATE ? 'It crossed, but only by slowing down below what the flood needs. The attack would no longer work, so this evasion overstates the risk.' : 'It crossed with padding alone, and the flood still works. A real evasion.';
        else msg = 'It could not cross while staying a working flood. The detector held.';
        para(ctx, msg, bx, y, W - bx - 16, 19, { size: 13, w: 600, color: state === 'evaded' && p[1] >= MINRATE ? C.b : C.fg });
        out.textContent = msg + ` ${fa} of ${benign.length} normal flows flagged.`;
      }
    };
    button(D.ctrl, 'Attacker tries to evade', run);
    toggle(D.ctrl, 'Realistic constraints', real, v => { real = v; p = X0P.slice(); path = [p.slice()]; state = 'idle'; demo.draw(); });
    toggle(D.ctrl, 'Adversarial training', hard, v => { hard = v; p = X0P.slice(); path = [p.slice()]; state = 'idle'; demo.draw(); });
    const out = readout(D.ctrl);
    demo.draw();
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
