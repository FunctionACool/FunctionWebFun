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
