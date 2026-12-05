(() => {
  const n = document.getElementById('nav');
  if (n) addEventListener('scroll', () => n.classList.toggle('s', scrollY > 40), { passive: true });
  const ni = document.getElementById('navi');
  const bg = document.querySelector('.burger');
  if (bg) bg.onclick = () => ni.classList.toggle('open');
  const s = [...document.querySelectorAll('#slides img')];
  if (s.length > 1) { let k = 0; setInterval(() => { s[k].classList.remove('on'); k = (k + 1) % s.length; s[k].classList.add('on'); }, 4800); }
  const st = document.querySelectorAll('.stage img'), tb = document.querySelectorAll('.stage .tabs button');
  if (tb.length) {
    let ti = 0, tm;
    const show = i => { ti = i; st.forEach((x, j) => x.classList.toggle('on', j == i)); tb.forEach((x, j) => x.classList.toggle('on', j == i)); };
    tb.forEach(b => b.onclick = () => { show(+b.dataset.i); clearInterval(tm); });
    tm = setInterval(() => show((ti + 1) % tb.length), 4200);
  }
  const cnt = el => { const t = +el.dataset.c, d = 1600, t0 = performance.now(); const f = now => { const p = Math.min(1, (now - t0) / d); el.textContent = Math.round(t * (1 - Math.pow(1 - p, 3))); if (p < 1) requestAnimationFrame(f); }; requestAnimationFrame(f); };
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); if (e.target.dataset.c) cnt(e.target); io.unobserve(e.target); } }), { threshold: .15 });
  document.querySelectorAll('.rv,.prog,.ring,[data-c]').forEach(e => io.observe(e));
  const form = document.getElementById('cform');
  if (form) form.addEventListener('submit', ev => {
    ev.preventDefault(); const f = new FormData(form);
    const body = `Nom : ${f.get('nom')}\nOrganisation : ${f.get('org') || '-'}\nTéléphone : ${f.get('tel') || '-'}\n\n${f.get('msg')}`;
    location.href = `mailto:innovalogie@gmail.com?subject=${encodeURIComponent('[Site] ' + f.get('sujet'))}&body=${encodeURIComponent(body)}`;
  });
  /* protection légère */
  document.addEventListener('contextmenu', e => e.preventDefault());
  document.addEventListener('dragstart', e => { if (e.target.tagName === 'IMG') e.preventDefault(); });
  document.addEventListener('keydown', e => { const k = e.key.toLowerCase(); if (e.key === 'F12' || ((e.ctrlKey || e.metaKey) && ['s', 'u', 'p'].includes(k)) || ((e.ctrlKey || e.metaKey) && e.shiftKey && ['i', 'j', 'c'].includes(k))) e.preventDefault(); });
})();
/* slider accueil */
(() => {
  const r = document.getElementById('hslider'); if (!r) return;
  const sl = [...r.querySelectorAll('.hs-slide')], dots = [...r.querySelectorAll('.hs-dots button')];
  let i = 0, tm;
  const stopVids = () => sl.forEach(s => { const v = s.querySelector('video'); if (v) { v.pause(); v.controls = false; s.classList.remove('playing'); } });
  const go = n => { stopVids(); i = (n + sl.length) % sl.length; sl.forEach((s, k) => s.classList.toggle('on', k === i)); dots.forEach((d, k) => d.classList.toggle('on', k === i)); };
  const auto = () => { clearInterval(tm); tm = setInterval(() => go(i + 1), 6500); };
  r.querySelectorAll('.hs-arr').forEach(b => b.onclick = () => { go(i + +b.dataset.d); auto(); });
  dots.forEach((d, k) => d.onclick = () => { go(k); auto(); });
  sl.forEach(s => { const v = s.querySelector('video'), p = s.querySelector('.hs-play'); if (!v) return;
    p.onclick = () => { clearInterval(tm); s.classList.add('playing'); v.controls = true; v.play(); };
    v.addEventListener('ended', () => { s.classList.remove('playing'); v.controls = false; auto(); }); });
  let x0 = null; r.addEventListener('touchstart', e => x0 = e.touches[0].clientX, { passive: true });
  r.addEventListener('touchend', e => { if (x0 === null) return; const dx = e.changedTouches[0].clientX - x0; if (Math.abs(dx) > 50 && !sl[i].classList.contains('playing')) { go(i + (dx < 0 ? 1 : -1)); auto(); } x0 = null; });
  auto();
})();
