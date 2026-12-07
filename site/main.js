(() => {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const stage = document.querySelector('.stage');

  /* copy buttons */
  document.querySelectorAll('.cmd').forEach((box) => {
    const btn = box.querySelector('.copy');
    if (!btn) return;
    btn.addEventListener('click', async () => {
      try {
        await navigator.clipboard.writeText(box.dataset.copy);
        btn.textContent = 'Copied';
      } catch {
        const range = document.createRange();
        range.selectNodeContents(box.querySelector('code'));
        const sel = getSelection();
        sel.removeAllRanges();
        sel.addRange(range);
        btn.textContent = 'Press Ctrl+C';
      }
      setTimeout(() => { btn.textContent = 'Copy'; }, 1800);
    });
  });

  /* live style switcher */
  const scenes = [...document.querySelectorAll('.scene')];
  const buttons = [...document.querySelectorAll('.sw')];
  function setScene(name, scroll) {
    if (!scenes.some((s) => s.dataset.scene === name)) return;
    document.body.dataset.theme = name;
    scenes.forEach((s) => s.classList.toggle('is-active', s.dataset.scene === name));
    buttons.forEach((b) => {
      const on = b.dataset.set === name;
      b.classList.toggle('is-on', on);
      b.setAttribute('aria-pressed', String(on));
    });
    history.replaceState(null, '', '#' + name);
    if (scroll) stage.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' });
  }
  document.querySelectorAll('[data-set]').forEach((el) => {
    el.addEventListener('click', () => setScene(el.dataset.set, !el.classList.contains('sw')));
  });
  const start = location.hash.slice(1);
  if (['gta', 'story', 'studio'].includes(start)) setScene(start, false);

  /* parallax + mascot eyes */
  const layers = [...document.querySelectorAll('.layer')];
  layers.forEach((l) => l.style.setProperty('--d', l.dataset.depth || 0));
  if (!reduce) {
    let raf = 0;
    const set = (k, v) => stage.style.setProperty(k, v);
    stage.addEventListener('pointermove', (e) => {
      if (e.pointerType === 'touch') return;
      const r = stage.getBoundingClientRect();
      const x = (e.clientX - r.left) / r.width - 0.5;
      const y = (e.clientY - r.top) / r.height - 0.5;
      cancelAnimationFrame(raf);
      raf = requestAnimationFrame(() => {
        set('--mx', (x * 2).toFixed(3));
        set('--my', (y * 2).toFixed(3));
        set('--ex', (x * 2).toFixed(3));
        set('--ey', (y * 2).toFixed(3));
      });
    });
    addEventListener('scroll', () => {
      if (scrollY < stage.offsetHeight) set('--sy', scrollY.toFixed(0));
    }, { passive: true });
  }

  /* reveal on scroll */
  const items = document.querySelectorAll('.reveal');
  if (!('IntersectionObserver' in window)) { items.forEach((el) => el.classList.add('is-in')); return; }
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } });
  }, { threshold: 0.15 });
  items.forEach((el) => io.observe(el));
})();
