/* Kalyx, fourth look: the 3D scene (three.js).
   The logo's y is a gold sculpture: the calyx. A flower sits in its fork and opens as the page
   scrolls. Three rings on the stem stand for the three levels, eight orbs for the eight areas.
   Home page: one canvas held behind the chapters; each chapter has a camera pose (POSES, in
   chapter order) and scrolling blends from one to the next. Page heads: one fixed pose. */
import * as THREE from 'three';
import { RoomEnvironment } from './vendor/three/RoomEnvironment.js';

// A petal: a pointed leaf of surface that curls outward toward its tip and cups toward the centre.
const petalShape = (length, width, curl, cup) => {
  const rows = 18, g = new THREE.PlaneGeometry(1, 1, 8, rows), p = g.attributes.position;
  const up = [0], out = [0];
  for (let r = 1; r <= rows; r++) { const a = curl * Math.pow(r / rows, 2); up.push(up[r - 1] + Math.cos(a) * length / rows); out.push(out[r - 1] + Math.sin(a) * length / rows); }
  for (let i = 0; i < p.count; i++) {
    const across = p.getX(i) * 2, v = p.getY(i) + 0.5, r = Math.round(v * rows);
    const half = width * Math.sin(Math.PI * Math.pow(v, 0.7));
    p.setXYZ(i, across * half, up[r], out[r] - cup * across * across * half);
  }
  g.computeVertexNormals();
  return g;
};

const canvas = document.querySelector('canvas[data-stage3d]');
if (canvas) {
  try { start(); } catch (err) { document.documentElement.classList.add('no-3d'); console.warn('3D scene not started:', err); }
}
const dialCanvas = document.querySelector('canvas[data-wheel3d]');
if (dialCanvas) {
  try { dial(dialCanvas); } catch (err) { console.warn('3D dial not started:', err); }
}

function start() {
  const root = document.documentElement;
  const rtl = root.dir === 'rtl';
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches; // no idle motion, no easing
  const U = 0.01; // one logo unit

  //            camera position      look at        turn  bloom rings orbs
  const POSES = [
    { cam: [0, 0.3, 11.5], look: [0, -0.7, 0], turn: -0.5, bloom: 0, rings: 0, orbs: 0 },   // hero: the calyx and its bud
    { cam: [0, 1.1, 8.6], look: [0, 0.0, 0], turn: 0.4, bloom: 0.1, rings: 0, orbs: 0 },    // about in brief: closer
    { cam: [0, 2.9, 9.4], look: [0, 0.5, 0], turn: -0.25, bloom: 1, rings: 0, orbs: 0 },    // the bloom
    { cam: [0, -1.0, 9.6], look: [0, -1.7, 0], turn: 0.55, bloom: 1, rings: 1, orbs: 0 },   // three levels: rings on the stem
    { cam: [0, 4.6, 10.2], look: [0, 0.5, 0], turn: -0.3, bloom: 1, rings: 1, orbs: 1 },    // eight areas: orbs around the bloom
    { cam: [0, 0.9, 13.5], look: [0, -0.5, 0], turn: 0.6, bloom: 1, rings: 1, orbs: 1 },    // why: the whole thing, from further back
    { cam: [0, -0.5, 10.5], look: [0, -0.9, 0], turn: -0.6, bloom: 1, rings: 1, orbs: 1 },  // numbers
    { cam: [0, 1.8, 12.5], look: [0, -0.2, 0], turn: 0.2, bloom: 1, rings: 1, orbs: 1 },    // selected work
    { cam: [0, 0.6, 9.8], look: [0, 0.0, 0], turn: -0.3, bloom: 1, rings: 0, orbs: 0 },     // closing: the bloom, held
  ];
  const HEAD = {
    bud: { cam: [0, 0.4, 10.5], look: [0, -0.5, 0], turn: -0.45, bloom: 0, rings: 0, orbs: 0 },
    bloom: { cam: [0, 2.2, 10], look: [0, 0.3, 0], turn: -0.35, bloom: 1, rings: 0, orbs: 0 },
    rings: { cam: [0, -0.6, 10], look: [0, -1.3, 0], turn: 0.5, bloom: 1, rings: 1, orbs: 0 },
    orbs: { cam: [0, 4.0, 11], look: [0, 0.4, 0], turn: -0.3, bloom: 1, rings: 0, orbs: 1 },
  };

  const renderer = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: true });
  renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 2));
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.05;
  const scene = new THREE.Scene();
  scene.environment = new THREE.PMREMGenerator(renderer).fromScene(new RoomEnvironment(), 0.04).texture;
  const camera = new THREE.PerspectiveCamera(30, 1, 0.1, 100);
  const key = new THREE.DirectionalLight(0xfff0dc, 1.7); key.position.set(4, 6, 8); scene.add(key);
  const rim = new THREE.DirectionalLight(0xffc6d4, 1.4); rim.position.set(-6, 2, -5); scene.add(rim);

  const SIZE = 0.74; // the whole sculpture, so it has room around it in every pose
  const model = new THREE.Group();
  model.scale.setScalar(SIZE);
  scene.add(model);
  const gold = new THREE.MeshStandardMaterial({ color: 0xe3b23c, metalness: 1, roughness: 0.27 });

  // The calyx: the logo's y, extruded. Its stem runs far down, off the bottom of the view.
  const y = new THREE.Shape();
  y.moveTo(-207.4, 0); y.lineTo(-19.5, -125.3); y.bezierCurveTo(-6.5, -135.8, 6.5, -135.8, 19.5, -125.3);
  y.lineTo(207.4, 0); y.lineTo(207.4, -82.5); y.bezierCurveTo(207.4, -95, 201.6, -106.3, 190.1, -116.3);
  y.lineTo(45.75, -213.8); y.lineTo(45.75, -2400); y.lineTo(-45.75, -2400); y.lineTo(-45.75, -213.8);
  y.lineTo(-190.1, -116.3); y.bezierCurveTo(-201.6, -106.3, -207.4, -95, -207.4, -82.5); y.closePath();
  const calyx = new THREE.Mesh(new THREE.ExtrudeGeometry(y, { depth: 62, bevelEnabled: true, bevelThickness: 7, bevelSize: 6, bevelSegments: 5, curveSegments: 14 }), gold);
  calyx.scale.setScalar(U);
  calyx.position.set(0, 1.3, -0.31); // the fork sits at the origin
  model.add(calyx);

  const flower = new THREE.Group();
  flower.position.y = -0.06;
  model.add(flower);
  const petals = [];
  const whorl = (count, length, width, color, shut, open, offset, lag) => {
    const geo = petalShape(length, width, 0.85, 0.46);
    const mat = new THREE.MeshPhysicalMaterial({ color, roughness: 0.62, sheen: 0.35, sheenRoughness: 0.5, sheenColor: 0xffe3ea, envMapIntensity: 0.35, side: THREE.DoubleSide });
    for (let i = 0; i < count; i++) {
      const holder = new THREE.Group();
      holder.rotation.y = offset + (i / count) * Math.PI * 2;
      const mesh = new THREE.Mesh(geo, mat);
      mesh.position.z = 0.1;
      holder.add(mesh);
      flower.add(holder);
      petals.push({ mesh, shut, open, lag: lag + (i % 3) * 0.05 });
    }
  };
  whorl(7, 2.05, 0.72, 0xc9567a, -0.12, 1.02, 0.2, 0);     // outer
  whorl(5, 1.75, 0.62, 0xe58fa6, -0.2, 0.66, 0.55, 0.14);  // inner
  whorl(3, 1.3, 0.46, 0xf6c9d3, -0.26, 0.34, 0.1, 0.28);   // heart
  const stamens = new THREE.Group();
  for (let i = 0; i < 7; i++) {
    const s = new THREE.Group();
    s.rotation.set(0.24, (i / 7) * Math.PI * 2, 0, 'YXZ');
    const stalk = new THREE.Mesh(new THREE.CylinderGeometry(0.012, 0.012, 1.05, 6), gold); stalk.position.y = 0.52;
    const tip = new THREE.Mesh(new THREE.SphereGeometry(0.055, 12, 10), gold); tip.position.y = 1.07;
    s.add(stalk, tip); stamens.add(s);
  }
  flower.add(stamens);

  // Three rings around the stem: the three levels.
  const rings = [0, 1, 2].map((k) => {
    const ring = new THREE.Mesh(new THREE.TorusGeometry(0.8, 0.058, 18, 90), gold);
    ring.rotation.x = Math.PI / 2;
    ring.userData.y = -1.25 - k * 0.6;
    model.add(ring);
    return ring;
  });
  // Eight orbs circling the bloom: the eight areas. Each has its own material so one can light up.
  const halo = new THREE.Group();
  halo.position.y = 0.85; halo.rotation.set(0.32, 0, 0.1);
  model.add(halo);
  const orbs = Array.from({ length: 8 }, (_, k) => {
    const orb = new THREE.Mesh(new THREE.SphereGeometry(0.15, 24, 18), gold.clone());
    const a = (k / 8) * Math.PI * 2 * (rtl ? -1 : 1);
    orb.position.set(Math.sin(a) * 3.0, 0, Math.cos(a) * 3.0);
    halo.add(orb);
    return orb;
  });
  // Dust in the air.
  const dust = new THREE.BufferGeometry();
  dust.setAttribute('position', new THREE.Float32BufferAttribute(Array.from({ length: 420 * 3 }, (_, i) => (Math.random() - 0.5) * [15, 10, 9][i % 3]), 3));
  const motes = new THREE.Points(dust, new THREE.PointsMaterial({ color: 0xf1cb6a, size: 0.045, transparent: true, opacity: 0.7, depthWrite: false }));
  scene.add(motes);

  // ── where we are on the page ──────────────────────────────────────────────
  const chapters = [...document.querySelectorAll('section.ch')];
  const fixed = canvas.dataset.pose ? HEAD[canvas.dataset.pose] || HEAD.bloom : null;
  const mix = (a, b, f) => a + (b - a) * f;
  const smooth = (f) => f * f * (3 - 2 * f);
  const blend = (a, b, f) => ({
    cam: a.cam.map((v, i) => mix(v, b.cam[i], f)), look: a.look.map((v, i) => mix(v, b.look[i], f)),
    turn: mix(a.turn, b.turn, f), bloom: mix(a.bloom, b.bloom, f), rings: mix(a.rings, b.rings, f), orbs: mix(a.orbs, b.orbs, f),
  });
  const goal = () => {
    if (fixed || !chapters.length) return fixed || HEAD.bloom;
    const mid = innerHeight * 0.5;
    let i = 0;
    chapters.forEach((ch, n) => { if (ch.getBoundingClientRect().top <= mid) i = n; });
    const tone = chapters[i].dataset.tone; // the page's colours follow the chapter
    if (document.body.dataset.tone !== tone) document.body.dataset.tone = tone;
    const r = chapters[i].getBoundingClientRect();
    const through = Math.min(1, Math.max(0, (mid - r.top) / r.height));
    const a = POSES[Math.min(i, POSES.length - 1)], b = POSES[Math.min(i + 1, POSES.length - 1)];
    return blend(a, b, smooth(Math.max(0, (through - 0.45) / 0.55))); // hold the pose, then travel to the next
  };

  let state = null, lit = -1, pointer = [0, 0], last = 0;
  addEventListener('pointermove', (e) => { pointer = [e.clientX / innerWidth - 0.5, e.clientY / innerHeight - 0.5]; });
  document.querySelectorAll('[data-area]').forEach((el) => {
    const k = +el.dataset.area - 1;
    el.addEventListener('pointerenter', () => { lit = k; });
    el.addEventListener('pointerleave', () => { lit = -1; });
    el.addEventListener('focus', () => { lit = k; });
    el.addEventListener('blur', () => { lit = -1; });
  });

  const fit = () => {
    const w = canvas.clientWidth, h = canvas.clientHeight;
    renderer.setSize(w, h, false);
    camera.aspect = w / h;
    camera.fov = w < h ? 40 : 30; // a little wider when the stage is tall and narrow
    // Wide home page: the sculpture stands in the end half, the chapters read in the start half.
    if (!fixed && w > 960) camera.setViewOffset(w, h, w * 0.24 * (rtl ? 1 : -1), 0, w, h); else camera.clearViewOffset();
    camera.updateProjectionMatrix();
  };

  const frame = (time) => {
    const t = time / 1000, dt = Math.min(0.05, t - last); last = t;
    const want = goal();
    const ease = calm || !state ? 1 : 0.075;
    state = state ? blend(state, want, ease) : want;
    camera.position.set(...state.cam);
    camera.lookAt(state.look[0], state.look[1] * SIZE, state.look[2]);
    model.rotation.y = state.turn + (calm ? 0 : Math.sin(t * 0.45) * 0.12 + pointer[0] * 0.35);
    model.rotation.x = calm ? 0 : pointer[1] * 0.12;
    for (const p of petals) {
      const b = smooth(Math.min(1, Math.max(0, (state.bloom - p.lag) / (1 - p.lag))));
      p.mesh.rotation.x = mix(p.shut, p.open, b);
      p.mesh.scale.setScalar(mix(0.8, 1, b));
    }
    stamens.scale.setScalar(Math.max(0.001, smooth(Math.max(0, state.bloom * 2 - 1))));
    rings.forEach((ring, k) => {
      const a = smooth(Math.min(1, Math.max(0, state.rings * 2 - k * 0.5)));
      ring.scale.setScalar(Math.max(0.001, a));
      ring.position.y = ring.userData.y + (1 - a) * 0.9;
      ring.rotation.z = calm ? 0 : t * 0.25 + k;
    });
    if (!calm) halo.rotation.y += dt * 0.22;
    orbs.forEach((orb, k) => {
      const a = smooth(Math.min(1, Math.max(0, state.orbs * 2.2 - k * 0.15)));
      const want = Math.max(0.001, a * (k === lit ? 1.9 : 1));
      orb.scale.setScalar(mix(orb.scale.x, want, 0.18));
      orb.material.emissive.setHex(k === lit ? 0x8a5a00 : 0x000000);
    });
    if (!calm) { motes.rotation.y = t * 0.02; motes.position.y = Math.sin(t * 0.2) * 0.3; }
    renderer.render(scene, camera);
  };

  fit();
  addEventListener('resize', fit);
  if (calm) {
    const once = () => frame(performance.now());
    once();
    addEventListener('scroll', once, { passive: true });
    addEventListener('resize', once);
  } else {
    renderer.setAnimationLoop(frame);
  }
  root.classList.add('has-3d');
}

/* The eight service areas as a 3D dial: eight gold sepals around a small bloom, seen from above.
   It drives the controls that are already on the page (the filter chips on Our Work, the area
   links on Services), so hovering or clicking a sepal is the same as using its row, and a row
   lights its sepal. The flat drawing stays in the page as the fallback. */
function dial(canvas) {
  const root = document.documentElement;
  const rtl = root.dir === 'rtl';
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const box = canvas.parentElement;
  const labels = box.querySelector('.wheel3d-labels');
  const scope = box.closest('[data-filterable], [data-areas]') || document;
  const control = (k) => scope.querySelector(`.chip[data-filter="${k}"], .area-link[data-area="${k}"]`);
  const mix = (a, b, f) => a + (b - a) * f;

  const renderer = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: true });
  renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 2));
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.05;
  const scene = new THREE.Scene();
  scene.environment = new THREE.PMREMGenerator(renderer).fromScene(new RoomEnvironment(), 0.04).texture;
  const camera = new THREE.PerspectiveCamera(30, 1, 0.1, 50);
  camera.position.set(0, 8.8, 5.4);
  camera.lookAt(0, 0.1, 0);
  const key = new THREE.DirectionalLight(0xfff0dc, 1.5); key.position.set(3, 8, 5); scene.add(key);

  const wheel = new THREE.Group();
  scene.add(wheel);
  const leaf = petalShape(1.85, 0.55, 0.55, 0.34);
  const GOLD = new THREE.Color(0xe3b23c), RESTING = new THREE.Color(0xcdb377);
  const sepals = Array.from({ length: 8 }, (_, i) => {
    const holder = new THREE.Group();
    holder.rotation.y = Math.PI - (rtl ? -1 : 1) * ((i * 45 + 22.5) * Math.PI) / 180; // 1 at the top, then clockwise (mirrored in Arabic)
    const mesh = new THREE.Mesh(leaf, new THREE.MeshStandardMaterial({ color: 0xe3b23c, metalness: 1, roughness: 0.3, side: THREE.DoubleSide }));
    mesh.rotation.x = Math.PI / 2 - 0.22; // lying outward, arched, edges cupped upward
    mesh.position.z = 0.72;
    mesh.userData.k = i + 1;
    holder.add(mesh);
    wheel.add(holder);
    const tag = document.createElement('span');
    tag.textContent = String(i + 1);
    labels.append(tag);
    return { mesh, tag, lift: 0, grow: 0 };
  });
  // the bloom at the centre
  const bud = new THREE.Group();
  const budLeaf = petalShape(0.95, 0.36, 0.9, 0.5);
  const pink = new THREE.MeshPhysicalMaterial({ color: 0xd9708e, roughness: 0.6, sheen: 0.35, sheenColor: 0xffe3ea, envMapIntensity: 0.35, side: THREE.DoubleSide });
  for (let i = 0; i < 6; i++) {
    const holder = new THREE.Group();
    holder.rotation.y = (i / 6) * Math.PI * 2;
    const mesh = new THREE.Mesh(budLeaf, pink);
    mesh.rotation.x = 0.55; mesh.position.z = 0.06;
    holder.add(mesh); bud.add(holder);
  }
  const heart = new THREE.Mesh(new THREE.SphereGeometry(0.16, 20, 16), new THREE.MeshStandardMaterial({ color: 0xe3b23c, metalness: 1, roughness: 0.3 }));
  heart.position.y = 0.12;
  bud.add(heart);
  wheel.add(bud);

  // pointer: which sepal is under it
  const ray = new THREE.Raycaster(), at = new THREE.Vector2();
  const meshes = sepals.map((s) => s.mesh);
  const under = (e) => {
    const r = canvas.getBoundingClientRect();
    at.set(((e.clientX - r.left) / r.width) * 2 - 1, -((e.clientY - r.top) / r.height) * 2 + 1);
    ray.setFromCamera(at, camera);
    const hit = ray.intersectObjects(meshes)[0];
    return hit ? hit.object.userData.k : 0;
  };
  let hot = 0, row = 0, inside = false;
  const point = (k) => {
    if (k === hot) return;
    if (hot && control(hot)) control(hot).classList.remove('is-active');
    hot = k;
    if (k && control(k)) control(k).classList.add('is-active');
    canvas.style.cursor = k ? 'pointer' : '';
  };
  canvas.addEventListener('pointermove', (e) => { inside = true; point(under(e)); });
  canvas.addEventListener('pointerleave', () => { inside = false; point(0); });
  canvas.addEventListener('click', (e) => { const k = under(e); if (k && control(k)) control(k).click(); });
  for (let k = 1; k <= 8; k++) {
    const el = control(k);
    if (!el) continue;
    el.addEventListener('pointerenter', () => { row = k; });
    el.addEventListener('pointerleave', () => { if (row === k) row = 0; });
    el.addEventListener('focus', () => { row = k; });
    el.addEventListener('blur', () => { if (row === k) row = 0; });
  }
  const chosen = () => {
    const pressed = scope.querySelector('.chip[aria-pressed="true"]');
    return pressed && pressed.dataset.filter !== 'all' ? +pressed.dataset.filter : 0;
  };

  const fit = () => { const w = box.clientWidth; renderer.setSize(w, w, false); };
  new ResizeObserver(fit).observe(box);
  fit();
  let seen = 0; // when it first came into view: the sepals open out one after another
  new IntersectionObserver((entries) => { if (entries[0].isIntersecting && !seen) seen = performance.now(); }, { threshold: 0.25 }).observe(box);

  const spot = new THREE.Vector3();
  let last = 0;
  const frame = (time) => {
    const dt = Math.min(0.05, (time - last) / 1000); last = time;
    const pick = chosen();
    if (!calm && !inside && !row && !pick) wheel.rotation.y -= dt * 0.12 * (rtl ? -1 : 1);
    sepals.forEach((s, i) => {
      const k = i + 1, on = k === pick, warm = k === hot || k === row;
      const open = seen && (calm || time - seen > i * 80) ? 1 : 0;
      s.grow = calm ? open : mix(s.grow, open, 0.09);
      s.lift = calm ? (on ? 0.34 : warm ? 0.2 : 0) : mix(s.lift, on ? 0.34 : warm ? 0.2 : 0, 0.16);
      s.mesh.position.y = s.lift;
      s.mesh.scale.setScalar(Math.max(0.001, s.grow * (on ? 1.04 : 1)));
      s.mesh.material.color.lerp(pick && !on ? RESTING : GOLD, 0.15);
      s.mesh.material.roughness = mix(s.mesh.material.roughness, pick && !on ? 0.55 : 0.3, 0.15);
      s.mesh.material.emissive.setHex(on ? 0x6b4a00 : warm ? 0x3a2700 : 0x000000);
      // the number rides on its sepal
      s.mesh.localToWorld(spot.set(0, 1.08, 0)).project(camera);
      s.tag.style.left = `${(spot.x * 0.5 + 0.5) * 100}%`;
      s.tag.style.top = `${(-spot.y * 0.5 + 0.5) * 100}%`;
      s.tag.style.opacity = String(s.grow);
      s.tag.classList.toggle('is-on', on);
    });
    bud.scale.setScalar(Math.max(0.001, mix(bud.scale.x, seen ? 1 : 0, calm ? 1 : 0.06)));
    renderer.render(scene, camera);
  };
  renderer.setAnimationLoop(frame);
  root.classList.add('has-wheel3d');
}
