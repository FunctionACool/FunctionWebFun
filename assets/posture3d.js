// Animation 3D de posturologie : du déséquilibre à l’alignement.
// Balisage : [data-posture3d] avec un <canvas>, un curseur .pslider (0 à 100) et un bouton .pplay.

for (const root of document.querySelectorAll('[data-posture3d]')) {
  const io = new IntersectionObserver(async es => {
    if (!es[0].isIntersecting) return;
    io.disconnect();
    try { await start(root); } catch (e) { root.classList.add('no3d'); }
  }, { rootMargin: '300px' });
  io.observe(root);
}

async function start(root) {
  const sec = root.closest('section') || document;
  const cv = root.querySelector('canvas');
  const ok = (() => { try { return !!(cv.getContext('webgl2') || cv.getContext('webgl')); } catch { return false; } })();
  if (!ok) throw new Error('no webgl');
  const T = await import(new URL('./three.module.min.js', import.meta.url).href);
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const slider = sec.querySelector('.pslider'), play = sec.querySelector('.pplay');
  const steps = [...sec.querySelectorAll('.pstep[data-from]')];

  const r = new T.WebGLRenderer({ canvas: cv, antialias: true, alpha: true });
  r.setPixelRatio(Math.min(devicePixelRatio, 1.75));
  r.outputColorSpace = T.SRGBColorSpace; r.toneMapping = T.ACESFilmicToneMapping;
  const scene = new T.Scene();
  const cam = new T.PerspectiveCamera(28, 1, .1, 50);
  scene.add(new T.HemisphereLight(0xffffff, 0xb9c4e6, 1.5));
  const key = new T.DirectionalLight(0xffffff, 2.3); key.position.set(2.5, 3.5, 3); scene.add(key);
  const rimV = new T.DirectionalLight(0x8a6cff, 2); rimV.position.set(-2.5, 2, -3); scene.add(rimV);
  const rimT = new T.DirectionalLight(0x37c6d6, 1.4); rimT.position.set(3, 1, -2.5); scene.add(rimT);

  const sc = document.createElement('canvas'); sc.width = sc.height = 128;
  const sx = sc.getContext('2d'), gr = sx.createRadialGradient(64, 64, 2, 64, 64, 62);
  gr.addColorStop(0, 'rgba(9,11,24,.3)'); gr.addColorStop(1, 'rgba(9,11,24,0)'); sx.fillStyle = gr; sx.fillRect(0, 0, 128, 128);
  const shadow = new T.Mesh(new T.PlaneGeometry(.7, .95), new T.MeshBasicMaterial({ map: new T.CanvasTexture(sc), transparent: true, depthWrite: false }));
  shadow.rotation.x = -Math.PI / 2; shadow.position.y = .002; scene.add(shadow);

  const mat = new T.MeshPhysicalMaterial({
    color: 0xf1f2f7, roughness: .38, clearcoat: .7, clearcoatRoughness: .28,
    iridescence: .6, iridescenceIOR: 1.35, iridescenceThicknessRange: [180, 520],
    sheen: .35, sheenColor: new T.Color(0x9fbcff), transparent: true, opacity: .92,
  });
  const up = new T.Vector3(0, 1, 0);
  const lathe = (prof, len) => {
    const c = new T.SplineCurve(prof.map(([rad, t]) => new T.Vector2(rad, t * len)));
    const pts = c.getPoints(44); pts[0].x = 0; pts[pts.length - 1].x = 0;
    return new T.LatheGeometry(pts, 48);
  };
  const mesh = (geo, parent, pos, scl, rot) => {
    const m = new T.Mesh(geo, mat); if (pos) m.position.set(...pos); if (scl) m.scale.set(...scl); if (rot) m.rotation.set(...rot);
    parent.add(m); return m;
  };
  const limb = (prof, a, b, parent) => {
    const A = new T.Vector3(...a), B = new T.Vector3(...b), d = B.clone().sub(A);
    const m = mesh(lathe(prof, d.length()), parent); m.position.copy(A); m.quaternion.setFromUnitVectors(up, d.normalize()); return m;
  };
  const sph = (rad, parent, pos, scl) => mesh(new T.SphereGeometry(rad, 36, 24), parent, pos, scl);
  const grp = (parent, pos) => { const g = new T.Group(); if (pos) g.position.set(...pos); parent.add(g); return g; };

  // squelette articulé (le corps regarde vers +z ; on le montre de profil)
  const fig = grp(scene); fig.rotation.y = Math.PI / 2;
  const marks = [];
  const mark = (parent, pos) => { const o = grp(parent, pos); marks.push(o); return o; };
  const knees = [];
  for (const s of [-1, 1]) {
    const hip = grp(fig, [.092 * s, .9, 0]);
    limb([[0, 0], [.084, .06], [.088, .22], [.07, .66], [.055, .95], [0, 1]], [0, 0, 0], [.008 * s, -.42, .012], hip);
    const knee = grp(hip, [.008 * s, -.42, .012]); knees.push({ hip, knee });
    sph(.053, knee, [0, 0, 0]);
    limb([[0, 0], [.05, .05], [.058, .24], [.046, .55], [.032, .88], [0, 1]], [0, 0, 0], [0, -.405, -.016], knee);
    mesh(new T.CapsuleGeometry(.034, .13, 8, 20), knee, [0, -.435, .03], [1.15, 1, .78], [Math.PI / 2, 0, 0]);
    if (s < 0) { mark(knee, [-.062, 0, 0]); mark(knee, [-.05, -.4, -.012]); }
  }
  const pelvis = grp(fig, [0, .9, 0]);
  mesh(lathe([[0, 0], [.11, .02], [.138, .14], [.14, .3], [.134, .55], [.13, .8], [0, 1]], .22), pelvis, [0, -.04, 0], [1.16, 1, .66]);
  for (const s of [-1, 1]) sph(.078, pelvis, [.066 * s, .005, -.035], [1, 1, .8]);
  mark(pelvis, [-.16, 0, 0]);
  const chest = grp(pelvis, [0, .17, 0]);
  mesh(lathe([[0, 0], [.13, .03], [.142, .2], [.165, .45], [.172, .62], [.16, .78], [.11, .9], [.058, .975], [0, 1]], .43), chest, [0, -.02, 0], [1.16, 1, .66]);
  const shoulders = [];
  for (const s of [-1, 1]) {
    const sh = grp(chest, [.195 * s, .33, 0]); shoulders.push(sh);
    sph(.07, sh, [0, 0, 0], [1.05, 1, 1]);
    const arm = grp(sh, [.01 * s, -.01, 0]); sh.userData.arm = arm;
    limb([[0, 0], [.05, .06], [.052, .32], [.044, .78], [.04, .94], [0, 1]], [0, 0, 0], [.04 * s, -.29, -.012], arm);
    sph(.04, arm, [.04 * s, -.29, -.012]);
    limb([[0, 0], [.041, .06], [.045, .24], [.034, .8], [.028, .95], [0, 1]], [.04 * s, -.29, -.012], [.065 * s, -.545, .03], arm);
    sph(.038, arm, [.068 * s, -.585, .036], [.66, 1.35, .9]);
    if (s < 0) mark(sh, [-.07, .02, 0]);
  }
  const neck = grp(chest, [0, .4, -.005]);
  limb([[0, 0], [.05, .1], [.048, .6], [.052, .9], [0, 1]], [0, 0, 0], [0, .135, .012], neck);
  const head = grp(neck, [0, .12, .012]);
  sph(.1, head, [0, .085, .014], [.84, 1.06, .95]);
  mark(head, [-.085, .085, -.005]);

  // ligne des repères (oreille, épaule, hanche, genou, cheville) et fil à plomb
  const dotG = new T.SphereGeometry(.02, 18, 12);
  const dots = marks.map(() => { const d = new T.Mesh(dotG, new T.MeshBasicMaterial({ color: 0x146afb, depthTest: false })); d.renderOrder = 3; scene.add(d); return d; });
  const lineMat = new T.MeshBasicMaterial({ color: 0x8a6cff, depthTest: false, transparent: true, opacity: .95 });
  let line = new T.Mesh(new T.BufferGeometry(), lineMat); line.renderOrder = 2; scene.add(line);
  const plumbMat = new T.MeshBasicMaterial({ color: 0x146afb, transparent: true, opacity: .35, depthTest: false });
  const plumb = new T.Mesh(new T.CylinderGeometry(.003, .003, 1.95, 6), plumbMat); plumb.renderOrder = 1; scene.add(plumb);

  // postures : 0 = avant (tête en avant, dos arrondi, bassin basculé), 1 = après (aligné)
  const ease = x => x * x * (3 - 2 * x);
  const lerp = (a, b, t) => a + (b - a) * t;
  const violet = new T.Color(0x8a6cff), blue = new T.Color(0x146afb);
  function pose(p) {
    const q = ease(p), b = 1 - q;
    pelvis.position.z = .065 * b; pelvis.rotation.x = .05 * b;
    chest.rotation.x = -.07 * b;
    neck.rotation.x = .6 * b; head.rotation.x = -.5 * b;
    shoulders.forEach(sh => { sh.position.z = .055 * b; sh.userData.arm.rotation.x = -(pelvis.rotation.x + chest.rotation.x) + .05 * b; });
    knees.forEach(({ hip, knee }) => { hip.rotation.x = -.06 * b; knee.rotation.x = .03 * b; });
    fig.updateMatrixWorld(true);
    const pts = marks.map(m => m.getWorldPosition(new T.Vector3()));
    pts.sort((a, c) => c.y - a.y);
    pts.forEach((v, i) => dots[i].position.copy(v));
    const ankle = pts[pts.length - 1];
    plumb.position.set(ankle.x, .975 + .02, ankle.z);
    const curve = new T.CurvePath(); for (let i = 0; i < pts.length - 1; i++) curve.add(new T.LineCurve3(pts[i], pts[i + 1]));
    line.geometry.dispose(); line.geometry = new T.TubeGeometry(curve, 48, .0065, 8, false);
    const col = violet.clone().lerp(blue, q); lineMat.color.copy(col); dots.forEach(d => d.material.color.copy(col));
    plumbMat.opacity = .2 + .4 * q;
    steps.forEach(s => s.classList.toggle('on', p >= +s.dataset.from));
  }

  const fit = () => {
    const w = root.clientWidth, h = root.clientHeight; if (!w || !h) return;
    r.setSize(w, h, false); cam.aspect = w / h;
    cam.position.set(.35, 1.0, w / h < .85 ? 4.7 : 4.2); cam.lookAt(0, .92, 0); cam.updateProjectionMatrix();
  };
  new ResizeObserver(fit).observe(root); fit();

  let p = 0, auto = !reduce, dir = 1, hold = 1.2, vis = true, raf = 0;
  const setPlay = on => { auto = on; if (play) play.setAttribute('aria-pressed', on); };
  setPlay(auto);
  slider?.addEventListener('input', () => { setPlay(false); p = slider.value / 100; });
  play?.addEventListener('click', () => { setPlay(!auto); hold = 0; });
  // glisser sur la figure pour la tourner un peu
  let drag = false, lx = 0, spin = 0;
  cv.addEventListener('pointerdown', e => { drag = true; lx = e.clientX; cv.setPointerCapture(e.pointerId); });
  cv.addEventListener('pointermove', e => { if (drag) { spin = Math.max(-1.2, Math.min(1.2, spin + (e.clientX - lx) * .01)); lx = e.clientX; } });
  cv.addEventListener('pointerup', () => { drag = false; });

  const clock = new T.Clock();
  new IntersectionObserver(es => { vis = es[0].isIntersecting; if (vis) { clock.getDelta(); loop(); } }).observe(root);
  function loop() {
    cancelAnimationFrame(raf); if (!vis) return; raf = requestAnimationFrame(loop);
    const dt = Math.min(clock.getDelta(), .05), t = clock.elapsedTime;
    if (auto) {
      if (hold > 0) hold -= dt;
      else { p += dir * dt / 2.6; if (p >= 1 || p <= 0) { p = Math.max(0, Math.min(1, p)); dir *= -1; hold = 1.6; } }
      if (slider) slider.value = Math.round(p * 100);
    }
    if (!drag) spin *= .97;
    fig.rotation.y = Math.PI / 2 + spin + (reduce ? 0 : Math.sin(t * .35) * .12);
    pose(p);
    r.render(scene, cam);
  }
  root.classList.add('ready'); loop();
}
