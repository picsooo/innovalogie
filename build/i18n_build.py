#!/usr/bin/env python3
"""Construit les versions traduites (/ar /en /de /es /pt) à partir des pages FR + build/tr/<lang>.json.
A lancer APRÈS build/gen.py.  Ajoute aussi le sélecteur de langue dans toutes les pages (FR compris)."""
import os, sys, json, re, shutil
sys.path.insert(0, os.path.dirname(__file__))
from i18n_lib import *

LANGS = [('fr', 'FR', 'Français'), ('ar', 'AR', 'العربية'), ('en', 'EN', 'English'),
         ('de', 'DE', 'Deutsch'), ('es', 'ES', 'Español'), ('pt', 'PT', 'Português')]
XP = {  # vue éclatée : noms / descriptions des 12 pièces
 'en': [('Headrest','Adjustable, padded'),('High backrest','Reinforced ergonomic seating'),('Comfort seat','High-density cushion'),('Armrests + joystick','Dynamic Controls controller'),('Seat support','Welded steel structure'),('Reinforced steel chassis','Foldable · 150 kg payload'),('Batteries 2 × 12 V 55 Ah','Sealed lead/gel, available in Algeria'),('Gear motors 2 × 320 W','24 V + electromagnetic brake'),('14″ drive wheels','Rear, propulsion'),('9″ front wheels','Swivelling, kerb climbing'),('Footrests','Liftable and adjustable'),('Anti-tip','Safety wheels')],
 'ar': [('مسند الرأس','قابل للتعديل ومبطّن'),('ظهر مرتفع','جلسة مريحة ومعزّزة'),('مقعد مريح','وسادة عالية الكثافة'),('مساند الذراعين + عصا التحكم','وحدة تحكم Dynamic Controls'),('حامل المقعد','هيكل فولاذي ملحوم'),('هيكل فولاذي معزّز','قابل للطي · حمولة 150 كغ'),('بطاريات 2 × 12 فولت 55 أمبير','رصاص/جل محكمة، متوفرة في الجزائر'),('محركات 2 × 320 واط','24 فولت + فرامل كهرومغناطيسية'),('عجلات دفع 14″','خلفية، للدفع'),('عجلات أمامية 9″','دوّارة، لتجاوز الأرصفة'),('مساند القدمين','قابلة للرفع والتعديل'),('مانع الانقلاب','عجلات أمان')],
 'de': [('Kopfstütze','Verstellbar, gepolstert'),('Hohe Rückenlehne','Verstärkte ergonomische Sitzfläche'),('Komfortsitz','Hochdichtes Polster'),('Armlehnen + Joystick','Dynamic-Controls-Steuerung'),('Sitzträger','Geschweißte Stahlstruktur'),('Verstärktes Stahlgestell','Faltbar · 150 kg Zuladung'),('Batterien 2 × 12 V 55 Ah','Versiegeltes Blei/Gel, in Algerien erhältlich'),('Getriebemotoren 2 × 320 W','24 V + elektromagnetische Bremse'),('14″-Antriebsräder','Hinten, Antrieb'),('9″-Vorderräder','Schwenkbar, für Bordsteine'),('Fußstützen','Hochklappbar und verstellbar'),('Kippschutz','Sicherheitsrollen')],
 'es': [('Reposacabezas','Regulable y acolchado'),('Respaldo alto','Asiento ergonómico reforzado'),('Asiento confort','Cojín de alta densidad'),('Reposabrazos + joystick','Controlador Dynamic Controls'),('Soporte del asiento','Estructura de acero soldada'),('Chasis de acero reforzado','Plegable · carga de 150 kg'),('Baterías 2 × 12 V 55 Ah','Plomo/gel estancas, disponibles en Argelia'),('Motorreductores 2 × 320 W','24 V + freno electromagnético'),('Ruedas motrices de 14″','Traseras, propulsión'),('Ruedas delanteras de 9″','Giratorias, para bordillos'),('Reposapiés','Abatibles y regulables'),('Antivuelco','Ruedas de seguridad')],
 'pt': [('Apoio de cabeça','Regulável e acolchoado'),('Encosto alto','Assento ergonómico reforçado'),('Assento conforto','Almofada de alta densidade'),('Apoios de braços + joystick','Controlador Dynamic Controls'),('Suporte do assento','Estrutura de aço soldada'),('Chassis de aço reforçado','Dobrável · carga de 150 kg'),('Baterias 2 × 12 V 55 Ah','Chumbo/gel estanques, disponíveis na Argélia'),('Motorredutores 2 × 320 W','24 V + travão eletromagnético'),('Rodas motrizes de 14″','Traseiras, propulsão'),('Rodas dianteiras de 9″','Giratórias, para passeios'),('Apoios de pés','Rebatíveis e reguláveis'),('Antitombo','Rodas de segurança')],
}
AR_CSS = '''<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&family=Noto+Kufi+Arabic:wght@600;700;800&family=Noto+Naskh+Arabic:wght@600;700&display=swap" rel="stylesheet">
<style>
html[dir=rtl] body{font-family:'IBM Plex Sans Arabic',system-ui,sans-serif}
html[dir=rtl] .display,html[dir=rtl] h1,html[dir=rtl] h2,html[dir=rtl] h3,html[dir=rtl] h4,html[dir=rtl] .num,html[dir=rtl] .counter{font-family:'Noto Kufi Arabic','IBM Plex Sans Arabic',sans-serif;letter-spacing:0}
html[dir=rtl] .serif,html[dir=rtl] .serif em{font-family:'Noto Naskh Arabic',serif;font-style:normal;letter-spacing:0;line-height:1.35}
html[dir=rtl] .mono,html[dir=rtl] .kick,html[dir=rtl] .crumb{letter-spacing:0;font-family:'IBM Plex Sans Arabic',sans-serif}
html[dir=rtl] .btn svg,html[dir=rtl] .cta svg:not(.heart),html[dir=rtl] .hs-arr svg{transform:scaleX(-1)}
html[dir=rtl] .marq{direction:ltr}
html[dir=rtl] .marq span{direction:rtl;unicode-bidi:isolate}
html[dir=rtl] .counter,html[dir=rtl] .counter+span,html[dir=rtl] .cnote{text-align:left}
html[dir=rtl] .tl:before{left:auto;right:23px}
html[dir=rtl] input,html[dir=rtl] textarea{direction:rtl}
html[dir=rtl] .xp-ui input{direction:ltr}
</style>'''
SW_CSS = '''<style>
.langsw{position:relative;font:700 13px system-ui,sans-serif}
.langsw>button{display:flex;align-items:center;gap:6px;border:1px solid rgba(128,140,160,.35);background:transparent;color:inherit;padding:8px 11px;border-radius:8px;cursor:pointer;font:inherit}
.langsw>button svg{width:15px;height:15px}
.langsw ul{position:absolute;top:calc(100% + 6px);inset-inline-end:0;list-style:none;margin:0;padding:6px;min-width:150px;background:#fff;color:#0d1b2e;border:1px solid #e2e7ee;border-radius:10px;box-shadow:0 16px 40px -16px rgba(13,27,46,.35);display:none;z-index:90}
.langsw.open ul{display:block}
.langsw li a{display:flex;justify-content:space-between;gap:12px;padding:9px 11px;border-radius:7px;font-weight:600}
.langsw li a:hover,.langsw li a.on{background:#f2f5f8}
.langsw li a span{opacity:.55;font-size:11px}
.nav ul{margin-inline:auto}
.nav .langsw{margin-inline-end:12px}
.top .langsw{margin-inline-start:auto;margin-inline-end:12px}
@media(max-width:980px){.nav .langsw{margin-inline-end:4px}}
</style>'''
SW_JS = '''<script>document.querySelectorAll('.langsw li a').forEach(a=>a.addEventListener('click',()=>{try{localStorage.setItem('innolang',a.getAttribute('hreflang'))}catch(e){}}));document.querySelectorAll('.langsw>button').forEach(b=>{b.onclick=e=>{e.stopPropagation();b.parentElement.classList.toggle('open')}});document.addEventListener('click',()=>document.querySelectorAll('.langsw').forEach(x=>x.classList.remove('open')));</script>'''
GLOBE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 010 18M12 3a14 14 0 000 18"/></svg>'

def page_url(lang, page):
    p = page.replace('index.html', '')
    return '/' + ('' if lang == 'fr' else lang + '/') + p

def switcher(lang, page):
    code = dict((l, c) for l, c, _ in LANGS)[lang]
    items = ''.join(f'<li><a href="{page_url(l, page)}" hreflang="{l}" lang="{l}"{" class=on" if l == lang else ""}>{n}<span>{c}</span></a></li>' for l, c, n in LANGS)
    return f'<div class="langsw" id="langsw"><button type="button" aria-label="Langue / Language">{GLOBE}{code}</button><ul>{items}</ul></div>'

REDIR = '''<script data-sw>(function(){try{var q=new URLSearchParams(location.search),f=q.get('lang');if(f){localStorage.setItem('innolang',f)}var L=f||localStorage.getItem('innolang');if(!L){L=((navigator.languages&&navigator.languages[0])||navigator.language||'fr').slice(0,2).toLowerCase();if(['fr','ar','en','de','es','pt'].indexOf(L)<0)L='en'}if(L!=='fr'&&['ar','en','de','es','pt'].indexOf(L)>-1){location.replace('/'+L+location.pathname+location.search+location.hash)}}catch(e){}})();</script>'''

def add_common(soup, lang, page):
    head = soup.head
    for old in soup.select('#langsw, style[data-sw], script[data-sw], link[data-hreflang]'):
        old.decompose()
    head.append(BeautifulSoup(SW_CSS.replace('<style>', '<style data-sw>'), 'html.parser'))
    if lang == 'fr':
        head.insert(0, BeautifulSoup(REDIR, 'html.parser'))
    for l, _, _ in LANGS + [('x-default', '', '')]:
        href = 'https://www.innovalogie.com' + page_url('fr' if l == 'x-default' else l, page)
        head.append(BeautifulSoup(f'<link data-hreflang rel="alternate" hreflang="{l}" href="{href}">', 'html.parser'))
    sw = BeautifulSoup(switcher(lang, page), 'html.parser')
    nav = soup.select_one('#navi')
    if nav:
        btn = nav.select_one('a.btn')
        btn.insert_before(sw)
    else:
        top = soup.select_one('.top .wrap')
        top.find('a', class_='cta').insert_before(sw)
    soup.body.append(BeautifulSoup(SW_JS.replace('<script>', '<script data-sw>'), 'html.parser'))

CRUMB = {
 'en': {'À propos':'About','Fabrication':'Manufacturing','Impact':'Impact','Contact':'Contact'},
 'ar': {'À propos':'من نحن','Fabrication':'التصنيع','Impact':'الأثر','Contact':'اتصل بنا'},
 'de': {'À propos':'Über uns','Fabrication':'Fertigung','Impact':'Wirkung','Contact':'Kontakt'},
 'es': {'À propos':'Quiénes somos','Fabrication':'Fabricación','Impact':'Impacto','Contact':'Contacto'},
 'pt': {'À propos':'Sobre nós','Fabrication':'Fabrico','Impact':'Impacto','Contact':'Contacto'},
}
def fix_crumb(soup, lang):
    for c in soup.select('.crumb'):
        for t in c.find_all(string=True, recursive=False):
            x = t.strip(' /')
            if x in CRUMB.get(lang, {}):
                t.replace_with(' / ' + CRUMB[lang][x])

def translate(soup, tr, miss):
    for el in units(soup):
        h, saved = protect(el)
        k = key(h)
        if k in tr:
            new = BeautifulSoup(restore(tr[k], saved), 'html.parser')
            el.clear()
            for c in list(new.contents):
                el.append(c)
        elif re.search(r'[A-Za-zÀ-ÿ]{3,}', BeautifulSoup(h, 'html.parser').get_text()):
            miss[k] = h
    for el in soup.find_all(True):
        for a in ATTRS:
            v = el.get(a)
            if v and has_letters(v):
                k = key(norm(v))
                if k in tr: el[a] = tr[k]
    for m in soup.find_all('meta'):
        if m.get('name') == 'description' or m.get('property') in ('og:title', 'og:description'):
            k = key(norm(m.get('content', '')))
            if k in tr: m['content'] = tr[k]

def fix_paths(soup):
    for el in soup.find_all(True):
        for a in ('src', 'href', 'poster', 'content'):
            v = el.get(a)
            if not v or v.startswith(('http', '/', '#', 'mailto:', 'data:')): continue
            if 'assets/' in v or a in ('src', 'poster'):
                el[a] = '../' + v
    # liens internes "racine du site" (base='../' depuis une page) restent dans le dossier langue → OK

def main():
    miss_all = {}
    for lang, _, _ in LANGS:
        if lang != 'fr' and not os.path.exists(os.path.join(ROOT, 'build', 'tr', lang + '.json')):
            continue
        tr = {} if lang == 'fr' else json.load(open(os.path.join(ROOT, 'build', 'tr', lang + '.json'), encoding='utf-8'))
        if lang != 'fr':
            shutil.rmtree(os.path.join(ROOT, lang), ignore_errors=True)
        for page in PAGES:
            src = os.path.join(ROOT, page)
            soup = BeautifulSoup(open(src, encoding='utf-8').read(), 'html.parser')
            if lang != 'fr':
                miss = {}
                translate(soup, tr, miss)
                fix_crumb(soup, lang)
                from bs4 import Comment
                for c in soup.find_all(string=lambda t: isinstance(t, Comment)): c.extract()
                if miss: miss_all.setdefault(lang, {}).update(miss)
                fix_paths(soup)
                soup.html['lang'] = lang
                if lang == 'ar':
                    soup.html['dir'] = 'rtl'
                    soup.head.append(BeautifulSoup(AR_CSS, 'html.parser'))
                if page.startswith('akkay-300') or page == 'index.html':
                    soup.body.insert(0, BeautifulSoup('<script>window.XP_T=' + json.dumps(XP[lang], ensure_ascii=False) + '</script>', 'html.parser'))
            add_common(soup, lang, page)
            out = src if lang == 'fr' else os.path.join(ROOT, lang, page)
            os.makedirs(os.path.dirname(out), exist_ok=True)
            html = str(soup)
            if lang == 'ar' and os.path.exists(os.path.join(ROOT, 'assets', 'video-fondateur-ar.mp4')):
                html = html.replace('video-fondateur.mp4', 'video-fondateur-ar.mp4').replace('video-poster.jpg', 'video-poster-ar.jpg')
            open(out, 'w', encoding='utf-8').write(html)
    for l, m in miss_all.items():
        print('MANQUANT', l, len(m))
        for k, v in list(m.items())[:15]: print('  ', k, v[:90])
    print('ok')

if __name__ == '__main__':
    main()
