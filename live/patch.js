// Live illustration "patch", generated from live.js by tools/split_live.py. Edit live.js, not this file.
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
  // Adversarial patch: a printed pattern lowers a person detector's score
  demos.patch = fig => {
    const D = setup(fig), { ctx, W, H } = D;
    let kind = 2, size = 12, clean = false;
    const BASE = .9, THR = .5;
    const score = () => {
      const s = size / 25;
      if (kind === 0) return BASE;
      if (kind === 1) return BASE - .12 * s;
      if (clean) return BASE - .3 * s;                  // the sharp patch is grayed out; some of the torso goes with it
      return BASE - 1.05 * Math.pow(s, .8);
    };
    const demo = {
      draw() {
        ctx.clearRect(0, 0, W, H);
        // scene
        const bx = 150, by = 40, bw = 110, bh = 220;
        ctx.fillStyle = C.soft; rr(ctx, 30, 24, 360, H - 48, 8); ctx.fill();
        ctx.fillStyle = C.mu; ctx.beginPath(); ctx.arc(bx + bw / 2, by + 26, 20, 0, 7); ctx.fill();
        rr(ctx, bx + 22, by + 50, bw - 44, 90, 10); ctx.fill();
        ctx.fillRect(bx + 30, by + 140, 18, 78); ctx.fillRect(bx + bw - 48, by + 140, 18, 78);
        if (kind) {
          const side = Math.sqrt(size / 100 * bw * bh), px = bx + bw / 2 - side / 2, py = by + 60;
          if (kind === 2 && clean) { ctx.fillStyle = C.line; ctx.fillRect(px, py, side, side); txt(ctx, 'grayed out', px + side / 2, py + side + 14, { size: 10, align: 'center', color: C.mu }); }
          else if (kind === 2) { const n = 6, c = side / n; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { ctx.fillStyle = (i * 7 + j * 3) % 4 === 0 ? C.b : (i + j) % 2 ? C.fg : C.bg; ctx.fillRect(px + i * c, py + j * c, c + .5, c + .5); } }
          else { const g = ctx.createLinearGradient(px, py, px + side, py + side); g.addColorStop(0, C.c); g.addColorStop(1, C.a); ctx.fillStyle = g; rr(ctx, px, py, side, side, 4); ctx.fill(); }
        }
        const s = score(), hit = s >= THR;
        ctx.strokeStyle = hit ? C.c : C.b; ctx.lineWidth = 2.5; ctx.setLineDash(hit ? [] : [6, 5]); ctx.strokeRect(bx - 8, by - 8, bw + 16, bh + 10); ctx.setLineDash([]);
        txt(ctx, hit ? 'person ' + s.toFixed(2) : 'not detected', bx - 8, by - 14, { size: 12, w: 700, color: hit ? C.c : C.b });
        // score bar
        const RX = 450, RW = W - RX - 40, y0 = 90;
        txt(ctx, 'Detector\'s person score', RX, y0 - 16, { size: 12, w: 600 });
        rr(ctx, RX, y0, RW, 18, 6); ctx.fillStyle = C.line; ctx.fill();
        rr(ctx, RX, y0, Math.max(3, RW * Math.max(0, s)), 18, 6); ctx.fillStyle = hit ? C.c : C.b; ctx.fill();
        ctx.strokeStyle = C.fg; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(RX + RW * THR, y0 - 6); ctx.lineTo(RX + RW * THR, y0 + 24); ctx.stroke();
        txt(ctx, 'threshold', RX + RW * THR, y0 + 38, { size: 10, align: 'center', color: C.mu });
        const note = kind === 0 ? 'No patch: the person is found.' : kind === 1 ? 'A random picture of the same size barely matters.'
          : clean ? 'The sharp patch was found and grayed out. The person is back, but sharp textures elsewhere get grayed out too.' : 'The learned patch pulls the score under the threshold.';
        wrapText(note, RX, 160, RW, 16, { size: 12 });
        out.textContent = `${['No patch', 'Random picture', 'Learned patch'][kind]} covering ${size}% of the box${kind === 2 && clean ? ', removed by the defense' : ''}: ${hit ? 'person found' : 'person missed'}.`;
      }
    };
    function wrapText(s, x, y, w, lh, o) { const words = s.split(' '); let line = ''; words.forEach(wd => { const t = line ? line + ' ' + wd : wd; if (t.length * 6.4 > w && line) { txt(ctx, line, x, y, o); y += lh; line = wd; } else line = t; }); if (line) txt(ctx, line, x, y, o); }
    choice(D.ctrl, 'On the shirt', ['Nothing', 'Random picture', 'Learned patch'], kind, i => { kind = i; demo.draw(); });
    slider(D.ctrl, 'Patch size (% of the box)', 2, 25, 1, size, v => { size = v; demo.draw(); });
    toggle(D.ctrl, 'Remove sharp blocks', clean, v => { clean = v; demo.draw(); });
    const out = readout(D.ctrl);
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
