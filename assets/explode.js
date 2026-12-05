/* Vue éclatée interactive de l'AKKAY-300 — INNOVALOGIE */
(function () {
  const root = document.getElementById('xp');
  if (!root) return;
  const W = 800, H = 620;
  const wheel = (cx, cy, r, spokes) => {
    let s = `<circle class="tire" cx="${cx}" cy="${cy}" r="${r}"/><circle class="rim" cx="${cx}" cy="${cy}" r="${r * 0.72}"/>`;
    for (let i = 0; i < spokes; i++) { const a = i * Math.PI * 2 / spokes; s += `<line class="spk" x1="${cx}" y1="${cy}" x2="${(cx + Math.cos(a) * r * 0.7).toFixed(1)}" y2="${(cy + Math.sin(a) * r * 0.7).toFixed(1)}"/>`; }
    return s + `<circle class="hub" cx="${cx}" cy="${cy}" r="${r * 0.2}"/>`;
  };
  const P = [
    { id: 'head', n: 'Appui-tête', d: 'Réglable, rembourré', v: [-30, -120, 90], c: [285, 75],
      g: `<rect class="f" x="250" y="48" width="74" height="52" rx="18"/><rect class="m" x="281" y="100" width="10" height="22"/>` },
    { id: 'back', n: 'Dossier haut', d: 'Assise ergonomique renforcée', v: [-95, -55, 70], c: [292, 215],
      g: `<path class="f" d="M262 122 h58 a14 14 0 0 1 14 14 v160 a14 14 0 0 1 -14 14 h-58 a14 14 0 0 1 -14 -14 v-160 a14 14 0 0 1 14 -14z"/><path class="ln" d="M266 160 h50 M266 200 h50 M266 240 h50"/>` },
    { id: 'seat', n: 'Assise confort', d: 'Coussin haute densité', v: [10, -105, 60], c: [430, 322],
      g: `<rect class="f" x="292" y="302" width="276" height="42" rx="16"/><path class="ln" d="M330 312 v24 M380 312 v24 M430 312 v24 M480 312 v24 M530 312 v24"/>` },
    { id: 'arm', n: 'Accoudoirs + joystick', d: 'Contrôleur Dynamic Controls', v: [80, -165, 110], c: [540, 238],
      g: `<rect class="f" x="340" y="258" width="200" height="16" rx="8"/><rect class="m" x="352" y="274" width="10" height="28"/><rect class="m" x="510" y="274" width="10" height="28"/><rect class="a" x="528" y="236" width="44" height="26" rx="7"/><rect class="m" x="546" y="214" width="6" height="24" rx="3"/><circle class="a" cx="549" cy="212" r="9"/>` },
    { id: 'frame', n: 'Support d’assise', d: 'Structure acier soudée', v: [0, -45, 30], c: [430, 365],
      g: `<rect class="m" x="300" y="346" width="260" height="10" rx="3"/><rect class="m" x="400" y="356" width="44" height="40"/>` },
    { id: 'chassis', n: 'Châssis acier renforcé', d: 'Pliable · charge 150 kg', v: [0, 0, 0], c: [430, 410],
      g: `<rect class="m" x="220" y="396" width="420" height="22" rx="6"/><path class="st" d="M232 418 L300 470 M612 418 L590 450"/><rect class="m" x="582" y="408" width="16" height="44"/>` },
    { id: 'bat', n: 'Batteries 2 × 12 V 55 Ah', d: 'Plomb/Gel étanches, dispo en Algérie', v: [70, 175, 120], c: [470, 450],
      g: `<rect class="b" x="392" y="424" width="78" height="56" rx="6"/><rect class="b" x="476" y="424" width="78" height="56" rx="6"/><rect class="a" x="412" y="416" width="12" height="8"/><rect class="a" x="496" y="416" width="12" height="8"/><path class="ln" d="M404 448 h54 M488 448 h54"/>` },
    { id: 'motor', n: 'Motoréducteurs 2 × 320 W', d: '24 V + frein électromagnétique', v: [-10, 200, 140], c: [345, 470],
      g: `<rect class="mo" x="300" y="452" width="92" height="38" rx="14"/><circle class="a" cx="300" cy="471" r="15"/><path class="ln" d="M322 458 v26 M336 458 v26 M350 458 v26"/>` },
    { id: 'rear', n: 'Roues motrices 14″', d: 'Arrière, propulsion', v: [-170, 40, -90], c: [300, 470],
      g: wheel(300, 470, 98, 10) },
    { id: 'front', n: 'Roues avant 9″', d: 'Pivotantes, franchissement', v: [200, 40, -60], c: [600, 520],
      g: `<rect class="m" x="592" y="452" width="14" height="40"/>` + wheel(600, 520, 48, 6) },
    { id: 'foot', n: 'Repose-pieds', d: 'Relevables et ajustables', v: [230, -60, 80], c: [665, 470],
      g: `<path class="st" d="M566 344 L640 462"/><rect class="f" x="626" y="462" width="84" height="14" rx="5"/>` },
    { id: 'tip', n: 'Anti-bascule', d: 'Roulettes de sécurité', v: [-150, 70, 40], c: [175, 530],
      g: `<path class="st" d="M228 412 L180 520"/><circle class="tire" cx="176" cy="530" r="16"/><circle class="hub" cx="176" cy="530" r="5"/>` },
  ];
  if (window.XP_T) P.forEach((p, i) => { if (XP_T[i]) { p.n = XP_T[i][0]; p.d = XP_T[i][1]; } });
  const scene = root.querySelector('.xp-rot');
  const list = root.querySelector('.xp-list');
  const range = root.querySelector('.xp-range');
  P.forEach((p, i) => {
    const el = document.createElement('div');
    el.className = 'xp-layer'; el.dataset.id = p.id;
    el.innerHTML = `<svg viewBox="0 0 ${W} ${H}" preserveAspectRatio="xMidYMid meet"><g>${p.g}</g></svg>
      <span class="xp-tag" style="left:${p.c[0] / W * 100}%;top:${p.c[1] / H * 100}%"><i>${String(i + 1).padStart(2, '0')}</i>${p.n}</span>`;
    scene.appendChild(el); p.el = el;
    const li = document.createElement('li'); li.dataset.id = p.id;
    li.innerHTML = `<i>${String(i + 1).padStart(2, '0')}</i><div><b>${p.n}</b><span>${p.d}</span></div>`;
    list.appendChild(li); p.li = li;
    const on = () => { root.classList.add('focus'); p.el.classList.add('hi'); p.li.classList.add('hi'); };
    const off = () => { root.classList.remove('focus'); p.el.classList.remove('hi'); p.li.classList.remove('hi'); };
    li.addEventListener('mouseenter', on); li.addEventListener('mouseleave', off);
    li.addEventListener('click', () => { if (e < .5) animTo(1); });
  });
  let e = 0, target = 0, raf, touched = false;
  const ease = t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
  function render() {
    const k = ease(e) * 0.62;
    P.forEach(p => {
      const sx = p.v[0] / W * 100, sy = p.v[1] / H * 100;
      p.el.style.transform = `translate(${sx * k}%, ${sy * k}%) translateZ(${p.v[2] * k}px)`;
    });
    root.style.setProperty('--xp', k.toFixed(3));
    root.classList.toggle('open', e > .6);
    range.value = Math.round(e * 100);
  }
  function animTo(t) {
    target = t; cancelAnimationFrame(raf);
    const s = e, t0 = performance.now(), dur = 1300 * Math.abs(t - s) + 200;
    const step = now => { const q = Math.min(1, (now - t0) / dur); e = s + (t - s) * q; render(); if (q < 1) raf = requestAnimationFrame(step); };
    raf = requestAnimationFrame(step);
  }
  range.addEventListener('input', () => { touched = true; cancelAnimationFrame(raf); e = range.value / 100; render(); });
  root.querySelectorAll('[data-x]').forEach(b => b.addEventListener('click', () => { touched = true; animTo(+b.dataset.x); }));
  /* rotation 3D au survol / glisser */
  const stage = root.querySelector('.xp-scene');
  let rx = -8, ry = 18, drag = null;
  const rot = () => scene.style.transform = `rotateX(${rx}deg) rotateY(${ry}deg)`;
  stage.addEventListener('pointerdown', ev => { drag = { x: ev.clientX, y: ev.clientY, rx, ry }; stage.setPointerCapture(ev.pointerId); });
  stage.addEventListener('pointermove', ev => {
    if (!drag) return;
    ry = Math.max(-40, Math.min(40, drag.ry + (ev.clientX - drag.x) * .25));
    rx = Math.max(-25, Math.min(20, drag.rx - (ev.clientY - drag.y) * .2)); rot();
  });
  ['pointerup', 'pointercancel'].forEach(t => stage.addEventListener(t, () => drag = null));
  rot(); render();
  const io = new IntersectionObserver(es => es.forEach(x => { if (x.isIntersecting) { setTimeout(() => { if (!touched) animTo(1); }, 500); io.disconnect(); } }), { threshold: .45 });
  io.observe(root);
})();
