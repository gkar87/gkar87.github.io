// Live illustration "ffr", generated from live.js by tools/split_live.py. Edit live.js, not this file.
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
  // 11. Fractional frequency reuse: inner share vs throughput and fairness
  demos.ffr = fig => {
    const D = setup(fig), { ctx, W, H } = D;
    const R = 52, cx0 = 172, cy0 = 146, RIN = .6, NU = 36;
    let s = .5, edge = .5, users = [];
    const drop = () => {
      users = Array.from({ length: NU }, (_, i) => {
        const out = i < Math.round(NU * edge), d = out ? rnd(RIN + .02, .84) : Math.sqrt(Math.random()) * RIN, a = rnd(0, 2 * Math.PI);
        return { d, a };
      });
    };
    // invented link model: reuse-1 band efficiency falls with distance; the reuse-3 edge band is cleaner
    const effIn = d => Math.max(.3, 4.2 * (1 - d) ** 1.4), effOut = d => 3 - .8 * d;
    const evalS = sh => {
      const inn = users.filter(u => u.d < RIN), out = users.filter(u => u.d >= RIN);
      const x = [...inn.map(u => sh / (inn.length || 1) * effIn(u.d)), ...out.map(u => (1 - sh) / 3 / (out.length || 1) * effOut(u.d))];
      const T = x.reduce((p, q) => p + q, 0), J = T * T / (x.length * x.reduce((p, q) => p + q * q, 0));
      return { T, J };
    };
    const hex = (cx, cy, r) => { ctx.beginPath(); for (let i = 0; i < 6; i++) { const a = Math.PI / 6 + i * Math.PI / 3; ctx.lineTo(cx + r * Math.cos(a), cy + r * Math.sin(a)); } ctx.closePath(); };
    const demo = {
      cv: D.cv,
      draw() {
        ctx.clearRect(0, 0, W, H);
        const col = [C.a, C.b, C.c];
        const cells = [[0, 0, 0]]; for (let i = 0; i < 6; i++) { const a = i * Math.PI / 3; cells.push([Math.sqrt(3) * R * Math.cos(a), Math.sqrt(3) * R * Math.sin(a), 1 + i % 2]); }
        for (const [dx, dy, band] of cells) {
          const x = cx0 + dx, y = cy0 + dy;
          hex(x, y, R); ctx.fillStyle = col[band]; ctx.globalAlpha = .28; ctx.fill(); ctx.globalAlpha = 1; ctx.strokeStyle = C.mu; ctx.lineWidth = 1; ctx.stroke();
          ctx.beginPath(); ctx.arc(x, y, R * RIN, 0, 7); ctx.fillStyle = C.bg; ctx.fill(); ctx.fillStyle = C.mu; ctx.globalAlpha = .3; ctx.fill(); ctx.globalAlpha = 1;
        }
        for (const u of users) { ctx.fillStyle = u.d < RIN ? C.fg : C.b; ctx.beginPath(); ctx.arc(cx0 + u.d * R * Math.cos(u.a), cy0 + u.d * R * Math.sin(u.a), 3, 0, 7); ctx.fill(); }
        // how the band is cut
        const bx = 24, bw = 300, by = 306;
        txt(ctx, 'How the band is cut', bx, by - 10, { size: 12, color: C.mu, w: 600 });
        const segs = [[s, C.mu, 'every center']].concat([0, 1, 2].map(i => [(1 - s) / 3, col[i], '']));
        let x = bx;
        for (const [w, c] of segs) { rr(ctx, x + 1, by, Math.max(1, w * bw - 2), 20, 4); ctx.fillStyle = c; ctx.globalAlpha = c === C.mu ? .45 : .75; ctx.fill(); ctx.globalAlpha = 1; x += w * bw; }
        txt(ctx, `shared by every cell center: ${Math.round(s * 100)}%`, bx, by + 38, { size: 12 });
        txt(ctx, `edge slices, one per cell color: ${Math.round((1 - s) / 3 * 100)}% each`, bx, by + 56, { size: 12 });

        // curves
        const px = 384, pw = 310, py = 64, ph = 186, pts = [];
        for (let i = 0; i <= 60; i++) { const sh = .05 + .9 * i / 60; pts.push({ sh, ...evalS(sh) }); }
        const Tm = Math.max(...pts.map(p => p.T)), Pm = Math.max(...pts.map(p => p.T / Tm * p.J));
        const best = pts.reduce((b, p) => p.T / Tm * p.J > b.T / Tm * b.J ? p : b);
        axes(ctx, px, py, pw, ph);
        const X = sh => px + (sh - .05) / .9 * pw, Y = v => py + ph - v * ph;
        for (const [key, cc] of [['T', C.a], ['J', C.c], ['P', C.b]]) {
          ctx.strokeStyle = cc; ctx.lineWidth = key === 'P' ? 3 : 2; ctx.beginPath();
          pts.forEach((p, i) => { const v = key === 'T' ? p.T / Tm : key === 'J' ? p.J : p.T / Tm * p.J / Pm; i ? ctx.lineTo(X(p.sh), Y(v)) : ctx.moveTo(X(p.sh), Y(v)); }); ctx.stroke();
        }
        ctx.lineWidth = 1;
        txt(ctx, 'throughput', px, py - 12, { size: 12, color: C.a, w: 700 });
        txt(ctx, 'fairness', px + 86, py - 12, { size: 12, color: C.c, w: 700 });
        txt(ctx, 'throughput × fairness', px + 160, py - 12, { size: 12, color: C.b, w: 700 });
        ctx.strokeStyle = C.fg; ctx.setLineDash([4, 4]); ctx.beginPath(); ctx.moveTo(X(s), py); ctx.lineTo(X(s), py + ph); ctx.stroke(); ctx.setLineDash([]);
        ctx.fillStyle = C.b; ctx.beginPath(); ctx.arc(X(best.sh), Y(best.T / Tm * best.J / Pm), 5, 0, 7); ctx.fill();
        txt(ctx, 'share of the band given to cell centers →', px + pw, py + ph + 18, { align: 'right', size: 12, color: C.mu });
        for (const [cc, lab, dx] of [[C.fg, 'user near the center', 0], [C.b, 'user near the edge', 160]]) {
          ctx.fillStyle = cc; ctx.beginPath(); ctx.arc(px + dx + 5, py + ph + 46, 4, 0, 7); ctx.fill();
          txt(ctx, lab, px + dx + 14, py + ph + 50, { size: 12, color: C.mu });
        }
        const c = evalS(s);
        const msg = `Center share ${Math.round(s * 100)}%: throughput ${Math.round(c.T / Tm * 100)}% of its maximum, fairness ${c.J.toFixed(2)}. Best balance near ${Math.round(best.sh * 100)}%.`;
                out.textContent = msg;
      }
    };
    slider(D.ctrl, 'Share of the band for cell centers', .05, .95, .01, s, v => { s = v; demo.draw(); });
    slider(D.ctrl, 'Users near the cell edge', .1, .9, .05, edge, v => { edge = v; drop(); demo.draw(); });
    button(D.ctrl, 'New user drop', () => { drop(); demo.draw(); });
    const out = readout(D.ctrl);
    drop(); demo.draw();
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
