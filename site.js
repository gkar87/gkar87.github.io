// Site behaviour shared by every page: theme toggle, reading progress, active nav link,
// reveal-on-scroll, publication filters and the hero network animation. No libraries.
(() => {
  const root = document.documentElement;
  const reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---- theme toggle (remembers the choice on this device only)
  try { const t = localStorage.getItem('theme'); if (t) root.dataset.theme = t; } catch (e) {}
  const btn = document.querySelector('.theme');
  if (btn) {
    const dark = () => root.dataset.theme ? root.dataset.theme === 'dark'
      : window.matchMedia('(prefers-color-scheme: dark)').matches;
    const label = () => btn.setAttribute('aria-label', dark() ? 'Switch to light theme' : 'Switch to dark theme');
    label();
    btn.addEventListener('click', () => {
      root.dataset.theme = dark() ? 'light' : 'dark';
      try { localStorage.setItem('theme', root.dataset.theme); } catch (e) {}
      label();
      document.dispatchEvent(new Event('themechange'));
    });
  }

  // ---- reading progress bar in the header
  const bar = document.querySelector('.progress');
  if (bar) {
    const upd = () => {
      const h = document.documentElement.scrollHeight - innerHeight;
      bar.style.setProperty('--p', h > 0 ? Math.min(1, scrollY / h) : 0);
    };
    addEventListener('scroll', upd, { passive: true }); upd();
  }

  // ---- reveal on scroll
  const els = document.querySelectorAll('.reveal');
  if (!('IntersectionObserver' in window) || reduce) {
    els.forEach(e => e.classList.add('in'));
  } else {
    const io = new IntersectionObserver(entries => {
      entries.forEach(en => { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { threshold: 0.12 });
    els.forEach(e => io.observe(e));
    // fallback for browsers that skip observer callbacks: reveal anything scrolled into view
    const check = () => {
      let left = 0;
      els.forEach(e => {
        if (e.classList.contains('in')) return;
        left++;
        const r = e.getBoundingClientRect();
        if (r.top < innerHeight && r.bottom > 0) e.classList.add('in');
      });
      if (!left) removeEventListener('scroll', onScroll);
    };
    let t = 0;
    const onScroll = () => { if (!t) t = setTimeout(() => { t = 0; check(); }, 150); };
    addEventListener('scroll', onScroll, { passive: true });
    setTimeout(check, 600);
  }

  // ---- highlight the nav link of the section on screen (home page only)
  if ('IntersectionObserver' in window) {
    const links = [...document.querySelectorAll('header nav a[href^="#"]')];
    const secs = links.map(a => document.querySelector(a.getAttribute('href'))).filter(Boolean);
    if (secs.length) {
      const so = new IntersectionObserver(entries => {
        entries.forEach(en => {
          if (!en.isIntersecting) return;
          const id = en.target.id === 'work-with-me' ? 'contact' : en.target.id;
          links.forEach(a => a.classList.toggle('active', a.getAttribute('href') === '#' + id));
        });
      }, { rootMargin: '-45% 0px -50% 0px' });
      secs.forEach(s => so.observe(s));
      const ww = document.getElementById('work-with-me'); if (ww) so.observe(ww);
    }
  }

  // ---- research map filter
  const rmap = document.querySelector('.rmap');
  if (rmap) rmap.querySelectorAll('.rm-filter button').forEach(b => b.addEventListener('click', () => {
    rmap.dataset.f = b.dataset.f;
    rmap.querySelectorAll('.rm-filter button').forEach(x => { x.classList.toggle('on', x === b); x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
  }));

  // ---- publication filters (kind, topic, year) and search
  const tools = document.querySelector('.pubtools:not(.pubtopics)');
  if (tools) {
    const q = tools.querySelector('input');
    const btns = [...tools.querySelectorAll('button')];
    const topics = document.querySelector('.pubtopics');
    const dbtns = topics ? [...topics.querySelectorAll('button')] : [];
    const ysel = topics ? topics.querySelector('select') : null;
    const groups = [...document.querySelectorAll('.pubgroup')];
    const count = document.querySelector('.pubcount');
    let kind = 'all', dir = 'all';
    const run = () => {
      const term = (q ? q.value : '').trim().toLowerCase();
      const yr = ysel ? ysel.value : 'all';
      let n = 0;
      groups.forEach(g => {
        const okKind = kind === 'all' || g.dataset.kind === kind;
        let shown = 0;
        g.querySelectorAll('ol.pubs > li').forEach(li => {
          const ok = okKind && (dir === 'all' || li.dataset.dir === dir) &&
            (yr === 'all' || li.dataset.year === yr) &&
            (!term || li.textContent.toLowerCase().includes(term));
          li.hidden = !ok; if (ok) shown++;
        });
        g.hidden = shown === 0; n += shown;
      });
      if (count) count.textContent = n + (n === 1 ? ' item' : ' items') + ' shown';
    };
    const press = (list, b) => list.forEach(x => x.setAttribute('aria-pressed', x === b ? 'true' : 'false'));
    btns.forEach(b => b.addEventListener('click', () => { kind = b.dataset.kind; press(btns, b); run(); }));
    dbtns.forEach(b => b.addEventListener('click', () => { dir = b.dataset.dir; press(dbtns, b); run(); }));
    if (ysel) ysel.addEventListener('change', run);
    if (q) q.addEventListener('input', run);
    run();
  }

  // ---- Cite: BibTeX and APA, each with a copy button
  const citeEl = document.getElementById('cite-data');
  if (citeEl) {
    let data = {};
    try { data = JSON.parse(citeEl.textContent); } catch (e) {}
    const copy = (text, btn) => {
      const done = () => { const t = btn.textContent; btn.textContent = 'Copied'; setTimeout(() => { btn.textContent = t; }, 1600); };
      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(text).then(done, () => fallback(text) && done());
      } else if (fallback(text)) done();
    };
    const fallback = text => {
      const ta = document.createElement('textarea');
      ta.value = text; ta.setAttribute('readonly', ''); ta.style.position = 'fixed'; ta.style.opacity = '0';
      document.body.appendChild(ta); ta.select();
      let ok = false; try { ok = document.execCommand('copy'); } catch (e) {}
      ta.remove(); return ok;
    };
    const row = (label, text, kind) => {
      const r = document.createElement('div'); r.className = 'row';
      const l = document.createElement('span'); l.className = 'lab'; l.textContent = label;
      const body = document.createElement(kind === 'bib' ? 'pre' : 'p'); body.textContent = text;
      const b = document.createElement('button'); b.type = 'button'; b.className = 'copy';
      b.textContent = kind === 'bib' ? 'Copy BibTeX' : 'Copy citation';
      b.addEventListener('click', () => copy(text, b));
      r.append(l, b);
      const f = document.createDocumentFragment(); f.append(r, body); return f;
    };
    const panel = (btn, key) => {
      let p = document.getElementById('cite-' + key);
      if (!p && data[key]) {
        p = document.createElement('div'); p.className = 'cite'; p.id = 'cite-' + key; p.hidden = true;
        p.append(row('APA 7', data[key].apa, 'apa'), row('BibTeX', data[key].bib, 'bib'));
        btn.closest('li').appendChild(p);
      }
      return p;
    };
    const toggle = (btn, open) => {
      const key = btn.getAttribute('aria-controls').replace(/^cite-/, '');
      const p = panel(btn, key); if (!p) return;
      const show = open === undefined ? p.hidden : open;
      p.hidden = !show; btn.setAttribute('aria-expanded', show ? 'true' : 'false');
    };
    document.querySelectorAll('.cite-btn').forEach(b => b.addEventListener('click', () => toggle(b)));
    const fromHash = () => {
      const id = decodeURIComponent(location.hash.slice(1)); if (!id) return;
      const li = document.getElementById(id);  // only a paper's own list item opens its Cite panel
      const b = li && li.tagName === 'LI' && li.querySelector('.cite-btn');
      if (b) { li.hidden = false; if (li.closest('.pubgroup')) li.closest('.pubgroup').hidden = false; toggle(b, true); }
    };
    fromHash(); window.addEventListener('hashchange', fromHash);
  }

  // ---- publications: "In brief" opens a short plain-language summary under the paper
  document.querySelectorAll('.brief-btn').forEach(b => b.addEventListener('click', () => {
    const p = document.getElementById(b.getAttribute('aria-controls')); if (!p) return;
    p.hidden = !p.hidden; b.setAttribute('aria-expanded', p.hidden ? 'false' : 'true');
  }));

  // ---- hero: a quiet network of sensing nodes; pulses travel between neighbours,
  //      and the few red nodes stand for devices that do not behave as they claim.
  const cv = document.getElementById('hero-net');
  if (cv && cv.getContext && getComputedStyle(cv).display !== 'none') {
    const ctx = cv.getContext('2d');
    let W = 0, H = 0, nodes = [], pulses = [], raf = 0;
    const col = () => {
      const s = getComputedStyle(root);
      return { a: s.getPropertyValue('--accent').trim(), b: s.getPropertyValue('--accent-3').trim(),
               r: s.getPropertyValue('--accent-2').trim() };
    };
    let C = col();
    document.addEventListener('themechange', () => { C = col(); if (reduce) frame(); });
    const size = () => {
      const r = cv.getBoundingClientRect(), d = Math.min(devicePixelRatio || 1, 2);
      W = r.width; H = r.height; cv.width = W * d; cv.height = H * d; ctx.setTransform(d, 0, 0, d, 0, 0);
      const n = Math.round(Math.min(70, W * H / 16000));
      nodes = Array.from({ length: n }, () => ({
        x: Math.random() * W, y: Math.random() * H,
        vx: (Math.random() - .5) * .25, vy: (Math.random() - .5) * .25,
        bad: Math.random() < .06
      }));
    };
    const R = 130;
    function frame() {
      ctx.clearRect(0, 0, W, H);
      for (const p of nodes) {
        p.x += p.vx; p.y += p.vy;
        if (p.x < 0 || p.x > W) p.vx *= -1;
        if (p.y < 0 || p.y > H) p.vy *= -1;
      }
      ctx.lineWidth = 1;
      for (let i = 0; i < nodes.length; i++) for (let j = i + 1; j < nodes.length; j++) {
        const a = nodes[i], b = nodes[j], d = Math.hypot(a.x - b.x, a.y - b.y);
        if (d < R) {
          ctx.globalAlpha = (1 - d / R) * .35; ctx.strokeStyle = C.a;
          ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke();
          if (!reduce && Math.random() < .0009) pulses.push({ a, b, t: 0 });
        }
      }
      ctx.globalAlpha = 1;
      pulses = pulses.filter(p => (p.t += .012) < 1);
      for (const p of pulses) {
        ctx.fillStyle = p.a.bad || p.b.bad ? C.r : C.b;
        ctx.beginPath(); ctx.arc(p.a.x + (p.b.x - p.a.x) * p.t, p.a.y + (p.b.y - p.a.y) * p.t, 2.4, 0, 7); ctx.fill();
      }
      for (const p of nodes) {
        ctx.fillStyle = p.bad ? C.r : C.a; ctx.globalAlpha = p.bad ? .9 : .55;
        ctx.beginPath(); ctx.arc(p.x, p.y, p.bad ? 3 : 2.2, 0, 7); ctx.fill();
        if (p.bad) { ctx.globalAlpha = .25; ctx.strokeStyle = C.r; ctx.beginPath(); ctx.arc(p.x, p.y, 9, 0, 7); ctx.stroke(); }
      }
      ctx.globalAlpha = 1;
      if (!reduce && !document.hidden) raf = requestAnimationFrame(frame);
    }
    size(); frame();
    let to;
    addEventListener('resize', () => { clearTimeout(to); to = setTimeout(() => { cancelAnimationFrame(raf); size(); frame(); }, 150); });
    document.addEventListener('visibilitychange', () => {
      if (reduce) return;
      cancelAnimationFrame(raf);
      if (!document.hidden) raf = requestAnimationFrame(frame);
    });
  }
  // ---- instant pages: browsers that support it start loading a page of this site when the pointer rests on its link
  //      (or a finger presses it), so the click opens it at once. Others ignore this.
  try {
    if (HTMLScriptElement.supports && HTMLScriptElement.supports('speculationrules') && !document.querySelector('script[type=speculationrules]')) {
      const sr = document.createElement('script');
      sr.type = 'speculationrules';
      sr.textContent = JSON.stringify({ prerender: [{ source: 'document', eagerness: 'moderate', where: { and: [
        { href_matches: '/*' }, { not: { href_matches: '/tools/*' } }, ...['zip', 'pdf', 'md', 'txt', 'json', 'xml'].map(x => ({ not: { href_matches: '/*.' + x } })),
        { not: { selector_matches: '[download], [target=_blank]' } }] } }] });
      document.head.appendChild(sr);
    }
  } catch (e) {}
  // ---- phones and small tablets: the Menu button opens and closes the list of pages
  const head = document.querySelector('header.site'), menuBtn = head && head.querySelector('.menu');
  if (menuBtn) {
    const setOpen = open => {
      head.classList.toggle('open', open);
      menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    };
    menuBtn.addEventListener('click', () => {
      const open = !head.classList.contains('open');
      setOpen(open);
      if (open) { const first = head.querySelector('#site-nav a'); if (first) first.focus(); }
    });
    head.querySelectorAll('#site-nav a').forEach(a => a.addEventListener('click', () => setOpen(false)));
    document.addEventListener('keydown', e => {
      if (e.key === 'Escape' && head.classList.contains('open')) { setOpen(false); menuBtn.focus(); }
    });
    document.addEventListener('pointerdown', e => { if (head.classList.contains('open') && !head.contains(e.target)) setOpen(false); });
    head.addEventListener('focusout', e => { if (head.classList.contains('open') && e.relatedTarget && !head.contains(e.relatedTarget)) setOpen(false); });
    const wide = window.matchMedia && matchMedia('(min-width: 861px)');
    if (wide) (wide.addEventListener ? wide.addEventListener('change', () => setOpen(false)) : wide.addListener(() => setOpen(false)));
  }
  // ---- phones: the menu is one sideways-scrolling row; bring the current page's link into view
  const navUl = document.querySelector('.navbar nav ul'), navCur = navUl && navUl.querySelector('a.active');
  if (navCur && navUl.scrollWidth > navUl.clientWidth) navUl.scrollLeft = Math.max(0, navCur.parentElement.offsetLeft - navUl.offsetLeft - 16);
  // ---- table of contents on project pages: a sidebar on wide screens, folded behind one tap on phones
  const tocBox = document.querySelector('.toc details');
  if (tocBox && window.matchMedia) {
    const wide = window.matchMedia('(min-width: 1240px)');
    const fit = () => { tocBox.open = wide.matches; };
    fit();
    wide.addEventListener ? wide.addEventListener('change', fit) : wide.addListener(fit);
    tocBox.addEventListener('click', e => { if (!wide.matches && e.target.closest('a')) tocBox.open = false; });
  }
  // ---- mark the section being read
  const toc = [...document.querySelectorAll('.toc a[href^="#"]')];
  if (toc.length) {
    const heads = toc.map(a => document.getElementById(a.getAttribute('href').slice(1))).filter(Boolean);
    let tt = 0;
    const spy = () => {
      tt = 0;
      let cur = heads[0];
      for (const h of heads) if (h.getBoundingClientRect().top < innerHeight * .3) cur = h;
      if (innerHeight + scrollY >= document.documentElement.scrollHeight - 4) cur = heads[heads.length - 1];
      toc.forEach(a => a.classList.toggle('active', cur && a.getAttribute('href') === '#' + cur.id));
    };
    addEventListener('scroll', () => { if (!tt) tt = requestAnimationFrame(spy); }, { passive: true }); spy();
  }

  // ---- card filters: buttons in a .cfilter show only the cards whose data-<attr> holds the value
  document.querySelectorAll('.cardbar[data-target]').forEach(bar => {
    const scope = document.querySelector(bar.dataset.target); if (!scope) return;
    const state = {};
    const run = () => {
      scope.querySelectorAll('[data-k],[data-t],[data-d]').forEach(el => {
        if (el.classList.contains('grp')) return;
        const ok = Object.entries(state).every(([a, v]) => v === 'all' || (el.dataset[a] || '').split(' ').includes(v));
        el.classList.toggle('filtered-out', !ok);
      });
      // hide a group label and its grid when nothing in it is left
      scope.querySelectorAll('.grp').forEach(g => {
        const grid = g.nextElementSibling;
        const left = grid ? grid.querySelectorAll(':scope > :not(.filtered-out)').length : 1;
        g.classList.toggle('filtered-out', !left); if (grid) grid.classList.toggle('filtered-out', !left);
      });
    };
    bar.querySelectorAll('.cfilter').forEach(f => {
      const a = f.dataset.attr, bs = [...f.querySelectorAll('button')];
      state[a] = 'all';
      bs.forEach(b => b.addEventListener('click', () => {
        state[a] = b.dataset.v; bs.forEach(x => x.setAttribute('aria-pressed', x === b ? 'true' : 'false')); run();
      }));
      // a link such as join.html?topic=xai#projects opens with that filter chosen
      const want = new URLSearchParams(location.search).get('topic'), pre = want && bs.find(b => b.dataset.v === want);
      if (pre) pre.click();
    });
  });

  // ---- folded sections open by themselves when a link or the address points inside them
  const unfold = id => {
    const t = id && document.getElementById(decodeURIComponent(id));
    for (let d = t && t.closest('details.fold'); d; d = d.parentElement && d.parentElement.closest('details.fold')) d.open = true;
  };
  unfold(location.hash.slice(1));
  addEventListener('hashchange', () => unfold(location.hash.slice(1)));
  document.addEventListener('click', e => {
    const a = e.target.closest('a[href^="#"]'); if (a) unfold(a.getAttribute('href').slice(1));
  });

  // ---- demo gallery: play a project's live demo in a window over the page
  const dlg = document.querySelector('dialog.demo-dlg'), dd = document.getElementById('demo-data');
  if (dlg && dd && dlg.showModal) {
    let D = {}; try { D = JSON.parse(dd.textContent); } catch (e) {}
    const ver = (document.querySelector('script[src*="site.js"]').src.match(/\?v=[^&#]+/) || [''])[0];
    const body = dlg.querySelector('.dlg-body'), link = dlg.querySelector('#dlg-link');
    const t = (tag, cls, text) => { const n = document.createElement(tag); if (cls) n.className = cls; if (text) n.textContent = text; return n; };
    const close = () => { dlg.close(); };
    dlg.addEventListener('close', () => { body.textContent = ''; document.body.classList.remove('dlg-open'); });
    dlg.querySelector('.dlg-x').addEventListener('click', close);
    dlg.addEventListener('click', e => { if (e.target === dlg) close(); });
    document.querySelectorAll('a.play[data-slug]').forEach(a => a.addEventListener('click', e => {
      const x = D[a.dataset.slug]; if (!x) return;
      e.preventDefault();
      dlg.querySelector('#dlg-title').textContent = x.title;
      dlg.querySelector('#dlg-kicker').textContent = x.project;
      link.href = 'research/' + a.dataset.slug + '.html';
      const fig = t('figure', 'live'); fig.dataset.demo = x.demo;
      const hd = t('div', 'lhead'); hd.append(t('span', 'kicker', 'Live illustration')); fig.append(hd);
      fig.append(t('p', 'how', x.how));
      const cv = t('canvas'); cv.width = x.w; cv.height = x.h; cv.setAttribute('role', 'img'); cv.setAttribute('aria-label', x.alt); fig.append(cv);
      fig.append(t('div', 'ctrl'), t('p', 'disc', x.disc));
      body.textContent = ''; body.append(fig);
      document.body.classList.add('dlg-open');
      dlg.showModal();
      const sc = document.createElement('script'); sc.src = 'live/' + x.demo + '.js' + ver;
      sc.onload = () => sc.remove(); document.body.append(sc);
    }));
  }

  // ---- floating back-to-top button
  const top = document.querySelector('.totop');
  if (top) {
    const show = () => top.classList.toggle('show', scrollY > innerHeight * 1.2);
    addEventListener('scroll', show, { passive: true }); show();
  }

  // ---- quick search over every page (Ctrl K, Cmd K or /)
  const me = document.currentScript || document.querySelector('script[src*="site.js"]');
  const base = me ? new URL('.', me.src) : new URL('./', location.href);
  const findBtn = document.querySelector('.find');
  let qs = null, data = null, sel = 0, items = [], lastFocus = null;
  const norm = t => t.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
  const esc = t => t.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const build = () => {
    qs = document.createElement('div'); qs.className = 'qs';
    qs.innerHTML = '<div class="box" role="dialog" aria-modal="true" aria-label="Search the site"><div class="in">' +
      '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M20 20l-4.2-4.2" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>' +
      '<input type="search" placeholder="Search projects, papers and sections" aria-label="Search" autocomplete="off" spellcheck="false" role="combobox" aria-expanded="true" aria-controls="qs-list">' +
      '<button type="button" class="esc">Esc</button></div><ul id="qs-list" role="listbox"></ul>' +
      '<div class="hint"><span><kbd>↑</kbd> <kbd>↓</kbd> to move</span><span><kbd>Enter</kbd> to open</span><span><kbd>Esc</kbd> to close</span></div></div>';
    document.body.appendChild(qs);
    const inp = qs.querySelector('input'), ul = qs.querySelector('ul');
    const render = () => {
      const q = norm(inp.value.trim()), words = q.split(/\s+/).filter(Boolean);
      items = (data || []).map(e => {
        const t = norm(e.t), d = norm(e.d + ' ' + e.k);
        let sc = 0;
        for (const w of words) { if (t.includes(w)) sc += t.startsWith(w) ? 4 : 3; else if (d.includes(w)) sc += 1; else return null; }
        return { e, sc };
      }).filter(Boolean).sort((a, b) => b.sc - a.sc).slice(0, 12).map(x => x.e);
      sel = 0;
      if (!data) { ul.innerHTML = '<li class="none">Loading…</li>'; return; }
      if (!items.length) { ul.innerHTML = '<li class="none">Nothing matches. Try fewer words.</li>'; return; }
      ul.innerHTML = items.map((e, i) => `<li role="option" id="qs-${i}"><a href="${new URL(e.u, base).href}"${i === 0 ? ' class="sel"' : ''}>` +
        `<span class="k${e.k === 'Open project' ? ' plan' : e.k === 'Section' ? ' sec' : ''}">${esc(e.k)}</span><b>${esc(e.t)}</b><small>${esc(e.d)}</small></a></li>`).join('');
      inp.setAttribute('aria-activedescendant', 'qs-0');
    };
    const move = d => {
      const as = ul.querySelectorAll('a'); if (!as.length) return;
      as[sel].classList.remove('sel'); sel = (sel + d + as.length) % as.length; as[sel].classList.add('sel');
      as[sel].scrollIntoView({ block: 'nearest' }); inp.setAttribute('aria-activedescendant', 'qs-' + sel);
    };
    inp.addEventListener('input', render);
    inp.addEventListener('keydown', e => {
      if (e.key === 'ArrowDown') { e.preventDefault(); move(1); }
      else if (e.key === 'ArrowUp') { e.preventDefault(); move(-1); }
      else if (e.key === 'Enter') { const a = ul.querySelectorAll('a')[sel]; if (a) { e.preventDefault(); close(); location.href = a.href; } }
    });
    ul.addEventListener('click', e => { if (e.target.closest('a')) close(); });
    qs.querySelector('.esc').addEventListener('click', close);
    qs.addEventListener('mousedown', e => { if (e.target === qs) close(); });
    qs.addEventListener('keydown', e => {
      if (e.key === 'Escape') { e.preventDefault(); close(); }
      if (e.key === 'Tab') { const f = [...qs.querySelectorAll('input,button,a')]; const i = f.indexOf(document.activeElement);
        if (e.shiftKey && i <= 0) { e.preventDefault(); f[f.length - 1].focus(); } else if (!e.shiftKey && i === f.length - 1) { e.preventDefault(); f[0].focus(); } }
    });
    qs.render = render;
  };
  const open = () => {
    if (!qs) build();
    lastFocus = document.activeElement;
    qs.classList.add('open'); document.documentElement.style.overflow = 'hidden';
    const inp = qs.querySelector('input'); inp.value = ''; qs.render(); inp.focus();
    if (!data) fetch(new URL('pages.json', base)).then(r => r.json()).then(j => { data = j; qs.render(); })
      .catch(() => { qs.querySelector('ul').innerHTML = '<li class="none">Search could not load. Use the menu above.</li>'; });
  };
  function close() { if (!qs) return; qs.classList.remove('open'); document.documentElement.style.overflow = ''; if (lastFocus && lastFocus.focus) lastFocus.focus(); }
  if (findBtn) findBtn.addEventListener('click', open);
  if (findBtn && /Mac|iPhone|iPad/.test(navigator.platform || '')) { const k = findBtn.querySelector('kbd'); if (k) k.textContent = '⌘K'; }
  addEventListener('keydown', e => {
    const typing = /^(INPUT|TEXTAREA|SELECT)$/.test((e.target.tagName || '')) || e.target.isContentEditable;
    if ((e.key === 'k' || e.key === 'K') && (e.metaKey || e.ctrlKey)) { e.preventDefault(); qs && qs.classList.contains('open') ? close() : open(); }
    else if (e.key === '/' && !typing && !(qs && qs.classList.contains('open'))) { e.preventDefault(); open(); }
  });
})();

// ---- hover previews on links to project pages (Nov 29, 2026). A short summary appears after a
// moment on mouse hover or keyboard focus; touch taps just open the link. Esc closes it, and the
// pointer can move onto the preview without it closing. Text comes from previews.json.
(() => {
  const me = document.currentScript || document.querySelector('script[src*="site.js"]');
  if (!me || !window.fetch) return;
  const base = new URL('.', me.src);
  const here = location.pathname.replace(/index\.html$/, '');
  let data = null, asked = false, box = null, cur = null, tin = 0, tout = 0, n = 0;
  const reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  const slugOf = a => {
    if (!a.href || a.target === '_blank') return null;
    if (a.closest('.pcard, .btn, .qs, .lpv, header.site, .toc')) return null;   // cards and buttons already say what they open
    let u; try { u = new URL(a.href); } catch (e) { return null; }
    if (u.origin !== location.origin || u.pathname === here || u.hash && u.pathname === location.pathname) return null;
    const m = u.pathname.match(/\/research\/([a-z0-9-]+)\.html$/);
    return m && u.pathname.startsWith(base.pathname) ? m[1] : null;
  };
  const load = () => {
    if (asked) return; asked = true;
    fetch(new URL('previews.json', base)).then(r => r.ok ? r.json() : null).then(j => { data = j; if (cur && cur.ready) show(cur.a, cur.ev); })
      .catch(() => {});
  };
  const esc = t => String(t).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const make = () => {
    box = document.createElement('div'); box.className = 'lpv'; box.id = 'lpv'; box.setAttribute('role', 'tooltip');
    box.addEventListener('pointerenter', () => clearTimeout(tout));
    box.addEventListener('pointerleave', () => hideSoon());
    document.body.appendChild(box);
  };
  function place(a, ev) {
    const rs = [...a.getClientRects()];
    let r = rs[0] || a.getBoundingClientRect();
    if (ev && rs.length > 1) r = rs.reduce((b, x) => Math.abs((x.top + x.bottom) / 2 - ev.clientY) < Math.abs((b.top + b.bottom) / 2 - ev.clientY) ? x : b);
    const w = box.offsetWidth, h = box.offsetHeight, gap = 8, vw = document.documentElement.clientWidth, vh = innerHeight;
    let x = ev && ev.clientX ? Math.min(ev.clientX - 24, r.right - 24) : r.left;
    x = Math.max(8, Math.min(Math.max(x, r.left), vw - w - 8));
    const up = r.bottom + gap + h > vh - 8 && r.top - gap - h > 8;
    box.classList.toggle('up', up);
    box.style.left = x + 'px';
    box.style.top = (up ? r.top - gap - h : r.bottom + gap) + 'px';
  }
  function show(a, ev) {
    const s = slugOf(a), d = data && data[s];
    if (!d) return;
    if (!box) make();
    box.className = 'lpv' + (d.k === 'Open project' ? ' open-p' : '');
    box.innerHTML = `<span class="kicker">${esc(d.k)}${d.a ? ' · ' + esc(d.a) : ''}</span><b>${esc(d.t)}</b><p>${esc(d.s)}</p>` +
      (d.demo ? '<span class="demo">Live demo inside</span>' : '');
    place(a, ev);
    a.setAttribute('aria-describedby', 'lpv');
    if (reduce) box.classList.add('on'); else requestAnimationFrame(() => box.classList.add('on'));
  }
  function hide() {
    clearTimeout(tin); clearTimeout(tout);
    if (cur) cur.a.removeAttribute('aria-describedby');
    cur = null;
    if (box) box.classList.remove('on');
  }
  const hideSoon = () => { clearTimeout(tin); clearTimeout(tout); tout = setTimeout(hide, 180); };
  const start = (a, ev, delay) => {
    if (cur && cur.a === a) { clearTimeout(tout); return; }
    hide(); load();
    if (a.title) { a.dataset.title = a.title; a.removeAttribute('title'); }   // no second, native tooltip
    cur = { a, ev, id: ++n };
    const id = n;
    tin = setTimeout(() => { if (cur && cur.id === id) { cur.ready = true; show(a, ev); } }, delay);
  };
  document.addEventListener('pointerover', e => {
    if (e.pointerType !== 'mouse') return;
    const a = e.target.closest && e.target.closest('a[href]');
    if (a && slugOf(a)) start(a, e, 380);
    else if (cur && !(box && box.contains(e.target))) hideSoon();
  });
  document.addEventListener('pointerout', e => {
    if (e.pointerType !== 'mouse' || !cur) return;
    const to = e.relatedTarget;
    if (to && (cur.a.contains(to) || (box && box.contains(to)))) return;
    if (e.target.closest && e.target.closest('a[href]') === cur.a) hideSoon();
  });
  document.addEventListener('focusin', e => {
    const a = e.target.closest && e.target.closest('a[href]');
    let kb = false; try { kb = a && a.matches(':focus-visible'); } catch (x) {}
    if (a && kb && slugOf(a)) start(a, null, 250);
  });
  document.addEventListener('focusout', e => { if (cur && e.target === cur.a) hide(); });
  document.addEventListener('pointerdown', e => { if (!(box && box.contains(e.target))) hide(); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && cur) hide(); });
  addEventListener('scroll', () => { if (cur) hide(); }, { passive: true });
  addEventListener('resize', () => { if (cur) hide(); });
})();

// Land on a #section link after late layout (images, demos) settles.
window.addEventListener('load', function () {
  var id = decodeURIComponent(location.hash.slice(1));
  if (!id) return;
  setTimeout(function () {
    var el = document.getElementById(id);
    if (el) el.scrollIntoView({ block: 'start' });
  }, 250);
});

// Print every folded section open, then fold them back as they were (Dec 2026).
(function () {
  var opened = [];
  addEventListener('beforeprint', function () {
    opened = Array.prototype.filter.call(document.querySelectorAll('details:not([open])'), function (d) { d.open = true; return true; });
  });
  addEventListener('afterprint', function () {
    opened.forEach(function (d) { d.open = false; });
    opened = [];
  });
})();
