// Silhouette 3D interactive pour « Où avez-vous mal ? »
// Charge three.js seulement quand la section approche de l’écran.
// Balisage attendu : [data-body3d] contenant un <canvas>, des boutons .zchips [data-i]
// et des fiches .zinfo [data-i]. Sans WebGL, les boutons et les fiches fonctionnent seuls.

const ZONES = [
  { k: 'nuque', at: [0, 1.52, 0.06] },
  { k: 'dos',   at: [0, 1.02, -0.088] },
  { k: 'coude', at: [0.275, 1.12, 0.0] },
  { k: 'genou', at: [-0.1, 0.48, 0.056] },
  { k: 'recup', at: [0.1, 0.3, -0.062] },
  { k: 'force', at: [-0.215, 1.43, 0.05] },
];

for (const root of document.querySelectorAll('[data-body3d]')) setup(root);

function setup(root) {
  const sec = root.closest('section') || document;
  const names = [...sec.querySelectorAll('.zname[data-i]')];
  const tabs = [...sec.querySelectorAll('.stab[data-s]')];
  const panels = [...sec.querySelectorAll('.spanel[data-s]')];
  const durs = [...sec.querySelectorAll('.dur[data-min]')];
  const en = document.documentElement.lang === 'en';
  let sel = -1, onSelect = () => {};

  function service(k) {
    tabs.forEach(t => t.setAttribute('aria-selected', t.dataset.s === k));
    panels.forEach(p => { p.hidden = p.dataset.s !== k; });
  }
  function duration(b) {
    const panel = b.closest('.spanel') || sec;
    panel.querySelectorAll('.dur').forEach(d => d.setAttribute('aria-pressed', d === b));
    const pr = panel.querySelector('.dprice'), bk = panel.querySelector('.dbook');
    if (pr) pr.textContent = en ? b.dataset.en : b.dataset.fr;
    if (bk && b.dataset.href) bk.href = b.dataset.href;
  }
  function show(i, user) {
    sel = i;
    names.forEach((n, j) => { n.hidden = j !== i; });
    sec.querySelector('.zpick')?.toggleAttribute('hidden', i >= 0);
    if (i >= 0 && names[i]) service(names[i].dataset.svc);
    onSelect(i, user);
  }
  tabs.forEach(t => t.addEventListener('click', () => service(t.dataset.s)));
  durs.forEach(d => d.addEventListener('click', () => duration(d)));
  panels.forEach(p => { const ds = [...p.querySelectorAll('.dur')]; if (ds.length) duration(ds.find(d => d.getAttribute('aria-pressed') === 'true') || ds[0]); });

  // posture : de avachie à alignée ; au bout, la posturologie est recommandée
  const state = { post: 0, mode: 'pain', onPost: () => {}, onMode: () => {} };
  const modeBtns = [...root.querySelectorAll('.vm[data-m]')];
  const setMode = m => {
    if (state.mode === m) return; state.mode = m; root.classList.toggle('m-post', m === 'post');
    modeBtns.forEach(b => b.setAttribute('aria-pressed', b.dataset.m === m)); state.onMode();
  };
  state.setMode = setMode;
  modeBtns.forEach(b => b.addEventListener('click', () => setMode(b.dataset.m)));
  const slider = sec.querySelector('.bslider'), reco = sec.querySelector('.zreco'), card = sec.querySelector('.zcard');
  let recommended = false;
  if (slider) slider.addEventListener('input', () => {
    setMode('post'); state.post = slider.value / 100; state.onPost();
    root.style.setProperty('--post', state.post);
    if (state.post >= .95 && !recommended) {
      recommended = true; service('posture');
      sec.querySelector('.zpick')?.setAttribute('hidden', '');
      names.forEach(n => { n.hidden = true; });
      if (reco) reco.hidden = false;
      if (card) { card.classList.remove('reco'); void card.offsetWidth; card.classList.add('reco'); }
    } else if (state.post < .6 && recommended) { recommended = false; }
  });

  const io = new IntersectionObserver(async es => {
    if (!es[0].isIntersecting) return;
    io.disconnect();
    try { await start(root, () => sel, f => { onSelect = f; }, show, state); }
    catch (e) { root.classList.add('no3d'); }
  }, { rootMargin: '300px' });
  io.observe(root);
}

async function start(root, getSel, setOnSelect, show, state = { post: 1, onPost() {} }) {
  const cv = root.querySelector('canvas');
  const ok = (() => { try { return !!(cv.getContext('webgl2') || cv.getContext('webgl')); } catch { return false; } })();
  if (!ok) throw new Error('no webgl');
  const T = await import(new URL('./three.module.min.js', import.meta.url).href);
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  const r = new T.WebGLRenderer({ canvas: cv, antialias: true, alpha: true });
  r.setPixelRatio(Math.min(devicePixelRatio, 1.75));
  r.outputColorSpace = T.SRGBColorSpace;
  r.toneMapping = T.ACESFilmicToneMapping; r.toneMappingExposure = 1.05;
  const scene = new T.Scene();
  const cam = new T.PerspectiveCamera(28, 1, .1, 50);
  scene.add(new T.HemisphereLight(0xffffff, 0xb9c4e6, 1.5));
  const key = new T.DirectionalLight(0xffffff, 2.4); key.position.set(2.2, 3.5, 3.2); scene.add(key);
  const fill = new T.DirectionalLight(0xdfe8ff, .7); fill.position.set(-3, 1.5, 2); scene.add(fill);
  const rimV = new T.DirectionalLight(0x8a6cff, 2.2); rimV.position.set(-2.5, 2.2, -3); scene.add(rimV);
  const rimT = new T.DirectionalLight(0x37c6d6, 1.6); rimT.position.set(2.8, 1.2, -2.6); scene.add(rimT);

  // ligne d’aplomb et ombre au sol
  const plumb = new T.Mesh(new T.CylinderGeometry(.002, .002, 2.3, 6), new T.MeshBasicMaterial({ color: 0x146afb, transparent: true, opacity: .3 }));
  plumb.position.set(0, 1.05, -.5); scene.add(plumb);
  const sc = document.createElement('canvas'); sc.width = sc.height = 128;
  const sx = sc.getContext('2d'), gr = sx.createRadialGradient(64, 64, 2, 64, 64, 62);
  gr.addColorStop(0, 'rgba(9,11,24,.3)'); gr.addColorStop(1, 'rgba(9,11,24,0)'); sx.fillStyle = gr; sx.fillRect(0, 0, 128, 128);
  const shadow = new T.Mesh(new T.PlaneGeometry(.95, .6), new T.MeshBasicMaterial({ map: new T.CanvasTexture(sc), transparent: true, depthWrite: false }));
  shadow.rotation.x = -Math.PI / 2; shadow.position.y = .002; scene.add(shadow);

  // matériau : porcelaine nacrée, reflets irisés discrets
  const base = new T.Color(0xf1f2f7), tint = new T.Color(0x2f7bff);
  const mats = {};
  const mat = k => mats[k] ??= new T.MeshPhysicalMaterial({
    color: base.clone(), roughness: .38, metalness: 0, clearcoat: .7, clearcoatRoughness: .28,
    iridescence: .6, iridescenceIOR: 1.35, iridescenceThicknessRange: [180, 520],
    sheen: .35, sheenColor: new T.Color(0x9fbcff), sheenRoughness: .5,
  });
  const body = new T.Group(); scene.add(body);
  let grp = null; const tagged = [];
  const add = (geo, k, pos, rot, scl) => {
    const m = new T.Mesh(geo, mat(k)); if (grp) tagged.push([m, grp]);
    if (pos) m.position.set(...pos); if (rot) m.rotation.set(...rot); if (scl) m.scale.set(...scl);
    body.add(m); return m;
  };
  // profil lissé -> surface de révolution
  const lathe = (prof, len, seg = 44) => {
    const c = new T.SplineCurve(prof.map(([rad, t]) => new T.Vector2(rad, t * len)));
    const pts = c.getPoints(seg); pts[0].x = 0; pts[pts.length - 1].x = 0;
    const g = new T.LatheGeometry(pts, 48); g.computeVertexNormals(); return g;
  };
  const up = new T.Vector3(0, 1, 0);
  const limb = (prof, a, b, k) => {
    const A = new T.Vector3(...a), B = new T.Vector3(...b), d = B.clone().sub(A);
    const m = add(lathe(prof, d.length()), k); m.position.copy(A);
    m.quaternion.setFromUnitVectors(up, d.normalize()); return m;
  };
  const sph = (rad, k, pos, scl) => add(new T.SphereGeometry(rad, 40, 28), k, pos, null, scl);

  // tronc : bassin, taille, cage thoracique, épaules
  grp = 'upper';
  add(lathe([[0, 0], [.11, .015], [.138, .09], [.14, .2], [.134, .33], [.142, .45], [.165, .6], [.172, .7], [.16, .8], [.11, .9], [.058, .975], [0, 1]], .64),
    'dos', [0, .86, 0], null, [1.16, 1, .66]);
  grp = 'head';
  limb([[0, 0], [.05, .1], [.048, .6], [.052, .9], [0, 1]], [0, 1.45, -.005], [0, 1.585, .008], 'nuque');      // cou
  sph(.1, 'tete', [0, 1.69, .014], [.84, 1.06, .95]);                                                         // tête
  for (const s of [-1, 1]) {
    const L = s < 0, arm = L ? 'armL' : 'armR';
    grp = arm;
    sph(.07, L ? 'force' : 'nuque', [.195 * s, 1.42, 0], [1.05, 1, 1]);                                       // deltoïde
    grp = null;
    sph(.078, L ? 'genou' : 'dos', [.066 * s, .905, -.035], [1, 1, .8]);                                         // fessier
    grp = arm;
    limb([[0, 0], [.05, .06], [.052, .32], [.044, .78], [.04, .94], [0, 1]], [.205 * s, 1.41, 0], [.247 * s, 1.12, -.012], L ? 'force' : 'coude');
    sph(.04, L ? 'force' : 'coude', [.247 * s, 1.12, -.012]);                                                  // coude
    limb([[0, 0], [.041, .06], [.045, .24], [.034, .8], [.028, .95], [0, 1]], [.247 * s, 1.12, -.012], [.27 * s, .865, .03], L ? 'force' : 'coude');
    sph(.038, L ? 'force' : 'coude', [.273 * s, .825, .036], [.66, 1.35, .9]);                                    // main
    grp = null;
    limb([[0, 0], [.084, .06], [.088, .22], [.07, .66], [.055, .95], [0, 1]], [.092 * s, .9, 0], [.1 * s, .48, .012], L ? 'genou' : 'cuisse');
    sph(.053, L ? 'genou' : 'cuisse', [.1 * s, .48, .012]);                                                    // genou
    limb([[0, 0], [.05, .05], [.058, .24], [.046, .55], [.032, .88], [0, 1]], [.1 * s, .48, .012], [.1 * s, .075, -.004], L ? 'tibia' : 'recup');
    add(new T.CapsuleGeometry(.034, .13, 8, 20), L ? 'tibia' : 'recup', [.1 * s, .045, .045], [Math.PI / 2, 0, 0], [1.15, 1, .78]); // pied
  }

  // points de douleur
  const sg = new T.SphereGeometry(.022, 20, 14), rg = new T.RingGeometry(.03, .04, 40), hg = new T.SphereGeometry(.09, 10, 8);
  const hot = ZONES.map((z, i) => {
    const g = new T.Group(); g.position.set(...z.at);
    const dot = new T.Mesh(sg, new T.MeshBasicMaterial({ color: 0x146afb }));
    const ring = new T.Mesh(rg, new T.MeshBasicMaterial({ color: 0x146afb, transparent: true, opacity: .5, side: T.DoubleSide, depthWrite: false }));
    const hit = new T.Mesh(hg, new T.MeshBasicMaterial({ visible: false })); hit.userData.i = i;
    g.add(dot, ring, hit); body.add(g); return { dot, ring, hit, g, at: z.at };
  });

  // articulations pour la posture : tronc (pivot au bassin), tête, épaules
  const upper = new T.Group(); upper.position.set(0, .9, 0); body.add(upper);
  const headG = new T.Group(); headG.position.set(0, .55, 0); upper.add(headG);
  const armL = new T.Group(); armL.position.set(-.205, .51, 0); upper.add(armL);
  const armR = new T.Group(); armR.position.set(.205, .51, 0); upper.add(armR);
  body.updateMatrixWorld(true);
  const G = { upper, head: headG, armL, armR };
  tagged.forEach(([m, k]) => G[k].attach(m));
  hot.forEach(o => { const [x, y] = o.at;
    const t = y >= 1.47 ? headG : (Math.abs(x) > .17 && y > .8) ? (x < 0 ? armL : armR) : y > .95 ? upper : null;
    if (t) t.attach(o.g); });
  let post = state.post;

  // visage : triste quand la posture est avachie, souriant quand elle est alignée
  const ink = new T.MeshStandardMaterial({ color: 0x1b2140, roughness: .5 });
  const blush = new T.MeshBasicMaterial({ color: 0xff8fb3, transparent: true, opacity: 0, depthWrite: false });
  const face = new T.Group(); face.position.set(0, 1.69, .014); body.add(face); body.updateMatrixWorld(true);
  const eyes = [-1, 1].map(s => { const e = new T.Mesh(new T.SphereGeometry(.0105, 16, 12), ink); e.position.set(.03 * s, .022, .088); e.scale.z = .5; face.add(e); return e; });
  const brows = [-1, 1].map(s => { const g = new T.Group(); g.position.set(.031 * s, .046, .084); const c = new T.Mesh(new T.CapsuleGeometry(.0035, .018, 4, 8), ink); c.rotation.z = Math.PI / 2; g.add(c); face.add(g); return g; });
  const cheeks = [-1, 1].map(s => { const c = new T.Mesh(new T.CircleGeometry(.013, 20), blush); c.position.set(.048 * s, -.006, .083); c.rotation.y = .5 * s; face.add(c); return c; });
  const mouth = new T.Mesh(new T.TorusGeometry(.024, .0048, 10, 28, Math.PI), ink); mouth.position.set(0, -.034, .088); face.add(mouth);
  headG.attach(face);
  const drawFace = g => {
    const b = 1 - g, sign = g < .5 ? 1 : -1, mag = Math.max(.14, Math.abs(1 - 2 * g)) * .8;
    mouth.scale.set(1, sign * mag, 1); mouth.position.y = -.034 - (sign < 0 ? -.012 * mag : .012 * mag) + .004;
    eyes.forEach(e => { e.scale.y = 1 - .38 * g; });
    brows[0].rotation.z = .4 * b; brows[1].rotation.z = -.4 * b;
    brows.forEach(br => { br.position.y = .046 + .006 * g; });
    blush.opacity = .55 * Math.max(0, (g - .55) / .45);
  };
  drawFace(post);

  // ligne d’alignement oreille, épaule, hanche, genou, cheville (mode posture)
  const mk = (parent, x, y, z) => { const o = new T.Object3D(); o.position.set(x, y, z); parent.add(o); return o; };
  const ear = mk(headG, 0, .24, .0), shoulder = mk(upper, 0, .51, 0), hip = mk(body, 0, .9, 0), knee = mk(body, 0, .48, .01), ankle = mk(body, 0, .07, 0);
  const marks = [ear, shoulder, hip, knee, ankle];
  const bad3 = new T.Color(0xff5a6e), good3 = new T.Color(0x37c6d6), lineCol = new T.Color();
  const lineMat = new T.MeshBasicMaterial({ color: 0xff5a6e, transparent: true, opacity: 0, depthTest: false });
  const markMat = new T.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0, depthTest: false });
  const markMeshes = marks.map(() => { const m = new T.Mesh(new T.SphereGeometry(.016, 16, 12), markMat); m.renderOrder = 11; body.add(m); return m; });
  let tube = null, tubeAt = -1, lineW = 0;
  const wp = new T.Vector3();
  const drawLine = () => {
    const pts = marks.map(m => body.worldToLocal(m.getWorldPosition(wp.clone())));
    pts.forEach((p, i) => markMeshes[i].position.copy(p));
    if (tube) { tube.geometry.dispose(); body.remove(tube); }
    tube = new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts), 64, .0065, 8, false), lineMat); tube.renderOrder = 10; body.add(tube);
  };

  // étiquettes des zones douloureuses (mode douleur)
  const fr = document.documentElement.lang !== 'en';
  const LBL = fr ? { nuque: 'Nuque', dos: 'Bas du dos', coude: 'Coude', genou: 'Genou', recup: 'Mollet', force: 'Épaule' }
                 : { nuque: 'Neck', dos: 'Lower back', coude: 'Elbow', genou: 'Knee', recup: 'Calf', force: 'Shoulder' };
  const layer = document.createElement('div'); layer.className = 'zlabels'; root.appendChild(layer);
  const tags = ZONES.map((z, i) => { const b = document.createElement('button'); b.type = 'button'; b.className = 'ztag'; b.textContent = LBL[z.k];
    b.addEventListener('click', () => show(i, true)); layer.appendChild(b); return b; });
  const pw = new T.Vector3(), cdir = new T.Vector3(), nrm = new T.Vector3();

  const box = root;
  const fit = () => {
    const w = box.clientWidth, h = box.clientHeight; if (!w || !h) return;
    r.setSize(w, h, false); cam.aspect = w / h;
    const narrow = w / h < .85;
    const lift = root.querySelector('.pfix') ? .1 : 0;
    cam.position.set(0, (narrow ? .98 : 1.0) - lift, narrow ? 5.4 : 4.7); cam.lookAt(0, .9 - lift, 0);
    cam.updateProjectionMatrix();
  };
  new ResizeObserver(fit).observe(box); fit();

  let rot = -.4, vel = 0, target = null, drag = false, lastX = 0, moved = 0, idle = 0;
  const hint = root.querySelector('.hint');
  const hideHint = () => { if (hint) hint.style.opacity = 0; };
  const PROFILE = -1.38;
  state.onPost = () => { if (Math.abs(rot - PROFILE) > .05 && target === null) target = PROFILE; idle = 0; hideHint(); };
  state.onMode = () => { idle = 0; hideHint(); target = state.mode === 'post' ? PROFILE : -.4; };
  setOnSelect((i, user) => { if (user && state.setMode) state.setMode('pain'); target = -Math.atan2(ZONES[i].at[0], ZONES[i].at[2]); if (user) { idle = 0; hideHint(); } });
  cv.addEventListener('pointerdown', e => { drag = true; lastX = e.clientX; moved = 0; vel = 0; target = null; cv.setPointerCapture(e.pointerId); });
  cv.addEventListener('pointermove', e => {
    if (!drag) return; const dx = e.clientX - lastX; lastX = e.clientX; moved += Math.abs(dx);
    rot += dx * .011; vel = dx * .011; idle = 0; if (moved > 6) hideHint();
  });
  const ray = new T.Raycaster(), ndc = new T.Vector2();
  cv.addEventListener('pointerup', e => {
    drag = false; if (moved >= 6) return;
    const b = cv.getBoundingClientRect();
    ndc.set((e.clientX - b.left) / b.width * 2 - 1, -((e.clientY - b.top) / b.height) * 2 + 1);
    ray.setFromCamera(ndc, cam);
    const h = ray.intersectObjects(hot.map(o => o.hit))[0];
    if (h) show(h.object.userData.i, true);
  });
  cv.addEventListener('pointercancel', () => { drag = false; });

  let vis = true, raf = 0; const clock = new T.Clock();
  new IntersectionObserver(es => { vis = es[0].isIntersecting; if (vis) { clock.getDelta(); loop(); } }).observe(box);
  const zoneOf = { nuque: 'nuque', dos: 'dos', coude: 'coude', genou: 'genou', recup: 'recup', force: 'force' };
  function loop() {
    cancelAnimationFrame(raf); if (!vis) return; raf = requestAnimationFrame(loop);
    const dt = Math.min(clock.getDelta(), .05), t = clock.elapsedTime; idle += dt;
    if (!drag) {
      if (target !== null) { let d = target - rot; d = Math.atan2(Math.sin(d), Math.cos(d)); rot += d * Math.min(1, dt * 4.5); if (Math.abs(d) < .002) target = null; }
      else { vel *= .92; rot += vel; if (!reduce && state.mode !== 'post' && idle > 5 && Math.abs(vel) < .001) rot += dt * .22; }
    }
    body.rotation.y = rot;
    post += (state.post - post) * Math.min(1, dt * 6);
    const bad = 1 - post;
    upper.rotation.x = .27 * bad; upper.position.z = -.03 * bad; headG.rotation.x = .46 * bad; headG.position.z = .06 * bad;
    drawFace(post);
    armL.rotation.x = armR.rotation.x = -.24 * bad; armL.rotation.z = -.08 * bad; armR.rotation.z = .08 * bad;
    if (!reduce) body.position.y = Math.sin(t * 1.1) * .006;
    const k = getSel() >= 0 ? zoneOf[ZONES[getSel()].k] : '';
    for (const [name, m] of Object.entries(mats)) {
      const want = name === k ? 1 : 0; m.userData.w = (m.userData.w ?? 0) + (want - (m.userData.w ?? 0)) * Math.min(1, dt * 6);
      const w = m.userData.w; m.color.copy(base).lerp(tint, w * .6); m.emissive.copy(tint).multiplyScalar(w * .14);
    }
    // les douleurs : rouges quand la posture est avachie, apaisées (turquoise) quand elle est alignée
    const painCol = bad3.clone().lerp(good3, post);
    const postMode = state.mode === 'post';
    lineW += ((postMode ? 1 : 0) - lineW) * Math.min(1, dt * 5);
    lineCol.copy(bad3).lerp(good3, post); lineMat.color.copy(lineCol); lineMat.opacity = .95 * lineW; markMat.opacity = lineW;
    if (lineW > .01 && (Math.abs(post - tubeAt) > .002 || !tube)) { body.updateMatrixWorld(true); drawLine(); tubeAt = post; }
    if (tube) tube.visible = lineW > .01; markMeshes.forEach(m => { m.visible = lineW > .01; });
    const W = box.clientWidth, H = box.clientHeight; cam.getWorldDirection(cdir);
    hot.forEach((o, i) => {
      o.dot.material.color.copy(painCol); o.ring.material.color.copy(painCol);
      o.g.getWorldPosition(pw); nrm.set(pw.x, 0, pw.z).normalize();
      const facing = -nrm.dot(cdir) > -.15, show_ = !postMode && facing;
      const tg = tags[i]; tg.classList.toggle('on', show_); tg.classList.toggle('sel', i === getSel());
      if (show_) { const v = pw.clone().project(cam), sx = (v.x + 1) / 2 * W, sy = (1 - v.y) / 2 * H - 12, leftSide = i !== 0 && v.x < -.02;
        tg.style.transform = leftSide ? `translate(${(sx - 14).toFixed(1)}px,${sy.toFixed(1)}px) translateX(-100%)` : `translate(${(sx + 14).toFixed(1)}px,${sy.toFixed(1)}px)`; }
      o.g.visible = !postMode || lineW < .5;
    });
    hot.forEach((o, i) => {
      const on = i === getSel(), p = reduce ? .4 : (Math.sin(t * 3 + i * 1.3) * .5 + .5);
      o.dot.scale.setScalar(on ? 1.3 : 1); o.ring.quaternion.copy(cam.quaternion);
      o.ring.scale.setScalar((on ? 1.35 : 1) * (1 + p * .8)); o.ring.material.opacity = (on ? .65 : .4) * (1 - p * .6);
    });
    r.render(scene, cam);
  }
  root.classList.add('ready'); loop();
}
