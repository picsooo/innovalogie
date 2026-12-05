#!/usr/bin/env python3
"""Génère les 2 versions du site INNOVALOGIE (moderne à la racine, corporate dans /corporate/)."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FZ = 'https://fundrazr.com/92nOJf?ref=ab_74kXUta9lTJ74kXUta9lTJ'
PAGES = [('', 'Accueil'), ('akkay-300', 'AKKAY-300'), ('fabrication', 'Fabrication'),
         ('impact', 'Impact'), ('a-propos', 'À propos'), ('contact', 'Contact')]
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
I = {
 'seat': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M7 4v8a3 3 0 003 3h6l2 5M7 9h7"/><circle cx="9" cy="18" r="3"/></svg>',
 'bolt': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M13 2L4 14h7l-1 8 9-12h-7z"/></svg>',
 'shield': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 3l8 4v5c0 5-3.5 8-8 9-4.5-1-8-4-8-9V7z"/><path d="M9 12l2 2 4-4"/></svg>',
 'flag': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M5 21V4h11l-2 4 2 4H5"/></svg>',
 'tool': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M14.7 6.3a4 4 0 00-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 005.4-5.4l-2.5 2.5-2.4-.6-.6-2.4z"/></svg>',
 'cert': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="9" r="6"/><path d="M8.5 14l-1.5 7 5-3 5 3-1.5-7"/></svg>',
 'heart': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 21s-7.5-4.6-9.6-9.2C.9 8.4 3 4.5 6.8 4.5c2.1 0 3.6 1.1 4.2 2.4h2c.6-1.3 2.1-2.4 4.2-2.4 3.8 0 5.9 3.9 4.4 7.3C19.5 16.4 12 21 12 21z"/></svg>',
 'eye': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>',
 'cam': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="6" width="18" height="14" rx="2"/><circle cx="12" cy="13" r="3.5"/><path d="M8 6l1.5-2h5L16 6"/></svg>',
 'mail': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>',
 'pin': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 21s-7-6-7-11a7 7 0 0114 0c0 5-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/></svg>',
 'users': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.8-3.5 3.3-5.5 6.5-5.5s5.7 2 6.5 5.5M16 4.5a3.5 3.5 0 010 7M18 14.5c2 .7 3.2 2.6 3.6 5.5"/></svg>',
}


def head(a, version):
    css = 'modern.css' if version == 'm' else 'corporate.css'
    fonts = ('family=Unbounded:wght@400;500;600;700&family=Manrope:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500'
             if version == 'm' else
             'family=Archivo:wght@500;600;700;800&family=IBM+Plex+Sans:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500')
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>INNOVALOGIE</title>
<meta name="description" content="INNOVALOGIE conçoit l'AKKAY-300, premier fauteuil roulant électrique de catégorie B Made in Algeria, développé selon la norme EN 12184:2022.">
<meta property="og:title" content="INNOVALOGIE — AKKAY-300, Made in Algeria">
<meta property="og:image" content="{a}og.jpg">
<link rel="icon" href="{a}favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{fonts}&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{a}{css}?v=VER">
</head>
<body class="v-{version}">
'''


def nav(base, a, don, cur):
    li = ''.join(f'<li><a href="{base}{s + "/" if s else ""}"{" class=cur" if s == cur else ""}>{n}</a></li>' for s, n in PAGES[1:])
    return f'''<nav id="nav"{' class="solid"' if cur else ''}><div class="nav" id="navi">
  <a class="logo" href="{base}"><img src="{a}logo.png" alt="INNOVALOGIE"></a>
  <ul>{li}</ul>
  <a class="btn btn-p" href="{don}">Parrainer un fauteuil</a>
  <button class="burger" aria-label="Menu"><svg viewBox="0 0 24 24" width="24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 8h16M4 16h16"/></svg></button>
</div></nav>
'''


def foot(base, a, don, slug, version, up):
    other = up + ('corporate/' if version == 'm' else '') + (slug + '/' if slug else '')
    if version == 'm':
        sw = f'<a class="on">Moderne</a><a href="{other}">Corporate</a>'
    else:
        sw = f'<a href="{other}">Moderne</a><a class="on">Corporate</a>'
    links = ''.join(f'<li><a href="{base}{s + "/" if s else ""}">{n}</a></li>' for s, n in PAGES)
    xp = f'<script src="{a}explode.js?v=VER"></script>' if slug in ('akkay-300', '') else ''
    return f'''<footer><div class="wrap">
  <div class="fgrid">
    <div><img src="{a}logo.png" alt="INNOVALOGIE"><p>Startup d'ingénierie algérienne. Nous concevons l'AKKAY-300, premier fauteuil roulant électrique de catégorie B Made in Algeria.</p></div>
    <div><h5>Navigation</h5><ul>{links}</ul></div>
    <div><h5>Campagne</h5><ul><li><a href="{don}">Parrainer un fauteuil</a></li><li><a href="{FZ}" target="_blank" rel="noopener">Page FundRazr</a></li><li><a href="{base}impact/">Associations partenaires</a></li></ul></div>
    <div><h5>Contact</h5><ul><li><a href="mailto:innovalogie@gmail.com">innovalogie@gmail.com</a></li><li>Alger, Algérie</li></ul></div>
  </div>
  <div class="fbot"><span>© 2026 INNOVALOGIE — AKKAY-300 · Made in Algeria</span><span>Norme EN 12184:2022 (catégorie B) en cours d'obtention · homologation ANPP en cours</span></div>
  <div class="wm-credit">Made with <span class="wm-heart">♥</span> by <a href="https://webminds.dz" target="_blank" rel="noopener">Webminds</a></div><style>.wm-credit{{text-align:center;font-size:13px;opacity:.75;padding:14px 0 4px;letter-spacing:.02em}}.wm-credit a{{font-weight:700;text-decoration:none;color:inherit;border-bottom:1px solid currentColor}}.wm-credit a:hover{{opacity:.8}}.wm-heart{{color:#e5484d;display:inline-block;animation:wmb 1.4s ease-in-out infinite}}@keyframes wmb{{0%,100%{{transform:scale(1)}}50%{{transform:scale(1.25)}}}}</style>
</div></footer>
<script src="{a}site.js?v=VER"></script>{xp}
</body>
</html>
'''


def ph(base, crumb, kicker, title, lead):
    return f'''<header class="ph"><div class="grid-bg"></div><div class="wrap">
  <div class="crumb rv"><a href="{base}">Accueil</a> / {crumb}</div>
  <span class="mono rv d1" style="display:block;margin-top:26px">{kicker}</span>
  <h1 class="display rv d1">{title}</h1>
  <p class="lead rv d2">{lead}</p>
</div></header>
'''


def explode_block():
    return '''<div class="xp" id="xp">
  <div class="xp-stage rv">
    <span class="xp-hint">Glissez pour faire pivoter · survolez une pièce</span>
    <div class="xp-scene"><div class="xp-rot"></div></div>
    <div class="xp-ui"><button data-x="0">Assemblé</button><input class="xp-range" type="range" min="0" max="100" value="0" aria-label="Éclater le fauteuil"><button data-x="1">Éclaté</button></div>
  </div>
  <ul class="xp-list rv d1"></ul>
</div>'''


def specs_grid():
    items = [('Vitesse max.', '10<small>km/h</small>', 'Intérieur & extérieur'), ('Charge utile', '150<small>kg</small>', 'Châssis acier renforcé'),
             ('Pente sûre', '11,5<small>°</small>', 'Trottoirs et rampes'), ('Moteurs', '2×320<small>W</small>', 'Motoréducteurs 24 V'),
             ('Batteries', '55<small>Ah</small>', 'Pack étanche Plomb/Gel 24 V'), ('Roues', '14″/9″', 'Arrière motrices / avant'),
             ('Intégration', '60<small>%</small>', 'Fabrication locale'), ('Norme', 'EN<small>12184</small>', 'Catégorie B · en cours d\u2019obtention')]
    return '<div class="specs rv">' + ''.join(f'<div class="sp"><span class="mono">{a}</span><div class="v">{b}</div><p>{c}</p></div>' for a, b, c in items) + '</div>'


def fab_steps(a):
    st = [('w', 'chassis-3d.jpg', 'Conception 3D', 'Vision technique et architecture du châssis.'),
          ('', 'chassis-reel.jpg', 'Châssis réel', 'Passage du modèle à la structure physique en acier.'),
          ('', 'assemblage.jpg', 'Assemblage', 'Montage en atelier : preuve concrète d’avancement.'),
          ('', 'lot.jpg', 'Première série', 'Les premiers AKKAY-300 prêts à être remis.')]
    return '<div class="prog rv"><i></i></div><div class="fab">' + ''.join(
        f'<div class="step rv d{i}"><figure class="{w}"><span class="n">ÉTAPE 0{i + 1}</span><img src="{a}{img}" alt="{t}"></figure><div class="b"><h4>{t}</h4><p>{p}</p></div></div>'
        for i, (w, img, t, p) in enumerate(st)) + '</div>'


def partners_chips(a):
    return f'''<div class="partners"><div><img src="{a}asimc.jpg" alt="">ASIMC · Béjaïa</div><div><img src="{a}kafel.jpg" alt="">Kafel el Yatim · Bouira</div><div><img src="{a}coeurs.jpg" alt="">Cœurs Cléments du Monde</div></div>'''


def ring():
    return '''<div class="ring rv"><svg viewBox="0 0 120 120"><defs><linearGradient id="rg" x1="0" x2="1"><stop offset="0" stop-color="#5fe3dc"/><stop offset="1" stop-color="#c38ef3"/></linearGradient></defs><circle class="bg" cx="60" cy="60" r="50"/><circle class="fg" cx="60" cy="60" r="50"/></svg><div><strong class="gt">60 %</strong><span class="muted">d'intégration locale</span></div></div>'''


def cta_band(don, title='Dès 10 €, vous faites avancer un fauteuil.', btn='Parrainer un fauteuil'):
    return f'''<section class="tight"><div class="wrap"><div class="cta-band rv"><div><span class="mono">Campagne de solidarité</span><h2 class="display" style="margin-top:14px">{title}</h2></div><a class="btn btn-p" href="{don}">{btn} {ARROW}</a></div></div></section>'''


# ---------------------------------------------------------------- pages
def p_home(base, a, don):
    return f'''<header class="hero hero-p" id="top">
  <div class="wrap hero-grid">
    <div>
      <span class="pill rv"><b>AKKAY-300</b> Ingénierie & mobilité électrique</span>
      <h1 class="display rv d1">La liberté de bouger,<br><span class="gt">conçue en Algérie.</span></h1>
      <p class="lead rv d2">L'AKKAY-300 est le premier fauteuil roulant électrique de catégorie B Made in Algeria : robuste, confortable, et réparable ici, avec des pièces disponibles localement.</p>
      <div class="ctas rv d3"><a class="btn btn-p" href="{base}akkay-300/">Découvrir l'AKKAY-300 {ARROW}</a><a class="btn btn-g" href="{don}">Soutenir la campagne</a></div>
      <div class="hero-stats">
        <div class="hs rv d1"><strong class="gt" data-c="8">0</strong><span>fauteuils<br>au total</span></div>
        <div class="hs rv d2"><strong class="gt" data-c="1">0</strong><span>fauteuil<br>livré</span></div>
        <div class="hs rv d3"><strong class="gt" data-c="2">0</strong><span>en cours de<br>fabrication</span></div>
        <div class="hs rv d3"><strong class="gt" data-c="5">0</strong><span>restent<br>à lancer</span></div>
      </div>
    </div>
    <div class="hslider rv d1" id="hslider">
      <div class="hs-track">
        <div class="hs-slide hs-vid on" data-i="0">
          <video src="{a}video-fondateur.mp4" poster="{a}video-poster.jpg" playsinline preload="none"></video>
          <div class="hs-ov"><span class="hs-tag">Message du fondateur</span><button class="hs-play" type="button" aria-label="Lire la vidéo"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M7 4.5v15l13-7.5z"/></svg></button><p><b>Le fondateur d'INNOVALOGIE présente le projet</b>Pourquoi l'AKKAY-300, et à qui il est destiné</p></div>
        </div>
        <div class="hs-slide" data-i="1">
          <div class="hero-prod">
            <div class="halo"></div><div class="orbit"></div>
            <img src="{a}akkay-cut.webp" alt="Fauteuil roulant électrique AKKAY-300">
            <div class="floor"></div>
            <span class="chip c1"><b>2 × 320 W</b>motorisation</span>
            <span class="chip c2"><b>EN 12184</b>en cours d'obtention</span>
            <span class="chip c3"><b>150 kg</b>charge utile</span>
          </div>
        </div>
        <div class="hs-slide hs-vid" data-i="2">
          <video src="{a}livraison-1.mp4" poster="{a}livraison-1-poster.jpg" playsinline preload="none"></video>
          <div class="hs-ov"><span class="hs-tag hs-ok">Jour 1 · premier fauteuil livré</span><button class="hs-play" type="button" aria-label="Lire la vidéo"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M7 4.5v15l13-7.5z"/></svg></button><p><b>La remise du premier fauteuil</b>Un bénéficiaire découvre son autonomie</p></div>
        </div>
      </div>
      <div class="hs-nav"><button class="hs-arr" data-d="-1" type="button" aria-label="Précédent"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M15 6l-6 6 6 6"/></svg></button><div class="hs-dots"><button class="on" type="button" aria-label="Message du fondateur"></button><button type="button" aria-label="Le fauteuil"></button><button type="button" aria-label="Premier fauteuil livré"></button></div><button class="hs-arr" data-d="1" type="button" aria-label="Suivant"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M9 6l6 6-6 6"/></svg></button></div>
    </div>
  </div>
  </div>
</header>
<div class="marq"><div class="t">{"".join(f"<span>{x}</span>" for x in ["Norme EN 12184 en cours d'obtention", "Catégorie B", "60 % d'intégration locale", "2 × 320 W", "24 V · 55 Ah", "150 kg de charge utile", "SAV & pièces en Algérie"] * 2)}</div></div>

<section><div class="wrap">
  <div class="sh"><div><span class="mono rv">01 — Le produit</span><h2 class="display rv d1">Pensé pour le confort, <span class="gt">bâti pour le terrain algérien.</span></h2></div>
  <p class="rv d2">Siège et architecture du châssis ont été dessinés pour accompagner les personnes à mobilité réduite au quotidien, à l'intérieur comme à l'extérieur.</p></div>
  <div class="prod">
    <div class="stage rv"><img class="on" src="{a}face.jpg" alt="AKKAY-300 de face"><img src="{a}arriere.jpg" alt="AKKAY-300 arrière"><img class="full" src="{a}vue-reelle.jpg" alt="AKKAY-300 terrain">
      <div class="tabs"><button class="on" data-i="0">Face</button><button data-i="1">Arrière</button><button data-i="2">Terrain</button></div></div>
    <div class="feats">
      <div class="card rv d1"><div class="ic">{I['seat']}</div><h3>Confort d'assise</h3><p>Siège rembourré, dossier haut avec appui-tête, accoudoirs et repose-pieds réglables. Pliable, conçu après les retours de nos utilisateurs.</p></div>
      <div class="card rv d2"><div class="ic">{I['bolt']}</div><h3>Motorisation puissante</h3><p>Deux motoréducteurs 320 W, contrôleur Dynamic Controls et batteries 24 V 55 Ah pour une grande autonomie.</p></div>
      <div class="card rv d3"><div class="ic">{I['shield']}</div><h3>Sécurité active</h3><p>Freinage électromagnétique automatique, roulettes anti-bascule, roues motrices 14″ et avant 9″.</p></div>
      <a class="btn btn-g rv" href="{base}akkay-300/#eclate" style="justify-self:start">Voir le fauteuil en vue éclatée 3D {ARROW}</a>
    </div>
  </div>
</div></section>

<section class="tight"><div class="wrap">
  <div class="sh"><div><span class="mono rv">02 — Pourquoi INNOVALOGIE</span><h2 class="display rv d1">Fabriqué ici. <span class="gt">Réparé ici.</span></h2></div></div>
  <div class="g3">
    <div class="card rv"><div class="ic">{I['flag']}</div><h3>Ingénierie algérienne</h3><p>Conçu par une équipe d'ingénieurs algériens, avec 60 % d'intégration locale.</p></div>
    <div class="card rv d1"><div class="ic">{I['tool']}</div><h3>SAV de proximité</h3><p>Batteries et pièces disponibles en Algérie : plus de fauteuil immobilisé faute de pièces importées.</p></div>
    <div class="card rv d2"><div class="ic">{I['cert']}</div><h3>Norme européenne</h3><p>Certification EN 12184:2022 (catégorie B) en cours d'obtention : essais en laboratoire et homologation ANPP en cours.</p></div>
  </div>
</div></section>

<section class="tight"><div class="wrap">
  <div class="sh"><div><span class="mono rv">03 — Fabrication</span><h2 class="display rv d1">De la 3D à la <span class="gt">série réelle.</span></h2></div><a class="btn btn-g rv d2" href="{base}fabrication/">Notre démarche {ARROW}</a></div>
  {fab_steps(a)}
</div></section>

<section class="tight"><div class="wrap"><div class="impact rv">
  <img src="{a}action-4.jpg" alt="">
  <div><span class="mono" style="color:#c9d1e0">04 — Campagne de solidarité</span>
    <h2 class="display">Ensemble, redonnons de <span class="gt">l'autonomie.</span></h2>
    <p>Chaque fauteuil parrainé est remis gratuitement à un bénéficiaire identifié avec nos associations partenaires, avec reportage photo/vidéo de la remise.</p>
    <a class="btn btn-p" href="{don}">Parrainer un fauteuil {ARROW}</a>{partners_chips(a)}</div>
  <div><div class="counter gt" data-c="41">0</div><span>personnes à mobilité réduite à équiper<br>au cours des trois prochains mois</span><small class="cnote">Nous avons commencé par 8 fauteuils en décembre.</small></div>
</div></div></section>
{cta_band(don, 'Associations, institutions, partenaires : parlons-en.', 'Nous contacter').replace(don, base + 'contact/').replace('Campagne de solidarité', 'Contact')}
'''


def p_akkay(base, a, don):
    return ph(base, 'AKKAY-300', 'Le fauteuil', 'AKKAY-300 : <span class="gt">catégorie B, Made in Algeria.</span>',
              'Un fauteuil roulant électrique conçu pour l’intérieur comme pour l’extérieur, robuste sur le terrain algérien et entretenable localement.') + f'''
<section><div class="wrap"><div class="prod">
  <div class="stage rv"><img class="on" src="{a}face.jpg" alt="AKKAY-300 de face"><img src="{a}arriere.jpg" alt="AKKAY-300 arrière"><img class="full" src="{a}vue-reelle.jpg" alt="AKKAY-300 terrain">
    <div class="tabs"><button class="on" data-i="0">Face</button><button data-i="1">Arrière</button><button data-i="2">Terrain</button></div></div>
  <div class="feats">
    <div class="card rv d1"><div class="ic">{I['seat']}</div><h3>Confort d'assise</h3><p>Siège rembourré, dossier haut avec appui-tête, accoudoirs et repose-pieds réglables. Fauteuil pliable, conçu après les retours de nos utilisateurs.</p></div>
    <div class="card rv d2"><div class="ic">{I['bolt']}</div><h3>Motorisation & autonomie</h3><p>Deux motoréducteurs 320 W (24 V), contrôleur électronique Dynamic Controls, pack batteries étanches Plomb/Gel 24 V 55 Ah.</p></div>
    <div class="card rv d3"><div class="ic">{I['shield']}</div><h3>Sécurité</h3><p>Freinage électromagnétique automatique, roulettes anti-bascule, vitesse limitée à 10 km/h, pente sûre de 11,5°.</p></div>
  </div>
</div></div></section>

<section class="tight" id="eclate"><div class="wrap">
  <div class="sh"><div><span class="mono rv">Vue éclatée</span><h2 class="display rv d1">De quoi est fait <span class="gt">l'AKKAY-300&nbsp;?</span></h2></div>
  <p class="rv d2">Faites glisser le curseur pour séparer les composants, faites pivoter la vue et survolez la liste pour isoler une pièce.</p></div>
  {explode_block()}
</div></section>

<section class="tight"><div class="wrap">
  <div class="sh"><div><span class="mono rv">Fiche technique</span><h2 class="display rv d1">Les chiffres <span class="gt">qui comptent.</span></h2></div></div>
  {specs_grid()}
  <div class="tbox rv" style="margin-top:22px"><table class="tech">
    <tr><th>Catégorie</th><td>B — usage intérieur et extérieur</td></tr>
    <tr><th>Norme</th><td>EN 12184:2022 — certification en cours d'obtention</td></tr>
    <tr><th>Châssis</th><td>Acier renforcé, pliable</td></tr>
    <tr><th>Roues</th><td>Arrière motrices 14″ · avant pivotantes 9″</td></tr>
    <tr><th>Motorisation</th><td>2 motoréducteurs 320 W, 24 V</td></tr>
    <tr><th>Électronique</th><td>Contrôleur Dynamic Controls, commande joystick</td></tr>
    <tr><th>Batteries</th><td>Pack étanche Plomb/Gel 24 V 55 Ah (2 × 12 V 55 Ah), disponible en Algérie</td></tr>
    <tr><th>Freinage</th><td>Électromagnétique automatique</td></tr>
    <tr><th>Sécurité</th><td>Roulettes anti-bascule</td></tr>
    <tr><th>Performances</th><td>10 km/h max. · pente sûre 11,5° · charge utile 150 kg</td></tr>
    <tr><th>Intégration locale</th><td>60 %</td></tr>
  </table></div>
</div></section>

<section class="tight"><div class="wrap">
  <div class="sh"><div><span class="mono rv">En situation</span><h2 class="display rv d1">Testé dans <span class="gt">la rue, pas en vitrine.</span></h2></div></div>
  <div class="g4">
    <div class="photo rv" style="min-height:380px"><img src="{a}action-3.jpg" alt=""></div>
    <div class="photo rv d1" style="min-height:380px"><img src="{a}action-1.jpg" alt=""></div>
    <div class="photo rv d2" style="min-height:380px"><img src="{a}action-2.jpg" alt=""></div>
    <div class="photo rv d3" style="min-height:380px"><img src="{a}expo.jpg" alt=""></div>
  </div>
</div></section>
{cta_band(don)}
'''


def p_fab(base, a, don):
    tl = [('01', 'Conception 3D du châssis', 'Modélisation complète et architecture du produit selon les exigences de la norme BS EN 12184:2022.', ''),
          ('02', 'Prototypage du châssis', 'Passage du modèle à la structure physique en acier renforcé.', ''),
          ('03', 'Assemblage en atelier', 'Motorisation, électronique Dynamic Controls, batteries et assise : montage et réglages en atelier.', ''),
          ('04', 'Première série', 'Série de 8 fauteuils : 1 livré, 2 en cours de fabrication, 5 restent à lancer.', ''),
          ('05', 'Essais en laboratoire accrédité', 'Tests internationaux selon EN 12184:2022 pour valider sécurité et performances.', 'À venir'),
          ('06', 'Homologation ANPP', 'Dossier d’homologation officielle en Algérie.', 'À venir'),
          ('07', 'Unité de production locale', 'Équipement d’une unité de fabrication en Algérie, avec SAV et stock de pièces.', 'Objectif')]
    tlh = ''.join(f'<div class="rv"><i>{n}</i><div><h3>{t}{f"<span class=\"tag todo\">{g}</span>" if g else "<span class=\"tag\">Réalisé</span>"}</h3><p>{p}</p></div></div>' for n, t, p, g in tl)
    return ph(base, 'Fabrication', 'Notre démarche', 'Une ingénierie <span class="gt">algérienne, de bout en bout.</span>',
              'De la conception 3D à l’assemblage en atelier, chaque étape est documentée. Objectif : une filière locale capable de concevoir, fabriquer et entretenir.') + f'''
<section><div class="wrap">
  <div class="g4" style="margin-bottom:80px">
    <div class="card rv"><div class="num gt" data-c="8">0</div><h3>Fauteuils au total</h3><p>La première série de l'AKKAY-300.</p></div>
    <div class="card rv d1"><div class="num gt" data-c="1">0</div><h3>Livré</h3><p>Déjà remis à son bénéficiaire.</p></div>
    <div class="card rv d2"><div class="num gt" data-c="2">0</div><h3>En fabrication</h3><p>En cours d'assemblage dans notre atelier.</p></div>
    <div class="card rv d3"><div class="num gt" data-c="5">0</div><h3>Restent à lancer</h3><p>Leur fabrication dépend des parrainages.</p></div>
  </div>
  {fab_steps(a)}
</div></section>
<section class="tight"><div class="wrap split">
  <div><span class="mono rv">Feuille de route</span><h2 class="display rv d1" style="font-size:clamp(30px,3.6vw,50px);margin:16px 0 40px">Du prototype <span class="gt">à l'industrie.</span></h2><div class="tl">{tlh}</div></div>
  <div style="display:grid;gap:22px;align-content:start">
    <div class="panel rv"><span class="mono">Intégration locale</span><h3 class="display">Un fauteuil qu'on peut <span class="gt">entretenir en Algérie.</span></h3><p>La quasi-totalité des fauteuils électriques sont importés : prix élevés, délais longs, pièces introuvables. L'AKKAY-300 s'appuie sur des composants disponibles localement.</p>{ring()}</div>
    <div class="photo rv d1"><img src="{a}assemblage.jpg" alt="Assemblage en atelier"><div class="cap">Assemblage en atelier : preuve concrète d'avancement.</div></div>
  </div>
</div></section>
{cta_band(don, 'Votre parrainage accélère la certification et la production locale.')}
'''


def p_impact(base, a, don):
    return ph(base, 'Impact', 'Impact social', 'Un fauteuil, c’est <span class="gt">une vie qui reprend.</span>',
              'Chaque AKKAY-300 parrainé est remis gratuitement à une personne à mobilité réduite, identifiée avec nos associations partenaires.') + f'''
<section><div class="wrap">
  <div class="sh"><div><span class="mono rv">Le défi</span><h2 class="display rv d1">Pour beaucoup, sortir de chez soi <span class="gt">reste un rêve lointain.</span></h2></div></div>
  <div class="g3">
    <div class="card rv"><div class="ic">{I['bolt']}</div><h3>Des prix inaccessibles</h3><p>La quasi-totalité des fauteuils électriques sont importés, à des prix hors de portée de nombreuses familles.</p></div>
    <div class="card rv d1"><div class="ic">{I['eye']}</div><h3>Des délais interminables</h3><p>Approvisionnement long et disponibilité limitée.</p></div>
    <div class="card rv d2"><div class="ic">{I['tool']}</div><h3>Pas de maintenance</h3><p>Peu de pièces de rechange et de SAV de proximité : la moindre panne immobilise le fauteuil.</p></div>
  </div>
</div></section>
<section class="tight"><div class="wrap"><div class="impact rv">
  <img src="{a}action-2.jpg" alt="">
  <div><span class="mono" style="color:#c9d1e0">Objectif</span><h2 class="display">Premier palier : 8 fauteuils. <span class="gt">Puis 41.</span></h2>
  <p>Se déplacer librement, retrouver l'école ou sa communauté, gagner en autonomie et soulager les familles et les aidants.</p><a class="btn btn-p" href="{don}">Parrainer un fauteuil {ARROW}</a></div>
  <div><div class="counter gt" data-c="41">0</div><span>fauteuils AKKAY-300 à déployer<br>au cours des trois prochains mois</span><small class="cnote">Nous avons commencé par 8 fauteuils en décembre.</small></div>
</div></div></section>
<section class="tight"><div class="wrap">
  <div class="sh"><div><span class="mono rv">Comment ça marche</span><h2 class="display rv d1">Du parrain <span class="gt">au bénéficiaire.</span></h2></div></div>
  <div class="g3">
    <div class="card rv"><div class="ic">{I['heart']}</div><h3>1. Vous parrainez</h3><p>De 10 € à 3 000 € (fauteuil complet), seul ou à plusieurs, via la plateforme FundRazr.</p></div>
    <div class="card rv d1"><div class="ic">{I['tool']}</div><h3>2. Nous fabriquons</h3><p>Composants, usinage du châssis, assemblage et stock de pièces de rechange pour le SAV.</p></div>
    <div class="card rv d2"><div class="ic">{I['cam']}</div><h3>3. Remise filmée</h3><p>Le fauteuil est remis gratuitement en main propre, en présence de l'association, avec reportage photo/vidéo.</p></div>
  </div>
</div></section>
<section class="tight"><div class="wrap">
  <div class="sh"><div><span class="mono rv">Associations partenaires</span><h2 class="display rv d1">Sur le terrain, <span class="gt">à nos côtés.</span></h2></div></div>
  <div class="g3">
    <div class="card pcard rv"><img src="{a}asimc.jpg" alt="ASIMC"><h3>ASIMC</h3><div class="city">Béjaïa</div><p>Association de soutien aux personnes atteintes d'infirmité motrice cérébrale.</p></div>
    <div class="card pcard rv d1"><img src="{a}kafel.jpg" alt="Kafel el Yatim"><h3>Kafel el Yatim</h3><div class="city">Bouira</div><p>Aide aux enfants orphelins ; une vingtaine d'enfants en situation de handicap déjà orientés vers le programme.</p></div>
    <div class="card pcard rv d2"><img src="{a}coeurs.jpg" alt="Cœurs Cléments du Monde"><h3>Cœurs Cléments du Monde</h3><div class="city">Québec · Algérie</div><p>Association humanitaire qui a déjà reçu et distribué des fauteuils INNOVALOGIE.</p></div>
  </div>
</div></section>
{cta_band(don, 'Quelques minutes de votre soutien, des années de liberté pour eux.', 'Je parraine')}
'''


def p_about(base, a, don):
    return ph(base, 'À propos', 'INNOVALOGIE', 'Construire en Algérie <span class="gt">la mobilité électrique de demain.</span>',
              'INNOVALOGIE est une startup d’ingénierie algérienne en phase de prototypage et de développement industriel, dédiée aux personnes à mobilité réduite.') + f'''
<section><div class="wrap split">
  <div><span class="mono rv">Notre mission</span><p class="quote rv d1" style="margin-top:20px">Produire, livrer, maintenir, et construire dans la durée <span class="gt">une solution algérienne crédible</span> pour la mobilité des personnes à mobilité réduite.</p></div>
  <div class="photo rv d1"><img src="{a}expo.jpg" alt="Présentation de l'AKKAY-300"><div class="cap">L'AKKAY-300 présenté au public.</div></div>
</div></section>
<section class="tight"><div class="wrap">
  <div class="sh"><div><span class="mono rv">Nos engagements</span><h2 class="display rv d1">Ce qui nous <span class="gt">guide.</span></h2></div></div>
  <div class="g4">
    <div class="card rv"><div class="ic">{I['flag']}</div><h3>Ingénierie locale</h3><p>Concevoir et fabriquer en Algérie, avec 60 % d'intégration locale.</p></div>
    <div class="card rv d1"><div class="ic">{I['cert']}</div><h3>Exigence</h3><p>Un développement aligné sur la norme EN 12184:2022, dont la certification est en cours d'obtention, et l'homologation ANPP.</p></div>
    <div class="card rv d2"><div class="ic">{I['tool']}</div><h3>Proximité</h3><p>Un SAV et des pièces disponibles près des utilisateurs.</p></div>
    <div class="card rv d3"><div class="ic">{I['eye']}</div><h3>Transparence</h3><p>Avancement documenté, remises filmées, défis assumés.</p></div>
  </div>
</div></section>
<section class="tight"><div class="wrap split">
  <div class="panel rv"><span class="mono">Notre vision</span><h3 class="display">Bien plus qu'une <span class="gt">première série.</span></h3><p>Nous voulons bâtir en Algérie une capacité durable de conception, de fabrication, de support technique et d'amélioration continue dans la mobilité électrique adaptée. D'autres produits pour les personnes à mobilité réduite sont en développement.</p></div>
  <div class="panel rv d1"><span class="mono">Transparence</span><h3 class="display">Les défis, <span class="gt">on en parle.</span></h3><p>Approvisionnement en composants, montée en cadence, structuration du SAV, contrôle qualité, certification : nous avançons avec méthode pour transformer un travail déjà engagé en une production fiable et durable.</p></div>
</div></section>
{cta_band(don)}
'''


def p_contact(base, a, don):
    return ph(base, 'Contact', 'Contact', 'Parlons de <span class="gt">mobilité.</span>',
              'Associations, institutions, distributeurs, journalistes ou futurs utilisateurs : écrivez-nous, nous répondons rapidement.') + f'''
<section><div class="wrap split" style="align-items:start">
  <div class="card rv" style="padding:40px">
    <h3 style="margin-bottom:22px">Envoyez-nous un message</h3>
    <form class="cf" id="cform">
      <label>Nom complet<input name="nom" required></label>
      <label>Organisation<input name="org"></label>
      <label>Téléphone<input name="tel" type="tel"></label>
      <label>Sujet<select name="sujet"><option>Partenariat / association</option><option>Parrainage</option><option>Demande de fauteuil</option><option>Presse</option><option>Autre</option></select></label>
      <label class="full">Message<textarea name="msg" required></textarea></label>
      <div class="full"><button class="btn btn-p" type="submit">Envoyer {ARROW}</button></div>
    </form>
  </div>
  <div style="display:grid;gap:18px">
    <div class="card rv d1"><div class="ic">{I['mail']}</div><h3>E-mail</h3><p style="margin-bottom:14px">Réponse sous 48 h ouvrées.</p><a class="mail" href="mailto:innovalogie@gmail.com">innovalogie@gmail.com</a></div>
    <div class="card rv d2"><div class="ic">{I['pin']}</div><h3>Localisation</h3><p>Alger, Algérie</p></div>
    <div class="card rv d3"><div class="ic">{I['heart']}</div><h3>Soutenir le projet</h3><p style="margin-bottom:18px">Parrainez un AKKAY-300 dès 10 €.</p><a class="btn btn-p" href="{don}">Parrainer {ARROW}</a></div>
  </div>
</div></section>
<section class="tight"><div class="wrap" style="max-width:900px">
  <div class="sh"><div><span class="mono rv">FAQ</span><h2 class="display rv d1">Questions fréquentes</h2></div></div>
  <div class="rv">
    <details open><summary>Peut-on acheter l'AKKAY-300 ?</summary><p>Pas encore. INNOVALOGIE est en phase de prototypage et de développement industriel et ne commercialise pas encore ses produits. Les premiers fauteuils sont remis gratuitement via la campagne de parrainage.</p></details>
    <details><summary>Comment un bénéficiaire est-il choisi ?</summary><p>Les bénéficiaires sont identifiés avec nos associations partenaires (ASIMC, Kafel el Yatim, Cœurs Cléments du Monde). La remise se fait en main propre, avec reportage photo/vidéo.</p></details>
    <details><summary>Le fauteuil est-il certifié ?</summary><p>Pas encore : la certification EN 12184:2022 (catégorie B) est en cours d'obtention. Le fauteuil est développé selon les exigences de cette norme. Les essais en laboratoire accrédité et l'homologation ANPP font partie des prochaines étapes financées par la campagne.</p></details>
    <details><summary>Qu'en est-il de l'entretien ?</summary><p>Les batteries et pièces sont disponibles localement et notre atelier assure le suivi de maintenance des fauteuils remis.</p></details>
  </div>
</div></section>
'''


BUILD = {'': p_home, 'akkay-300': p_akkay, 'fabrication': p_fab, 'impact': p_impact, 'a-propos': p_about, 'contact': p_contact}

for version, prefix in (('c', ''),):
    for slug, fn in BUILD.items():
        parts = [p for p in (prefix, slug) if p]
        depth = len(parts)
        up = '../' * depth
        a = up + 'assets/'
        base = up + (prefix + '/' if prefix else '')
        don = up + 'don/'
        html = head(a, version) + nav(base, a, don, slug) + fn(base, a, don) + foot(base, a, don, slug, version, up)
        out = os.path.join(ROOT, *parts, 'index.html')
        os.makedirs(os.path.dirname(out), exist_ok=True)
        html = html.replace('VER', '20261205c')
        open(out, 'w', encoding='utf-8').write(html)
        print('ok', out.replace(ROOT, ''))
