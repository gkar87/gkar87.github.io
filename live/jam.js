// Live illustration "jam", generated from live.js by tools/split_live.py. Edit live.js, not this file.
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

  // ======================================================================
  // 1. Find the jammer: two checkpoints, intersect the cars each one saw
  demos.jam = fig => {
    const D = setup(fig), { ctx, W, H } = D;
    // two roadside monitoring points; each one hears the GPS-band interference rise and fall as the
    // jamming car passes, and photographs the cars in its camera view at the peak
    const PTS = [{ x: 150, name: 'Point A' }, { x: 570, name: 'Point B' }], CAM = 38, LANES = [108, 146, 184], CL = 34, GAP = 14, BX = 360;
    let cars = [], jam = 0, n = 6, spread = .6, passes = 0, solvedA = 0, solvedBoth = 0, flash = [0, 0], t = 0;
    const hist = [[], []];
    const reset = () => {
      cars = []; const slots = [];
      for (let i = 0; i < n; i++) {
        let lane, x, k = 0;
        do { lane = i % 3; x = rnd(-160, W - 80); k++; } while (k < 50 && slots.some(s => s.lane === lane && Math.abs(s.x - x) < CL + GAP + 6));
        slots.push({ lane, x }); cars.push({ id: i + 1, x, lane, y: LANES[lane], v0: 0, v: 0, hold: 0 });
      }
      cars.forEach(c => { c.v0 = .75 * (1 + spread * .45 * clamp(gauss(), -1.8, 1.8)); c.v = c.v0; });
      jam = Math.floor(Math.random() * n); cars[jam].x = Math.min(cars[jam].x, 40);
      newPass(); hist[0] = []; hist[1] = [];
    };
    const newPass = () => { PTS.forEach(p => { p.photo = null; p.peak = -1; p.rising = false; }); };
    const ahead = (c, lane, d = CL + GAP) => cars.find(o => o !== c && !o.hold && o.lane === lane && o.x > c.x - 2 && o.x - c.x < d);
    const free = (c, lane) => !cars.some(o => o !== c && !o.hold && o.lane === lane && Math.abs(o.x - c.x) < CL + GAP);
    // interference above the noise floor at a point, in dB: power falls with distance squared (20 log10 d);
    // the points are miles apart, so a point hears nothing while the jammer is near the other one
    const power = p => { const J = cars[jam]; if (J.hold) return Math.abs(gauss()) * 1.5; const dx = Math.abs(J.x - p.x), d = Math.hypot(dx, 22 + (J.y - LANES[0]) * .3);
      return Math.max(0, 32 - 20 * Math.log10(d / 22) - Math.max(0, dx - 150) * .2) + Math.abs(gauss()) * 1.5; };
    const demo = {
      cv: D.cv,
      step() {
        t++;
        for (const c of cars) {
          if (c.hold) {                                               // still somewhere in the miles between the points
            if (--c.hold <= 0) { const l = [0, 1, 2].sort(() => Math.random() - .5).find(l => free(c, l)); if (l === undefined) c.hold = 1; else { c.lane = l; c.y = LANES[l]; c.v = c.v0; } }
            continue;
          }
          const lead = ahead(c, c.lane);
          if (lead && lead.v < c.v0 - .05) {                       // stuck behind a slower car: pass if the next lane is clear
            const opts = [c.lane - 1, c.lane + 1].filter(l => l >= 0 && l < 3 && free(c, l) && !ahead(c, l, CL * 3));
            if (opts.length && Math.random() < .08) c.lane = opts[Math.floor(Math.random() * opts.length)];
          }
          const l2 = ahead(c, c.lane);
          c.v = l2 ? Math.min(c.v0, l2.v, (l2.x - c.x - CL) * .05) : c.v + (c.v0 - c.v) * .05;
          const px = c.x; c.x += Math.max(0, c.v); c.y += (LANES[c.lane] - c.y) * .12;
          if (px < BX && c.x >= BX) {                                // the miles between the points, squeezed into the break:
            let x = c.x + (c.v0 / .75 - 1) * 300 + spread * rnd(-600, 600);  // faster cars come out ahead, slower ones fall back
            if (x < BX + 6) { c.hold = Math.ceil((BX + 6 - x) / c.v0); c.x = BX + 6; continue; }  // fell far back: reappears later
            const lanes = [0, 1, 2].sort(() => Math.random() - .5);
            for (let k = 0; k < 40; k++) { const xx = x + (k % 2 ? 1 : -1) * Math.ceil(k / 2) * 12, l = lanes.find(l => !cars.some(o => o !== c && !o.hold && o.lane === l && Math.abs(o.x - xx) < CL + GAP));
              if (l !== undefined && xx > BX) { c.x = xx; c.lane = l; c.y = LANES[l]; break; } }
          }
          if (c.x > W + 40) {
            if (c === cars[jam]) {                                  // the jammer has passed both points: score this pass
              const A = PTS[0].photo, B = PTS[1].photo;
              if (A && B) { passes++; if (A.length === 1) solvedA++; if (A.filter(x => B.includes(x)).length === 1) solvedBoth++; }
              newPass();
            }
            const l = [0, 1, 2].filter(l => !cars.some(o => !o.hold && o.lane === l && o.x < -40 + CL + GAP));
            if (l.length) { c.lane = l[Math.floor(Math.random() * l.length)]; c.y = LANES[c.lane]; c.x = -40 - rnd(0, 30); c.v0 = .75 * (1 + spread * .45 * clamp(gauss(), -1.8, 1.8)); c.v = c.v0; } else c.x = W + 41;
          }
        }
        PTS.forEach((p, i) => {
          const P = power(p); hist[i].push(P); if (hist[i].length > 240) hist[i].shift();
          const J = cars[jam];
          if (!p.photo && J.x > p.x - 3 && J.x < p.x + 3) {          // closest approach = interference peak: take the photo
            p.photo = cars.filter(c => !c.hold && Math.abs(c.x - p.x) < CAM).map(c => c.id).sort((a, b) => a - b); p.peak = hist[i].length - 1; flash[i] = 12;
          }
          if (flash[i]) flash[i]--;
          if (p.peak >= 0 && hist[i].length >= 240) p.peak--;
        });
      },
      draw() {
        ctx.clearRect(0, 0, W, H);
        // road
        ctx.fillStyle = C.line; ctx.fillRect(0, 88, W, 116);
        ctx.strokeStyle = C.bg; ctx.setLineDash([14, 12]); ctx.lineWidth = 2;
        for (const y of [127, 165]) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke(); }
        ctx.setLineDash([]);
        // the two points are miles apart: a break in the drawing
        const bx = BX; ctx.fillStyle = C.bg; ctx.beginPath(); ctx.moveTo(bx - 10, 84); ctx.lineTo(bx + 2, 84); ctx.lineTo(bx - 6, 208); ctx.lineTo(bx - 18, 208); ctx.fill();
        ctx.beginPath(); ctx.moveTo(bx + 10, 84); ctx.lineTo(bx + 22, 84); ctx.lineTo(bx + 14, 208); ctx.lineTo(bx + 2, 208); ctx.fill();
        txt(ctx, 'a few miles: cars reshuffle', bx + 2, 78, { align: 'center', size: 11, color: C.mu });
        PTS.forEach((p, i) => {
          const col = p.photo ? C.b : C.a;
          ctx.fillStyle = col; ctx.globalAlpha = .1 + (flash[i] ? .35 * flash[i] / 12 : 0); ctx.fillRect(p.x - CAM, 88, 2 * CAM, 116); ctx.globalAlpha = 1;
          ctx.fillStyle = col; ctx.fillRect(p.x - 2, 44, 4, 44);
          rr(ctx, p.x - 13, 34, 26, 14, 3); ctx.fill(); ctx.fillStyle = C.bg; ctx.beginPath(); ctx.arc(p.x, 41, 4, 0, 7); ctx.fill();
          txt(ctx, p.name, p.x, 24, { align: 'center', w: 600, size: 13 });
          txt(ctx, 'radio + camera', p.x, 62, { align: 'center', size: 10, color: C.mu });
        });
        for (const c of cars) {
          if (c.hold) continue;
          const isJ = c === cars[jam];
          if (isJ) {
            ctx.strokeStyle = C.b; ctx.lineWidth = 1.5;
            for (const k of [0, 33, 66]) { const r = ((t + k) % 100) / 100; ctx.globalAlpha = (1 - r) * .7; ctx.beginPath(); ctx.arc(c.x, c.y, 10 + r * 54, 0, 7); ctx.stroke(); }
            ctx.globalAlpha = 1;
          }
          rr(ctx, c.x - CL / 2, c.y - 10, CL, 20, 6); ctx.fillStyle = C.bg; ctx.fill(); ctx.strokeStyle = C.mu; ctx.lineWidth = 1.5; ctx.stroke();
          txt(ctx, String(c.id), c.x, c.y + 4, { align: 'center', w: 700, size: 12 });
        }
        // interference trace at each point
        PTS.forEach((p, i) => {
          const x0 = i ? 430 : 20, w = 270, y0 = 216, h = 40, sc = h / 40;
          ctx.strokeStyle = C.line; ctx.lineWidth = 1; ctx.strokeRect(x0, y0, w, h);
          const th = y0 + h - 10 * sc; ctx.strokeStyle = C.mu; ctx.setLineDash([3, 4]); ctx.beginPath(); ctx.moveTo(x0, th); ctx.lineTo(x0 + w, th); ctx.stroke(); ctx.setLineDash([]);
          ctx.strokeStyle = C.b; ctx.lineWidth = 1.4; ctx.beginPath();
          hist[i].forEach((v, k) => { const x = x0 + w - (hist[i].length - 1 - k) * w / 239, y = y0 + h - Math.min(40, v) * sc; k ? ctx.lineTo(x, y) : ctx.moveTo(x, y); }); ctx.stroke();
          if (p.peak >= 0) { const x = x0 + w - (hist[i].length - 1 - p.peak) * w / 239; ctx.fillStyle = C.b; ctx.beginPath(); ctx.arc(x, y0 + h - Math.min(40, hist[i][p.peak] || 0) * sc, 4, 0, 7); ctx.fill(); }
          txt(ctx, `interference at ${p.name[6]}, dB`, x0 + w - 4, y0 + 11, { size: 10, color: C.mu, align: 'right' });
          txt(ctx, p.photo ? `photo at the peak: car${p.photo.length > 1 ? 's' : ''} ` + p.photo.join(', ') : 'waiting for a peak', x0, y0 + h + 15, { size: 12, mono: 1, color: p.photo ? C.b : C.mu });
        });
        const A = PTS[0].photo, B = PTS[1].photo; let msg;
        if (A && B) {
          const both = A.filter(x => B.includes(x));
          msg = both.length === 1 ? `Car ${both[0]} is in both photos: that is the jammer.` : `Cars ${both.join(', ')} are in both photos: they kept driving together.`;
        } else if (A) msg = A.length === 1 ? `Only car ${A[0]} was near the peak at A.` : `${A.length} suspects at A. Waiting for B.`;
        else msg = 'A car is jamming GPS. Watch the trace at A.';
        txt(ctx, msg, W / 2, H - 4, { align: 'center', w: 600, size: 13, color: A && B ? C.b : C.fg });
        out.textContent = msg + (passes ? ` Over ${passes} pass${passes > 1 ? 'es' : ''}: point A alone named the jammer ${solvedA} time${solvedA === 1 ? '' : 's'}, both points together ${solvedBoth}.` : '');
      }
    };
    demo.speed = .8;
    const L = loop(demo, D.ctrl);
    button(D.ctrl, 'New traffic', () => { reset(); passes = solvedA = solvedBoth = 0; demo.draw(); L.kick(); });
    slider(D.ctrl, 'Cars', 4, 16, 1, n, v => { n = v; reset(); passes = solvedA = solvedBoth = 0; demo.draw(); });
    slider(D.ctrl, 'How differently cars drive', 0, 1, .05, spread, v => { spread = v; reset(); passes = solvedA = solvedBoth = 0; demo.draw(); });
    const out = readout(D.ctrl);
    reset(); for (let i = 0; i < 40; i++) demo.step(); demo.draw();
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
    const per = Math.max(8, Math.floor(maxW / ((o.size || 13) * .56))); let line = '', yy = y;
    for (const w of s.split(' ')) { if (line && (line + w).length > per) { txt(ctx, line.trim(), x, yy, o); line = ''; yy += lh; } line += w + ' '; }
    if (line) txt(ctx, line.trim(), x, yy, o); return yy;
  }
  function axes(ctx, x, y, w, h) { ctx.strokeStyle = C.mu; ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y + h); ctx.lineTo(x + w, y + h); ctx.stroke(); }

  // ---------- start every demo on the page
  const all = [];
  document.querySelectorAll('figure.live[data-demo]').forEach(fig => {
    const make = demos[fig.dataset.demo];
    if (!make || !fig.querySelector('canvas').getContext) return;
    try { all.push(make(fig)); } catch (e) { fig.querySelector('.ctrl').textContent = 'This illustration could not start in your browser.'; }
  });
})();
