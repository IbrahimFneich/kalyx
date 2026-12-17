/* Kalyx, fourth look. Small, dependency-free. The 3D scene is in scene.js. Pages work without it; it adds the menu, the scroll scenes,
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
})();
