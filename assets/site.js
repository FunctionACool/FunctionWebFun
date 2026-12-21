{
  const hdr = document.getElementById('hdr');
  const burger = hdr && hdr.querySelector('.burger');
  if (burger) {
    burger.addEventListener('click', () => {
      const open = hdr.classList.toggle('open');
      burger.setAttribute('aria-expanded', open);
    });
  }

  const dd = document.querySelector('.dd');
  if (dd) {
    const btn = dd.querySelector('button');
    const close = () => { dd.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); };
    btn.addEventListener('click', e => {
      e.stopPropagation();
      const open = dd.classList.toggle('open');
      btn.setAttribute('aria-expanded', open);
    });
    document.addEventListener('click', e => { if (!dd.contains(e.target)) close(); });
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && dd.classList.contains('open')) { close(); btn.focus(); } });
  }

  const tabs = [...document.querySelectorAll('.seg button')];
  const big = document.getElementById('pbig');
  const note = document.getElementById('pnote');
  tabs.forEach(t => t.addEventListener('click', () => {
    tabs.forEach(x => {
      const on = x === t;
      x.setAttribute('aria-selected', on);
      document.getElementById(x.getAttribute('aria-controls')).hidden = !on;
    });
    if (big && t.dataset.price) big.textContent = t.dataset.price;
    if (note && t.dataset.note) note.textContent = t.dataset.note;
  }));
}

// carrousels de photos
document.querySelectorAll('.carousel').forEach(c => {
  const t = c.querySelector('.ctrack'), b = c.querySelectorAll('.cbtn');
  if (!t || b.length < 2) return;
  const u = () => { b[0].disabled = t.scrollLeft < 4; b[1].disabled = t.scrollLeft + t.clientWidth >= t.scrollWidth - 4; };
  b.forEach(x => x.addEventListener('click', () => t.scrollBy({ left: x.dataset.dir * t.clientWidth * 0.8, behavior: 'smooth' })));
  t.addEventListener('scroll', u, { passive: true }); window.addEventListener('resize', u); u();
});

// ligne de progression de lecture sous l’en-tête
(() => {
  const r = document.documentElement;
  const f = () => { const m = r.scrollHeight - innerHeight; r.style.setProperty('--read', m > 0 ? Math.min(1, scrollY / m) : 0); };
  addEventListener('scroll', f, { passive: true }); addEventListener('resize', f); f();
})();

// barre de réservation fixe sur mobile
(() => {
  if (document.querySelector('.mbar')) return;
  const en = document.documentElement.lang === 'en';
  const st = document.createElement('style');
  st.textContent = `.mbar{display:none}
@media(max-width:760px){
.mbar{display:flex;gap:8px;position:fixed;left:0;right:0;bottom:0;z-index:60;padding:10px 12px calc(10px + env(safe-area-inset-bottom));background:rgba(9,11,24,.94);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);border-top:1px solid rgba(255,255,255,.12);transform:translateY(110%);transition:transform .3s ease}
.mbar.on{transform:none}
.mbar a{flex:1;display:flex;align-items:center;justify-content:center;gap:8px;min-height:48px;border-radius:999px;font:600 15px/1 Figtree,system-ui,sans-serif;text-decoration:none}
.mbar .b1{background:#146afb;color:#fff}
.mbar .b2{border:1px solid rgba(255,255,255,.55);color:#fff;flex:0 0 auto;padding:0 18px}
body{padding-bottom:calc(72px + env(safe-area-inset-bottom))}}`;
  document.head.appendChild(st);
  const bar = document.createElement('div');
  bar.className = 'mbar';
  bar.innerHTML = `<a class="b1" href="https://andresromeromtl.setmore.com/">${en ? 'Book my session' : 'Réserver ma séance'}</a><a class="b2" href="https://wa.me/15142337525" aria-label="WhatsApp"><svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.3-.4.8-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/></svg>WhatsApp</a>`;
  document.body.appendChild(bar);
  const f = () => bar.classList.toggle('on', scrollY > 420);
  addEventListener('scroll', f, { passive: true }); f();
})();

// accueil : le chemin lumineux part du bouton de langue actif (comme un interrupteur) et mène au bouton Réserver
(() => {
  const hero = document.querySelector('.hero');
  const hdr = document.getElementById('hdr');
  if (!hero || !hdr || !hero.querySelector('.cta')) return;
  const mq = matchMedia('(min-width:1061px)');
  const still = matchMedia('(prefers-reduced-motion:reduce)').matches;
  const NS = 'http://www.w3.org/2000/svg';
  const svg = document.createElementNS(NS, 'svg');
  svg.setAttribute('class', 'hpath'); svg.setAttribute('aria-hidden', 'true');
  svg.innerHTML = '<defs><filter id="hpg1" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="8"/></filter><filter id="hpg2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.5"/></filter></defs>' +
    '<g fill="none" stroke-linecap="round" stroke-linejoin="round"><path class="l1" stroke="#2F6BFF" stroke-width="14" opacity=".55" filter="url(#hpg1)"/><path class="l2" stroke="#4F86FF" stroke-width="6" filter="url(#hpg2)"/><path class="l3" stroke="#D6E3FF" stroke-width="2.4"/></g>' +
    '<g class="hdot"><circle r="12" fill="#2F6BFF" filter="url(#hpg1)"/><circle r="4.5" fill="#fff"/></g>';
  hero.appendChild(svg);
  const wire = document.createElement('span');
  wire.className = 'lwire'; wire.setAttribute('aria-hidden', 'true');
  hdr.appendChild(wire);
  let drawn = false;
  const layout = () => {
    const lang = hdr.querySelector('.links .lang a[aria-current]');
    const btns = hero.querySelectorAll('.cta .btn');
    const on = mq.matches && lang && btns.length && lang.offsetParent;
    svg.style.display = wire.style.display = on ? '' : 'none';
    document.documentElement.classList.toggle('lit', !!on);
    if (!on) return;
    const H = hero.getBoundingClientRect(), L = lang.getBoundingClientRect(), B = btns[btns.length - 1].getBoundingClientRect(), D = hdr.getBoundingClientRect();
    const W = H.width, G = 60;
    const sx = Math.round(L.left + L.width / 2 - H.left);
    const ex = Math.round(B.right - H.left + 26), ey = Math.round(B.top + B.height / 2 - H.top);
    const cx = v => Math.min(W - 36, v);
    const y = f => Math.round(ey * f / 10) * 10;
    const pts = [[sx, 0], [sx, y(.14)], [cx(sx + 2 * G), y(.14)], [cx(sx + 2 * G), y(.36)], [cx(sx + G), y(.36)], [cx(sx + G), y(.56)], [cx(sx + 2 * G), y(.56)], [cx(sx + 2 * G), y(.76)], [sx, y(.76)], [sx, ey], [ex, ey]];
    const d = 'M' + pts.map(p => p.join(',')).join(' L');
    svg.setAttribute('viewBox', `0 0 ${Math.round(W)} ${Math.round(H.height)}`);
    svg.querySelectorAll('path').forEach(p => p.setAttribute('d', d));
    svg.querySelector('.hdot').setAttribute('transform', `translate(${ex},${ey})`);
    wire.style.left = (L.left + L.width / 2 - D.left - 1.5) + 'px';
    wire.style.top = (L.bottom - D.top) + 'px';
    wire.style.height = Math.max(0, D.bottom - L.bottom + 1) + 'px';
    if (!drawn) {
      drawn = true;
      const len = svg.querySelector('.l3').getTotalLength();
      svg.style.setProperty('--len', Math.ceil(len));
      if (!still) requestAnimationFrame(() => document.documentElement.classList.add('go'));
      else document.documentElement.classList.add('go', 'still');
    }
  };
  addEventListener('load', layout); addEventListener('resize', () => { clearTimeout(layout.t); layout.t = setTimeout(layout, 120); });
  if (document.fonts) document.fonts.ready.then(layout);
  layout();
})();

// pages de services : durée, prix et lien Setmore exact
document.querySelectorAll('.pbox[data-opts]').forEach(box => {
  let o; try { o = JSON.parse(box.dataset.opts); } catch { return; }
  const en = document.documentElement.lang === 'en';
  const big = box.querySelector('#pbig, .big'), note = box.querySelector('#pnote'), book = box.querySelector('.pbook'), wrap = box.querySelector('.pdur');
  const seg = [...document.querySelectorAll('.seg button')];
  let mode = 'studio', idx = { studio: o.def || 0, home: 0 };
  const money = v => en ? '$' + v : v + ' $';
  const draw = () => {
    const list = o[mode] || [], i = Math.min(idx[mode], list.length - 1), cur = list[i];
    if (!cur) return;
    wrap.innerHTML = '';
    list.forEach((x, k) => {
      const b = document.createElement('button');
      b.type = 'button'; b.textContent = x[0] + ' min'; b.setAttribute('aria-pressed', k === i);
      if (list.length === 1) b.disabled = true;
      b.addEventListener('click', () => { idx[mode] = k; draw(); });
      wrap.appendChild(b);
    });
    big.textContent = money(cur[1]);
    note.textContent = cur[0] + ' min, ' + (mode === 'home' ? (en ? 'at home' : 'à domicile') : (en ? 'in studio' : 'en studio')) + (en ? ', + tax' : ', + taxes');
    if (book) book.href = cur[2];
  };
  seg.forEach(t => t.addEventListener('click', () => { mode = t.id === 't-home' ? 'home' : 'studio'; draw(); }));
  draw();
});

// mobile : rangées à glisser avec points
(() => {
  const en = document.documentElement.lang === 'en';
  document.querySelectorAll('[data-swipe]').forEach(r => {
    if (r.children.length < 2) return;
    r.classList.add('swr');
    const d = document.createElement('div'); d.className = 'sdots';
    const bs = [...r.children].map((c, i) => {
      const b = document.createElement('button'); b.type = 'button';
      b.setAttribute('aria-label', (en ? 'Item ' : 'Élément ') + (i + 1));
      b.onclick = () => r.scrollTo({ left: c.offsetLeft - r.offsetLeft, behavior: 'smooth' });
      d.appendChild(b); return b;
    });
    r.after(d);
    const u = () => {
      const w = r.children[0].offsetWidth + 12; let i = Math.round(r.scrollLeft / w);
      if (r.scrollLeft + r.clientWidth >= r.scrollWidth - 4) i = bs.length - 1;
      bs.forEach((b, k) => b.setAttribute('aria-current', k === i));
    };
    r.addEventListener('scroll', u, { passive: true }); addEventListener('resize', u); u();
  });
})();

// mobile : étapes de séance en sélecteur (toucher ou glisser)
document.querySelectorAll('ol.sess').forEach(f => {
  const st = [...f.children]; if (st.length < 2) return;
  const tabs = document.createElement('div'); tabs.className = 'stabs'; tabs.setAttribute('role', 'tablist');
  const bs = st.map((s, i) => {
    const b = document.createElement('button'); b.type = 'button'; b.setAttribute('role', 'tab');
    b.innerHTML = '<b>' + (i + 1) + '</b><span>' + (s.querySelector('h3') ? s.querySelector('h3').textContent : '') + '</span>';
    tabs.appendChild(b); return b;
  });
  f.before(tabs); f.classList.add('js');
  let cur = 0;
  const go = i => { cur = (i + st.length) % st.length; st.forEach((s, k) => s.classList.toggle('on', k === cur)); bs.forEach((b, k) => b.setAttribute('aria-selected', k === cur)); };
  bs.forEach((b, i) => b.addEventListener('click', () => go(i)));
  let x0 = null;
  f.addEventListener('touchstart', e => { x0 = e.touches[0].clientX; }, { passive: true });
  f.addEventListener('touchend', e => { if (x0 == null) return; const dx = e.changedTouches[0].clientX - x0; x0 = null; if (Math.abs(dx) > 45) go(cur + (dx < 0 ? 1 : -1)); }, { passive: true });
  go(0);
});

// blog : apparition douce des blocs au défilement
(() => {
  if (!document.body.classList.contains('live') || !('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const els = [...document.querySelectorAll('.glass .acard, .live .awide, .live .alayout, .live .final .wrap')];
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); setTimeout(() => { e.target.style.transitionDelay = ''; }, 1200); } }), { rootMargin: '0px 0px -8% 0px' });
  els.forEach((el, i) => { el.classList.add('rv'); el.style.transitionDelay = (el.matches('.acard') ? (i % 3) * 90 : 0) + 'ms'; io.observe(el); });
})();
