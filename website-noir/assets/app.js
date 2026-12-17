/* Kalyx, third look. Small, dependency-free. Pages work without it; it adds the menu, the scroll scenes,
   the work filter and the consultation form. */
(() => {
  const root = document.documentElement;
  const fx = root.classList.contains('fx');
  const clamp = (v, lo = 0, hi = 1) => Math.min(hi, Math.max(lo, v));
  const ease = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
  const $$ = (sel, el = document) => [...el.querySelectorAll(sel)];

  // Header: deepen once the page has moved.
  const head = document.querySelector('[data-head]');
  const stick = () => head.classList.toggle('is-stuck', scrollY > 8);
  addEventListener('scroll', stick, { passive: true });
  stick();

  // Menu (small screens).
  const menu = document.querySelector('[data-menu]');
  if (menu) {
    const label = menu.querySelector('.vh');
    const set = (open) => {
      root.classList.toggle('nav-open', open);
      menu.setAttribute('aria-expanded', String(open));
      label.textContent = open ? label.dataset.close : label.dataset.open;
    };
    menu.addEventListener('click', () => set(!root.classList.contains('nav-open')));
    addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && root.classList.contains('nav-open')) { set(false); menu.focus(); }
    });
    matchMedia('(min-width: 1241px)').addEventListener('change', () => set(false));
  }

  // Scroll scenes. Each [data-scene] gets --p (0..1) and one eased variable per named range.
  //   exit   : 0 at the top of the page, 1 when the element has scrolled away
  //   pin    : progress through a tall element whose stage is sticky
  //   center : how far the middle of the screen has travelled through the tracked element
  //   enter  : 0 when the element's top reaches the bottom of the screen, 1 once it is well inside
  //   pass   : 0 as the element comes in at the bottom, 1 when its top is a third of the way down
  if (fx) {
    const scenes = $$('[data-scene]').map((el) => ({
      el,
      mode: el.dataset.scene,
      track: el.querySelector('[data-scene-track]') || el,
      ranges: (el.dataset.ranges || '').split(',').filter(Boolean).map((r) => {
        const [name, from, to] = r.split(':');
        return [name.trim(), +from, +to];
      }),
      p: null,
    }));
    const goal = (s) => {
      const r = s.track.getBoundingClientRect();
      const top = head.offsetHeight;
      if (s.mode === 'exit') return clamp((top - r.top) / r.height);
      if (s.mode === 'center') return clamp((innerHeight * 0.55 - r.top) / r.height);
      if (s.mode === 'enter') return clamp((innerHeight - r.top) / (innerHeight * 0.78));
      if (s.mode === 'pass') return clamp((innerHeight * 0.92 - r.top) / (innerHeight * 0.6));
      const span = r.height - (innerHeight - top); // a scene that is not taller than the screen is simply finished
      return span > 8 ? clamp((top - r.top) / span) : 1;
    };
    let frame = 0;
    const tick = () => {
      frame = 0;
      let moving = false;
      for (const s of scenes) {
        const g = goal(s);
        if (s.p === null) s.p = g;
        s.p += (g - s.p) * 0.16;
        if (Math.abs(g - s.p) < 0.0004) s.p = g; else moving = true;
        s.el.style.setProperty('--p', s.p.toFixed(4));
        for (const [name, from, to] of s.ranges) {
          s.el.style.setProperty('--' + name, ease(clamp((s.p - from) / (to - from))).toFixed(4));
        }
      }
      if (moving) frame = requestAnimationFrame(tick);
    };
    const kick = () => { if (!frame) frame = requestAnimationFrame(tick); };
    if (scenes.length) {
      addEventListener('scroll', kick, { passive: true });
      addEventListener('resize', kick);
      kick();
    }
  }

  // Seven stages: the one crossing the middle of the screen is the active one.
  const stages = $$('.stage');
  if (stages.length) {
    const count = document.querySelector('[data-count]');
    const mid = new IntersectionObserver((entries) => {
      for (const e of entries) {
        if (!e.isIntersecting) continue;
        stages.forEach((s) => s.classList.toggle('is-active', s === e.target));
        if (count) count.textContent = count.dataset.count.replace('{n}', e.target.dataset.stage);
      }
    }, { rootMargin: '-50% 0px -50% 0px' });
    stages.forEach((s) => mid.observe(s));
  }

  // Eight areas: a sepal and its row in the list light up together.
  $$('[data-areas]').forEach((box) => {
    const mark = (k, on) => $$(`[data-area="${k}"]`, box).forEach((el) => el.classList.toggle('is-active', on));
    $$('[data-area]', box).forEach((el) => {
      const k = el.dataset.area;
      el.addEventListener('pointerenter', () => mark(k, true));
      el.addEventListener('pointerleave', () => mark(k, false));
      el.addEventListener('focus', () => mark(k, true));
      el.addEventListener('blur', () => mark(k, false));
    });
  });

  // Our Work: filter the cases by service area, from the wheel or the chips.
  $$('[data-filterable]').forEach((box) => {
    const controls = $$('[data-filter]', box);
    const cases = $$('[data-case-areas]', box);
    const empty = box.querySelector('.empty');
    let current = 'all';
    const apply = () => {
      controls.forEach((c) => c.setAttribute('aria-pressed', String(c.dataset.filter === current)));
      let shown = 0;
      cases.forEach((c) => {
        const show = current === 'all' || c.dataset.caseAreas.split(' ').includes(current);
        c.hidden = !show;
        if (show) shown += 1;
      });
      if (empty) empty.hidden = shown > 0;
    };
    const pick = (value) => {
      current = value === current ? 'all' : value;
      if (fx && document.startViewTransition) document.startViewTransition(apply); else apply();
    };
    controls.forEach((c) => {
      c.addEventListener('click', (e) => { e.preventDefault(); pick(c.dataset.filter); });
      if (c.tagName.toLowerCase() === 'a') {
        c.addEventListener('keydown', (e) => { if (e.key === ' ') { e.preventDefault(); pick(c.dataset.filter); } });
      }
    });
  });

  // Consultation form: check the fields, then send to the endpoint when one is set.
  const form = document.querySelector('form.form');
  if (form) {
    form.noValidate = true; // this script does the checking; without it the browser's own validation applies
    const status = form.querySelector('.form-status');
    const say = (kind) => {
      status.replaceChildren(form.querySelector(`template[data-msg="${kind}"]`).content.cloneNode(true));
      status.focus();
    };
    const check = (el) => {
      const value = el.value.trim();
      let msg = '';
      if (el.required && !value) msg = el.dataset.msg;
      else if (value && el.type === 'email' && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(value)) msg = form.dataset.errEmail;
      else if (value && el.type === 'tel' && (value.replace(/\D/g, '').length < 7 || /[^\d\s()+\-.]/.test(value))) msg = form.dataset.errPhone;
      const err = document.getElementById('e-' + el.name);
      err.textContent = msg; // the line keeps its height, so nothing below it moves
      el.setAttribute('aria-invalid', String(Boolean(msg)));
      if (msg) el.setAttribute('aria-describedby', err.id); else el.removeAttribute('aria-describedby');
      return !msg;
    };
    const fields = () => [...form.elements].filter((el) => el.name);
    form.addEventListener('focusout', (e) => {
      if (e.target.name && e.target.getAttribute('aria-invalid') === 'true') check(e.target);
    });
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      const bad = fields().filter((el) => !check(el));
      if (bad.length) { bad[0].focus(); return; }
      const url = form.dataset.endpoint;
      if (!url) { say('preview'); form.reset(); return; }
      const button = form.querySelector('[type="submit"]');
      const label = button.textContent;
      button.disabled = true;
      button.textContent = button.dataset.sending;
      try {
        const res = await fetch(url, { method: 'POST', headers: { Accept: 'application/json' }, body: new FormData(form) });
        if (!res.ok) throw new Error(String(res.status));
        say('ok');
        form.reset();
      } catch (err) {
        say('fail');
      } finally {
        button.disabled = false;
        button.textContent = label;
      }
    });
  }

  // The dot field. One canvas of dots that regroups into a figure per chapter (home page) or
  // holds one figure (page heads). Every figure is a list of points in a -1..1 box, made once.
  const canvas = document.querySelector('canvas[data-field]');
  if (canvas) {
    const ctx = canvas.getContext('2d');
    const TAU = Math.PI * 2;
    const ink = getComputedStyle(root); // the dots take their three colours from the stylesheet's palette
    const COLORS = [1, 2, 3].map((n) => ink.getPropertyValue('--dot-' + n).trim());
    const N = innerWidth < 700 ? 1000 : 2000;
    const rnd = (a, b) => a + Math.random() * (b - a);
    const turn = (x, y, deg) => { const a = (deg * Math.PI) / 180, c = Math.cos(a), s = Math.sin(a); return [x * c - y * s, x * s + y * c]; };
    const many = (fn) => Array.from({ length: N }, (_, i) => fn(i));

    // The logo's y (the calyx), in logo units: x -207..207, y 0..375.
    const Y = new Path2D('M-207.4 0L-19.5 125.3C-6.5 135.8 6.5 135.8 19.5 125.3L207.4 0V82.5C207.4 95 201.6 106.3 190.1 116.3L45.75 213.8V375H-45.75V213.8L-190.1 116.3C-201.6 106.3-207.4 95-207.4 82.5Z');
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    const inY = () => { for (;;) { const x = rnd(-207.4, 207.4), y = rnd(0, 375); if (ctx.isPointInPath(Y, x, y)) return [x, y]; } };
    const yPool = many(inY); // each dot keeps its place in the y across the y, bud and bloom figures
    const PETALS = [[0, 338, 112], [-41, 324, 106], [41, 324, 106], [-73, 292, 98], [73, 292, 98], [-35, 226, 98], [35, 226, 98], [0, 184, 94]];
    const petal = (k, open) => {
      const [deg, h, w] = PETALS[k];
      const t = Math.random(), half = w * Math.sin(Math.PI * Math.pow(t, 0.85));
      const across = Math.random() < 0.5 ? (Math.random() < 0.5 ? -1 : 1) * rnd(0.93, 1) : rnd(-0.9, 0.9);
      const [x, y] = turn(across * half * (0.58 + 0.42 * open), -h * t * (0.72 + 0.28 * open), deg * (0.08 + 0.92 * open));
      return [x, 136 + y];
    };
    const flower = (open, share) => many((i) => {
      if (i % 20 >= share * 20) return [yPool[i][0] / 310, (yPool[i][1] - 95) / 310, 0];
      const k = Math.random() < 0.8 ? Math.floor(Math.random() * 5) : 5 + Math.floor(Math.random() * 3), [x, y] = petal(k, open);
      return [x / 310, (y - 95) / 310, k > 4 ? 2 : 1];
    });
    const ring = (cx, cy, r, band, c) => { const a = rnd(0, TAU), d = r + rnd(-band, band); return [cx + Math.cos(a) * d, cy + Math.sin(a) * d, c]; };
    const disc = (cx, cy, r, c) => { const a = rnd(0, TAU), d = r * Math.sqrt(Math.random()); return [cx + Math.cos(a) * d, cy + Math.sin(a) * d, c]; };

    const FORMS = {
      y: () => flower(0, 0),
      bud: () => flower(0, 0.3),
      bloom: () => flower(1, 0.6),
      // three linked rings: three levels, on their own or as one path
      three: () => many((i) => ring([-0.56, 0, 0.56][i % 3], 0, 0.34, 0.022, [0, 1, 2][i % 3])),
      // the eight areas as the sepals of a calyx seen from above
      eight: () => many((i) => {
        if (i % 12 === 0) return disc(0, 0, 0.17, 1);
        const u = Math.random(), half = 52 * Math.sin(Math.PI * Math.pow(u, 0.9));
        const side = Math.random() < 0.5 ? (Math.random() < 0.5 ? -1 : 1) * rnd(0.92, 1) : rnd(-0.9, 0.9);
        const [x, y] = turn(side * half, -(54 + 146 * u), (i % 8) * 45 + 22.5);
        return [x / 215, y / 215, Math.floor((i % 8) / 2) % 2 ? 2 : 0]; // the four groups alternate gold and ivory
      }),
      // an ordered lattice: structure
      grid: () => many((i) => { const n = i % 100; return disc(-0.81 + (n % 10) * 0.18, -0.81 + Math.floor(n / 10) * 0.18, 0.02, (n % 10 + Math.floor(n / 10)) % 3 ? 0 : 1); }),
      // four rising columns: figures
      bars: () => many((i) => { const k = i % 4, top = [0.1, -0.25, -0.55, -0.9][k]; return [-0.78 + k * 0.52 + rnd(-0.17, 0.17), rnd(top, 0.9), k === 3 ? 0 : 2 - (k % 2)]; }),
      // two circles that overlap: a first meeting
      meet: () => many((i) => ring(i % 2 ? 0.3 : -0.3, 0, 0.56, 0.02, i % 2 ? 1 : 0)),
      // seven points on a rising path, each larger than the last
      seven: () => many((i) => {
        if (i % 9 === 0) { const u = Math.random(); return [-0.86 + 1.72 * u, 0.62 - 1.24 * u + rnd(-0.006, 0.006), 2]; }
        const k = i % 7, u = k / 6; return disc(-0.86 + 1.72 * u, 0.62 - 1.24 * u, 0.045 + 0.02 * k, k === 6 ? 0 : 1);
      }),
      scatter: () => many((i) => disc(0, 0, 1.05, i % 5 ? 0 : 1)),
    };

    const dots = many(() => ({ x: 0, y: 0, tx: 0, ty: 0, c: 0, nc: 0, at: 0, r: rnd(0.7, 1.9), ph: rnd(0, TAU) }));
    const made = {};
    let W = 0, H = 0, dpr = 1, now = 0, current = null;
    const size = () => {
      const r = canvas.getBoundingClientRect();
      dpr = Math.min(devicePixelRatio || 1, 2);
      W = r.width; H = r.height;
      canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
    };
    const aim = (name, jump) => {
      const pts = made[name] || (made[name] = (FORMS[name] || FORMS.scatter)());
      const s = Math.min(W, H) * 0.45;
      dots.forEach((d, i) => {
        d.tx = W / 2 + pts[i][0] * s; d.ty = H / 2 + pts[i][1] * s; d.nc = pts[i][2];
        d.at = jump ? 0 : now + rnd(0, 420);
        if (jump) { d.x = d.tx; d.y = d.ty; d.c = d.nc; }
      });
      current = name;
    };
    const paint = () => {
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.clearRect(0, 0, W, H);
      for (let c = 0; c < COLORS.length; c++) {
        ctx.fillStyle = COLORS[c];
        ctx.beginPath();
        for (const d of dots) {
          if (d.c !== c) continue;
          const x = d.x + (fx ? Math.sin(now * 0.0006 + d.ph) * 2.2 : 0), y = d.y + (fx ? Math.cos(now * 0.0005 + d.ph * 1.3) * 2.2 : 0);
          ctx.moveTo(x + d.r, y);
          ctx.arc(x, y, d.r, 0, TAU);
        }
        ctx.fill();
      }
    };
    // Home page: the chapter under the middle of the screen decides the figure.
    const chapters = $$('section[data-form]');
    const wanted = () => {
      if (!chapters.length) return canvas.dataset.form || 'scatter';
      const mid = innerHeight * 0.5;
      let best = chapters[0];
      for (const ch of chapters) { const r = ch.getBoundingClientRect(); if (r.top <= mid) best = ch; }
      return best.dataset.form;
    };
    const frame = (time) => {
      now = time;
      const name = wanted();
      if (name !== current) aim(name, !fx);
      for (const d of dots) {
        if (now < d.at) continue;
        d.c = d.nc;
        d.x += (d.tx - d.x) * 0.085; d.y += (d.ty - d.y) * 0.085;
      }
      paint();
      if (fx) requestAnimationFrame(frame);
    };
    size();
    if (fx) {
      dots.forEach((d) => { d.x = rnd(0, W); d.y = rnd(0, H); }); // they gather from a loose scatter on load
      requestAnimationFrame(frame);
    } else {
      frame(0); // reduced motion: figures simply change, no travel and no drift
      addEventListener('scroll', () => { if (wanted() !== current) frame(0); }, { passive: true });
    }
    addEventListener('resize', () => { size(); aim(current || wanted(), true); if (!fx) paint(); });
  }
})();
